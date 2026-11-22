#!/usr/bin/env python3
"""E25 — coupling the cell model with models built from below: a loop on six hypotheses.

Pre-registration: protocol/PREREG-E25-couplings-from-below.md

The cell model of E17 (corrected run of E21) and the sample of E23 Part A are held fixed. In every
comparison the level, country of birth, ethnic group and g are fitted in both models. A hypothesis is one
more number; the metric is the likelihood ratio. Development 60 %, locked control 40 %, read once.

Usage:  ELENCHUS_ZERO_FIX=1 python3 -P sim/coupling_loop.py --selftest
        ELENCHUS_ZERO_FIX=1 python3 -P sim/coupling_loop.py POOL TELOMERE_DIR DNAM_DIR      (one run)
"""
from __future__ import annotations

import multiprocessing as mp
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import chi2

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
import cell_leads_model as cl  # noqa: E402
import cell_size_energy as e23  # noqa: E402
import cell_weight_prostate as cw  # noqa: E402
from cell_level_model import LAG  # noqa: E402
from cell_weight_prostate import BASE_A, sub  # noqa: E402
from mechanistic_model_v2 import RERUN  # noqa: E402

warnings.filterwarnings("ignore")
OUT = []
SEED, N_NULL, THYMUS = 25, 20, 0.044
COVS = e23.COVS
BAR_A, BAR_B, BAR_1 = float(chi2.isf(0.05 / 4, 1)), float(chi2.isf(0.05 / 2, 1)), float(chi2.isf(0.05, 1))
AGE_BINS = [(0.0, 30.0, 25.0)] + [(float(a), float(a + 10), a + 5.0) for a in range(30, 90, 10)] + [(90.0, np.inf, 95.0)]
AGE = ("AGE", "age", "rho")
HYPS = [("H1", AGE, +1, "conversion rising with age (thymus), per year"),
        ("H2", ("Z", "lym", "rho"), -1, "lymphocyte count on conversion (log, per SD)"),
        ("H3", ("Z", "nlr", "g"), +1, "neutrophil-to-lymphocyte ratio on clonal growth (log, per SD)"),
        ("H4", ("P", "old", "g"), -1, "clonal growth after age 70 (log of the multiplier)")]
MSCE = {"lnS": -0.01164061, "hazard": 0.0006881582}       # tests/testthat/test_tsce.R of the R package msce 1.0.2: t 100, Nnu0 1e-2, alpha 1, gamma 0.1, nu1 1e-6


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- the model with added terms
def spec_of(terms):
    sp = BASE_A + [("Z", "one", "r")] + [("Z", c, "r") for c in COVS]
    for t in terms:
        sp += [("P", f"age{j}", "rho") for j in range(len(AGE_BINS))] if t[0] == "AGE" else [t]
    return sp


def theta(th, v, terms, fixed=None):
    """v: level, covariates, ln g, then one value per term not in `fixed` ({index of term: value})."""
    fixed = fixed or {}
    nc = 1 + len(COVS)
    out = list(th[:2]) + [v[nc]] + list(th[3:9]) + list(v[:nc])
    it = iter(v[nc + 1:])
    for i, t in enumerate(terms):
        a = fixed[i] if i in fixed else next(it)
        out += [a * (m - 60.0) for *_, m in AGE_BINS] if t[0] == "AGE" else [a]
    return np.array(out, float)


def prepare(D):
    D = dict(D)
    n = len(D["t0"])
    D["Z_one"] = np.ones(n)
    for j, (lo, hi, _) in enumerate(AGE_BINS):
        D[f"age{j}_on"], D[f"age{j}_off"] = np.full(n, lo), np.full(n, hi)
    D["old_on"], D["old_off"] = np.full(n, 70.0), np.full(n, np.inf)
    return D


# the likelihood is a sum over people: it is computed in parallel on chunks of people (same value, sooner)
_PAR, _LIK = {}, {}
WORKERS = 6


def _chunk(args):
    i, th, spec, delay = args
    return e23.negll_delay(th, _PAR["chunks"][i], spec, delay)


