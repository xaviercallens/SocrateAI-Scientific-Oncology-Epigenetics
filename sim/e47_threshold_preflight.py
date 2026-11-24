#!/usr/bin/env python3
"""E47 preflight (rule P0): the threshold of the likelihood-ratio test of g = 0.069, calibrated by parametric bootstrap

    python3 sim/e47_threshold_preflight.py --selftest
    python3 sim/e47_threshold_preflight.py POOL_DIR > results/e47_threshold_preflight_log.txt

Why. The first P0 study of E47 (24 November 2026, script not kept) found that the pooled 1999-2014 plan had the power
to tell g = 0.069 per year (measured on blood clones, E22) from the fitted g = 0.088 (E17 corrected in E21), but that
under g = 0.069 the likelihood ratio had mean 1.9 instead of 1, and 2 of 11 null worlds crossed 3.84. This script,
rebuilt from that description, calibrates the threshold on null worlds and recomputes power at that threshold.

What is read (rule P0, point 5): the pooled sample of E17/E21 (31 275 adults), its covariates (sex, cadmium dose,
inflammation score, ages at starting and stopping smoking), age at examination and follow-up time, used as the
censoring time. The cancer-death indicator is never read: every outcome here is simulated.

Worlds. The cell model C2 of E17 (promotion: smoking multiplies g) with the registered numbers of E21
(cellmodel/tissues.json, rounded as printed): r = 0.164, men/women 1.67, rho = 4.38e-6, m = 0.396, p = 0.291,
b = 0.79, s = 2.2 years, e2 = 0.219, lag 5 years.
  alternative world: g = 0.088 (the fitted value);
  null world: g = 0.069 (the measured value), r multiplied so that expected deaths in the sample are the same.
Test, per world: likelihood ratio 2 x (log-likelihood with g free - log-likelihood with g fixed at 0.069), model C2.

Decision rule, fixed before the run:
  threshold T = the larger of (a) the empirical 95th percentile of the null ratios and (b) c x 3.84, c being the mean
  null ratio (a scaled chi-square with one degree of freedom); the larger is the reading unfavourable to E47.
  E47 is registrable on this plan only if the share of alternative worlds above T is 0.80 or more. Otherwise E47 is not
  registered (or is registered expecting UNINFORMATIVE, said so in advance).
Not a result about cancer. Not a tool for a person.
"""
from __future__ import annotations

import json
import os
import sys
import time
import warnings
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("ELENCHUS_ZERO_FIX", "1")           # the corrected sample of E21
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np                                           # noqa: E402
from scipy.optimize import minimize                          # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C                                 # noqa: E402

G_MEASURED, G_FITTED = 0.069, 0.088
N_NULL, N_ALT, WORKERS, SEED = 40, 20, 7, 4747
FREE = [0, 1, 2, 3, 4, 5, 6, 7, 9]                           # C2: base numbers and promotion
FIXED_G = [i for i in FREE if i != 2]


def truth(g):
    th = C.START.copy()
    th[[0, 1, 2, 3, 4, 5, 6, 7, 9]] = [np.log(0.164), np.log(0.164 * 1.67), np.log(g), np.log(4.38e-6), 0.396, 0.291,
                                       np.log(0.79 / 0.21), np.log(2.2), 0.219]
    return th


def nll(th, D):
    g, gs = np.exp(th[2]), np.exp(th[2] + th[9])
    if (not (0.005 < g < 0.6) or not (0.005 < gs < 0.8) or not (-30 < th[3] < -1) or abs(th[6]) > 12
            or not (np.log(0.2) < th[7] < np.log(30)) or abs(th[9]) > 4):
        return 1e12
    v = -float(np.sum(C.contrib(th, D)))
    return v if np.isfinite(v) else 1e12


def fit(D, free, starts):
    """Best of the starts; each start: BFGS then a Nelder-Mead polish (the same optimisers as E17, fewer restarts)."""
    best = None
    for s in starts:
        f = lambda v, s=s: nll(_put(s, free, v), D)
        r = minimize(f, s[free], method="BFGS", options={"gtol": 1e-4, "maxiter": 300})
        r = minimize(f, r.x, method="Nelder-Mead", options={"maxfev": 200 * len(free), "xatol": 1e-6, "fatol": 1e-8})
        if best is None or r.fun < best[1]:
            best = (_put(s, free, r.x), r.fun)
    return best


def _put(s, free, v):
    th = np.array(s, float).copy()
    th[free] = v
    return th


def with_g(th, g):
    """Same parameters with g replaced, r shifted as in E17's starts_for so that the level stays near."""
    s = th.copy()
    shift = 65 * (np.exp(s[2]) - g) + np.log(g / np.exp(s[2]))
    s[2] = np.log(g)
    s[0] += shift
    s[1] += shift
    return s


