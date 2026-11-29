#!/usr/bin/env python3
"""Unit U1 (plan and rule: results/unitval_plan.md, frozen in commit 16809a4): is the mutation burden of normal cells reported linear in age in healthy tissue.
Literature unit: it applies the frozen rule to what the sources state; it computes nothing from data.

    python3 -P sim/unitval_mutation.py --selftest
    python3 -P sim/unitval_mutation.py         # reads results/unitval_mutation_inputs.json

Implementation note written before the data were read: entries are grouped by tissue name (lower case); an entry counts only if healthy is true and the
linearity field is stated; a tissue with both a linear and a non-linear report counts as a departure.
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]


def judge(tissues):
    by = {}
    for t in tissues:
        if t.get("healthy") and t.get("linearity") in ("linear", "accelerating", "saturating"):
            by.setdefault(t["tissue"].strip().lower(), set()).add(t["linearity"])
    lin = sorted(k for k, v in by.items() if v == {"linear"})
    dep = sorted(k for k, v in by.items() if v - {"linear"})
    v = "CONTRADICTED" if dep else ("SUPPORTED" if len(lin) >= 3 else "NOT ASSESSABLE")
    return v, lin, dep


def selftest():
    T = lambda t, l, h=True: dict(tissue=t, linearity=l, healthy=h)
    ok = [judge([T("colon", "linear"), T("liver", "linear")])[0] == "NOT ASSESSABLE",
          judge([T("colon", "linear"), T("liver", "linear"), T("blood", "linear")])[0] == "SUPPORTED",
          judge([T("colon", "linear"), T("liver", "linear"), T("blood", "linear"), T("skin", "accelerating")])[0] == "CONTRADICTED",
          judge([T("colon", "linear"), T("liver", "linear"), T("blood", "linear"), T("liver", "accelerating", False)])[0] == "SUPPORTED",
          judge([T("colon", "linear"), T("Colon", "linear"), T("colon ", "linear")])[0] == "NOT ASSESSABLE",
          judge([T("colon", "not stated"), T("liver", "linear"), T("blood", "linear")])[0] == "NOT ASSESSABLE"]
    print("selftest:", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    ts = json.loads((ROOT / "results/unitval_mutation_inputs.json").read_text())["tissues"]
    for t in ts:
        print(f"  {t['tissue']} ({t.get('cell_type')}) | {t.get('rate_per_year')} {t.get('unit')} | ages {t.get('age_range')}, donors {t.get('n_donors')} | {t.get('linearity')} | healthy {t.get('healthy')} | PMID {t.get('pmid')} | {t.get('access')}")
    v, lin, dep = judge(ts)
    print(f"tissues reported linear: {len(lin)} ({', '.join(lin)})")
    print(f"healthy tissues with a reported departure: {len(dep)} ({', '.join(dep) or 'none'})")
    print("VERDICT U1 (frozen rule):", v)
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