class Lik:
    def __init__(self, D, delay):
        self.delay = delay
        parts = np.array_split(np.arange(len(D["t0"])), WORKERS)
        _PAR["chunks"] = [sub(D, k) for k in parts]
        self.n = len(parts)
        self.pool = mp.get_context("fork").Pool(WORKERS)

    def __call__(self, th, spec):
        vals = self.pool.map(_chunk, [(i, th, spec, self.delay) for i in range(self.n)])
        return 1e12 if max(vals) >= 1e11 else float(sum(vals))


def lik_for(D, delay=0.0):
    key = (id(D), delay)
    if key not in _LIK:
        _LIK[key] = (D, Lik(D, delay))
    return _LIK[key][1]


def release(D):
    for key in [k for k in _LIK if k[0] == id(D)]:
        _LIK.pop(key)[1].pool.terminate()


def fit(th, D, terms, fixed=None, start=None, delay=0.0):
    """-> (free values, minus log-likelihood)."""
    fixed = fixed or {}
    spec = spec_of(terms)
    L = lik_for(D, delay)
    nfree = 2 + len(COVS) + len(terms) - len(fixed)
    v0 = np.zeros(nfree)
    v0[1 + len(COVS)] = th[2]
    if start is not None:
        v0[:len(start)] = start[:nfree]

    def f(v):
        if abs(v[1 + len(COVS)] - th[2]) > 2.5:
            return 1e12
        return L(theta(th, v, terms, fixed), spec)

    f0 = f(v0)
    r = minimize(f, v0, method="BFGS", options={"gtol": 1e-2, "eps": 1e-5, "maxiter": 200})
    x, fx = (r.x, float(r.fun)) if np.isfinite(r.fun) and r.fun <= f0 else (v0, f0)
    r = minimize(f, x, method="Nelder-Mead", options={"maxfev": (30 if fx < f0 or start is not None else 150) * nfree, "xatol": 1e-4, "fatol": 1e-6})
    return (r.x, float(r.fun)) if r.fun <= fx else (x, fx)


def compare(th, D, kept, cand, null=None, delay=0.0):
    """-> (coefficient of the candidate, likelihood ratio, fit without, fit with)."""
    if delay > 0:
        D = sub(D, D["t1"] > D["t0"] + delay)
    null = fit(th, D, kept, delay=delay) if null is None else null
    alt = fit(th, D, kept + [cand], start=np.append(null[0], 0.0), delay=delay)
    if delay > 0:
        release(D)
    return float(alt[0][-1]), float(2 * (null[1] - alt[1])), null, alt


def line(tag, label, D, a, lr, bar, sign, suffix=""):
    iv = e23.interval(a, lr)
    txt = "interval not given (likelihood ratio under 1)" if iv is None else f"[{iv[0]:+.4f}, {iv[1]:+.4f}]"
    keep = bool(lr > bar and (sign == 0 or sign * a > 0))
    say(f"    {tag} {label.ljust(62)} {len(D['e']):>6} adults, {int(D['e'].sum()):>4} cancer deaths : a = {a:+.4f} {txt} ; "
        f"likelihood ratio {lr:.2f} (bar {bar:.2f}) : {'KEPT' if keep else 'not kept'}{suffix}")
    return keep


def loop(th, D, hyps, bar, quiet=False, null=None):
    """the registered loop: hypotheses in order, a kept term stays. -> {tag: (kept, a, lr)}, kept terms, material of H1."""
    kept, res, h1 = [], {}, None
    for tag, term, sign, label in hyps:
        a, lr, n0, alt = compare(th, D, kept, term, null=null if not kept else None)
        null = None
        keep = bool(lr > bar and sign * a > 0)
        if not quiet:
            line(tag, label, D, a, lr, bar, sign)
        if term[0] == "AGE":
            h1 = (D, kept[:], n0, alt)
        res[tag] = (keep, a, lr)
        if keep:
            kept.append(term)
    return res, kept, h1


def thymus(th, h1):
    """H1 with the rate fixed at the thymic value: -> (likelihood ratio against the free rate, g at the fixed rate, g without)."""
    D, kept, n0, alt = h1
    fx = fit(th, D, kept + [AGE], fixed={len(kept): THYMUS}, start=n0[0])
    ig = 1 + len(COVS)
    return float(2 * (fx[1] - alt[1])), float(np.exp(fx[0][ig])), float(np.exp(n0[0][ig])), float(np.exp(alt[0][ig]))


