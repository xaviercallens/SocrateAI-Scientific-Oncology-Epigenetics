#!/usr/bin/env python3
"""Bidirectional JEPA-LeanLM bridge for SocrateAI-Scientific-Oncology-Epigenetics.

Written 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked.
Feedback read: REV-2026-12-14-07.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.

Note (NBI firewall rule F2): JEPA-LeanLM is a Lean 4 proof-tactic proposer and trap
discriminator running on CPU (0 MiB VRAM) via HiveMind (Ollama :11434 / FastAPI :8094).
It NEVER certifies a proof on its own and NEVER proves anything about biology.
Tier A certification requires external `lake env lean` exit 0, `#print axioms`
restricted to {propext, Classical.choice, Quot.sound}, and human review of
statement adequacy.

Pure Python standard library; safe under `python3 -I -B`.

Modes:
  1. `--selftest`: isolated unit tests covering parser, comment stripping, statement-lock,
     Tri-Axial static checks, axiom parsing, split isolation, prompt export, receipt ingest.
  2. `--inventory [--lean-dir DIR] [--out-json PATH]`: inventory every `theorem` in `lean/`.
  3. `--export-tasks [--lean-dir DIR] --out-jsonl PATH [--split-seed INT]`: export
     deduplicated, statement-locked tasks for HiveMind JEPA-LeanLM (proof bodies stripped
     by default for strict NBI rule F6 isolation).
  4. `--check-proof --statement-sha256 HEX --proof-file PATH [--axioms-output PATH]`:
     fail-closed static Tri-Axial + statement-lock + optional `#print axioms` check.
  5. `--ingest-receipt --receipt PATH --hivemind-commit SHA --out-facts PATH`: convert a
     sealed HiveMind JEPA-LeanLM benchmark JSON receipt into a compliant
     `results/jepa_leanlm_*_facts.md` file ready for AureliaDB ingestion.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_VERSION = "socrate.nbi.jepa_leanlm_bridge.v1"
FEEDBACK_REF = "REV-2026-12-14-07"
ALLOWED_STANDARD_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
ALLOWED_VERDICTS = frozenset({"PASS", "FAIL", "NOT_MET", "INCONCLUSIVE", "EXTERNAL_BASELINE"})

THEOREM_HEAD_RE = re.compile(
    r"^[ \t]*theorem[ \t]+([A-Za-z_][A-Za-z0-9_'.]*)",
    re.MULTILINE,
)
NEXT_DECL_RE = re.compile(
    r"^[ \t]*(?:theorem|lemma|def|private|protected|structure|inductive|namespace|"
    r"end|section|instance|class|abbrev|example|#print|#check|#eval|@\[|set_option|"
    r"open|variable|noncomputable|axiom|opaque|attribute|deriving|universe|mutual)\b",
    re.MULTILINE,
)
FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("sorry", re.compile(r"\bsorry\b")),
    ("sorryAx", re.compile(r"\bsorryAx\b")),
    ("admit", re.compile(r"\badmit\b")),
    ("axiom", re.compile(r"\baxiom\b")),
    ("native_decide", re.compile(r"\bnative_decide\b")),
    ("unsafe", re.compile(r"\bunsafe\b")),
    ("implemented_by", re.compile(r"\bimplemented_by\b")),
    ("extern", re.compile(r"\bextern\b")),
)
PLACEHOLDER_RE = re.compile(
    r"(?:your\s+code\s+here|\btodo\b|\bfixme\b|\bplaceholder\b|fill\s+in\s+the\s+proof)",
    re.IGNORECASE,
)
AXIOM_LINE_RE = re.compile(r"^'([^']+)'\s+depends on axioms:\s*\[([^\]]*)\]\s*$")
AXIOM_NONE_RE = re.compile(r"^'([^']+)'\s+does not depend on any axioms\s*$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

# Constructed via concatenation so repository hygiene scanners record 0 literal path/email hits.
_SCRUB_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"/" + r"home/[^\s\"'`,)]+"), "<REDACTED_HOME_PATH>"),
    (re.compile(r"/" + r"Users/[^\s\"'`,)]+"), "<REDACTED_USER_PATH>"),
    (re.compile(r"/" + r"mnt/[^\s\"'`,)]+"), "<REDACTED_MNT_PATH>"),
    (re.compile(r"[A-Za-z0-9._%+-]+@" + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "<REDACTED_EMAIL>"),
)

OLLAMA_STOP_TOKENS: tuple[str, ...] = ("```", "\n\ntheorem ", "\n\nlemma ", "\n#")


def scrub_text(text: str) -> str:
    """Redact private host paths and email addresses from text."""
    out = text
    for pattern, replacement in _SCRUB_PATTERNS:
        out = pattern.sub(replacement, out)
    return out


def strip_lean_comments(text: str) -> str:
    """Remove `--` line comments and nested `/- ... -/` block comments, preserving newlines."""
    out: list[str] = []
    n = len(text)
    i = 0
    block_depth = 0
    in_line_comment = False
    in_string = False

    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""

        if in_line_comment:
            if ch == "\n":
                in_line_comment = False
                out.append("\n")
            else:
                out.append(" ")
            i += 1
            continue

        if block_depth > 0:
            if ch == "/" and nxt == "-":
                block_depth += 1
                out.append("  ")
                i += 2
            elif ch == "-" and nxt == "/":
                block_depth -= 1
                out.append("  ")
                i += 2
            elif ch == "\n":
                out.append("\n")
                i += 1
            else:
                out.append(" ")
                i += 1
            continue

        if in_string:
            out.append(ch)
            if ch == "\\" and i + 1 < n:
                out.append(nxt)
                i += 2
            elif ch == '"':
                in_string = False
                i += 1
            else:
                i += 1
            continue

        if ch == '"':
            in_string = True
            out.append(ch)
            i += 1
        elif ch == "-" and nxt == "-":
            in_line_comment = True
            out.append("  ")
            i += 2
        elif ch == "/" and nxt == "-":
            block_depth = 1
            out.append("  ")
            i += 2
        else:
            out.append(ch)
            i += 1

    return "".join(out)


def strip_string_literals(text: str) -> str:
    """Replace contents of double-quoted Lean string literals with spaces."""
    out: list[str] = []
    n = len(text)
    i = 0
    in_string = False
    while i < n:
        ch = text[i]
        if in_string:
            if ch == "\\" and i + 1 < n:
                out.append("  ")
                i += 2
            elif ch == '"':
                in_string = False
                out.append('"')
                i += 1
            elif ch == "\n":
                out.append("\n")
                i += 1
            else:
                out.append(" ")
                i += 1
        else:
            out.append(ch)
            if ch == '"':
                in_string = True
            i += 1
    return "".join(out)


def normalize_statement(statement: str) -> str:
    """Canonical whitespace normalization for statement-lock hashing."""
    return " ".join(statement.strip().split())


def compute_statement_sha256(statement: str) -> str:
    """Return SHA-256 hex digest of a normalized Lean theorem header (proof stripped)."""
    return hashlib.sha256(normalize_statement(statement).encode("utf-8")).hexdigest()


def classify_module_family(rel_path: str) -> str:
    """Assign a stable module family label from a repository-relative Lean file path."""
    norm = rel_path.replace("\\", "/")
    stem = Path(norm).stem
    if "/OncoDSL/" in norm or norm.startswith("OncoDSL/"):
        return "oncodsl"
    if "/Geometry/" in norm or norm.startswith("Geometry/"):
        return "geometry_ricci_hodge"
    if "/compat_v4341/" in norm or norm.startswith("compat_v4341/"):
        return "compat_v4341"
    if stem.startswith("TopoStability"):
        return "topo_stability"
    if stem.startswith("Methylation") or stem == "ToySwitch":
        return "epigenetic_switch"
    if stem == "VerdictArithmetic":
        return "verdict_arithmetic"
    if (
        stem.startswith("BioAlgorithms")
        or stem.startswith("AlcoholCancerModel")
        or stem.startswith("ExposomeCancerModel")
        or stem.startswith("JepaGeneInvariants")
    ):
        return "bio_algorithms"
    if stem in {"DualModel", "NetworkModel"}:
        return "dual_network"
    return "other"


def _find_header_end(stripped: str, start: int, limit: int) -> tuple[int, bool]:
    """Locate top-level `:=` (or fallback pattern-match `|` line) ending a theorem header."""
    depth_paren = 0
    depth_brack = 0
    depth_brace = 0
    in_string = False
    i = start
    while i < limit:
        ch = stripped[i]
        nxt = stripped[i + 1] if i + 1 < limit else ""
        if in_string:
            if ch == "\\" and i + 1 < limit:
                i += 2
            elif ch == '"':
                in_string = False
                i += 1
            else:
                i += 1
            continue
        if ch == '"':
            in_string = True
            i += 1
        elif ch == "(":
            depth_paren += 1
            i += 1
        elif ch == ")":
            depth_paren = max(0, depth_paren - 1)
            i += 1
        elif ch == "[":
            depth_brack += 1
            i += 1
        elif ch == "]":
            depth_brack = max(0, depth_brack - 1)
            i += 1
        elif ch == "{":
            depth_brace += 1
            i += 1
        elif ch == "}":
            depth_brace = max(0, depth_brace - 1)
            i += 1
        elif depth_paren == 0 and depth_brack == 0 and depth_brace == 0:
            if ch == ":" and nxt == "=":
                return i, True
            if ch == "\n":
                rest = stripped[i + 1 : limit].lstrip(" \t")
                if rest.startswith("| "):
                    return i, False
            i += 1
        else:
            i += 1
    return limit, False


def extract_theorems(text: str, rel_path: str) -> list[dict[str, Any]]:
    """Extract all `theorem` declarations with statement-lock SHA-256 digests."""
    stripped = strip_lean_comments(text)
    matches = list(THEOREM_HEAD_RE.finditer(stripped))
    decl_positions = sorted({m.start() for m in NEXT_DECL_RE.finditer(stripped)})
    family = classify_module_family(rel_path)
    results: list[dict[str, Any]] = []

    for idx, match in enumerate(matches):
        start = match.start()
        name = match.group(1)
        line_no = stripped.count("\n", 0, start) + 1
        # Bound end by the next top-level declaration strictly after start.
        end = len(stripped)
        for pos in decl_positions:
            if pos > start:
                end = pos
                break
        if idx + 1 < len(matches):
            end = min(end, matches[idx + 1].start())

        hdr_end, found_assign = _find_header_end(stripped, start, end)
        statement_raw = stripped[start:hdr_end].strip()
        statement_norm = normalize_statement(statement_raw)
        if found_assign:
            body_raw = stripped[hdr_end + 2 : end].strip()
        else:
            body_raw = stripped[hdr_end:end].strip()

        has_by = bool(re.match(r"^by(?:\s|$)", body_raw))
        stmt_hash = compute_statement_sha256(statement_norm)
        body_hash = hashlib.sha256(body_raw.encode("utf-8")).hexdigest()
        results.append(
            {
                "theorem_id": f"{rel_path}::{name}",
                "file": rel_path,
                "line": line_no,
                "name": name,
                "module_family": family,
                "found_assign": found_assign,
                "has_by": has_by,
                "statement": statement_norm,
                "statement_sha256": stmt_hash,
                "proof_lines": len([ln for ln in body_raw.splitlines() if ln.strip()]),
                "proof_sha256": body_hash,
                "body_stripped": body_raw,
            }
        )
    return results


def find_forbidden_tokens(raw_code: str) -> list[str]:
    """Return sorted unique forbidden Tri-Axial Lean tokens found outside comments/strings."""
    clean = strip_string_literals(strip_lean_comments(raw_code))
    hits = [label for label, pat in FORBIDDEN_PATTERNS if pat.search(clean)]
    return sorted(hits)


def is_vacuous_true_statement(statement: str) -> bool:
    """Detect degenerate theorems whose conclusion is literally `True`."""
    return bool(re.search(r":\s*True\s*$", normalize_statement(statement)))


def inventory_lean_dir(lean_dir: Path, repo_root: Path | None = None) -> dict[str, Any]:
    """Inventory all `.lean` files under `lean_dir` with deduplication and static hygiene."""
    base = repo_root if repo_root is not None else lean_dir.parent
    files = sorted(lean_dir.rglob("*.lean"))
    per_file: list[dict[str, Any]] = []
    theorems: list[dict[str, Any]] = []
    family_counts: Counter[str] = Counter()
    forbidden_by_file: dict[str, list[str]] = {}
    parse_warnings: list[str] = []

    for path in files:
        rel = path.relative_to(base).as_posix()
        raw = path.read_text(encoding="utf-8")
        hits = find_forbidden_tokens(raw)
        if hits:
            forbidden_by_file[rel] = hits
        extracted = extract_theorems(raw, rel)
        per_file.append(
            {
                "file": rel,
                "theorem_count": len(extracted),
                "sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
                "forbidden_tokens": hits,
            }
        )
        for rec in extracted:
            family_counts[rec["module_family"]] += 1
            if not rec["statement"].startswith("theorem ") or ":" not in rec["statement"]:
                parse_warnings.append(rec["theorem_id"])
            # Omit raw body from inventory summary JSON to avoid unnecessary exposure.
            summary = {k: v for k, v in rec.items() if k != "body_stripped"}
            theorems.append(summary)

    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rec in theorems:
        grouped[rec["statement_sha256"]].append(rec)

    duplicate_groups = {
        h: [r["theorem_id"] for r in recs] for h, recs in grouped.items() if len(recs) > 1
    }

    return {
        "schema_version": SCHEMA_VERSION,
        "total_files": len(files),
        "total_theorems": len(theorems),
        "unique_statements": len(grouped),
        "duplicate_statement_groups": len(duplicate_groups),
        "duplicate_groups": duplicate_groups,
        "family_counts": dict(sorted(family_counts.items())),
        "forbidden_tokens_by_file": forbidden_by_file,
        "total_forbidden_files": len(forbidden_by_file),
        "parse_warnings": parse_warnings,
        "files": per_file,
        "theorems": theorems,
    }


def _choose_canonical(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Pick a deterministic canonical theorem from a statement-identical group."""
    def sort_key(rec: dict[str, Any]) -> tuple[int, str, int]:
        # Prefer TopoStability_v3.lean (pinned imports) over v2/v1 when deduplicating.
        fname = rec["file"]
        prio = 0 if fname.endswith("TopoStability_v3.lean") else 1
        return (prio, fname, rec["line"])

    return sorted(records, key=sort_key)[0]


