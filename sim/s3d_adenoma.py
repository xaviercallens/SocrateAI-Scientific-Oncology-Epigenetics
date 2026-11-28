#!/usr/bin/env python3
"""S3d: adenoma compartment (plan and rule: results/s3d_adenoma_plan.md, frozen in commit eb6261e before any adenoma number was read).

    python3 -P sim/s3d_adenoma.py --selftest
    python3 -P sim/s3d_adenoma.py --round3a      # base of variant a (ages 55+), then q fit and control-arm check
    python3 -P sim/s3d_adenoma.py --round3b

Established clone: initiated at s, alive at T. Survival S(t) = q/(1-(1-q)exp(-g t)), q = g/b. A(T) = int r(s) S(T-s) ds, P = 1-exp(-A).
Reads: SEER-fitted base (r, g, rho) from sim/s3c_colon.py (not refitted), adenoma prevalence (results/s3d_adenoma_inputs.json), control-arm 3-year
recurrence (APC placebo 0.607, PreSAP placebo 0.493; control arms only, no drug effect read).
"""
import sys, json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, str(Path(__file__).resolve().parent))
import s3c_colon as C

ROOT = C.ROOT
SG = C.SG


def surv(t, g, q):
    return q / (1.0 - (1.0 - q) * np.exp(-g * t))


def rfun(base, s):
    r0 = base[0]
    return r0 * np.exp(base[3] * (s - 50.0) / 10.0) if len(base) > 3 else r0 * np.ones_like(s)


def A_of(base, T, q, gmult=None, a0=None, ttreat=0.0, slot=None, c=0.0):
    """Expected established clones at age T; aspirin multiplies g (promotion) or r (initiation) while on, d fixed (b = g/q0 - ...)."""
    s = np.linspace(0.0, T, 1200)
    g0 = base[1]
    d = g0 * (1.0 / q - 1.0)                       # death rate implied by q at baseline
    on = (s >= a0) & (s < a0 + ttreat) if (slot is not None and ttreat > 0) else np.zeros_like(s, bool)
    r = rfun(base, s) * np.where(on & (slot == "initiation"), np.exp(-c), 1.0) if slot == "initiation" else rfun(base, s)
    # survival of a clone initiated at s to age T under piecewise g: use g at the time of initiation window average over [s, T]
    # exact piecewise-constant treatment: net growth integral G(s,T) = int g ds', S = 1/(1 + b' ...); use the closed form with
    # time-varying g via the Riccati-free identity S(T-s) = 1 / (1 + b int_s^T exp(-G(s,u)) du), b = g0 + d (birth fixed when promotion acts on b - d? see below)
    gt = g0 * np.where(on & (slot == "promotion"), np.exp(-c), 1.0) if slot == "promotion" else g0 * np.ones_like(s)
    b = g0 + d                                     # birth rate fixed; promotion lowers b? declared: d fixed, b = g + d follows g
    bt = gt + d
    cumG = np.concatenate([[0.0], np.cumsum(0.5 * (gt[1:] + gt[:-1]) * np.diff(s))])
    # branching process: S(s->T) = 1 / (1 + exp(G(s)) int_s^T d exp(-G(u)) du) with G cumulative net growth
    integrand = d * np.exp(-cumG)
    cumI = np.concatenate([[0.0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(s))])
    I_sT = cumI[-1] - cumI
    S = 1.0 / (1.0 + np.exp(cumG) * I_sT)
    return float(np.trapz(r * S, s))


def prev_data(sex):
    d = json.loads((ROOT / "results/s3d_adenoma_inputs.json").read_text())["prevalence_by_age_sex"]
    ages = d["age_groups"]
    mid = {"50-54": 52.5, "55-59": 57.5, "60-64": 62.5, "65-69": 67.5, "70-74": 72.5, "75-79": 77.5, "80-84": 82.5, "85+": 87.5}
    key = "adenoma_pct_men" if sex == "male" else "adenoma_pct_women"
    keep = [(mid[a], v / 100.0) for a, v in zip(ages, d[key]) if a in mid]
    return np.array([k[0] for k in keep]), np.array([k[1] for k in keep])


