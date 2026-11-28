#!/usr/bin/env python3
"""S3j: subject-level risk (two groups) and detection in the adenoma compartment (plan and rule: results/s3j_frailty_detection_plan.md, frozen in commit 23a7bc3).

    python3 -P sim/s3j_frailty.py --selftest
    python3 -P sim/s3j_frailty.py --round3a
    python3 -P sim/s3j_frailty.py --round3b
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, str(Path(__file__).resolve().parent))
import s3c_colon as C
import s3d_adenoma as D

HS, KS, PDS = (0.05, 0.10, 0.20), (2, 3, 5, 8, 12), (0.7, 0.8, 0.9)


def groups(h, khi):
    klo = (1.0 - h * khi) / (1.0 - h)
    return (((1 - h), klo), (h, khi)) if klo >= 0.05 else None


def prev(base, T, q, gr, pd):
    A = D.A_of(base, T, q)
    return 1.0 - sum(w * np.exp(-pd * k * A) for w, k in gr)


def recur(base, q, gr, pd, age0=58.0):
    A0, A3 = D.A_of(base, age0, q), D.A_of(base, age0 + 3.0, q)
    post = np.array([w * (1 - np.exp(-pd * k * A0)) for w, k in gr])
    post = post / post.sum()
    return float(sum(p * (1 - np.exp(-pd * k * ((1 - pd) * A0 + A3 - A0))) for p, (w, k) in zip(post, gr)))


def fit_q(base, ages, P, gr, pd):
    f = lambda lq: max(np.abs(np.log(np.array([prev(base, T, np.exp(lq), gr, pd) for T in ages])) - np.log(P)))
    res = minimize_scalar(f, bounds=(-9, 0.0), method="bounded", options={"xatol": 1e-6})
    return float(np.exp(res.x)), float(res.fun)


def selftest():
    ok = []
    base = (1e-3, 0.1, 1e-6)
    q = 0.2
    gr = groups(0.1, 3.0)
    ok.append(abs(sum(w for w, k in gr) - 1) < 1e-12 and abs(sum(w * k for w, k in gr) - 1) < 1e-12)
    print("selftest (a) weights sum to 1 and mean multiplier is 1:", ok[-1])
    one = ((1.0, 1.0),)
    ok.append(abs(prev(base, 60.0, q, one, 1.0) - (1 - np.exp(-D.A_of(base, 60.0, q)))) < 1e-12)
    print("selftest (b) p_d = 1, no frailty gives 1 - exp(-A):", ok[-1])
    A0, A3 = D.A_of(base, 58.0, q), D.A_of(base, 61.0, q)
    ok.append(abs(recur(base, q, one, 1.0) - (1 - np.exp(-(A3 - A0)))) < 1e-12)
    print("selftest (c) p_d = 1, no frailty gives the S3d recurrence formula:", ok[-1])
    ok.append(recur(base, q, groups(0.1, 8.0), 0.8) > recur(base, q, groups(0.1, 2.0), 0.8))
    print("selftest (d) recurrence rises with k_hi:", ok[-1])
    ages = np.array([52.5, 57.5, 62.5, 67.5, 72.5, 77.5, 82.5])
    P = np.array([prev(base, T, 0.2, gr, 0.8) for T in ages])
    qq, err = fit_q(base, ages, P, gr, 0.8)
    ok.append(abs(qq - 0.2) < 1e-3 and err < 1e-3)
    print(f"selftest (e) planted q recovered: {qq:.4f}, max log error {err:.1e}: {ok[-1]}")
    ok.append(groups(0.2, 8.0) is None)
    print("selftest (f) cell with k_lo < 0.05 skipped:", ok[-1])
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    S = C.seer()
    bases = {}
    for sx in ("male", "female"):
        ages, rates = S[sx]
        keep = ages >= 55 if C.VAR == "a" else ~((ages > 50) & (ages < 55))
        bases[sx] = C.fit_sex(ages[keep], rates[keep])[0]
    print(f"VARIANT {C.VAR}: base as in s3c_colon.py, not refitted; grid h x k_hi x p_d; rule 2 prevalence < 0.40; rule 3 recurrence |log err| < 0.5 vs 0.607 and 0.493 at age 58")
    reach = []
    for h in HS:
        for khi in KS:
            gr = groups(h, khi)
            if gr is None:
                continue
            for pd in PDS:
                row, okall = [], True
                for sx in ("male", "female"):
                    pa, P = D.prev_data(sx)
                    q, e = fit_q(bases[sx], pa, P, gr, pd)
                    rs = {a0: recur(bases[sx], q, gr, pd, a0) for a0 in (55.0, 58.0, 62.0)}
                    err = max(abs(np.log(rs[58.0] / 0.607)), abs(np.log(rs[58.0] / 0.493)))
                    ok = e < 0.40 and err < 0.5
                    okall &= ok
                    row.append(f"{sx[0]}: q {q:.3g} prev err {e:.2f} R58 {rs[58.0]:.3f} (55-62: {rs[55.0]:.3f}-{rs[62.0]:.3f}) err {err:.2f} {'pass' if ok else 'fail'}")
                print(f"  h {h:.2f} k_hi {khi:>2} k_lo {gr[0][1]:.2f} p_d {pd:.1f} | " + " | ".join(row) + (" | REACHES" if okall else ""))
                if okall:
                    reach.append((h, khi, pd))
    print(f"\nCELLS reaching rule 3 in both sexes: {reach if reach else 'none'}")
    print("VERDICT:", "no cell reaches rule 3: colorectal adenoma line stops" if not reach else "reachable, not supported (free structure, assumed p_d); held-out aspirin read stays NOT RUN pending screen and P0")
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