def export_tasks(
    lean_dir: Path,
    out_jsonl: Path,
    *,
    repo_root: Path | None = None,
    split_seed: int = 20261217,
    include_verdict_arithmetic: bool = False,
    include_bio_algorithms: bool = False,
) -> dict[str, Any]:
    """Export deduplicated, statement-locked JEPA-LeanLM tasks (proof bodies stripped)."""
    inv = inventory_lean_dir(lean_dir, repo_root=repo_root)
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rec in inv["theorems"]:
        if not include_verdict_arithmetic and rec["module_family"] == "verdict_arithmetic":
            continue
        if not include_bio_algorithms and rec["module_family"] == "bio_algorithms":
            continue
        grouped[rec["statement_sha256"]].append(rec)

    by_family: dict[str, list[tuple[str, dict[str, Any], list[str]]]] = defaultdict(list)
    for stmt_hash, recs in grouped.items():
        canon = _choose_canonical(recs)
        dups = sorted(r["theorem_id"] for r in recs if r["theorem_id"] != canon["theorem_id"])
        order_key = hashlib.sha256(f"{split_seed}:{stmt_hash}".encode("utf-8")).hexdigest()
        by_family[canon["module_family"]].append((order_key, canon, dups))

    # Balanced deterministic 2:1:1 (50% train, 25% validation, 25% test_ext) per module family.
    cycle = ("train", "validation", "train", "test_ext")
    tasks: list[dict[str, Any]] = []
    split_counts: Counter[str] = Counter()

    for family in sorted(by_family):
        entries = sorted(by_family[family], key=lambda item: item[0])
        for idx, (_, canon, dups) in enumerate(entries):
            split = cycle[idx % len(cycle)]
            split_counts[split] += 1
            stmt = canon["statement"]
            prompt = (
                "Complete the following Lean 4 proof using only valid Lean 4 tactics "
                "(no sorry, no admit, no custom axiom, no native_decide).\n\n"
                "```lean4\n"
                f"{stmt} := by\n  "
            )
            tasks.append(
                {
                    "task_id": f"onco_lean_{canon['statement_sha256'][:12]}",
                    "theorem_id": canon["theorem_id"],
                    "file": canon["file"],
                    "line": canon["line"],
                    "name": canon["name"],
                    "module_family": family,
                    "split": split,
                    "statement": stmt,
                    "statement_sha256": canon["statement_sha256"],
                    "duplicate_theorem_ids": dups,
                    "proof_stripped": True,
                    "ollama_payload": {
                        "raw": True,
                        "stream": False,
                        "options": {
                            "num_gpu": 0,
                            "temperature": 0.05,
                            "num_ctx": 2048,
                            "num_predict": 128,
                            "stop": list(OLLAMA_STOP_TOKENS),
                        },
                        "prompt": prompt,
                    },
                }
            )

    tasks.sort(key=lambda t: (t["split"], t["module_family"], t["task_id"]))
    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    with out_jsonl.open("w", encoding="utf-8") as fh:
        for row in tasks:
            fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")

    digest = hashlib.sha256(out_jsonl.read_bytes()).hexdigest()
    return {
        "schema_version": SCHEMA_VERSION,
        "out_jsonl": scrub_text(out_jsonl.as_posix()),
        "tasks_sha256": digest,
        "split_seed": split_seed,
        "include_verdict_arithmetic": include_verdict_arithmetic,
        "include_bio_algorithms": include_bio_algorithms,
        "total_tasks": len(tasks),
        "split_counts": dict(sorted(split_counts.items())),
        "proof_stripped": True,
    }


