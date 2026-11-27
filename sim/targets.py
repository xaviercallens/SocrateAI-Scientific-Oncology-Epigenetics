#!/usr/bin/env python3
"""Published targets of the treatment track, in one place (improvement "one module for the targets", docs/AMELIORATIONS-VUE-GLOBALE.md 4.2)

    python3 -P sim/targets.py --selftest
    python3 -P sim/targets.py            # prints both rules

Two rules live here.
  V1 = program/TREATMENT-GOAL.md section 9 (fixed 2026-11-26, never edited). Kept exactly as the G-T7 scripts used it, including the +-30 %
       tolerance on two half-lives that the workflow declared.
  V2 = program/TARGETS-V2.md (written 2026-11-27 after the reading of iteration 88-90). It does not replace V1 for claims C-071 to C-074.
Every entry says where the number comes from, whether the interval is published or declared by us, and whether the number was already SEEN by the
project's model-side calculations (a seen number can calibrate or check consistency, never be a held-out test).
No data are read. No clinical claim.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Target:
    key: str
    value: float
    lo: float
    hi: float
    source: str          # PMID and what was read (abstract / full text)
    interval: str        # "published" or "declared: <how>"
    seen: bool           # already compared with a model output in this project
    note: str = ""

    def inside(self, v: float) -> bool:
        return v == v and self.lo <= v <= self.hi            # v == v is False for NaN


R20 = "PMID 32603182 (Reitsma 2020), abstract"
F13 = "PMID 23764305 (Fry 2013), abstract"
R12 = "PMID 22440946 (Rothwell 2012), abstract"
P13 = "PMID 23107252 (Pirie 2013), full text PMC3547248"

V1 = {
    "calibration": [
        Target("rem1", 81.4, 64.1, 98.2, R20, "published", True),
        Target("rem5", 57.2, 45.7, 67.3, R20, "published", True),
        Target("rem10", 36.9, 28.3, 47.9, R20, "published", True),
        Target("rem15", 26.7, 20.2, 34.3, R20, "published", True),
        Target("asp_inc3", 0.76, 0.66, 0.88, R12, "published", True, "six primary-prevention low-dose trials, 35 535 participants"),
        Target("asp_death_all", 0.85, 0.76, 0.96, R12, "published", True, "34 trials, all doses, 69 224 participants"),
    ],
    "holdout": [
        Target("halflife_u50", 6.98, 6.98 * 0.7, 6.98 * 1.3, F13, "declared: +-30 % of a point value", True, "'age' undefined in the abstract; read as age at stopping (unverified)"),
        Target("halflife_o70", 12.99, 12.99 * 0.7, 12.99 * 1.3, F13, "declared: +-30 % of a point value", True, "'age' undefined in the abstract; read as age at stopping (unverified)"),
        Target("asp_death_y5", 0.63, 0.49, 0.82, R12, "published", True, "same 34-trial set as asp_death_all"),
    ],
}


def _pirie(key, rr, lo, hi, note):
    """Share of the continuing smokers' excess, (RR - 1)/(24.0 - 1); interval = widest combination with 21.3-27.1 (declared)."""
    return Target(key, 100 * (rr - 1) / 23.0, 100 * (lo - 1) / 26.1, 100 * (hi - 1) / 20.3, P13,
                  "declared: widest combination of the two published intervals", True, note)


V2 = {
    "calibration": [
        *V1["calibration"][:4],
        Target("rem20", 19.7, 13.3, 26.4, R20, "published", True, "unused by V1; checked after the fact in iteration 88"),
        Target("halflife_all", 9.93, 9.31, 10.60, F13, "published", True,
               "overall H, analysis S1 (short-term quitters ignored); compared at the stop-age mix of the model's own design (see TARGETS-V2.md)"),
        _pirie("pirie_stop29", 1.84, 1.45, 2.34, "lung cancer mortality, UK women, mean stop age 29; attained age about 63"),
        _pirie("pirie_stop39", 3.34, 2.76, 4.03, "mean stop age 39"),
        _pirie("pirie_stop49", 5.91, 5.01, 6.97, "mean stop age 49"),
        Target("asp_inc3", 0.76, 0.66, 0.88, R12, "published", True, "own trial population: primary prevention, low dose"),
        Target("asp_death_all", 0.85, 0.76, 0.96, R12, "published", True, "own trial population: 34 trials, all doses"),
    ],
    # Held-out slots are filled ONLY from sources chosen blind (program/TARGETS-V2.md section 3) and frozen in a commit before the numbers are read.
    "holdout": [],
    "consistency": [
        Target("asp_death_y5", 0.63, 0.49, 0.82, R12, "published", True, "same trial set as asp_death_all: a consistency check, not a test"),
        _pirie("pirie_stop22", 1.56, 1.03, 2.37, "light smokers, 24 deaths: statistically unreliable per the authors"),
    ],
}

RULES = {"v1": V1, "v2": V2}


def selftest() -> int:
    ok = []
    ok.append([t.key for t in V1["calibration"]] == ["rem1", "rem5", "rem10", "rem15", "asp_inc3", "asp_death_all"])
    ok.append([t.key for t in V1["holdout"]] == ["halflife_u50", "halflife_o70", "asp_death_y5"])
    # V1 must equal what the workflow and the G-T7 scripts used (copied from .claude/workflows/gt7-mechanism-loop.js and sim/gt7_logage.py)
    wf = {"rem1": [64.1, 98.2], "rem5": [45.7, 67.3], "rem10": [28.3, 47.9], "rem15": [20.2, 34.3], "asp_inc3": [0.66, 0.88], "asp_death_all": [0.76, 0.96],
          "halflife_u50": [4.886, 9.074], "halflife_o70": [9.093, 16.887], "asp_death_y5": [0.49, 0.82]}
    allv1 = {t.key: t for t in V1["calibration"] + V1["holdout"]}
    ok.append(all(abs(allv1[k].lo - a) < 1e-3 and abs(allv1[k].hi - b) < 1e-3 for k, (a, b) in wf.items()))
    print(f"selftest (a) V1 identical to the workflow's intervals: {all(ok)}")
    p49 = next(t for t in V2["calibration"] if t.key == "pirie_stop49")
    ok.append(abs(p49.value - 21.348) < 1e-3 and abs(p49.lo - 15.364) < 1e-3 and abs(p49.hi - 29.409) < 1e-3)
    print(f"selftest (b) Pirie share at stop 49 = 21.35 (15.36-29.41) as in results/pirie_agestop_log.txt: {ok[-1]}")
    every = [t for r in RULES.values() for g in r.values() for t in g]
    ok.append(all(t.lo <= t.value <= t.hi for t in every))
    ok.append(not Target("x", 1, 0, 2, "", "", False).inside(float("nan")) and Target("x", 1, 0, 2, "", "", False).inside(2.0))
    print(f"selftest (c) every value inside its own interval; NaN never inside: {all(ok[-2:])}")
    ok.append(all(not t.seen for t in V2["holdout"]))
    print(f"selftest (d) no seen number among the V2 held-out targets: {ok[-1]}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    for name, rule in RULES.items():
        print(f"RULE {name.upper()}")
        for group, ts in rule.items():
            print(f"  {group}: {len(ts)}")
            for t in ts:
                print(f"    {t.key:15s} {t.value:8.3f} [{t.lo:7.3f}, {t.hi:7.3f}] {'seen' if t.seen else 'UNSEEN'} ; {t.interval} ; {t.source}" + (f" ; {t.note}" if t.note else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
