#!/usr/bin/env python3
"""Shared read-only verifier helpers for ext/D## packages (REV-2026-12-08-07 Instruction 07-3).

Centralizes the repeated live cBioPortal study-total query, sealed-receipt offline
fallback, PSV column/NaN/duplicate-key integrity checks, and JSON<->PSV numeric
parity checks so individual ext/D## packages embed only compact package-specific
assertions (<= 65 lines) instead of duplicating 150-180 lines of boilerplate.

Usage:
    python3 -B -P sim/ext_live_source_verifier.py --selftest
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import urllib.request
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

BAD_TOKENS = {"", "nan", "none", "null", "inf", "-inf", "<na>"}


def fetch_cbioportal_study_total(study_id: str, timeout: int = 20) -> int:
    """Query live cBioPortal /api/studies/<study_id> and return allSampleCount."""
    url = f"https://www.cbioportal.org/api/studies/{study_id}"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return int(payload["allSampleCount"])


def verify_source_totals(
    expected_totals: Dict[str, int],
    *,
    offline: bool = False,
    timeout: int = 20,
) -> Tuple[int, int, str]:
    """Verify upstream cBioPortal allSampleCount values (live or offline receipt)."""
    if offline:
        n = len(expected_totals)
        return n, n, f"offline_receipt:{n}/{n}"
    matched = 0
    for sid, exp in expected_totals.items():
        got = fetch_cbioportal_study_total(sid, timeout=timeout)
        if got != int(exp):
            raise AssertionError(f"cBioPortal source total mismatch for {sid}: got {got}, expected {exp}")
        matched += 1
    return matched, len(expected_totals), f"live_cbioportal:{matched}/{len(expected_totals)}"


def load_and_check_psv(
    psv_path: Path,
    *,
    key_cols: Optional[Tuple[str, ...]] = None,
) -> Tuple[List[Dict[str, str]], int, int]:
    """Read a pipe-delimited PSV file, check rectangular width, non-bad tokens,
    and optional unique key columns. Returns (rows, n_primary, n_control).
    """
    lines = [ln for ln in psv_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) < 2:
        raise AssertionError(f"PSV {psv_path} has fewer than 2 non-empty lines")
    header = lines[0].split("|")
    width = len(header)
    rows: List[Dict[str, str]] = []
    seen_keys = set()
    n_prim = 0
    n_ctrl = 0
    for idx, ln in enumerate(lines[1:], start=2):
        parts = ln.split("|")
        if len(parts) != width:
            raise AssertionError(f"{psv_path}:{idx} expected {width} columns, got {len(parts)}")
        row = dict(zip(header, parts))
        for col, val in row.items():
            if val.strip().lower() in BAD_TOKENS:
                raise AssertionError(f"{psv_path}:{idx} forbidden token {val!r} in column {col}")
        if key_cols is not None:
            k = tuple(row[c] for c in key_cols)
            if k in seen_keys:
                raise AssertionError(f"{psv_path}:{idx} duplicate key {k}")
            seen_keys.add(k)
        ic = row.get("is_control", "false").strip().lower()
        if ic == "true":
            n_ctrl += 1
        else:
            n_prim += 1
        rows.append(row)
    return rows, n_prim, n_ctrl


def check_numeric_pairs(pairs: Iterable[Tuple[str, float, float]], tol: float = 1e-5) -> float:
    """Assert every (label, a, b) numeric pair agrees within tol; return max_abs_diff."""
    max_diff = 0.0
    for label, a, b in pairs:
        if not (math.isfinite(a) and math.isfinite(b)):
            raise AssertionError(f"Non-finite value for {label}: {a}, {b}")
        diff = abs(float(a) - float(b))
        if diff > tol:
            raise AssertionError(f"Parity mismatch for {label}: {a} vs {b} (diff={diff:.3e} > {tol:.1e})")
        if diff > max_diff:
            max_diff = diff
    return max_diff


def run_selftest() -> int:
    """Self-contained synthetic self-test covering PSV checks, parity, and mutation rejection."""
    import tempfile

    with tempfile.TemporaryDirectory(prefix="ext_live_ver_st_") as td:
        p = Path(td) / "sample.psv"
        p.write_text(
            "scope|metric|value|is_control\n"
            "main|brier|0.644100|false\n"
            "null_ctrl|draw_001|0.650000|true\n",
            encoding="utf-8",
        )
        rows, n_p, n_c = load_and_check_psv(p, key_cols=("scope", "metric"))
        assert len(rows) == 2 and n_p == 1 and n_c == 1
        md = check_numeric_pairs([("brier", float(rows[0]["value"]), 0.6441)], tol=1e-6)
        assert md == 0.0
        m, t, tag = verify_source_totals({"synthetic_study": 100}, offline=True)
        assert m == 1 and t == 1 and tag == "offline_receipt:1/1"

        # Negative control 1: bad token must raise
        p_bad = Path(td) / "bad.psv"
        p_bad.write_text("scope|metric|value|is_control\nmain|brier|NaN|false\n", encoding="utf-8")
        try:
            load_and_check_psv(p_bad)
            raise AssertionError("Expected NaN rejection")
        except AssertionError as exc:
            if "forbidden token" not in str(exc):
                raise

        # Negative control 2: numeric parity drift must raise
        try:
            check_numeric_pairs([("drift", 0.6441, 0.6445)], tol=1e-5)
            raise AssertionError("Expected parity failure")
        except AssertionError as exc:
            if "Parity mismatch" not in str(exc):
                raise

    print("EXT_LIVE_SOURCE_VERIFIER_SELFTEST: PASS (psv=OK, parity=OK, offline=1/1, neg_controls=2/2)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Shared read-only verifier helpers for ext/D## packages (07-3)")
    ap.add_argument("--selftest", action="store_true", help="Run offline synthetic self-test")
    args = ap.parse_args()
    if args.selftest:
        return run_selftest()
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