def verdict_a2(lr0, lr44):
    if lr44 > BAR_1:
        return "REFUTED"
    return "CONFIRMED" if lr0 > BAR_1 else "UNINFORMATIVE"


def verdicts_a(res, rep):
    say(f"A1 (H1 kept: conversion rises with age): {'CONFIRMED' if res['H1'][0] else 'REFUTED'}")
    say(f"A3 (H2 kept: fewer lymphocytes, more conversion): {'CONFIRMED' if res['H2'][0] else 'REFUTED'}")
    say(f"A4 (H3 kept: a higher ratio, faster clonal growth): {'CONFIRMED' if res['H3'][0] else 'REFUTED'}")
    state = "UNINFORMATIVE (H3 not kept on development)" if not res["H3"][0] else ("CONFIRMED" if rep["H3"] else "REFUTED")
    say(f"A5 (H3 replicated on the locked control): {state}")
    say(f"A6 (H4 kept: clones slow down after 70): {'CONFIRMED' if res['H4'][0] else 'REFUTED'}")


def control(th, Dc, hyps, res):
    """the locked control, read once: each hypothesis alone. -> {tag: replicated}"""
    rep = {}
    null = fit(th, Dc, [])
    for tag, term, sign, label in hyps:
        a, lr, _, _ = compare(th, Dc, [], term, null=null)
        ok = bool(lr > BAR_1 and sign * a > 0)
        rep[tag] = ok
        line(tag, label, Dc, a, lr, BAR_1, sign, suffix=(" -> REPLICATED" if ok else " -> not replicated") if res[tag][0] else " (read-out)")
    return rep


# ---------------------------------------------------------------- null loops
def shuffle(rng, cols, strata):
    """the columns shuffled together between people of the same stratum."""
    idx = np.arange(len(strata))
    for s in np.unique(strata):
        k = np.flatnonzero(strata == s)
        idx[k] = rng.permutation(k)
    return [c[idx] for c in cols]


def null_loops(th, D, kept0, strata, bar, n=N_NULL):
    """H2 and H3 replayed with the two blood measures shuffled. -> (loops keeping a hypothesis, largest likelihood ratio)."""
    null0 = fit(th, D, kept0)
    nk, mx = 0, 0.0
    for i in range(n):
        rng = np.random.default_rng(SEED * 1000 + i)
        Ds = dict(D)
        Ds["Z_lym"], Ds["Z_nlr"] = shuffle(rng, [D["Z_lym"], D["Z_nlr"]], strata)
        kept, any_kept = kept0[:], False
        for tag, term, sign, _ in HYPS[1:3]:
            a, lr, _, _ = compare(th, Ds, kept, term, null=null0 if kept == kept0 else None)
            mx = max(mx, lr)
            if lr > bar and sign * a > 0:
                kept.append(term)
                any_kept = True
        release(Ds)
        nk += any_kept
    return nk, mx


# ---------------------------------------------------------------- small helpers
def split(rng, wave, e, share=0.6):
    """development mask, stratified by wave and by death from cancer."""
    dev = np.zeros(len(e), bool)
    for w in np.unique(wave):
        for ev in (0, 1):
            k = np.flatnonzero((wave == w) & (e == ev))
            dev[rng.permutation(k)[:int(round(share * len(k)))]] = True
    return dev


def residual(x, age, male):
    """x minus its regression on age, age squared and sex, in standard deviations (missing stays missing)."""
    ok = ~np.isnan(x)
    X = np.column_stack([np.ones(ok.sum()), age[ok], age[ok] ** 2, male[ok]])
    r = x[ok] - X @ np.linalg.lstsq(X, x[ok], rcond=None)[0]
    out = np.full(len(x), np.nan)
    out[ok] = r / r.std()
    return out


