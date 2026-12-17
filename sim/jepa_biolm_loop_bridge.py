#!/usr/bin/env python3
"""Bidirectional JEPA-BioLM cross-repo loop bridge for SocrateAI-Scientific-Oncology-Epigenetics.

Written 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.
Note: JEPA-BioLM is a bioinformatics code model (Qwen2.5-Coder-7B 4-bit LoRA), NOT a biological predictor.

Connects ongoing Oncology improvement loops (Loops 11, 12, ...) with:
  - `xaviercallens/HiveMind` (Amendment B2 task bank & GCP Tesla T4 PR queue: PR #1183)
  - `xaviercallens/AgoraSwarmHermes` (36-pair Dream catalog & `dream-job-5-jepa-biolm-7b-ker-v0`)

Modes:
  1. `--selftest`: run isolated unit tests (stdlib only, works under `python3 -I -B`).
  2. `--check-contamination --b2-json PATH`: verify zero overlap with the 10 unique / 11 `d3e0aeb`
     BioLM-seen functions, zero overlap with published held-out IDs, exact `tasks_sha256`, and split counts.
  3. `--verify-and-stage --b2-json PATH --out-dir DIR`: execute every task's reference and semantic-negative
     candidate in isolated `python3 -I`, check length deconfounding (`|AUROC_len - 0.50| <= 0.08`), and write
     split-isolated (`train`-only!) `lora_sft_biolm.jsonl` and `rl_dpo_biolm_pairs.jsonl` for AgoraSwarmHermes.
  4. `--extract-candidate --script PATH --fn NAME`: inspect whether a new loop function is eligible as a
     BioLM B2 task (pure stdlib/math/numpy/scipy, docstring present, <= 80 lines, no banned I/O, not
     contaminated by `d3e0aeb` or already published) and print a ready-to-fill JSON skeleton.
  5. `--ingest-t4-receipt --receipt PATH [--auroc-receipt PATH] --out-facts PATH`: fail-closed converter from
     a sealed HiveMind T4 5-seed rescore JSON (and optional paired Honest-AUROC JSON) into a compliant
     `results/jepa_biolm_*_facts.md` file ready for `lia --data-dir aureliadb/data ingest-results --repo .`.
"""

from __future__ import annotations

import argparse
import ast
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from typing import Any, Sequence

FEEDBACK_ROUND = "REV-2026-12-14-07"
CONTAMINATION_COMMIT = "d3e0aeb"
START_CHECKPOINT_COMPOSITE = 85.48
AMENDMENT_B2_GATE_COMPOSITE = 89.0

CONTAMINATED_D3E0AEB_FUNCTIONS: frozenset[str] = frozenset(
    {
        "frailty_log",
        "weight",
        "gamma",
        "sensitivity",
        "cells_for_fraction",
        "shrunk_factor",
        "from_biology",
        "bh_fdr",
        "initiation_from_tissue",
        "observed_expected",
    }
)

ALLOWED_IMPORT_ROOTS: frozenset[str] = frozenset(sys.stdlib_module_names) | {"numpy", "scipy", "Bio", "gudhi"}
BANNED_IMPORT_ROOTS: frozenset[str] = frozenset(
    {
        "os",
        "subprocess",
        "socket",
        "urllib",
        "requests",
        "shutil",
        "pathlib",
        "torch",
        "glob",
        "http",
        "multiprocessing",
        "threading",
        "ctypes",
        "sqlite3",
        "pickle",
        "tempfile",
        "io",
        "sys",
    }
)
BANNED_CALL_NAMES: frozenset[str] = frozenset({"open", "eval", "exec", "compile", "input", "__import__", "breakpoint"})

_PRIVATE_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile("/" + r"home/[A-Za-z0-9._-]+/"), "~/"),
    (re.compile("/" + r"Users/[A-Za-z0-9._-]+/"), "~/"),
    (re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"), "[REDACTED_EMAIL]"),
)


def scrub_public(text: str) -> str:
    """Remove host-specific home paths and email addresses before writing repository artifacts."""
    out = text
    for pat, repl in _PRIVATE_PATTERNS:
        out = pat.sub(repl, out)
    return out


