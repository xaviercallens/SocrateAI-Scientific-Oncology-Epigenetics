#!/usr/bin/env python3
"""E21 — compare the registered logs of E14 to E20 with the corrected rerun (protocol/PREREG-E21-zero-fix-rerun.md)

    python3 sim/zero_fix_compare.py --selftest
    python3 sim/zero_fix_compare.py > results/zero_fix/comparison_log.txt

Lists every verdict line whose verdict differs, and the sample line of each test, side by side.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "results"
TESTS = [("E14", "mechanistic_model_v2_log.txt"), ("E15", "entry_effect_model_log.txt"), ("E16", "mechanistic_model_v4_log.txt"),
         ("E17", "cell_level_model_log.txt"), ("E17 post-hoc check", "cell_level_unit_check_log.txt"), ("E18", "cell_factors_model_log.txt"),
         ("E19", "cell_weight_prostate_log.txt"), ("E19 post-hoc check", "cell_prostate_b1_check_log.txt"), ("E20", "cell_leads_model_log.txt")]
LINE = re.compile(r"^([A-Z]\d+)\b[^\n]*?(CONFIRMED|REFUTED|UNINFORMATIVE|not applicable)")


def verdicts(text):
    out = {}
    for line in text.split("\n"):
        m = LINE.match(line.strip())
        if m:
            tail = line.rsplit("):", 1)[-1] if "):" in line else line.split(":", 1)[-1]
            v = re.search(r"CONFIRMED|REFUTED|UNINFORMATIVE|not applicable", tail)
            out.setdefault(m.group(1), (v.group(0) if v else m.group(2), line.strip()))
    return out


def selftest() -> int:
    a = "A1 (delta > 0): UNINFORMATIVE\nR2 (intensity (gamma) kept by the rule): CONFIRMED\n  note CONFIRMED elsewhere\nA2 (x): not applicable (not kept)\nB4 (h, a > 0): CONFIRMED (best site: conversion)"
    b = a.replace("R2 (intensity (gamma) kept by the rule): CONFIRMED", "R2 (intensity (gamma) kept by the rule): REFUTED (not kept)")
    va, vb = verdicts(a), verdicts(b)
    ok = [len(va) == 4, va["R2"][0] == "CONFIRMED", vb["R2"][0] == "REFUTED", va["A2"][0] == "not applicable", va["B4"][0] == "CONFIRMED",
          [k for k in va if va[k][0] != vb[k][0]] == ["R2"]]
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    print("E21 — REGISTERED LOGS OF E14 TO E20 AGAINST THE CORRECTED RERUN (stored zero; results/zero_fix/)")
    total, changed = 0, 0
    for name, f in TESTS:
        old, new = (ROOT / f).read_text(), (ROOT / "zero_fix" / f).read_text()
        vo, vn = verdicts(old), verdicts(new)
        print(f"\n{name}: {len(vo)} verdict lines in the registered log, {len(vn)} in the corrected one")
        for label, text in (("registered", old), ("corrected ", new)):
            first = next((l.strip() for l in text.split("\n") if re.search(r"\d+ (adults|men)\b", l)), "")
            print(f"  {label}: {first}")
        if "post-hoc" not in name:
            total += len(vo)
        for k in sorted(set(vo) | set(vn)):
            a, b = vo.get(k, ("absent", ""))[0], vn.get(k, ("absent", ""))[0]
            if a != b:
                if "post-hoc" not in name:
                    changed += 1
                print(f"  CHANGED {k}: {a} -> {b}\n      registered: {vo.get(k, ('', ''))[1]}\n      corrected : {vn.get(k, ('', ''))[1]}")
    print(f"\nverdict lines compared: {total} ; changed: {changed}")
    print(f"Z2 (at most two verdict lines change): {'CONFIRMED' if changed <= 2 else 'REFUTED'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
