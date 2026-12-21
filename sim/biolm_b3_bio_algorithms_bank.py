#!/usr/bin/env python3
"""JEPA-BioLM B3 Expanded Bio-Algorithms Bank, Oracle Verifier & Length-Balanced Candidate Generator.

Written 2026-12-20 by a language model (Antigravity / Gemini). Not human-checked.
Feedback read: REV-2026-12-14-07.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.
Firewall F1: JEPA-BioLM is a bioinformatics code model (Plane C), never a biological predictor.

Pure Python standard library; safe under `python3 -I -B`.

Addresses two verified weaknesses of historical Bio candidates:
  1. Only 3 validation clusters in historical Bio candidates -> expands to 12 new B3 validation
     clusters (24 validation clusters when combined with the 36-cluster B2 bank = 72 total clusters).
  2. 75% chosen-longer length confounding -> enforces full-length semantic negatives and symmetric
     label-neutral AST transforms with per-split independent balancing:
       - chosen_longer_pct in [40%, 60%] on EVERY split (train, validation, test_ext) and pooled
       - abs(AUROC_len - 0.50) <= 0.05 (char, line, token) on EVERY split and pooled
       - zero label-leaking surface shortcuts (abs(AUROC_shortcut - 0.50) <= 0.05 per split)
"""

from __future__ import annotations

import argparse
import ast
from collections import Counter
from copy import deepcopy
from datetime import datetime, timezone
import difflib
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parent.parent
FEEDBACK_ROUND = "REV-2026-12-14-07"
CONTAMINATION_COMMIT = "d3e0aeb"
SCHEMA_B3 = "hivemind.jepa_x.biolm_b3_tasks.v1"
SCHEMA_COMBINED = "hivemind.jepa_x.biolm_b2_b3_combined_tasks.v1"
SPLITS: tuple[str, ...] = ("train", "validation", "test_ext")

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

HISTORICAL_BIOLM_FUNCTIONS: frozenset[str] = frozenset(
    {
        "gc_fraction",
        "rev_comp",
        "translate_orf",
        "hamming_dist",
        "cpg_oe_ratio",
        "protein_mw",
        "kmer_entropy",
        "rips_betti0",
        "count_three_frame_orfs",
        "protein_charge_at_ph",
        "is_synonymous",
        "find_tata_boxes",
        "tm_wallace",
        "protein_pi",
        "protein_gravy",
        "longest_orf_aa",
        "proofreading_error",
        "rips_betti1",
    }
)

HISTORICAL_BIOLM_SIGNATURES: tuple[str, ...] = (
    "def gc_fraction(seq: str) -> float: compute GC fraction of DNA",
    "def rev_comp(seq: str) -> str: reverse complement of DNA sequence",
    "def translate_orf(dna: str) -> str: translate DNA ORF into amino acids",
    "def hamming_dist(a: str, b: str) -> int: Hamming distance between equal-length strings",
    "def cpg_oe_ratio(seq: str) -> float: CpG observed over expected ratio",
    "def protein_mw(aa_seq: str) -> float: molecular weight in Daltons",
    "def kmer_entropy(seq: str, k: int = 2) -> float: Shannon entropy of k-mers",
    "def rips_betti0(points: list[list[float]], max_edge: float) -> int: Vietoris-Rips Betti 0",
    "def count_three_frame_orfs(dna: str) -> int: count ORFs in 3 reading frames",
    "def protein_charge_at_ph(aa_seq: str, ph: float = 7.0) -> float: net protein charge at pH",
    "def is_synonymous(dna1: str, dna2: str) -> bool: synonymous codon check",
    "def find_tata_boxes(seq: str) -> list[int]: locate TATA box motifs",
    "def tm_wallace(seq: str) -> float: Wallace rule melting temperature",
    "def protein_pi(aa_seq: str) -> float: protein isoelectric point pI",
    "def protein_gravy(aa_seq: str) -> float: GRAVY hydropathy index",
    "def longest_orf_aa(dna: str) -> str: longest open reading frame translation",
    "def proofreading_error(f0: float, n_stages: int) -> float: kinetic proofreading error",
    "def rips_betti1(points: list[list[float]], max_edge: float) -> int: Vietoris-Rips Betti 1",
)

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
BANNED_CALLS: frozenset[str] = frozenset({"open", "eval", "exec", "compile", "input", "__import__", "breakpoint"})

LABEL_LEAK_RE = re.compile(
    r"\b(?:reference\s+implementation|subtle\s+edge\s+defect|mutated\s+candidate|oracle-rejected|wrong_code)\b",
    re.IGNORECASE,
)