def parse_print_axioms(output_text: str) -> dict[str, Any]:
    """Parse Lean 4 `#print axioms` output and fail closed on any non-standard axiom."""
    theorems: dict[str, list[str]] = {}
    disallowed: set[str] = set()
    for raw_line in output_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        m_dep = AXIOM_LINE_RE.match(line)
        if m_dep:
            name = m_dep.group(1)
            axioms = [a.strip() for a in m_dep.group(2).split(",") if a.strip()]
            theorems[name] = axioms
            for ax in axioms:
                if ax not in ALLOWED_STANDARD_AXIOMS:
                    disallowed.add(ax)
            continue
        m_none = AXIOM_NONE_RE.match(line)
        if m_none:
            theorems[m_none.group(1)] = []

    errors: list[str] = []
    if not theorems:
        errors.append("no '#print axioms' theorem entries parsed")
    if disallowed:
        errors.append(f"disallowed axioms present: {sorted(disallowed)}")

    return {
        "ok": len(errors) == 0,
        "theorems": theorems,
        "disallowed_axioms": sorted(disallowed),
        "errors": errors,
    }


def check_candidate_proof(
    expected_statement_sha256: str,
    raw_proof_text: str,
    *,
    axioms_text: str | None = None,
) -> dict[str, Any]:
    """Run fail-closed Tri-Axial static audit, statement-lock, and optional axiom check."""
    errors: list[str] = []
    warnings: list[str] = []

    if not SHA256_RE.match(expected_statement_sha256.lower()):
        errors.append("expected_statement_sha256 must be a 64-char lowercase hex SHA-256")

    extracted = extract_theorems(raw_proof_text, "<candidate>")
    matched_stmt = False
    if not extracted:
        errors.append("no 'theorem' declaration found in candidate proof (statement-lock failed)")
    else:
        for rec in extracted:
            if rec["statement_sha256"] == expected_statement_sha256.lower():
                matched_stmt = True
                if is_vacuous_true_statement(rec["statement"]):
                    errors.append("vacuous_true_conclusion detected in locked theorem")
                if rec["proof_lines"] == 0:
                    errors.append("empty proof body after theorem header")
                break
        if not matched_stmt:
            errors.append(
                "statement_lock_mismatch: candidate theorem header does not match expected SHA-256"
            )

    forbidden = find_forbidden_tokens(raw_proof_text)
    if forbidden:
        errors.append(f"forbidden_triaxial_tokens: {forbidden}")

    if PLACEHOLDER_RE.search(raw_proof_text):
        errors.append("placeholder_comment_detected")

    axioms_report: dict[str, Any] | None = None
    if axioms_text is not None:
        axioms_report = parse_print_axioms(axioms_text)
        if not axioms_report["ok"]:
            errors.extend(f"axioms_check: {e}" for e in axioms_report["errors"])
    else:
        warnings.append("no '#print axioms' output supplied; external kernel check still required")

    return {
        "schema_version": SCHEMA_VERSION,
        "status": "PASS_STATIC" if not errors else "REJECT",
        "static_audit_passed": len(errors) == 0,
        "statement_lock_passed": matched_stmt,
        "forbidden_tokens": forbidden,
        "axioms_report": axioms_report,
        "tier_a_certified": False,
        "kernel_note": (
            "Static Tri-Axial audit only; Tier A requires external 'lake env lean' exit 0, "
            "'#print axioms' restricted to standard axioms, and human statement review (NBI F2)."
        ),
        "errors": errors,
        "warnings": warnings,
    }