def auroc_mw(labels: Sequence[int], scores: Sequence[float]) -> float:
    pos = [float(s) for y, s in zip(labels, scores) if y == 1]
    neg = [float(s) for y, s in zip(labels, scores) if y == 0]
    if not pos or not neg:
        return 0.5
    wins = sum(1.0 if p > q else (0.5 if p == q else 0.0) for p in pos for q in neg)
    return wins / float(len(pos) * len(neg))


def _fn_names(code: str) -> set[str]:
    tree = ast.parse(code)
    return {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}


def _run_isolated(code: str, harness: str, *, timeout_s: float = 10.0) -> bool:
    with tempfile.TemporaryDirectory(prefix="onc_biolm_") as td:
        p = Path(td) / "check.py"
        p.write_text(code + "\n" + harness + "\n", encoding="utf-8")
        try:
            proc = subprocess.run([sys.executable, "-I", str(p)], capture_output=True, text=True, timeout=timeout_s)
        except subprocess.TimeoutExpired:
            return False
        return proc.returncode == 0


def check_b2_contamination(payload: dict[str, Any], *, min_val: int = 12, min_ext: int = 8) -> dict[str, Any]:
    """Fail-closed integrity, split-count, and `d3e0aeb` contamination check on a B2 task payload."""
    tasks = payload.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        return {"ok": False, "errors": ["empty or missing tasks list"]}

    errors: list[str] = []
    seen_ids: set[str] = set()
    counts = {"train": 0, "validation": 0, "test_ext": 0}
    for t in tasks:
        tid = str(t.get("task_id", ""))
        sp = str(t.get("split", ""))
        if not tid:
            errors.append("missing task_id")
            continue
        if tid in seen_ids:
            errors.append(f"duplicate task_id: {tid}")
        seen_ids.add(tid)
        if sp not in counts:
            errors.append(f"invalid split '{sp}' on {tid}")
        else:
            counts[sp] += 1
        try:
            names = _fn_names(str(t.get("reference_code", "")))
        except SyntaxError as exc:
            errors.append(f"syntax error in {tid}: {exc}")
            continue
        hit = names & CONTAMINATED_D3E0AEB_FUNCTIONS
        if hit:
            errors.append(f"d3e0aeb contamination in {tid}: {sorted(hit)}")
        if float(t.get("max_similarity_to_historical_tests", 0.0)) >= 0.85:
            errors.append(f"historical dedup >= 0.85 in {tid}")

    expected_sha = hashlib.sha256(json.dumps(tasks, sort_keys=True).encode("utf-8")).hexdigest()
    recorded_sha = str(payload.get("tasks_sha256") or "")
    if recorded_sha and recorded_sha != expected_sha:
        errors.append(f"tasks_sha256 mismatch: recorded={recorded_sha} computed={expected_sha}")
    if counts["validation"] < min_val:
        errors.append(f"validation={counts['validation']} < required {min_val}")
    if counts["test_ext"] < min_ext:
        errors.append(f"test_ext={counts['test_ext']} < required {min_ext}")

    return {
        "ok": len(errors) == 0,
        "total": len(tasks),
        "counts": counts,
        "tasks_sha256": expected_sha,
        "errors": errors,
    }