def msce_check():
    """the engine against the published test values of the R package msce (its gamma is alpha - beta: our g is gamma - nu)."""
    D = {"male": np.zeros(1), "Z_dose": np.zeros(1), "Z_infl": np.zeros(1), "smk_on": np.full(1, np.inf), "smk_off": np.full(1, np.inf)}
    th = np.array([np.log(1e-2), 0.0, np.log(0.1 - 1e-6), np.log(1e-6), 0.0, 0.0, 0.0, 0.0, 0.0])
    T = np.array([100.0 + LAG])
    lnS = -float(cw.Hcum(th, T, D, BASE_A)[0])
    hz = float(cw.hazard(th, T, D, BASE_A)[0])
    return abs(lnS / MSCE["lnS"] - 1) < 1e-6 and abs(hz / MSCE["hazard"] - 1) < 1e-5, lnS, hz


def steps_check():
    """the stepwise rise of conversion in the fitted engine against the open engine of cellmodel/."""
    import clonal_expansion as two
    from clonal_expansion import Period
    D = prepare({"male": np.zeros(2), "Z_dose": np.zeros(2), "Z_infl": np.zeros(2), "smk_on": np.full(2, np.inf), "smk_off": np.full(2, np.inf), "t0": np.array([50.0, 60.0])})
    for c in COVS:
        D[f"Z_{c}"] = np.zeros(2)
    th = np.array([np.log(0.2), 0.0, np.log(0.09), np.log(4e-6), 0.0, 0.0, 0.0, 0.0, 0.0])
    v = np.array([0.0] * (1 + len(COVS)) + [np.log(0.09), 0.03])
    T = np.array([62.0, 88.0])
    mine = cw.Hcum(theta(th, v, [AGE]), T, D, spec_of([AGE]))
    per = [Period(lo, hi, "rho", 0.03 * (m - 60.0)) for lo, hi, m in AGE_BINS]
    ref = two.cumulative_hazard(T, 0.2, 0.09, 4e-6, per, lag=LAG)
    flat = cw.Hcum(theta(th, np.append(v[:-1], 0.0), [AGE]), T, D, spec_of([AGE]))
    base = cw.Hcum(theta(th, v[:-1], []), T, D, spec_of([]))
    return bool(np.allclose(mine, ref, rtol=1e-8) and np.allclose(flat, base, rtol=1e-12) and not np.allclose(mine, base, rtol=1e-3))


# ---------------------------------------------------------------- parts
def part_a(th, D, wave, strata, rng):
    dev = split(rng, wave, D["e"])
    Dd, Dc = sub(D, dev), sub(D, ~dev)
    say(f"  development {len(Dd['e'])} adults, {int(Dd['e'].sum())} cancer deaths ; locked control {len(Dc['e'])} adults, {int(Dc['e'].sum())} cancer deaths")
    say(f"  the loop on development (bar {BAR_A:.2f} with the registered sign ; a kept term stays in the model):")
    res, kept, h1 = loop(th, Dd, HYPS, BAR_A)
    lr44, g44, g0, gfree = thymus(th, h1)
    say(f"    H1 with the rate fixed at the thymic value {THYMUS}: likelihood ratio against the free rate {lr44:.2f} ; "
        f"g = {g44:.3f} per year at the fixed rate, {g0:.3f} without the term, {gfree:.3f} at the free rate (blood clones measured in E22: 0.069 and 0.040)")
    say(f"A2 (the thymic rate: 0 rejected and 0.044 not rejected): {verdict_a2(res['H1'][2], lr44)}")
    say("  the locked control, read once (each hypothesis alone ; bar 3.84 with the registered sign):")
    rep = control(th, Dc, HYPS, res)
    verdicts_a(res, rep)
    say("  read-outs, no verdict (development, each alone):")
    null = fit(th, Dd, [])
    for tag, term, sign, label in HYPS[1:3]:
        a, lr, _, _ = compare(th, Dd, [], term, delay=5.0)
        late = Dd["t1"] > Dd["t0"] + 5.0
        line(tag, label + ", first five years left out", sub(Dd, late), a, lr, BAR_A, sign)
        for site in ("r", "g", "rho"):
            a, lr, _, _ = compare(th, Dd, [], (term[0], term[1], site), null=null)
            say(f"       {tag} on {cw.NAME[site].ljust(14)}: a = {a:+.4f} ; likelihood ratio {lr:.2f}")
    kept0 = [AGE] if res["H1"][0] else []
    nk, mx = null_loops(th, Dd, kept0, strata[dev], BAR_A)
    k3 = nk <= 3
    say(f"[{'PASS' if k3 else 'FAIL'}] K3 shuffled loops keeping a hypothesis: {nk} of {N_NULL} (at most 3) ; largest shuffled likelihood ratio {mx:.2f}")
    if not k3:
        say("PART A, H2 and H3: UNINFORMATIVE (K3 failed)")
    return res, rep, k3