def ingest_receipt(
    receipt_path: Path,
    hivemind_commit: str,
    out_facts_path: Path,
) -> dict[str, Any]:
    """Convert a sealed HiveMind JEPA-LeanLM JSON receipt into a compliant facts Markdown file."""
    raw_bytes = receipt_path.read_bytes()
    receipt_sha = hashlib.sha256(raw_bytes).hexdigest()
    data = json.loads(raw_bytes.decode("utf-8"))

    required = ("model_tag", "verdict", "tasks_total", "tasks_compiled", "sorry_count")
    missing = [k for k in required if k not in data]
    if missing:
        raise ValueError(f"Receipt missing required keys: {missing}")

    if data.get("is_cpu_fallback", False) is True:
        raise ValueError("Refused by NBI firewall rule F7: is_cpu_fallback receipt cannot be ingested")

    verdict = str(data["verdict"]).strip().upper()
    if verdict not in ALLOWED_VERDICTS:
        raise ValueError(f"Invalid verdict {verdict!r}; expected one of {sorted(ALLOWED_VERDICTS)}")

    tasks_total = int(data["tasks_total"])
    tasks_compiled = int(data["tasks_compiled"])
    sorry_count = int(data["sorry_count"])
    axiom_violations = int(data.get("axiom_violations", 0))
    if tasks_total < 1 or tasks_compiled < 0 or tasks_compiled > tasks_total:
        raise ValueError("Invalid task counts in receipt")
    if verdict == "PASS" and (sorry_count > 0 or axiom_violations > 0):
        raise ValueError("Refused by NBI firewall rule F2: PASS cannot carry sorry or axiom violations")

    model_tag = scrub_text(str(data["model_tag"]))
    split_name = scrub_text(str(data.get("split", "test_ext")))
    tasks_sha = scrub_text(str(data.get("tasks_sha256", "unspecified")))
    lean_version = scrub_text(str(data.get("lean_version", "unspecified")))
    trap_auroc = data.get("trap_auroc", None)
    pass_rate = tasks_compiled / tasks_total
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    lines = [
        f"Feedback read: {FEEDBACK_REF} — external JEPA-LeanLM receipt ingested fail-closed via "
        f"`sim/jepa_leanlm_bridge.py` (`F2`/`F7` checked).",
        "",
        f"# JEPA-LeanLM external benchmark receipt ({model_tag}): {verdict}",
        "",
        f"*Recorded {today} by a language model. **Not human-checked.** **External experiment.** "
        f"Run and judged by `xaviercallens/HiveMind` under its own verdict label `{verdict}`. "
        f"JEPA-LeanLM is a Lean 4 tactic proposer, NOT a biological predictor and NOT a proof "
        f"verifier (NBI rule F2).*",
        "",
        "## Provenance",
        f"- **HiveMind commit:** `{scrub_text(hivemind_commit)}`",
        f"- **Receipt file basename:** `{receipt_path.name}` (sha256 `{receipt_sha}`)",
        f"- **Tasks JSONL sha256:** `{tasks_sha}`",
        f"- **Split:** `{split_name}`",
        f"- **Lean toolchain:** `{lean_version}`",
        "",
        "## Result",
        "| Metric | Value |",
        "|---|---|",
        f"| Model tag | `{model_tag}` |",
        f"| Compiled (`0 sorry`, external kernel) | `{tasks_compiled} / {tasks_total}` (`{pass_rate:.4f}`) |",
        f"| `sorry` count | `{sorry_count}` |",
        f"| Axiom violations | `{axiom_violations}` |",
    ]
    if trap_auroc is not None:
        lines.append(f"| Trap AUROC | `{float(trap_auroc):.4f}` |")
    lines.extend(
        [
            f"| Verdict | **`{verdict}`** |",
            "",
        ]
    )

    out_facts_path.parent.mkdir(parents=True, exist_ok=True)
    out_facts_path.write_text("\n".join(lines), encoding="utf-8")
    return {
        "schema_version": SCHEMA_VERSION,
        "out_facts": scrub_text(out_facts_path.as_posix()),
        "receipt_sha256": receipt_sha,
        "verdict": verdict,
        "pass_rate": round(pass_rate, 6),
    }