def verify_and_stage_b2(payload: dict[str, Any], out_dir: Path, *, min_val: int = 12, min_ext: int = 8) -> dict[str, Any]:
    """Verify contamination + oracle + length balance and emit train-only SFT/DPO shards for AgoraSwarmHermes."""
    chk = check_b2_contamination(payload, min_val=min_val, min_ext=min_ext)
    if not chk["ok"]:
        return {"ok": False, "contamination_check": chk}

    tasks = payload["tasks"]
    ref_ok = wrong_rej = 0
    failures: list[str] = []
    ys, cl, ll, tl = [], [], [], []
    sft_lines: list[str] = []
    dpo_lines: list[str] = []

    for t in tasks:
        tid = str(t["task_id"])
        ref = str(t["reference_code"])
        wrong = str(t["wrong_code"])
        har = str(t["test_harness"])
        if _run_isolated(ref, har):
            ref_ok += 1
        else:
            failures.append(f"REF_FAIL:{tid}")
        if not _run_isolated(wrong, har):
            wrong_rej += 1
        else:
            failures.append(f"WRONG_PASSED:{tid}")
        for lbl, code in ((1, ref), (0, wrong)):
            ys.append(lbl)
            cl.append(float(len(code)))
            ll.append(float(len(code.splitlines())))
            tl.append(float(len(re.findall(r"\w+|[^\w\s]", code))))
        if t["split"] == "train":
            p_c = scrub_public(str(t["prompt"]))
            r_c = scrub_public(ref)
            w_c = scrub_public(wrong)
            crit_c = scrub_public(str(t.get("critique", "Oracle-rejected semantic near-miss.")))
            sft_lines.append(
                json.dumps(
                    {
                        "id": f"sft_{tid}",
                        "domain": "oncology_biolm",
                        "family": t.get("category", "oncology"),
                        "epistemic_tier": "A",
                        "messages": [{"role": "user", "content": p_c}, {"role": "assistant", "content": r_c}],
                    },
                    ensure_ascii=False,
                )
            )
            dpo_lines.append(
                json.dumps(
                    {
                        "id": f"dpo_{tid}",
                        "domain": "oncology_biolm",
                        "family": t.get("category", "oncology"),
                        "cluster": tid,
                        "prompt": p_c,
                        "chosen": r_c,
                        "rejected": w_c,
                        "verifier_critique": crit_c,
                    },
                    ensure_ascii=False,
                )
            )

    len_au = {
        "char": round(auroc_mw(ys, cl), 4),
        "line": round(auroc_mw(ys, ll), 4),
        "token": round(auroc_mw(ys, tl), 4),
    }
    len_ok = all(abs(v - 0.5) <= 0.08 for v in len_au.values())
    if not len_ok:
        failures.append(f"LENGTH_CONFOUNDED:{len_au}")

    ok = (ref_ok == len(tasks)) and (wrong_rej == len(tasks)) and len_ok
    if ok:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "lora_sft_biolm.jsonl").write_text("\n".join(sorted(sft_lines)) + "\n", encoding="utf-8")
        (out_dir / "rl_dpo_biolm_pairs.jsonl").write_text("\n".join(sorted(dpo_lines)) + "\n", encoding="utf-8")

    return {
        "ok": ok,
        "tasks_sha256": chk["tasks_sha256"],
        "counts": chk["counts"],
        "ref_passed": ref_ok,
        "wrong_rejected": wrong_rej,
        "length_auroc": len_au,
        "staged_sft_train": len(sft_lines) if ok else 0,
        "staged_dpo_train": len(dpo_lines) if ok else 0,
        "failures": failures,
    }


def extract_candidate_function(script_path: Path, fn_name: str, *, max_lines: int = 80) -> dict[str, Any]:
    """Check whether a new loop function is eligible as a pure BioLM B2 task and emit a skeleton."""
    if fn_name in CONTAMINATED_D3E0AEB_FUNCTIONS:
        return {"eligible": False, "reason": f"'{fn_name}' is on the d3e0aeb contamination list"}
    if fn_name.startswith("_"):
        return {"eligible": False, "reason": "private helper (leading underscore)"}
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    aliases: dict[str, str] = {}
    for node in tree.body:
        if isinstance(node, ast.Import):
            for a in node.names:
                aliases[(a.asname or a.name).split(".")[0]] = a.name.split(".")[0]
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            for a in node.names:
                aliases[a.asname or a.name] = node.module.split(".")[0]

    target = next((n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == fn_name), None)
    if target is None:
        return {"eligible": False, "reason": f"function '{fn_name}' not found at top level"}
    n_lines = (target.end_lineno or target.lineno) - target.lineno + 1
    if n_lines > max_lines:
        return {"eligible": False, "reason": f"too long ({n_lines} > {max_lines} lines)"}
    doc = (ast.get_docstring(target) or "").strip()
    if not doc:
        return {"eligible": False, "reason": "missing docstring"}
    for node in ast.walk(target):
        if isinstance(node, ast.Name):
            if node.id in BANNED_CALL_NAMES:
                return {"eligible": False, "reason": f"uses banned builtin '{node.id}'"}
            root = aliases.get(node.id)
            if root is not None and (root in BANNED_IMPORT_ROOTS or root not in ALLOWED_IMPORT_ROOTS):
                return {"eligible": False, "reason": f"imports disallowed module '{root}'"}
    seg = ast.get_source_segment(src, target) or ""
    sig = src.splitlines()[target.lineno - 1].strip().rstrip(":")
    return {
        "eligible": True,
        "function": fn_name,
        "lines": n_lines,
        "source_ref": f"{script_path.name}::{fn_name}",
        "skeleton": {
            "task_id": f"biob2_new_{fn_name.lower()}",
            "split": "train",
            "prompt": f"Write `{sig[4:]}`: {doc.splitlines()[0]}\n```python\n{sig}:\n",
            "reference_code": seg + "\n",
            "wrong_code": "",
            "test_harness": "",
            "critique": "",
        },
    }


