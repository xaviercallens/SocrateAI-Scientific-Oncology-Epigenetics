#!/usr/bin/env python3
"""A cheaper fit of the cell model of E17 (sim/cell_level_model.py), same likelihood, same optimum (LL.md, LL-2)

    python3 sim/cell_fast_fit.py --selftest

The likelihood of E17 is, for a person i, e_i * (eta_i + log h_i) - exp(eta_i) * C_i, where
  eta_i = intercept by sex + m * dose_i + p * inflammation_i               (four numbers, the "linear part"),
  h_i, C_i = rate at the end of follow-up and cumulated rate at eta = 0   (they depend on g, rho, b, s and the smoking
                                                                           effects only: the "cell part").
For a fixed cell part the linear part is a Poisson regression with offset log C_i: concave, solved by Newton in a few
steps without any new call to the closed form. The search then runs over the cell part alone (four or five numbers
instead of eight or nine), and the trade-off between r and g, which made the full search slow, is solved exactly.
Nothing in the model changes: `nll_full` is E17's own likelihood and the self-test compares the two optima.
"""
from __future__ import annotations

import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):      # one thread: the arrays are small, threads only cost
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402
from scipy.optimize import minimize  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C  # noqa: E402

LIN = [0, 1, 4, 5]                      # ln r women, ln r men, m, p
CELL = [2, 3, 6, 7, 9]                  # ln g, ln rho, logit b, ln s, e2 (model C2)
# optimiser settings (to be quoted in any pre-registration that uses this module)
BFGS = {"gtol": 1e-5, "maxiter": 200}
POLISH = {"maxfev": 120, "xatol": 1e-5, "fatol": 1e-6}
NEWTON_TOL, NEWTON_MAX = 1e-10, 50


def in_bounds(th):
    g, gs = np.exp(th[2]), np.exp(th[2] + th[9])
    return ((0.005 < g < 0.6) and (0.005 < gs < 0.8) and (-30 < th[3] < -1) and (-30 < th[3] + th[10] < -1)
            and abs(th[6]) <= 12 and (np.log(0.2) < th[7] < np.log(30)) and np.max(np.abs(th[8:])) <= 4)


def nll_full(th, D, lag=C.LAG):
    """E17's own negative log-likelihood (the reference)."""
    return -float(np.sum(C.contrib(th, D, lag)))


def cell_part(th, D, lag=C.LAG):
    """log h_i (with the entry factor) and C_i at eta = 0."""
    z = np.array(th, float).copy()
    z[LIN] = 0.0
    gt = 1 - C.expit(z[6]) * np.exp(-(D["t1"] - D["t0"]) / np.exp(z[7]))
    lh = np.log(np.maximum(C.hazard(z, D["t1"], D, lag) * gt, 1e-300))
    return lh, C.cumrate(z, D, lag=lag)


def design_matrix(D):
    male = D["male"] == 1
    return np.column_stack([~male, male, D["dose"], D["infl"]]).astype(float)


def linear_part(X, e, lh, Cum, beta0):
    """Newton on the concave Poisson regression with offset; returns beta and the negative log-likelihood."""
    beta = np.array(beta0, float)
    f = lambda b: -(e @ (X @ b + lh) - np.sum(np.exp(X @ b) * Cum))
    cur = f(beta)
    for _ in range(NEWTON_MAX):
        mu = np.exp(X @ beta) * Cum
        grad = X.T @ (e - mu)
        step = np.linalg.solve(X.T @ (X * mu[:, None]) + 1e-12 * np.eye(X.shape[1]), grad)
        t = 1.0
        while True:                                   # step halving keeps the ascent monotone
            new = f(beta + t * step)
            if new <= cur or t < 1e-6:
                break
            t /= 2
        beta = beta + t * step
        done = cur - new < NEWTON_TOL
        cur = new
        if done:
            break
    return beta, cur


def fit(D, cell_free, start, lag=C.LAG):
    """Maximum likelihood with the cell numbers listed in `cell_free` free (indices of E17's vector) and the linear
    part always free. `start` is a full E17 vector; fixed cell numbers keep their start value. Returns (vector, nll)."""
    X, e = design_matrix(D), D["e"]
    base = np.array(start, float).copy()
    state = {"beta": base[LIN].copy(), "n": 0}

    def profile(v):
        th = base.copy()
        th[cell_free] = v
        if not in_bounds(th):
            return 1e12
        state["n"] += 1
        lh, Cum = cell_part(th, D, lag)
        if not (np.all(np.isfinite(lh)) and np.all(np.isfinite(Cum)) and np.all(Cum > 0)):
            return 1e12
        beta, val = linear_part(X, e, lh, Cum, state["beta"])
        if not np.isfinite(val):
            return 1e12
        state["beta"] = beta
        return val

    r = minimize(profile, base[cell_free], method="BFGS", options=BFGS)
    r2 = minimize(profile, r.x, method="Nelder-Mead", options=POLISH)
    x = r2.x if r2.fun < r.fun else r.x
    th = base.copy()
    th[cell_free] = x
    lh, Cum = cell_part(th, D, lag)
    th[LIN], val = linear_part(X, e, lh, Cum, state["beta"])
    return th, val, state["n"]