def simulate(th, D, rng, steps=120):
    """Death times by inversion of the cumulative rate on a grid between examination and end of follow-up."""
    n = len(D["t0"])
    t0, tc = D["t0"], D["t1"]
    u = -np.log(rng.random(n))
    t1, e, prev, cum, alive = tc.copy(), np.zeros(n), t0.copy(), np.zeros(n), np.ones(n, bool)
    for k in range(1, steps + 1):
        nxt = t0 + (tc - t0) * k / steps
        new = C.cumrate(th, D, nxt)
        hit = alive & (new >= u)
        t1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / np.maximum(new[hit] - cum[hit], 1e-300)
        e[hit] = 1
        alive &= ~hit
        cum, prev = new, nxt
    out = dict(D)
    out["t1"], out["e"] = t1, e
    return out


def null_truth(D):
    """g = 0.069 and r scaled so that the expected deaths in the sample equal those of the alternative world."""
    alt = truth(G_FITTED)
    th = with_g(alt, G_MEASURED)
    k = C.cumrate(alt, D).sum() / C.cumrate(th, D).sum()
    th[[0, 1]] += np.log(k)
    return th


def one_world(job):
    kind, i, D = job
    t = time.time()
    rng = np.random.default_rng([SEED, 0 if kind == "null" else 1, i])
    th_true = null_truth(D) if kind == "null" else truth(G_FITTED)
    W = simulate(th_true, D, rng)
    s_free = [th_true, with_g(th_true, 0.08)]
    full, nf = fit(W, FREE, s_free)
    s_fix = [with_g(th_true, G_MEASURED), with_g(full, G_MEASURED)]
    restr, nr = fit(W, FIXED_G, s_fix)
    if nr < nf:                                       # the restricted optimum beat the free one: restart the free fit there
        full, nf = fit(W, FREE, [restr])
    return {"kind": kind, "i": i, "deaths": int(W["e"].sum()), "g_hat": float(np.exp(full[2])), "lr": float(2 * (nr - nf)),
            "minutes": round((time.time() - t) / 60, 1)}


def design(d: Path):
    """The pooled E17/E21 sample, built as in sim/cell_level_model.py, without the outcome column."""
    import mechanistic_model_v4 as m4
    from mechanistic_model_v2 import years_smoked
    from mediators_and_ml import build
    from pooled_risk_factors import WAVES
    df = build(d)
    waves = [w[0] for w in WAVES]
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    early = df["wave"].isin(waves[:3]).to_numpy()
    cd = np.exp(df["lcd"])
    cd0 = float(np.nanmedian(cd[early & df["never"].to_numpy(bool)]))
    df["dose"] = np.log1p(cd / cd0)
    z = []
    for c, sign in (("lwbc", 1), ("rdw", 1), ("alb", -1)):
        v = df[c].to_numpy(float)
        z.append(sign * (v - np.nanmean(v[early])) / np.nanstd(v[early]))
    df["infl"] = np.mean(z, 0)
    z = []
    for c in ("waist", "lggt", "a1c"):
        v = df[c].to_numpy(float)
        z.append((v - np.nanmean(v[early])) / np.nanstd(v[early]))
    df["met"] = np.mean(z, 0)
    df["dur"] = years_smoked(d, WAVES).reindex(df.index) / 10
    df["start"] = C.age_started(d, WAVES).reindex(df.index)
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    smoker = (df["dur"] > 0).to_numpy()
    start = df["start"].to_numpy(float)
    unknown = smoker & np.isnan(start)
    ongoing = smoker & (df["cur"].to_numpy(float) == 1)
    s0 = np.where(smoker & ~unknown, start, np.inf)
    s1 = np.where(smoker & ~unknown & ~ongoing, start + 10 * df["dur"].to_numpy(float), np.inf)
    age = df["age"].to_numpy(float)
    return {"male": df["male"].to_numpy(float), "dose": df["dose"].to_numpy(float), "infl": df["infl"].to_numpy(float),
            "s0": s0, "s1": s1, "t0": age, "t1": age + df["t"].to_numpy(float) / 12}


def wilson(k, n, z=1.96):
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return c - h, c + h