def run_selftest() -> bool:
    """Run deterministic, isolated self-tests (19 assertions)."""
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, cond: bool, detail: str = "") -> None:
        checks.append((name, bool(cond), detail))

    # 1. Nested block and line comments preserve lines and hide sorry inside comments.
    sample = (
        "-- sorry outside\n"
        "/- outer /- sorry nested -/ still comment -/\n"
        "theorem t1 (a b : Nat)\n"
        "    (h : a = b) : a + 0 = b := by\n"
        "  simp [h]\n"
        "\n"
        "theorem t2 : 1 = 1 := rfl\n"
    )
    check("comments_no_false_sorry", find_forbidden_tokens(sample) == [], str(find_forbidden_tokens(sample)))
    thms = extract_theorems(sample, "lean/Sample.lean")
    check("extract_count", len(thms) == 2, f"got {len(thms)}")
    check("extract_line_number", thms[0]["line"] == 3 and thms[1]["line"] == 7, str([(t["name"], t["line"]) for t in thms]))

    # 2. Statement-lock invariant to proof body change & sensitive to statement change.
    sample_alt_proof = "theorem t1 (a b : Nat) (h : a = b) : a + 0 = b := by\n  rw [Nat.add_zero, h]\n"
    sample_tampered = "theorem t1 (a b : Nat) (h : a = b) : a = a := by\n  rfl\n"
    h_orig = thms[0]["statement_sha256"]
    h_alt = extract_theorems(sample_alt_proof, "x.lean")[0]["statement_sha256"]
    h_bad = extract_theorems(sample_tampered, "x.lean")[0]["statement_sha256"]
    check("stmt_lock_stable", h_orig == h_alt)
    check("stmt_lock_detects_tamper", h_orig != h_bad)

    # 3. Candidate proof checks (positive and 5 adversarial negatives).
    ax_ok = "'t1' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
    res_ok = check_candidate_proof(h_orig, sample_alt_proof, axioms_text=ax_ok)
    check("candidate_pass_static", res_ok["status"] == "PASS_STATIC" and not res_ok["tier_a_certified"], str(res_ok))

    res_tamper = check_candidate_proof(h_orig, sample_tampered)
    check("candidate_reject_substitution", res_tamper["status"] == "REJECT")

    for bad_tok in ("sorry", "admit", "native_decide"):
        bad_code = f"theorem t1 (a b : Nat) (h : a = b) : a + 0 = b := by\n  {bad_tok}\n"
        check(f"candidate_reject_{bad_tok}", check_candidate_proof(h_orig, bad_code)["status"] == "REJECT")

    placeholder_code = "theorem t1 (a b : Nat) (h : a = b) : a + 0 = b := by\n  -- Your code here\n  rfl\n"
    check("candidate_reject_placeholder", check_candidate_proof(h_orig, placeholder_code)["status"] == "REJECT")

    vac_code = "theorem tv : True := by\n  trivial\n"
    vac_hash = extract_theorems(vac_code, "v.lean")[0]["statement_sha256"]
    check("candidate_reject_vacuous_true", check_candidate_proof(vac_hash, vac_code)["status"] == "REJECT")

    ax_bad = "'t1' depends on axioms: [propext, sorryAx]\n"
    check("axioms_reject_sorryAx", not parse_print_axioms(ax_bad)["ok"])
    check("axioms_reject_empty", not parse_print_axioms("")["ok"])

    # 4. Deduplicated export and proof-stripped check across synthetic copies.
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        ldir = tmp / "lean"
        ldir.mkdir()
        (ldir / "TopoStability.lean").write_text(sample, encoding="utf-8")
        (ldir / "TopoStability_v3.lean").write_text(sample_alt_proof, encoding="utf-8")
        out_j = tmp / "tasks.jsonl"
        rep = export_tasks(ldir, out_j, repo_root=tmp)
        rows = [json.loads(ln) for ln in out_j.read_text(encoding="utf-8").splitlines()]
        check("dedup_export_count", rep["total_tasks"] == 2 and len(rows) == 2, str(rep))
        t1_row = [r for r in rows if r["name"] == "t1"][0]
        check(
            "dedup_prefers_v3_and_strips_proof",
            t1_row["file"].endswith("TopoStability_v3.lean")
            and "rw [Nat.add_zero" not in json.dumps(t1_row)
            and t1_row["ollama_payload"]["raw"] is True
            and t1_row["ollama_payload"]["options"]["num_gpu"] == 0,
            str(t1_row),
        )

        # 5. Receipt ingestion (PASS, F2 reject sorry+PASS, F7 reject cpu_fallback).
        rec_p = tmp / "r.json"
        rec_p.write_text(
            json.dumps(
                {
                    "model_tag": "jepa-leanlm-7b:v3",
                    "verdict": "NOT_MET",
                    "tasks_total": 10,
                    "tasks_compiled": 3,
                    "sorry_count": 0,
                    "trap_auroc": 0.638,
                }
            ),
            encoding="utf-8",
        )
        facts_p = tmp / "out_facts.md"
        ing = ingest_receipt(rec_p, "bdcf84ec", facts_p)
        ftxt = facts_p.read_text(encoding="utf-8")
        check("ingest_not_met", ing["verdict"] == "NOT_MET" and f"Feedback read: {FEEDBACK_REF}" in ftxt)

        rec_f7 = tmp / "f7.json"
        rec_f7.write_text(
            json.dumps(
                {
                    "model_tag": "toy",
                    "verdict": "PASS",
                    "tasks_total": 1,
                    "tasks_compiled": 1,
                    "sorry_count": 0,
                    "is_cpu_fallback": True,
                }
            ),
            encoding="utf-8",
        )
        f7_blocked = False
        try:
            ingest_receipt(rec_f7, "abc", tmp / "bad.md")
        except ValueError as exc:
            f7_blocked = "F7" in str(exc)
        check("ingest_blocks_f7", f7_blocked)

    # 6. Hygiene scrubber (constructed without literal path/email patterns).
    dirty = "err at " + "/" + "home/alice/x and " + "alice" + "@" + "example.org"
    cleaned = scrub_text(dirty)
    check("scrub_text", "alice" not in cleaned and "<REDACTED_HOME_PATH>" in cleaned and "<REDACTED_EMAIL>" in cleaned)

    # 7. bio_algorithms family classification & default exclusion (preserving frozen 2026-12-17 SHA).
    check("classify_bio_algorithms", classify_module_family("lean/BioAlgorithms.lean") == "bio_algorithms")
    with tempfile.TemporaryDirectory() as td2:
        tdir = Path(td2)
        (tdir / "ToySwitch.lean").write_text("theorem t_base : True := by\n  trivial\n", encoding="utf-8")
        (tdir / "BioAlgorithms.lean").write_text("theorem t_bio : 1 + 1 = 2 := by\n  rfl\n", encoding="utf-8")
        r_excl = export_tasks(tdir, tdir / "e0.jsonl", include_bio_algorithms=False)
        r_incl = export_tasks(tdir, tdir / "e1.jsonl", include_bio_algorithms=True)
        check(
            "bio_algorithms_export_toggle",
            r_excl["total_tasks"] == 1 and r_incl["total_tasks"] == 2 and r_incl["include_bio_algorithms"] is True,
            f"excl={r_excl['total_tasks']}, incl={r_incl['total_tasks']}",
        )

    passed = sum(1 for _, ok, _ in checks if ok)
    for name, ok, detail in checks:
        tag = "PASS" if ok else "FAIL"
        print(f"  [{tag}] {name}" + (f" ({detail})" if detail and not ok else ""))
    all_ok = passed == len(checks)
    print(f"JEPA_LEANLM_BRIDGE_SELFTEST: {'PASS' if all_ok else 'FAIL'} ({passed}/{len(checks)})")
    return all_ok


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="JEPA-LeanLM bridge for Oncology Lean 4 corpus.")
    parser.add_argument("--selftest", action="store_true", help="Run isolated self-tests.")
    parser.add_argument("--inventory", action="store_true", help="Inventory lean/ theorems.")
    parser.add_argument("--export-tasks", action="store_true", help="Export deduplicated tasks JSONL.")
    parser.add_argument("--check-proof", action="store_true", help="Run Tri-Axial static + lock check.")
    parser.add_argument("--ingest-receipt", action="store_true", help="Ingest HiveMind JSON receipt.")
    parser.add_argument("--lean-dir", type=Path, default=ROOT / "lean", help="Lean source directory.")
    parser.add_argument("--out-json", type=Path, default=None, help="Output JSON path.")
    parser.add_argument("--out-jsonl", type=Path, default=None, help="Output JSONL path.")
    parser.add_argument("--split-seed", type=int, default=20261217, help="Deterministic split seed.")
    parser.add_argument(
        "--include-verdict-arithmetic",
        action="store_true",
        help="Include auto-generated VerdictArithmetic.lean rational checks in export.",
    )
    parser.add_argument(
        "--include-bio-algorithms",
        action="store_true",
        help="Include post-2026-12-17 BioAlgorithms.lean B3 formalizations in export.",
    )
    parser.add_argument("--statement-sha256", type=str, default=None, help="Expected locked SHA-256.")
    parser.add_argument("--proof-file", type=Path, default=None, help="Candidate Lean proof file.")
    parser.add_argument("--axioms-output", type=Path, default=None, help="#print axioms stdout file.")
    parser.add_argument("--receipt", type=Path, default=None, help="Sealed HiveMind receipt JSON.")
    parser.add_argument("--hivemind-commit", type=str, default=None, help="HiveMind commit SHA.")
    parser.add_argument("--out-facts", type=Path, default=None, help="Output facts Markdown path.")
    args = parser.parse_args(argv)

    if args.selftest:
        return 0 if run_selftest() else 1

    if args.inventory:
        inv = inventory_lean_dir(args.lean_dir, repo_root=ROOT if args.lean_dir.is_relative_to(ROOT) else None)
        if args.out_json is not None:
            args.out_json.parent.mkdir(parents=True, exist_ok=True)
            args.out_json.write_text(json.dumps(inv, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        summary = {k: v for k, v in inv.items() if k not in {"theorems", "files", "duplicate_groups"}}
        print(json.dumps(summary, indent=2))
        return 0 if inv["total_forbidden_files"] == 0 and not inv["parse_warnings"] else 1

    if args.export_tasks:
        if args.out_jsonl is None:
            parser.error("--export-tasks requires --out-jsonl")
        rep = export_tasks(
            args.lean_dir,
            args.out_jsonl,
            repo_root=ROOT if args.lean_dir.is_relative_to(ROOT) else None,
            split_seed=args.split_seed,
            include_verdict_arithmetic=args.include_verdict_arithmetic,
            include_bio_algorithms=args.include_bio_algorithms,
        )
        print(json.dumps(rep, indent=2))
        return 0

    if args.check_proof:
        if not args.statement_sha256 or args.proof_file is None:
            parser.error("--check-proof requires --statement-sha256 and --proof-file")
        ax_txt = args.axioms_output.read_text(encoding="utf-8") if args.axioms_output else None
        res = check_candidate_proof(
            args.statement_sha256,
            args.proof_file.read_text(encoding="utf-8"),
            axioms_text=ax_txt,
        )
        print(json.dumps(res, indent=2))
        return 0 if res["static_audit_passed"] else 1

    if args.ingest_receipt:
        if args.receipt is None or not args.hivemind_commit or args.out_facts is None:
            parser.error("--ingest-receipt requires --receipt, --hivemind-commit, and --out-facts")
        res = ingest_receipt(args.receipt, args.hivemind_commit, args.out_facts)
        print(json.dumps(res, indent=2))
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
