#!/usr/bin/env python3
"""E42 — the low tail of the lymphocyte count and later death from cancer (NHANES 1999-2014, public linked mortality).

Pre-registration: protocol/PREREG-E42-lymphopenia-tail.md

The known answer: Warny et al. 2020 (CMAJ 192:E25, doi 10.1503/cmaj.191024, PubMed 31932337): lymphopenia, a count under 1.1 x 10^9/L
(below the 2.5th percentile of that cohort), against the reference range 1.1-3.7: adjusted hazard ratio 1.67 (1.42-1.97) of death from a
cancer other than haematological. Here the same two cut-offs are put on the NHANES count and added to the statistical model S of
cellmodel/dual.py (one-year intervals, age curve, sex, four tobacco terms, two entry terms, one period term ; the inflammation composite
is out because white cells, which hold the lymphocytes, are in it). All eight waves together (pre-registration, section 1: why no
locked control). The outcome is every cancer death (the public file gives no organ: haematological deaths cannot be taken out).

P1  lymphopenia goes with later death from cancer, at about Warny's size.
P2  the shape: the excess sits in the low tail, beyond any straight line on the (log) count (the tail link of R, E38 B2).
P3  specific to cancer death or shared with other deaths (the rule of E27, model-based intervals).

The power gates are computed in the run BEFORE any real outcome is used, on the real people and their real follow-up, with
both causes of death simulated (the real outcome columns are not read by the power function ; the self-test proves it).
Nothing here detects, screens or predicts anything for a person.

Usage:  ELENCHUS_ZERO_FIX=1 python3 -P sim/lymphopenia_tail.py --selftest
        ELENCHUS_ZERO_FIX=1 python3 -P sim/lymphopenia_tail.py POOL        (one run ; POOL = directory of the survey files)
"""
from __future__ import annotations

import os
import re
import sys
import warnings
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):       # one core
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402
from scipy.stats import binom, chi2, norm  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
import dual  # noqa: E402
import dual_model as e26  # noqa: E402
import specificity as e27  # noqa: E402
import biomarker_panel as e37  # noqa: E402
from mechanistic_model_v2 import RERUN  # noqa: E402

warnings.filterwarnings("ignore")
OUT: list = []
e37.OUT = OUT                                        # the lines of the safeguards reused from E37 go to this log
KINDS: set = set()
LOG = "lymphopenia_tail_log.txt"
SEED, N_NULL = 42, 200
FIRST_LATE, DELAY, CLIP = e26.FIRST_LATE, 5.0, 4.0
# ---- the known answer (PubMed 31932337, abstract, read 2026-11-23 ; PMC6957322 served no full text)
LOW_CUT, HIGH_CUT = 1.1, 3.7                         # x 10^9/L ; lymphopenia is a count UNDER 1.1 ; the reference range is 1.1-3.7
GRID = 0.005                                         # NHANES gives the count to 0.1: "under 1.1" is "1.0 or less", "above 3.7" is "3.8 or more"
WARNY_HR, WARNY_CI = 1.67, (1.42, 1.97)              # death from a cancer other than haematological
WARNY_ALL, WARNY_HAEM = 1.63, 2.79                   # all causes ; haematological cancers (read-outs)
WARNY_OTHER = {"cardiovascular": 1.88, "respiratory": 1.88, "infectious": 1.86, "other causes": 1.50}
OTHER_HR = WARNY_ALL                                 # the shared world of the gates: other deaths at Warny's all-cause ratio (an assumption)
# ---- what earlier logs printed
E26_S = list(e37.E26_S)                              # results/dual_model_log.txt
SIZES = dict(e37.SIZES)                              # 31275 / 1035 ; 11490 / 569 ; 19785 / 466
OTHER_DEV = 2232                                     # results/specificity_log.txt: deaths from any other cause, 1999-2004, base sample (K7)
OTHER_PER_CANCER = OTHER_DEV / 569                   # results/specificity_log.txt, 1999-2004 (the only other-death count printed)
E37_LIN = (-0.018, -0.101, 0.065)                    # results/biomarker_panel_log.txt, development, log count per SD
B2 = {"specific": (-0.034, -0.036, -0.028), "generic": (-0.030, -0.040, -0.020)}   # results/immune_known_answer_log.txt
GAMMA = {"specific": (0.802, 0.761, 0.857), "generic": (1.097, 1.058, 1.137)}   # E38, all cancer deaths, E_d = 0 (results/immune_known_answer_log.txt)
B1_G = -0.287                                        # the linear link, calibrated on Warny (E38, refuted against E37)
# ---- registered exposure counts (read on the real files, exposure only, power preflight of 2026-11-23)
REG = {"n": 31167, "low": 809, "high": 738}          # power_preflight.txt: adults with a count and a red cell width ; under 1.1 ; above 3.7
BAR = float(chi2.isf(0.05, 1))
ALPHA, GATE_POWER = 0.05, 0.80
KEEP_ADULTS, KEEP_DEATHS, GRID_SHARE = 0.97, 0.95, 0.99
CEILING = 3.0
N_PW = {"shared": 300, "specific": 150, "null": 100, "linear": 60}
N_SPLIT = 60                                         # the design of E37 is replayed in the first 60 shared worlds only (a read-out)
COL_INFL, ENTRY = e37.COL_INFL, e37.ENTRY
BASE = list(e37.BASE)                                # the 11 columns of S without the composite
BANDS = [("under 1.1", -np.inf, 1.1), ("1.1-1.4", 1.1, 1.5), ("1.5-1.9", 1.5, 2.0), ("3.0-3.7", 3.0, 3.8), ("3.8 or more", 3.8, np.inf)]   # reference 2.0-2.9
TEXT = {"all": "all waves 1999-2014", "dev": "1999-2004 alone", "ctl": "2005-2014 alone", "late": "all waves, first five years left out"}
ALL_KINDS = {"head", "dropped", "K1", "K2", "K7", "K5", "K6", "exposure", "power head", "G1", "G2", "G3", "power read-out", "K4", "K3",
             "P1 line", "P2 line", "holm", "P3 line", "P1", "P2", "P3", "read-out head", "linear", "split", "late", "bands", "any death",
             "high", "ceiling", "stop", "error"}


def say(s="", kind=None):
    print(s, flush=True)
    OUT.append(s)
    if kind:
        KINDS.add(kind)


def clean(text):
    """an error message without any path of this machine (only the last part of a path is kept)."""
    return re.sub(r"(?:[A-Za-z]:)?(?:/[^/\s'\":,;()]+)+/?", lambda m: "<path>/" + Path(m.group(0)).name, str(text))


# ---------------------------------------------------------------- the exposure
def low_of(lym):
    return np.asarray(lym, float) < LOW_CUT - GRID


def high_of(lym):
    return np.asarray(lym, float) > HIGH_CUT + GRID


def zlin(lym, wave):
    """the scale of E37 for the lymphocyte count: log, minus the mean of the two-year wave, over its standard deviation, clipped at +-4."""
    t = e37.transform(lym, "log")
    z = np.full(len(t), np.nan)
    for w in np.unique(wave):
        k = (wave == w) & ~np.isnan(t)
        if k.sum() > 1 and t[k].std() > 0:
            z[k] = (t[k] - t[k].mean()) / t[k].std()
    return np.clip(z, -CLIP, CLIP)


def bands_of(lym):
    """the read-out bands (reference 2.0-2.9, the counts being on the 0.1 grid). -> list of 0/1 columns, in the order of BANDS"""
    v = np.asarray(lym, float)
    return [((v >= lo - GRID) & (v < hi - GRID)).astype(float) for _, lo, hi in BANDS]


def permute_outcomes(P, o):
    """the null exchange: follow-up, cancer death and other death of each person, together, taken from person o[i] ; the rest stays."""
    Q = dict(P)
    Q["follow"], Q["e"], Q["other"] = P["follow"][o], P["e"][o], P["other"][o]
    return Q


def on_grid(lym):
    v = np.asarray(lym, float)
    return np.abs(v * 10 - np.round(v * 10)) < 1e-6


def prepare(P):
    """the person-level columns of the test (no outcome is used)."""
    P = dict(P)
    P["low"] = low_of(P["lym"]).astype(float)
    P["high"] = high_of(P["lym"]).astype(float)
    P["z"] = zlin(P["lym"], P["wave"])
    P["zr"] = zlin_rdw(P["rdw"], P["wave"])
    P["period"] = (P["wave"] >= FIRST_LATE).astype(float)
    return P


def zlin_rdw(rdw, wave):
    t = e37.transform(rdw, "log")
    z = np.full(len(t), np.nan)
    for w in np.unique(wave):
        k = (wave == w) & ~np.isnan(t)
        if k.sum() > 1 and t[k].std() > 0:
            z[k] = (t[k] - t[k].mean()) / t[k].std()
    return np.clip(z, -CLIP, CLIP)


# ---------------------------------------------------------------- the Poisson layer (that of E37, which is that of cellmodel/dual.py)
def table(P):
    return e37.table(P)


def newton(X, y, off, start=None, cov=False):
    """the Newton steps of E37 (the likelihood of cellmodel/dual.py), the information computed as W'W with W = X sqrt(mu): the same numbers,
    four times faster. -> (coefficients, log-likelihood, covariance or None)"""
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

    def info(mu):
        W = X * np.sqrt(mu)[:, None]
        return W.T @ W

    ll, mu = at(b)
    for _ in range(100):
        step = np.linalg.solve(info(mu), X.T @ (y - mu))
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
    return b, ll, (np.linalg.inv(info(mu)) if cov else None)


def rows_of(P, T, name):
    """-> (interval rows, columns of dual_model.features, with the period term or not)"""
    p = T["p"]
    if name == "all":
        return np.ones(len(p), bool), BASE, True
    if name == "dev":
        return P["wave"][p] < FIRST_LATE, BASE, False
    if name == "ctl":
        return P["wave"][p] >= FIRST_LATE, BASE, False
    if name == "late":
        return T["a"] >= DELAY - 1e-9, [j for j in BASE if j not in ENTRY], True
    raise KeyError(name)


def design(P, T, name, extra, outcome):
    rows, cols, period = rows_of(P, T, name)
    p = T["p"][rows]
    X = [T["X"][rows][:, cols]]
    if period:
        X.append(P["period"][p][:, None])
    for c in extra:
        X.append(np.asarray(P[c], float)[p][:, None])
    return np.column_stack(X), T["last"][rows] * P[outcome][p], np.log((T["b"] - T["a"])[rows]), p


def fit(P, T, name, extra, outcome="e", start=None):
    """-> dict(b, se, ll, names, n, deaths) for the model S (+ period) + the person-level columns `extra`."""
    X, y, off, p = design(P, T, name, extra, outcome)
    st = None if start is None else np.concatenate([start, np.zeros(X.shape[1] - len(start))])
    b, ll, cov = newton(X, y, off, st, cov=True)
    k = len(extra)
    return {"b": b, "se": np.sqrt(np.diag(cov)), "ll": ll, "names": list(extra), "n": int(len(np.unique(p))), "deaths": int(y.sum()), "k": k}


def coef(r, name):
    j = len(r["b"]) - r["k"] + r["names"].index(name)
    return float(r["b"][j]), float(r["se"][j])


def lr(big, small):
    return float(max(2 * (big["ll"] - small["ll"]), 0.0))


def models(P, T, name="all", outcome="e", only_tail=False):
    """the nested models of P1 and P2 on one set of rows (only those of P1 if only_tail). -> dict"""
    m0 = fit(P, T, name, [], outcome)
    s = m0["b"]
    m = {"0": m0, "h": fit(P, T, name, ["high"], outcome, s), "tail": fit(P, T, name, ["low", "high"], outcome, s)}
    if not only_tail:
        m.update(zh=fit(P, T, name, ["z", "high"], outcome, s), full=fit(P, T, name, ["z", "low", "high"], outcome, s), z=fit(P, T, name, ["z"], outcome, s))
    return m