def part_b(th, D, factors):
    """factors: [(tag, label, values, site, sign)] on the people of 1999-2002."""
    res = {}
    for tag, label, z, site, sign in factors:
        k = ~np.isnan(z)
        Dk = sub(D, k)
        Dk["Z_f"] = z[k]
        a, lr, _, _ = compare(th, Dk, [], ("Z", "f", site))
        res[tag] = line(tag, label, Dk, a, lr, BAR_B, sign)
    say(f"B1 (measured telomere length passes, either sign): {'CONFIRMED' if res['H5'] else 'REFUTED'}")
    say(f"B2 (the methylation counter of divisions passes with a > 0): {'CONFIRMED' if res['H6'] else 'REFUTED'}")
    return res


# ---------------------------------------------------------------- data
def blood_counts(d, index):
    from pooled_risk_factors import WAVES
    ly, ne = [], []
    for w in WAVES:
        c = cw.rd(d, w[3], ["LBDLYMNO", "LBDNENO"])
        ly.append(c["LBDLYMNO"])
        ne.append(c["LBDNENO"])

    def cat(xs):
        x = pd.concat(xs)
        x = x[~x.index.duplicated()].reindex(index).to_numpy(float)
        return np.where((x > 0.05) & (x < 50), x, np.nan)          # also removes the stored zero (about 5e-79)

    lym, neu = cat(ly), cat(ne)
    return np.log(lym), np.log(neu / lym)


def replicative(telo_dir, dnam_dir, index):
    t = pd.concat([pd.read_sas(Path(telo_dir) / f"{f}.xpt", format="xport").set_index("SEQN")["TELOMEAN"] for f in ("TELO_A", "TELO_B")])
    t = t[~t.index.duplicated()].reindex(index).to_numpy(float)
    t = np.where((t > 0.1) & (t < 10), t, np.nan)
    y = pd.read_sas(Path(dnam_dir) / "dnmepi.sas7bdat").set_index("SEQN")["YangCell"]
    y = y[~y.index.duplicated()].reindex(index).to_numpy(float)
    y = np.where(np.abs(y) > 1e-30, y, np.nan)
    return np.log(t), y


# ---------------------------------------------------------------- self-test
def simulate(tt, D, spec, rng):
    n = len(D["t0"])
    tc = D["t0"] + rng.choice([16.0, 18.0, 20.0], n)
    u = -np.log(rng.random(n))
    t1, e, prev, cum, alive = tc.copy(), np.zeros(n), D["t0"].copy(), np.zeros(n), np.ones(n, bool)
    for k in range(1, 121):
        nxt = D["t0"] + (tc - D["t0"]) * k / 120
        new = cw.cumrate(tt, D, spec, nxt)
        hit = alive & (new >= u)
        t1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / (new[hit] - cum[hit])
        e[hit] = 1
        alive &= ~hit
        cum, prev = new, nxt
    return t1, e


def world(rng, n):
    smk = rng.random(n) < 0.45
    t0 = rng.uniform(30, 80, n)
    D = {"male": (rng.random(n) < 0.5).astype(float), "Z_dose": np.abs(rng.normal(0.7, 0.4, n)), "Z_infl": rng.normal(0, 1, n),
         "smk_on": np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf), "smk_off": np.full(n, np.inf), "t0": t0}
    grp = rng.integers(0, 5, n)
    D["Z_abroad"] = (rng.random(n) < 0.25).astype(float)
    for j, (c, _) in enumerate(cl.GROUPS):
        D[f"Z_e{c}"] = (grp == j + 1).astype(float)
    D["Z_lym"], D["Z_nlr"] = rng.normal(0, 1, n), rng.normal(0, 1, n)
    return prepare(D)