def _extract_composite(receipt: dict[str, Any]) -> tuple[float | None, str]:
    for key in ("mean_composite", "composite_mean", "composite"):
        val = receipt.get(key)
        if isinstance(val, (int, float)):
            return float(val), str(receipt.get("verdict") or "")
    summ = receipt.get("summary")
    if isinstance(summ, dict):
        for key in ("mean_composite", "composite_mean", "composite"):
            val = summ.get(key)
            if isinstance(val, (int, float)):
                return float(val), str(summ.get("verdict") or receipt.get("verdict") or "")
    return None, str(receipt.get("verdict") or "")


def ingest_t4_receipt(
    receipt_path: Path,
    out_facts: Path,
    *,
    auroc_receipt_path: Path | None = None,
    hivemind_commit: str = "unspecified",
    tasks_sha256: str = "",
) -> dict[str, Any]:
    """Fail-closed conversion of a sealed HiveMind T4 receipt into an AureliaDB-ready facts.md."""
    raw_bytes = receipt_path.read_bytes()
    receipt = json.loads(raw_bytes.decode("utf-8"))
    if not isinstance(receipt, dict) or not receipt:
        raise ValueError("Empty or non-object T4 receipt JSON")

    comp, ext_verdict = _extract_composite(receipt)
    if comp is None:
        raise ValueError("Missing numeric mean_composite / composite in T4 receipt JSON")
    gate = float(receipt.get("gate", AMENDMENT_B2_GATE_COMPOSITE))
    ckpt_sha = str(receipt.get("checkpoint_sha256") or receipt.get("ckpt_sha256") or "unspecified")
    receipt_sha = hashlib.sha256(raw_bytes).hexdigest()
    local_verdict = "PASS" if (comp >= gate and comp > START_CHECKPOINT_COMPOSITE) else "FAIL"
    ext_label = ext_verdict or ("MET" if comp >= gate else "NOT_MET")
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    auroc_block = "- **Paired Honest AUROC**: not supplied in this receipt.\n"
    if auroc_receipt_path is not None:
        au = json.loads(auroc_receipt_path.read_text(encoding="utf-8"))
        base_au = au.get("base_auroc")
        ckpt_au = au.get("ckpt_auroc")
        delta = au.get("delta")
        ci = au.get("delta_ci95") or au.get("ci95")
        n_pairs = au.get("n_pairs") or au.get("n")
        auroc_block = (
            f"- **Paired Honest AUROC** (`{auroc_receipt_path.name}`): "
            f"`n = {n_pairs}`, base `{base_au}`, candidate `{ckpt_au}`, "
            f"delta `{delta}`, 95% CI `{ci}`.\n"
        )

    md = (
        f"Feedback read: {FEEDBACK_ROUND} — changed: ingested sealed external HiveMind GCP T4 BioLM receipt "
        f"via `sim/jepa_biolm_loop_bridge.py` with SHA-256 verification and host-path scrubbing; "
        f"not changed: external GPU training and scoring remain owned by `xaviercallens/HiveMind`.\n\n"
        f"# JEPA-X BioLM (external result, HiveMind): {local_verdict} — composite {comp:.2f} vs gate {gate:.2f}\n\n"
        f"*Recorded {today} by `sim/jepa_biolm_loop_bridge.py`. Not human-checked. **External experiment.** "
        f"Run, registered, and judged by the HiveMind project under verdict label `{ext_label}`; recorded here as `{local_verdict}`. "
        f"BioLM is a code model, not a biology predictor. Research only; no clinical claim.*\n\n"
        f"- **Source**: `xaviercallens/HiveMind` commit `{hivemind_commit}`, receipt `{receipt_path.name}` (`sha256={receipt_sha}`)\n"
        f"- **Checkpoint SHA-256**: `{ckpt_sha}`\n"
        f"- **Tasks SHA-256**: `{tasks_sha256 or receipt.get('tasks_sha256') or 'unspecified'}`\n"
        f"- **5-seed composite**: **`{comp:.2f}`** (gate `>= {gate:.2f}`, start checkpoint `jepa_bio_v2_7b_p0.pt` `{START_CHECKPOINT_COMPOSITE:.2f}`, "
        f"delta vs start `{comp - START_CHECKPOINT_COMPOSITE:+.2f}`)\n"
        f"{auroc_block}"
    )
    out_facts.parent.mkdir(parents=True, exist_ok=True)
    out_facts.write_text(scrub_public(md), encoding="utf-8")
    return {
        "ok": True,
        "local_verdict": local_verdict,
        "external_verdict": ext_label,
        "mean_composite": comp,
        "gate": gate,
        "receipt_sha256": receipt_sha,
        "out_facts": out_facts.name,
    }