def selftest() -> int:
    ok = []
    rng = np.random.default_rng(7)
    n = 30000
    smk = rng.random(n) < 0.45
    t0 = rng.uniform(30, 80, n)
    s0 = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf)
    s1 = np.where(smk & (rng.random(n) < 0.5), s0 + rng.uniform(0, 1, n) * (t0 - s0), np.inf)
    D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n),
         "s0": s0, "s1": s1, "t0": t0, "t1": t0 + rng.uniform(5, 20, n)}
    th0 = null_truth(D)
    ea, en = C.cumrate(truth(G_FITTED), D).sum(), C.cumrate(th0, D).sum()
    ok.append(abs(ea / en - 1) < 1e-9 and abs(np.exp(th0[2]) - G_MEASURED) < 1e-12)
    print(f"selftest (a) null world: g {np.exp(th0[2]):.3f}, expected deaths {en:.1f} against {ea:.1f} in the alternative")
    W = simulate(truth(G_FITTED), D, np.random.default_rng(1))
    H = C.cumrate(truth(G_FITTED), D)
    pr = 1 - np.exp(-H)
    ok.append(abs(W["e"].sum() - pr.sum()) < 4 * np.sqrt(np.sum(pr * (1 - pr))))
    ok.append(bool(np.all(W["t1"] <= D["t1"] + 1e-9) and np.all(W["t1"] >= D["t0"])))
    print(f"selftest (b) simulated deaths {int(W['e'].sum())} ; expected {pr.sum():.1f} (sum of 1 - exp(-H)) ; times inside follow-up")
    r = one_world(("alt", 0, D))
    ok.append(r["lr"] >= -1e-6 and 0.06 < r["g_hat"] < 0.13)
    print(f"selftest (c) one alternative world: g fitted {r['g_hat']:.3f}, likelihood ratio {r['lr']:.2f}, {r['minutes']} min")
    lo, hi = wilson(16, 20)
    ok.append(abs(lo - 0.584) < 0.002 and abs(hi - 0.919) < 0.002)
    print(f"selftest (d) Wilson 16/20: [{lo:.3f}, {hi:.3f}] (0.584, 0.919)")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    warnings.filterwarnings("ignore")
    if "--selftest" in sys.argv:
        return selftest()
    D = design(Path(sys.argv[1]))
    n = len(D["t0"])
    print("E47 PREFLIGHT (rule P0): THRESHOLD OF THE TEST OF g = 0.069 BY PARAMETRIC BOOTSTRAP, AND POWER AT THAT THRESHOLD")
    print(f"  pooled sample 1999-2014: {n} adults (E17/E21: 31275) ; follow-up {np.sum(D['t1'] - D['t0']):.0f} person-years")
    print("  outcome never read: every death below is simulated")
    ea, en = C.cumrate(truth(G_FITTED), D).sum(), C.cumrate(null_truth(D), D).sum()
    print(f"  expected deaths in the sample: alternative world (g 0.088) {ea:.1f} ; null world (g 0.069) {en:.1f}")
    print(f"  worlds: {N_NULL} null, {N_ALT} alternative ; seed {SEED} ; {WORKERS} processes", flush=True)
    jobs = [("null", i, D) for i in range(N_NULL)] + [("alt", i, D) for i in range(N_ALT)]
    res = []
    with Pool(WORKERS) as p:
        for r in p.imap_unordered(one_world, jobs):
            res.append(r)
            print(f"    {r['kind']:4s} {r['i']:2d}: deaths {r['deaths']:4d} ; g fitted {r['g_hat']:.4f} ; likelihood ratio {r['lr']:7.3f} ; {r['minutes']} min",
                  flush=True)
    lr0 = np.array([r["lr"] for r in res if r["kind"] == "null"])
    lr1 = np.array([r["lr"] for r in res if r["kind"] == "alt"])
    c = float(lr0.mean())
    q95 = float(np.quantile(lr0, 0.95))
    T = max(q95, c * 3.84)
    rng = np.random.default_rng(SEED)
    bq = [np.quantile(lr0[rng.integers(0, len(lr0), len(lr0))], 0.95) for _ in range(2000)]
    print("\nNULL WORLDS (true g = 0.069)")
    print(f"  mean likelihood ratio c = {c:.3f} (1 for an exact chi-square) ; share above 3.84: {np.mean(lr0 > 3.84):.3f} ({int(np.sum(lr0 > 3.84))} of {len(lr0)})")
    print(f"  95th percentile {q95:.2f} [bootstrap {np.percentile(bq, 2.5):.2f}, {np.percentile(bq, 97.5):.2f}] ; c x 3.84 = {c * 3.84:.2f}")
    print(f"  threshold kept (the larger): T = {T:.2f}")
    k = int(np.sum(lr1 > T))
    lo, hi = wilson(k, len(lr1))
    print("\nALTERNATIVE WORLDS (true g = 0.088)")
    print(f"  g fitted: median {np.median([r['g_hat'] for r in res if r['kind'] == 'alt']):.4f}")
    print(f"  power at 3.84: {np.mean(lr1 > 3.84):.2f} ; power at T = {T:.2f}: {k / len(lr1):.2f} ({k} of {len(lr1)}) [Wilson {lo:.2f}, {hi:.2f}]")
    print("\n" + "=" * 78)
    if k / len(lr1) >= 0.80:
        print(f"PREFLIGHT: E47 REGISTRABLE on the pooled plan with threshold {T:.2f} (power {k / len(lr1):.2f} >= 0.80)")
    else:
        print(f"PREFLIGHT: E47 NOT REGISTRABLE on this plan (power {k / len(lr1):.2f} < 0.80 at threshold {T:.2f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