def fit_q(base, ages, P):
    f = lambda lq: max(np.abs(np.log(1 - np.exp(-np.array([A_of(base, T, np.exp(lq)) for T in ages]))) - np.log(P))) if True else 0
    res = minimize_scalar(f, bounds=(-9, 0.0), method="bounded", options={"xatol": 1e-6})
    return float(np.exp(res.x)), float(res.fun)


def recur3(base, q, age0):
    """Expected new established clones in a 3-year window starting at age0 (no drug): P(at least one)."""
    return 1 - np.exp(-(A_of(base, age0 + 3.0, q) - A_of(base, age0, q)))


def selftest():
    ok = []
    base = (1e-3, 0.1, 1e-6)
    ok.append(abs(A_of(base, 60.0, 1.0) / (1e-3 * 60.0) - 1) < 1e-3)                    # q=1: S=1
    print("selftest (a) q=1 gives A = r T:", ok[-1])
    ok.append(A_of(base, 50, 0.1) < A_of(base, 70, 0.1))
    ok.append(abs(A_of(base, 60.0, 0.1, a0=40.0, ttreat=5.0, slot="promotion", c=0.0) - A_of(base, 60.0, 0.1)) < 1e-6)
    ok.append(abs(A_of(base, 60.0, 0.1, a0=40.0, ttreat=0.0, slot="promotion", c=1.0) - A_of(base, 60.0, 0.1)) < 1e-9)
    print("selftest (b,c,d) monotone in age; c=0 and zero years give no change:", all(ok[-3:]))
    ok.append(A_of(base, 60.0, 0.1, a0=50.0, ttreat=5.0, slot="promotion", c=1.0) < A_of(base, 60.0, 0.1))
    print("selftest (e) promotion lowers the established count:", ok[-1])
    ages = np.array([52.5, 57.5, 62.5, 67.5, 72.5, 77.5, 82.5])
    P = 1 - np.exp(-np.array([A_of(base, T, 0.2) for T in ages]))
    q, err = fit_q(base, ages, P)
    ok.append(abs(q - 0.2) < 1e-3 and err < 1e-3)
    print(f"selftest (f) planted q recovered: {q:.4f}, max log error {err:.1e}: {ok[-1]}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    S = C.seer()
    out = {}
    print(f"VARIANT {C.VAR}: base from SEER colorectum (as in s3c_colon.py), q fitted to adenoma prevalence at ages 50+ (rule 2: max |log error| < 0.40)")
    stop = False
    for sx in ("male", "female"):
        ages, rates = S[sx]
        keep = ages >= 55 if C.VAR == "a" else ~((ages > 50) & (ages < 55))
        base, err, _ = C.fit_sex(ages[keep], rates[keep])
        pa, P = prev_data(sx)
        q, e = fit_q(base, pa, P)
        pred = 1 - np.exp(-np.array([A_of(base, T, q) for T in pa]))
        ok = e < 0.40
        stop |= not ok
        print(f"  {sx}: q {q:.4g} (d/g {1/q - 1:.3g}); max |log error| {e:.3f} {'OK' if ok else 'FAIL'}; observed {np.round(P, 3).tolist()}; fitted {np.round(pred, 3).tolist()}")
        out[sx] = (base, q, ok)
    print("\nRULE 3 control-arm check (new established clones in 3 years, no drug; observed placebo recurrence APC 0.607, PreSAP 0.493; mean age not found, 58 with sensitivity 55-62)")
    for sx in ("male", "female"):
        base, q, ok = out[sx]
        row = {a0: recur3(base, q, a0) for a0 in (55.0, 58.0, 62.0)}
        err = max(abs(np.log(row[58.0] / 0.607)), abs(np.log(row[58.0] / 0.493)))
        print(f"  {sx}: P(new in 3 y) at 55/58/62: " + ", ".join(f"{v:.3f}" for v in row.values()) + f"; max |log error| vs the two placebo values at 58: {err:.2f} ({'passes' if err < 0.5 else 'fails'} the 0.5 rule)")
    print("\nVERDICT:", "base q fit not accepted: stop" if stop else "q fit accepted; rule 3 decides whether the held-out read may run (see lines above)")
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