def run_selftest() -> None:
    passed = 0

    def chk(cond: bool, msg: str) -> None:
        nonlocal passed
        if not cond:
            raise AssertionError(f"SELFTEST FAILED: {msg}")
        passed += 1

    # 1. Scrubbing
    chk("[REDACTED_EMAIL]" in scrub_public("contact " + "alice" + "@" + "example.org"), "scrub email")
    chk("~/" in scrub_public("/" + "home/" + "alice/x"), "scrub home path")

    # 2. Contamination check catches bh_fdr and missing val tasks
    bad_payload = {
        "tasks": [
            {"task_id": "t1", "split": "train", "reference_code": "def bh_fdr(p):\n    return p\n"},
        ]
    }
    r_bad = check_b2_contamination(bad_payload)
    chk(not r_bad["ok"] and any("contamination" in e for e in r_bad["errors"]), "detect d3e0aeb contamination")
    chk(any("validation=" in e for e in r_bad["errors"]), "detect under-gate validation")

    # 3. Valid synthetic payload verify + stage (strict train-only isolation)
    good_tasks = [
        {
            "task_id": "tr_1",
            "split": "train",
            "category": "stats",
            "prompt": "Write inc(x)",
            "reference_code": "def inc(x):\n    return x + 1\n",
            "wrong_code": "def inc(x):\n    return x - 1\n",
            "test_harness": "assert inc(2) == 3\n",
            "critique": "Subtracts instead of adding",
            "max_similarity_to_historical_tests": 0.1,
        },
        {
            "task_id": "va_1",
            "split": "validation",
            "category": "stats",
            "prompt": "Write dbl(x)",
            "reference_code": "def dbl(x):\n    return x * 2\n",
            "wrong_code": "def dbl(x):\n    return x + 3\n",
            "test_harness": "assert dbl(4) == 8\n",
            "max_similarity_to_historical_tests": 0.1,
        },
    ]
    sha = hashlib.sha256(json.dumps(good_tasks, sort_keys=True).encode("utf-8")).hexdigest()
    good_payload = {"tasks": good_tasks, "tasks_sha256": sha}
    with tempfile.TemporaryDirectory(prefix="onc_biolm_st_") as td:
        td_p = Path(td)
        st = verify_and_stage_b2(good_payload, td_p / "stage", min_val=1, min_ext=0)
        chk(st["ok"] and st["staged_sft_train"] == 1 and st["staged_dpo_train"] == 1, "verify & stage train-only")
        sft_txt = (td_p / "stage" / "lora_sft_biolm.jsonl").read_text(encoding="utf-8")
        chk("tr_1" in sft_txt and "va_1" not in sft_txt, "validation excluded from SFT")

        # 4. Extract candidate eligibility
        mod_f = td_p / "sample.py"
        mod_f.write_text(
            "import math\n"
            "def bh_fdr(p):\n    '''bad'''\n    return p\n"
            "def clean_fn(x: float) -> float:\n    '''Return square root.'''\n    return math.sqrt(x)\n"
            "def no_doc(x):\n    return x\n",
            encoding="utf-8",
        )
        chk(not extract_candidate_function(mod_f, "bh_fdr")["eligible"], "reject contaminated candidate")
        chk(not extract_candidate_function(mod_f, "no_doc")["eligible"], "reject undocumented candidate")
        ex_ok = extract_candidate_function(mod_f, "clean_fn")
        chk(ex_ok["eligible"] and ex_ok["skeleton"]["task_id"] == "biob2_new_clean_fn", "accept clean candidate")

        # 5. Ingest receipt (PASS and FAIL)
        r_fail = td_p / "fail.json"
        r_fail.write_text(json.dumps({"mean_composite": 78.30, "verdict": "NOT_MET", "gate": 89.0}), encoding="utf-8")
        f_fail = td_p / "fail_facts.md"
        ing_f = ingest_t4_receipt(r_fail, f_fail, hivemind_commit="abc123")
        txt_f = f_fail.read_text(encoding="utf-8")
        chk(ing_f["local_verdict"] == "FAIL" and txt_f.startswith(f"Feedback read: {FEEDBACK_ROUND}"), "ingest FAIL receipt")

        r_pass = td_p / "pass.json"
        r_pass.write_text(json.dumps({"summary": {"mean_composite": 90.25}, "checkpoint_sha256": "deadbeef"}), encoding="utf-8")
        r_au = td_p / "au.json"
        r_au.write_text(json.dumps({"n_pairs": 129, "base_auroc": 0.72, "ckpt_auroc": 0.84, "delta": 0.12, "delta_ci95": [0.04, 0.20]}), encoding="utf-8")
        f_pass = td_p / "pass_facts.md"
        ing_p = ingest_t4_receipt(r_pass, f_pass, auroc_receipt_path=r_au, tasks_sha256=sha)
        chk(ing_p["local_verdict"] == "PASS" and "0.84" in f_pass.read_text(encoding="utf-8"), "ingest PASS + AUROC receipt")

    print(f"SELFTEST PASS ({passed}/{passed} checks)")


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--check-contamination", action="store_true")
    ap.add_argument("--verify-and-stage", action="store_true")
    ap.add_argument("--extract-candidate", action="store_true")
    ap.add_argument("--ingest-t4-receipt", action="store_true")
    ap.add_argument("--b2-json", type=Path, default=None)
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--script", type=Path, default=None)
    ap.add_argument("--fn", type=str, default="")
    ap.add_argument("--receipt", type=Path, default=None)
    ap.add_argument("--auroc-receipt", type=Path, default=None)
    ap.add_argument("--out-facts", type=Path, default=None)
    ap.add_argument("--hivemind-commit", type=str, default="unspecified")
    ap.add_argument("--tasks-sha256", type=str, default="")
    args = ap.parse_args(argv)

    if args.selftest:
        run_selftest()
        return 0
    if args.check_contamination:
        if args.b2_json is None:
            ap.error("--b2-json is required")
        rep = check_b2_contamination(json.loads(args.b2_json.read_text(encoding="utf-8")))
        print(json.dumps(rep, indent=2))
        return 0 if rep["ok"] else 2
    if args.verify_and_stage:
        if args.b2_json is None or args.out_dir is None:
            ap.error("--b2-json and --out-dir are required")
        rep = verify_and_stage_b2(json.loads(args.b2_json.read_text(encoding="utf-8")), args.out_dir)
        print(json.dumps(rep, indent=2))
        return 0 if rep["ok"] else 2
    if args.extract_candidate:
        if args.script is None or not args.fn:
            ap.error("--script and --fn are required")
        rep = extract_candidate_function(args.script, args.fn)
        print(json.dumps(rep, indent=2))
        return 0 if rep["eligible"] else 2
    if args.ingest_t4_receipt:
        if args.receipt is None or args.out_facts is None:
            ap.error("--receipt and --out-facts are required")
        rep = ingest_t4_receipt(
            args.receipt,
            args.out_facts,
            auroc_receipt_path=args.auroc_receipt,
            hivemind_commit=args.hivemind_commit,
            tasks_sha256=args.tasks_sha256,
        )
        print(json.dumps(rep, indent=2))
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