def stats_of(m):
    """the numbers that the rules read. -> dict"""
    b1, s1 = coef(m["tail"], "low")
    bh, sh = coef(m["tail"], "high")
    lr1 = lr(m["tail"], m["h"])
    if "full" in m:
        b2, s2 = coef(m["full"], "low")
        bz, sz = coef(m["full"], "z")
        bl, sl = coef(m["z"], "z")
        lr2, lrz, lrl = lr(m["full"], m["zh"]), lr(m["full"], m["tail"]), lr(m["z"], m["0"])
    else:                                                                # P2 not needed in this world
        b2 = s2 = bz = sz = bl = sl = lr2 = lrz = lrl = float("nan")
    return {"b1": b1, "se1": s1, "lr1": lr1, "p1": float(chi2.sf(lr1, 1)), "b2": b2, "se2": s2, "lr2": lr2, "p2": float(chi2.sf(lr2, 1)),
            "bz": bz, "sez": sz, "lrz": lrz, "pz": float(chi2.sf(lrz, 1)), "blin": bl, "selin": sl, "lrlin": lrl, "bh": bh, "seh": sh,
            "n": m["tail"]["n"], "deaths": m["tail"]["deaths"]}


# ---------------------------------------------------------------- the registered rules
def holm(pvals, alpha=ALPHA):
    """Holm's step-down over the registered family. -> {name: rejected}"""
    order = sorted(pvals, key=lambda k: pvals[k])
    out, go = {k: False for k in pvals}, True
    for i, k in enumerate(order):
        go = go and pvals[k] <= alpha / (len(pvals) - i)
        out[k] = bool(go)
    return out


def rule_p1(s, rejected):
    """CONFIRMED: positive, rejected by Holm, and the upper 95 % limit of the rate ratio reaches Warny's lower limit (1.42).
    REFUTED: the upper 95 % limit lies under 1.42 (smaller than the known answer, or none). UNINFORMATIVE otherwise."""
    upper = float(np.exp(s["b1"] + norm.isf(0.025) * s["se1"]))
    if upper < WARNY_CI[0]:
        return "REFUTED"
    if s["b1"] > 0 and rejected and upper >= WARNY_CI[0]:
        return "CONFIRMED"
    return "UNINFORMATIVE"


def rule_p2(s, rejected):
    """CONFIRMED: lymphopenia adds to the straight line (positive, rejected by Holm). REFUTED: it does not add (p > 0.05) and the straight
    line adds to the two cut-offs with a negative slope (likelihood ratio above 3.84). UNINFORMATIVE otherwise."""
    if s["b2"] > 0 and rejected:
        return "CONFIRMED"
    if s["p2"] > ALPHA and s["bz"] < 0 and s["lrz"] > BAR:
        return "REFUTED"
    return "UNINFORMATIVE"


def rule_p3(bc, sc, bo, so):
    """the rule of E27 with model-based intervals. -> (state, row)"""
    R = e27.rows_wald({"x": (bc, sc)}, {"x": (bo, so)}, ["x"])["x"]
    state = {e27.STRONGER: "CONFIRMED", e27.SHARED: "REFUTED"}.get(R["label"], "UNINFORMATIVE")
    return state, R


def one_sided(p, b):
    """the one-sided p-value in the registered direction (a rise of the rate under 1.1), from a two-sided likelihood-ratio p."""
    return float(p / 2 if b > 0 else 1 - p / 2)


def verdicts(s, so):
    """every rule on one world. so = (coefficient, standard error) of lymphopenia on other deaths. -> dict"""
    rej = holm({"P1": one_sided(s["p1"], s["b1"]), "P2": one_sided(s["p2"], s["b2"])})
    st3, R = rule_p3(s["b1"], s["se1"], so[0], so[1])
    return {"P1": rule_p1(s, rej["P1"]), "P2": rule_p2(s, rej["P2"]), "P3": st3, "label": R["label"], "R": R, "holm": rej}


def quiet(P, T, only_tail=False):
    """the whole registered analysis, nothing printed (power worlds, null loops). With only_tail the models of P2 are not fitted: then only
    the label of P3 and the P1 numbers are meaningful (used in the worlds that gate P3 alone). -> (verdicts, stats)"""
    s = stats_of(models(P, T, only_tail=only_tail))
    o = fit(P, T, "all", ["low", "high"], "other")
    v = verdicts(s, coef(o, "low"))
    return v, s


def split_quiet(P, T):
    """the design of E37, for the record: positive and p < 0.05 on 1999-2004 AND on 2005-2014, each half fitted alone."""
    ok = True
    for name in ("dev", "ctl"):
        h, t = fit(P, T, name, ["high"]), fit(P, T, name, ["low", "high"])
        b, _ = coef(t, "low")
        ok = ok and b > 0 and chi2.sf(lr(t, h), 1) < ALPHA
    return bool(ok)


# ---------------------------------------------------------------- simulated outcomes on the real people (no real outcome is read)
def base_hazard(T):
    """the shape of the rate: the coefficients of S printed by E26, the inflammation composite set to 0 ; one level per cause, set below."""
    c = np.array(E26_S, float)
    c[COL_INFL] = 0.0
    c[0] = 0.0
    lp = T["X"] @ c
    return np.exp(lp - lp.mean()) * (T["b"] - T["a"])


def draw(P, T, h0, lev, rng, eff_c, eff_o):
    """one world: per one-year interval a death with the rate of cancer plus the rate of other causes ; the first one ends the follow-up.
    -> a copy of P with simulated `follow`, `e` and `other` (the real ones, if any, are replaced)"""
    p = T["p"]
    hc = h0 * np.exp(lev[0] + eff_c[p])
    ho = h0 * np.exp(lev[1] + eff_o[p])
    hit = np.flatnonzero(rng.random(len(p)) < -np.expm1(-(hc + ho)))
    hit = hit[np.lexsort((T["a"][hit], p[hit]))]
    who, first = np.unique(p[hit], return_index=True)
    r = hit[first]
    n = len(P["follow"])
    Q = dict(P)
    follow, e, oth = np.array(P["follow"], float), np.zeros(n), np.zeros(n)
    is_c = rng.random(len(r)) < hc[r] / (hc[r] + ho[r])
    follow[who] = T["a"][r] + rng.uniform(0.02, 1.0, len(r)) * (T["b"][r] - T["a"][r])
    e[who], oth[who] = is_c, ~is_c
    Q["follow"], Q["e"], Q["other"] = follow, e, oth
    return Q


def targets(n):
    """the cancer deaths of the base sample (1035 for 31275 adults) scaled to the people analysed ; other deaths by the ratio of E27."""
    c = SIZES["all"][1] * n / SIZES["all"][0]
    return c, c * OTHER_PER_CANCER


def calibrate(P, T, h0, rng, eff_c, eff_o, rounds=3, draws=4):
    """levels such that the simulated deaths have the target numbers on average (each round averages `draws` worlds)."""
    tc, to = targets(len(P["follow"]))
    lev = np.array([np.log(tc / h0.sum()), np.log(to / h0.sum())])
    for _ in range(rounds):
        got = np.zeros(2)
        for _ in range(draws):
            Q = draw(P, T, h0, lev, rng, eff_c, eff_o)
            got += [Q["e"].sum(), Q["other"].sum()]
        lev += np.log(np.array([tc, to]) / np.maximum(got / draws, 1.0))
    return lev


def scenarios(P):
    """{world: (effect on cancer, effect on other deaths) per person}"""
    low, z = P["low"], np.nan_to_num(P["z"])
    a = np.log(WARNY_HR)
    zero = np.zeros(len(low))
    return {"shared": (a * low, np.log(OTHER_HR) * low), "specific": (a * low, zero), "null": (zero, zero), "linear": (B1_G * z, zero)}


def power_on_design(P, rng, n_worlds=N_PW):
    """the registered analysis replayed on worlds simulated on these people and this follow-up. Reads no real outcome.
    -> (shares, mean simulated deaths (cancer, other))"""
    P = {k: v for k, v in P.items() if k not in ("e", "other")}       # the real outcome is not even passed on
    T = table({**P, "e": np.zeros(len(P["follow"])), "other": np.zeros(len(P["follow"]))})
    h0 = base_hazard(T)
    sc = scenarios(P)
    out, deaths = {}, []
    for world, n in n_worlds.items():
        ec, eo = sc[world]
        lev = calibrate(P, T, h0, rng, ec, eo)
        tally = {"P1 CONFIRMED": 0, "P1 REFUTED": 0, "P2 CONFIRMED": 0, "P2 REFUTED": 0, "SHARED": 0, "STRONGER": 0, "split": 0, "any CONFIRMED": 0, "mean a": 0.0}
        for i in range(n):
            Q = draw(P, T, h0, lev, rng, ec, eo)
            TQ = table(Q)
            v, sq = quiet(Q, TQ, only_tail=(world == "specific"))
            tally["mean a"] += sq["b1"]
            deaths.append((Q["e"].sum(), Q["other"].sum()))
            tally["P1 CONFIRMED"] += v["P1"] == "CONFIRMED"
            tally["P1 REFUTED"] += v["P1"] == "REFUTED"
            tally["P2 CONFIRMED"] += v["P2"] == "CONFIRMED"
            tally["P2 REFUTED"] += v["P2"] == "REFUTED"
            tally["SHARED"] += v["label"] == e27.SHARED
            tally["STRONGER"] += v["label"] == e27.STRONGER
            tally["any CONFIRMED"] += any(v[k] == "CONFIRMED" for k in ("P1", "P2", "P3"))
            if world == "shared" and i < N_SPLIT:
                tally["split"] += split_quiet(Q, TQ)
        out[world] = {k: c / max(n, 1) for k, c in tally.items()}
        if world == "shared":
            out[world]["split"] = tally["split"] / max(min(n, N_SPLIT), 1)
    return out, tuple(np.mean(deaths, 0)) if deaths else (float("nan"), float("nan"))


def gates(power):
    g1 = power["shared"]["P1 CONFIRMED"]
    g2 = power["shared"]["P2 CONFIRMED"]
    g3 = min(power["shared"]["SHARED"], power["specific"]["STRONGER"])
    return {"G1": g1, "G2": g2, "G3": g3}


# ---------------------------------------------------------------- null loops
def null_loops(P, T, rng, n_loops):
    """follow-up, cancer death and other death permuted together between people of the same sex, ten-year age band and wave ; the
    registered analysis replayed. -> dict of counts and the likelihood ratios of P1"""
    st = e37.strata_of(P)
    c = {"P1": 0, "P2": 0, "P3": 0}
    lrs = np.zeros(n_loops)
    for i in range(n_loops):
        o = e37.permuted(rng, st)
        Q = permute_outcomes(P, o)
        v, s = quiet(Q, table(Q))
        lrs[i] = s["lr1"]
        for k in c:
            c[k] += v[k] == "CONFIRMED"
    return c, lrs


def null_limit(n):
    return int(binom.ppf(0.99, n, 0.05))


# ---------------------------------------------------------------- printed lines
def fmt(b, se):
    q = norm.isf(0.025)
    return f"{b:+.3f} [{b - q * se:+.3f}, {b + q * se:+.3f}] (rate ratio {np.exp(b):.2f} [{np.exp(b - q * se):.2f}, {np.exp(b + q * se):.2f}])"


def line_k5(base, kept):
    ok = all(kept[k][0] >= KEEP_ADULTS * base[k][0] and kept[k][1] >= KEEP_DEATHS * base[k][1] for k in ("dev", "ctl"))
    say(f"[{'PASS' if ok else 'FAIL'}] K5 the people with a lymphocyte count and a red cell width keep at least {100 * KEEP_ADULTS:.0f} % of the adults and "
        f"{100 * KEEP_DEATHS:.0f} % of the cancer deaths: " + " ; ".join(f"{e37.TEXT[k]} {kept[k][0]} of {base[k][0]} adults, {kept[k][1]} of {base[k][1]} cancer deaths"
                                                                           for k in ("dev", "ctl")), "K5")
    return bool(ok)