def likelihood_ratio(D, g_fixed, start):
    """2 x (log-likelihood, g free) - (log-likelihood, g fixed), model C2, with the restart rule: the restricted fit
    starts from the free optimum moved to g_fixed and from `start` moved to g_fixed; if the restricted optimum is
    better than the free one, the free fit is restarted from it. Returns (ratio, free vector, restricted vector)."""
    full, nf, _ = fit(D, CELL, start)
    fixed = [i for i in CELL if i != 2]
    best = None
    for s in (full, start):
        s = np.array(s, float).copy()
        s[2] = np.log(g_fixed)
        cand = fit(D, fixed, s)
        if best is None or cand[1] < best[1]:
            best = cand
    restr, nr, _ = best
    if nr < nf:
        full, nf, _ = fit(D, CELL, restr)
    return 2 * (nr - nf), full, restr


def selftest() -> int:
    import e47_threshold_preflight as P
    ok = []
    rng = np.random.default_rng(11)
    n = 12000
    smk = rng.random(n) < 0.45
    t0 = rng.uniform(30, 80, n)
    s0 = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf)
    s1 = np.where(smk & (rng.random(n) < 0.5), s0 + rng.uniform(0, 1, n) * (t0 - s0), np.inf)
    D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n),
         "s0": s0, "s1": s1, "t0": t0, "t1": t0 + rng.uniform(5, 20, n)}
    true = P.truth(0.088)
    W = P.simulate(true, D, np.random.default_rng(2))
    # (a) the split likelihood equals E17's at an arbitrary point
    th = true.copy()
    th[[0, 4, 9]] += [0.1, -0.05, 0.07]
    lh, Cum = cell_part(th, W)
    X = design_matrix(W)
    split = -(W["e"] @ (X @ th[LIN] + lh) - np.sum(np.exp(X @ th[LIN]) * Cum))
    ref = nll_full(th, W)
    ok.append(abs(split - ref) < 1e-6 * abs(ref))
    print(f"selftest (a) split likelihood {split:.6f} ; E17 likelihood {ref:.6f}")
    # (b) same optimum as E17's own fit, free and restricted
    t = time.time()
    thf, nf, calls = fit(W, CELL, true)
    tf = time.time() - t
    t = time.time()
    ths, ns = P.fit(W, P.FREE, [true])
    ts = time.time() - t
    ok.append(nf <= ns + 1e-3 and abs(nf - ns) < 0.02 and abs(nll_full(thf, W) - nf) < 1e-6 * abs(nf))
    print(f"selftest (b) free fit: fast {nf:.4f} in {tf:.0f} s ({calls} closed-form calls), g {np.exp(thf[2]):.4f} ; "
          f"E17-style {ns:.4f} in {ts:.0f} s, g {np.exp(ths[2]):.4f}")
    lr, full, restr = likelihood_ratio(W, 0.069, true)
    thr, nr = P.fit(W, P.FIXED_G, [P.with_g(ths, 0.069), P.with_g(true, 0.069)])
    lr_slow = 2 * (nr - ns)
    ok.append(lr >= 0 and abs(lr - lr_slow) < 0.05 and abs(np.exp(restr[2]) - 0.069) < 1e-12)
    print(f"selftest (c) likelihood ratio of g = 0.069: fast {lr:.3f} ; E17-style {lr_slow:.3f}")
    # (d) a start far from the truth reaches the same optimum
    far = P.with_g(true, 0.12)
    far[[4, 5, 9]] = [0.0, 0.0, 0.0]
    thd, nd, _ = fit(W, CELL, far)
    ok.append(abs(nd - nf) < 0.02)
    print(f"selftest (d) from a far start (g 0.12, no covariate, no smoking effect): {nd:.4f} against {nf:.4f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    import warnings
    warnings.filterwarnings("ignore")
    sys.exit(selftest() if "--selftest" in sys.argv else 0)
