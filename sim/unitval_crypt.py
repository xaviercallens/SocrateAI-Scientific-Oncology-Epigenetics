#!/usr/bin/env python3
"""Unit U7 (plan and rule: results/unitval_plan.md, frozen in commit 16809a4): fitted colorectal growth g (C-085) against measured expansion of mutant
crypts in normal human colon.

    python3 -P sim/unitval_crypt.py --selftest
    python3 -P sim/unitval_crypt.py            # reads results/unitval_crypt_inputs.json

Implementation notes written before the data were read (forking paths): a "mutant-crypt rate" is an entry whose genotype is not wild-type and whose
tissue is normal colon (entries from polyposis mucosa are listed separately and do not enter the range); the range is [smallest lower bound, largest
upper bound], with the point value standing for a missing bound; it is assessable with one entry that has an interval or with at least two genotypes.
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
FITTED = {"variant a men": 0.0739, "variant a women": 0.0668, "variant b men": 0.1307, "variant b women": 0.1378}   # results/s3c_colon_round3a/b_log.txt


def is_wild(e):
    return e["genotype"].strip().lower().startswith(("wild", "wt"))


def is_normal_colon(e):
    t = e.get("tissue", "").lower()
    return "normal" in t and "fap" not in t and "polyposis" not in t


def judge(rates, fitted=FITTED):
    mut = [e for e in rates if not is_wild(e) and is_normal_colon(e) and e.get("rate_per_year") is not None]
    with_iv = [e for e in mut if e.get("lo") is not None and e.get("hi") is not None]
    if not mut or (not with_iv and len({e["genotype"] for e in mut}) < 2):
        return "NOT ASSESSABLE", None, {}
    lo = min(e["lo"] if e.get("lo") is not None else e["rate_per_year"] for e in mut)
    hi = max(e["hi"] if e.get("hi") is not None else e["rate_per_year"] for e in mut)
    pos = {}
    for k, g in fitted.items():
        pos[k] = "inside" if lo <= g <= hi else ("outside by more than a factor 2" if (g < lo / 2 or g > hi * 2) else "outside within a factor 2")
    v = "PLAUSIBLE" if all(p == "inside" for p in pos.values()) else ("IMPLAUSIBLE" if any("more than" in p for p in pos.values()) else "BORDERLINE")
    return v, (lo, hi), pos


def selftest():
    E = lambda g, r, lo=None, hi=None, t="normal colon": dict(genotype=g, rate_per_year=r, lo=lo, hi=hi, tissue=t)
    ok = [judge([E("wild-type", 0.007, 0.005, 0.009)])[0] == "NOT ASSESSABLE",
          judge([E("KRAS", 0.07)])[0] == "NOT ASSESSABLE",
          judge([E("KRAS", 0.07, 0.05, 0.15)])[0] == "PLAUSIBLE",
          judge([E("KRAS", 0.05), E("STAG2", 0.08)])[0] == "BORDERLINE",
          judge([E("KRAS", 0.01, 0.005, 0.02)])[0] == "IMPLAUSIBLE",
          judge([E("KRAS", 0.6, 0.4, 0.9)])[0] == "IMPLAUSIBLE",
          judge([E("APC", 0.07, 0.05, 0.15, "FAP normal mucosa")])[0] == "NOT ASSESSABLE"]
    print("selftest:", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    rates = json.loads((ROOT / "results/unitval_crypt_inputs.json").read_text())["rates"]
    for e in rates:
        print(f"  {e['genotype']} | {e.get('what')} | {e.get('rate_per_year')} ({e.get('lo')} to {e.get('hi')}, {e.get('interval_kind')}) | {e.get('tissue')} | PMID {e.get('pmid')} | {e.get('access')}")
    v, rng, pos = judge(rates)
    wt = [e for e in rates if is_wild(e) and e.get("rate_per_year") is not None]
    print("wild-type floor: " + (", ".join(f"{e['rate_per_year']}" for e in wt) or "not retrieved"))
    if rng:
        print(f"mutant-crypt range in normal colon: {rng[0]} to {rng[1]} per year")
        for k, p in pos.items():
            print(f"  fitted g {k} {FITTED[k]}: {p}")
    print("VERDICT U7 (frozen rule):", v)
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