def line_k7(P, other_dev):
    """the second outcome is the one registered: deaths from any other cause in 1999-2004 (a count of a period, not by group) are those
    printed by E27, no person has both deaths, and both indicators are 0 or 1."""
    dev = P["wave"] < FIRST_LATE
    n_o = int(P["other"][dev].sum())
    both = int(np.sum((P["e"] > 0) & (P["other"] > 0)))
    binary = bool(np.all(np.isin(P["e"], (0, 1))) and np.all(np.isin(P["other"], (0, 1))))
    ok = n_o == other_dev and both == 0 and binary
    say(f"[{'PASS' if ok else 'FAIL'}] K7 deaths from any other cause, 1999-2004: {n_o} ({other_dev}, E27) ; people with both a cancer death and another death: {both} (0) ; "
        f"indicators 0 or 1: {'yes' if binary else 'NO'}", "K7")
    return bool(ok)


def line_k6(P, reg):
    """the count is given to 0.1 in every wave ; the numbers of people, of lymphopenic people and of people above 3.7 are those registered."""
    grid = {int(w): float(on_grid(P["lym"][P["wave"] == w]).mean()) for w in np.unique(P["wave"])}
    n, lo, hi = len(P["lym"]), int(P["low"].sum()), int(P["high"].sum())
    every = all(int(np.sum(P["low"][P["wave"] == w])) > 0 for w in np.unique(P["wave"]))
    ok = min(grid.values()) >= GRID_SHARE and len(grid) == 8 and every and (n, lo, hi) == (reg["n"], reg["low"], reg["high"])
    say(f"[{'PASS' if ok else 'FAIL'}] K6 the exposure is the one registered: {n} adults ({reg['n']}), {lo} under 1.1 ({reg['low']}), {hi} above 3.7 ({reg['high']}) ; "
        f"lymphopenic people in every one of the {len(grid)} waves: {'yes' if every else 'NO'} ; share of counts on the 0.1 grid, smallest over the waves {min(grid.values()):.4f} "
        f"(at least {GRID_SHARE})", "K6")
    return bool(ok)


def line_exposure(P):
    lo, hi = P["low"] > 0, P["high"] > 0
    dev = P["wave"] < FIRST_LATE
    say(f"  the exposure, no outcome: under 1.1 x 10^9/L {int(lo.sum())} adults ({100 * lo.mean():.2f} %), {int((lo & dev).sum())} in 1999-2004 and {int((lo & ~dev).sum())} in "
        f"2005-2014 ; median age {np.median(P['age'][lo]):.0f} (all {np.median(P['age']):.0f}) ; above 3.7: {int(hi.sum())} ; 2.5th percentile of the count "
        f"{np.percentile(P['lym'], 2.5):.1f} (Warny: 1.1 was the 2.5th percentile of a cohort of median age 68)", "exposure")


def line_gate(tag, what, p):
    ok = bool(p >= GATE_POWER)
    say(f"[{'PASS' if ok else 'FAIL'}] {tag} power gate of {what}: {p:.2f} (at least {GATE_POWER:.2f} needed)", tag)
    return ok


def lines_gates(power, deaths, n_worlds, source):
    say(f"  power ({source} ; both causes of death simulated on these people and this follow-up, no real outcome read ; cancer rate shaped by the S of E26 without "
        f"the composite, levels from the counts of earlier logs ; mean simulated deaths: cancer {deaths[0]:.0f}, other {deaths[1]:.0f}) ; worlds: "
        + ", ".join(f"{k} {v}" for k, v in n_worlds.items()), "power head")
    g = gates(power)
    ok = {"G1": line_gate("G1", f"P1 (lymphopenia at Warny's {WARNY_HR} on cancer death, other deaths at {OTHER_HR} ; P1 CONFIRMED)", g["G1"]),
          "G2": line_gate("G2", "P2 (same worlds ; P2 CONFIRMED)", g["G2"]),
          "G3": line_gate("G3", f"P3 (the smaller of: SHARED where other deaths are at {OTHER_HR}, {power['shared']['SHARED']:.2f} ; STRONGER FOR CANCER where they are at 1, "
                                f"{power['specific']['STRONGER']:.2f})", g["G3"])}
    say(f"    read-outs of the power worlds: nothing planted: P1 REFUTED {power['null']['P1 REFUTED']:.2f}, any verdict CONFIRMED {power['null']['any CONFIRMED']:.2f} ; "
        f"Warny's ratio on a straight line ({B1_G:+.3f} per standard deviation, the refuted link B1 of E38): P2 REFUTED {power['linear']['P2 REFUTED']:.2f}, "
        f"P2 CONFIRMED {power['linear']['P2 CONFIRMED']:.2f} ; mean a of lymphopenia in the shared worlds {power['shared']['mean a']:+.3f} (planted {np.log(WARNY_HR):+.3f}) ; the design of E37 (both halves alone, p < 0.05 each) in the first {N_SPLIT} shared worlds: {power['shared']['split']:.2f}", "power read-out")
    return ok


def line_k4(c, lrs):
    n, lim = len(lrs), null_limit(len(lrs))
    q = float(np.percentile(lrs, 95))
    ok = all(v <= lim for v in c.values()) and q <= BAR + CEILING
    say(f"[{'PASS' if ok else 'FAIL'}] K4 null loops (follow-up and both deaths permuted within sex, ten-year age band and wave, {n} loops, all waves): CONFIRMED in "
        + " ; ".join(f"{k} {v}" for k, v in c.items()) + f" loops (limit {lim} each, a rate of 5 %) ; 95th percentile of the likelihood ratio of P1 {q:.2f} "
        f"(at most {BAR + CEILING:.2f})", "K4")
    return bool(ok)


def line_k3(b, se, lrv):
    ok = b > 0 and lrv > BAR
    say(f"[{'PASS' if ok else 'FAIL'}] K3 positive control, already seen (E9 all waves 1.23 per SD, E27): red cell distribution width on death from cancer, "
        f"all waves, a = {fmt(b, se)}, likelihood ratio {lrv:.2f} (needs a > 0 and more than {BAR:.2f})", "K3")
    return bool(ok)


def size_note(b, se):
    """section 2: a lower limit above Warny's upper limit is still CONFIRMED, and the log says so."""
    lower = float(np.exp(b - norm.isf(0.025) * se))
    return (f" ; the lower 95 % limit {lower:.2f} lies above Warny's upper limit {WARNY_CI[1]}: larger than the known answer (still CONFIRMED by the rule "
            f"if the other clauses hold)") if lower > WARNY_CI[1] else ""


def line_p1(s, gate):
    say(f"    P1 line, {TEXT['all']}: {s['n']} adults, {s['deaths']} cancer deaths ; lymphopenia (under 1.1) against 1.1-3.7: a = {fmt(s['b1'], s['se1'])} ; "
        f"likelihood ratio {s['lr1']:.2f}, p = {s['p1']:.2g} ; Warny {WARNY_HR} [{WARNY_CI[0]}, {WARNY_CI[1]}]" + size_note(s["b1"], s["se1"])
        + ("" if gate else " ; a read-out (G1 failed)"), "P1 line")


def line_p2(s, gate):
    say(f"    P2 line, {TEXT['all']}: lymphopenia beside the straight line on the log count: a = {fmt(s['b2'], s['se2'])}, likelihood ratio {s['lr2']:.2f}, "
        f"p = {s['p2']:.2g} ; the straight line beside the two cut-offs: {s['bz']:+.3f} [{s['bz'] - 1.96 * s['sez']:+.3f}, {s['bz'] + 1.96 * s['sez']:+.3f}] per "
        f"standard deviation, likelihood ratio {s['lrz']:.2f}" + ("" if gate else " ; a read-out (G2 failed)"), "P2 line")


def line_holm(s, rej):
    say(f"    Holm over the two tests, one-sided in Warny's direction (P1 p = {one_sided(s['p1'], s['b1']):.2g}, P2 p = {one_sided(s['p2'], s['b2']):.2g} ; "
        f"alpha {ALPHA}): P1 {'rejected' if rej['P1'] else 'not rejected'}, "
        f"P2 {'rejected' if rej['P2'] else 'not rejected'}", "holm")


def line_p3(s, o, R, gate):
    say(f"    P3 line, {TEXT['all']}: lymphopenia on cancer death {fmt(s['b1'], s['se1'])} ; on any other death ({o['deaths']} deaths) {fmt(*coef(o, 'low'))} ; "
        f"cancer minus other {R['bc'] - R['bo']:+.3f} [{R['ci_d'][0]:+.3f}, {R['ci_d'][1]:+.3f}] ; label by the rule of E27, model-based intervals: {R['label']}"
        + ("" if gate else " ; a read-out (G3 failed)"), "P3 line")


def verdict(tag, text, state, gate, gname):
    st = state if gate else "UNINFORMATIVE"
    say(f"{tag} ({text}{'' if gate else f' ; {gname} failed, the line is a read-out'}): {st}", tag)
    return st


def stop(res, which=None):
    bad = which or ", ".join(k for k, ok in res["k"].items() if not ok)
    say(f"E42: UNINFORMATIVE ({bad} failed)", "stop")
    return res


def counts_of(P):
    dev = P["wave"] < FIRST_LATE
    return {"all": (len(P["e"]), int(P["e"].sum())), "dev": (int(dev.sum()), int(P["e"][dev].sum())), "ctl": (int((~dev).sum()), int(P["e"][~dev].sum()))}


def inside_b2(b):
    """the straight line alone against the tail link of E38 (B2): inside the union of the two predicted intervals? -> (inside, low end, high end)"""
    lo_s, hi_s = min(B2["specific"][1], B2["generic"][1]), max(B2["specific"][2], B2["generic"][2])
    return bool(lo_s <= b <= hi_s), lo_s, hi_s


def above_ceiling(lo_hr, g):
    """the lower 95 % limit of the rate ratio against R-pop's ceiling 1 + Gamma (the upper end of its interval)."""
    return bool(lo_hr > 1 + g[2])


