#!/usr/bin/env python3
"""S3, round 1: replace the fixed 5-year lag between diagnosis and cancer death by a distribution of time to death (survival module),
and ask whether C2 with ONE multiplier on g (aspirin, calibrated on the incidence OR only) can then reach the published death ORs.

    python3 -P sim/s3_survival_aspirin.py --selftest
    python3 -P sim/s3_survival_aspirin.py > results/s3_survival_aspirin_log.txt

Plan and rule: results/s3_round1_plan.md (committed before this script was run). Deterministic, no data read.
Conventions are those of sim/gt3_aspirin_prediction.py (G-T3): the model's lag-0 malignancy rate is read as diagnosis; aspirin multiplies g by
exp(-c) from randomisation; c is calibrated on the incidence OR 0.76 from year 3 to W.
Forms (frozen in the plan):
  R0  rival: fixed lag of 5 years from diagnosis to death (G-T3 as it is).
  F1  time from diagnosis to death among fatal cases is exponential with mean m (same in both arms). m is swept, not fitted: 0 (bound), 0.5, 1, 2, 3, 5.
  F2  F1 plus a post-diagnosis factor k on the fatal fraction in the aspirin arm, k = 0.64 declared from the distant-metastasis HR (PMID 22440947,
      abstract); variant A: only cancers diagnosed after randomisation; variant B: every death in the aspirin arm after randomisation.
All aspirin numbers are SEEN (program/TARGETS-V2.md): this is a consistency read, not a held-out test. Not a statement about any person; no dose, no use.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gt3_aspirin_prediction as G   # noqa: E402

DT = 0.05
S0 = -40.0                     # incidence before randomisation feeds early deaths; ages 50-70 minus 40 stay above 10
MS = (0.0, 0.5, 1.0, 2.0, 3.0, 5.0)
K = 0.64
PUB5, PUBALL = (0.63, 0.49, 0.82), (0.85, 0.76, 0.96)


def incidence(c, W):
    """Diagnoses per DT bin (summed over sexes and ages), from S0 to W years after randomisation, both arms. Returns bin midpoints, treated, control."""
    edges = np.arange(S0, W + 1e-9, DT)
    out = {}
    for tr in (True, False):
        cumv = np.zeros(len(edges))
        for male in (0.0, 1.0):
            for i, t in enumerate(edges):
                cumv[i] += G.cum(c, male, G.AGES, t, 0.0, tr).sum()
        out[tr] = np.diff(cumv)
    return 0.5 * (edges[1:] + edges[:-1]), out[True], out[False]


def cdf(x, m, delta=None):
    """CDF of the time from diagnosis to death among fatal cases: exponential with mean m (m = 0: immediate), or a point mass at `delta`."""
    x = np.asarray(x, float)
    if delta is not None:
        return (x >= delta).astype(float)
    if m == 0:
        return (x >= 0).astype(float)
    return np.where(x > 0, 1 - np.exp(-np.maximum(x, 0) / m), 0.0)


def deaths(s, inc, a, b, m, delta=None, k=1.0, kmode=None):
    """Deaths in [a, b] years after randomisation from the diagnoses `inc` at times `s`.
    kmode None: no factor; 'A': factor k on diagnoses at s >= 0; 'B': factor k on every death (all deaths in [a, b], a >= 0)."""
    p = cdf(b - s, m, delta) - cdf(a - s, m, delta)
    w = np.ones_like(s)
    if kmode == "A":
        w = np.where(s >= 0, k, 1.0)
    elif kmode == "B":
        w = np.full_like(s, k)
    return float((inc * p * w).sum())


def death_or(c, W, a, m, delta=None, k=1.0, kmode=None, pre=None):
    s, it, ic = pre if pre is not None else incidence(c, W)
    return deaths(s, it, a, W, m, delta, k, kmode) / deaths(s, ic, a, W, m, delta)


def selftest():
    ok = []
    c = G.calibrate(0.76, 5.0, 8)
    pre = incidence(c, 8.0)
    # (a) a point mass at 5 years must give back the fixed-lag model of G-T3 (same engine, different route)
    a5, b5 = death_or(c, 8.0, 5.0, None, delta=5.0, pre=pre), G.ratio(c, 5.0, 5.0, 8.0)
    ok.append(abs(a5 - b5) < 3e-3)
    print(f"selftest (a) point mass at 5 y = fixed lag 5 of G-T3: {a5:.4f} vs {b5:.4f}: {ok[-1]}")
    # (b) m = 0 must give back the lag-0 ratio on the same window
    a0, b0 = death_or(c, 8.0, 5.0, 0.0, pre=pre), G.ratio(c, 0.0, 5.0, 8.0)
    ok.append(abs(a0 - b0) < 3e-3)
    print(f"selftest (b) m = 0 equals the incidence ratio on years 5-8: {a0:.4f} vs {b0:.4f}: {ok[-1]}")
    # (c) planted faults: no effect gives 1; k = 1 gives F1; variant B equals k x F1 exactly; a longer m moves the ratio toward 1
    p1 = incidence(1e-9, 8.0)
    ok.append(abs(death_or(1e-9, 8.0, 5.0, 2.0, pre=p1) - 1) < 1e-6)
    f1 = death_or(c, 8.0, 5.0, 2.0, pre=pre)
    ok.append(abs(death_or(c, 8.0, 5.0, 2.0, k=1.0, kmode="A", pre=pre) - f1) < 1e-12)
    ok.append(abs(death_or(c, 8.0, 5.0, 2.0, k=K, kmode="B", pre=pre) - K * f1) < 1e-9)
    ok.append(death_or(c, 8.0, 5.0, 5.0, pre=pre) > f1 > a0)
    print(f"selftest (c) no effect -> 1; k = 1 -> F1; variant B = k x F1; ordering m 0 < 2 < 5: {all(ok[-4:])}")
    # (d) the check must fail if the delta is moved (planted fault on the lag)
    ok.append(abs(death_or(c, 8.0, 5.0, None, delta=3.0, pre=pre) - b5) > 3e-3)
    print(f"selftest (d) a point mass at 3 y does NOT reproduce lag 5: {ok[-1]}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def inside(v, pub):
    return pub[1] <= v <= pub[2]


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    print("S3 ROUND 1 — SURVIVAL MODULE IN PLACE OF THE FIXED LAG, ASPIRIN AS ONE MULTIPLIER ON g (deterministic; consistency read: all numbers seen)")
    print(f"  published (PMID 22440946): death OR from year 5 {PUB5}; overall {PUBALL}. k = {K} declared (PMID 22440947 abstract).")
    res = {}
    for W in (6, 8, 10):
        c = G.calibrate(0.76, 5.0, W)
        if np.isnan(c):
            print(f"\nwindow {W}: incidence OR 0.76 not reachable (floor of the model)")
            continue
        pre = incidence(c, float(W))
        r0 = (death_or(c, W, 5.0, None, delta=5.0, pre=pre), death_or(c, W, 0.0, None, delta=5.0, pre=pre))
        print(f"\nwindow {W} y ; multiplier on g {np.exp(-c):.3f}")
        print(f"  R0 fixed lag 5    : from year 5 {r0[0]:.3f} {'IN ' if inside(r0[0], PUB5) else 'out'} ; overall {r0[1]:.3f} {'IN ' if inside(r0[1], PUBALL) else 'out'}")
        for m in MS:
            row = {}
            for tag, kw in (("F1", {}), ("F2A", {"k": K, "kmode": "A"}), ("F2B", {"k": K, "kmode": "B"})):
                d5, dall = death_or(c, W, 5.0, m, pre=pre, **kw), death_or(c, W, 0.0, m, pre=pre, **kw)
                row[tag] = (d5, dall)
            res[(W, m)] = row
            print(f"  m {m:3.1f} y : " + " ; ".join(f"{t} year5 {v[0]:.3f} {'IN ' if inside(v[0], PUB5) else 'out'} overall {v[1]:.3f} {'IN ' if inside(v[1], PUBALL) else 'out'}" for t, v in row.items()))
    # Verdicts as frozen in results/s3_round1_plan.md
    print("\nVERDICTS (rule of results/s3_round1_plan.md)")
    if (8, 0.0) in res:
        bound = res[(8, 0.0)]["F1"][0]
        reach = [m for m in MS if res[(8, m)]["F1"][0] <= PUB5[2]]
        print(f"  F1 bound (m = 0, window 8): death OR from year 5 {bound:.3f} -> " + ("F1 EXCLUDED: survival timing alone cannot reach the published interval" if bound > PUB5[2]
              else f"F1 can reach the interval for m in {reach} (largest m that reaches: {max(reach):.1f} y); an external survival source must say whether such m is realistic"))
        for tag in ("F2A", "F2B"):
            ins = [m for m in MS if inside(res[(8, m)][tag][0], PUB5) and inside(res[(8, m)][tag][1], PUBALL)]
            print(f"  {tag} (window 8): both death ORs inside for m in {ins}")
        fr = {tag: [W for W in (6, 8, 10) if (W, 2.0) in res and inside(res[(W, 2.0)][tag][0], PUB5)] for tag in ("F1", "F2A", "F2B")}
        print(f"  window sensitivity at m 2 (year-5 OR inside for windows): {fr} ; a form whose verdict changes across windows 6-10 is FRAGILE")
    print("\nNo held-out claim (all aspirin numbers are seen); no clinical claim.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
