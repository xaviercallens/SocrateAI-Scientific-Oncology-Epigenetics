#!/usr/bin/env python3
"""SKETCH (layer L1, slot l1_ml_hybrid_scaffold): simulation-based inference of the net clonal growth g from synthetic age-incidence data.

Drafted 2026-11-28 by a language model, not reviewed by a human. Tier X: a design sketch on invented data, not a result, not a ledger row.
No real data, no person, no clinical meaning.

What it does
  1. Invents a population with known (r, g, rho) and draws Poisson case counts per 5-year age band from the closed-form cumulative hazard of
     cellmodel/clonal_expansion.py (the C2 core).
  2. Rejection ABC with local-linear regression adjustment: draws (r, g) from a prior, rho fixed, simulates counts, keeps the nearest draws.
  3. Reports the g posterior and the r-g correlation (an identifiability read-out).
The same loop accepts a learned density estimator in place of the rejection step (see layers/L1_general_biology/HYBRID_ML.md).

Repair round 1 (critics' findings). The first version recovered g from data made by the same closed form with rho fixed (an inverse crime) and
its "truth inside the interval" test passes by chance about 73 percent of the time for a calibrated method. What was added:
  (a) free rho (abc(free_rho=True)), to see the identifiability of g when rho is not given;
  (b) a misspecified world (data carry a hidden age-increasing detection factor that the model lacks), reporting the coverage lost;
  (c) simulation-based calibration (SBC): truth drawn from the prior, 200 datasets, rank of the truth among posterior draws;
  (d) a null world (age-flat counts, mechanism off), where the method must not return a confident interval;
  (e) a check of the closed-form cumulative hazard against an independent Runge-Kutta solution of the Riccati equation stated in
      cellmodel/clonal_expansion.py (this checks the closed form against the stated ODE, not the ODE against biology).
What the output shows is stated in layers/L1_general_biology/HYBRID_ML.md. The narrow g interval seen with rho fixed reflects a narrow ridge
(strong negative r-g correlation), not an unidentified g.

Usage:  python3 -P sim/layers_l1_hybrid_sketch.py [--selftest]
Stdlib and numpy only.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cellmodel"))
import clonal_expansion as ce  # noqa: E402

EDGES = np.arange(30.0, 91.0, 5.0)   # age bands, years
N_PERSONS = 400_000                  # synthetic cohort size (person-years per band = N * width, no competing risk: a simplification)
RHO = 4.4e-6                         # fixed in this sketch; see HYBRID_ML.md for why freeing all three is a trap
TRUTH = dict(r=0.17, g=0.087)


def expected_counts(r, g, rho=RHO, n=None):
    """Expected cases per band, for arrays r, g (shape m) -> (m, bands). Exact core, vectorised."""
    n = N_PERSONS if n is None else n
    r, g = np.atleast_1d(r).astype(float), np.atleast_1d(g).astype(float)
    ages = np.broadcast_to(EDGES, (r.size, EDGES.size))
    H = ce.cumulative_hazard(ages, r[:, None], g[:, None], rho)
    return n * np.diff(H, axis=1)


def summary(counts):
    """Summary statistic: log of (count + 0.5), one number per band. Interpretable, no learned features."""
    return np.log(np.asarray(counts, float) + 0.5)


def abc(obs_counts, rng, n_draws=60_000, keep=0.01, free_rho=False):
    """Rejection ABC with regression adjustment. Prior: g ~ U(0.03, 0.20), log r ~ U(log 0.02, log 1.0); with free_rho, log rho ~ U(log 1e-7, log 1e-4)."""
    g = rng.uniform(0.03, 0.20, n_draws)
    r = np.exp(rng.uniform(np.log(0.02), np.log(1.0), n_draws))
    if free_rho:
        rho = np.exp(rng.uniform(np.log(1e-7), np.log(1e-4), n_draws))
        ages = np.broadcast_to(EDGES, (n_draws, EDGES.size))
        lam = N_PERSONS * np.diff(ce.cumulative_hazard(ages, r[:, None], g[:, None], rho[:, None]), axis=1)
    else:
        lam = expected_counts(r, g)
    sims = rng.poisson(lam)
    s_obs, s = summary(obs_counts), summary(sims)
    d = np.sqrt(((s - s_obs) ** 2).sum(axis=1))
    k = max(int(keep * n_draws), 50)
    idx = np.argsort(d)[:k]
    theta = np.column_stack([g[idx], np.log(r[idx])])
    X = np.column_stack([np.ones(k), s[idx] - s_obs])
    beta, *_ = np.linalg.lstsq(X, theta, rcond=None)
    adj = theta - (X[:, 1:] @ beta[1:])          # local-linear adjustment to the observed summary
    return adj[:, 0], adj[:, 1], d[idx]


def run(seed=1, obs_counts=None, **kw):
    rng = np.random.default_rng(seed)
    obs = rng.poisson(expected_counts(TRUTH["r"], TRUTH["g"])[0]) if obs_counts is None else obs_counts
    g_post, logr_post, _ = abc(obs, rng, **kw)
    # `_` holds the retained distances; the median retained distance is the misfit read-out
    lo, med, hi = np.percentile(g_post, [5, 50, 95])
    corr = float(np.corrcoef(g_post, logr_post)[0, 1])
    outside = float(np.mean((g_post < 0.03) | (g_post > 0.20)))      # adjusted draws that left the prior: a misfit flag
    return dict(median=med, lo=lo, hi=hi, corr_g_logr=corr, truth=TRUTH["g"], n_obs=int(obs.sum()), dmin=float(np.median(_)), outside=outside)


def riccati_cumulative_hazard(T, r, g, rho, steps=4000):
    """Independent check: H(T) = r * integral_0^T (-z(u)) du with dz/du = (z - p)(z - q), z(0) = 0, p, q = (-g -/+ sqrt(g^2 + 4 rho)) / 2,
    solved by classical Runge-Kutta (the equation stated in cellmodel/clonal_expansion.py, constant coefficients)."""
    s = np.sqrt(g * g + 4 * rho)
    p, q = (-g - s) / 2, (-g + s) / 2
    f = lambda z: (z - p) * (z - q)
    h = T / steps
    z, acc = 0.0, 0.0
    for _ in range(steps):
        k1 = f(z); k2 = f(z + h * k1 / 2); k3 = f(z + h * k2 / 2); k4 = f(z + h * k3)
        z_new = z + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        acc += -h * (z + z_new) / 2          # trapezoid on a smooth integrand, error O(h^2) with 4000 steps
        z = z_new
    return r * acc


def sbc(n_rep=200, seed=11, n_draws=6000, keep=0.03):
    """Simulation-based calibration of the ABC step: truth (g, r) drawn from the prior, data simulated, rank of g among the retained draws.
    Returns the 90 percent interval coverage and a chi-square statistic of the rank histogram in 5 bins."""
    rng = np.random.default_rng(seed)
    ranks, cover = [], 0
    for _ in range(n_rep):
        g0 = rng.uniform(0.03, 0.20)
        r0 = np.exp(rng.uniform(np.log(0.02), np.log(1.0)))
        obs = rng.poisson(expected_counts(r0, g0)[0])
        gp, _, _ = abc(obs, rng, n_draws=n_draws, keep=keep)
        ranks.append(float(np.mean(gp < g0)))
        lo, hi = np.percentile(gp, [5, 95])
        cover += int(lo <= g0 <= hi)
    h = np.histogram(ranks, bins=5, range=(0, 1))[0]
    chi2 = float(((h - n_rep / 5) ** 2 / (n_rep / 5)).sum())
    return cover / n_rep, chi2, h


def misspecified_obs(seed):
    """Data with a hidden detection factor rising with age (1 at age 30, 1.8 at age 90) that the fitted model does not have."""
    rng = np.random.default_rng(seed)
    lam = expected_counts(TRUTH["r"], TRUTH["g"])[0]
    mid = (EDGES[:-1] + EDGES[1:]) / 2
    return rng.poisson(lam * (1 + 0.8 * (mid - 30) / 60))


def real_size_run(target_cases=1000, seeds=range(40, 60)):
    """Repair round 2: the same ABC at a cohort size giving about `target_cases` cases in total (the order of the real E47 cancer-death sample,
    about 1,000 events), instead of about 60,000. Reports the median interval width of g and the coverage of the planted g over the seeds.
    Same simulator for data and inference (inverse crime, as in the rest of this sketch). Synthetic, tier X."""
    global N_PERSONS
    keep = N_PERSONS
    base = float(expected_counts(TRUTH["r"], TRUTH["g"], n=1)[0].sum())
    N_PERSONS = int(round(target_cases / base))
    try:
        res = [run(s) for s in seeds]
    finally:
        N_PERSONS = keep
    width = float(np.median([r["hi"] - r["lo"] for r in res]))
    cover = float(np.mean([r["lo"] <= r["truth"] <= r["hi"] for r in res]))
    return dict(n_persons=int(round(target_cases / base)), cases=float(np.mean([r["n_obs"] for r in res])), width=width, coverage=cover,
                median_of_medians=float(np.median([r["median"] for r in res])))


def selftest():
    ok = []
    # 1. the vectorised expected counts agree with the closed-form constant-parameter hazard integrated numerically
    a = np.linspace(30, 90, 6001)
    h = ce.hazard_constant(a, 0.17, 0.087, RHO)
    num = np.sum((h[1:] + h[:-1]) / 2 * np.diff(a))
    exact = float(ce.cumulative_hazard(np.array([90.0]), 0.17, 0.087, RHO)[0] - ce.cumulative_hazard(np.array([30.0]), 0.17, 0.087, RHO)[0])
    ok.append(abs(num - exact) / exact < 1e-3)
    # 1b. independent Runge-Kutta solution of the stated Riccati equation against the closed form, at three ages
    for T in (30.0, 60.0, 90.0):
        c = float(ce.cumulative_hazard(np.array([T]), 0.17, 0.087, RHO)[0])
        rk = riccati_cumulative_hazard(T, 0.17, 0.087, RHO)
        ok.append(abs(c - rk) / c < 2e-3)
    # 2. the recovery: truth inside the 90% interval and median within 0.015 on three seeds
    res = [run(s) for s in (1, 2, 3)]
    for r in res:
        print(f"seed result: g median {r['median']:.4f} [{r['lo']:.4f}, {r['hi']:.4f}] truth {r['truth']} corr(g, log r) {r['corr_g_logr']:+.2f} cases {r['n_obs']}")
    ok.append(all(r["lo"] <= r["truth"] <= r["hi"] for r in res))
    ok.append(all(abs(r["median"] - r["truth"]) < 0.015 for r in res))
    # 3. negative control: with a tiny cohort the interval must widen (the method must not claim precision it lacks)
    global N_PERSONS
    keep = N_PERSONS
    N_PERSONS = 4_000
    small = run(1)
    N_PERSONS = keep
    ok.append((small["hi"] - small["lo"]) > 1.5 * (res[0]["hi"] - res[0]["lo"]))
    print(f"small cohort interval width {small['hi'] - small['lo']:.4f} vs {res[0]['hi'] - res[0]['lo']:.4f}")
    # 4. free rho: g stays inside the prior and the interval is wider than with rho fixed (rho is not given)
    free = run(1, free_rho=True)
    print(f"free rho: g median {free['median']:.4f} [{free['lo']:.4f}, {free['hi']:.4f}] corr(g, log r) {free['corr_g_logr']:+.2f}")
    ok.append((free["hi"] - free["lo"]) >= (res[0]["hi"] - res[0]["lo"]))
    # 5. misspecified world: coverage lost relative to the well-specified runs (12 seeds each, 90 percent interval)
    rw = [run(s) for s in range(20, 32)]
    rm = [run(s, obs_counts=misspecified_obs(s)) for s in range(20, 32)]
    well = np.mean([r["lo"] <= TRUTH["g"] <= r["hi"] for r in rw])
    mis = np.mean([r["lo"] <= TRUTH["g"] <= r["hi"] for r in rm])
    dw, dm = np.median([r["dmin"] for r in rw]), np.median([r["dmin"] for r in rm])
    print(f"coverage of the true g in 12 seeds: well-specified {well:.2f}, misspecified {mis:.2f}; median retained distance {dw:.3f} vs {dm:.3f}")
    print("  reading: coverage alone is not a reliable misfit signal (the regression adjustment can widen the interval); the retained distance is")
    ok.append(dm > 1.5 * dw)                                       # the distance flags the misspecified world, modestly (see the printed ratio)
    # 6. null world: age-flat counts (mechanism off). The posterior must not be a confident small interval inside the prior.
    flat = np.random.default_rng(5).poisson(np.full(EDGES.size - 1, float(expected_counts(TRUTH["r"], TRUTH["g"])[0].mean())))
    nul = run(1, obs_counts=flat)
    print(f"null world: g median {nul['median']:.4f} [{nul['lo']:.4f}, {nul['hi']:.4f}] prior range [0.03, 0.20]")
    print(f"  null world: median retained distance {nul['dmin']:.3f} (well-specified {dw:.3f}), adjusted draws outside the prior {nul['outside']:.2f}")
    ok.append(nul["dmin"] > 3 * dw and (nul["outside"] > 0.5 or nul["hi"] - nul["lo"] > 0.02))   # flagged by distance; the interval itself is not trustworthy
    # 7. SBC: 200 datasets, coverage near 0.90 and no gross rank-histogram departure (chi-square, 4 degrees of freedom, 0.001 level = 18.5)
    cov, chi2, hist = sbc()
    print(f"SBC (200 datasets): 90 percent interval coverage {cov:.2f}, rank histogram {hist.tolist()}, chi2 {chi2:.1f}")
    ok.append(0.80 <= cov <= 0.98 and chi2 < 18.5)
    print("selftest:", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--realsize" in sys.argv:
        print(real_size_run())
        sys.exit(0)
    print("SKETCH on synthetic data, tier X, not a result.")
    print(run())