def readouts(P, T, m):
    """lines without verdict, after the verdicts."""
    say("  read-outs, no verdict:", "read-out head")
    s = stats_of(m)
    inside, lo_s, hi_s = inside_b2(s["blin"])
    say(f"    the straight line alone on the log count, all waves: {s['blin']:+.3f} [{s['blin'] - 1.96 * s['selin']:+.3f}, {s['blin'] + 1.96 * s['selin']:+.3f}] per standard deviation, "
        f"likelihood ratio {s['lrlin']:.2f} ; E37 on 1999-2004: {E37_LIN[0]:+.3f} [{E37_LIN[1]:+.3f}, {E37_LIN[2]:+.3f}] ; the tail link of E38 (B2) predicted "
        f"{B2['generic'][0]:+.3f} [{B2['generic'][1]:+.3f}, {B2['generic'][2]:+.3f}] (generic), {B2['specific'][0]:+.3f} (specific) ; "
        f"inside [{lo_s:+.3f}, {hi_s:+.3f}]: {'yes' if inside else 'no'}", "linear")
    for name in ("dev", "ctl"):
        h, t = fit(P, T, name, ["high"]), fit(P, T, name, ["low", "high"])
        b, se = coef(t, "low")
        say(f"    lymphopenia, {TEXT[name]}: {t['n']} adults, {t['deaths']} cancer deaths ; a = {fmt(b, se)} ; likelihood ratio {lr(t, h):.2f}", "split")
    h, t = fit(P, T, "late", ["high"]), fit(P, T, "late", ["low", "high"])
    b, se = coef(t, "low")
    say(f"    lymphopenia, {TEXT['late']} (a hidden tumour can lower the count): {t['deaths']} cancer deaths ; a = {fmt(b, se)} ; likelihood ratio {lr(t, h):.2f}", "late")
    P2 = dict(P)
    names = []
    for i, col in enumerate(bands_of(P["lym"])):
        P2[f"band{i}"] = col
        names.append(f"band{i}")
    r = fit(P2, T, "all", names)
    say("    the count in bands against 2.0-2.9, all waves, cancer death: " + " ; ".join(f"{lab} ({int(P2[f'band{i}'].sum())} adults) {fmt(*coef(r, f'band{i}'))}"
                                                                               for i, (lab, _, _) in enumerate(BANDS)), "bands")
    Pa = dict(P)
    Pa["any"] = np.clip(P["e"] + P["other"], 0, 1)
    a = fit(Pa, T, "all", ["low", "high"], "any")
    say(f"    lymphopenia on death from any cause, all waves ({a['deaths']} deaths): {fmt(*coef(a, 'low'))} ; Warny, all causes {WARNY_ALL} "
        f"(1.51-1.76) ; other causes in Warny: " + ", ".join(f"{k} {v}" for k, v in WARNY_OTHER.items()), "any death")
    lo_hr = float(np.exp(s["b1"] - norm.isf(0.025) * s["se1"]))
    say("    R-pop's immune ceiling (E38: a deficit of E can raise the rate of cancer death at most 1 + Gamma ; all cancer deaths, E_d = 0): "
        + " ; ".join(f"{k} Gamma {g[0]:.3f}, ceiling {1 + g[0]:.2f} [{1 + g[1]:.2f}, {1 + g[2]:.2f}], the lower 95 % limit here {lo_hr:.2f} "
                     f"{'lies above it' if above_ceiling(lo_hr, g) else 'does not lie above it'}" for k, g in GAMMA.items()), "ceiling")
    say(f"    above 3.7 against 1.1-3.7, cancer death, all waves: {fmt(s['bh'], s['seh'])} ({int(P['high'].sum())} adults ; Warny's abstract gives 1.17 [1.04, 1.31] for mortality, the cause not named)", "high")
    return s


# ---------------------------------------------------------------- the whole analysis (real data and self-test)
def analyse(P, rng, k1, ref_s, reg=None, n_null=N_NULL, n_pw=N_PW, source="computed now on the real design", other_dev=OTHER_DEV):
    """everything after the people are loaded. -> dict ; "P1" is None if a safeguard stopped the run."""
    reg = REG if reg is None else reg
    res = {"P1": None, "P2": None, "P3": None, "k": {"K1": bool(k1)}}
    if not k1:
        return stop(res)
    dev_people = P["wave"] < FIRST_LATE
    Pd = {k: v[dev_people] for k, v in P.items()}
    Td = table(Pd)
    bS, _ = dual.poisson_fit(Td["X"], Td["last"] * Pd["e"][Td["p"]], np.log(Td["b"] - Td["a"]))
    res["bS"] = bS
    res["k"]["K2"] = e37.line_k2(bS, bS if ref_s is None else ref_s)
    KINDS.add("K2")
    res["k"]["K7"] = line_k7(P, other_dev)
    base = counts_of(P)
    known = ~np.isnan(P["lym"]) & (P["lym"] > 0) & ~np.isnan(P["rdw"]) & (P["rdw"] > 0)
    P = prepare({k: v[known] for k, v in P.items()})
    res["k"]["K5"] = line_k5(base, counts_of(P))
    res["k"]["K6"] = line_k6(P, reg)
    line_exposure(P)
    if not all(res["k"].values()):
        return stop(res)
    T = table(P)
    # power gates: no real outcome is read
    power, deaths = power_on_design(P, rng, n_pw)
    g = lines_gates(power, deaths, n_pw, source)
    res.update(power=power, gates=g)
    # null loops, then the positive control, then the test
    c, lrs = null_loops(P, T, rng, n_null)
    res["null"] = (c, lrs)
    res["k"]["K4"] = line_k4(c, lrs)
    if not res["k"]["K4"]:
        return stop(res)
    pc = fit(P, T, "all", ["zr"])
    b, se = coef(pc, "zr")
    res["k"]["K3"] = line_k3(b, se, lr(pc, fit(P, T, "all", [])))
    if not res["k"]["K3"]:
        return stop(res)
    say(f"  the test, {TEXT['all']} (S: age curve, sex, four tobacco terms, two entry terms, a period term ; no inflammation composite):", "read-out head")
    m = models(P, T)
    s = stats_of(m)
    o = fit(P, T, "all", ["low", "high"], "other")
    v = verdicts(s, coef(o, "low"))
    line_p1(s, g["G1"])
    line_p2(s, g["G2"])
    line_holm(s, v["holm"])
    line_p3(s, o, v["R"], g["G3"])
    res["stats"], res["label"] = s, v["label"]
    res["P1"] = verdict("P1", f"lymphopenia goes with later death from cancer at about Warny's size: CONFIRMED if positive, rejected by Holm (one-sided) and the upper 95 % limit reaches "
                              f"{WARNY_CI[0]} ; REFUTED if the upper limit lies under {WARNY_CI[0]}", v["P1"], g["G1"], "G1")
    res["P2"] = verdict("P2", "the excess sits in the low tail: CONFIRMED if lymphopenia adds to the straight line (positive, Holm, one-sided) ; REFUTED if it does not (p > 0.05) "
                              "and the straight line adds to the cut-offs with a negative slope", v["P2"], g["G2"], "G2")
    res["P3"] = verdict("P3", "specific to cancer death: CONFIRMED if STRONGER FOR CANCER (the specific reading) ; REFUTED if SHARED (the generic reading, a marker of "
                              "general ill health)", v["P3"], g["G3"], "G3")
    res["read"] = readouts(P, T, m)
    return res


def guarded(fn):
    try:
        fn()
        return 0
    except Exception as err:
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {clean(err)}) ; no further line, no verdict", "error")
        return 1


HEAD = ("E42 — THE LOW TAIL OF THE LYMPHOCYTE COUNT AND LATER DEATH FROM CANCER (NHANES 1999-2014, all waves together; unweighted; corrected sample of E21; "
        "the known answer: Warny et al. 2020, doi 10.1503/cmaj.191024, HR 1.67 [1.42, 1.97] under 1.1 x 10^9/L; associations, not a test for a person; "
        "NOTHING HERE DETECTS OR SCREENS A CANCER)")


def line_dropped(n):
    if n:
        say(f"  {n} people with no follow-up left out", "dropped")


# ---------------------------------------------------------------- real data
def claim(log):
    try:
        with open(log, "x") as f:
            f.write(HEAD + "\n  THE RUN HAS STARTED ; this file is rewritten when the run ends ; if this line is the last one, the run did not end\n")
        return True
    except FileExistsError:
        print(f"E42 has already been launched: {Path(log).name} exists ; the pre-registration allows one run ; nothing was computed and nothing was written")
        return False


def from_e37(P37):
    """the people of the E37 loader, with the two blood measures of this test taken out of its panel."""
    P = {k: v for k, v in P37.items() if k not in ("V", "wk", "heavy")}
    P["lym"] = np.asarray(P37["V"][:, e37.IDX["lym"]], float)
    P["rdw"] = np.asarray(P37["V"][:, e37.IDX["rdw"]], float)
    return P


def load(d):
    P37, g, oe, dropped = e37.load(d)
    return from_e37(P37), g, oe, dropped


def parse(argv):
    """strict: exactly ['--selftest'] or exactly one argument that is not an option. -> ('selftest', None) | ('run', path) | ('usage', reason)"""
    if argv == ["--selftest"]:
        return "selftest", None
    if len(argv) == 1 and argv[0].strip() and not argv[0].startswith("-"):
        return "run", argv[0]
    bad = [a for a in argv if a.startswith("-") and a != "--selftest"]
    if bad:
        return "usage", "unknown option " + " ".join(bad)
    return "usage", "empty argument" if len(argv) == 1 else "wrong number of arguments"


def pool_ready(d):
    """the directory holds, for each of the 8 waves, the demography file, the blood count file and the linked mortality file (checked by
    name only, before the run is claimed, so that a wrong directory does not spend the one run). -> the names missing"""
    from pooled_risk_factors import WAVES
    have = {f.name.lower() for f in Path(d).iterdir()} if Path(d).is_dir() else set()
    need = []
    for w in WAVES:
        need += [f"DEMO{w[1]}.xpt", f"{w[3]}.xpt", f"NHANES_{w[7]}_MORT_2019_PUBLIC.dat"]
    return [n for n in need if n.lower() not in have]


USAGE = "usage: ELENCHUS_ZERO_FIX=1 python3 -P sim/lymphopenia_tail.py --selftest | POOL   (POOL = directory of the survey files ; the script must be in sim/, beside results/)"


def main(argv=None, here=HERE) -> int:
    argv = sys.argv[1:] if argv is None else argv
    what, arg = parse(argv)
    if what == "usage":
        print(f"{arg} ; {USAGE}")
        return 2
    if what == "selftest":
        return selftest()
    if not RERUN:
        print("run with ELENCHUS_ZERO_FIX=1 (the corrected sample of E21 is the reference)")
        return 2
    log = here.parent / "results" / LOG
    if log.exists():                                                     # already launched: exit 3 before anything else is looked at
        claim(log)
        return 3
    if not Path(arg).is_dir() or not log.parent.is_dir():
        print(USAGE)
        return 2
    missing = pool_ready(arg)
    if missing:
        print(f"not the directory of the survey files ({len(missing)} expected files missing, e.g. {missing[0]}) ; nothing was computed and nothing was written")
        return 2
    if not claim(log):
        return 3
    d = Path(arg)
    rng = np.random.default_rng(SEED)
    say(HEAD, "head")

    def body():
        P, g, oe, dropped = load(d)
        line_dropped(dropped)
        k1 = e37.line_k1(RERUN, counts_of(P), g, oe)
        KINDS.add("K1")
        analyse(P, rng, k1, E26_S)

    code = guarded(body)
    log.write_text("\n".join(OUT) + "\n")
    return code


# ---------------------------------------------------------------- self-test (simulated people only)
def world(rng, level, b_low=0.0, b_lin=0.0, o_low=0.0, early=0.0, n_dev=SIZES["dev"][0], n_ctl=SIZES["ctl"][0], rdw_c=0.15):
    """simulated people, cancer death and other death competing year by year ; a lymphocyte count to 0.1, lower with age, higher in smokers.
    b_low: on cancer death under 1.1 ; b_lin: per SD of the log count ; o_low: on other deaths under 1.1 ; early: under 1.1, first five years only."""
    n = n_dev + n_ctl
    wave = np.concatenate([rng.integers(0, 3, n_dev), rng.integers(3, 8, n_ctl)])
    age = rng.uniform(20, 85, n)
    male = (rng.random(n) < 0.48).astype(float)
    smk = rng.random(n) < 0.47
    quit_ = smk & (rng.random(n) < 0.55)
    cur = (smk & ~quit_).astype(float)
    dur = np.where(smk, rng.uniform(0.2, 1.0, n) * np.minimum(age - 16, 45) / 10, 0.0)
    dose = np.log1p(np.exp(rng.normal(0, 0.5, n) + 1.2 * cur + 0.2 * quit_))
    u = rng.normal(0, 1, n)
    loglym = np.log(2.05) + 0.31 * u - 0.006 * (age - 50) + 0.08 * cur          # lymphopenic people older, as in the real files (median 63 against 46)
    lym = np.round(np.exp(loglym), 1)
    lym = np.where(lym <= 0, 0.1, lym)
    zr = rng.normal(0, 1, n)
    rdw = np.exp(np.log(13.0) + 0.08 * zr)
    infl = 0.64 * (0.4 * u + 0.6 * rng.normal(0, 1, n))
    lo = (lym < LOW_CUT - GRID).astype(float)
    zl = (loglym - loglym.mean()) / loglym.std()
    fmax = 20.5 - 2.0 * wave
    lin_c = np.where(wave < 3, level["dev"], level["ctl"]) + 0.5 * male + 0.9 * (dose - dose.mean()) + 0.2 * cur + b_low * lo + b_lin * zl + rdw_c * zr
    lin_o = level["other"] + 0.3 * male + 0.45 * (dose - dose.mean()) + o_low * lo + 0.2 * zr
    follow, e, oth = fmax.copy(), np.zeros(n), np.zeros(n)
    alive = np.ones(n, bool)
    for j in range(21):
        idx = np.flatnonzero(alive & (fmax > j))
        if len(idx) == 0:
            break
        at = age[idx] + j + 0.5
        hc = np.exp(lin_c[idx] + 0.82 * (at - 60) / 10 - 1.083 * (j < 1) - 0.285 * (1 <= j < 5) + early * lo[idx] * (j < 5))
        ho = np.exp(lin_o[idx] + 0.95 * (at - 60) / 10)
        t = rng.exponential(1.0, len(idx)) / (hc + ho)
        die = t < np.minimum(1.0, fmax[idx] - j)
        who = idx[die]
        is_c = rng.random(die.sum()) < (hc / (hc + ho))[die]
        follow[who] = j + t[die]
        e[who], oth[who] = is_c, ~is_c
        alive[who] = False
    miss = rng.random(n) < 0.01
    lym[miss] = np.nan
    return {"age": age, "male": male, "former": quit_.astype(float), "cur": cur, "dose": dose, "dur": dur, "infl": infl, "follow": follow, "e": e,
            "other": oth, "wave": wave, "lym": lym, "rdw": rdw}