def selftest() -> int:
    rng = np.random.default_rng(SEED)
    th = np.array([-2.6, -2.1, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.35, 0.5, 0.3])
    nc = 1 + len(COVS)
    cov = [0.0, -0.3, 0.2, -0.1, 0.3, 0.0]
    ok = []
    k1, lnS, hz = msce_check()
    say(f"SELFTEST (simulated people)\n  engine against msce: ln survival {lnS:.8f} ({MSCE['lnS']}), hazard {hz:.10f} ({MSCE['hazard']}) : {'agree' if k1 else 'DISAGREE'}")
    ok += [k1, steps_check()]
    # pure pieces
    v = np.array(cov + [np.log(0.1), 0.02, -0.4])
    tfull = theta(th, v, [AGE, ("Z", "lym", "rho")])
    ok += [len(tfull) == 9 + nc + len(AGE_BINS) + 1, abs(tfull[2] - np.log(0.1)) < 1e-12, abs(tfull[9 + nc] - 0.02 * (25 - 60)) < 1e-12, tfull[-1] == -0.4,
           abs(theta(th, v[:-2], [AGE], fixed={0: THYMUS})[9 + nc + 7] - THYMUS * 35) < 1e-12, len(spec_of([AGE, ("P", "old", "g")])) == 3 + nc + len(AGE_BINS) + 1]
    ok += [verdict_a2(5.0, 1.0) == "CONFIRMED", verdict_a2(5.0, 6.0) == "REFUTED", verdict_a2(1.0, 1.0) == "UNINFORMATIVE", verdict_a2(1.0, 9.0) == "REFUTED"]
    s = shuffle(rng, [np.arange(10.0), np.arange(10.0) * 2], np.array([0] * 5 + [1] * 5))
    ok += [np.allclose(s[1], 2 * s[0]), set(s[0][:5]) == set(range(5)), set(s[0][5:]) == set(range(5, 10))]
    wv, ev = rng.integers(0, 3, 4000), (rng.random(4000) < 0.1).astype(float)
    dv = split(rng, wv, ev)
    ok += [abs(dv.mean() - 0.6) < 0.01, abs(ev[dv].mean() - ev[~dv].mean()) < 0.005]
    ag, ml = rng.uniform(20, 80, 3000), (rng.random(3000) < 0.5).astype(float)
    x = 2.0 - 0.03 * ag + 0.4 * ml + rng.normal(0, 0.5, 3000)
    x[:50] = np.nan
    rz = residual(x, ag, ml)
    ok += [np.isnan(rz[:50]).all(), abs(np.nanstd(rz) - 1) < 1e-9, abs(np.corrcoef(rz[50:], ag[50:])[0, 1]) < 1e-6]

    # world 1: a personal factor on conversion, nothing else
    n = 30000
    D = world(rng, n)
    terms = [("Z", "lym", "rho")]
    D["t1"], D["e"] = simulate(theta(th, np.array(cov + [th[2], -0.30]), terms), D, spec_of(terms), rng)
    wave = rng.integers(0, 8, n)
    strata = (D["male"] * 10 + D["t0"] // 10).astype(int)
    say(f"  world 1: {n} people, {int(D['e'].sum())} deaths ; planted: lymphocytes on conversion -0.30 per SD ; no rise with age, no slowing, a null ratio")
    res, rep, k3 = part_a(th, D, wave, strata, rng)
    iv = e23.interval(res["H2"][1], res["H2"][2])
    ok += [not res["H1"][0], res["H2"][0], iv is not None and iv[0] <= -0.30 <= iv[1], not res["H3"][0], not res["H4"][0], rep["H2"], k3]
    say("  world 1, two factors of 1999-2002 type (one planted on initiation +0.25, one null):")
    z = rng.normal(0, 1, n)
    D2 = dict(D)
    D2["Z_f"] = z
    D2["t1"], D2["e"] = simulate(theta(th, np.array(cov + [th[2], 0.25]), [("Z", "f", "r")]), D2, spec_of([("Z", "f", "r")]), rng)
    zn = rng.normal(0, 1, n)
    zn[:2000] = np.nan
    rb = part_b(th, D2, [("H5", "null factor on clonal growth", zn, "g", 0), ("H6", "planted factor on initiation", z, "r", +1)])
    ok += [not rb["H5"], rb["H6"]]

    # world 2: conversion rising with age at the thymic rate
    D = world(rng, n)
    D["t1"], D["e"] = simulate(theta(th, np.array(cov + [np.log(0.07), THYMUS]), [AGE]), D, spec_of([AGE]), rng)
    say(f"  world 2: {n} people, {int(D['e'].sum())} deaths ; planted: conversion rising at {THYMUS} per year, g = 0.070")
    res2, kept2, h1 = loop(th, D, HYPS[:1], BAR_A)
    lr44, g44, g0, gfree = thymus(th, h1)
    say(f"    rate fixed at {THYMUS}: likelihood ratio against the free rate {lr44:.2f} ; g = {g44:.3f} at the fixed rate, {g0:.3f} without the term, {gfree:.3f} at the free rate")
    say(f"    A2 would read: {verdict_a2(res2['H1'][2], lr44)}  (what the method can see of a planted rise)")
    ok += [lr44 < BAR_1, abs(g44 - 0.07) < 0.02]
    print("SELFTEST", "PASS" if all(ok) else "FAIL", ok)
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if not RERUN:
        print("run with ELENCHUS_ZERO_FIX=1 (the corrected sample of E21 is the reference)")
        return 2
    d, telo_dir, dnam_dir = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    rng = np.random.default_rng(SEED)
    say("E25 — COUPLING THE CELL MODEL WITH MODELS BUILT FROM BELOW (death from cancer; NHANES 1999-2014; unweighted; corrected sample of E21)")
    k1, lnS, hz = msce_check()
    say(f"[{'PASS' if k1 else 'FAIL'}] K1 the engine against the published test values of the R package msce: ln survival {lnS:.8f} ({MSCE['lnS']}), hazard {hz:.10f} ({MSCE['hazard']})")
    df, D, th, oe = e23.base(d)
    k2 = f"{np.exp(th[2]):.3f}" == "0.088" and f"{oe:.3f}" == "0.937"
    say(f"[{'PASS' if k2 else 'FAIL'}] K2 the base model reproduces the corrected run of E21: g {np.exp(th[2]):.3f} (0.088), observed/expected on 2005-2014 {oe:.3f} (0.937)")
    if not (k1 and k2):
        say("E25: UNINFORMATIVE")
    else:
        old = cl.leads(d, df.index, D["t0"], D["male"])
        D["Z_abroad"] = old["abroad"]
        for c, _ in cl.GROUPS:
            D[f"Z_e{c}"] = np.where(np.isnan(old["eth"]), np.nan, (old["eth"] == c).astype(float))
        lym, nlr = blood_counts(d, df.index)
        full = ~np.isnan(np.column_stack([D[f"Z_{c}"] for c in COVS])).any(axis=1)
        k = full & ~np.isnan(lym) & ~np.isnan(nlr)
        wave = df["wave"].to_numpy()
        say(f"  {len(df)} adults, {int(D['e'].sum())} cancer deaths ; with covariates and the blood count: {int(k.sum())} adults, {int(D['e'][k].sum())} cancer deaths")
        say("PART A — development and locked control")
        Da = prepare(sub(D, k))
        Da["Z_lym"], Da["Z_nlr"] = e23.zs(lym[k]), e23.zs(nlr[k])
        strata = (Da["male"] * 10 + np.minimum(Da["t0"], 89) // 10).astype(int)
        part_a(th, Da, wave[k], strata, rng)
        say(f"PART B — replicative history, 1999-2002 (no locked control ; bar {BAR_B:.2f})")
        telo, yang = replicative(telo_dir, dnam_dir, df.index)
        early = pd.Series(wave).isin(sorted(set(wave))[:2]).to_numpy() & full
        Db = prepare(sub(D, early))
        tz = residual(telo[early], Db["t0"], Db["male"])
        yz = residual(yang[early], Db["t0"], Db["male"])
        part_b(th, Db, [("H5", "measured telomere length on clonal growth (residual, per SD)", tz, "g", 0),
                        ("H6", "methylation counter of divisions on initiation (residual, per SD)", yz, "r", +1)])
    (HERE.parent / "results" / "coupling_loop_log.txt").write_text("\n".join(OUT) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
