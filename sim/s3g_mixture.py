#!/usr/bin/env python3
"""S3g: responder mixture on the colorectal engine (plan and rule: results/s3g_mixture_plan.md, frozen in commit 4232241).

    python3 -P sim/s3g_mixture.py --selftest
    python3 -P sim/s3g_mixture.py --round3a      # or --round3b
R(window) = (1 - f) + f * R_resp(c, window); R_resp = promotion-slot cohort ratio of sim/s3c_colon.py (base not refitted).
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parent))
import s3c_colon as C

FS = (0.25, 0.50, 0.75, 1.00)


def R(base, des, f, c, a, b, **kw):
    return (1 - f) + f * C.cohort_ratio(base, des, "promotion", c, a, b, **kw)


def calibrate(base, des, f, tgt):
    g = lambda c: R(base, des, f, c, 0, 17.5) - tgt
    return brentq(g, 1e-4, 8.0) if g(8.0) < 0 else float("nan")


def selftest():
    ok = []
    base = {"male": (1e-3, 0.15, 1e-6), "female": (8e-4, 0.15, 1e-6)}
    des = dict(mean=55.0, amin=45.0, male=0.5, ttreat=9.0)
    ok.append(abs(R(base, des, 1.0, 0.7, 10, 17.5) - C.cohort_ratio(base, des, "promotion", 0.7, 10, 17.5)) < 1e-12)
    ok.append(all(abs(R(base, des, f, 0.0, 0, 15) - 1) < 1e-9 for f in FS))
    ok.append(abs(R(base, des, 0.5, 1.0, 0, 15, ttreat=0.0) - 1) < 1e-9)
    ok.append(R(base, des, 0.25, 0.7, 0, 15) > R(base, des, 0.75, 0.7, 0, 15))
    c = calibrate(base, des, 0.5, 0.80)
    ok.append(abs(R(base, des, 0.5, c, 0, 17.5) - 0.80) < 1e-6)
    ok.append(calibrate(base, des, 0.1, 0.80) != calibrate(base, des, 0.1, 0.80))    # f 0.1 cannot reach 0.80 (NaN)
    print("selftest (f=1 equals engine; c=0 gives 1; zero years gives 1; monotone in f; exact calibration; f=0.1 unreachable):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    S = C.seer()
    base = {}
    print(f"VARIANT {C.VAR}: base fit as in s3c_colon.py (accepted in C-085)")
    for sx in ("male", "female"):
        ages, rates = S[sx]
        keep = ages >= 55 if C.VAR == "a" else ~((ages > 50) & (ages < 55))
        p, err, _ = C.fit_sex(ages[keep], rates[keep])
        base[sx] = p
        print(f"  {sx}: max |log error| {err:.3f} {'OK' if err < 0.15 else 'FAIL'}")
    W, A, SEEN = C.DESIGN["WHS"], C.DESIGN["ASPREE"], C.SEEN
    ins = lambda v, k: SEEN[k]["lo"] <= v <= SEEN[k]["hi"]
    print("\nREADS per f (WHS overall calibrated to 0.80; seen numbers, not a test): WHS after 10 y published 0.58 (0.42-0.80); ASPREE-XT 1.01 (0.84-1.21)")
    passing = []
    for f in FS:
        c = calibrate(base, W, f, 0.80)
        if c != c:
            print(f"  f {f:.2f}: 0.80 not reachable"); continue
        early = R(base, W, f, c, 0, 10); w10 = R(base, W, f, c, 10, 17.5); ax = R(base, A, f, c, 0, 8.6)
        ok1, ok2 = ins(w10, "WHS_after10"), ins(ax, "ASPREE_XT")
        if ok1 and ok2:
            passing.append(f)
        sens = []
        for lab, tgt, Wd in (("cal 0.67", 0.67, W), ("cal 0.97", 0.97, W), ("10 y aspirin", 0.80, {**W, "ttreat": 10.0}), ("min age 40", 0.80, {**W, "amin": 40.0, "mean": 55.0}), ("min age 50", 0.80, {**W, "amin": 50.0})):
            cs = calibrate(base, Wd, f, tgt)
            if cs != cs:
                sens.append(f"{lab}: n/a"); continue
            w = R(base, Wd, f, cs, 10, 17.5); x = R(base, A, f, cs, 0, 8.6)
            sens.append(f"{lab}: WHS>10 {w:.3f} ({'in' if ins(w, 'WHS_after10') else 'out'}), ASPREE {x:.3f} ({'in' if ins(x, 'ASPREE_XT') else 'out'})")
        print(f"  f {f:.2f}: responder multiplier {np.exp(-c):.3f}; WHS years 0-10 {early:.3f}; WHS after 10 y {w10:.3f} inside {ok1}; ASPREE-XT {ax:.3f} inside {ok2}")
        print("     sensitivity: " + "; ".join(sens))
    print("  rivals: constant effect late 0.80 (inside the WHS>10 CI at its upper end only); no effect 1.0 (outside).")
    print("\nVERDICT per rule: f values passing both reads:", passing or "none")
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