def calibrate_world(rng, **kw):
    level = {"dev": -6.3, "ctl": -6.3, "other": -5.0}
    for _ in range(4):
        P = world(rng, level, **kw)
        dev = P["wave"] < 3
        for k, target, g in zip(("dev", "ctl", "other"), (SIZES["dev"][1], SIZES["ctl"][1], OTHER_PER_CANCER * SIZES["all"][1]),
                                (P["e"][dev].sum(), P["e"][~dev].sum(), P["other"].sum())):
            level[k] += float(np.log(target / max(g, 1.0)))
    return level


def odev(P):
    """the number of other deaths in 1999-2004 of a simulated world (K7 reads the number printed by E27 on the real one)."""
    return int(P["other"][P["wave"] < FIRST_LATE].sum())


def reg_of(P):
    """the registered exposure numbers of a simulated world (as the preflight did on the real one)."""
    k = ~np.isnan(P["lym"]) & (P["lym"] > 0) & ~np.isnan(P["rdw"]) & (P["rdw"] > 0)
    return {"n": int(k.sum()), "low": int(low_of(P["lym"][k]).sum()), "high": int(high_of(P["lym"][k]).sum())}


def selftest() -> int:
    import tempfile
    import time
    global power_on_design, null_loops, fit
    clock = time.process_time()
    rng = np.random.default_rng(SEED)
    ok = {}
    say("SELFTEST (simulated people only ; nothing is written to results/) ; the heading of the real run reads:")
    say(HEAD, "head")
    line_dropped(0)
    line_dropped(2)
    # ---- pure pieces
    lym = np.array([0.4, 1.0, 1.1, 1.0000001, 3.7, 3.8, np.nan, 2.0])
    ok["cut-offs"] = (list(low_of(lym)) == [True, True, False, True, False, False, False, False]
                      and list(high_of(lym)) == [False, False, False, False, False, True, False, False]
                      and abs(np.log(WARNY_HR) - 0.5128) < 1e-3 and WARNY_CI == (1.42, 1.97) and LOW_CUT == 1.1 and HIGH_CUT == 3.7)
    zz = zlin(np.r_[np.exp(np.arange(10.0)), np.exp(np.arange(10.0))], np.r_[np.zeros(10), np.ones(10)])
    ok["scale of E37"] = abs(zz[:10].mean()) < 1e-12 and abs(zz[:10].std() - 1) < 1e-12 and np.allclose(zz[:10], zz[10:])
    ok["Holm"] = (holm({"P1": 0.02, "P2": 0.04}) == {"P1": True, "P2": True} and holm({"P1": 0.03, "P2": 0.04}) == {"P1": False, "P2": False}
                  and holm({"P1": 0.001, "P2": 0.06}) == {"P1": True, "P2": False} and holm({"P1": 0.2, "P2": 0.01}) == {"P1": False, "P2": True}
                  and holm({"P1": 0.026, "P2": 0.001}) == {"P1": True, "P2": True}
                  and one_sided(0.04, 0.3) == 0.02 and one_sided(0.04, -0.3) == 0.98)
    st = lambda b1, se1, p1=0.001, b2=0.4, p2=0.001, bz=0.0, lrz=0.0: {"b1": b1, "se1": se1, "p1": p1, "b2": b2, "p2": p2, "bz": bz, "lrz": lrz}   # noqa: E731
    ok["P1 rule"] = (rule_p1(st(0.5, 0.13), True) == "CONFIRMED" and rule_p1(st(0.5, 0.13), False) == "UNINFORMATIVE"
                     and rule_p1(st(0.0, 0.10), False) == "REFUTED" and rule_p1(st(0.15, 0.05), True) == "REFUTED"
                     and rule_p1(st(0.1, 0.2), False) == "UNINFORMATIVE" and rule_p1(st(-0.5, 0.1), True) == "REFUTED"
                     and rule_p1(st(1.2, 0.1), True) == "CONFIRMED")
    ok["P2 rule"] = (rule_p2(st(0.5, 0.1, b2=0.4), True) == "CONFIRMED" and rule_p2(st(0.5, 0.1, b2=-0.4), True) != "CONFIRMED"
                     and rule_p2(st(0.5, 0.1, b2=0.05, p2=0.6, bz=-0.3, lrz=20.0), False) == "REFUTED"
                     and rule_p2(st(0.5, 0.1, b2=0.05, p2=0.6, bz=-0.3, lrz=2.0), False) == "UNINFORMATIVE"
                     and rule_p2(st(0.5, 0.1, b2=0.05, p2=0.6, bz=+0.3, lrz=20.0), False) == "UNINFORMATIVE"
                     and rule_p2(st(0.5, 0.1, b2=0.05, p2=0.6, bz=+0.01, lrz=20.0), False) == "UNINFORMATIVE"
                     and rule_p2(st(0.5, 0.1, b2=0.05, p2=0.04, bz=-0.3, lrz=20.0), False) == "UNINFORMATIVE"
                     and rule_p2(st(0.5, 0.1, b2=0.3, p2=0.03, bz=-0.3, lrz=20.0), False) == "UNINFORMATIVE")
    ok["P3 rule"] = (rule_p3(0.5, 0.13, 0.49, 0.07)[0] == "REFUTED" and rule_p3(0.6, 0.12, 0.0, 0.07)[0] == "CONFIRMED"
                     and rule_p3(0.2, 0.13, 0.2, 0.07)[0] == "UNINFORMATIVE" and rule_p3(0.6, 0.12, 0.25, 0.07)[0] == "CONFIRMED"
                     and rule_p3(0.5, 0.13, 0.9, 0.07)[0] == "REFUTED" and rule_p3(0.5, 0.13, 0.49, 0.30)[0] == "UNINFORMATIVE")
    # (audit) the rules as wired together, the boundaries of P1, the read-out comparisons, the registered constants
    vA = verdicts(st(0.5, 0.13, p1=0.06, b2=0.4, p2=0.001), (0.0, 0.07))           # two-sided 0.06: rejected only one-sided
    vB = verdicts(st(0.5, 0.13, p1=0.07, b2=-0.4, p2=0.001), (0.49, 0.07))         # P2 against Warny's direction: its one-sided p is 0.9995
    vC = verdicts(st(-0.5, 0.13, p1=0.0001, b2=0.4, p2=0.001), (0.0, 0.07))
    ok["verdicts wired"] = (
        vA["holm"] == {"P1": True, "P2": True} and vA["P1"] == "CONFIRMED" and vA["P2"] == "CONFIRMED" and vA["P3"] == "CONFIRMED"
        and vB["holm"] == {"P1": False, "P2": False} and vB["P1"] == "UNINFORMATIVE" and vB["P2"] != "CONFIRMED" and vB["P3"] == "REFUTED"
        and vC["holm"]["P1"] is False and vC["P1"] == "REFUTED")
    ok["P1 boundaries"] = (rule_p1(st(0.2, 0.08), False) == "UNINFORMATIVE" and rule_p1(st(0.2, 0.07), False) == "REFUTED"
                           and rule_p1(st(0.2, 0.08), True) == "CONFIRMED" and rule_p1(st(0.40, 0.20), True) == "CONFIRMED"
                           and size_note(1.0, 0.1) != "" and size_note(0.5, 0.1) == "" and size_note(0.6, 0.01) == "")
    ok["read-out comparisons"] = (inside_b2(-0.03)[0] and inside_b2(-0.020)[0] and inside_b2(-0.040)[0] and not inside_b2(-0.019)[0] and not inside_b2(-0.041)[0]
                                  and inside_b2(0.0)[1:] == (-0.040, -0.020)
                                  and above_ceiling(1.87, GAMMA["specific"]) and not above_ceiling(1.85, GAMMA["specific"])
                                  and above_ceiling(2.15, GAMMA["generic"]) and not above_ceiling(2.13, GAMMA["generic"]))
    bl = bands_of([1.0, 1.1, 1.4, 1.5, 1.9, 2.0, 2.9, 3.0, 3.7, 3.8, 0.3, 5.0])
    ok["bands"] = ([list(np.flatnonzero(c)) for c in bl] == [[0, 10], [1, 2], [3, 4], [7, 8], [9, 11]] and [b[0] for b in BANDS] ==
                   ["under 1.1", "1.1-1.4", "1.5-1.9", "3.0-3.7", "3.8 or more"])
    Pp = {"follow": np.array([1.0, 2.0, 3.0]), "e": np.array([1.0, 0, 0]), "other": np.array([0, 1.0, 0]), "lym": np.array([0.9, 2.0, 3.0]), "age": np.array([50.0, 60, 70])}
    Qp = permute_outcomes(Pp, np.array([2, 0, 1]))
    ok["null exchange"] = (list(Qp["follow"]) == [3.0, 1.0, 2.0] and list(Qp["e"]) == [0, 1, 0] and list(Qp["other"]) == [0, 0, 1]
                           and Qp["lym"] is Pp["lym"] and Qp["age"] is Pp["age"])
    ok["registered constants"] = (SEED == 42 and N_NULL == 200 and N_PW == {"shared": 300, "specific": 150, "null": 100, "linear": 60} and N_SPLIT == 60
                                  and REG == {"n": 31167, "low": 809, "high": 738} and OTHER_HR == 1.63 and WARNY_ALL == 1.63 and B1_G == -0.287
                                  and ALPHA == 0.05 and GATE_POWER == 0.80 and CEILING == 3.0 and DELAY == 5.0 and CLIP == 4.0
                                  and (KEEP_ADULTS, KEEP_DEATHS, GRID_SHARE) == (0.97, 0.95, 0.99) and OTHER_DEV == 2232 and OTHER_PER_CANCER == 2232 / 569
                                  and BASE == [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11] and tuple(ENTRY) == (10, 11) and COL_INFL == 9 and FIRST_LATE == 3
                                  and E26_S == [-11.871, 0.819, 0.145, -1.345, 0.527, 0.011, 0.172, 0.445, 0.111, 0.293, -1.083, -0.285]
                                  and SIZES == {"all": (31275, 1035), "dev": (11490, 569), "ctl": (19785, 466)} and abs(BAR - 3.8415) < 1e-4)
    rz = np.random.default_rng(5)
    wz = rz.integers(0, 8, 4000)
    lz = np.round(np.exp(np.log(2.0) + 0.35 * rz.normal(0, 1, 4000) + 0.05 * wz), 1)
    lz[:3] = [0.1, 9.9, 60.0]                                                     # extremes, clipped at +-4
    rdz = np.exp(np.log(13) + 0.08 * rz.normal(0, 1, 4000))
    Vz = np.full((4000, e37.M), np.nan)
    Vz[:, e37.IDX["lym"]], Vz[:, e37.IDX["rdw"]] = lz, rdz
    Zz = e37.standardise(Vz, wz)[0]
    ok["scale is E37's standardise"] = (np.allclose(zlin(lz, wz), Zz[:, e37.IDX["lym"]], equal_nan=True, atol=1e-12)
                                        and np.allclose(zlin_rdw(rdz, wz), Zz[:, e37.IDX["rdw"]], equal_nan=True, atol=1e-12) and np.nanmax(np.abs(zlin(lz, wz))) == CLIP)
    say("  the verdict rules and the safeguards on hand-made numbers (the lines below are not results ; the [FAIL] lines are wanted):")
    ok["gate at its floor"] = line_gate("G1", "hand-made, exactly at the floor", 0.80) and not line_gate("G1", "hand-made, just under", 0.7999)
    mark = len(OUT)
    line_holm(st(0.5, 0.1, p1=0.001, b2=-0.2, p2=0.4), {"P1": True, "P2": False})
    line_holm(st(-0.5, 0.1, p1=0.4, b2=0.2, p2=0.001), {"P1": False, "P2": True})
    ok["Holm line"] = ("P1 rejected, P2 not rejected" in OUT[mark] and "P1 p = 0.0005" in OUT[mark] and "P2 p = 0.8" in OUT[mark]
                       and "P1 not rejected, P2 rejected" in OUT[mark + 1])
    w6 = np.repeat(np.arange(8), 10)
    l6 = np.tile([1.0, 3.8, 2.0, 2.1, 2.2, 1.5, 1.8, 2.5, 2.6, 3.0], 8)

    def k6(lym, wave, reg):
        return line_k6({"lym": lym, "wave": wave, "low": low_of(lym).astype(float), "high": high_of(lym).astype(float)}, reg)
    l6b, l6c = l6.copy(), l6.copy()
    l6b[70] = 2.0                                                                 # no lymphopenic person in wave 7
    l6c[33] = 2.03                                                                # off the 0.1 grid in wave 3
    ok["K6 bites"] = (k6(l6, w6, {"n": 80, "low": 8, "high": 8}) and not k6(l6, w6, {"n": 80, "low": 9, "high": 8})
                      and not k6(l6b, w6, {"n": 80, "low": 7, "high": 8}) and not k6(l6[:70], w6[:70], {"n": 70, "low": 7, "high": 7})
                      and not k6(l6c, w6, {"n": 80, "low": 8, "high": 8}))
    P7 = {"wave": np.array([0, 1, 2, 3, 4, 0, 1]), "e": np.array([1.0, 0, 0, 1, 0, 0, 0]), "other": np.array([0, 1.0, 1, 0, 1, 0, 1])}
    P7b = {**P7, "e": np.array([1.0, 1, 0, 1, 0, 0, 0])}
    P7c = {**P7, "e": np.array([2.0, 0, 0, 1, 0, 0, 0])}
    ok["K7 bites"] = line_k7(P7, 3) and not line_k7(P7, 2) and not line_k7(P7b, 3) and not line_k7(P7c, 3)
    g_hand = {"shared": {"P1 CONFIRMED": 0.9, "P2 CONFIRMED": 0.85, "SHARED": 0.82, "P1 REFUTED": 0.0, "P2 REFUTED": 0.0, "STRONGER": 0.0, "split": 0.5, "any CONFIRMED": 0.9, "mean a": 0.51},
              "specific": {"STRONGER": 0.81}, "null": {"P1 REFUTED": 0.7, "any CONFIRMED": 0.03}, "linear": {"P2 REFUTED": 0.6, "P2 CONFIRMED": 0.05}}
    ga = lines_gates(g_hand, (1000.0, 4000.0), N_PW, "hand-made")
    g_bad = {**g_hand, "specific": {"STRONGER": 0.79}, "shared": {**g_hand["shared"], "P1 CONFIRMED": 0.79, "P2 CONFIRMED": 0.5}}
    gb = lines_gates(g_bad, (1000.0, 4000.0), N_PW, "hand-made")
    ok["gates bite"] = ga == {"G1": True, "G2": True, "G3": True} and gb == {"G1": False, "G2": False, "G3": False}
    ok["K3 bites"] = line_k3(0.2, 0.03, 40.0) and not line_k3(-0.2, 0.03, 40.0) and not line_k3(0.05, 0.03, 3.0)
    flat = np.linspace(0, 5.0, 200)
    ok["K4 bites"] = (line_k4({"P1": 3, "P2": 3, "P3": 18}, flat) and not line_k4({"P1": 19, "P2": 0, "P3": 0}, flat)
                      and not line_k4({"P1": 0, "P2": 0, "P3": 0}, np.r_[flat[:180], np.full(20, 9.0)]))
    b5 = {"dev": (100, 50), "ctl": (200, 40)}
    ok["K5 bites"] = line_k5(b5, {"dev": (98, 48), "ctl": (195, 38)}) and not line_k5(b5, {"dev": (96, 50), "ctl": (200, 40)}) and not line_k5(b5, {"dev": (100, 50), "ctl": (200, 37)})
    mark = len(OUT)
    stop({"k": {"K1": True, "K5": False, "K6": False}})
    ok["stop line"] = OUT[mark:] == ["E42: UNINFORMATIVE (K5, K6 failed)"]
    ok["verdict line"] = (verdict("P1", "x", "CONFIRMED", True, "G1") == "CONFIRMED" and verdict("P1", "x", "CONFIRMED", False, "G1") == "UNINFORMATIVE"
                          and OUT[-1].endswith("G1 failed, the line is a read-out): UNINFORMATIVE"))
    code = guarded(lambda: (_ for _ in ()).throw(FileNotFoundError(2, "No such file", "/home/someone/secret/dir/DEMO.xpt")))
    ok["error path"] = code == 1 and "THE RUN STOPPED ON AN ERROR" in OUT[-1] and "/home" not in OUT[-1] and "secret" not in OUT[-1] and "DEMO.xpt" in OUT[-1] and guarded(lambda: None) == 0
    ok["clean"] = "/" + "home" not in clean(f"x {Path.home()}/a/b.txt y /mnt/q/r") and clean("no path here") == "no path here"
    ok["strict arguments"] = (parse(["--selftest"]) == ("selftest", None) and parse(["/some/dir"]) == ("run", "/some/dir") and parse([])[0] == "usage"
                              and parse(["--selftest", "x"])[0] == "usage" and parse(["--force", "x"])[0] == "usage" and parse(["x", "y"])[0] == "usage"
                              and parse(["--selftst"])[0] == "usage" and parse(["-v"])[0] == "usage" and "unknown option --force" in parse(["--force", "x"])[1])
    say("  one run only and the arguments, tried in a temporary folder (the refusals printed below are wanted):")
    with tempfile.TemporaryDirectory() as tmp:
        sim_dir, res_dir = Path(tmp) / "sim", Path(tmp) / "results"
        sim_dir.mkdir()
        res_dir.mkdir()
        first, again = claim(res_dir / LOG), claim(res_dir / LOG)
        text = (res_dir / LOG).read_text()
        kept_rerun = globals()["RERUN"]
        globals()["RERUN"] = True
        try:
            c3 = main([tmp], here=sim_dir)                                # the log exists: exit 3, nothing computed
            c2 = main(["--unknown"], here=sim_dir)
            c2b = main([tmp, "--selftest"], here=sim_dir)
        finally:
            globals()["RERUN"] = kept_rerun
        ok["one run only"] = first and not again and text.startswith(HEAD) and "THE RUN HAS STARTED" in text and c3 == 3 and (res_dir / LOG).read_text() == text and c2 == 2 and c2b == 2
    with tempfile.TemporaryDirectory() as tmp:                           # (audit) refusals that must not create the log
        sim_dir, res_dir = Path(tmp) / "sim", Path(tmp) / "results"
        sim_dir.mkdir()
        res_dir.mkdir()
        kept_rerun = globals()["RERUN"]
        try:
            globals()["RERUN"] = False
            n1 = main([tmp], here=sim_dir)                                # no zero-fix flag
            globals()["RERUN"] = True
            n2 = main([tmp], here=sim_dir)                                # a directory without the survey files
            n3 = main([""], here=sim_dir)                                 # an empty argument (an unset variable in quotes)
            n4 = main([str(Path(tmp) / "nowhere")], here=sim_dir)
        finally:
            globals()["RERUN"] = kept_rerun
        ok["refusals leave no log"] = (n1, n2, n3, n4) == (2, 2, 2, 2) and not (res_dir / LOG).exists() and len(pool_ready(tmp)) == 24
        ok["strict arguments"] = ok["strict arguments"] and parse([""])[0] == "usage" and parse([" "])[0] == "usage" and parse(["--selftest", "--selftest"])[0] == "usage"
    # ---- the loader of E37, which this test reuses, and the step that takes the two measures out of its panel
    ok["reader of E37"], ok["loader of E37"] = e37.check_reader()
    V = np.arange(3 * e37.M, dtype=float).reshape(3, e37.M)
    P37 = {"age": np.ones(3), "V": V, "wk": np.ones(3), "heavy": np.ones(3), "e": np.zeros(3)}
    Pf = from_e37(P37)
    ok["from the panel"] = (set(Pf) == {"age", "e", "lym", "rdw"} and np.array_equal(Pf["lym"], V[:, e37.IDX["lym"]]) and np.array_equal(Pf["rdw"], V[:, e37.IDX["rdw"]])
                            and [m[3] for m in e37.PANEL if m[0] == "lym"] == [("LBDLYMNO",)]
                            and [m[3] for m in e37.PANEL if m[0] == "rdw"] == [("LBXRDW",)])
    say(f"  the loader of E37 on made-up tables, and the count (LBDLYMNO) and red cell width (LBXRDW) taken out of its panel: "
        f"{'as expected' if ok['reader of E37'] and ok['loader of E37'] and ok['from the panel'] else 'NOT AS EXPECTED'}")

    # ---- record every call that sets the exposure against an outcome outside the power worlds and the null loops
    events, depth = [], [0]
    real_fit, real_pw, real_nl = fit, power_on_design, null_loops

    def inside(fn, tag):
        def inner(*a, **k):
            depth[0] += 1
            try:
                return fn(*a, **k)
            finally:
                depth[0] -= 1
                events.append((tag,))
        return inner

    def seen(*a, **k):
        if not depth[0]:
            extra = a[3] if len(a) > 3 else k.get("extra", [])
            events.append(("fit", a[2], tuple(extra), a[4] if len(a) > 4 else k.get("outcome", "e")))
        return real_fit(*a, **k)

    n_small = {"shared": 40, "specific": 30, "null": 30, "linear": 20}
    # ---- world A: the real sizes, Warny's ratio on cancer and on other deaths (the shared world): the whole analysis
    kwA = dict(b_low=np.log(WARNY_HR), o_low=np.log(OTHER_HR))
    PA = world(rng, calibrate_world(rng, **kwA), **kwA)
    kinds_before = set(KINDS)
    KINDS.clear()
    say("  WORLD A — simulated people of the real sizes ; lymphopenia at Warny's 1.67 on cancer death and 1.63 on other deaths ; red cell width +0.15 ; the whole analysis:")
    mark = len(OUT)
    fit = seen
    power_on_design, null_loops = inside(real_pw, "power"), inside(real_nl, "null")
    real_perm, perms = e37.permuted, []

    def perm_seen(r, s):
        o = real_perm(r, s)
        perms.append((s, o))
        return o
    e37.permuted = perm_seen
    try:
        A = analyse(PA, rng, True, None, reg=reg_of(PA), n_null=40, n_pw=n_small, source="computed now on the simulated design of world A", other_dev=odev(PA))
    finally:
        fit, power_on_design, null_loops = real_fit, real_pw, real_nl
        e37.permuted = real_perm
    new, evA = OUT[mark:], list(events)
    ok["A verdicts"] = (A["P1"] == ("CONFIRMED" if A["gates"]["G1"] else "UNINFORMATIVE") and A["P2"] == ("CONFIRMED" if A["gates"]["G2"] else "UNINFORMATIVE")
                        and A["P3"] == ({e27.STRONGER: "CONFIRMED", e27.SHARED: "REFUTED"}.get(A["label"], "UNINFORMATIVE") if A["gates"]["G3"] else "UNINFORMATIVE")
                        and all(A["k"].values())
                        and all(sum(s.startswith(f"{t} (") for s in new) == 1 for t in ("P1", "P2", "P3")))
    ok["A recovered"] = abs(A["stats"]["b1"] - np.log(WARNY_HR)) < 0.30 and A["stats"]["n"] == reg_of(PA)["n"]
    ok["A order"] = (evA.index(("power",)) < evA.index(("null",)) and all(x[0] in ("power", "null") for x in evA[:2])
                     and [x for x in evA if x[0] == "fit"][0] == ("fit", "all", ("zr",), "e")
                     and not any(x[0] == "fit" and ("low" in x[2] or "z" in x[2]) for x in evA[:evA.index(("null",))]))
    ok["A every line"] = ALL_KINDS - {"stop", "error", "K1", "dropped", "head"} <= KINDS
    KINDS.update(kinds_before)
    # the power function reads no real outcome: the same numbers with the outcome columns removed, or scrambled
    PAp = prepare({k: v[~np.isnan(PA["lym"])] for k, v in PA.items()})
    tiny = {"shared": 3, "specific": 2, "null": 2, "linear": 2}
    p_a = real_pw(PAp, np.random.default_rng(1), tiny)
    p_b = real_pw({k: v for k, v in PAp.items() if k not in ("e", "other")}, np.random.default_rng(1), tiny)
    Ps = dict(PAp)
    Ps["e"], Ps["other"] = 1 - PAp["e"], np.zeros(len(PAp["e"]))
    p_c = real_pw(Ps, np.random.default_rng(1), tiny)
    ok["power reads no outcome"] = p_a == p_b == p_c
    # simulated outcomes: the numbers of deaths of the logs, the follow-up never longer than the real one
    T0 = table({**PAp, "e": np.zeros(len(PAp["e"]))})
    h0 = base_hazard(T0)
    sc = scenarios(PAp)
    lev = calibrate(PAp, T0, h0, rng, *sc["null"])
    Q = draw(PAp, T0, h0, lev, rng, *sc["null"])
    tc, to = targets(len(PAp["e"]))
    ok["simulated outcomes"] = (abs(Q["e"].sum() / tc - 1) < 0.12 and abs(Q["other"].sum() / to - 1) < 0.08 and np.all(Q["follow"] <= PAp["follow"] + 1e-12)
                                and np.all(Q["follow"] > 0) and not np.any((Q["e"] == 1) & (Q["other"] == 1)))
    gA = gates(A["power"])                                               # the flags follow the shares ; the power is real ; the null worlds stay quiet
    ok["A gates"] = (all(A["gates"][k] == (gA[k] >= GATE_POWER) for k in gA) and A["power"]["shared"]["P1 CONFIRMED"] >= 0.7
                     and A["power"]["shared"]["P2 CONFIRMED"] >= 0.6 and A["power"]["null"]["any CONFIRMED"] <= 0.10)
    # the likelihood is that of cellmodel/dual.py
    PAf = prepare({k: v[~np.isnan(PA["lym"])] for k, v in PA.items()})
    TA = table(PAf)
    X, y, off, _ = design(PAf, TA, "all", ["low", "high"], "e")
    bd, lld = dual.poisson_fit(X, y, off)
    r = fit(PAf, TA, "all", ["low", "high"])
    ok["same likelihood as dual.py"] = float(np.max(np.abs(bd - r["b"]))) < 1e-6 and abs(lld - r["ll"]) < 1e-6
    # each clause reads the right people and deaths
    lateA = fit(PAf, TA, "late", ["low"])
    devA = PAf["wave"] < FIRST_LATE
    # (audit) the nested models: every likelihood ratio and coefficient that the rules read, against fits made apart with cellmodel/dual.py
    ind = {}
    for key, cols, outc in (("S", [], "e"), ("A", ["high"], "e"), ("B", ["low", "high"], "e"), ("C", ["z", "high"], "e"), ("D", ["z", "low", "high"], "e"),
                            ("E", ["z"], "e"), ("O", ["low", "high"], "other")):
        Xk, yk, ok_off, _ = design(PAf, TA, "all", cols, outc)
        ind[key] = dual.poisson_fit(Xk, yk, ok_off)
    sA = stats_of(models(PAf, TA))
    vq, _ = quiet(PAf, TA)
    L2 = lambda a, b: 2 * (ind[a][1] - ind[b][1])                                 # noqa: E731
    want = {"lr1": L2("B", "A"), "b1": ind["B"][0][-2], "bh": ind["B"][0][-1], "lr2": L2("D", "C"), "b2": ind["D"][0][-2], "bz": ind["D"][0][-3],
            "lrz": L2("D", "B"), "blin": ind["E"][0][-1], "lrlin": L2("E", "S")}
    ok["nested models"] = all(abs(sA[k] - v) < 1e-5 for k, v in want.items()) and abs(vq["R"]["bo"] - ind["O"][0][-2]) < 1e-5 and abs(vq["R"]["bc"] - want["b1"]) < 1e-5
    # (audit) the printed lines of world A read the right people and deaths ; the verdicts read the same numbers ; the power worlds are those registered
    nA, eA, oA = len(PAf["e"]), int(PAf["e"].sum()), int(PAf["other"].sum())
    dvA = PAf["wave"] < FIRST_LATE
    elA = int(np.sum((PAf["e"] == 1) & (PAf["follow"] > DELAY)))
    one_line = lambda pre: [s_ for s_ in new if s_.startswith(pre)]                # noqa: E731
    ok["A lines"] = (len(one_line("    P1 line")) == 1 and f"{nA} adults, {eA} cancer deaths" in one_line("    P1 line")[0]
                     and f"on any other death ({oA} deaths)" in one_line("    P3 line")[0]
                     and f"any cause, all waves ({eA + oA} deaths)" in one_line("    lymphopenia on death from any cause")[0]
                     and f"1999-2004 alone: {int(dvA.sum())} adults, {int(PAf['e'][dvA].sum())} cancer deaths" in one_line("    lymphopenia, 1999-2004")[0]
                     and f"2005-2014 alone: {int((~dvA).sum())} adults, {int(PAf['e'][~dvA].sum())} cancer deaths" in one_line("    lymphopenia, 2005-2014")[0]
                     and f"{elA} cancer deaths" in one_line("    lymphopenia, all waves, first five years")[0]
                     and A["label"] == vq["label"] and all(abs(A["stats"][k] - sA[k]) < 1e-9 for k in ("b1", "se1", "lr1", "b2", "lr2", "bz", "lrz"))
                     and A["power"]["specific"]["STRONGER"] >= 0.3 and A["power"]["shared"]["SHARED"] >= 0.25 and A["power"]["linear"]["P2 REFUTED"] >= 0.5
                     and A["power"]["null"]["P1 REFUTED"] >= 0.3 and A["power"]["shared"]["split"] > 0)
    pA = TA["p"]
    Xa = design(PAf, TA, "all", ["low"], "e")[0]
    Xl, _, _, pl = design(PAf, TA, "late", ["low"], "e")
    Xd, _, _, pd_ = design(PAf, TA, "dev", ["low"], "e")
    nonentry = [j for j in BASE if j not in ENTRY]
    ok["design columns"] = (Xa.shape[1] == len(BASE) + 2 and np.array_equal(Xa[:, :len(BASE)], TA["X"][:, BASE]) and np.array_equal(Xa[:, len(BASE)], (PAf["wave"][pA] >= 3).astype(float))
                            and np.array_equal(Xa[:, -1], PAf["low"][pA]) and Xl.shape[1] == len(nonentry) + 2 and len(Xl) == int(np.sum(TA["a"] >= DELAY - 1e-9))
                            and np.array_equal(Xl[:, len(nonentry)], (PAf["wave"][pl] >= 3).astype(float)) and Xd.shape[1] == len(BASE) + 1
                            and np.all(PAf["wave"][pd_] < 3) and len(Xd) == int(np.sum(PAf["wave"][pA] < 3)))
    stA = e37.strata_of(prepare({k: v[~np.isnan(PA["lym"])] for k, v in PA.items()}))
    cA, lrA = A["null"]
    ok["null loops wired"] = (len(perms) == 40 and all(np.array_equal(s_, stA) for s_, _ in perms) and len(np.unique(stA)) > 100
                              and all(np.array_equal(stA[o_], stA) and not np.array_equal(o_, np.arange(len(o_))) and np.array_equal(np.sort(o_), np.arange(len(o_))) for _, o_ in perms)
                              and len(lrA) == 40 and float(np.std(lrA)) > 0 and 0.2 < float(np.mean(lrA)) < 3.0 and float(np.max(lrA)) > 1.5)
    Q0 = permute_outcomes(PAf, perms[0][1])
    ok["null loop replayed"] = abs(quiet(Q0, table(Q0))[1]["lr1"] - lrA[0]) < 1e-9
    ok["clauses"] = (fit(PAf, TA, "dev", ["low"])["deaths"] == int(PAf["e"][devA].sum()) and fit(PAf, TA, "ctl", ["low"])["deaths"] == int(PAf["e"][~devA].sum())
                     and lateA["deaths"] == int(np.sum((PAf["e"] == 1) & (PAf["follow"] > DELAY))) and r["deaths"] == int(PAf["e"].sum())
                     and fit(PAf, TA, "all", ["low"], "other")["deaths"] == int(PAf["other"].sum()))

    # ---- more worlds of the real sizes, the quiet rules (positive and negative controls of every verdict)
    say("  WORLDS OF THE REAL SIZES, the registered rules without printing:")

    def worlds(kw, n):
        level = calibrate_world(rng, **kw)
        out = []
        for _ in range(n):
            P = world(rng, level, **kw)
            P = prepare({k: v[~np.isnan(P["lym"])] for k, v in P.items()})
            out.append(quiet(P, table(P)))
        return out

    nW = 12
    wS = worlds(dict(b_low=np.log(WARNY_HR)), nW)                                                # specific
    ok["no bias"] = abs(np.mean([s["b1"] for _, s in wS]) - np.log(WARNY_HR)) < 0.10
    wN = worlds({}, nW)                                                                           # nothing
    wL = worlds(dict(b_lin=-0.40), nW)                                                            # a straight line only
    wE = worlds(dict(early=1.2), 6)                                                               # a hidden tumour: first five years only
    fr = lambda ws, f: sum(f(v, s) for v, s in ws) / len(ws)                                      # noqa: E731
    shares = {"specific: P3 CONFIRMED": fr(wS, lambda v, s: v["P3"] == "CONFIRMED"), "specific: P1 CONFIRMED": fr(wS, lambda v, s: v["P1"] == "CONFIRMED"),
              "nothing: any CONFIRMED": fr(wN, lambda v, s: any(v[k] == "CONFIRMED" for k in ("P1", "P2", "P3"))), "nothing: P1 REFUTED": fr(wN, lambda v, s: v["P1"] == "REFUTED"),
              "straight line: P2 REFUTED": fr(wL, lambda v, s: v["P2"] == "REFUTED"), "straight line: P2 CONFIRMED": fr(wL, lambda v, s: v["P2"] == "CONFIRMED")}
    say("    " + " ; ".join(f"{k} {v:.2f}" for k, v in shares.items()) + f" ({nW} worlds each)")
    ok["specific worlds"] = shares["specific: P3 CONFIRMED"] >= 0.25 and shares["specific: P1 CONFIRMED"] >= 0.6
    ok["nothing worlds"] = shares["nothing: any CONFIRMED"] <= 1 / nW and shares["nothing: P1 REFUTED"] >= 0.5
    ok["straight-line worlds"] = shares["straight line: P2 REFUTED"] >= 0.6 and shares["straight line: P2 CONFIRMED"] <= 1 / nW
    # the hidden tumour: the late read-out must lose what the first five years carry
    PE = world(rng, calibrate_world(rng, early=1.2), early=1.2)
    PE = prepare({k: v[~np.isnan(PE["lym"])] for k, v in PE.items()})
    TE = table(PE)
    bE, _ = coef(fit(PE, TE, "all", ["low", "high"]), "low")
    bEl, _ = coef(fit(PE, TE, "late", ["low", "high"]), "low")
    say(f"    a hidden tumour (+1.20 under 1.1 in the first five years only): all intervals {bE:+.3f}, first five years left out {bEl:+.3f}")
    ok["hidden tumour read-out"] = bE > 0.3 and abs(bEl) < 0.3

    # ---- small worlds: the stop paths and the gates (power and null loops made by hand)
    small = dict(n_dev=3000, n_ctl=4000)
    high_lvl = {"dev": -5.0, "ctl": -5.0, "other": -4.0}
    fixed = lambda g1, g2, s3, t3: (lambda P, rng, n=None: ({"shared": {"P1 CONFIRMED": g1, "P2 CONFIRMED": g2, "SHARED": s3, "P1 REFUTED": 0.0, "P2 REFUTED": 0.0,   # noqa: E731
                                                                         "STRONGER": 0.0, "split": 0.0, "any CONFIRMED": g1, "mean a": 0.5},
                                                              "specific": {"STRONGER": t3}, "null": {"P1 REFUTED": 0.5, "any CONFIRMED": 0.0},
                                                              "linear": {"P2 REFUTED": 0.5, "P2 CONFIRMED": 0.0}}, (100.0, 400.0)))
    quiet_null = lambda P, T, rng, n: ({"P1": 0, "P2": 0, "P3": 0}, np.full(200, 1.0))           # noqa: E731
    PB = world(rng, high_lvl, b_low=1.0, o_low=0.2, rdw_c=0.4, **small)

    def run(P, **kw):
        mark = len(OUT)
        del events[:]
        r = analyse(P, rng, kw.pop("k1", True), kw.pop("ref", None), reg=kw.pop("reg", reg_of(P)), n_null=6, n_pw=tiny, source="made by hand",
                    other_dev=kw.pop("other_dev", odev(P)))
        return r, OUT[mark:]

    def stopped(r, lines, which):
        return (r["P1"] is None and r["P2"] is None and r["P3"] is None and not [s for s in lines if s.startswith(("P1 (", "P2 (", "P3 ("))]
                and lines[-1].startswith("E42: UNINFORMATIVE") and which in lines[-1])

    fit = seen
    try:
        say("  WORLD B — a small world, gates failed by hand: every verdict must read UNINFORMATIVE, the lines are read-outs")
        power_on_design, null_loops = fixed(0.5, 0.5, 0.5, 0.5), quiet_null
        rB, lines = run(PB)
        ok["failed gates"] = (rB["P1"] == rB["P2"] == rB["P3"] == "UNINFORMATIVE" and sum("a read-out (G" in s for s in lines) == 3
                              and sum(s.endswith("failed, the line is a read-out): UNINFORMATIVE") for s in lines) == 3)
        power_on_design = fixed(0.9, 0.9, 0.9, 0.9)
        rB2, lines = run(PB)
        ok["passed gates"] = rB2["P1"] == "CONFIRMED" and not any("a read-out (G" in s for s in lines)
        power_on_design = fixed(0.9, 0.5, 0.5, 0.9)                     # (audit) G1 passes, G2 and G3 fail: each verdict reads its own gate
        rB3, lines3 = run(PB)
        power_on_design = fixed(0.5, 0.9, 0.9, 0.9)                     # G1 alone fails
        rB4, lines4 = run(PB)
        has = lambda ls, pre, txt: any(s.startswith(pre) and txt in s for s in ls)        # noqa: E731
        ok["each verdict its own gate"] = (rB3["P1"] == rB2["P1"] and rB3["P2"] == rB3["P3"] == "UNINFORMATIVE" and sum("a read-out (G" in s for s in lines3) == 2
                                           and has(lines3, "    P2 line", "(G2 failed)") and has(lines3, "    P3 line", "(G3 failed)") and has(lines3, "P2 (", "G2 failed")
                                           and has(lines3, "P3 (", "G3 failed") and not any("G1 failed" in s for s in lines3)
                                           and rB4["P1"] == "UNINFORMATIVE" and rB4["P2"] == rB2["P2"] and rB4["P3"] == rB2["P3"] and sum("a read-out (G" in s for s in lines4) == 1
                                           and has(lines4, "    P1 line", "(G1 failed)") and has(lines4, "P1 (", "G1 failed"))
        say("  STOP PATHS (each must end without a verdict line ; the [FAIL] lines are wanted)")
        null_loops = lambda P, T, rng, n: ({"P1": 40, "P2": 0, "P3": 0}, np.full(200, 1.0))       # noqa: E731
        r, lines = run(PB)
        ok["K4 stops"] = stopped(r, lines, "K4") and not [x for x in events if x[0] == "fit"]
        null_loops = quiet_null
        r, lines = run(PB, k1=False)
        ok["K1 stops"] = stopped(r, lines, "K1") and len(lines) == 1
        r, lines = run(PB, ref=np.array(E26_S))
        ok["K2 stops"] = stopped(r, lines, "K2") and "power" not in r and not events
        Pm = dict(PB)
        Pm["lym"] = PB["lym"].copy()
        Pm["lym"][rng.random(len(PB["e"])) < 0.10] = np.nan
        r, lines = run(Pm, reg=reg_of(Pm))
        ok["K5 stops"] = stopped(r, lines, "K5") and "power" not in r and not events
        r, lines = run(PB, other_dev=odev(PB) + 1)
        ok["K7 stops (count)"] = stopped(r, lines, "K7") and "power" not in r and not events
        Pm = dict(PB)
        Pm["other"] = PB["other"].copy()
        Pm["other"][np.flatnonzero(PB["e"] == 1)[0]] = 1.0                 # one person with both deaths
        r, lines = run(Pm, other_dev=odev(Pm))                          # the count itself agrees: only the double death is wrong
        ok["K7 stops (both deaths)"] = stopped(r, lines, "K7") and "power" not in r and not events
        r, lines = run(PB, reg={**reg_of(PB), "low": reg_of(PB)["low"] + 1})
        ok["K6 stops (registered count)"] = stopped(r, lines, "K6") and "power" not in r and not events
        Pm = dict(PB)
        Pm["lym"] = PB["lym"] + np.where(PB["wave"] == 4, 0.03, 0.0)
        r, lines = run(Pm, reg=reg_of(Pm))
        ok["K6 stops (grid)"] = stopped(r, lines, "K6") and not events
        PN = world(rng, high_lvl, rdw_c=0.0, **small)
        r, lines = run(PN)
        ok["K3 stops"] = stopped(r, lines, "K3") and [x for x in events if x[0] == "fit"] == [("fit", "all", ("zr",), "e"), ("fit", "all", (), "e")]
    finally:
        fit, power_on_design, null_loops = real_fit, real_pw, real_nl
    # the main path, the error path and the log, with a loader made by hand (no file is opened)
    with tempfile.TemporaryDirectory() as tmp:
        sim_dir, res_dir = Path(tmp) / "sim", Path(tmp) / "results"
        sim_dir.mkdir()
        res_dir.mkdir()
        from pooled_risk_factors import WAVES
        for w in WAVES:                                                   # empty files with the names that the pool check looks for
            for nm in (f"DEMO{w[1]}.xpt", f"{w[3]}.xpt", f"NHANES_{w[7]}_MORT_2019_PUBLIC.dat"):
                (Path(tmp) / nm).write_text("")
        real_load, kept_rerun = globals()["load"], globals()["RERUN"]
        globals()["load"] = lambda d: (_ for _ in ()).throw(FileNotFoundError(2, "No such file", str(Path.home() / "x" / "DEMO_D.xpt")))
        globals()["RERUN"] = True
        saved = list(OUT)
        del OUT[:]                                                        # the real run starts with an empty log
        try:
            code = main([tmp], here=sim_dir)
        finally:
            globals()["load"], globals()["RERUN"] = real_load, kept_rerun
            run_lines = list(OUT)
            OUT[:] = saved + run_lines
        logged = (res_dir / LOG).read_text()
        ok["error path logged"] = (code == 1 and logged.startswith(HEAD) and "THE RUN STOPPED ON AN ERROR" in logged and str(Path.home()) not in logged
                                   and "/home/" not in logged and "DEMO_D.xpt" in logged and "P1 (" not in logged and logged.count("\n") == 2)
    with tempfile.TemporaryDirectory() as tmp:                           # (audit) main hands the analysis the registered seed, reference and K1
        sim_dir, res_dir = Path(tmp) / "sim", Path(tmp) / "results"
        sim_dir.mkdir()
        res_dir.mkdir()
        from pooled_risk_factors import WAVES
        for w in WAVES:
            for nm in (f"DEMO{w[1]}.xpt", f"{w[3]}.xpt", f"NHANES_{w[7]}_MORT_2019_PUBLIC.dat"):
                (Path(tmp) / nm).write_text("")
        got = {}
        real_load, real_an, kept_rerun = globals()["load"], globals()["analyse"], globals()["RERUN"]
        globals()["load"] = lambda d: (dict(PB), 0.088, 0.937, 0)

        def an_seen(P, r, k1, ref_s, **kw):
            got.update(state=r.bit_generator.state, k1=k1, ref=list(ref_s), kw=kw, n=len(P["e"]))
        globals()["analyse"], globals()["RERUN"] = an_seen, False
        saved = list(OUT)
        del OUT[:]                                                        # the real run starts with an empty log
        try:
            code_nf = main([tmp], here=sim_dir)                           # the survey files are there but the zero-fix flag is not: refused, no log
            no_log = not (res_dir / LOG).exists() and not got
            globals()["RERUN"] = True
            code_w = main([tmp], here=sim_dir)
        finally:
            globals()["load"], globals()["analyse"], globals()["RERUN"] = real_load, real_an, kept_rerun
            run_lines = list(OUT)
            OUT[:] = saved + run_lines
        logw = (res_dir / LOG).read_text()
        ok["main wiring"] = (code_nf == 2 and no_log and code_w == 0 and got.get("state") == np.random.default_rng(SEED).bit_generator.state and got.get("ref") == E26_S and got.get("k1") is False
                             and not got.get("kw") and got.get("n") == len(PB["e"]) and logw.startswith(HEAD) and "K1 zero-fix flag set" in logw and "THE RUN HAS STARTED" not in logw)
    ok["K1 bites"] = (e37.line_k1(True, SIZES, 0.0881, 0.9371) and not e37.line_k1(False, SIZES, 0.088, 0.937)
                      and not e37.line_k1(True, {**SIZES, "all": (31275, 1034)}, 0.088, 0.937))
    KINDS.add("K1")
    ok["every kind printed"] = ALL_KINDS <= KINDS
    say(f"  processor time of the self-test: {(time.process_time() - clock) / 60:.1f} minutes")
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", ok)
    return 0 if all(ok.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
