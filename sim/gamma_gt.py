#!/usr/bin/env python3
"""E35 — gamma-GT: does the logarithm of serum gamma-glutamyl transferase go with later death from cancer,
beyond age, sex, the tobacco terms and the inflammation composite?

Pre-registration: protocol/PREREG-E35-gamma-gt.md

Step S  the statistical model S of cellmodel/dual.py, as used in sim/dual_model.py (E26), with one more column.
Step M  the cell model of E17 (corrected run of E21), frozen, with one coefficient on one site (harness of E23),
        read only if step S keeps the term.
Development: the people examined in 1999-2004. Locked control: those examined in 2005-2014, read once.
Nothing here says that gamma-GT detects or screens anything; nothing is for a person.

Usage:  ELENCHUS_ZERO_FIX=1 python3 -P sim/gamma_gt.py --selftest
        ELENCHUS_ZERO_FIX=1 python3 -P sim/gamma_gt.py POOL        (one run ; POOL = directory of the survey files)
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.stats import chi2

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
import cell_size_energy as e23  # noqa: E402
import cell_weight_prostate as cw  # noqa: E402
import dual  # noqa: E402
import dual_model as e26  # noqa: E402
import specificity as e27  # noqa: E402
from cell_weight_prostate import BASE_A, sub  # noqa: E402
from mechanistic_model_v2 import RERUN  # noqa: E402

warnings.filterwarnings("ignore")
OUT = []
LOG = "gamma_gt_log.txt"
SEED, N_NULL_S, N_NULL_M = 35, 200, 19
BAR = float(chi2.isf(0.05, 1))                       # 3.84: one coefficient
BAR_M = float(chi2.isf(0.05 / 3, 1))                 # 5.73: the best of three sites
DELAY, CLIP = 5.0, 4.0
FIRST_LATE = e26.FIRST_LATE                          # waves 0-2 are 1999-2004
NULL_CEILING = 5.5                                   # K3: the 95th percentile of 200 draws of a chi-square with one degree of freedom is 3.84, give or take 0.5
GATE_EFFECT, GATE_POWER = 0.20, 0.80
LIT_SMALL = 0.13                                     # size converted from Kunutsor et al. 2015 (doi 10.1002/ijc.29084), see the pre-registration
GGT_RANGE = (1.0, 5000.0)                            # U/L
# what earlier tests printed (results/dual_model_log.txt, results/cell_size_energy_log.txt)
E26_S = [-11.871, 0.819, 0.145, -1.345, 0.527, 0.011, 0.172, 0.445, 0.111, 0.293, -1.083, -0.285]
SIZES = {"all": (31275, 1035), "dev": (11490, 569), "ctl": (19785, 466)}
COL_INFL, ENTRY = 9, (10, 11)                        # columns of dual_model.features
# power read in the self-test (simulated worlds of the real sizes), copied here ; the self-test checks that it still computes these numbers
N_WORLDS = {"nothing": 30, "0.13": 30, "0.20": 50, "0.30": 10, "first five years only": 15, "alcohol only": 15}
POWER_READ = {"nothing": 0.0, "0.13": 0.5667, "0.20": 1.0, "0.30": 1.0, "first five years only": 0.0667, "alcohol only": 0.0667}
SIM_DEATHS = {"dev": 570, "ctl": 475, "late": 796, "alc": 952}     # mean numbers of cancer deaths in the simulated worlds, by clause
SITES = cw.SITES
SP0 = BASE_A + [("Z", "one", "r")]
CLAUSES_S = ("dev", "ctl", "late", "alc")
TEXT = {"dev": "development 1999-2004", "ctl": "locked control 2005-2014", "late": "all waves, first five years after the examination left out",
        "alc": "all waves, alcohol in both models"}


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- the variable
def standardise(lggt, wave):
    """ln gamma-GT minus the mean of its two-year wave, over the standard deviation of that wave, clipped at +-4 (the laboratory method changed between waves).
    -> (z, {wave: (mean, standard deviation)}, number of values clipped)"""
    z, stats = np.full(len(lggt), np.nan), {}
    for w in np.unique(wave):
        k = wave == w
        m, s = float(np.nanmean(lggt[k])), float(np.nanstd(lggt[k]))
        stats[int(w)] = (m, s)
        z[k] = (lggt[k] - m) / s
    return np.clip(z, -CLIP, CLIP), stats, int(np.sum(np.abs(z) > CLIP))


def strata_of(P):
    return (P["male"] * 10 + np.minimum(P["age"], 89) // 10).astype(int)


def shuffled(rng, z, strata, who):
    """z shuffled between the people of `who` (indices) that share a stratum ; the others keep their value."""
    out = z.copy()
    for s in np.unique(strata[who]):
        k = who[strata[who] == s]
        out[k] = z[rng.permutation(k)]
    return out


# ---------------------------------------------------------------- step S: the Poisson layer of the dual model
def table(P):
    """one-year intervals since the examination ; `last` marks the interval in which the follow-up of a person ends."""
    p, a, b, last = dual.intervals(P["follow"], np.ones(len(P["follow"])))
    return {"p": p, "a": a, "b": b, "last": last, "X": e26.features(P, p, a, b)}


def designs(P, T):
    """-> {clause: (rows, X without gamma-GT)} ; gamma-GT is always the column added last."""
    p = T["p"]
    dev = P["wave"][p] < FIRST_LATE
    late = T["a"] >= DELAY - 1e-9
    alc = ~np.isnan(P["wk"][p]) & ~np.isnan(P["heavy"][p])
    keep = [j for j in range(T["X"].shape[1]) if j not in ENTRY]
    return {"dev": (dev, T["X"][dev]), "ctl": (~dev, T["X"][~dev]), "late": (late, T["X"][late][:, keep]),
            "alc": (alc, np.column_stack([T["X"][alc], P["wk"][p][alc], P["heavy"][p][alc]]))}


def fit0(X0, y, expo):
    return dual.poisson_fit(X0, y, np.log(expo))


def fit1(X0, z, y, expo, ll0):
    """the model with one more column. -> (coefficient, model-based standard error, likelihood ratio, all coefficients)"""
    X1 = np.column_stack([X0, z])
    off = np.log(expo)
    b, ll1 = dual.poisson_fit(X1, y, off)
    mu = dual.poisson_mean(X1, b, off)
    se = float(np.sqrt(np.linalg.inv((X1 * mu[:, None]).T @ X1)[-1, -1]))
    return float(b[-1]), se, float(max(2 * (ll1 - ll0), 0.0)), b


def s_clause(P, T, Ds, name, outcome="e", z=None):
    """one comparison of step S. -> dict(a, se, lr, n, deaths, b0, b1)"""
    rows, X0 = Ds[name]
    p = T["p"][rows]
    y = T["last"][rows] * P[outcome][p]
    expo = (T["b"] - T["a"])[rows]
    b0, ll0 = fit0(X0, y, expo)
    a, se, lr, b1 = fit1(X0, (P["z"] if z is None else z)[p], y, expo, ll0)
    return {"a": a, "se": se, "lr": lr, "n": int(len(np.unique(p))), "deaths": int(y.sum()), "b0": b0, "b1": b1, "ll0": ll0}


def s_null(P, T, Ds, rng, n_loops, ll0):
    """gamma-GT shuffled between development people of the same sex and ten-year age band ; the development comparison replayed."""
    rows, X0 = Ds["dev"]
    p = T["p"][rows]
    y, expo = T["last"][rows] * P["e"][p], (T["b"] - T["a"])[rows]
    who = np.flatnonzero(P["wave"] < FIRST_LATE)
    st = strata_of(P)
    return np.array([fit1(X0, shuffled(rng, P["z"], st, who)[p], y, expo, ll0)[2] for _ in range(n_loops)])


def holds(r, bar):
    return bool(r["a"] > 0 and r["lr"] > bar)


def line_s(name, r, bar, suffix=""):
    say(f"    {TEXT[name].ljust(60)} {r['n']:>6} adults, {r['deaths']:>4} cancer deaths : a = {r['a']:+.3f} [{r['a'] - 1.96 * r['se']:+.3f}, {r['a'] + 1.96 * r['se']:+.3f}] "
        f"(rate x {np.exp(r['a']):.2f} per standard deviation) ; likelihood ratio {r['lr']:.2f} (bar {bar:.2f}, a > 0) : {'holds' if holds(r, bar) else 'does not hold'}{suffix}")


def verdict_g1(res, bar_dev):
    """G1: all four clauses. -> state"""
    ok = {c: holds(res[c], bar_dev if c == "dev" else BAR) for c in CLAUSES_S}
    state = "CONFIRMED" if all(ok.values()) else "REFUTED"
    say(f"G1 (log gamma-GT is kept in the statistical model S beyond age, sex, tobacco and the inflammation composite ; clauses that hold: "
        f"{', '.join(TEXT[c] for c in CLAUSES_S if ok[c]) or 'none'} ; that fail: {', '.join(TEXT[c] for c in CLAUSES_S if not ok[c]) or 'none'}): {state}")
    return state


def g1_quiet(P, T):
    """the four clauses with the plain bar 3.84 on development (no null loops): used for the power worlds only."""
    Ds = designs(P, T)
    res = {c: s_clause(P, T, Ds, c) for c in CLAUSES_S}
    return all(holds(res[c], BAR) for c in CLAUSES_S), res


def lines_readout_s(P, T, Ds, res):
    """registered read-outs of step S, no verdict."""
    say("  read-outs of step S, no verdict:")
    rows, X0 = Ds["dev"]
    p = T["p"][rows]
    y, expo = T["last"][rows] * P["e"][p], (T["b"] - T["a"])[rows]
    d = res["dev"]
    say(f"    the simple competitor, development: coefficient of the inflammation composite {d['b0'][COL_INFL]:+.3f} without gamma-GT, {d['b1'][COL_INFL]:+.3f} with it "
        f"(logarithm of the rate ratio per unit of the composite)")
    keep = [j for j in range(X0.shape[1]) if j != COL_INFL]
    _, ll0 = fit0(X0[:, keep], y, expo)
    a, se, lr, _ = fit1(X0[:, keep], P["z"][p], y, expo, ll0)
    say(f"    gamma-GT with the composite taken out of S, development: a = {a:+.3f} [{a - 1.96 * se:+.3f}, {a + 1.96 * se:+.3f}] ; likelihood ratio {lr:.2f}")
    o = s_clause(P, T, Ds, "dev", outcome="other")
    R = e27.rows_wald({"x": (d["a"], d["se"])}, {"x": (o["a"], o["se"])}, ["x"])["x"]
    say(f"    death from any other cause, development ({o['deaths']} deaths): a = {o['a']:+.3f} [{o['a'] - 1.96 * o['se']:+.3f}, {o['a'] + 1.96 * o['se']:+.3f}] ; "
        f"cancer minus other {d['a'] - o['a']:+.3f} [{R['ci_d'][0]:+.3f}, {R['ci_d'][1]:+.3f}] ; label by the rule of E27 with model-based intervals (a read-out): {R['label']}")
    every = np.ones(len(T["p"]), bool)
    al = s_clause(P, T, {"all": (every, T["X"])}, "all")
    lo, hi = al["a"] - 1.96 * al["se"], al["a"] + 1.96 * al["se"]
    where = lambda v: "inside" if lo <= v <= hi else "outside"                  # noqa: E731
    say(f"    all waves together ({al['n']} adults, {al['deaths']} cancer deaths): a = {al['a']:+.3f} [{lo:+.3f}, {hi:+.3f}] ; likelihood ratio {al['lr']:.2f} ; "
        f"the size of the power gate {GATE_EFFECT:.2f} is {where(GATE_EFFECT)} this interval, the smaller published size {LIT_SMALL:.2f} is {where(LIT_SMALL)}")
    return {"other": o, "label": R["label"], "all": al, "nocomp": (a, lr)}


# ---------------------------------------------------------------- step M: the cell model, frozen, one coefficient on one site
def m_null(th, D, delay=0.0):
    """the frozen cell model with a free level. -> (parameters, minus log-likelihood)"""
    return e23.fit_free(D, SP0, np.append(th, 0.0), [len(th)], delay)


def m_alt(D, site, t0, n0, delay=0.0):
    """one coefficient of gamma-GT on one site, level free. -> (coefficient, likelihood ratio)"""
    t1, n1 = e23.fit_free(D, SP0 + [("Z", "ggt", site)], np.append(t0, 0.0), [len(t0) - 1, len(t0)], delay)
    return float(t1[-1]), float(max(2 * (n0 - n1), 0.0))


def m_sites(th, D, delay=0.0, sites=SITES, null=None):
    """-> ({site: (coefficient, likelihood ratio)}, level of the model without gamma-GT, adults, cancer deaths)"""
    if delay > 0:
        D = sub(D, D["t1"] > D["t0"] + delay)
    t0, n0 = m_null(th, D, delay) if null is None else null
    out = {s: m_alt(D, s, t0, n0, delay) for s in sites}
    return out, float(np.exp(t0[-1])), len(D["e"]), int(D["e"].sum())


def best_site(res):
    """the site with the largest likelihood ratio among those with a > 0 ; None if no site has a > 0."""
    pos = [s for s in SITES if s in res and res[s][0] > 0]
    return max(pos, key=lambda s: res[s][1]) if pos else None


def m_nullmax(th, D, rng, n_loops, strata):
    """gamma-GT shuffled between people of the same sex and age band ; the largest likelihood ratio of the best of three sites over the loops."""
    D = dict(D)
    t0, n0 = m_null(th, D)
    who = np.arange(len(D["e"]))
    z, vals = D["Z_ggt"], []
    for _ in range(n_loops):
        D["Z_ggt"] = shuffled(rng, z, strata, who)
        r = {s: m_alt(D, s, t0, n0) for s in SITES}
        b = best_site(r)
        vals.append(0.0 if b is None else r[b][1])
    return float(max(vals)), vals


def lines_m(title, res, n, deaths):
    say(f"    {title} ({n} adults, {deaths} cancer deaths): " + " ; ".join(f"{cw.NAME[s]} a = {res[s][0]:+.4f}, likelihood ratio {res[s][1]:.2f}" for s in SITES if s in res))


def line_k6(level):
    ok = abs(level - 1) <= 0.005
    say(f"[{'PASS' if ok else 'FAIL'}] K6 the frozen cell model on its fitting waves, level free: level x {level:.3f} (E26 printed 1.000)")
    return bool(ok)


def verdict_g2(dev, ctl, late, nullmax):
    """-> (state, best site on development)"""
    s = best_site(dev)
    bar = max(BAR_M, nullmax)
    if s is None:
        say("G2 (log gamma-GT is kept in the cell model on one site ; no site has a > 0 on development): REFUTED")
        return "REFUTED", None
    ok = {"development": dev[s][1] > bar, "locked control": ctl[s][0] > 0 and ctl[s][1] > BAR, "first five years left out": late[s][0] > 0 and late[s][1] > BAR}
    state = "CONFIRMED" if all(ok.values()) else "REFUTED"
    say(f"G2 (log gamma-GT is kept in the cell model on one site ; best site on development: {cw.NAME[s]}, likelihood ratio {dev[s][1]:.2f} for a bar of {bar:.2f} ; "
        f"clauses that hold: {', '.join(k for k, v in ok.items() if v) or 'none'} ; that fail: {', '.join(k for k, v in ok.items() if not v) or 'none'}): {state}")
    return state, s


def verdict_g3(dev, ctl, s):
    def margin(res):
        others = [res[x][1] for x in SITES if x != s]
        return res[s][1] - max(others)

    md, mc = margin(dev), margin(ctl)
    ok = md > BAR and mc > BAR and best_site(ctl) == s
    say(f"G3 (the site can be told: {cw.NAME[s]} is ahead of the next site by a likelihood ratio of {md:+.2f} on development and {mc:+.2f} on the locked control, "
        f"each must be above {BAR:.2f}): {'CONFIRMED' if ok else 'REFUTED'}")
    return "CONFIRMED" if ok else "REFUTED"


def not_read(why):
    say(f"G2 (log gamma-GT is kept in the cell model on one site): UNINFORMATIVE (not read: {why})")
    say(f"G3 (the site can be told): UNINFORMATIVE (not read: {why})")


def step_m(th, D, P, rng, n_null):
    """-> dict with the verdicts of G2 and G3 (None where a safeguard stopped the step)."""
    dev = P["wave"] < FIRST_LATE
    Dd, Dc = sub(D, dev), sub(D, ~dev)
    say(f"  step M — the cell model, frozen ; a free level and one coefficient of gamma-GT on one site (logarithm of the rate of that site per standard deviation)")
    null = m_null(th, Dd)
    out = {"level": float(np.exp(null[0][-1])), "g2": None, "g3": None}
    if not line_k6(out["level"]):
        not_read("K6 failed")
        return out
    rd, _, n, deaths = m_sites(th, Dd, null=null)
    out["dev"] = rd
    lines_m("development 1999-2004", rd, n, deaths)
    nullmax, vals = m_nullmax(th, Dd, rng, n_null, strata_of(P)[dev])
    say(f"    null loops on development (gamma-GT shuffled within sex and ten-year age band, {n_null} loops): largest likelihood ratio of the best of three sites {nullmax:.2f} ; "
        f"bar for the best site: the larger of {BAR_M:.2f} and this number")
    rc, _, n, deaths = m_sites(th, Dc)
    lines_m("locked control 2005-2014", rc, n, deaths)
    s = best_site(rd)
    rl, _, n, deaths = m_sites(th, D, delay=DELAY, sites=SITES if s is None else (s,))
    lines_m("all waves, entry five years after the examination", rl, n, deaths)
    out.update(ctl=rc, late=rl, nullmax=nullmax, null=vals)
    out["g2"], s = verdict_g2(rd, rc, rl, nullmax)
    if out["g2"] == "CONFIRMED":
        out["g3"] = verdict_g3(rd, rc, s)
    else:
        say("G3 (the site can be told): UNINFORMATIVE (not read: G2 not confirmed)")
    return out


# ---------------------------------------------------------------- safeguards
def line_k1(flag, counts, g, oe):
    same = all(tuple(counts[k]) == SIZES[k] for k in SIZES)
    ok = bool(flag and same and f"{g:.3f}" == "0.088" and f"{oe:.3f}" == "0.937")
    say(f"[{'PASS' if ok else 'FAIL'}] K1 zero-fix flag {'set' if flag else 'NOT set'} ; the base sample and model reproduce E21, E23 and E26: "
        + " ; ".join(f"{TEXT.get(k, 'all waves')} {counts[k][0]} adults ({SIZES[k][0]}), {counts[k][1]} cancer deaths ({SIZES[k][1]})" for k in SIZES)
        + f" ; g {g:.3f} per year (0.088) ; observed/expected on 2005-2014 {oe:.3f} (0.937)")
    return ok


def line_k2(b, ref):
    diff = float(np.max(np.abs(np.asarray(b) - np.asarray(ref))))
    ok = diff <= 0.0006
    say(f"[{'PASS' if ok else 'FAIL'}] K2 the coefficients of S on death from cancer, development, without gamma-GT, reproduce those printed by E26: "
        f"largest difference {diff:.4f} over {len(ref)} coefficients (allowed 0.0006)")
    return bool(ok)


def line_k3(null):
    q, mx = float(np.percentile(null, 95)), float(np.max(null))
    ok = q <= NULL_CEILING
    say(f"[{'PASS' if ok else 'FAIL'}] K3 null loops of step S (gamma-GT shuffled within sex and ten-year age band, {len(null)} loops): 95th percentile of the likelihood ratio {q:.2f} "
        f"(3.84 expected ; at most {NULL_CEILING:.2f} allowed), largest {mx:.2f} ; bar on development: the larger of {BAR:.2f} and this percentile")
    return bool(ok), q


def line_k4(P, stats, clipped):
    lg = P["lggt"]
    bad = int(np.sum(np.isnan(lg)))
    ok = bad == 0 and all(s > 0 for _, s in stats.values())
    say(f"[{'PASS' if ok else 'FAIL'}] K4 gamma-GT (variable LBXSGTSI, U/L) is known and between {GGT_RANGE[0]:.0f} and {GGT_RANGE[1]:.0f} U/L for all but {bad} of {len(lg)} adults (0 needed) ; "
        f"geometric mean in U/L (standard deviation of the logarithm) by wave: "
        + " ; ".join(f"{e26.YEAR0[w]}-{e26.YEAR0[w] + 1} {np.exp(m):.1f} ({s:.3f})" for w, (m, s) in sorted(stats.items()))
        + f" ; {clipped} values beyond {CLIP:.0f} standard deviations of their wave clipped")
    return bool(ok)


def line_k5(deaths):
    need = {k: 0.9 * SIM_DEATHS[k] for k in SIM_DEATHS}
    ok = all(deaths[k] >= need[k] for k in SIM_DEATHS)
    say(f"[{'PASS' if ok else 'FAIL'}] K5 the power of the self-test applies (cancer deaths, real against simulated, at least 90 % needed): "
        + " ; ".join(f"{TEXT[k]} {deaths[k]} ({SIM_DEATHS[k]:.0f})" for k in SIM_DEATHS))
    return bool(ok)


def line_gate(power, source):
    p = power[f"{GATE_EFFECT:.2f}"]
    ok = p >= GATE_POWER
    say(f"[{'PASS' if ok else 'FAIL'}] G power gate ({source}): G1 is CONFIRMED in {p:.2f} of simulated worlds of the real sizes with {GATE_EFFECT:.2f} per standard deviation planted "
        f"(at least {GATE_POWER:.2f} needed) ; {power['0.13']:.2f} with {LIT_SMALL:.2f} planted, {power['0.30']:.2f} with 0.30 ; "
        f"{power['nothing']:.2f} with nothing planted ; {power['first five years only']:.2f} when gamma-GT acts in the first five years only ; "
        f"{power['alcohol only']:.2f} when alcohol alone acts and raises gamma-GT")
    return bool(ok)


# ---------------------------------------------------------------- the whole analysis (real data and self-test)
def analyse(P, D, th, rng, k1, power, source, ref_s, n_null_s=N_NULL_S, n_null_m=N_NULL_M):
    """everything after the people are loaded. -> dict ; "g1" is None if a safeguard stopped the run."""
    res = {"g1": None, "m": None, "k": {"K1": bool(k1)}}
    dev = P["wave"] < FIRST_LATE
    P = dict(P)
    P["z"], stats, clipped = standardise(P["lggt"], P["wave"])
    res["k"]["K4"] = line_k4(P, stats, clipped)
    res["k"]["G"] = line_gate(power, source)
    T = table(P)
    late = T["a"] >= DELAY - 1e-9
    alc = ~np.isnan(P["wk"]) & ~np.isnan(P["heavy"])
    deaths = {"dev": int(P["e"][dev].sum()), "ctl": int(P["e"][~dev].sum()), "late": int((T["last"] * P["e"][T["p"]])[late].sum()), "alc": int(P["e"][alc].sum())}
    res["deaths"] = deaths
    res["k"]["K5"] = line_k5(deaths)
    say(f"  {len(P['e'])} adults, {int(P['e'].sum())} cancer deaths, {len(T['p'])} one-year intervals ; alcohol answers known for {int(alc.sum())} adults ; "
        f"gamma-GT among all adults: correlation with the inflammation composite {np.corrcoef(P['z'], P['infl'])[0, 1]:+.2f}, "
        f"with drinks per week (log) {np.corrcoef(P['z'][alc], P['wk'][alc])[0, 1]:+.2f}")
    if not all(res["k"].values()):
        say(f"E35: UNINFORMATIVE ({', '.join(k for k, ok in res['k'].items() if not ok)} failed)")
        return res
    Ds = designs(P, T)
    say("  step S — the statistical model of E26 with one more column: a = logarithm of the rate ratio of death from cancer per standard deviation of ln gamma-GT")
    r = {"dev": s_clause(P, T, Ds, "dev")}
    res["k"]["K2"] = line_k2(r["dev"]["b0"], r["dev"]["b0"] if ref_s is None else ref_s)
    if not res["k"]["K2"]:
        say("E35: UNINFORMATIVE (K2 failed)")
        return res
    null = s_null(P, T, Ds, rng, n_null_s, r["dev"]["ll0"])
    res["k"]["K3"], q = line_k3(null)
    bar_dev = max(BAR, q)
    line_s("dev", r["dev"], bar_dev)
    res["s"], res["bar_dev"] = r, bar_dev
    if not res["k"]["K3"]:
        say("E35: UNINFORMATIVE (K3 failed)")
        return res
    say("  the locked control is read here, once:")
    for c in CLAUSES_S[1:]:
        r[c] = s_clause(P, T, Ds, c)
        line_s(c, r[c], BAR)
    res["g1"] = verdict_g1(r, bar_dev)
    res["readout"] = lines_readout_s(P, T, Ds, r)
    if res["g1"] == "CONFIRMED":
        D = dict(D)
        D["Z_one"], D["Z_ggt"] = np.ones(len(D["e"])), P["z"]
        res["m"] = step_m(th, D, P, rng, n_null_m)
    else:
        not_read("G1 not confirmed")
    return res


def guarded(fn):
    """runs fn ; if it stops on an error the lines printed so far are kept and no verdict follows. -> exit code"""
    try:
        fn()
        return 0
    except Exception as err:
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {err}) ; no further line, no verdict")
        return 1


# ---------------------------------------------------------------- real data
def load(d):
    """the E14-E18 sample after the correction of E21 and the frozen cell model (e23.base), gamma-GT and the alcohol answers of E20."""
    import cell_leads_model as cl
    df, D, th, oe = e23.base(d)
    old = cl.leads(d, df.index, D["t0"], D["male"])
    labels = sorted(set(df["wave"]))
    wave = df["wave"].map({w: i for i, w in enumerate(labels)}).to_numpy()
    lg = df["lggt"].to_numpy(float)
    lg = np.where((lg >= np.log(GGT_RANGE[0])) & (lg <= np.log(GGT_RANGE[1])), lg, np.nan)
    P = {"age": D["t0"], "male": D["male"], "former": df["former"].to_numpy(float), "cur": df["cur"].to_numpy(float), "dose": D["Z_dose"],
         "dur": df["dur"].to_numpy(float), "infl": D["Z_infl"], "follow": D["t1"] - D["t0"], "e": D["e"], "wave": wave,
         "other": (df["dead"].to_numpy(bool) & (D["e"] == 0)).astype(float), "lggt": lg, "wk": old["wk"], "heavy": old["heavy"]}
    keep = P["follow"] > 0
    return {k: v[keep] for k, v in P.items()}, sub(D, keep), th, oe, int((~keep).sum())


def line_dropped(n):
    if n:
        say(f"  {n} people with no follow-up left out")


def counts_of(P):
    dev = P["wave"] < FIRST_LATE
    return {"all": (len(P["e"]), int(P["e"].sum())), "dev": (int(dev.sum()), int(P["e"][dev].sum())), "ctl": (int((~dev).sum()), int(P["e"][~dev].sum()))}


HEAD = ("E35 — GAMMA-GT: DOES THE LOGARITHM OF SERUM GAMMA-GLUTAMYL TRANSFERASE GO WITH LATER DEATH FROM CANCER? (NHANES 1999-2014; unweighted; "
        "corrected sample of E21; development 1999-2004, locked control 2005-2014 read once; an association, not a test for a person)")


# ---------------------------------------------------------------- self-test (simulated people only)
ENTRY_SIM = (-1.083, -0.285)


def world_s(rng, level, a=0.0, a_early=0.0, alc_haz=0.0, alc_ggt=0.3, alc_noise=0.5, n_dev=SIZES["dev"][0], n_ctl=SIZES["ctl"][0]):
    """simulated people of the real sizes, cancer death and other death competing, year by year (a Poisson world: step S only)."""
    n = n_dev + n_ctl
    wave = np.concatenate([rng.integers(0, 3, n_dev), rng.integers(3, 8, n_ctl)])
    age = rng.uniform(20, 85, n)
    male = (rng.random(n) < 0.48).astype(float)
    smk = rng.random(n) < 0.47
    quit_ = smk & (rng.random(n) < 0.55)
    cur = (smk & ~quit_).astype(float)
    dur = np.where(smk, rng.uniform(0.2, 1.0, n) * np.minimum(age - 16, 45) / 10, 0.0)
    dose = np.log1p(np.exp(rng.normal(0, 0.5, n) + 1.2 * cur + 0.2 * quit_))
    infl = 0.64 * rng.normal(0, 1, n)
    u = rng.normal(0, 1, n)                                              # how much a person drinks (not observed)
    zraw = alc_ggt * u + 0.15 * infl / 0.64 + np.sqrt(1 - alc_ggt ** 2 - 0.15 ** 2) * rng.normal(0, 1, n)
    zc = np.clip(zraw, -CLIP, CLIP)
    told = u + alc_noise * rng.normal(0, 1, n)                           # what the person tells
    wk = np.where(told > -0.6, np.log1p(np.exp(1.0 + 0.9 * told)), 0.0)
    heavy = (told + 0.3 * rng.normal(0, 1, n) > 1.4).astype(float)
    miss = rng.random(n) < 0.09
    wk, heavy = np.where(miss, np.nan, wk), np.where(miss, np.nan, heavy)
    fmax = 20.5 - 2.0 * wave
    lin_c = np.where(wave < 3, level["dev"], level["ctl"]) + 0.5 * male + 0.9 * (dose - dose.mean()) + 0.2 * cur + 0.293 * infl + a * zc + alc_haz * u
    lin_o = level["other"] + 0.3 * male + 0.45 * (dose - dose.mean()) + 0.54 * infl + 0.15 * zc
    follow, e, other = fmax.copy(), np.zeros(n), np.zeros(n)
    alive = np.ones(n, bool)
    for j in range(21):
        idx = np.flatnonzero(alive & (fmax > j))
        if len(idx) == 0:
            break
        at = age[idx] + j + 0.5
        hc = np.exp(lin_c[idx] + 0.82 * (at - 60) / 10 + ENTRY_SIM[0] * (j < 1) + ENTRY_SIM[1] * (1 <= j < 5) + a_early * zc[idx] * (j < 5))
        ho = np.exp(lin_o[idx] + 0.95 * (at - 60) / 10)
        t = rng.exponential(1.0, len(idx)) / (hc + ho)
        die = t < np.minimum(1.0, fmax[idx] - j)
        who = idx[die]
        is_c = rng.random(die.sum()) < (hc / (hc + ho))[die]
        follow[who] = j + t[die]
        e[who], other[who] = is_c, ~is_c
        alive[who] = False
    return {"age": age, "male": male, "former": quit_.astype(float), "cur": cur, "dose": dose, "dur": dur, "infl": infl, "follow": follow, "e": e, "other": other,
            "wave": wave, "lggt": 3.1 + 0.62 * zraw + (wave >= 3) * (0.15 + 0.06 * zraw), "wk": wk, "heavy": heavy}      # another laboratory method from 2005


def calibrate(rng):
    """levels such that the simulated numbers of deaths are the real ones (cancer: 569 and 466 ; other deaths on development: 2232, from the log of E27)."""
    level = {"dev": -6.3, "ctl": -6.3, "other": -5.2}
    for _ in range(4):
        got = np.zeros(3)
        for _ in range(2):
            P = world_s(rng, level)
            dev = P["wave"] < 3
            got += [P["e"][dev].sum(), P["e"][~dev].sum(), P["other"][dev].sum()]
        for k, target, g in zip(("dev", "ctl", "other"), (SIZES["dev"][1], SIZES["ctl"][1], 2232), got):
            level[k] += float(np.log(2 * target / max(g, 1.0)))
    return level


CONFIGS = {"nothing": {}, "0.13": {"a": LIT_SMALL}, "0.20": {"a": GATE_EFFECT}, "0.30": {"a": 0.30},
           "first five years only": {"a_early": 0.50}, "alcohol only": {"alc_haz": 0.45, "alc_ggt": 0.55, "alc_noise": 0.1}}


def power_worlds(rng, level, n_worlds=N_WORLDS):
    """-> ({configuration: share of worlds with G1 confirmed}, mean cancer deaths by clause, {configuration: mean coefficient on development})"""
    share, mean_a, deaths = {}, {}, []
    for name, kw in CONFIGS.items():
        hits, coef = 0, []
        for _ in range(n_worlds[name]):
            P = world_s(rng, level, **kw)
            P["z"] = standardise(P["lggt"], P["wave"])[0]
            ok, res = g1_quiet(P, table(P))
            hits += ok
            coef.append(res["dev"]["a"])
            if name == "nothing":
                deaths.append([res[c]["deaths"] for c in CLAUSES_S])
        share[name], mean_a[name] = round(hits / n_worlds[name], 4), float(np.mean(coef))
    return share, dict(zip(CLAUSES_S, np.mean(deaths, 0))), mean_a


def world_m(rng, n, th, site, a):
    """simulated people from the cell model itself (engine of E17), gamma-GT on one site ; another death may end the follow-up."""
    import coupling_loop as c25
    t0 = rng.uniform(30, 80, n)
    smk = rng.random(n) < 0.45
    start = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 6), np.inf)
    quit_ = smk & (rng.random(n) < 0.5)
    stop = np.where(quit_, start + 5 + rng.random(n) * np.maximum(t0 - start - 5.5, 0.1), np.inf)
    wave = rng.integers(0, 8, n)
    u = rng.normal(0, 1, n)
    zraw = 0.3 * u + np.sqrt(1 - 0.09) * rng.normal(0, 1, n)
    D = {"male": (rng.random(n) < 0.5).astype(float), "Z_dose": np.abs(rng.normal(0.7, 0.4, n)) + 0.4 * smk, "Z_infl": rng.normal(0, 1, n),
         "smk_on": start, "smk_off": stop, "t0": t0, "Z_ggt": np.clip(zraw, -CLIP, CLIP)}
    t1, e = c25.simulate(np.concatenate([th, [a]]), D, BASE_A + [("Z", "ggt", site)], rng)
    t_other = t0 + rng.exponential(1.0, n) / (0.006 * np.exp(0.09 * (t0 - 55)))
    end = np.minimum(np.minimum(t1, t0 + 20.0 - 2.0 * wave), t_other)
    e = np.where(end < t1, 0.0, e)
    other = ((t_other <= end) & (e == 0)).astype(float)
    D["t1"], D["e"] = end, e
    del D["Z_ggt"]
    told = u + 0.5 * rng.normal(0, 1, n)
    miss = rng.random(n) < 0.09
    P = {"age": t0, "male": D["male"], "former": quit_.astype(float), "cur": (smk & ~quit_).astype(float), "dose": D["Z_dose"],
         "dur": np.where(smk, (np.minimum(stop, t0) - start) / 10, 0.0), "infl": D["Z_infl"], "follow": end - t0, "e": e, "other": other, "wave": wave,
         "lggt": 3.1 + 0.62 * zraw, "wk": np.where(miss, np.nan, np.where(told > -0.6, np.log1p(np.exp(1.0 + 0.9 * told)), 0.0)),
         "heavy": np.where(miss, np.nan, (told > 1.4).astype(float))}
    return P, D


def selftest() -> int:
    import time
    clock = time.process_time()
    rng = np.random.default_rng(SEED)
    ok = {}
    say("SELFTEST (simulated people only ; nothing is written to results/) ; the heading of the real run reads:")
    say(HEAD)
    line_dropped(0)
    line_dropped(2)
    # ---- pure pieces
    lg = np.array([1.0, 2.0, 3.0, 4.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 20.0, 21.0, 22.0, 23.0, 24.0, 25.0, 26.0, 27.0, 28.0, 29.0, 500.0])
    z, stats, nclip = standardise(lg, np.array([0] * 4 + [1] * 20))
    m = stats[0][0]
    st = np.array([0, 0, 0, 1, 1, 1])
    sh = shuffled(rng, np.arange(6.0), st, np.array([0, 1, 2, 3, 4]))
    ok["pieces"] = (abs(m - 2.5) < 1e-12 and abs(z[:4].std() - 1) < 1e-12 and abs(z[:4].mean()) < 1e-12 and z[-1] == CLIP and nclip == 1 and len(stats) == 2 and set(sh[:3]) == {0.0, 1.0, 2.0} and set(sh[3:5]) == {3.0, 4.0}
                    and sh[5] == 5.0 and abs(BAR - 3.841) < 1e-3 and abs(BAR_M - 5.731) < 1e-3
                    and best_site({"r": (0.1, 2.0), "g": (-0.1, 9.0), "rho": (0.2, 3.0)}) == "rho" and best_site({"r": (-0.1, 2.0), "g": (-0.1, 9.0), "rho": (-0.2, 3.0)}) is None
                    and holds({"a": 0.1, "lr": 4.0}, BAR) and not holds({"a": -0.1, "lr": 9.0}, BAR) and not holds({"a": 0.1, "lr": 3.8}, BAR))
    say("  the verdict rules and the safeguards on hand-made numbers (the lines below are not results ; the [FAIL] lines are wanted):")
    f = lambda a, lr: {"a": a, "se": 0.05, "lr": lr, "n": 10, "deaths": 5}          # noqa: E731
    good = {c: f(0.2, 9.0) for c in CLAUSES_S}
    ok["G1 rule"] = (verdict_g1(good, BAR) == "CONFIRMED" and verdict_g1(good, 9.5) == "REFUTED" and verdict_g1({**good, "ctl": f(-0.2, 9.0)}, BAR) == "REFUTED"
                     and verdict_g1({**good, "late": f(0.2, 3.0)}, BAR) == "REFUTED" and verdict_g1({**good, "alc": f(0.2, 3.0)}, BAR) == "REFUTED"
                     and verdict_g1({**good, "dev": f(0.2, 3.0)}, BAR) == "REFUTED")
    line_s("ctl", f(0.2, 9.0), BAR)
    three = lambda r, g, rho: {"r": r, "g": g, "rho": rho}                           # noqa: E731
    dv = three((0.2, 12.0), (0.01, 6.0), (0.1, 5.0))
    ok["G2 rule"] = (verdict_g2(dv, dv, {"r": (0.2, 6.0)}, 4.0) == ("CONFIRMED", "r") and verdict_g2(dv, dv, {"r": (0.2, 6.0)}, 13.0)[0] == "REFUTED"
                     and verdict_g2(dv, three((-0.2, 9.0), (0.1, 9.0), (0.1, 9.0)), {"r": (0.2, 6.0)}, 4.0)[0] == "REFUTED"
                     and verdict_g2(dv, dv, {"r": (0.2, 3.0)}, 4.0)[0] == "REFUTED" and verdict_g2(three((0.2, 5.0), (0.01, 4.0), (0.1, 3.0)), dv, {"r": (0.2, 6.0)}, 4.0)[0] == "REFUTED"
                     and verdict_g2(three((-0.2, 5.0), (-0.01, 4.0), (-0.1, 3.0)), dv, {}, 4.0) == ("REFUTED", None))
    ok["G3 rule"] = (verdict_g3(dv, dv, "r") == "CONFIRMED" and verdict_g3(dv, three((0.2, 12.0), (0.01, 9.0), (0.1, 5.0)), "r") == "REFUTED"
                     and verdict_g3(dv, three((0.2, 6.0), (0.01, 12.0), (0.1, 1.0)), "r") == "REFUTED")
    mark = len(OUT)
    not_read("a hand-made reason")
    ok["not read"] = OUT[mark:] == ["G2 (log gamma-GT is kept in the cell model on one site): UNINFORMATIVE (not read: a hand-made reason)",
                                    "G3 (the site can be told): UNINFORMATIVE (not read: a hand-made reason)"]
    real = {k: v for k, v in SIZES.items()}
    ok["K1 bites"] = (line_k1(True, real, 0.0881, 0.9371) and not line_k1(False, real, 0.088, 0.937) and not line_k1(True, {**real, "ctl": (19785, 465)}, 0.088, 0.937)
                      and not line_k1(True, real, 0.089, 0.937) and not line_k1(True, real, 0.088, 0.94))
    ref = np.array(E26_S)
    ok["K2 bites"] = line_k2(ref + 0.0005, ref) and not line_k2(ref + 0.002, ref)
    ok["K3 bites"] = line_k3(np.linspace(0, 4.0, 200))[0] and not line_k3(np.linspace(0, 8.0, 200))[0] and abs(line_k3(np.linspace(0, 4.0, 201))[1] - 3.8) < 1e-9
    ok["K6 bites"] = line_k6(1.0004) and not line_k6(1.02)
    pw = {"nothing": 0.02, "0.13": 0.5, "0.20": 0.85, "0.30": 1.0, "first five years only": 0.03, "alcohol only": 0.05}
    ok["gate bites"] = line_gate(pw, "hand-made") and not line_gate({**pw, "0.20": 0.79}, "hand-made")
    code = guarded(lambda: (_ for _ in ()).throw(ValueError("hand-made error")))
    ok["error path"] = code == 1 and "THE RUN STOPPED ON AN ERROR" in OUT[-1] and guarded(lambda: None) == 0

    # ---- step S: power at the real sizes
    say("  POWER OF STEP S (simulated worlds of the real sizes ; in these worlds the bar on development is the plain 3.84, without null loops)")
    level = calibrate(rng)
    say("    levels set for the real numbers of deaths: " + " ; ".join(f"{k} {v:.2f}" for k, v in level.items()))
    share, deaths, mean_a = power_worlds(rng, level)
    say("    mean cancer deaths in the simulated worlds: " + " ; ".join(f"{TEXT[c]} {deaths[c]:.0f}" for c in CLAUSES_S))
    say("    mean coefficient on development: " + " ; ".join(f"{k} {v:+.3f}" for k, v in mean_a.items()) + " ; worlds: " + " ; ".join(f"{k} {v}" for k, v in N_WORLDS.items()))
    gate = line_gate(share, "computed now")
    recorded = all(POWER_READ[k] is not None and abs(POWER_READ[k] - share[k]) < 1e-6 for k in share) and all(
        abs(SIM_DEATHS[k] - round(deaths[k])) < 0.5 for k in CLAUSES_S)
    say(f"    numbers recorded in the script for the real run: {'the same' if recorded else 'DIFFERENT — copy the numbers above into POWER_READ and SIM_DEATHS'} "
        f"(computed: {share} ; deaths " + ", ".join(f"{c} {deaths[c]:.0f}" for c in CLAUSES_S) + ")")
    ok["power"] = gate and share["nothing"] <= 0.05 and share["first five years only"] <= 0.10 and share["alcohol only"] <= 0.15 and share["0.30"] >= share["0.20"] >= share["0.13"]
    ok["recovered"] = abs(mean_a["0.20"] - 0.20) < 0.03 and abs(mean_a["nothing"]) < 0.03 and abs(mean_a["0.13"] - 0.13) < 0.03
    ok["sizes"] = abs(deaths["dev"] / SIZES["dev"][1] - 1) < 0.08 and abs(deaths["ctl"] / SIZES["ctl"][1] - 1) < 0.08
    ok["recorded"] = recorded
    power = share

    # ---- the whole analysis on worlds made by the cell model itself (smaller than the real sample: one fit of the cell model is slow)
    th_true = np.array([-1.8, -1.3, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.35, 0.5, 0.3])
    n = 9000
    sizes_kept, sim_kept = dict(SIZES), dict(SIM_DEATHS)

    def frozen(P, D):
        """as in the real run, the level of the frozen model is the one fitted on the development people (the other numbers are the true ones)."""
        Dd = sub(D, P["wave"] < FIRST_LATE)
        Dd["Z_one"] = np.ones(len(Dd["e"]))
        out = th_true.copy()
        out[:2] += m_null(th_true, Dd)[0][-1]
        return out

    def run(P, D, th, n_null_s, n_null_m, k1=True, pw=power):
        c = counts_of(P)
        d5 = int(np.sum((P["e"] == 1) & (P["follow"] >= DELAY)))
        alc = int(P["e"][~np.isnan(P["wk"]) & ~np.isnan(P["heavy"])].sum())
        SIM_DEATHS.update(dev=c["dev"][1], ctl=c["ctl"][1], late=d5, alc=alc)          # K5 is given the sizes of this small world
        return analyse(P, D, th, rng, k1, pw, "computed now", None, n_null_s, n_null_m)

    say(f"  WORLD A — {n} people made by the cell model ; planted: gamma-GT on the rate of first alterations, +0.30 per standard deviation")
    PA, DA = world_m(rng, n, th_true, "r", 0.30)
    mark = len(OUT)
    thA = frozen(PA, DA)
    A = run(PA, DA, thA, 60, 3)
    ok["A kept"] = (A["g1"] == "CONFIRMED" and A["m"] is not None and A["m"]["g2"] == "CONFIRMED" and abs(A["s"]["dev"]["a"] - 0.30) < 0.12
                    and abs(A["m"]["dev"]["r"][0] - 0.30) < 0.12 and 0.6 < A["m"]["dev"]["r"][1] / A["s"]["dev"]["lr"] < 1.6 and A["m"]["g3"] in ("CONFIRMED", "REFUTED")
                    and all(A["k"].values()) and A["m"]["nullmax"] < A["m"]["dev"]["r"][1])
    ok["A lines"] = sum(s.startswith("G1 (") for s in OUT[mark:]) == 1 and sum(s.startswith("G2 (") for s in OUT[mark:]) == 1 and sum(s.startswith("G3 (") for s in OUT[mark:]) == 1
    cA, n5, d5 = counts_of(PA), int(np.sum(PA["follow"] > DELAY)), int(np.sum((PA["e"] == 1) & (PA["follow"] > DELAY)))
    ok["A step M people"] = all(any(s.startswith(t) for s in OUT[mark:]) for t in (       # added by the audit: step M reads the right people in each clause
        f"    development 1999-2004 ({cA['dev'][0]} adults, {cA['dev'][1]} cancer deaths): ",
        f"    locked control 2005-2014 ({cA['ctl'][0]} adults, {cA['ctl'][1]} cancer deaths): ",
        f"    all waves, entry five years after the examination ({n5} adults, {d5} cancer deaths): "))
    ok["A readout"] = A["readout"]["other"]["deaths"] > 300 and abs(A["readout"]["other"]["a"]) < 0.15 and A["readout"]["all"]["lr"] > A["s"]["dev"]["lr"]

    say(f"  WORLD N — {n} people made by the cell model ; nothing planted")
    PN, DN = world_m(rng, n, th_true, "r", 0.0)
    th = frozen(PN, DN)
    mark = len(OUT)
    N = run(PN, DN, th, 60, 1)
    new = OUT[mark:]
    ok["N not flagged"] = (N["g1"] == "REFUTED" and N["m"] is None and all(N["k"].values())
                           and new[-2:] == ["G2 (log gamma-GT is kept in the cell model on one site): UNINFORMATIVE (not read: G1 not confirmed)",
                                            "G3 (the site can be told): UNINFORMATIVE (not read: G1 not confirmed)"])
    say("  WORLD N again, step M forced by hand (in a real run it would not be read): it must not keep the term")
    DNm = dict(DN)
    PNz = dict(PN)
    PNz["z"] = standardise(PN["lggt"], PN["wave"])[0]
    DNm["Z_one"], DNm["Z_ggt"] = np.ones(n), PNz["z"]
    Nm = step_m(th, DNm, PNz, rng, 1)
    ok["N step M"] = Nm["g2"] == "REFUTED" and Nm["g3"] is None and abs(Nm["level"] - 1) < 0.005

    say("  WORLD G — planted on clonal growth: its logarithm +0.05 per standard deviation ; step M alone, all simulated people: the term must be seen on the growth site")
    PG, DG = world_m(rng, n, th_true, "g", 0.05)
    PG["z"] = standardise(PG["lggt"], PG["wave"])[0]
    DG["Z_one"], DG["Z_ggt"] = np.ones(n), PG["z"]
    rg, lvl, ng, dg = m_sites(th_true, DG)
    lines_m("all simulated people", rg, ng, dg)
    say(f"    best site: {cw.NAME.get(best_site(rg), 'none')} (the sites are not expected to be told apart: E18)")
    ok["G site"] = abs(rg["g"][0] - 0.05) < 0.025 and rg["g"][1] > BAR_M

    say("  STOP PATHS (each must end without a verdict line ; the [FAIL] lines are wanted)")

    def stopped(res, lines, which):
        v = [s for s in lines if s.startswith(("G1 (", "G2 (", "G3 ("))]
        return res["g1"] is None and res["m"] is None and not v and lines[-1].startswith("E35: UNINFORMATIVE") and which in lines[-1]

    mark = len(OUT)
    r1 = run(PN, DN, th, 5, 1, k1=False)
    ok["K1 stops"] = stopped(r1, OUT[mark:], "K1") and "s" not in r1
    mark = len(OUT)
    r2 = run(PN, DN, th, 5, 1, pw={**power, f"{GATE_EFFECT:.2f}": 0.5})
    ok["gate stops"] = stopped(r2, OUT[mark:], "G failed") and "s" not in r2
    Pb = dict(PN)
    Pb["lggt"] = PN["lggt"].copy()
    Pb["lggt"][:3] = np.nan
    mark = len(OUT)
    r3 = run(Pb, DN, th, 5, 1)
    ok["K4 stops"] = stopped(r3, OUT[mark:], "K4")
    mark = len(OUT)
    c = counts_of(PN)
    SIM_DEATHS.update(dev=c["dev"][1], ctl=c["ctl"][1], late=10 ** 6, alc=1)
    r4 = analyse(PN, DN, th, rng, True, power, "computed now", None, 5, 1)
    ok["K5 stops"] = stopped(r4, OUT[mark:], "K5")
    SIM_DEATHS.update(late=1)
    mark = len(OUT)
    r5 = analyse(PN, DN, th, rng, True, power, "computed now", np.array(E26_S), 5, 1)
    ok["K2 stops"] = stopped(r5, OUT[mark:], "K2") and "s" not in r5
    global NULL_CEILING
    kept = NULL_CEILING
    NULL_CEILING = -1.0
    mark = len(OUT)
    try:
        r6 = analyse(PN, DN, th, rng, True, power, "computed now", None, 5, 1)
    finally:
        NULL_CEILING = kept
    ok["K3 stops"] = stopped(r6, OUT[mark:], "K3") and "ctl" not in r6["s"] and not any("locked control" in s and "adults" in s for s in OUT[mark:])
    say("  K6 failed by hand (a wrong frozen model is given to step M): G2 and G3 must not be read")
    mark = len(OUT)
    wrong = th.copy()
    wrong[:2] += 0.2
    r7 = step_m(wrong, DNm, PNz, rng, 1)
    ok["K6 stops"] = r7["g2"] is None and r7["g3"] is None and "dev" not in r7 and OUT[-1] == "G3 (the site can be told): UNINFORMATIVE (not read: K6 failed)" and len(OUT) - mark == 4
    # added by the audit: the percentile of the null loops really enters the bar of the development clause
    say("  THE BAR OF THE DEVELOPMENT CLAUSE — world A again, null loops made by hand (all at 1000): the development clause must fail and G1 be REFUTED")
    global s_null
    kept_null, kept = s_null, NULL_CEILING
    s_null, NULL_CEILING = (lambda *a, **k: np.full(200, 1000.0)), 2000.0
    mark = len(OUT)
    try:
        r8 = run(PA, DA, thA, 5, 1)
    finally:
        s_null, NULL_CEILING = kept_null, kept
    ok["bar wired"] = (r8["g1"] == "REFUTED" and r8["bar_dev"] == 1000.0 and r8["m"] is None and r8["k"]["K3"]
                       and any(s.startswith("G1 (") and "that fail: development 1999-2004): REFUTED" in s for s in OUT[mark:]))
    SIZES.update(sizes_kept)
    SIM_DEATHS.update(sim_kept)
    say(f"  processor time of the self-test: {(time.process_time() - clock) / 60:.1f} minutes")
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", ok)
    return 0 if all(ok.values()) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if not RERUN:
        print("run with ELENCHUS_ZERO_FIX=1 (the corrected sample of E21 is the reference)")
        return 2
    d = Path(sys.argv[1])
    rng = np.random.default_rng(SEED)
    say(HEAD)

    def body():
        P, D, th, oe, dropped = load(d)
        line_dropped(dropped)
        k1 = line_k1(RERUN, counts_of(P), float(np.exp(th[2])), oe)
        analyse(P, D, th, rng, k1, POWER_READ, "read in the self-test of 2026-11-22", E26_S)

    code = guarded(body)
    (HERE.parent / "results" / LOG).write_text("\n".join(OUT) + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
