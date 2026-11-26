#!/usr/bin/env python3
"""G-T2, step 1 of the P0 preflight: what model C2 predicts for the decay of the smoking excess after stopping.

    python3 -P sim/gt2_prediction.py --selftest
    python3 -P sim/gt2_prediction.py > results/gt2_prediction_log.txt

Deterministic: closed-form hazard of E17's model with the fitted numbers of E21 (g 0.088, smoking x exp(0.219) = 1.245 on g) and the
pooled free fit (g 0.0906) as a sensitivity. No data are read and no outcome. Smoking from age 20 to the stop age; hazard at stop age + k
for a former smoker, a continuing smoker and a never smoker, same sex, same covariates (they cancel). "Share of the excess remaining"
= (RR_former - 1) / (RR_current - 1), the published scale (Reitsma 2020, PMID 32603182). Recomputes the "x2.05, x1.84" of the docs
(not found in any log). Not a statement about any person.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402

START_AGE, KS = 20.0, (0, 1, 5, 10, 15, 20)
STOPS = (40.0, 50.0, 60.0)
PUBLISHED = {1: 81.4, 5: 57.2, 10: 36.9, 15: 26.7}


def D_of(s0, s1, n=1):
    return {"s0": np.full(n, s0), "s1": np.full(n, s1), "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}


def haz(th, age, s0, s1, lag):
    return float(C.hazard(th, np.array([age]), D_of(s0, s1), lag)[0])


def rr(th, age, stop, lag):
    never = haz(th, age, 0.0, 0.0, lag)
    cur = haz(th, age, START_AGE, age, lag)
    form = haz(th, age, START_AGE, stop, lag)
    return form / never, cur / never


def table(th, lag, out):
    out(f"  {'stop age':>8} {'k':>3} {'RR former':>10} {'RR current':>11} {'share remaining %':>18}")
    res = {}
    for stop in STOPS:
        for k in KS:
            f, c = rr(th, stop + k, stop, lag)
            share = 100 * (f - 1) / (c - 1) if c > 1.0 + 1e-9 else float("nan")
            res[(stop, k)] = (f, c, share)
            out(f"  {stop:8.0f} {k:3d} {f:10.3f} {c:11.3f} {share:18.1f}")
    return res


def selftest():
    th = P.truth(0.088)
    f0, c0 = rr(th, 60.0, 60.0, 5.0)
    th0 = th.copy(); th0[9] = 0.0
    n_ok = abs(rr(th0, 60.0, 50.0, 5.0)[1] - 1.0) < 1e-9          # no smoking effect: ratio is 1
    sh = [(rr(th, 50.0 + k, 50.0, 5.0)[0] - 1) / (rr(th, 50.0 + k, 50.0, 5.0)[1] - 1) for k in (0, 1, 5, 10, 20)]
    mono = all(a >= b - 1e-9 for a, b in zip(sh, sh[1:])) and abs(sh[0] - 1) < 1e-9 and 0 <= sh[-1] <= 1
    perm = th.copy(); perm[9] = 0.5
    ok = [n_ok, mono, c0 > 1.0, f0 == c0]
    print("PASS" if all(ok) else f"FAIL {ok}")
    return all(ok)


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    out = print
    out("G-T2 STEP 1 — WHAT MODEL C2 PREDICTS FOR THE DECAY OF THE SMOKING EXCESS AFTER STOPPING (deterministic; no data, no outcome)")
    out("  smoking from age 20; promotion multiplied while smoking; death after a fixed lag; share of excess = (RR former - 1)/(RR current - 1)")
    out(f"  published (lung cancer, PMID 32603182): remaining at 1, 5, 10, 15 years: {PUBLISHED}")
    keep = {}
    for name, g in (("E21 fit g 0.088", 0.088), ("pooled free fit g 0.0906", 0.0906)):
        th = P.truth(0.088)
        if g != 0.088:
            th = P.with_g(th, g)
        for lag in (3.0, 5.0, 8.0):
            out(f"\n{name} ; lag {lag:.0f} years ; smoking factor on g = {np.exp(th[9]):.3f}")
            keep[(name, lag)] = table(th, lag, out)
    base = keep[("E21 fit g 0.088", 5.0)]
    out("\nCHECK OF THE DOCS FIGURES (never found in any log): rate ratio of a current smoker at 60 against a never smoker, and of a former smoker 10 years after stopping at 50")
    out(f"  current smoker at 60 (smoking from 20): x{rr(P.truth(0.088), 60.0, 60.0, 5.0)[1]:.2f}  (docs: x2.05)")
    out(f"  stopped at 50, age 60: x{base[(50.0, 10)][0]:.2f}  (docs: x1.84)")
    out("\nSUMMARY AT LAG 5, E21 fit: share remaining at 10 years, by stop age: " +
        " ; ".join(f"{int(s)}: {base[(s, 10)][2]:.1f} %" for s in STOPS) + "  (published 36.9 %, interval 28.3 to 47.9)")
    inside = [s for s in STOPS if 28.3 <= base[(s, 10)][2] <= 47.9]
    out(f"  stop ages with the 10-year share inside the published interval: {inside if inside else 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
