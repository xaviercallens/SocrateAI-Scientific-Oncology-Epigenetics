#!/usr/bin/env python3
"""Design-only screen before a P0 preflight: would the pooled NHANES sample see a constant-rate relaxation of the smoking excess in former smokers?

    OMP_NUM_THREADS=1 PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/constrelax_screen.py POOL_DIR > results/constrelax_screen_log.txt
    python3 -P sim/constrelax_screen.py --selftest

Reads the design only (e47_threshold_preflight.design; no death is used). Expected deaths among former smokers 10 or more years after stopping, under
C2 (E21 numbers) and under h_f = h_n + exp(-d (T - A)) (h_c - h_n) with d = 0.0837 per year (frozen, results/v2_round1_fit_log.txt), r scaled to equal
total expected deaths, exactly as sim/logage_preflight.py does for logage (beta 5.3334, reproduced here as a check).
Rule (protocol/AMENDMENTS.md iteration 93, before the run): z = (E_C2 - E_alt)/sqrt(E_C2) in that group. logage had z_logage and power 0.70.
If z <= z_logage: the full preflight is forecast NOT REGISTRABLE and is not run. If z > z_logage: run the full preflight. No clinical claim.
"""
import os, sys
from pathlib import Path
os.environ.setdefault("ELENCHUS_ZERO_FIX", "1")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np                      # noqa: E402
import cell_level_model as C            # noqa: E402
import e47_threshold_preflight as P     # noqa: E402
import logage_preflight as LP           # noqa: E402

D_RATE, BETA = 0.0837, LP.BETA


def expected(th, D, wfun):
    out = C.cumrate(th, D).copy()
    f = np.isfinite(D["s1"])
    Df = LP._sub(D, f)
    n = int(f.sum())
    Dn, Dc = dict(Df), dict(Df)
    Dn["s0"], Dn["s1"] = np.full(n, np.inf), np.full(n, np.inf)
    Dc["s1"] = np.full(n, np.inf)
    b, s = C.expit(th[6]), np.exp(th[7])
    T = np.array([Df["t0"] + (Df["t1"] - Df["t0"]) * k / LP.STEPS for k in range(LP.STEPS + 1)])
    h = np.empty_like(T)
    for k in range(LP.STEPS + 1):
        hn, hc = C.hazard(th, T[k], Dn), C.hazard(th, T[k], Dc)
        h[k] = (hn + wfun(T[k], Df["s1"]) * (hc - hn)) * (1 - b * np.exp(-(T[k] - Df["t0"]) / s))
    out[f] = np.sum((h[1:] + h[:-1]) / 2 * np.diff(T, axis=0), axis=0)
    return out


W_LOG = lambda T, A: np.minimum(1.0, A / T) ** BETA
W_CON = lambda T, A: np.exp(-D_RATE * np.maximum(T - A, 0.0))


def z_of(th0, D, wfun):
    e0 = C.cumrate(th0, D)
    th1 = th0.copy()
    th1[[0, 1]] += np.log(e0.sum() / expected(th0, D, wfun).sum())
    e1 = expected(th1, D, wfun)
    late = np.isfinite(D["s1"]) & ((D["t0"] - D["s1"]) >= LP.YSQ_CUT)
    E0, E1 = e0[late].sum(), e1[late].sum()
    return E0, E1, (E0 - E1) / np.sqrt(E0)


def selftest():
    rng = np.random.default_rng(3)
    n = 3000
    t0 = rng.uniform(40, 80, n)
    s0 = np.full(n, 18.0)
    s1 = np.where(rng.random(n) < 0.5, t0 - rng.uniform(1, 25, n), np.inf)
    D = {"male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n), "s0": s0, "s1": s1, "t0": t0, "t1": t0 + 10}
    th = P.truth(0.088)
    ok = []
    a = LP.expected_alt(th, BETA, D)
    b = expected(th, D, W_LOG)
    ok.append(np.allclose(a, b, rtol=1e-10))
    print(f"selftest (a) logage expected deaths equal sim/logage_preflight.expected_alt: {ok[-1]}")
    one = expected(th, D, lambda T, A: np.ones_like(T))
    f = np.isfinite(s1)
    Dc = dict(D); Dc["s1"] = np.full(n, np.inf)
    ok.append(np.allclose(one[f], C.cumrate(th, Dc)[f], rtol=2e-3))
    print(f"selftest (b) weight 1 gives the never-stopping smoker (grid error {np.max(np.abs(one[f] / C.cumrate(th, Dc)[f] - 1)):.1e}): {ok[-1]}")
    E0, E1, z = z_of(th, D, W_CON)
    ok.append(E1 < E0 and z > 0)
    print(f"selftest (c) the constant-rate world has fewer deaths in former smokers 10+ years after stopping ({E1:.1f} < {E0:.1f}): {ok[-1]}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    D = P.design(Path(sys.argv[1]))
    th0 = P.truth(0.088)
    print("DESIGN-ONLY SCREEN: CONSTANT-RATE RELAXATION AGAINST C2 IN FORMER SMOKERS 10 OR MORE YEARS AFTER STOPPING (no death read)")
    r = {}
    for name, wf in (("logage (beta 5.3334, check: log said C2 276.2, logage 234.7)", W_LOG), (f"constant rate (d {D_RATE})", W_CON)):
        E0, E1, z = z_of(th0, D, wf)
        r[name[:6]] = z
        print(f"  {name}: expected deaths C2 {E0:.1f} ; alternative {E1:.1f} ; z = {z:.2f}")
    zl, zc = r["logage"], r["consta"]
    print("=" * 78)
    print(f"RULE: z constant {zc:.2f} {'>' if zc > zl else '<='} z logage {zl:.2f} -> " +
          ("run the full P0 preflight" if zc > zl else "full preflight forecast NOT REGISTRABLE (logage had power 0.70); not run"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
