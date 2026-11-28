#!/usr/bin/env python3
"""S3h: age-dependent aspirin effect on clone growth (plan and rule: results/s3h_age_effect_plan.md, frozen in commit b4995a6).

    python3 -P sim/s3h_age_effect.py --selftest
    python3 -P sim/s3h_age_effect.py --round3a      # or --round3b
Promotion multiplier exp(-c w(s)), w(s) = 1/(1+exp((s-A0)/2)) at attained age s; engine of sim/s3c_colon.py with co_scalar wrapped.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parent))
import s3c_colon as C

A0S = (65.0, 70.0, 75.0, 80.0)
_orig = C.co_scalar
_state = {"A0": None}


def w(s, A0):
    return 1.0 / (1.0 + np.exp((s - A0) / 2.0))


def _wrapped(on, base, slot, mult, s):
    if _state["A0"] is None:
        return _orig(on, base, slot, mult, s)
    return _orig(on, base, slot, mult ** w(float(s), _state["A0"]), s)


C.co_scalar = _wrapped


def ratio(base, des, A0, c, a, b, **kw):
    _state["A0"] = A0
    try:
        return C.cohort_ratio(base, des, "promotion", c, a, b, **kw)
    finally:
        _state["A0"] = None


def calibrate(base, des, A0, tgt):
    g = lambda c: ratio(base, des, A0, c, 0, 17.5) - tgt
    return brentq(g, 1e-4, 8.0) if g(8.0) < 0 else float("nan")


def selftest():
    ok = []
    base = {"male": (1e-3, 0.15, 1e-6), "female": (8e-4, 0.15, 1e-6)}
    des = dict(mean=55.0, amin=45.0, male=0.5, ttreat=9.0)
    ok.append(abs(ratio(base, des, 1e4, 0.7, 10, 17.5) - C.cohort_ratio(base, des, "promotion", 0.7, 10, 17.5)) < 1e-9)
    ok.append(abs(w(70.0, 70.0) - 0.5) < 1e-12 and w(40.0, 70.0) > 0.999 and w(100.0, 70.0) < 1e-6)
    ok.append(abs(ratio(base, des, 70.0, 0.0, 0, 15) - 1) < 1e-9)
    c = calibrate(base, des, 70.0, 0.80)
    ok.append(abs(ratio(base, des, 70.0, c, 0, 17.5) - 0.80) < 1e-6)
    ok.append(ratio(base, dict(mean=75.0, amin=70.0, male=0.5, ttreat=5.0), 65.0, 1.0, 0, 8) > ratio(base, dict(mean=75.0, amin=70.0, male=0.5, ttreat=5.0), 90.0, 1.0, 0, 8))
    print("selftest (large A0 equals engine; w shape; c=0 gives 1; exact calibration; a younger A0 weakens the effect at 70+):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    S = C.seer(); base = {}
    print(f"VARIANT {C.VAR}: base fit as in s3c_colon.py (accepted in C-085)")
    for sx in ("male", "female"):
        ages, rates = S[sx]
        keep = ages >= 55 if C.VAR == "a" else ~((ages > 50) & (ages < 55))
        p, err, _ = C.fit_sex(ages[keep], rates[keep]); base[sx] = p
        print(f"  {sx}: max |log error| {err:.3f} {'OK' if err < 0.15 else 'FAIL'}")
    W, A, SEEN = C.DESIGN["WHS"], C.DESIGN["ASPREE"], C.SEEN
    ins = lambda v, k: SEEN[k]["lo"] <= v <= SEEN[k]["hi"]
    print("\nREADS per A0 (WHS overall calibrated to 0.80; seen numbers, not a test): WHS after 10 y 0.58 (0.42-0.80); ASPREE-XT 1.01 (0.84-1.21)")
    passing = []
    for A0 in A0S:
        c = calibrate(base, W, A0, 0.80)
        if c != c:
            print(f"  A0 {A0:.0f}: 0.80 not reachable"); continue
        early = ratio(base, W, A0, c, 0, 10); w10 = ratio(base, W, A0, c, 10, 17.5); ax = ratio(base, A, A0, c, 0, 8.6)
        ok1, ok2 = ins(w10, "WHS_after10"), ins(ax, "ASPREE_XT")
        if ok1 and ok2:
            passing.append(A0)
        sens = []
        for lab, tgt, Wd in (("cal 0.67", 0.67, W), ("cal 0.97", 0.97, W), ("10 y aspirin", 0.80, {**W, "ttreat": 10.0}), ("min age 40", 0.80, {**W, "amin": 40.0, "mean": 55.0}), ("min age 50", 0.80, {**W, "amin": 50.0})):
            cs = calibrate(base, Wd, A0, tgt)
            if cs != cs:
                sens.append(f"{lab}: n/a"); continue
            wv = ratio(base, Wd, A0, cs, 10, 17.5); xv = ratio(base, A, A0, cs, 0, 8.6)
            sens.append(f"{lab}: WHS>10 {wv:.3f} ({'in' if ins(wv, 'WHS_after10') else 'out'}), ASPREE {xv:.3f} ({'in' if ins(xv, 'ASPREE_XT') else 'out'})")
        print(f"  A0 {A0:.0f}: multiplier at full weight {np.exp(-c):.3f}; WHS years 0-10 {early:.3f}; WHS after 10 y {w10:.3f} inside {ok1}; ASPREE-XT {ax:.3f} inside {ok2}{' (by construction: A0 <= 70)' if A0 <= 70 else ''}")
        print("     sensitivity: " + "; ".join(sens))
    print("  rivals: constant effect late 0.80 (inside the WHS>10 CI at its upper end only); no effect 1.0 (outside).")
    print("\nVERDICT per rule: A0 values passing both reads:", passing or "none")
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
