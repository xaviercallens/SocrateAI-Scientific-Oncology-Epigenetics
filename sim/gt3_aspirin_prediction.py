#!/usr/bin/env python3
"""G-T3, step 1 of the P0 preflight: what model C2 predicts for aspirin read as ONE multiplier on clonal growth g, before any comparison is made.

    python3 -P sim/gt3_aspirin_prediction.py --selftest
    python3 -P sim/gt3_aspirin_prediction.py > results/gt3_aspirin_prediction_log.txt

Deterministic, no data. A trial population aged 50 to 70 at randomisation (uniform grid; both sexes equal weight); aspirin multiplies g by exp(-c)
from randomisation on (the promotion slot of C2, th[9] = -c, period start = randomisation age, never stopped). The model's malignancy rate (lag 0) is
the incidence; death from cancer is the same rate with the fixed lag (5 years). c is calibrated ONLY on the published incidence OR 0.76 (PMID 22440946,
from year 3 on, window 3 to W years; W = 8 as the base case, 6 and 10 as sensitivity). Everything else is a prediction: death OR over the whole window and
from year 5, the onset of the death effect, and the same for the calibration band 0.66 to 0.88. Published: death OR 0.85 (0.76-0.96) overall, 0.63 (0.49-0.82)
from year 5. Lag sweep 3, 5, 8 years. Not a statement about any person; no dose or use.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402

AGES = np.arange(50.0, 70.5, 1.0)
PUB = {"inc3": (0.76, 0.66, 0.88), "death": (0.85, 0.76, 0.96), "death5": (0.63, 0.49, 0.82)}
TH0 = P.truth(0.088)


def cum(th_c, male, ages, t, lag, treated):
    """Cumulative hazard up to t years after randomisation at age `ages` (vector), treated or not, lag as given."""
    n = len(ages)
    th = TH0.copy(); th[9] = -th_c if treated else 0.0
    D = {"s0": ages if treated else np.full(n, np.inf), "s1": np.full(n, np.inf), "male": np.full(n, male), "dose": np.zeros(n), "infl": np.zeros(n)}
    # the persons' own cumulative hazard from randomisation: H(age + t) - H(age) at the same treatment status (lag-shifted pieces handled by C.Hcum)
    H1 = C.Hcum(th, ages + t, D, lag)
    H0 = C.Hcum(th, ages, D, lag)
    return np.exp(C.eta(th, D)) * (H1 - H0)


def ratio(c, lag, t_from, t_to):
    """Ratio of expected events in [t_from, t_to] years after randomisation, treated / control, averaged over sexes and ages (sum over people)."""
    num = den = 0.0
    for male in (0.0, 1.0):
        for tr in (True, False):
            v = cum(c, male, AGES, t_to, lag, tr) - cum(c, male, AGES, t_from, lag, tr)
            if tr:
                num += v.sum()
            else:
                den += v.sum()
    return num / den


def calibrate(target, lag, W):
    f = lambda c: ratio(c, 0.0, 3.0, W) - target                              # incidence: lag 0
    return brentq(f, 1e-6, 4.5) if f(4.5) < 0 else float("nan")               # nan: no multiplier on g reaches this OR (floor of the model)


def onset(c, lag, W=15, thr=0.95):
    for y in np.arange(0.5, W, 0.5):
        if ratio(c, lag, y - 0.5, y) < thr:
            return y
    return float("nan")


def selftest():
    ok = [abs(ratio(1e-9, 5.0, 3.0, 8.0) - 1) < 1e-6]                         # no effect: ratio 1
    c = calibrate(0.76, 5.0, 8)
    ok.append(abs(ratio(c, 0.0, 3.0, 8.0) - 0.76) < 1e-6)
    ok.append(ratio(c, 5.0, 0.0, 8.0) > ratio(c, 0.0, 0.0, 8.0))               # death effect is delayed: weaker than incidence on the same window
    ok.append(np.exp(-c) < 1)
    print("PASS" if all(ok) else f"FAIL {ok}")
    return all(ok)


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    print("G-T3 STEP 1 — WHAT MODEL C2 PREDICTS FOR ASPIRIN AS ONE MULTIPLIER ON g (deterministic; calibrated on the incidence OR only; no data)")
    print(f"  population: ages {AGES[0]:.0f}-{AGES[-1]:.0f} at randomisation, both sexes; published (PMID 22440946): incidence OR {PUB['inc3']} from year 3; death OR {PUB['death']} overall; {PUB['death5']} from year 5")
    base = {}
    for W in (6, 8, 10):
        for lag in (3.0, 5.0, 8.0):
            row = []
            for tag, tgt in (("point", 0.76), ("low", 0.66), ("high", 0.88)):
                c = calibrate(tgt, lag, W)
                if np.isnan(c):
                    row.append((tag, c, float("nan"), float("nan"), float("nan")))
                    continue
                d_all, d5 = ratio(c, lag, 0.0, W), ratio(c, lag, 5.0, W)
                row.append((tag, c, d_all, d5, onset(c, lag)))
            base[(W, lag)] = row
            p, lo, hi = row
            if np.isnan(p[1]):
                print(f"\nwindow {W} y ; lag {lag:.0f} y ; incidence OR 0.76 is NOT reachable by any multiplier on g (floor of the model)")
                continue
            if np.isnan(lo[1]) or np.isnan(hi[1]):
                print(f"\nwindow {W} y ; lag {lag:.0f} y ; multiplier exp(-c) {np.exp(-p[1]):.3f} ; death OR overall {p[2]:.3f}, from year 5 {p[3]:.3f}, onset year {p[4]:.1f} ; calibration band: an end of the published incidence interval is NOT reachable")
                continue
            print(f"\nwindow {W} y ; lag {lag:.0f} y ; multiplier on g = exp(-c): {np.exp(-p[1]):.3f} (calibration band {np.exp(-lo[1]):.3f} to {np.exp(-hi[1]):.3f})")
            print(f"   death OR overall {p[2]:.3f} (band {lo[2]:.3f} to {hi[2]:.3f}) ; death OR from year 5 {p[3]:.3f} (band {lo[3]:.3f} to {hi[3]:.3f}) ; onset of the death effect (ratio < 0.95): year {p[4]:.1f}")
    p = base[(8, 5.0)][0]
    print("\nBASE CASE (window 8, lag 5): death OR from year 5 = %.3f (published 0.63, 0.49-0.82) ; overall %.3f (published 0.85, 0.76-0.96) ; onset year %.1f" % (p[3], p[2], p[4]))
    refuted = (p[4] < 2 or p[4] > 8) or not (0.49 <= p[3] <= 0.82)
    print("  refuting row of the goal file (onset under 2 or over 8 years, or year-5 OR outside 0.49-0.82): " + ("MET" if refuted else "not met"))
    lo, hi = base[(8, 5.0)][1], base[(8, 5.0)][2]
    if np.isnan(lo[3]) or np.isnan(hi[3]):
        print("  precision check: the model band cannot be built (an end of the incidence interval is not reachable): the test is not informative on this point")
        return 0
    print(f"  precision check: width of the model band on the year-5 OR {abs(lo[3] - hi[3]):.3f} against the published interval width {0.82 - 0.49:.3f} "
          + ("(narrower: informative)" if abs(lo[3] - hi[3]) < 0.33 else "(NOT narrower: uninformative whatever the model gives)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
