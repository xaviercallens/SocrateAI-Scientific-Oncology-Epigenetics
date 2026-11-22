#!/usr/bin/env python3
"""E37 — a panel of routine blood biomarkers and later death from cancer (NHANES 1999-2014, public linked mortality).

Pre-registration: protocol/PREREG-E37-biomarker-panel.md

Thirty-two routine blood measures, each added alone to the statistical model S of cellmodel/dual.py (one-year intervals,
age curve, sex, four tobacco terms, two entry terms; the inflammation composite is taken out because three markers of
the panel make it). Development: the people examined in 1999-2004. Locked control: those examined in 2005-2014, read
once and only for what passes on development. The cell model is neither used nor changed.
Nothing here detects or screens a cancer; nothing is for a person.

Usage:  ELENCHUS_ZERO_FIX=1 python3 -P sim/biomarker_panel.py --selftest
        ELENCHUS_ZERO_FIX=1 python3 -P sim/biomarker_panel.py POOL        (one run ; POOL = directory of the survey files)
"""
from __future__ import annotations

import os
import sys
import warnings
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):       # one core
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402
from scipy.stats import binom, chi2  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
import dual  # noqa: E402
import dual_model as e26  # noqa: E402
import specificity as e27  # noqa: E402
from mechanistic_model_v2 import RERUN  # noqa: E402

warnings.filterwarnings("ignore")
OUT = []
LOG = "biomarker_panel_log.txt"
SEED, N_NULL = 37, 200
DELAY, CLIP, SHIFT = 5.0, 4.0, 0.1
FIRST_LATE = e26.FIRST_LATE                          # waves 0-2 are 1999-2004
NEW, SEEN = "new", "already seen"
# (key, printed name, file, variable names over the waves, transform, status, where it was seen)
# transform, fixed on the marginal distributions only (pre-registration, section 1): "log" if the skewness of the raw values is above 1,
# "logc" = ln(x + 0.1) if moreover some values are zero, "raw" otherwise.
PANEL = [
    ("alt", "alanine aminotransferase (ALT)", "bio", ("LBXSATSI",), "log", SEEN, "E10-b share ; E10, E11 feature"),
    ("ast", "aspartate aminotransferase (AST)", "bio", ("LBXSASSI",), "log", NEW, ""),
    ("ggt", "gamma-glutamyl transferase (gamma-GT)", "bio", ("LBXSGTSI",), "log", SEEN, "E10-b share ; E14 index ; E35 (alone, the same day)"),
    ("alp", "alkaline phosphatase", "bio", ("LBXSAPSI", "LBDSAPSI"), "log", NEW, ""),
    ("bili", "total bilirubin", "bio", ("LBXSTB", "LBDSTB"), "log", NEW, ""),
    ("alb", "albumin", "bio", ("LBXSAL",), "raw", SEEN, "E9, E10-b, E27 ; in the composite"),
    ("tp", "total protein", "bio", ("LBXSTP",), "raw", NEW, ""),
    ("creat", "creatinine", "bio", ("LBXSCR", "LBDSCR"), "log", SEEN, "E9 ; E10 feature"),
    ("bun", "urea nitrogen", "bio", ("LBXSBU",), "log", NEW, ""),
    ("ua", "uric acid", "bio", ("LBXSUA",), "raw", SEEN, "E10-b share ; E10 feature"),
    ("gluc", "glucose (serum)", "bio", ("LBXSGL",), "log", SEEN, "E10-b share ; E10 feature"),
    ("chol", "total cholesterol", "bio", ("LBXSCH",), "raw", SEEN, "E10-b share ; E10 feature"),
    ("tg", "triglycerides", "bio", ("LBXSTR",), "log", SEEN, "E10-b share ; E10 feature"),
    ("ca", "calcium", "bio", ("LBXSCA",), "raw", NEW, ""),
    ("phos", "phosphorus", "bio", ("LBXSPH", "LBDSPH"), "raw", NEW, ""),
    ("iron", "iron", "bio", ("LBXSIR",), "raw", NEW, ""),
    ("na", "sodium", "bio", ("LBXSNASI",), "raw", NEW, ""),
    ("k", "potassium", "bio", ("LBXSKSI",), "raw", NEW, ""),
    ("cl", "chloride", "bio", ("LBXSCLSI",), "raw", NEW, ""),
    ("bicarb", "bicarbonate", "bio", ("LBXSC3SI",), "raw", NEW, ""),
    ("ldh", "lactate dehydrogenase", "bio", ("LBXSLDSI", "LBDSLDSI"), "log", SEEN, "E23, E27"),
    ("hb", "haemoglobin", "cbc", ("LBXHGB",), "raw", SEEN, "E9, E10-b"),
    ("rdw", "red cell distribution width", "cbc", ("LBXRDW",), "log", SEEN, "E9, E10, E27 ; in the composite"),
    ("mcv", "mean cell volume", "cbc", ("LBXMCVSI",), "raw", SEEN, "E9, E10-b"),
    ("plt", "platelets", "cbc", ("LBXPLTSI",), "raw", SEEN, "E9 ; E10 feature"),
    ("wbc", "white cells", "cbc", ("LBXWBCSI",), "log", SEEN, "E9-b, E10-b ; in the composite"),
    ("lym", "lymphocytes (number)", "cbc", ("LBDLYMNO",), "log", SEEN, "E9 (percentage), E25 (number)"),
    ("neu", "neutrophils (number)", "cbc", ("LBDNENO",), "log", SEEN, "E10-b (percentage), E25 (ratio)"),
    ("mono", "monocytes (number)", "cbc", ("LBDMONO",), "logc", NEW, ""),
    ("eos", "eosinophils (number)", "cbc", ("LBDEONO",), "logc", NEW, ""),
    ("crp", "C-reactive protein (1999-2010 only)", "crp", ("LBXCRP",), "log", SEEN, "E9, E10-b"),
    ("a1c", "glycohaemoglobin", "ghb", ("LBXGH",), "log", SEEN, "E10-b share ; E14 index"),
]
KEYS = [m[0] for m in PANEL]
NAME = {m[0]: m[1] for m in PANEL}
HOW = {m[0]: m[4] for m in PANEL}
STATUS = {m[0]: m[5] for m in PANEL}
WHERE = {m[0]: m[6] for m in PANEL}
IDX = {k: i for i, k in enumerate(KEYS)}
M = len(PANEL)
NEW_KEYS = [k for k in KEYS if STATUS[k] == NEW]
LIVER = ["alt", "ast", "ggt", "alp", "bili"]
PARTIAL = {"crp": (0, 1, 2, 3, 4, 5)}                # held in these waves only ; not needed to enter the panel sample
CONTROL = "rdw"                                      # K3: the positive control, already seen (E9, E27)
BAR = float(chi2.isf(0.05, 1))                       # 3.84
BONF = float(chi2.isf(0.05 / M, 1))                  # 10.00 for 32 markers (10.0034)
BAR5 = float(chi2.isf(0.05, len(LIVER)))             # 11.07: five coefficients at once
CEILING = 3.0                                        # K4: a null percentile may lie at most this far above its chi-square bar
GATE_EFFECT, GATE_POWER, SMALL_EFFECT = 0.20, 0.80, 0.13
N_PW = {"0.20": 100, "0.13": 50, "liver": 60}        # simulated outcomes on the real design
KEEP_ADULTS, KEEP_DEATHS, KNOWN_SHARE = 0.97, 0.95, 0.90
# what earlier tests printed (results/dual_model_log.txt)
E26_S = [-11.871, 0.819, 0.145, -1.345, 0.527, 0.011, 0.172, 0.445, 0.111, 0.293, -1.083, -0.285]
SIZES = {"all": (31275, 1035), "dev": (11490, 569), "ctl": (19785, 466)}
COL_INFL, ENTRY = 9, (10, 11)                        # columns of dual_model.features
BASE = [j for j in range(12) if j != COL_INFL]       # S without the inflammation composite
# read in the self-test of 2026-11-22 (simulated people of the real sizes) ; the self-test checks that it still computes these numbers
POWER_READ = {"0.20": 0.91, "0.13": 0.32, "liver": 0.9, "nothing, any marker kept": 0.025, "nothing, liver group": 0.0,
              "first five years only": 0.0, "alcohol only, liver group": 0.1667}
N_WORLDS = {"nothing": 40, "first five years only": 15, "alcohol only": 12}
TEXT = {"dev": "development 1999-2004", "ctl": "locked control 2005-2014", "late": "all waves, first five years left out", "alc": "all waves, alcohol in both models"}


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- the markers
def transform(v, how):
    """raw value -> the scale on which the marker enters. A stored zero (about 5e-79 in the transport files) is a zero."""
    v = np.asarray(v, float)
    v = np.where(np.abs(v) < 1e-6, 0.0, v)
    if how == "logc":
        return np.where(v >= 0, np.log(np.maximum(v, 0.0) + SHIFT), np.nan)
    ok = v > 0
    return np.where(ok, np.log(np.where(ok, v, 1.0)) if how == "log" else v, np.nan)


def standardise(V, wave):
    """each marker: transformed, minus the mean of its two-year wave, over the standard deviation of that wave, clipped at +-4.
    -> (Z, {key: {wave: (mean, standard deviation, number known)}}, {key: number clipped})"""
    Z, stats, clipped = np.full(V.shape, np.nan), {}, {}
    for j, key in enumerate(KEYS):
        t = transform(V[:, j], HOW[key])
        stats[key] = {}
        for w in np.unique(wave):
            k = (wave == w) & ~np.isnan(t)
            if k.sum() < 2:
                stats[key][int(w)] = (float("nan"), float("nan"), int(k.sum()))
                continue
            m, s = float(t[k].mean()), float(t[k].std())
            stats[key][int(w)] = (m, s, int(k.sum()))
            if s > 0:
                Z[k, j] = (t[k] - m) / s
        clipped[key] = int(np.nansum(np.abs(Z[:, j]) > CLIP))
    return np.clip(Z, -CLIP, CLIP), stats, clipped


def complete(V):
    """people for whom every marker of the panel is known and usable, C-reactive protein apart."""
    ok = np.ones(len(V), bool)
    for j, key in enumerate(KEYS):
        if key not in PARTIAL:
            ok &= ~np.isnan(transform(V[:, j], HOW[key]))
    return ok


