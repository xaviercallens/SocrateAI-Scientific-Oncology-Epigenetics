#!/usr/bin/env python3
"""Exploratory check of the frozen G-T7 forms against an OPEN target by age at stopping (Pirie et al. 2013, PMID 23107252, PMC3547248)

    python3 -P sim/pirie_agestop_check.py --selftest > results/pirie_agestop_selftest.txt
    python3 -P sim/pirie_agestop_check.py > results/pirie_agestop_log.txt

Deterministic model calculation; no data and no outcome are read. Nothing is fitted: the three forms keep the numbers frozen in results/gt7_logage_log.txt
(C2 with the E21 numbers; logage beta 5.3334; constant-rate relaxation d 0.0959 per year). Hypothesis generation only; no clinical claim; not advice.

Target (full text read in PubMed Central): lung cancer MORTALITY, UK women, relative risk against never smokers during about 9 years after the 3-year resurvey,
by age at stopping. Age at stopping is defined in the article (asked at the resurvey; classes <25, 25-34, 35-44, 45-54, means 22, 29, 39, 49); mean age at
starting 17, 18, 19, 19; continuing smokers RR 24.0 (21.3-27.1), started at 19 on average.
Share of the excess remaining = (RR ex - 1) / (RR continuing - 1). Interval, declared here (not published): widest combination of the two published intervals.
Attained age: the article says the women were "mainly in their 60s" during follow-up (recruited at median 55, resurvey about 3 years later, about 9 more years):
central value 63, sensitivity 58 and 68 (rule in protocol/AMENDMENTS.md, iteration 89, written before this script was run).

Status: EXPLORATORY. The two relaxation forms are closed-form (share = w), so their values could be worked out by hand while the rule was written, and they
were; the family was chosen after earlier failures. This is a description check on a target with a defined age at stopping, not a held-out test.
Differences from the model that are not corrected: lung cancer against all-cancer death (C2), women only, lighter smoking in the early quitters (9.4 and 12.5
against about 15 cigarettes a day; C2 here has no dose), former smokers selected healthy at entry.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gt7_logage as L   # noqa: E402

BETA, DRATE = 5.3334, 0.0959
RR_CUR = (24.0, 21.3, 27.1)
START_CUR = 19.0
#         stop  start  RR    lo    hi
GROUPS = ((22.0, 17.0, 1.56, 1.03, 2.37),
          (29.0, 18.0, 1.84, 1.45, 2.34),
          (39.0, 19.0, 3.34, 2.76, 4.03),
          (49.0, 19.0, 5.91, 5.01, 6.97))
AGES = (63.0, 58.0, 68.0)


def published(g):
    """Share in percent and the declared widest interval."""
    _, _, rr, lo, hi = g
    return (100 * (rr - 1) / (RR_CUR[0] - 1), 100 * (lo - 1) / (RR_CUR[2] - 1), 100 * (hi - 1) / (RR_CUR[1] - 1))


def share_c2(T, stop, start):
    hn = float(L.h_never(T)[0])
    hc = float(L.h_c2(T, START_CUR, T)[0])
    hf = float(L.h_c2(T, start, stop)[0])
    return 100 * (hf - hn) / (hc - hn)


def share_logage(T, stop, beta=BETA):
    return 100 * float(L.w_logage(T, stop, beta))


def share_const(T, stop, d=DRATE):
    return 100 * float(L.w_const(T, stop, d))


def table(T):
    rows = []
    for g in GROUPS:
        p, lo, hi = published(g)
        vals = (share_c2(T, g[0], g[1]), share_logage(T, g[0]), share_const(T, g[0]))
        rows.append((g[0], p, lo, hi, vals, tuple(lo <= v <= hi for v in vals)))
    return rows


def selftest():
    ok = []
    p = published(GROUPS[3])
    ok.append(abs(p[0] - 100 * 4.91 / 23.0) < 1e-12 and abs(p[1] - 100 * 4.01 / 26.1) < 1e-12 and abs(p[2] - 100 * 5.97 / 20.3) < 1e-12)
    print(f"selftest (a) published share, stop 49: {p[0]:.2f} ({p[1]:.2f}-{p[2]:.2f}) = 21.35 (15.36-29.41): {ok[-1]}")
    ok.append(abs(share_c2(63.0, 63.0, 19.0) - 100) < 1e-9 and abs(share_c2(63.0, 19.0, 19.0)) < 1e-9)
    print(f"selftest (b) C2 limits: stop at the attained age gives 100 %, stop at the start age gives 0 %: {ok[-1]}")
    ok.append(abs(share_logage(63.0, 63.0) - 100) < 1e-12 and abs(share_const(49.0, 49.0) - 100) < 1e-12
              and abs(share_logage(60.0, 50.0) - 100 * (50 / 60) ** BETA) < 1e-12 and abs(share_const(60.0, 50.0) - 100 * np.exp(-10 * DRATE)) < 1e-12)
    print(f"selftest (c) relaxation forms: 100 % at the stop age; closed forms reproduced: {ok[-1]}")
    cal = L.shares_model(50.0, [10.0], L.w_logage, BETA)[0]
    ok.append(abs(cal - share_logage(60.0, 50.0)) < 1e-9 and 28.3 <= cal <= 47.9)
    print(f"selftest (d) same number as sim/gt7_logage.py on its calibration point (stop 50, 10 y): {cal:.2f} %, inside 28.3-47.9: {ok[-1]}")
    a, b = share_c2(63.0, 39.0, 19.0), share_c2(63.0, 49.0, 19.0)
    ok.append(0 < a < b < 100)
    print(f"selftest (e) C2 share rises with the age at stopping ({a:.1f} < {b:.1f}): {ok[-1]}")
    wrong = 100 * float(L.w_logage(63.0, 49.0, BETA * 1.5))                      # planted fault: a wrong beta must be detected by (d)-type equality
    ok.append(abs(wrong - share_logage(63.0, 49.0)) > 1.0)
    print(f"selftest (f) planted fault (beta x 1.5) changes the value ({wrong:.1f} against {share_logage(63.0, 49.0):.1f}): {ok[-1]}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    print("EXPLORATORY CHECK: FROZEN G-T7 FORMS AGAINST LUNG CANCER MORTALITY BY AGE AT STOPPING (Pirie et al. 2013, PMID 23107252, doi 10.1016/S0140-6736(12)61720-6)")
    print("  nothing fitted ; C2 with the E21 numbers ; logage beta 5.3334 ; constant-rate relaxation d 0.0959 per year ; no data read ; not a held-out test (see the script header)")
    print(f"  continuing smokers: RR {RR_CUR[0]} ({RR_CUR[1]}-{RR_CUR[2]}), start age {START_CUR:.0f} ; share = (RR ex - 1)/(RR continuing - 1) ; interval = widest combination (declared, not published)")
    count = {}
    for T in AGES:
        print(f"\nATTAINED AGE {T:.0f}" + (" (central)" if T == AGES[0] else " (sensitivity)"))
        print("  stop age   published share (interval)      C2           logage       constant rate")
        rows = table(T)
        for stop, p, lo, hi, v, ins in rows:
            print(f"  {stop:5.0f}      {p:6.2f} ({lo:5.2f}-{hi:5.2f})       " + "   ".join(f"{x:6.2f} {'in ' if i else 'OUT'}" for x, i in zip(v, ins)))
        count[T] = [sum(r[5][k] for r in rows) for k in range(3)]
        print(f"  inside the interval, of 4: C2 {count[T][0]} ; logage {count[T][1]} ; constant rate {count[T][2]}")
    c = count[AGES[0]]
    print("\n" + "=" * 78)
    print(f"READING (central attained age {AGES[0]:.0f}): C2 {c[0]} of 4 ; logage {c[1]} of 4 ; constant-rate relaxation {c[2]} of 4.")
    print("  A form is called 'fragile' if its count changes over the declared range 58-68: " +
          " ; ".join(f"{n} {'fragile' if len({count[T][k] for T in AGES}) > 1 else 'stable'}" for k, n in enumerate(("C2", "logage", "constant rate"))))
    print("  Exploratory, description only. Lung cancer mortality in women against a model fitted on all-cancer death; no dose; no clinical claim.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