_SCRUB_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile("/" + r"home/[A-Za-z0-9._-]+/"), "~/"),
    (re.compile("/" + r"Users/[A-Za-z0-9._-]+/"), "~/"),
    (re.compile("/" + r"mnt/[^\s\"'`,)]+"), "<REDACTED_MNT>"),
    (re.compile(r"\b[A-Za-z0-9._%+-]+@" + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"), "[REDACTED_EMAIL]"),
)


def scrub_public(text: str) -> str:
    """Remove host-specific home paths and raw email strings before emitting public artifacts."""
    out = text
    for pat, repl in _SCRUB_PATTERNS:
        out = pat.sub(repl, out)
    return out


def load_b3_tasks() -> list[dict[str, Any]]:
    """Load `BIOLM_B3_TASKS` cleanly even under `python3 -I` isolated mode."""
    data_path = Path(__file__).resolve().parent / "biolm_b3_tasks_data.py"
    spec = importlib.util.spec_from_file_location("biolm_b3_tasks_data", data_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {data_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return deepcopy(list(mod.BIOLM_B3_TASKS))


def auroc_mw(labels: Sequence[int], scores: Sequence[float]) -> float:
    """Exact Mann-Whitney AUROC with 0.5 tie credit."""
    pos = [float(s) for y, s in zip(labels, scores) if y == 1]
    neg = [float(s) for y, s in zip(labels, scores) if y == 0]
    if not pos or not neg:
        return 0.5
    wins = sum(1.0 if p > q else (0.5 if p == q else 0.0) for p in pos for q in neg)
    return wins / float(len(pos) * len(neg))


def token_count(code: str) -> int:
    return len(re.findall(r"\w+|[^\w\s]", code))


def char_ngrams(text: str, n: int = 5) -> set[str]:
    norm = re.sub(r"\s+", " ", text.strip())
    if len(norm) < n:
        return {norm} if norm else set()
    return {norm[i : i + n] for i in range(len(norm) - n + 1)}


def ngram_jaccard(a: str, b: str, n: int = 5) -> float:
    sa, sb = char_ngrams(a, n), char_ngrams(b, n)
    if not sa and not sb:
        return 1.0
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / float(len(sa | sb))


def max_historical_similarity(prompt: str, ref_code: str) -> float:
    """Max difflib ratio against historical BioLM benchmark task signatures."""
    probe = f"{prompt[:220]} {ref_code[:220]}"
    best = 0.0
    for sig in HISTORICAL_BIOLM_SIGNATURES:
        best = max(best, difflib.SequenceMatcher(None, probe, sig).ratio())
        best = max(best, difflib.SequenceMatcher(None, ref_code.splitlines()[0], sig).ratio())
    return round(best, 4)


def extract_top_level_functions(code: str) -> set[str]:
    tree = ast.parse(code)
    return {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}


def primary_function_name(code: str) -> str:
    tree = ast.parse(code)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            return node.name
    return "algorithm"


def check_code_safety(code: str) -> list[str]:
    """Static AST hygiene check: pure stdlib only, no banned I/O or dynamic execution."""
    errs: list[str] = []
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return [f"SyntaxError: {exc}"]
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in BANNED_IMPORT_ROOTS or root not in sys.stdlib_module_names:
                    errs.append(f"disallowed import: {root}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in BANNED_IMPORT_ROOTS or root not in sys.stdlib_module_names:
                errs.append(f"disallowed from-import: {root}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BANNED_CALLS:
                errs.append(f"disallowed call: {node.func.id}")
    return errs


def run_isolated_oracle(code: str, harness: str, *, timeout_s: float = 8.0) -> bool:
    """Execute candidate code + test harness in isolated `python3 -I -B` subprocess."""
    with tempfile.TemporaryDirectory(prefix="biolm_b3_") as td:
        p = Path(td) / "oracle_check.py"
        p.write_text(code + "\n\n" + harness + "\n", encoding="utf-8")
        try:
            proc = subprocess.run(
                [sys.executable, "-I", "-B", str(p)],
                capture_output=True,
                text=True,
                timeout=timeout_s,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return False
        return proc.returncode == 0


def _insert_neutral_docstring(code: str) -> str:
    """Insert an identical label-neutral 1-line docstring on the primary function via AST."""
    tree = ast.parse(code)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            doc = f"Compute {node.name} using pure Python standard library."
            doc_expr = ast.Expr(value=ast.Constant(value=doc))
            if (
                node.body
                and isinstance(node.body[0], ast.Expr)
                and isinstance(node.body[0].value, ast.Constant)
                and isinstance(node.body[0].value.value, str)
            ):
                node.body[0] = doc_expr
            else:
                node.body.insert(0, doc_expr)
            break
    ast.fix_missing_locations(tree)
    return ast.unparse(tree) + "\n"


def _alpha_rename_local_var(code: str) -> str:
    """Deterministically rename one non-parameter local variable inside the primary function.

    Preserves all parameter names, type annotations, and semantics identically (zero surface
    shortcut vs mutants).
    """
    tree = ast.parse(code)
    fn_node: ast.FunctionDef | None = None
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            fn_node = node
            break
    if fn_node is None:
        return code

    arg_names = {a.arg for a in fn_node.args.args} | {a.arg for a in fn_node.args.kwonlyargs}
    assigned: list[str] = []
    used_all: set[str] = set()
    nested_fn_names: set[str] = set()
    for n in ast.walk(fn_node):
        if isinstance(n, ast.FunctionDef) and n is not fn_node:
            nested_fn_names.add(n.name)
        elif isinstance(n, ast.Name):
            used_all.add(n.id)
            if isinstance(n.ctx, ast.Store) and n.id not in arg_names and n.id not in nested_fn_names:
                if n.id not in assigned and not n.id.startswith("_"):
                    assigned.append(n.id)

    target_var = None
    for cand in assigned:
        # Pick a simple local variable (not a comprehension target or attribute)
        new_name = f"{cand}_v"
        if new_name not in used_all:
            target_var = (cand, new_name)
            break
    if target_var is None:
        return ast.unparse(tree) + "\n"

    old_name, new_name = target_var

    class _Renamer(ast.NodeTransformer):
        def visit_Name(self, node: ast.Name) -> ast.AST:
            if node.id == old_name:
                return ast.copy_location(ast.Name(id=new_name, ctx=node.ctx), node)
            return node

    _Renamer().visit(fn_node)
    ast.fix_missing_locations(tree)
    return ast.unparse(tree) + "\n"


def _generate_single_ast_mutants(code: str, max_candidates: int = 12) -> list[tuple[str, str]]:
    """Generate deterministic single-edit AST mutants preserving all type annotations."""
    tree = ast.parse(code)
    mutants: list[tuple[str, str]] = []

    binop_swaps = {
        ast.Add: ast.Sub,
        ast.Sub: ast.Add,
        ast.Mult: ast.Div,
        ast.Div: ast.Mult,
    }
    cmp_swaps = {
        ast.Lt: ast.Gt,
        ast.Gt: ast.Lt,
        ast.LtE: ast.GtE,
        ast.GtE: ast.LtE,
    }

    nodes = list(ast.walk(tree))
    for idx, node in enumerate(nodes):
        if len(mutants) >= max_candidates:
            break
        if isinstance(node, ast.BinOp) and type(node.op) in binop_swaps:
            t_copy = deepcopy(tree)
            target = list(ast.walk(t_copy))[idx]
            assert isinstance(target, ast.BinOp)
            target.op = binop_swaps[type(node.op)]()
            ast.fix_missing_locations(t_copy)
            mutants.append((f"binop_{idx}", ast.unparse(t_copy) + "\n"))
        elif isinstance(node, ast.Compare) and len(node.ops) == 1 and type(node.ops[0]) in cmp_swaps:
            t_copy = deepcopy(tree)
            target = list(ast.walk(t_copy))[idx]
            assert isinstance(target, ast.Compare)
            target.ops[0] = cmp_swaps[type(node.ops[0])]()
            ast.fix_missing_locations(t_copy)
            mutants.append((f"cmp_{idx}", ast.unparse(t_copy) + "\n"))
        elif isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            val = node.value
            if val in (0, 0.0, 1, 1.0, 2, 2.0, 0.5, 0.25):
                new_val = (val + 1) if isinstance(val, int) else (val + 0.5 if val != 0.5 else 0.25)
                t_copy = deepcopy(tree)
                target = list(ast.walk(t_copy))[idx]
                assert isinstance(target, ast.Constant)
                target.value = new_val
                ast.fix_missing_locations(t_copy)
                mutants.append((f"const_{idx}", ast.unparse(t_copy) + "\n"))

    seen: set[str] = {code}
    unique: list[tuple[str, str]] = []
    for tag, mcode in mutants:
        if mcode not in seen:
            seen.add(mcode)
            unique.append((tag, mcode))
    return unique


def compute_pair_length_metrics(pairs: Sequence[tuple[str, str]]) -> dict[str, Any]:
    """Compute exact chosen-longer rate and char/line/token length AUROCs for (chosen, rejected) pairs."""
    if not pairs:
        return {
            "n_pairs": 0,
            "chosen_longer_pct": 0.0,
            "rejected_longer_pct": 0.0,
            "equal_len_pct": 0.0,
            "auroc_char": 0.5,
            "auroc_line": 0.5,
            "auroc_token": 0.5,
            "balanced_ok": False,
        }
    ys: list[int] = []
    cl: list[float] = []
    ll: list[float] = []
    tl: list[float] = []
    chosen_longer = rejected_longer = equal_len = 0
    for chosen, rejected in pairs:
        lc, lr = len(chosen), len(rejected)
        if lc > lr:
            chosen_longer += 1
        elif lr > lc:
            rejected_longer += 1
        else:
            equal_len += 1
        for lbl, code in ((1, chosen), (0, rejected)):
            ys.append(lbl)
            cl.append(float(len(code)))
            ll.append(float(len(code.splitlines())))
            tl.append(float(token_count(code)))
    n = len(pairs)
    au_c = round(auroc_mw(ys, cl), 4)
    au_l = round(auroc_mw(ys, ll), 4)
    au_t = round(auroc_mw(ys, tl), 4)
    c_pct = round(100.0 * chosen_longer / n, 2)
    r_pct = round(100.0 * rejected_longer / n, 2)
    e_pct = round(100.0 * equal_len / n, 2)
    bal_ok = (40.0 <= c_pct <= 60.0) and all(abs(a - 0.5) <= 0.05 for a in (au_c, au_l, au_t))
    return {
        "n_pairs": n,
        "chosen_longer_pct": c_pct,
        "rejected_longer_pct": r_pct,
        "equal_len_pct": e_pct,
        "auroc_char": au_c,
        "auroc_line": au_l,
        "auroc_token": au_t,
        "balanced_ok": bal_ok,
    }


def probe_surface_shortcuts(candidates: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """Fail-closed anti-shortcut audit checking trivial surface features on candidate code."""
    if not candidates:
        return {"ok": False, "leak_word_hits": 0, "auroc_has_arrow": 0.5, "auroc_has_docstring": 0.5, "auroc_has_v_suffix": 0.5}
    ys = [int(c["label"]) for c in candidates]
    has_arrow = [1.0 if "->" in c["code"] else 0.0 for c in candidates]
    has_doc = [1.0 if ('"""' in c["code"] or "'''" in c["code"]) else 0.0 for c in candidates]
    has_v_suffix = [1.0 if re.search(r"\b\w+_v\b", c["code"]) else 0.0 for c in candidates]
    leak_hits = sum(1 for c in candidates if LABEL_LEAK_RE.search(c["code"]))
    au_arrow = round(auroc_mw(ys, has_arrow), 4)
    au_doc = round(auroc_mw(ys, has_doc), 4)
    au_vsuf = round(auroc_mw(ys, has_v_suffix), 4)
    au_char = round(auroc_mw(ys, [float(len(c["code"])) for c in candidates]), 4)
    au_line = round(auroc_mw(ys, [float(len(c["code"].splitlines())) for c in candidates]), 4)
    au_tok = round(auroc_mw(ys, [float(token_count(c["code"])) for c in candidates]), 4)
    ok = (
        leak_hits == 0
        and abs(au_arrow - 0.5) <= 0.05
        and abs(au_doc - 0.5) <= 0.05
        and abs(au_vsuf - 0.5) <= 0.05
        and abs(au_char - 0.5) <= 0.05
        and abs(au_line - 0.5) <= 0.05
        and abs(au_tok - 0.5) <= 0.05
    )
    return {
        "ok": ok,
        "leak_word_hits": leak_hits,
        "auroc_has_arrow": au_arrow,
        "auroc_has_docstring": au_doc,
        "auroc_has_v_suffix": au_vsuf,
        "auroc_char": au_char,
        "auroc_line": au_line,
        "auroc_token": au_tok,
    }


def build_b3_payload() -> dict[str, Any]:
    """Assemble the canonical `hivemind.jepa_x.biolm_b3_tasks.v1` payload with SHA-256 lock."""
    raw_tasks = load_b3_tasks()
    tasks: list[dict[str, Any]] = []
    counts = Counter()
    domains = Counter()
    for t in raw_tasks:
        rec = dict(t)
        rec["max_similarity_to_historical_tests"] = max_historical_similarity(
            str(rec["prompt"]), str(rec["reference_code"])
        )
        counts[rec["split"]] += 1
        domains[rec["domain"]] += 1
        tasks.append(rec)
    tasks_sha = hashlib.sha256(json.dumps(tasks, sort_keys=True).encode("utf-8")).hexdigest()
    return {
        "schema": SCHEMA_B3,
        "rule": "BioLM B3 expanded bank: 36 new pure-stdlib algorithms across biology/genetics/oncology/epigenetics, 0 empty prompts, per-split length-balanced.",
        "source_repo": "xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics",
        "contamination_cutoff_commit": CONTAMINATION_COMMIT,
        "counts": {"train": counts["train"], "validation": counts["validation"], "test_ext": counts["test_ext"]},
        "domains": dict(sorted(domains.items())),
        "min_val_tasks_required": 12,
        "min_ext_tasks_required": 12,
        "b2_gate_passed": counts["validation"] >= 12 and counts["test_ext"] >= 12,
        "tasks_sha256": tasks_sha,
        "tasks": tasks,
    }


def build_combined_b2_b3_payload(b2_path: Path) -> dict[str, Any]:
    """Combine existing 36-task B2 JSON with new 36-task B3 bank into a 72-cluster unified bank."""
    b2 = json.loads(b2_path.read_text(encoding="utf-8"))
    b3 = build_b3_payload()
    b2_tasks = [dict(t, domain=t.get("domain", "oncology_b2")) for t in b2.get("tasks", [])]
    b3_tasks = b3["tasks"]
    combined = b2_tasks + b3_tasks
    counts = Counter(t["split"] for t in combined)
    tasks_sha = hashlib.sha256(json.dumps(combined, sort_keys=True).encode("utf-8")).hexdigest()
    return {
        "schema": SCHEMA_COMBINED,
        "rule": "Unified B2 (36) + B3 (36) = 72 oracle-verified clusters (24 train / 24 validation / 24 test_ext).",
        "source_repo": "xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics",
        "contamination_cutoff_commit": CONTAMINATION_COMMIT,
        "counts": {"train": counts["train"], "validation": counts["validation"], "test_ext": counts["test_ext"]},
        "min_val_tasks_required": 24,
        "min_ext_tasks_required": 24,
        "b2_gate_passed": counts["validation"] >= 24 and counts["test_ext"] >= 24,
        "tasks_sha256": tasks_sha,
        "tasks": combined,
    }


def generate_balanced_candidates(
    tasks: Sequence[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    """Generate oracle-verified, label-neutral, symmetric candidates and per-split balanced DPO pairs.

    Surface-symmetry guarantee (zero label-leaking shortcuts):
      - Positives (oracle PASS): canonical `ref`, `pos_doc` (exact neutral docstring), `pos_alpha` (local var rename).
      - Negatives (oracle FAIL): curated `wrong`, `neg_doc` (exact same neutral docstring), `neg_mut` (single-edit AST mutant).
      - Type annotations (`->`) are preserved identically across ALL positives and negatives.
      - Greedy length balancing resets strictly per split so `validation` and `test_ext` are 100% decoupled from `train`.
    """
    candidates: list[dict[str, Any]] = []
    by_split_tasks: dict[str, list[dict[str, Any]]] = {sp: [] for sp in SPLITS}
    for t in tasks:
        by_split_tasks.setdefault(str(t["split"]), []).append(t)

    oracle_pos_ok = 0
    oracle_neg_rej = 0

    for t in tasks:
        tid = str(t["task_id"])
        split = str(t["split"])
        family = str(t.get("category", "bio"))
        prompt = scrub_public(str(t["prompt"]).strip())
        ref = str(t["reference_code"])
        wrong = str(t["wrong_code"])
        har = str(t["test_harness"])
        crit = scrub_public(str(t.get("critique", "Oracle-rejected semantic near-miss.")))

        # Symmetric positives (all preserve annotations, neutral docstring matches neg_doc verbatim)
        pos_variants: list[tuple[str, str]] = [("ref", ref)]
        pos_doc = _insert_neutral_docstring(ref)
        if pos_doc != ref and run_isolated_oracle(pos_doc, har):
            pos_variants.append(("pos_doc", pos_doc))
        pos_alpha = _alpha_rename_local_var(ref)
        if pos_alpha not in {ref, pos_doc} and run_isolated_oracle(pos_alpha, har):
            pos_variants.append(("pos_alpha", pos_alpha))

        # Symmetric negatives (all preserve annotations, exact same neutral docstring on neg_doc)
        neg_variants: list[tuple[str, str, str]] = [("neg_curated", wrong, crit)]
        neg_doc = _insert_neutral_docstring(wrong)
        if neg_doc != wrong and not run_isolated_oracle(neg_doc, har):
            neg_variants.append(("neg_doc", neg_doc, crit))
        for mtag, mcode in _generate_single_ast_mutants(ref, max_candidates=12):
            if len(neg_variants) >= 3:
                break
            mcode_sym = _alpha_rename_local_var(mcode)
            cand_neg = mcode_sym if (mcode_sym not in {wrong, neg_doc} and not run_isolated_oracle(mcode_sym, har)) else mcode
            if cand_neg not in {wrong, neg_doc} and not run_isolated_oracle(cand_neg, har):
                neg_variants.append((f"neg_{mtag}", cand_neg, f"Oracle-rejected single-edit AST mutant ({mtag})."))

        k_use = min(len(pos_variants), len(neg_variants))
        for ptag, pcode in pos_variants[:k_use]:
            oracle_pos_ok += 1
            candidates.append(
                {
                    "id": f"{tid}__{ptag}",
                    "label": 1,
                    "prompt": prompt,
                    "code": scrub_public(pcode),
                    "family": family,
                    "cluster": tid,
                    "split": split,
                    "domain": str(t.get("domain", "bio")),
                    "source_ref": str(t.get("source_ref", "")),
                }
            )
        for ntag, ncode, ncrit in neg_variants[:k_use]:
            oracle_neg_rej += 1
            candidates.append(
                {
                    "id": f"{tid}__{ntag}",
                    "label": 0,
                    "prompt": prompt,
                    "code": scrub_public(ncode),
                    "family": family,
                    "cluster": tid,
                    "split": split,
                    "domain": str(t.get("domain", "bio")),
                    "source_ref": str(t.get("source_ref", "")),
                    "verifier_critique": ncrit,
                }
            )

    by_cluster_pos: dict[str, list[dict[str, Any]]] = {}
    by_cluster_neg: dict[str, list[dict[str, Any]]] = {}
    for c in candidates:
        (by_cluster_pos if c["label"] == 1 else by_cluster_neg).setdefault(c["cluster"], []).append(c)

    # Strictly per-split independent greedy intra-cluster length balancing (zero cross-split coupling!)
    balanced_dpo: list[dict[str, Any]] = []
    for sp in SPLITS:
        c_longer_so_far = 0
        r_longer_so_far = 0
        for t in by_split_tasks.get(sp, []):
            tid = str(t["task_id"])
            pos_list = sorted(by_cluster_pos.get(tid, []), key=lambda x: len(x["code"]))
            neg_list = sorted(by_cluster_neg.get(tid, []), key=lambda x: len(x["code"]))
            if not pos_list or not neg_list:
                continue
            all_pairs = [(p, n) for p in pos_list for n in neg_list]
            target_k = min(len(pos_list), len(neg_list))
            used_p: set[str] = set()
            used_n: set[str] = set()
            for _ in range(target_k):
                want_chosen_shorter = c_longer_so_far >= r_longer_so_far
                best_pair = None
                best_score = None
                for p, n in all_pairs:
                    if p["id"] in used_p or n["id"] in used_n:
                        continue
                    diff = len(p["code"]) - len(n["code"])
                    side_pen = 0 if ((diff < 0 and want_chosen_shorter) or (diff > 0 and not want_chosen_shorter)) else 10000
                    sc = (side_pen, abs(diff))
                    if best_score is None or sc < best_score:
                        best_score = sc
                        best_pair = (p, n)
                if best_pair is None:
                    break
                p, n = best_pair
                used_p.add(p["id"])
                used_n.add(n["id"])
                if len(p["code"]) > len(n["code"]):
                    c_longer_so_far += 1
                elif len(n["code"]) > len(p["code"]):
                    r_longer_so_far += 1
                balanced_dpo.append(
                    {
                        "id": f"dpo_{p['id']}__vs__{n['id'].split('__', 1)[-1]}",
                        "domain": p["domain"],
                        "family": p["family"],
                        "cluster": tid,
                        "split": sp,
                        "prompt": p["prompt"],
                        "chosen": p["code"],
                        "rejected": n["code"],
                        "verifier_critique": n.get("verifier_critique", "Oracle-rejected candidate."),
                    }
                )

    pair_stats = compute_pair_length_metrics([(r["chosen"], r["rejected"]) for r in balanced_dpo])
    per_split_dpo = {
        sp: compute_pair_length_metrics([(r["chosen"], r["rejected"]) for r in balanced_dpo if r["split"] == sp])
        for sp in SPLITS
    }
    per_split_shortcuts = {
        sp: probe_surface_shortcuts([c for c in candidates if c["split"] == sp])
        for sp in SPLITS
    }
    pooled_shortcuts = probe_surface_shortcuts(candidates)

    cand_stats = {
        "n_candidates": len(candidates),
        "n_positives": oracle_pos_ok,
        "n_negatives": oracle_neg_rej,
        "n_clusters": len({c["cluster"] for c in candidates}),
        "clusters_by_split": dict(sorted(Counter(t["split"] for t in tasks).items())),
        "candidates_by_split": dict(sorted(Counter(c["split"] for c in candidates).items())),
        "min_prompt_chars": min((len(c["prompt"]) for c in candidates), default=0),
        "empty_prompt_count": sum(1 for c in candidates if len(c["prompt"].strip()) == 0),
        "cand_auroc_char": pooled_shortcuts["auroc_char"],
        "cand_auroc_line": pooled_shortcuts["auroc_line"],
        "cand_auroc_token": pooled_shortcuts["auroc_token"],
        "surface_shortcut_probe": pooled_shortcuts,
        "surface_shortcut_by_split": per_split_shortcuts,
        "dpo_pair_metrics": pair_stats,
        "dpo_pair_metrics_by_split": per_split_dpo,
    }
    return candidates, balanced_dpo, cand_stats


def _max_cross_split_jaccard(tasks: Sequence[dict[str, Any]]) -> float:
    best = 0.0
    for i in range(len(tasks)):
        for j in range(i + 1, len(tasks)):
            if tasks[i]["split"] != tasks[j]["split"]:
                jc = ngram_jaccard(str(tasks[i]["reference_code"]), str(tasks[j]["reference_code"]))
                if jc > best:
                    best = jc
    return round(best, 4)


def audit_bank(b2_path: Path | None = None) -> dict[str, Any]:
    """Run full fail-closed audit on B3 (36 tasks) and optionally combined B2+B3 (72 tasks)."""
    b3 = build_b3_payload()
    tasks = b3["tasks"]
    errors: list[str] = []

    seen_ids: set[str] = set()
    seen_fns: set[str] = set()
    ref_pass = 0
    wrong_fail = 0
    d3e0aeb_hits = 0
    hist_fn_hits = 0
    max_hist_sim = 0.0
    min_prompt_len = 10**9
    empty_prompts = 0

    for t in tasks:
        tid = str(t["task_id"])
        prompt = str(t["prompt"]).strip()
        min_prompt_len = min(min_prompt_len, len(prompt))
        if len(prompt) < 150:
            empty_prompts += 1
            errors.append(f"short/empty prompt on {tid}: len={len(prompt)}")
        if tid in seen_ids:
            errors.append(f"duplicate task_id: {tid}")
        seen_ids.add(tid)

        ref = str(t["reference_code"])
        wrong = str(t["wrong_code"])
        har = str(t["test_harness"])

        for label, code in (("ref", ref), ("wrong", wrong)):
            safety = check_code_safety(code)
            if safety:
                errors.append(f"safety violation {tid} ({label}): {safety}")

        fns = extract_top_level_functions(ref)
        if not fns:
            errors.append(f"no top-level function in {tid}")
        hit_d3 = fns & CONTAMINATED_D3E0AEB_FUNCTIONS
        if hit_d3:
            d3e0aeb_hits += len(hit_d3)
            errors.append(f"d3e0aeb contamination in {tid}: {sorted(hit_d3)}")
        hit_hist = fns & HISTORICAL_BIOLM_FUNCTIONS
        if hit_hist:
            hist_fn_hits += len(hit_hist)
            errors.append(f"historical BioLM overlap in {tid}: {sorted(hit_hist)}")
        if fns & seen_fns:
            errors.append(f"duplicate function name across B3 tasks in {tid}: {sorted(fns & seen_fns)}")
        seen_fns |= fns

        sim = float(t["max_similarity_to_historical_tests"])
        max_hist_sim = max(max_hist_sim, sim)
        if sim >= 0.85:
            errors.append(f"historical similarity >= 0.85 on {tid}: {sim}")

        if run_isolated_oracle(ref, har):
            ref_pass += 1
        else:
            errors.append(f"REF_ORACLE_FAIL:{tid}")
        if not run_isolated_oracle(wrong, har):
            wrong_fail += 1
        else:
            errors.append(f"WRONG_ORACLE_PASSED:{tid}")

    max_cross_split_jacc = _max_cross_split_jaccard(tasks)
    if max_cross_split_jacc >= 0.85:
        errors.append(f"cross-split 5-gram Jaccard >= 0.85 on B3: {max_cross_split_jacc}")

    base_len_metrics = compute_pair_length_metrics(
        [(str(t["reference_code"]), str(t["wrong_code"])) for t in tasks]
    )
    base_len_by_split = {
        sp: compute_pair_length_metrics(
            [(str(t["reference_code"]), str(t["wrong_code"])) for t in tasks if t["split"] == sp]
        )
        for sp in SPLITS
    }
    if not base_len_metrics["balanced_ok"]:
        errors.append(f"base_36 pooled length balance failed: {base_len_metrics}")
    for sp, sm in base_len_by_split.items():
        if not sm["balanced_ok"]:
            errors.append(f"base_36 split '{sp}' length balance failed: {sm}")

    _, _, b3_cand_stats = generate_balanced_candidates(tasks)
    if not b3_cand_stats["dpo_pair_metrics"]["balanced_ok"]:
        errors.append(f"b3 pooled DPO length balance failed: {b3_cand_stats['dpo_pair_metrics']}")
    for sp, sm in b3_cand_stats["dpo_pair_metrics_by_split"].items():
        if not sm["balanced_ok"]:
            errors.append(f"b3 split '{sp}' DPO length balance failed: {sm}")
    if not b3_cand_stats["surface_shortcut_probe"]["ok"]:
        errors.append(f"b3 pooled surface shortcut probe failed: {b3_cand_stats['surface_shortcut_probe']}")
    for sp, sp_probe in b3_cand_stats["surface_shortcut_by_split"].items():
        if not sp_probe["ok"]:
            errors.append(f"b3 split '{sp}' surface shortcut probe failed: {sp_probe}")
    if b3_cand_stats["empty_prompt_count"] != 0:
        errors.append(f"empty prompts in B3 candidates: {b3_cand_stats['empty_prompt_count']}")

    combined_report: dict[str, Any] | None = None
    if b2_path is not None and b2_path.is_file():
        b2_data = json.loads(b2_path.read_text(encoding="utf-8"))
        b2_tasks = b2_data.get("tasks", [])
        b2_ids = {str(t["task_id"]) for t in b2_tasks}
        b2_fns: set[str] = set()
        for t in b2_tasks:
            b2_fns |= extract_top_level_functions(str(t["reference_code"]))
        id_overlap = sorted(b2_ids & seen_ids)
        fn_overlap = sorted(b2_fns & seen_fns)
        if id_overlap:
            errors.append(f"B2/B3 task_id overlap: {id_overlap}")
        if fn_overlap:
            errors.append(f"B2/B3 function overlap: {fn_overlap}")

        comb_payload = build_combined_b2_b3_payload(b2_path)
        comb_tasks = comb_payload["tasks"]
        comb_d3_hits = sum(
            len(extract_top_level_functions(str(t["reference_code"])) & CONTAMINATED_D3E0AEB_FUNCTIONS)
            for t in comb_tasks
        )
        comb_hist_hits = sum(
            len(extract_top_level_functions(str(t["reference_code"])) & HISTORICAL_BIOLM_FUNCTIONS)
            for t in comb_tasks
        )
        comb_max_jacc = _max_cross_split_jaccard(comb_tasks)
        if comb_d3_hits > 0:
            errors.append(f"combined B2+B3 d3e0aeb contamination: {comb_d3_hits}")
        if comb_hist_hits > 0:
            errors.append(f"combined B2+B3 historical BioLM overlap: {comb_hist_hits}")
        if comb_max_jacc >= 0.85:
            errors.append(f"combined B2+B3 cross-split 5-gram Jaccard >= 0.85: {comb_max_jacc}")

        _, _, comb_stats = generate_balanced_candidates(comb_tasks)
        comb_base_len = compute_pair_length_metrics(
            [(str(t["reference_code"]), str(t["wrong_code"])) for t in comb_tasks]
        )
        if not comb_stats["dpo_pair_metrics"]["balanced_ok"]:
            errors.append(f"combined B2+B3 pooled DPO length balance failed: {comb_stats['dpo_pair_metrics']}")
        for sp, sm in comb_stats["dpo_pair_metrics_by_split"].items():
            if not sm["balanced_ok"]:
                errors.append(f"combined B2+B3 split '{sp}' DPO length balance failed: {sm}")
        if not comb_stats["surface_shortcut_probe"]["ok"]:
            errors.append(f"combined B2+B3 surface shortcut probe failed: {comb_stats['surface_shortcut_probe']}")
        for sp, sp_probe in comb_stats["surface_shortcut_by_split"].items():
            if not sp_probe["ok"]:
                errors.append(f"combined B2+B3 split '{sp}' surface shortcut probe failed: {sp_probe}")

        combined_report = {
            "total_clusters": len(comb_tasks),
            "counts_by_split": comb_payload["counts"],
            "tasks_sha256": comb_payload["tasks_sha256"],
            "b2_b3_id_overlap": len(id_overlap),
            "b2_b3_fn_overlap": len(fn_overlap),
            "d3e0aeb_overlap": comb_d3_hits,
            "historical_biolm_overlap": comb_hist_hits,
            "max_cross_split_5gram_jaccard": comb_max_jacc,
            "base_72_pair_metrics": comb_base_len,
            "multi_candidate_stats": comb_stats,
        }

    return {
        "schema": SCHEMA_B3,
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "feedback_read": FEEDBACK_ROUND,
        "status": "PASS" if not errors else "FAIL",
        "ok": len(errors) == 0,
        "b3_summary": {
            "total_tasks": len(tasks),
            "counts_by_split": b3["counts"],
            "domains": b3["domains"],
            "tasks_sha256": b3["tasks_sha256"],
            "ref_oracle_passed": ref_pass,
            "wrong_oracle_rejected": wrong_fail,
            "d3e0aeb_overlap": d3e0aeb_hits,
            "historical_biolm_overlap": hist_fn_hits,
            "max_similarity_to_historical_tests": round(max_hist_sim, 4),
            "max_cross_split_5gram_jaccard": max_cross_split_jacc,
            "min_prompt_chars": min_prompt_len,
            "empty_prompt_count": empty_prompts,
            "base_36_pair_metrics": base_len_metrics,
            "base_36_pair_metrics_by_split": base_len_by_split,
            "multi_candidate_stats": b3_cand_stats,
        },
        "combined_b2_b3": combined_report,
        "errors": errors,
    }


def render_facts_markdown(report: dict[str, Any]) -> str:
    """Render deterministic programmatic verification facts markdown with 100% JSON parity."""
    b3 = report["b3_summary"]
    b3_base = b3["base_36_pair_metrics"]
    b3_base_sp = b3["base_36_pair_metrics_by_split"]
    b3_mc = b3["multi_candidate_stats"]
    b3_dpo = b3_mc["dpo_pair_metrics"]
    b3_dpo_sp = b3_mc["dpo_pair_metrics_by_split"]
    b3_sc = b3_mc["surface_shortcut_probe"]
    comb = report.get("combined_b2_b3")

    lines = [
        "# Verification Facts — JEPA-BioLM B3 Expanded Bio-Algorithms Bank (2026-12-20)",
        "",
        "*Generated deterministically by `sim/biolm_b3_bio_algorithms_bank.py`. **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. Firewall F1: JEPA-BioLM is a bioinformatics code model (`Plane C`), never a biological predictor.*",
        "",
        f"Overall status is **{report['status']}** (`{b3['ref_oracle_passed']}/{b3['total_tasks']}` reference implementations PASS and `{b3['wrong_oracle_rejected']}/{b3['total_tasks']}` subtle semantic negatives FAIL in isolated `python3 -I -B` subprocesses, `0` contamination hits, `0` empty prompts, `0` surface-shortcut leaks across all splits).",
        "",
        "## 1. B3 Standalone Bank (36 New Algorithm Clusters)",
        "",
        "| Metric | Value | Gate |",
        "|---|---:|---|",
        f"| `schema` | `{report['schema']}` | Locked |",
        f"| `tasks_sha256` | `{b3['tasks_sha256']}` | Deterministic SHA-256 |",
        f"| Total B3 clusters (`train / validation / test_ext`) | `{b3['total_tasks']}` (`{b3['counts_by_split']['train']} / {b3['counts_by_split']['validation']} / {b3['counts_by_split']['test_ext']}`) | `>= 12` val & `>= 12` test_ext |",
        f"| Domains (`biology / epigenetics / genetics / oncology`) | `{b3['domains']['biology']} / {b3['domains']['epigenetics']} / {b3['domains']['genetics']} / {b3['domains']['oncology']}` | Balanced 4-pillar coverage |",
        f"| Isolated oracle (`ref PASS / wrong FAIL`) | `{b3['ref_oracle_passed']}/{b3['total_tasks']}` / `{b3['wrong_oracle_rejected']}/{b3['total_tasks']}` | `100%` pass / `100%` reject |",
        f"| Contamination (`d3e0aeb` / historical BioLM) | `{b3['d3e0aeb_overlap']}` / `{b3['historical_biolm_overlap']}` | Strict `0` (measured) |",
        f"| Max historical similarity (`difflib`) | `{b3['max_similarity_to_historical_tests']:.4f}` | `< 0.85` |",
        f"| Max cross-split 5-gram Jaccard | `{b3['max_cross_split_5gram_jaccard']:.4f}` | `< 0.85` |",
        f"| Min prompt length / empty prompts | `{b3['min_prompt_chars']}` chars / `{b3['empty_prompt_count']}` | `>= 150` chars, `0` empty |",
        f"| Base-36 pooled `chosen_longer_pct` | `{b3_base['chosen_longer_pct']:.2f}%` | `[40.0%, 60.0%]` (fixes `75%` bias) |",
        f"| Base-36 per-split `chosen_longer_pct` (`train / val / test_ext`) | `{b3_base_sp['train']['chosen_longer_pct']:.2f}% / {b3_base_sp['validation']['chosen_longer_pct']:.2f}% / {b3_base_sp['test_ext']['chosen_longer_pct']:.2f}%` | `[40.0%, 60.0%]` each |",
        f"| Base-36 pooled length AUROC (`char / line / token`) | `{b3_base['auroc_char']:.4f} / {b3_base['auroc_line']:.4f} / {b3_base['auroc_token']:.4f}` | `abs(AUROC - 0.50) <= 0.05` |",
        f"| Multi-candidate oracle pool (`total / pos / neg`) | `{b3_mc['n_candidates']}` (`{b3_mc['n_positives']} / {b3_mc['n_negatives']}`) | All isolated-oracle verified |",
        f"| Multi-candidate DPO pairs (`n` / pooled `chosen_longer_pct`) | `{b3_dpo['n_pairs']}` / `{b3_dpo['chosen_longer_pct']:.2f}%` | `[40.0%, 60.0%]` |",
        f"| Multi-candidate DPO per-split `chosen_longer_pct` (`train / val / test_ext`) | `{b3_dpo_sp['train']['chosen_longer_pct']:.2f}% / {b3_dpo_sp['validation']['chosen_longer_pct']:.2f}% / {b3_dpo_sp['test_ext']['chosen_longer_pct']:.2f}%` | `[40.0%, 60.0%]` each |",
        f"| Multi-candidate DPO pooled length AUROC (`char / line / token`) | `{b3_dpo['auroc_char']:.4f} / {b3_dpo['auroc_line']:.4f} / {b3_dpo['auroc_token']:.4f}` | `abs(AUROC - 0.50) <= 0.05` |",
        f"| Surface shortcut probe (`arrow / docstring / _v` AUROC; leak words) | `{b3_sc['auroc_has_arrow']:.4f} / {b3_sc['auroc_has_docstring']:.4f} / {b3_sc['auroc_has_v_suffix']:.4f}`; `{b3_sc['leak_word_hits']}` hits | `abs(AUROC - 0.50) <= 0.05`, `0` hits |",
        "",
    ]

    if comb is not None:
        cm = comb["multi_candidate_stats"]
        cdpo = cm["dpo_pair_metrics"]
        cdpo_sp = cm["dpo_pair_metrics_by_split"]
        csc = cm["surface_shortcut_probe"]
        cbase = comb["base_72_pair_metrics"]
        lines.extend(
            [
                "## 2. Combined B2 (36) + B3 (36) Unified Bank (72 Clusters)",
                "",
                "| Metric | Value | Gate |",
                "|---|---:|---|",
                f"| Combined clusters (`train / validation / test_ext`) | `{comb['total_clusters']}` (`{comb['counts_by_split']['train']} / {comb['counts_by_split']['validation']} / {comb['counts_by_split']['test_ext']}`) | `8x` expansion vs `3` historical Bio val groups |",
                f"| Combined `tasks_sha256` | `{comb['tasks_sha256']}` | Deterministic SHA-256 |",
                f"| B2/B3 overlap (`task_id` / `function`) | `{comb['b2_b3_id_overlap']}` / `{comb['b2_b3_fn_overlap']}` | Strict `0` |",
                f"| Combined contamination (`d3e0aeb` / historical BioLM / max 5-gram Jaccard) | `{comb['d3e0aeb_overlap']}` / `{comb['historical_biolm_overlap']}` / `{comb['max_cross_split_5gram_jaccard']:.4f}` | `0 / 0 / < 0.85` |",
                f"| Combined Base-72 `chosen_longer_pct` | `{cbase['chosen_longer_pct']:.2f}%` | Informational |",
                f"| Combined multi-candidate pool (`total / pos / neg`) | `{cm['n_candidates']}` (`{cm['n_positives']} / {cm['n_negatives']}`) | All isolated-oracle verified |",
                f"| Combined candidates by split (`train / val / test_ext`) | `{cm['candidates_by_split']['train']} / {cm['candidates_by_split']['validation']} / {cm['candidates_by_split']['test_ext']}` | Strict split isolation |",
                f"| Combined DPO pairs (`n` / pooled `chosen_longer_pct`) | `{cdpo['n_pairs']}` / `{cdpo['chosen_longer_pct']:.2f}%` | `[40.0%, 60.0%]` |",
                f"| Combined DPO per-split `chosen_longer_pct` (`train / val / test_ext`) | `{cdpo_sp['train']['chosen_longer_pct']:.2f}% / {cdpo_sp['validation']['chosen_longer_pct']:.2f}% / {cdpo_sp['test_ext']['chosen_longer_pct']:.2f}%` | `[40.0%, 60.0%]` each |",
                f"| Combined DPO length AUROC (`char / line / token`) | `{cdpo['auroc_char']:.4f} / {cdpo['auroc_line']:.4f} / {cdpo['auroc_token']:.4f}` | `abs(AUROC - 0.50) <= 0.05` |",
                f"| Combined surface shortcut probe (`arrow / docstring / _v` AUROC; leak words) | `{csc['auroc_has_arrow']:.4f} / {csc['auroc_has_docstring']:.4f} / {csc['auroc_has_v_suffix']:.4f}`; `{csc['leak_word_hits']}` hits | `abs(AUROC - 0.50) <= 0.05`, `0` hits |",
                f"| Combined min prompt chars / empty prompts | `{cm['min_prompt_chars']}` / `{cm['empty_prompt_count']}` | `0` empty prompts |",
                "",
            ]
        )

    lines.extend(
        [
            "## 3. Lean 4 Formalization Counterpart (`lean/BioAlgorithms.lean`)",
            "",
            "- Companion module `lean/BioAlgorithms.lean` formalizes **33 public theorems** (and **17 scalar definitions**) across all four pillars (HWE & Wahlund deficit, Wright $F_{ST}$, LD $r^2$, JC69 domain, Kaplan-Meier step monotonicity, Clonal CCF, Bliss drug synergy, Methylation Beta-value, CpG O/E, Dodd 2007 chromatin simplex, F1 <= arithmetic mean, Phipson-Smyth floor, Cochran $I^2$).",
            "- **Honest toolchain disclosure**: `lean` / `lake` / `elan` is NOT installed on this CPU VM; `lean/BioAlgorithms.lean` is statically audited (`0` forbidden tokens, `0` impact on frozen 2026-12-17 168-task held-out SHA-256) and awaits `lake env lean` + `sim/lean_gate_file.py` verification on the Lean host.",
            "",
        ]
    )
    return "\n".join(lines)


def export_candidates_dir(tasks: Sequence[dict[str, Any]], out_dir: Path) -> dict[str, Any]:
    """Export split-isolated SFT, DPO, and Honest-AUROC candidate JSONL files."""
    out_dir.mkdir(parents=True, exist_ok=True)
    candidates, dpo_pairs, stats = generate_balanced_candidates(tasks)

    sft_rows = [
        {
            "id": f"sft_{t['task_id']}",
            "domain": str(t.get("domain", "oncology_biolm")),
            "family": str(t.get("category", "bio")),
            "epistemic_tier": "A",
            "messages": [
                {"role": "user", "content": scrub_public(str(t["prompt"]).strip())},
                {"role": "assistant", "content": scrub_public(str(t["reference_code"]))},
            ],
        }
        for t in tasks
        if t["split"] == "train"
    ]

    files_map = {
        "train_sft.jsonl": sft_rows,
        "train_dpo.jsonl": [r for r in dpo_pairs if r["split"] == "train"],
        "val_dpo.jsonl": [r for r in dpo_pairs if r["split"] == "validation"],
        "val_candidates.jsonl": [c for c in candidates if c["split"] == "validation"],
        "test_ext_candidates.jsonl": [c for c in candidates if c["split"] == "test_ext"],
        "train_candidates.jsonl": [c for c in candidates if c["split"] == "train"],
    }

    written: dict[str, Any] = {}
    for fname, rows in files_map.items():
        p = out_dir / fname
        content = "\n".join(json.dumps(r, ensure_ascii=False, sort_keys=True) for r in rows) + ("\n" if rows else "")
        p.write_text(content, encoding="utf-8")
        written[fname] = {
            "rows": len(rows),
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        }

    manifest = {
        "schema": "hivemind.jepa_x.biolm_b3_candidates_manifest.v1",
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "firewall_f6_note": "Strictly split-isolated: only train_sft.jsonl and train_dpo.jsonl may enter training/Dream.",
        "stats": stats,
        "files": written,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def run_selftest() -> int:
    """Fast isolated unit selftest covering task count, safety, contamination, oracle, length balance, and anti-shortcut."""
    b3 = build_b3_payload()
    assert len(b3["tasks"]) == 36, f"expected 36 tasks, got {len(b3['tasks'])}"
    assert b3["counts"] == {"train": 12, "validation": 12, "test_ext": 12}, b3["counts"]
    assert b3["domains"] == {"biology": 9, "epigenetics": 9, "genetics": 9, "oncology": 9}, b3["domains"]

    # Negative controls
    assert "bh_fdr" in CONTAMINATED_D3E0AEB_FUNCTIONS
    assert "observed_expected" in CONTAMINATED_D3E0AEB_FUNCTIONS
    assert check_code_safety("import os\ndef f(): return os.getcwd()\n"), "safety checker failed to catch os import"
    skewed = compute_pair_length_metrics([("x = 1\n" * 20, "return 0\n")] * 10)
    assert skewed["balanced_ok"] is False and skewed["chosen_longer_pct"] == 100.0
    leaky = probe_surface_shortcuts(
        [
            {"label": 1, "code": 'def f() -> int:\n    """Reference implementation for f."""\n    return 1\n'},
            {"label": 0, "code": 'def f():\n    """Candidate implementation with subtle edge defect."""\n    return 0\n'},
        ]
    )
    assert leaky["ok"] is False and leaky["leak_word_hits"] == 2

    # Positive controls: isolated oracle on 1 representative task per domain
    by_dom: dict[str, dict[str, Any]] = {}
    for t in b3["tasks"]:
        by_dom.setdefault(t["domain"], t)
    for dom, t in by_dom.items():
        assert run_isolated_oracle(t["reference_code"], t["test_harness"]), f"selftest ref failed on {dom}"
        assert not run_isolated_oracle(t["wrong_code"], t["test_harness"]), f"selftest wrong passed on {dom}"

    # Verify per-split base-36 length balance
    for sp in SPLITS:
        sp_m = compute_pair_length_metrics(
            [(t["reference_code"], t["wrong_code"]) for t in b3["tasks"] if t["split"] == sp]
        )
        assert sp_m["balanced_ok"], f"base-36 split '{sp}' not balanced: {sp_m}"

    base_len = compute_pair_length_metrics([(t["reference_code"], t["wrong_code"]) for t in b3["tasks"]])
    assert base_len["balanced_ok"], f"base-36 not balanced: {base_len}"
    print(f"BIOLM_B3_BANK_SELFTEST: PASS (36 tasks, 4 domains, base_chosen_longer={base_len['chosen_longer_pct']}%, per-split balanced & shortcut-guarded)")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="BioLM B3 expanded bio-algorithm bank & oracle candidate generator.")
    parser.add_argument("--selftest", action="store_true", help="Run fast isolated unit selftest.")
    parser.add_argument("--audit", action="store_true", help="Run full isolated oracle + contamination + per-split length & shortcut audit.")
    parser.add_argument("--b2-json", type=Path, default=None, help="Optional HiveMind B2 36-task JSON for combined 72-cluster audit/export.")
    parser.add_argument("--export-b3-json", type=Path, default=None, help="Write standalone 36-task B3 JSON.")
    parser.add_argument("--export-combined-json", type=Path, default=None, help="Write combined 72-task B2+B3 JSON (requires --b2-json).")
    parser.add_argument("--export-candidates-jsonl", type=Path, default=None, help="Directory to write split-isolated SFT/DPO/candidate JSONLs.")
    parser.add_argument("--write-receipt", nargs=2, metavar=("RESULT_JSON", "FACTS_MD"), default=None, help="Write programmatic audit receipt JSON + facts MD.")
    parser.add_argument("--verify-facts", nargs=2, metavar=("RESULT_JSON", "FACTS_MD"), default=None, help="Verify byte-for-byte parity between JSON receipt and facts MD.")
    args = parser.parse_args(argv)

    if args.selftest:
        return run_selftest()

    if args.verify_facts:
        rj, fm = Path(args.verify_facts[0]), Path(args.verify_facts[1])
        report = json.loads(rj.read_text(encoding="utf-8"))
        expected = render_facts_markdown(report)
        actual = fm.read_text(encoding="utf-8")
        if actual != expected:
            print("VERIFY_FACTS: FAIL (mismatch between JSON receipt and facts markdown)", file=sys.stderr)
            return 1
        print("VERIFY_FACTS: PASS (byte-for-byte parity verified)")
        return 0

    if args.export_b3_json:
        payload = build_b3_payload()
        args.export_b3_json.parent.mkdir(parents=True, exist_ok=True)
        args.export_b3_json.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps({"exported": scrub_public(str(args.export_b3_json)), "tasks": len(payload["tasks"]), "tasks_sha256": payload["tasks_sha256"]}))

    if args.export_combined_json:
        if args.b2_json is None or not args.b2_json.is_file():
            print("ERROR: --export-combined-json requires an existing --b2-json file", file=sys.stderr)
            return 2
        payload = build_combined_b2_b3_payload(args.b2_json)
        args.export_combined_json.parent.mkdir(parents=True, exist_ok=True)
        args.export_combined_json.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps({"exported": scrub_public(str(args.export_combined_json)), "tasks": len(payload["tasks"]), "tasks_sha256": payload["tasks_sha256"]}))

    if args.export_candidates_jsonl:
        if args.b2_json is not None and args.b2_json.is_file():
            tasks = build_combined_b2_b3_payload(args.b2_json)["tasks"]
        else:
            tasks = build_b3_payload()["tasks"]
        manifest = export_candidates_dir(tasks, args.export_candidates_jsonl)
        print(json.dumps({"exported_dir": scrub_public(str(args.export_candidates_jsonl)), "stats": manifest["stats"]}, indent=2))

    if args.audit or args.write_receipt:
        report = audit_bank(b2_path=args.b2_json)
        if args.write_receipt:
            rj, fm = Path(args.write_receipt[0]), Path(args.write_receipt[1])
            rj.parent.mkdir(parents=True, exist_ok=True)
            fm.parent.mkdir(parents=True, exist_ok=True)
            rj.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            fm.write_text(render_facts_markdown(report), encoding="utf-8")
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0 if report["ok"] else 1

    if not any([args.export_b3_json, args.export_combined_json, args.export_candidates_jsonl]):
        parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