def strata_of(P):
    return (P["male"] * 100 + (np.minimum(P["age"], 89) // 10) * 10 + P["wave"]).astype(int)


def permuted(rng, strata):
    """an order of the people in which each one is replaced by someone of the same stratum."""
    out = np.arange(len(strata))
    for s in np.unique(strata):
        k = np.flatnonzero(strata == s)
        out[k] = rng.permutation(k)
    return out


# ---------------------------------------------------------------- the Poisson layer
def newton(X, y, off, start=None, cov=False):
    """the log-linear Poisson model of cellmodel/dual.py, same likelihood, with a starting point. -> (coefficients, log-likelihood, covariance or None)"""
    k = X.shape[1]
    if start is None:
        b = np.zeros(k)
        b[0] = np.log(max(y.sum(), 0.5) / np.exp(off).sum())
    else:
        b = np.array(start, float)

    def at(v):
        eta = np.clip(X @ v + off, -700, 700)
        mu = np.exp(eta)
        return float(y @ eta - mu.sum()), mu

    ll, mu = at(b)
    for _ in range(100):
        step = np.linalg.solve((X * mu[:, None]).T @ X, X.T @ (y - mu))
        f = 1.0
        while True:
            cand = b + f * step
            llc, muc = at(cand)
            if llc >= ll - 1e-10 or f < 1e-6:
                break
            f /= 2
        done = abs(llc - ll) < 1e-10 * (1 + abs(ll))
        b, ll, mu = cand, llc, muc
        if done:
            break
    return b, ll, (np.linalg.inv((X * mu[:, None]).T @ X) if cov else None)


def table(P):
    """one-year intervals since the examination ; `last` marks the interval in which the follow-up of a person ends."""
    p, a, b, last = dual.intervals(P["follow"], np.ones(len(P["follow"])))
    return {"p": p, "a": a, "b": b, "last": last, "X": e26.features(P, p, a, b)}


def clause(P, T, name):
    """-> (rows, columns of dual_model.features, extra person-level columns or None). The inflammation composite is never in."""
    p = T["p"]
    if name == "dev":
        return P["wave"][p] < FIRST_LATE, BASE, None
    if name == "ctl":
        return P["wave"][p] >= FIRST_LATE, BASE, None
    if name == "late":
        return T["a"] >= DELAY - 1e-9, [j for j in BASE if j not in ENTRY], None
    if name == "alc":
        return (~np.isnan(P["wk"]) & ~np.isnan(P["heavy"]))[p], BASE, np.column_stack([P["wk"], P["heavy"]])
    if name == "dev+infl":
        return P["wave"][p] < FIRST_LATE, list(range(12)), None
    raise KeyError(name)


def prep(P, T, name, outcome="e", known=None):
    """the model without any marker, fitted on the rows of a clause (and of the people in `known`). -> dict"""
    rows, cols, extra = clause(P, T, name)
    if known is not None:
        rows = rows & known[T["p"]]
    p = T["p"][rows]
    X0 = T["X"][rows][:, cols]
    if extra is not None:
        X0 = np.column_stack([X0, extra[p]])
    y = T["last"][rows] * P[outcome][p]
    off = np.log((T["b"] - T["a"])[rows])
    b0, ll0, _ = newton(X0, y, off)
    return {"p": p, "X0": X0, "y": y, "off": off, "b0": b0, "ll0": ll0, "name": name, "outcome": outcome}


def add(Q, cols, se=True):
    """the model with more columns (person-level values `cols`, one row per person). -> (coefficients, standard errors, likelihood ratio)"""
    c = cols[Q["p"]]
    c = c[:, None] if c.ndim == 1 else c
    k = c.shape[1]
    b, ll, cov = newton(np.column_stack([Q["X0"], c]), Q["y"], Q["off"], np.concatenate([Q["b0"], np.zeros(k)]), cov=se)
    return b[-k:], (np.sqrt(np.diag(cov))[-k:] if se else None), float(max(2 * (ll - Q["ll0"]), 0.0))


def one(P, T, cache, name, key, outcome="e", se=True):
    """one marker alone in one clause, on the people for whom it is known. -> dict(a, se, lr, n, deaths)"""
    z = P["Z"][:, IDX[key]]
    ck = (name, outcome)
    if ck not in cache:
        cache[ck] = prep(P, T, name, outcome)
    Q = cache[ck]
    known = ~np.isnan(z)
    if not known[Q["p"]].all():
        Q = prep(P, T, name, outcome, known)
    a, s, lr = add(Q, z, se)
    return {"a": float(a[0]), "se": float(s[0]) if se else float("nan"), "lr": lr, "n": int(len(np.unique(Q["p"]))), "deaths": int(Q["y"].sum())}


def liver_dev(P, T, cache):
    """the five liver markers together on development. -> dict(lr, b, n, deaths)"""
    if ("dev", "e") not in cache:
        cache[("dev", "e")] = prep(P, T, "dev")
    Q = cache[("dev", "e")]
    b, _, lr = add(Q, P["Z"][:, [IDX[k] for k in LIVER]], se=False)
    return {"lr": lr, "b": b, "n": int(len(np.unique(Q["p"]))), "deaths": int(Q["y"].sum())}


def liver_clause(P, T, cache, name, weights):
    """a later clause for the liver group: the five markers together, and the score frozen on development alone. -> dict(lr5, a, se, lr1, n, deaths)"""
    if (name, "e") not in cache:
        cache[(name, "e")] = prep(P, T, name)
    Q = cache[(name, "e")]
    ZL = P["Z"][:, [IDX[k] for k in LIVER]]
    b5, _, lr5 = add(Q, ZL, se=False)
    a, s, lr1 = add(Q, ZL @ weights)
    return {"lr5": lr5, "b5": b5, "a": float(a[0]), "se": float(s[0]), "lr1": lr1, "n": int(len(np.unique(Q["p"]))), "deaths": int(Q["y"].sum())}


# ---------------------------------------------------------------- the registered rules
def passes_dev(r, bar):
    return bool(r["lr"] > bar)


def same_sign(r, ref):
    return bool(r["a"] * ref["a"] > 0 and r["lr"] > BAR)


def kept(dev, ctl, late, bar):
    return bool(passes_dev(dev, bar) and ctl is not None and late is not None and same_sign(ctl, dev) and same_sign(late, dev))


def liver_holds(dev, later, bar5):
    """-> {clause: holds}. `later` may lack clauses that were not read."""
    ok = {"dev": bool(dev["lr"] > bar5)}
    if "ctl" in later:
        ok["ctl"] = bool(later["ctl"]["a"] > 0 and later["ctl"]["lr1"] > BAR)
    for c in ("late", "alc"):
        if c in later:
            ok[c] = bool(later[c]["lr5"] > BAR5 and later[c]["a"] > 0)
    return ok


def screen_quiet(P, T, keys, bar=None):
    """the three clauses for some markers, nothing printed (power worlds, null worlds). -> ({key: kept}, {key: passes on development}, cache)"""
    bar = BONF if bar is None else bar
    cache, out, dv = {}, {}, {}
    for key in keys:
        d = one(P, T, cache, "dev", key, se=False)
        dv[key] = passes_dev(d, bar)
        out[key] = dv[key] and kept(d, one(P, T, cache, "ctl", key, se=False), one(P, T, cache, "late", key, se=False), bar)
    return out, dv, cache


def liver_quiet(P, T, cache=None):
    """the four clauses of P2 with the plain bars, nothing printed. -> True if all hold"""
    cache = {} if cache is None else cache
    d = liver_dev(P, T, cache)
    if not d["lr"] > BAR5:
        return False
    later = {c: liver_clause(P, T, cache, c, d["b"]) for c in ("ctl", "late", "alc")}
    return all(liver_holds(d, later, BAR5).values())


def null_loops(P, rng, n_loops):
    """the outcome (follow-up and death) permuted between development people of the same sex, ten-year age band and wave ; the development
    step replayed. -> (largest likelihood ratio of the panel per loop, likelihood ratio of the liver group per loop)"""
    dev = P["wave"] < FIRST_LATE
    Pd = {k: v[dev] for k, v in P.items()}
    st = strata_of(Pd)
    top, liv = np.zeros(n_loops), np.zeros(n_loops)
    for i in range(n_loops):
        o = permuted(rng, st)
        Q = dict(Pd)
        Q["follow"], Q["e"] = Pd["follow"][o], Pd["e"][o]
        T, cache = table(Q), {}
        top[i] = max(one(Q, T, cache, "dev", key, se=False)["lr"] for key in KEYS)
        liv[i] = liver_dev(Q, T, cache)["lr"]
    return top, liv


# ---------------------------------------------------------------- power on a design: the real people, simulated outcomes
def base_rates(P, T):
    """expected cancer deaths per interval under the model without markers, fitted on development and on the control apart."""
    mu = np.zeros(len(T["p"]))
    for name in ("dev", "ctl"):
        rows, cols, _ = clause(P, T, name)
        Q = prep(P, T, name)
        mu[rows] = np.exp(np.clip(Q["X0"] @ Q["b0"] + Q["off"], -700, 700))
    return mu


def simulate_on(P, T, mu, rng, effect):
    """outcomes drawn on the same people and the same follow-up: a death from cancer falls in an interval with the rate of the model without
    markers times exp(effect of the person). -> a copy of P with simulated `follow` and `e`"""
    lam = mu * np.exp(effect[T["p"]])
    hit = rng.random(len(lam)) < -np.expm1(-lam)
    first = np.full(len(P["e"]), np.inf)
    np.minimum.at(first, T["p"][hit], T["a"][hit])
    dies = np.isfinite(first)
    start = np.where(dies, first, 0.0)
    width = np.minimum(1.0, P["follow"] - start)
    Q = dict(P)
    Q["follow"] = np.where(dies, start + rng.uniform(0.02, 1.0, len(first)) * width, P["follow"])
    Q["e"] = dies.astype(float)
    return Q


def power_on_design(P, T, rng, n_worlds=N_PW):
    """-> ({"0.20": share of worlds in which the planted new marker is kept, "0.13": the same, "liver": share in which P2 holds with 0.20 planted
    on gamma-GT}, mean simulated cancer deaths (development, control))"""
    mu = base_rates(P, T)
    share, deaths = {}, []
    for name, size in (("0.20", GATE_EFFECT), ("0.13", SMALL_EFFECT)):
        hits = 0
        for i in range(n_worlds[name]):
            key = NEW_KEYS[i % len(NEW_KEYS)]                    # each new marker in turn
            Q = simulate_on(P, T, mu, rng, size * P["Z"][:, IDX[key]])
            hits += screen_quiet(Q, table(Q), [key])[0][key]
            dev = Q["wave"] < FIRST_LATE
            deaths.append((Q["e"][dev].sum(), Q["e"][~dev].sum()))
        share[name] = hits / max(n_worlds[name], 1)
    hits = 0
    for _ in range(n_worlds["liver"]):
        Q = simulate_on(P, T, mu, rng, GATE_EFFECT * P["Z"][:, IDX["ggt"]])
        hits += liver_quiet(Q, table(Q))
    share["liver"] = hits / max(n_worlds["liver"], 1)
    return share, tuple(np.mean(deaths, 0)) if deaths else (float("nan"), float("nan"))


# ---------------------------------------------------------------- safeguards and gates
def line_k1(flag, counts, g, oe):
    same = all(tuple(counts[k]) == SIZES[k] for k in SIZES)
    ok = bool(flag and same and f"{g:.3f}" == "0.088" and f"{oe:.3f}" == "0.937")
    say(f"[{'PASS' if ok else 'FAIL'}] K1 zero-fix flag {'set' if flag else 'NOT set'} ; the base sample reproduces E21, E23 and E26: "
        + " ; ".join(f"{TEXT.get(k, 'all waves')} {counts[k][0]} adults ({SIZES[k][0]}), {counts[k][1]} cancer deaths ({SIZES[k][1]})" for k in SIZES)
        + f" ; g {g:.3f} per year (0.088) ; observed/expected on 2005-2014 {oe:.3f} (0.937)")
    return ok


def line_k2(b, ref):
    diff = float(np.max(np.abs(np.asarray(b) - np.asarray(ref))))
    ok = diff <= 0.0006
    say(f"[{'PASS' if ok else 'FAIL'}] K2 the coefficients of S on death from cancer, development, no marker added, reproduce those printed by E26: "
        f"largest difference {diff:.4f} over {len(ref)} coefficients (allowed 0.0006)")
    return bool(ok)


def line_k3(r, bar):
    ok = r["a"] > 0 and r["lr"] > bar
    say(f"[{'PASS' if ok else 'FAIL'}] K3 positive control, already seen (E9, E27): {NAME[CONTROL]} on development, a = {r['a']:+.3f}, likelihood ratio {r['lr']:.2f} "
        f"(needs a > 0 and more than the development bar {bar:.2f} ; E27 printed +0.154 per standard deviation on the same people)")
    return bool(ok)


def null_limit(n_loops):
    """largest count of loops compatible with a rate of 5 % (99th percentile of the binomial count)."""
    return int(binom.ppf(0.99, n_loops, 0.05))


def line_k4(top, liv):
    n = len(top)
    q, q5 = float(np.percentile(top, 95)), float(np.percentile(liv, 95))
    over, over5, lim = int(np.sum(top > BONF)), int(np.sum(liv > BAR5)), null_limit(n)
    ok = over <= lim and over5 <= lim and q <= BONF + CEILING and q5 <= BAR5 + CEILING
    say(f"[{'PASS' if ok else 'FAIL'}] K4 null loops (follow-up and death permuted within sex, ten-year age band and wave, {n} loops on development): "
        f"some marker of the panel passes {BONF:.2f} in {over} loops, the liver group passes {BAR5:.2f} in {over5} loops (limit {lim} each, a rate of 5 %) ; "
        f"95th percentile of the largest likelihood ratio of the panel {q:.2f} (at most {BONF + CEILING:.2f} allowed), of the liver group {q5:.2f} "
        f"(at most {BAR5 + CEILING:.2f}) ; development bars: the larger of {BONF:.2f} and {q:.2f} for one marker, of {BAR5:.2f} and {q5:.2f} for the liver group")
    return bool(ok), max(BONF, q), max(BAR5, q5)


def line_k5(base, panel):
    """base, panel: {"dev": (adults, cancer deaths), "ctl": ...} before and after people with a missing marker are left out."""
    ok = all(panel[k][0] >= KEEP_ADULTS * base[k][0] and panel[k][1] >= KEEP_DEATHS * base[k][1] for k in ("dev", "ctl"))
    say(f"[{'PASS' if ok else 'FAIL'}] K5 the panel sample (every marker known, C-reactive protein apart) keeps at least {100 * KEEP_ADULTS:.0f} % of the adults and "
        f"{100 * KEEP_DEATHS:.0f} % of the cancer deaths: " + " ; ".join(
            f"{TEXT[k]} {panel[k][0]} of {base[k][0]} adults, {panel[k][1]} of {base[k][1]} cancer deaths" for k in ("dev", "ctl")))
    return bool(ok)


def line_k6(stats, n_wave):
    """every marker has a spread in every wave ; C-reactive protein is held in its six waves (at least 90 % known) and absent after."""
    bad = []
    for key in KEYS:
        for w, n in n_wave.items():
            m, s, known = stats[key].get(w, (np.nan, np.nan, 0))
            held = key not in PARTIAL or w in PARTIAL[key]
            if held and not (s > 0 and known >= (KNOWN_SHARE if key in PARTIAL else 1.0) * n):
                bad.append(f"{key} wave {w}")
            if not held and known > 0:
                bad.append(f"{key} wave {w} (not expected)")
    ok = not bad
    say(f"[{'PASS' if ok else 'FAIL'}] K6 each of the {M} markers is known and varies in every wave where it is held ({len(n_wave)} waves ; "
        f"C-reactive protein in {len(PARTIAL['crp'])} waves, at least {100 * KNOWN_SHARE:.0f} % known): " + ("all" if ok else "NOT " + ", ".join(bad[:6])))
    return bool(ok)


def line_gate(tag, what, p, extra):
    ok = p >= GATE_POWER
    say(f"[{'PASS' if ok else 'FAIL'}] {tag} power gate of {what}: {p:.2f} (at least {GATE_POWER:.2f} needed) ; {extra}")
    return bool(ok)


def lines_gates(power, deaths, n_worlds, source):
    rec = lambda k: "not recorded" if POWER_READ[k] is None else f"{POWER_READ[k]:.2f}"          # noqa: E731
    say(f"  power ({source} ; outcomes simulated from the model without markers on these people and this follow-up ; mean simulated cancer deaths: "
        f"development {deaths[0]:.0f}, control {deaths[1]:.0f}) ; in these worlds the development bars are the plain {BONF:.2f} and {BAR5:.2f}")
    g1 = line_gate("G1", f"P1 (a new marker with {GATE_EFFECT:.2f} per standard deviation planted is kept, each of the {len(NEW_KEYS)} new markers in turn, "
                   f"{n_worlds['0.20']} worlds)", power["0.20"],
                   f"with {SMALL_EFFECT:.2f} planted ({n_worlds['0.13']} worlds): {power['0.13']:.2f} ; read in the self-test on simulated people: {rec('0.20')} and {rec('0.13')}")
    g2 = line_gate("G2", f"P2 (the four clauses of the liver group hold with {GATE_EFFECT:.2f} per standard deviation planted on gamma-GT alone, {n_worlds['liver']} worlds)",
                   power["liver"], f"read in the self-test on simulated people: {rec('liver')}")
    return g1, g2


# ---------------------------------------------------------------- printed lines and verdicts
def ci(r):
    return f"[{r['a'] - 1.96 * r['se']:+.3f}, {r['a'] + 1.96 * r['se']:+.3f}]"


def line_marker(key, where, r, bar, ok, note=""):
    say(f"    {NAME[key].ljust(38)} {('[' + STATUS[key] + ']').ljust(15)} {where.ljust(37)} {r['n']:>6} adults, {r['deaths']:>4} cancer deaths : a = {r['a']:+.3f} {ci(r)} "
        f"(rate x {np.exp(r['a']):.2f} per standard deviation) ; likelihood ratio {r['lr']:.2f} (bar {bar:.2f}) : {'holds' if ok else 'does not hold'}{note}")


def lines_panel(P, stats, clipped):
    say(f"  the panel: {M} markers, {len(NEW_KEYS)} never tested before in this programme ('{NEW}') and {M - len(NEW_KEYS)} '{SEEN}' ; one marker at a time, no outcome:")
    for key in KEYS:
        known = int((~np.isnan(P["Z"][:, IDX[key]])).sum())
        mid = [stats[key][w][0] for w in sorted(stats[key]) if np.isfinite(stats[key][w][0])]
        sd = [stats[key][w][1] for w in sorted(stats[key]) if np.isfinite(stats[key][w][1])]
        scale = {"log": "logarithm", "logc": f"logarithm of (value + {SHIFT})", "raw": "raw value"}[HOW[key]]
        say(f"    {NAME[key].ljust(38)} {('[' + STATUS[key] + ']').ljust(15)} {scale.ljust(26)} known for {known:>6} ; mean by wave {min(mid):.3f} to {max(mid):.3f}, "
            f"standard deviation {min(sd):.3f} to {max(sd):.3f} ; {clipped[key]} clipped" + (f" ; seen in: {WHERE[key]}" if WHERE[key] else ""))


def verdict_p1(g1, dev, ctl, late, bar):
    """-> (state, kept new markers, kept already-seen markers)"""
    head = (f"P1 (at least one routine blood marker never tested before in this programme is kept: likelihood ratio above {bar:.2f} on development, then the same sign "
            f"and a likelihood ratio above {BAR:.2f} on the locked control and with the first five years left out")
    if not g1:
        say(f"{head} ; power gate G1 failed: the development lines are read-outs and the locked control was not read): UNINFORMATIVE")
        return "UNINFORMATIVE", [], []
    k = [key for key in KEYS if kept(dev[key], ctl.get(key), late.get(key), bar)]
    new, old = [x for x in k if STATUS[x] == NEW], [x for x in k if STATUS[x] == SEEN]
    state = "CONFIRMED" if new else "REFUTED"
    say(f"{head} ; passing on development: {sum(passes_dev(dev[x], bar) for x in KEYS)} of {M} ; kept among the {len(NEW_KEYS)} new markers: "
        f"{', '.join(NAME[x] for x in new) or 'none'} ; kept among the already seen, which cannot count: {', '.join(NAME[x] for x in old) or 'none'}): {state}")
    return state, new, old


def line_liver_dev(d, bar5, readout):
    say(f"    liver group together ({', '.join(LIVER)}), {TEXT['dev']}: {d['n']} adults, {d['deaths']} cancer deaths ; likelihood ratio {d['lr']:.2f} for five coefficients "
        f"(bar {bar5:.2f}) : {'holds' if d['lr'] > bar5 else 'does not hold'} ; coefficients " + ", ".join(f"{k} {b:+.3f}" for k, b in zip(LIVER, d["b"]))
        + (" ; a read-out" if readout else ""))


def line_liver_later(name, r, ok):
    if name == "ctl":
        txt = (f"score frozen on development: a = {r['a']:+.3f} {ci(r)}, likelihood ratio {r['lr1']:.2f} (bar {BAR:.2f}, a > 0) ; five coefficients refitted here {r['lr5']:.2f}"
               + (" (" + ", ".join(f"{k} {b:+.3f}" for k, b in zip(LIVER, r["b5"])) + ")" if "b5" in r else "") + " (a read-out)")
    else:
        txt = f"five coefficients together: likelihood ratio {r['lr5']:.2f} (bar {BAR5:.2f}) ; score frozen on development: a = {r['a']:+.3f} (must be above 0)"
    say(f"    liver group, {TEXT[name]}: {r['n']} adults, {r['deaths']} cancer deaths ; {txt} : {'holds' if ok else 'does not hold'}")


def verdict_p2(g2, ok):
    head = "P2 (the liver markers ALT, AST, gamma-GT, alkaline phosphatase and bilirubin, as a group, add to the model"
    if not g2:
        say(f"{head} ; power gate G2 failed: the development line is a read-out and the locked control was not read for the group): UNINFORMATIVE")
        return "UNINFORMATIVE"
    state = "CONFIRMED" if len(ok) == 4 and all(ok.values()) else "REFUTED"
    say(f"{head} ; clauses that hold: {', '.join(TEXT[c] for c in ok if ok[c]) or 'none'} ; that fail: {', '.join(TEXT[c] for c in ok if not ok[c]) or 'none'}"
        + ("" if len(ok) == 4 else " ; the later clauses were not read") + f"): {state}")
    return state


def verdict_p3(labels):
    """labels: {key: label of the E27 rule} for the kept markers."""
    head = "P3 (the kept markers are specific to death from cancer ; a read-out with a label, it gates nothing"
    if not labels:
        say(f"{head} ; no marker was kept): UNINFORMATIVE")
        return "UNINFORMATIVE"
    vals = list(labels.values())
    state = "REFUTED" if e27.SHARED in vals else ("CONFIRMED" if all(v == e27.STRONGER for v in vals) else "UNINFORMATIVE")
    say(f"{head} ; {' ; '.join(f'{NAME[k]}: {v}' for k, v in labels.items())}): {state}")
    return state


def lines_specific(P, T, cache, keys, dev):
    """for each kept marker: death from another cause on development, the comparison of E27, and the marker with the composite back in S."""
    labels = {}
    for key in keys:
        o = one(P, T, cache, "dev", key, outcome="other")
        d = dev[key]
        R = e27.rows_wald({"x": (d["a"], d["se"])}, {"x": (o["a"], o["se"])}, ["x"])["x"]
        c = one(P, T, cache, "dev+infl", key)
        labels[key] = R["label"]
        say(f"    {NAME[key].ljust(38)} development: cancer {d['a']:+.3f} {ci(d)} ; any other death ({o['deaths']} deaths) {o['a']:+.3f} {ci(o)} ; cancer minus other "
            f"{d['a'] - o['a']:+.3f} [{R['ci_d'][0]:+.3f}, {R['ci_d'][1]:+.3f}] ; label by the rule of E27, model-based intervals: {R['label']} ; "
            f"with the inflammation composite back in S: a = {c['a']:+.3f}, likelihood ratio {c['lr']:.2f} (a read-out)")
    return labels


def stop(res, which=None):
    bad = which or ", ".join(k for k, ok in res["k"].items() if not ok)
    say(f"E37: UNINFORMATIVE ({bad} failed)")
    return res


def counts_of(P):
    dev = P["wave"] < FIRST_LATE
    return {"all": (len(P["e"]), int(P["e"].sum())), "dev": (int(dev.sum()), int(P["e"][dev].sum())), "ctl": (int((~dev).sum()), int(P["e"][~dev].sum()))}


# ---------------------------------------------------------------- the whole analysis (real data and self-test)
def analyse(P, rng, k1, ref_s, n_null=N_NULL, n_pw=N_PW, source="computed now on the real design"):
    """everything after the people are loaded. -> dict ; "p1" is None if a safeguard stopped the run."""
    res = {"p1": None, "p2": None, "p3": None, "k": {"K1": bool(k1)}}
    if not k1:
        return stop(res)
    # K2 on the base sample, exactly as E26 fitted S (no marker is read)
    dev_people = P["wave"] < FIRST_LATE
    Pd = {k: v[dev_people] for k, v in P.items()}
    Td = table(Pd)
    bS, _ = dual.poisson_fit(Td["X"], Td["last"] * Pd["e"][Td["p"]], np.log(Td["b"] - Td["a"]))
    res["bS"] = bS
    res["k"]["K2"] = line_k2(bS, bS if ref_s is None else ref_s)
    # the panel sample
    base = counts_of(P)
    full = complete(P["V"])
    P = {k: v[full] for k, v in P.items()}
    res["k"]["K5"] = line_k5(base, counts_of(P))
    P["Z"], stats, clipped = standardise(P["V"], P["wave"])
    res["k"]["K6"] = line_k6(stats, {int(w): int((P["wave"] == w).sum()) for w in np.unique(P["wave"])})
    lines_panel(P, stats, clipped)
    if not all(res["k"].values()):
        return stop(res)
    T = table(P)
    alc = ~np.isnan(P["wk"]) & ~np.isnan(P["heavy"])
    say(f"  panel sample: {len(P['e'])} adults, {int(P['e'].sum())} cancer deaths, {len(T['p'])} one-year intervals ; "
        f"{int(np.sum((P['e'] == 1) & (P['follow'] > DELAY)))} cancer deaths later than five years ; "
        f"alcohol answers known for {int(alc.sum())} adults ; bars: {BONF:.2f} for one marker among {M}, {BAR5:.2f} for five coefficients, {BAR:.2f} for one")
    # power gates, before any marker is set against a real death
    power, deaths = power_on_design(P, T, rng, n_pw)
    g1, g2 = lines_gates(power, deaths, n_pw, source)
    res.update(power=power, g1=g1, g2=g2)
    # null loops, then the positive control
    top, liv = null_loops(P, rng, n_null)
    res["k"]["K4"], bar, bar5 = line_k4(top, liv)
    res.update(bar=bar, bar5=bar5)
    if not res["k"]["K4"]:
        return stop(res)
    cache, dev = {}, {}
    dev[CONTROL] = one(P, T, cache, "dev", CONTROL)
    res["k"]["K3"] = line_k3(dev[CONTROL], bar)
    if not res["k"]["K3"]:
        return stop(res)
    # development, every marker
    say(f"  development 1999-2004, each marker alone in S (age curve, sex, four tobacco terms, two entry terms ; no inflammation composite): "
        f"a = logarithm of the rate ratio of death from cancer per standard deviation" + ("" if g1 else " ; READ-OUTS ONLY (G1 failed)"))
    for key in KEYS:
        if key not in dev:
            dev[key] = one(P, T, cache, "dev", key)
        line_marker(key, TEXT["dev"], dev[key], bar, passes_dev(dev[key], bar), "" if g1 else " ; a read-out")
    res["dev"] = dev
    ctl, late = {}, {}
    passing = [key for key in KEYS if passes_dev(dev[key], bar)]
    if g1:                                                               # K3 passed: at least the positive control is among them
        say(f"  the locked control is read here, once, for the {len(passing)} markers that pass on development (same sign as on development needed):")
        for key in passing:
            ctl[key] = one(P, T, cache, "ctl", key)
            line_marker(key, TEXT["ctl"], ctl[key], BAR, same_sign(ctl[key], dev[key]))
            late[key] = one(P, T, cache, "late", key)
            line_marker(key, TEXT["late"], late[key], BAR, same_sign(late[key], dev[key]))
    res.update(ctl=ctl, late=late)
    res["p1"], new, old = verdict_p1(g1, dev, ctl, late, bar)
    res["kept"] = new + old
    # the liver group
    say("  the liver group (P2):")
    ld = liver_dev(P, T, cache)
    line_liver_dev(ld, bar5, not g2)
    later = {}
    if g2 and ld["lr"] > bar5:
        say("  the locked control is read here, once, for the liver group:")
        for c in ("ctl", "late", "alc"):
            later[c] = liver_clause(P, T, cache, c, ld["b"])
            line_liver_later(c, later[c], liver_holds(ld, {c: later[c]}, bar5)[c])
    res.update(liver=ld, liver_later=later)
    res["p2"] = verdict_p2(g2, liver_holds(ld, later, bar5))
    # specificity of what was kept
    if res["kept"]:
        say("  the kept markers against death from other causes (the comparison of E27 ; read-outs):")
    res["labels"] = lines_specific(P, T, cache, res["kept"], dev)
    res["p3"] = verdict_p3(res["labels"])
    return res


def guarded(fn):
    """runs fn ; if it stops on an error the lines printed so far are kept and no verdict follows. -> exit code"""
    try:
        fn()
        return 0
    except Exception as err:
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {err}) ; no further line, no verdict")
        return 1


HEAD = ("E37 — A PANEL OF ROUTINE BLOOD BIOMARKERS AND LATER DEATH FROM CANCER (NHANES 1999-2014; unweighted; corrected sample of E21; development 1999-2004, "
        "locked control 2005-2014 read once and only for what passes on development; associations, not a test for a person; NOTHING HERE DETECTS OR SCREENS A CANCER)")


def line_dropped(n):
    if n:
        say(f"  {n} people with no follow-up left out")


# ---------------------------------------------------------------- real data
def claim(log):
    """one run only: the log is created at the start of the real run, and a run that finds it there refuses to start. -> True if this run may go on"""
    try:
        with open(log, "x") as f:
            f.write(HEAD + "\n  THE RUN HAS STARTED ; this file is rewritten when the run ends ; if this line is the last one, the run did not end\n")
        return True
    except FileExistsError:
        print(f"E37 has already been launched: {Path(log).name} exists ; the pre-registration allows one run ; nothing was computed and nothing was written")
        return False


def read_panel(d, index):
    """the raw values of the panel for the people of `index`, from the laboratory files of the eight waves."""
    import pandas as pd
    from pooled_risk_factors import WAVES
    parts = {k: [] for k in KEYS}
    for label, suf, cot, cbc, bio, crp, ghb, mort in WAVES:
        files = {"bio": bio, "cbc": cbc, "crp": crp, "ghb": ghb}
        frames = {kind: pd.read_sas(d / f"{f}.xpt", format="xport").set_index("SEQN") for kind, f in files.items() if f}
        for key, _, kind, names, *_ in PANEL:
            if kind in frames:
                parts[key].append(next(frames[kind][c] for c in names if c in frames[kind].columns))

    def cat(xs):
        x = pd.concat(xs)
        return x[~x.index.duplicated()].reindex(index).to_numpy(float)

    return np.column_stack([cat(parts[k]) for k in KEYS])


def load(d):
    """the E14-E18 sample after the correction of E21 (e23.base), the panel and the alcohol answers of E20."""
    import cell_leads_model as cl
    import cell_size_energy as e23
    df, D, th, oe = e23.base(d)
    old = cl.leads(d, df.index, D["t0"], D["male"])
    labels = sorted(set(df["wave"]))
    wave = df["wave"].map({w: i for i, w in enumerate(labels)}).to_numpy()
    P = {"age": D["t0"], "male": D["male"], "former": df["former"].to_numpy(float), "cur": df["cur"].to_numpy(float), "dose": D["Z_dose"],
         "dur": df["dur"].to_numpy(float), "infl": D["Z_infl"], "follow": D["t1"] - D["t0"], "e": D["e"], "wave": wave,
         "other": (df["dead"].to_numpy(bool) & (D["e"] == 0)).astype(float), "wk": old["wk"], "heavy": old["heavy"], "V": read_panel(d, df.index)}
    keep = P["follow"] > 0
    return {k: v[keep] for k, v in P.items()}, float(np.exp(th[2])), float(oe), int((~keep).sum())


# ---------------------------------------------------------------- self-test (simulated people only)
ENTRY_SIM = (-1.083, -0.285)
LOAD_LIVER = {"alt": 0.6, "ast": 0.6, "ggt": 0.5, "alp": 0.3, "bili": 0.3}
LOAD_INFL = {"crp": 0.5, "wbc": 0.5, "neu": 0.5, "rdw": 0.5, "alb": -0.5}


def world(rng, level, effects=None, early=None, other=None, infl_c=0.293, alc_haz=0.0, alc_ggt=0.3, alc_noise=0.5, n_dev=SIZES["dev"][0], n_ctl=SIZES["ctl"][0]):
    """simulated people, cancer death and other death competing year by year, and a panel of 32 correlated blood measures.
    effects / early / other: {marker: coefficient per standard deviation} on cancer death, on cancer death in the first five years only, on other deaths."""
    effects, early, other = effects or {}, early or {}, other or {}
    n = n_dev + n_ctl
    wave = np.concatenate([rng.integers(0, 3, n_dev), rng.integers(3, 8, n_ctl)])
    age = rng.uniform(20, 85, n)
    male = (rng.random(n) < 0.48).astype(float)
    smk = rng.random(n) < 0.47
    quit_ = smk & (rng.random(n) < 0.55)
    cur = (smk & ~quit_).astype(float)
    dur = np.where(smk, rng.uniform(0.2, 1.0, n) * np.minimum(age - 16, 45) / 10, 0.0)
    dose = np.log1p(np.exp(rng.normal(0, 0.5, n) + 1.2 * cur + 0.2 * quit_))
    g_inf, g_liv, u = rng.normal(0, 1, n), rng.normal(0, 1, n), rng.normal(0, 1, n)     # inflammation, liver, how much a person drinks (not observed)
    infl = 0.64 * g_inf
    L = rng.normal(0, 1, (n, M))
    for j, key in enumerate(KEYS):
        a, b, c = LOAD_LIVER.get(key, 0.0), LOAD_INFL.get(key, 0.0), alc_ggt if key == "ggt" else 0.0
        L[:, j] = a * g_liv + b * g_inf + c * u + np.sqrt(1 - a * a - b * b - c * c) * L[:, j]
    zc = np.clip(L, -CLIP, CLIP)
    lin = lambda d: sum(v * zc[:, IDX[k]] for k, v in d.items()) if d else np.zeros(n)          # noqa: E731
    told = u + alc_noise * rng.normal(0, 1, n)                           # what the person tells
    wk = np.where(told > -0.6, np.log1p(np.exp(1.0 + 0.9 * told)), 0.0)
    heavy = (told + 0.3 * rng.normal(0, 1, n) > 1.4).astype(float)
    miss = rng.random(n) < 0.09
    wk, heavy = np.where(miss, np.nan, wk), np.where(miss, np.nan, heavy)
    fmax = 20.5 - 2.0 * wave
    lin_c = np.where(wave < 3, level["dev"], level["ctl"]) + 0.5 * male + 0.9 * (dose - dose.mean()) + 0.2 * cur + infl_c * infl + lin(effects) + alc_haz * u
    lin_o = level["other"] + 0.3 * male + 0.45 * (dose - dose.mean()) + 0.54 * infl + lin(other)
    lin_e = lin(early)
    follow, e, oth = fmax.copy(), np.zeros(n), np.zeros(n)
    alive = np.ones(n, bool)
    for j in range(21):
        idx = np.flatnonzero(alive & (fmax > j))
        if len(idx) == 0:
            break
        at = age[idx] + j + 0.5
        hc = np.exp(lin_c[idx] + 0.82 * (at - 60) / 10 + ENTRY_SIM[0] * (j < 1) + ENTRY_SIM[1] * (1 <= j < 5) + lin_e[idx] * (j < 5))
        ho = np.exp(lin_o[idx] + 0.95 * (at - 60) / 10)
        t = rng.exponential(1.0, len(idx)) / (hc + ho)
        die = t < np.minimum(1.0, fmax[idx] - j)
        who = idx[die]
        is_c = rng.random(die.sum()) < (hc / (hc + ho))[die]
        follow[who] = j + t[die]
        e[who], oth[who] = is_c, ~is_c
        alive[who] = False
    V = np.empty((n, M))
    first = (wave == 0)[:, None]                                         # another laboratory method in the first wave
    for j, key in enumerate(KEYS):
        if HOW[key] == "log":
            V[:, j] = np.exp(3.0 + 0.4 * L[:, j])
        elif HOW[key] == "raw":
            V[:, j] = 100.0 + 10.0 * L[:, j]
        else:
            V[:, j] = np.round(np.exp(-1.5 + 0.6 * L[:, j]), 1)          # counted to one decimal: some zeros
    V = V * (1 + 0.1 * first)
    V[np.isin(wave, (6, 7)) | (rng.random(n) < 0.001), IDX["crp"]] = np.nan
    nodiff = rng.random(n) < 0.008                                       # no differential count
    for key in ("lym", "neu", "mono", "eos"):
        V[nodiff, IDX[key]] = np.nan
    return {"age": age, "male": male, "former": quit_.astype(float), "cur": cur, "dose": dose, "dur": dur, "infl": infl, "follow": follow, "e": e, "other": oth,
            "wave": wave, "wk": wk, "heavy": heavy, "V": V}


def calibrate(rng, **planted):
    """levels such that the simulated numbers of deaths are the real ones (cancer: 569 and 466 ; other deaths on development: 2232, from the log of E27)."""
    level = {"dev": -6.3, "ctl": -6.3, "other": -5.2}
    for _ in range(4):
        got = np.zeros(3)
        for _ in range(2):
            P = world(rng, level, **planted)
            dev = P["wave"] < 3
            got += [P["e"][dev].sum(), P["e"][~dev].sum(), P["other"][dev].sum()]
        for k, target, g in zip(("dev", "ctl", "other"), (SIZES["dev"][1], SIZES["ctl"][1], 2232), got):
            level[k] += float(np.log(2 * target / max(g, 1.0)))
    return level


def ready(P):
    """a simulated world made ready for the quiet rules: panel sample, standardised markers, table."""
    full = complete(P["V"])
    P = {k: v[full] for k, v in P.items()}
    P["Z"] = standardise(P["V"], P["wave"])[0]
    return P, table(P)


def worlds_check(rng, level, n_worlds=N_WORLDS):
    """worlds made by the generator. -> shares: nothing planted (any marker kept ; liver group confirmed ; any marker passing on development),
    a marker that acts in the first five years only (kept), alcohol alone acts and raises gamma-GT (liver group confirmed)"""
    any_kept = liver = any_dev = 0
    for _ in range(n_worlds["nothing"]):
        P, T = ready(world(rng, level, infl_c=0.0))
        k, dv, cache = screen_quiet(P, T, KEYS)
        any_kept += any(k.values())
        any_dev += any(dv.values())
        liver += liver_quiet(P, T, cache)
    early = 0
    for i in range(n_worlds["first five years only"]):
        key = NEW_KEYS[i % len(NEW_KEYS)]
        P, T = ready(world(rng, level, early={key: 1.0}, infl_c=0.0))
        early += screen_quiet(P, T, [key])[0][key]
    alc = 0
    for _ in range(n_worlds["alcohol only"]):
        P, T = ready(world(rng, level, infl_c=0.0, alc_haz=0.45, alc_ggt=0.55, alc_noise=0.1))
        alc += liver_quiet(P, T)
    r4 = lambda x, n: round(x / n, 4)                                    # noqa: E731
    return {"nothing, any marker kept": r4(any_kept, n_worlds["nothing"]), "nothing, liver group": r4(liver, n_worlds["nothing"]),
            "first five years only": r4(early, n_worlds["first five years only"]), "alcohol only, liver group": r4(alc, n_worlds["alcohol only"])}, r4(any_dev, n_worlds["nothing"])


def check_reader():
    """the reader and the loader on made-up tables (no file is opened): each marker must come from its own variable of its own file in every wave, whatever
    the order of the rows. The names below were written a second time, by hand, from the labels in the headers of the real files. -> (reader ok, loader ok)"""
    import pandas as pd
    import cell_leads_model as cl
    import cell_size_energy as e23
    from pooled_risk_factors import WAVES
    want = {"alt": "LBXSATSI", "ast": "LBXSASSI", "ggt": "LBXSGTSI", "alp": "LBXSAPSI", "bili": "LBXSTB", "alb": "LBXSAL", "tp": "LBXSTP", "creat": "LBXSCR",
            "bun": "LBXSBU", "ua": "LBXSUA", "gluc": "LBXSGL", "chol": "LBXSCH", "tg": "LBXSTR", "ca": "LBXSCA", "phos": "LBXSPH", "iron": "LBXSIR",
            "na": "LBXSNASI", "k": "LBXSKSI", "cl": "LBXSCLSI", "bicarb": "LBXSC3SI", "ldh": "LBXSLDSI", "hb": "LBXHGB", "rdw": "LBXRDW", "mcv": "LBXMCVSI",
            "plt": "LBXPLTSI", "wbc": "LBXWBCSI", "lym": "LBDLYMNO", "neu": "LBDNENO", "mono": "LBDMONO", "eos": "LBDEONO", "crp": "LBXCRP", "a1c": "LBXGH"}
    second = {"alp": "LBDSAPSI", "bili": "LBDSTB", "creat": "LBDSCR", "phos": "LBDSPH", "ldh": "LBDSLDSI"}        # the names in the file of 2001-2002
    kinds = {4: "alt ast ggt alp bili alb tp creat bun ua gluc chol tg ca phos iron na k cl bicarb ldh".split(), 3: "hb rdw mcv plt wbc lym neu mono eos".split(),
             5: ["crp"], 6: ["a1c"]}                                                                         # position of the file in a line of WAVES
    code = {k: float(n + 1) for n, k in enumerate(sorted(want))}
    value = lambda key, i, s: code[key] + 1000.0 * i + s / 10.0                                               # noqa: E731
    frames = {}
    for i, w in enumerate(WAVES):
        seqn = np.array([100.0 * i + s for s in (3, 1, 2)])
        for pos, keys in kinds.items():
            if w[pos]:
                cols = {"SEQN": seqn, "LBXSGB": np.full(3, -1.0)}
                cols.update({(second[k] if i == 1 and k in second else want[k]): np.array([value(k, i, s) for s in (3, 1, 2)]) for k in keys})
                frames[w[pos]] = pd.DataFrame(cols)
    people = [(i, s) for s in (1, 2, 3) for i in range(len(WAVES))] + [(0, 9)]                                # the last one is in no laboratory file
    index = pd.Index([100.0 * i + s for i, s in people])
    real_read = pd.read_sas
    pd.read_sas = lambda path, format=None, **kw: frames[Path(path).stem].copy()                             # noqa: E731
    try:
        V = read_panel(Path("no-such-directory"), index)
        expect = np.array([[value(k, i, s) if s != 9 and not (k == "crp" and i >= 6) else np.nan for k in KEYS] for i, s in people])
        reader = bool(set(want) == set(KEYS) and len(WAVES) == 8 and V.shape == expect.shape and np.array_equal(V, expect, equal_nan=True)
                      and all(set(m[3]) == {want[m[0]]} | ({second[m[0]]} if m[0] in second else set()) for m in PANEL)
                      and [w[5] is None for w in WAVES] == [False] * 6 + [True] * 2 and PARTIAL == {"crp": (0, 1, 2, 3, 4, 5)})
        # the loader, with the base sample and the alcohol answers made up
        n = len(people)
        r = np.random.default_rng(0)
        df = pd.DataFrame({"wave": [WAVES[i][0] for i, _ in people], "former": r.integers(0, 2, n), "cur": r.integers(0, 2, n), "dur": r.uniform(0, 4, n),
                           "dead": r.random(n) < 0.5}, index=index)
        t0 = r.uniform(20, 80, n)
        follow = r.uniform(1, 15, n)
        follow[4] = 0.0                                                                                       # one person with no follow-up
        D = {"t0": t0, "male": r.integers(0, 2, n).astype(float), "Z_dose": r.normal(0, 1, n), "Z_infl": r.normal(0, 1, n), "t1": t0 + follow,
             "e": (r.random(n) < 0.3).astype(float)}
        alc = {"wk": r.uniform(0, 3, n), "heavy": r.integers(0, 2, n).astype(float)}
        asked = []
        real_base, real_leads = e23.base, cl.leads
        e23.base = lambda d: (df, D, np.array([0.0, 0.0, np.log(0.088)]), 0.937)                              # noqa: E731
        cl.leads = lambda d, idx, age, male: (asked.append((idx, age, male)), alc)[1]                         # noqa: E731
        try:
            P, g, oe, dropped = load(Path("no-such-directory"))
        finally:
            e23.base, cl.leads = real_base, real_leads
        keep = follow > 0
        same = lambda a, b: np.array_equal(np.asarray(a, float), np.asarray(b, float)[keep], equal_nan=True)  # noqa: E731
        loader = bool(dropped == 1 and abs(g - 0.088) < 1e-12 and oe == 0.937 and len(asked) == 1 and asked[0][0].equals(df.index) and asked[0][1] is D["t0"]
                      and asked[0][2] is D["male"] and set(P) == {"age", "male", "former", "cur", "dose", "dur", "infl", "follow", "e", "wave", "other", "wk", "heavy", "V"}
                      and same(P["age"], t0) and same(P["male"], D["male"]) and same(P["former"], df["former"]) and same(P["cur"], df["cur"])
                      and same(P["dose"], D["Z_dose"]) and same(P["dur"], df["dur"]) and same(P["infl"], D["Z_infl"]) and np.allclose(P["follow"], follow[keep], rtol=0.0, atol=1e-9)
                      and same(P["e"], D["e"]) and same(P["wave"], [i for i, _ in people]) and same(P["other"], df["dead"].to_numpy() & (D["e"] == 0))
                      and same(P["wk"], alc["wk"]) and same(P["heavy"], alc["heavy"]) and same(P["V"], expect) and (P["follow"] > 0).all())
    finally:
        pd.read_sas = real_read
    return reader, loader


def selftest() -> int:
    import tempfile
    import time
    global power_on_design, null_loops, CEILING, one, liver_clause, liver_dev
    clock = time.process_time()
    rng = np.random.default_rng(SEED)
    ok = {}
    say("SELFTEST (simulated people only ; nothing is written to results/) ; the heading of the real run reads:")
    say(HEAD)
    line_dropped(0)
    line_dropped(2)
    # ---- pure pieces
    t = transform(np.array([5.4e-79, 0.2, -1.0, np.nan, np.e]), "logc")
    tl = transform(np.array([5.4e-79, np.e, -1.0, np.nan]), "log")
    tr = transform(np.array([5.4e-79, 2.5, -1.0, np.nan]), "raw")
    V0 = np.full((24, M), 10.0)
    V0[:, IDX["alt"]] = np.exp(np.r_[1.0, 2.0, 3.0, 4.0, np.arange(11.0, 30.0), 500.0])
    V0[:, IDX["na"]] = np.r_[1.0, 2.0, 3.0, 4.0, np.arange(11.0, 31.0)]
    V0[3, IDX["crp"]] = np.nan
    V0[5, IDX["eos"]] = np.nan
    w0 = np.array([0] * 4 + [1] * 20)
    Z0, st0, cl0 = standardise(V0, w0)
    zj = Z0[:, IDX["alt"]]
    full0 = complete(V0)
    strata = np.array([0, 0, 0, 1, 1, 1])
    o = permuted(rng, strata)
    Pm = {"male": np.array([1.0, 0.0]), "age": np.array([47.0, 93.0]), "wave": np.array([2, 7])}
    ok["pieces"] = (abs(t[0] - np.log(0.1)) < 1e-12 and abs(t[1] - np.log(0.3)) < 1e-12 and np.isnan(t[2]) and np.isnan(t[3]) and np.isnan(tl[0]) and abs(tl[1] - 1) < 1e-12
                    and np.isnan(tl[2]) and np.isnan(tr[0]) and tr[1] == 2.5 and np.isnan(tr[2])
                    and abs(st0["alt"][0][0] - 2.5) < 1e-12 and abs(zj[:4].std() - 1) < 1e-12 and abs(zj[:4].mean()) < 1e-12 and zj[-1] == CLIP and cl0["alt"] == 1
                    and abs(Z0[:4, IDX["na"]].mean()) < 1e-12 and cl0["na"] == 0 and np.isnan(Z0[:, IDX["tp"]]).all()
                    and full0.sum() == 23 and not full0[5] and full0[3]
                    and set(o[:3]) == {0, 1, 2} and set(o[3:]) == {3, 4, 5} and list(strata_of(Pm)) == [142, 87]
                    and M == 32 and len(NEW_KEYS) == 14 and len(set(KEYS)) == M and set(LIVER) <= set(KEYS) and STATUS[CONTROL] == SEEN and STATUS["ggt"] == SEEN
                    and abs(BAR - 3.841) < 1e-3 and abs(BONF - chi2.isf(0.05 / 32, 1)) < 1e-9 and 10.0 < BONF < 10.1 and abs(BAR5 - 11.070) < 1e-3
                    and null_limit(200) == 18 and len(BASE) == 11 and COL_INFL not in BASE)
    say("  the verdict rules and the safeguards on hand-made numbers (the lines below are not results ; the [FAIL] lines are wanted):")
    f = lambda a, lr: {"a": a, "se": 0.05, "lr": lr, "n": 10, "deaths": 5}          # noqa: E731
    ok["kept rule"] = (kept(f(0.2, 11.0), f(0.2, 4.0), f(0.2, 4.0), BONF) and kept(f(-0.2, 11.0), f(-0.2, 4.0), f(-0.1, 4.0), BONF)
                       and not kept(f(0.2, 9.9), f(0.2, 9.0), f(0.2, 9.0), BONF) and not kept(f(0.2, 11.0), f(-0.2, 9.0), f(0.2, 9.0), BONF)
                       and not kept(f(0.2, 11.0), f(0.2, 3.8), f(0.2, 9.0), BONF) and not kept(f(0.2, 11.0), f(0.2, 9.0), f(0.2, 3.8), BONF)
                       and not kept(f(0.2, 11.0), f(0.2, 9.0), f(-0.2, 9.0), BONF) and not kept(f(0.2, 11.0), None, None, BONF)
                       and not kept(f(0.2, 11.0), f(0.2, 9.0), f(0.2, 9.0), 12.0))
    dv = {k: f(0.01, 1.0) for k in KEYS}
    dv["alp"], dv["rdw"], dv["na"] = f(0.2, 12.0), f(0.2, 20.0), f(-0.2, 15.0)
    good = {"alp": f(0.2, 5.0), "rdw": f(0.2, 5.0), "na": f(-0.2, 5.0)}
    line_marker("alp", TEXT["ctl"], f(0.2, 5.0), BAR, True)
    v1 = verdict_p1(True, dv, good, good, BONF)
    v2 = verdict_p1(True, dv, {**good, "alp": f(-0.2, 5.0), "na": f(0.2, 5.0)}, good, BONF)
    v3 = verdict_p1(False, dv, {}, {}, BONF)
    v4 = verdict_p1(True, dv, good, good, 13.0)
    v5 = verdict_p1(True, {k: f(0.01, 1.0) for k in KEYS}, {}, {}, BONF)
    ok["P1 rule"] = (v1 == ("CONFIRMED", ["alp", "na"], ["rdw"]) and v2 == ("REFUTED", [], ["rdw"]) and v3 == ("UNINFORMATIVE", [], [])
                     and v4 == ("CONFIRMED", ["na"], ["rdw"]) and v5 == ("REFUTED", [], []))
    ld = {"lr": 15.0, "b": np.array([0.1, 0.0, 0.1, 0.1, 0.0]), "n": 10, "deaths": 5}
    lt = lambda a, lr1, lr5: {"a": a, "se": 0.05, "lr1": lr1, "lr5": lr5, "n": 10, "deaths": 5}         # noqa: E731
    later = {"ctl": lt(0.9, 6.0, 2.0), "late": lt(0.5, 1.0, 12.0), "alc": lt(0.5, 1.0, 12.0)}
    line_liver_dev(ld, BAR5, True)
    for c in later:
        line_liver_later(c, later[c], True)
    h = lambda d, l, b=BAR5: verdict_p2(True, liver_holds(d, l, b))                                     # noqa: E731
    ok["P2 rule"] = (h(ld, later) == "CONFIRMED" and h(ld, later, 16.0) == "REFUTED" and h(ld, {**later, "ctl": lt(-0.9, 6.0, 20.0)}) == "REFUTED"
                     and h(ld, {**later, "ctl": lt(0.9, 3.0, 20.0)}) == "REFUTED" and h(ld, {**later, "late": lt(0.5, 9.0, 11.0)}) == "REFUTED"
                     and h(ld, {**later, "alc": lt(-0.5, 9.0, 12.0)}) == "REFUTED" and h({**ld, "lr": 11.0}, {}) == "REFUTED" and h(ld, {}) == "REFUTED"
                     and verdict_p2(False, {"dev": True}) == "UNINFORMATIVE")
    ok["P3 rule"] = (verdict_p3({}) == "UNINFORMATIVE" and verdict_p3({"alp": e27.STRONGER}) == "CONFIRMED" and verdict_p3({"alp": e27.STRONGER, "rdw": e27.SHARED}) == "REFUTED"
                     and verdict_p3({"alp": e27.STRONGER, "na": e27.UNINF}) == "UNINFORMATIVE" and verdict_p3({"alp": e27.NOTSHOWN}) == "UNINFORMATIVE")
    real = dict(SIZES)
    ok["K1 bites"] = (line_k1(True, real, 0.0881, 0.9371) and not line_k1(False, real, 0.088, 0.937) and not line_k1(True, {**real, "dev": (11490, 568)}, 0.088, 0.937)
                      and not line_k1(True, real, 0.089, 0.937) and not line_k1(True, real, 0.088, 0.94))
    ref = np.array(E26_S)
    ok["K2 bites"] = line_k2(ref + 0.0005, ref) and not line_k2(ref + 0.002, ref)
    ok["K3 bites"] = line_k3(f(0.15, 19.0), 10.0) and not line_k3(f(-0.15, 19.0), 10.0) and not line_k3(f(0.15, 9.0), 10.0)
    flat = np.linspace(0, 9.0, 200)
    k4a, k4b, k4c = line_k4(flat, flat), line_k4(np.r_[flat[:180], np.full(20, 11.0)], flat), line_k4(flat, np.r_[flat[:180], np.full(20, 30.0)])
    k4d = line_k4(np.r_[flat[:185], np.full(15, 10.5)], flat)
    ok["K4 bites"] = (k4a[0] and k4a[1] == BONF and k4a[2] == BAR5 and not k4b[0] and not k4c[0] and k4d[0] and abs(k4d[1] - 10.5) < 1e-9)
    b5 = {"dev": (100, 50), "ctl": (200, 40)}
    ok["K5 bites"] = (line_k5(b5, {"dev": (98, 48), "ctl": (195, 38)}) and not line_k5(b5, {"dev": (96, 50), "ctl": (200, 40)})
                      and not line_k5(b5, {"dev": (100, 50), "ctl": (200, 37)}))
    nw = {0: 4, 1: 20}
    bad_spread = {k: dict(v) for k, v in st0.items()}
    bad_spread["hb"] = {0: (1.0, 0.0, 4), 1: (1.0, 0.5, 20)}
    few = {k: dict(v) for k, v in st0.items()}
    few["mono"] = {0: (1.0, 0.5, 3), 1: (1.0, 0.5, 20)}
    st6 = {k: {0: (1.0, 0.5, 4), 1: (1.0, 0.5, 20)} for k in KEYS}        # a hand-made panel in which everything is known and varies
    kept_partial = dict(PARTIAL)
    PARTIAL["crp"] = (0,)                                                # in the hand-made panel C-reactive protein is expected in the first wave only
    try:
        gone = {k: dict(v) for k, v in st6.items()}
        gone["crp"][1] = (float("nan"), float("nan"), 0)
        k6 = (line_k6(gone, nw), not line_k6(st6, nw), not line_k6({**gone, "hb": bad_spread["hb"]}, nw), not line_k6({**gone, "mono": few["mono"]}, nw),
              not line_k6({**gone, "crp": {0: (0.1, 1.0, 3), 1: gone["crp"][1]}}, nw))        # three of four known: under 90 %
    finally:
        PARTIAL.update(kept_partial)
    ok["K6 bites"] = all(k6)
    ok["gate bites"] = (lines_gates({"0.20": 0.85, "0.13": 0.4, "liver": 0.81}, (569.0, 466.0), N_PW, "hand-made") == (True, True)
                        and lines_gates({"0.20": 0.79, "0.13": 0.4, "liver": 0.5}, (569.0, 466.0), N_PW, "hand-made") == (False, False))
    code = guarded(lambda: (_ for _ in ()).throw(ValueError("hand-made error")))
    ok["error path"] = code == 1 and "THE RUN STOPPED ON AN ERROR" in OUT[-1] and guarded(lambda: None) == 0
    mark = len(OUT)
    stop({"k": {"K1": True, "K5": False, "K6": False}})
    ok["stop line"] = OUT[mark:] == ["E37: UNINFORMATIVE (K5, K6 failed)"]
    ok["reader"], ok["loader"] = check_reader()
    say(f"  the reader and the loader on made-up tables (32 markers, 8 waves, the second names of 2001-2002, C-reactive protein absent from the last two waves, "
        f"rows in another order, a person in no file, a person with no follow-up): {'as expected' if ok['reader'] and ok['loader'] else 'NOT AS EXPECTED'}")
    say("  one run only, tried in a temporary folder (the refusal printed on the next line is wanted):")
    with tempfile.TemporaryDirectory() as tmp:
        first, again = claim(Path(tmp) / LOG), claim(Path(tmp) / LOG)
        ok["one run only"] = first and not again and (Path(tmp) / LOG).read_text().startswith(HEAD) and "THE RUN HAS STARTED" in (Path(tmp) / LOG).read_text()
    # every later call that sets a marker against an outcome outside the power worlds and the null loops is recorded, in order
    events, depth = [], [0]
    real_one, real_lc, real_ld = one, liver_clause, liver_dev

    def inside(fn, tag):
        def inner(*a, **k):
            depth[0] += 1
            try:
                return fn(*a, **k)
            finally:
                depth[0] -= 1
                events.append((tag,))
        return inner

    def seen(fn, tag, n):
        def inner(*a, **k):
            if not depth[0]:
                events.append((tag,) + tuple(a[3:3 + n]) + ((k.get("outcome", "e"),) if tag == "one" else ()))
            return fn(*a, **k)
        return inner

    # ---- world A: simulated people of the real sizes, the whole analysis as in the real run
    level = calibrate(rng)
    say("  levels set for the real numbers of deaths: " + " ; ".join(f"{k} {v:.2f}" for k, v in level.items()))
    say("  WORLD A — simulated people of the real sizes ; planted on death from cancer: alkaline phosphatase +0.25 (new, cancer only), red cell distribution width +0.25 "
        "(already seen ; +0.25 on other deaths too), gamma-GT +0.20 ; sodium acts in the first five years only (+1.00: a hidden tumour) ; the whole analysis:")
    planted = dict(effects={"alp": 0.25, "rdw": 0.25, "ggt": 0.20}, early={"na": 1.0}, other={"rdw": 0.25})
    PA = world(rng, calibrate(rng, **planted), **planted)                # the numbers of deaths stay the real ones with the planted terms
    mark = len(OUT)
    pw_real, nl_real = power_on_design, null_loops
    one, liver_clause, liver_dev = seen(real_one, "one", 2), seen(real_lc, "liver", 1), seen(real_ld, "liver dev", 0)
    power_on_design, null_loops = inside(pw_real, "power"), inside(nl_real, "null")
    try:
        A = analyse(PA, rng, True, None, n_null=40, source="computed now on the simulated design of world A")
    finally:
        power_on_design, null_loops = pw_real, nl_real
    new, evA = OUT[mark:], list(events)
    PAf, TA = ready(PA)
    cA = counts_of(PAf)
    ok["A verdicts"] = (A["p1"] == "CONFIRMED" and "alp" in A["kept"] and "rdw" in A["kept"] and "na" not in A["kept"] and A["p2"] == "CONFIRMED" and all(A["k"].values())
                        and sum(s.startswith("P1 (") for s in new) == 1 and sum(s.startswith("P2 (") for s in new) == 1 and sum(s.startswith("P3 (") for s in new) == 1)
    ok["A recovered"] = (abs(A["dev"]["alp"]["a"] - 0.25) < 0.10 and abs(A["dev"]["rdw"]["a"] - 0.25 - 0.5 * 0.293 * 0.64) < 0.12 and 0.2 < A["bS"][COL_INFL] < 0.8
                         and abs(A["liver"]["b"][LIVER.index("ggt")] - 0.20) < 0.12)
    ok["A hidden tumour"] = ("na" in A["ctl"] and passes_dev(A["dev"]["na"], A["bar"]) and same_sign(A["ctl"]["na"], A["dev"]["na"])
                             and not same_sign(A["late"]["na"], A["dev"]["na"]))
    ok["A specific"] = A["labels"]["alp"] == e27.STRONGER and A["labels"]["rdw"] == e27.SHARED and A["p3"] == "REFUTED"
    passing = [k for k in KEYS if passes_dev(A["dev"][k], A["bar"])]
    ok["A control read once"] = (sorted(A["ctl"]) == sorted(passing) and sum(TEXT["ctl"] in s and s.startswith("    ") and "liver group" not in s for s in new) == len(passing)
                                 and sum(s.startswith("    ") and TEXT["dev"] in s and "[" in s[:60] and "adults" in s for s in new) == M)
    # the order of the run, from the calls themselves: gates, null loops, the positive control, development for all, then the later clauses for what passes
    ones = [(i, x) for i, x in enumerate(evA) if x[0] == "one"]
    top_level = [i for i, x in enumerate(evA) if x[0] in ("one", "liver", "liver dev")]
    of = lambda name, outcome="e": [x[2] for _, x in ones if x[1] == name and x[3] == outcome]              # noqa: E731
    at = lambda *names: [i for i, x in ones if x[1] in names and x[3] == "e"]                               # noqa: E731
    where = lambda start: next(i for i, s in enumerate(new) if s.startswith(start))                         # noqa: E731
    ok["A order"] = (evA.index(("power",)) < evA.index(("null",)) < min(top_level) and evA[min(top_level)] == ("one", "dev", CONTROL, "e")
                     and of("dev") == [CONTROL] + [k for k in KEYS if k != CONTROL] and of("ctl") == passing and of("late") == passing
                     and max(at("dev")) < min(at("ctl", "late")) and of("dev", "other") == A["kept"] and of("dev+infl") == A["kept"]
                     and [x for x in evA if x[0] == "liver"] == [("liver", c) for c in ("ctl", "late", "alc")] and evA.count(("liver dev",)) == 1
                     and evA.index(("liver dev",)) < evA.index(("liver", "ctl")) and len(ones) == M + 2 * len(passing) + 2 * len(A["kept"])
                     and where("[PASS] K2") < where("[PASS] K5") < where("[PASS] K6") < where("[PASS] G1") < where("[PASS] G2") < where("[PASS] K4")
                     < where("[PASS] K3") < where("  development 1999-2004, each marker alone") < where("  the locked control is read here"))
    late5 = int(np.sum((PAf["e"] == 1) & (PAf["follow"] > DELAY)))
    crp_ctl = (PAf["wave"] >= FIRST_LATE) & ~np.isnan(PAf["Z"][:, IDX["crp"]])
    ok["A people"] = (A["dev"]["alp"]["n"] == cA["dev"][0] and A["dev"]["alp"]["deaths"] == cA["dev"][1] and A["ctl"]["alp"]["n"] == cA["ctl"][0]
                      and A["ctl"]["alp"]["deaths"] == cA["ctl"][1] and A["late"]["alp"]["deaths"] == late5 and A["late"]["alp"]["n"] == int(np.sum(PAf["follow"] > DELAY))
                      and A["liver_later"]["alc"]["n"] == int(np.sum(~np.isnan(PAf["wk"]) & ~np.isnan(PAf["heavy"]))) and A["liver_later"]["ctl"]["n"] == cA["ctl"][0]
                      and A["dev"]["crp"]["n"] < cA["dev"][0] and len(PAf["e"]) < len(PA["e"])
                      and one(PAf, TA, {}, "ctl", "crp")["n"] == int(crp_ctl.sum()) and set(np.unique(PAf["wave"][crp_ctl])) == {3, 4, 5})
    QA = prep(PAf, TA, "dev")
    bd, lld = dual.poisson_fit(QA["X0"], QA["y"], QA["off"])
    X1 = np.column_stack([QA["X0"], PAf["Z"][QA["p"], IDX["alp"]]])
    _, ll1 = dual.poisson_fit(X1, QA["y"], QA["off"])
    ok["same likelihood as dual.py"] = (float(np.max(np.abs(bd - QA["b0"]))) < 1e-6 and abs(lld - QA["ll0"]) < 1e-6 and abs(2 * (ll1 - lld) - A["dev"]["alp"]["lr"]) < 1e-5)
    power, share_dev = dict(A["power"]), None
    ok["A gates"] = A["g1"] and A["g2"] and power["0.20"] >= power["0.13"]
    mu = base_rates(PAf, TA)
    sim = simulate_on(PAf, TA, mu, rng, np.zeros(len(PAf["e"])))
    devA = PAf["wave"] < FIRST_LATE
    ok["simulated outcomes"] = (abs(sim["e"][devA].sum() / cA["dev"][1] - 1) < 0.15 and abs(sim["e"][~devA].sum() / cA["ctl"][1] - 1) < 0.15
                                and np.all(sim["follow"] <= PAf["follow"] + 1e-12) and np.all(sim["follow"] > 0) and np.all(sim["follow"][sim["e"] == 0] == PAf["follow"][sim["e"] == 0]))

    # ---- worlds made by the generator: nothing planted ; a hidden tumour ; alcohol alone
    say(f"  WORLDS OF THE REAL SIZES, quiet rules with the plain bars ({N_WORLDS['nothing']} with nothing planted ; {N_WORLDS['first five years only']} where one new marker acts "
        f"in the first five years only, +1.00 ; {N_WORLDS['alcohol only']} where alcohol alone acts, +0.45, raises gamma-GT, correlation 0.55, and is told almost without error)")
    shares, share_dev = worlds_check(rng, level)
    power.update(shares)
    power = {k: round(float(v), 4) for k, v in power.items()}
    say("    shares of worlds: " + " ; ".join(f"{k} {v:.2f}" for k, v in power.items()) + f" ; nothing planted, some marker passing on development alone {share_dev:.2f}")
    recorded = all(POWER_READ[k] is not None and abs(POWER_READ[k] - power[k]) < 1e-6 for k in power)
    say(f"    numbers recorded in the script: {'the same' if recorded else 'DIFFERENT — copy the numbers above into POWER_READ'} (computed: {power})")
    ok["null panel"] = power["nothing, any marker kept"] <= 0.05 and power["nothing, liver group"] <= 0.05 and share_dev <= 0.20
    ok["hidden tumour worlds"] = power["first five years only"] <= 0.10
    ok["alcohol worlds"] = power["alcohol only, liver group"] <= 0.25
    ok["power"] = power["0.20"] >= GATE_POWER and power["liver"] >= GATE_POWER
    ok["recorded"] = recorded

    # ---- small worlds: the other paths of the run (power and null loops made by hand where said)
    small = dict(n_dev=3000, n_ctl=4000)
    high = {"dev": level["dev"] + 1.4, "ctl": level["ctl"] + 1.4, "other": level["other"] + 0.6}
    fixed = lambda p20, pl: (lambda P, T, rng, n=None: ({"0.20": p20, "0.13": 0.4, "liver": pl}, (500.0, 400.0)))      # noqa: E731
    tiny = {"0.20": 2, "0.13": 1, "liver": 1}

    def run(P, **kw):
        mark = len(OUT)
        del events[:]
        r = analyse(P, rng, kw.pop("k1", True), kw.pop("ref", None), n_null=kw.pop("n_null", 6), n_pw=tiny, source="made by hand")
        return r, OUT[mark:]

    def stopped(r, lines, which):
        return (r["p1"] is None and r["p2"] is None and r["p3"] is None and not [s for s in lines if s.startswith(("P1 (", "P2 (", "P3 ("))]
                and lines[-1].startswith("E37: UNINFORMATIVE") and which in lines[-1])

    quiet_null = lambda P, rng, n: (np.full(200, 5.0), np.full(200, 5.0))                           # noqa: E731
    say("  WORLD B — a small simulated world ; only the positive control acts (red cell distribution width +0.50, on cancer alone) ; power and null loops made by hand "
        "(the real ones ran in world A):")
    PB = world(rng, high, effects={"rdw": 0.5}, infl_c=0.0, **small)
    try:
        power_on_design, null_loops = fixed(0.9, 0.9), quiet_null
        B, lines = run(PB)
        evB = [x for x in events if x[0] != "liver dev"]
        ok["B refuted"] = evB[0] == ("one", "dev", CONTROL, "e") and B["p1"] == "REFUTED" and B["p2"] == "REFUTED" and all(STATUS[k] == SEEN for k in B["kept"]) and "rdw" in B["kept"]
        say("  WORLD B, power gates failed by hand: P1 and P2 must read UNINFORMATIVE and the locked control must not be read")
        power_on_design = fixed(0.5, 0.5)
        G, lines = run(PB)
        ok["gates stop the control"] = (not [x for x in events if x[0] == "liver" or (x[0] == "one" and x[1] != "dev")] and G["p1"] == "UNINFORMATIVE" and G["p2"] == "UNINFORMATIVE" and G["p3"] == "UNINFORMATIVE" and not G["ctl"] and not G["late"]
                                        and not G["liver_later"] and not any(s.startswith("    ") and TEXT["ctl"] in s and "adults" in s for s in lines)
                                        and sum("a read-out" in s and TEXT["dev"] in s for s in lines) == M + 1)
        say("  WORLD C — a small simulated world ; gamma-GT +0.40 and the control +0.50 ; gate G1 failed by hand, G2 passed: P2 is read, single markers are not")
        PC = world(rng, high, effects={"rdw": 0.5, "ggt": 0.4}, infl_c=0.0, **small)
        power_on_design = fixed(0.5, 0.9)
        C, lines = run(PC)
        ok["C liver alone"] = (not [x for x in events if x[0] == "one" and x[1] != "dev"] and C["p1"] == "UNINFORMATIVE" and C["p2"] == "CONFIRMED" and not C["ctl"] and set(C["liver_later"]) == {"ctl", "late", "alc"}
                               and C["liver_later"]["ctl"]["a"] > 0 and sum(s.startswith("    liver group, ") for s in lines) == 3)
        say("  WORLD C again, gate G2 failed by hand, G1 passed: single markers are read, P2 must read UNINFORMATIVE and the locked control must not be read for the group")
        power_on_design = fixed(0.9, 0.5)
        C2, lines = run(PC)
        ok["G2 stops the liver control"] = (C2["p2"] == "UNINFORMATIVE" and C2["p1"] in ("CONFIRMED", "REFUTED") and not C2["liver_later"] and C2["liver"]["lr"] > C2["bar5"]
                                            and not [x for x in events if x[0] == "liver"] and not any(s.startswith("    liver group, ") for s in lines)
                                            and sum(s.startswith("    liver group together") and s.endswith("; a read-out") for s in lines) == 1
                                            and sorted(x[2] for x in events if x[0] == "one" and x[1] == "ctl") == sorted(C2["ctl"]) and len(C2["ctl"]) >= 1)
        say("  THE DEVELOPMENT BARS — world C again, null loops made by hand (15 of 200 at 12.5): the bars move to 12.5 ; then 15 of 200 at 1000 for the liver group: P2 REFUTED")
        power_on_design = fixed(0.9, 0.9)
        null_loops = lambda P, rng, n: (np.r_[np.full(185, 5.0), np.full(15, 12.5)], np.r_[np.full(185, 5.0), np.full(15, 12.5)])                    # noqa: E731
        W, lines = run(PC)
        ok["bars wired"] = (W["bar"] == 12.5 and W["bar5"] == 12.5 and W["k"]["K4"] and any("(bar 12.50)" in s for s in lines)
                            and sorted(W["ctl"]) == sorted(k for k in KEYS if W["dev"][k]["lr"] > 12.5) == sorted(W["late"]) and set(W["kept"]) <= set(W["ctl"])
                            and sorted(x[2] for x in events if x[0] == "one" and x[1] == "ctl") == sorted(W["ctl"]))
        kept_ceiling = CEILING
        null_loops, CEILING = (lambda P, rng, n: (np.full(200, 9.0), np.r_[np.full(185, 5.0), np.full(15, 1000.0)])), 2000.0     # noqa: E731
        try:
            W2, lines = run(PC)
        finally:
            CEILING = kept_ceiling
        ok["liver bar wired"] = (W2["bar5"] == 1000.0 and W2["p2"] == "REFUTED" and not W2["liver_later"] and any("the later clauses were not read" in s for s in lines)
                                 and not [x for x in events if x[0] == "liver"])
        say("  THE POSITIVE CONTROL AT THE DEVELOPMENT BAR — world C again, null loops made by hand (15 of 200 at 1000 for the panel): the bar moves to 1000, K3 must stop the run")
        null_loops, CEILING = (lambda P, rng, n: (np.r_[np.full(185, 5.0), np.full(15, 1000.0)], np.full(200, 5.0))), 2000.0     # noqa: E731
        try:
            r, lines = run(PC)
        finally:
            CEILING = kept_ceiling
        ok["K3 at the development bar"] = (stopped(r, lines, "K3") and r["bar"] == 1000.0 and r["k"]["K4"] and BONF < C["dev"][CONTROL]["lr"] < 1000.0
                                           and events == [("one", "dev", CONTROL, "e")])
        null_loops = lambda P, rng, n: (np.r_[np.full(160, 5.0), np.full(40, 1000.0)], np.full(200, 5.0))                         # noqa: E731
        say("  STOP PATHS (each must end without a verdict line ; the [FAIL] lines are wanted)")
        r, lines = run(PC)
        ok["K4 stops"] = stopped(r, lines, "K4") and "dev" not in r and not events
        null_loops = quiet_null
        r, lines = run(PB, k1=False)
        ok["K1 stops"] = stopped(r, lines, "K1") and len(lines) == 1
        r, lines = run(PB, ref=np.array(E26_S))
        ok["K2 stops"] = stopped(r, lines, "K2") and "power" not in r and not events
        Pm = dict(PB)
        Pm["V"] = PB["V"].copy()
        Pm["V"][rng.random(len(PB["e"])) < 0.10, IDX["tp"]] = np.nan
        r, lines = run(Pm)
        ok["K5 stops"] = stopped(r, lines, "K5") and "power" not in r and not events
        Pm["V"] = PB["V"].copy()
        Pm["V"][PB["wave"] == 4, IDX["cl"]] = 104.0
        r, lines = run(Pm)
        ok["K6 stops"] = stopped(r, lines, "K6") and "power" not in r and not events
        PN = world(rng, high, infl_c=0.0, **small)
        r, lines = run(PN)
        ok["K3 stops"] = (events == [("one", "dev", CONTROL, "e")] and stopped(r, lines, "K3") and "dev" not in r and not any(s.startswith("    ") and TEXT["ctl"] in s and "adults" in s for s in lines)
                          and not any(s.startswith("    " + NAME["alt"]) and TEXT["dev"] in s and "adults" in s for s in lines))
    finally:
        power_on_design, null_loops = pw_real, nl_real
        one, liver_clause, liver_dev = real_one, real_lc, real_ld
    say(f"  processor time of the self-test: {(time.process_time() - clock) / 60:.1f} minutes")
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", ok)
    return 0 if all(ok.values()) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if not RERUN:
        print("run with ELENCHUS_ZERO_FIX=1 (the corrected sample of E21 is the reference)")
        return 2
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    log = HERE.parent / "results" / LOG
    if len(args) != 1 or not Path(args[0]).is_dir() or not log.parent.is_dir():
        print("usage: ELENCHUS_ZERO_FIX=1 python3 -P sim/biomarker_panel.py POOL   (POOL = directory of the survey files ; the script must be in sim/, beside results/)")
        return 2
    if not claim(log):
        return 3
    d = Path(args[0])
    rng = np.random.default_rng(SEED)
    say(HEAD)

    def body():
        P, g, oe, dropped = load(d)
        line_dropped(dropped)
        k1 = line_k1(RERUN, counts_of(P), g, oe)
        analyse(P, rng, k1, E26_S)

    code = guarded(body)
    log.write_text("\n".join(OUT) + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
