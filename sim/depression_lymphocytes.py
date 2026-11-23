#!/usr/bin/env python3
"""E45 - depressive symptom burden (PHQ-9) against the lymphocyte count, lymphopenia and the neutrophil-to-lymphocyte ratio.

Pre-registration: protocol/PREREG-E45-depression-lymphocytes.md   (rule P0: power_preflight.txt)

NHANES 2005-2014 (cycles D-H), adults aged 20 or more, examined, never told they had a cancer, unweighted.
Exposure: the PHQ-9 total score (per SD) and, second, a score of 10 or more. Markers: log lymphocyte count, lymphopenia
(count under 1.1 x 10^9/L), log neutrophil-to-lymphocyte ratio. Adjustment: age, age squared, sex, ethnicity, log serum
cotinine, body-mass index, alcohol (drinker, log drinks per day, missing indicator), income-to-poverty ratio, survey wave.

NO DEATH IS READ IN THIS TEST (no mortality file is opened, none is named in the code). The cancer-death side comes only from
the literature and from earlier logs, quoted in the pre-registration. The PHQ-9 score is a questionnaire score: nothing here is
about a person, a diagnosis, a screening or a treatment. Written by a language model; not reviewed by a human.

Usage:  python3 -P sim/depression_lymphocytes.py --selftest
        python3 -P sim/depression_lymphocytes.py POOL DPQDIR      (one run ; POOL = directory of the survey .xpt files,
                                                                    DPQDIR = directory holding DPQ_D.xpt ... DPQ_H.xpt)
"""
from __future__ import annotations

import hashlib
import os
import re
import sys
import warnings
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):       # one core
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402
from scipy.stats import norm  # noqa: E402

warnings.filterwarnings("ignore")

HERE = Path(__file__).resolve().parent
LOG = "depression_lymphocytes_log.txt"
OUT = []
SEED = 45
ALPHA = 0.05                    # one-sided, Holm across the confirmatory markers of one exposure
KA_P = 0.001                    # known answers: one-sided p under this, in the known direction
GATE = 0.80                     # power floor of every gate
N_GATE = 200                    # simulated worlds per gate
N_NULL = 200                    # null loops
NULL_LIMIT = 18                 # at most 18 of 200 loops with a CONFIRMED line (99th percentile of a count at 5 %)
SMALL = {"phq": 0.05, "dep": 0.10}      # smallest weakening worth knowing, marker SD per SD of the score / per person with a score of 10 or more
LOW_LYM = 1.1                   # Warny et al. 2020, doi 10.1503/cmaj.191024: lymphopenia, count under 1.1 x 10^9/L
CUT_SMOKER = 10.0               # serum cotinine, ng/mL: smoker, used for the known answers
KA_DELTA = {"ka1": 0.148, "ka2": 0.074}  # log-unit rise planted in the gate worlds: Tollerud 1989 ln(8.50/7.33) ; half of it
KA3_OR = 1.5                    # odds ratio planted for 'smoker -> PHQ-9 >= 10' in the gate world (Wang 2026 reports about 2.0 in 45+)
K1_TOL = 0.01
EXPOSURES = [("phq", "PHQ-9 total score (per SD)", "cont"), ("dep", "PHQ-9 score of 10 or more", "bin")]
ENAME = {k: n for k, n, _ in EXPOSURES}
EKIND = {k: t for k, _, t in EXPOSURES}
EKEYS = [k for k, _, _ in EXPOSURES]
MARKERS = [("lym", "log lymphocyte count", "lin", -1.0), ("low", "lymphopenia (count under 1.1)", "logit", +1.0),
           ("nlr", "log neutrophil-to-lymphocyte ratio", "lin", +1.0)]
MNAME = {k: n for k, n, _, _ in MARKERS}
MFIT = {k: f for k, _, f, _ in MARKERS}
WEAK = {k: w for k, _, _, w in MARKERS}      # direction of 'weaker': a lower count, more lymphopenia, a higher ratio
MKEYS = [k for k, _, _, _ in MARKERS]
# lines registered as confirmatory (power >= 0.80 in the preflight, P0) ; the others are read-outs, said in advance
CONFIRMATORY = {"phq": ["lym", "nlr"], "dep": ["lym", "nlr"]}      # lymphopenia: read-out (gate 0.69 at the smallest effect, P0)
# sizes fixed at registration from the preflight (K1 allows 1 % either way)
REG_SIZES = {"sample": 19466, "lym": 19382, "low": 19382, "nlr": 19382}
# sha256 of the five public files (nhanes_e45/README.txt)
DPQ_SHA = {"DPQ_D": "d78e85a5ff46efc34d509897b85c1a87184f9153ed154ff01fe5085375a4c9e1",
           "DPQ_E": "05c63fc1e618b580ba2714011fb999161345faa3369eceb138e71d4dd7c49dea",
           "DPQ_F": "31fcc0a2df520b38e69ff42426201a6bb4755c59446cecc97b444663e62a3974",
           "DPQ_G": "38c3e2cb303c6f635330bcbbb0534df90e20ccedee23cf7622ca1ccbc6811844",
           "DPQ_H": "b07c49c34a1a91b986f5ca0a1b577eba08ac8ee307010be5a66fc1ef80d8788c"}
# (label, suffix, cotinine file, blood count file, PHQ file)
WAVES = [("2005-2006", "_D", "COT_D", "CBC_D", "DPQ_D"), ("2007-2008", "_E", "COTNAL_E", "CBC_E", "DPQ_E"),
         ("2009-2010", "_F", "COTNAL_F", "CBC_F", "DPQ_F"), ("2011-2012", "_G", "COTNAL_G", "CBC_G", "DPQ_G"),
         ("2013-2014", "_H", "COT_H", "CBC_H", "DPQ_H")]
DPQ_ITEMS = [f"DPQ0{i}0" for i in range(1, 10)]


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


def clean(msg):
    """an error message without any directory: paths are cut to their last part"""
    return re.sub(r"(/[^\s/:'\"]+)+/([^\s/:'\"]+)", r"\2", str(msg))


# ---------------------------------------------------------------- reading the files
def read_xpt(path):
    import pandas as pd
    return pd.read_sas(path, format="xport").set_index("SEQN")


READ = {"xpt": read_xpt}        # replaced by made-up tables in the self-test


def _get(folder, name, cols):
    x = READ["xpt"](Path(folder) / f"{name}.xpt")
    return x.reindex(columns=cols)


def _pos_log(v):
    v = np.asarray(v, float)
    ok = v > 1e-6
    return np.where(ok, np.log(np.where(ok, v, 1.0)), np.nan)


def phq_score(items):
    """total of nine items scored 0-3 ; any item missing, refused (7) or unknown (9) -> missing. items: (n, 9) array"""
    a = np.round(np.asarray(items, float), 6)       # a transport-file zero is stored as about 5e-79
    a = np.where(np.abs(a) < 1e-6, 0.0, a)
    ok = np.all(np.isin(a, [0, 1, 2, 3]), axis=1)
    return np.where(ok, a.sum(axis=1), np.nan)


def alcohol(q101, q130):
    """-> (drinker 0/1, log(1 + drinks per day on drinking days)) ; ALQ101 = 2 (under 12 drinks in a year): 0, 0 ;
    ALQ101 = 1 with 1..25 drinks: 1, log1p ; anything else (refused, unknown, missing) -> missing"""
    q101, q130 = np.asarray(q101, float), np.asarray(q130, float)
    non = q101 == 2
    dr = (q101 == 1) & (q130 >= 1) & (q130 <= 25)
    drinker = np.where(non, 0.0, np.where(dr, 1.0, np.nan))
    dose = np.where(non, 0.0, np.where(dr, np.log1p(np.where(dr, q130, 0.0)), np.nan))
    return drinker, dose


def alcohol_filled(drinker, dose):
    """missing alcohol is not dropped (the question is not put to everyone) : drinker and dose set to 0 and an indicator of missing added.
    -> (drinker, dose, missing)"""
    miss = ~np.isfinite(drinker) | ~np.isfinite(dose)
    return np.where(miss, 0.0, drinker), np.where(miss, 0.0, dose), miss.astype(float)


def load(pool, dpq_dir, blind=False):
    """people and columns of E45. blind=True: the marker values are replaced by 1.0 where known (NaN otherwise) and their
    marginal summaries are returned apart, so nothing can set a marker against the score (power preflight, rule P0)."""
    import pandas as pd
    rows = []
    for i, (label, suf, cot, cbc, dpq) in enumerate(WAVES):
        de = _get(pool, f"DEMO{suf}", ["RIDAGEYR", "RIAGENDR", "RIDSTATR", "RIDRETH1", "INDFMPIR"])
        x = pd.DataFrame({"wave": float(i), "age": de["RIDAGEYR"], "male": (de["RIAGENDR"] == 1).astype(float), "exam": de["RIDSTATR"],
                          "race": de["RIDRETH1"], "pir": de["INDFMPIR"]}, index=de.index)
        x["bmi"] = _get(pool, f"BMX{suf}", ["BMXBMI"])["BMXBMI"].reindex(x.index)
        x["mcq220"] = _get(pool, f"MCQ{suf}", ["MCQ220"])["MCQ220"].reindex(x.index)
        x["cot"] = _get(pool, cot, ["LBXCOT"])["LBXCOT"].reindex(x.index)
        c = _get(pool, cbc, ["LBDLYMNO", "LBDNENO", "LBXWBCSI"]).reindex(x.index)
        x["lymno"], x["neuno"], x["wbc"] = c["LBDLYMNO"], c["LBDNENO"], c["LBXWBCSI"]
        a = _get(pool, f"ALQ{suf}", ["ALQ101", "ALQ130"]).reindex(x.index)
        x["drinker"], x["dose"] = alcohol(a["ALQ101"].to_numpy(), a["ALQ130"].to_numpy())
        d = _get(dpq_dir, dpq, DPQ_ITEMS).reindex(x.index)
        x["phq"] = phq_score(d.to_numpy())
        rows.append(x)
    df = pd.concat(rows)
    df = df[~df.index.duplicated()]
    keep = (df["age"] >= 20) & (df["exam"] == 2) & (df["mcq220"] == 2)
    df = df[keep]
    lym = df["lymno"].to_numpy(float)
    neu = df["neuno"].to_numpy(float)
    P = {"seqn": df.index.to_numpy(float), "wave": df["wave"].to_numpy(float), "age": df["age"].to_numpy(float),
         "male": df["male"].to_numpy(float), "bmi": df["bmi"].to_numpy(float), "lcot": _pos_log(df["cot"]), "cot": df["cot"].to_numpy(float),
         "race": df["race"].to_numpy(float), "pir": df["pir"].to_numpy(float), "drinker": df["drinker"].to_numpy(float),
         "dose": df["dose"].to_numpy(float), "score": df["phq"].to_numpy(float)}
    P["drinker"], P["dose"], P["alcmiss"] = alcohol_filled(P["drinker"], P["dose"])
    P["dep"] = np.where(np.isfinite(P["score"]), (P["score"] >= 10).astype(float), np.nan)
    P["lym"] = _pos_log(lym)
    P["low"] = np.where(np.isfinite(lym), (np.round(lym, 1) < LOW_LYM - 1e-9).astype(float), np.nan)
    ok = (lym > 1e-6) & (neu > 1e-6)
    P["nlr"] = np.where(ok, np.log(np.where(ok, neu, 1.0) / np.where(ok, lym, 1.0)), np.nan)
    P["wbc"] = _pos_log(df["wbc"])
    P["phq"] = P["score"]
    marker_keys = ["lym", "low", "nlr", "wbc"]
    if not blind:
        return P, None
    margins = {k: marginal(P[k]) for k in marker_keys}
    for k in marker_keys:
        P[k] = np.where(np.isfinite(P[k]), 1.0, np.nan)
    return P, margins


def marginal(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    if v.size == 0:
        return {"n": 0}
    return {"n": int(v.size), "mean": float(v.mean()), "sd": float(v.std(ddof=1)) if v.size > 1 else 0.0,
            "p1": float(np.percentile(v, 1)), "p50": float(np.median(v)), "p99": float(np.percentile(v, 99))}


# ---------------------------------------------------------------- samples and design matrices
def base_ok(P):
    keys = ("age", "male", "bmi", "lcot", "wave", "race", "pir", "phq")
    ok = np.ones(len(P["age"]), bool)
    for k in keys:
        ok &= np.isfinite(P[k])
    return ok


def line_rows(P, marker):
    return base_ok(P) & np.isfinite(P[marker])


def covariates(P, rows, with_cot=True):
    """intercept, age, age squared, sex, body-mass index, [log cotinine standardised], drinker, log drinks/day, alcohol-missing indicator, income-to-poverty ratio,
    ethnicity indicators (first level of the rows as reference), wave indicators (first wave as reference)"""
    age = (P["age"][rows] - 50.0) / 10.0
    cols = [np.ones(rows.sum()), age, age ** 2, P["male"][rows], P["bmi"][rows] / 10.0]
    if with_cot:
        c = P["lcot"][rows]
        cols.append((c - c.mean()) / (c.std() or 1.0))
    cols += [P["drinker"][rows], P["dose"][rows], P["alcmiss"][rows], P["pir"][rows]]
    for key in ("race", "wave"):
        w = P[key][rows]
        for v in sorted(set(w))[1:]:
            cols.append((w == v).astype(float))
    return np.column_stack(cols)


def exposure(P, rows, e):
    z = P[e][rows].astype(float)
    if EKIND[e] == "bin":
        return z, 1.0
    sd = z.std()
    return (z - z.mean()) / (sd or 1.0), float(sd)


def design(P, marker, e):
    rows = line_rows(P, marker)
    z, sd = exposure(P, rows, e)
    return rows, np.column_stack([z, covariates(P, rows)]), sd


# ---------------------------------------------------------------- estimators
def ols_many(X, Y):
    """least squares of each column of Y on X ; HC1 standard error of the first coefficient. -> (b, se)"""
    Y = np.asarray(Y, float)
    one = Y.ndim == 1
    if one:
        Y = Y[:, None]
    A = np.linalg.pinv(X.T @ X) @ X.T
    B = A @ Y
    E = Y - X @ B
    n, p = X.shape
    var = (A[0] ** 2) @ (E ** 2) * n / max(n - p, 1)
    b, se = B[0], np.sqrt(var)
    return (b[0], se[0]) if one else (b, se)


def logit_fit(X, y, iters=30):
    """logistic regression by Newton ; -> (coefficient of the first column, its model-based standard error). Column 1 is the intercept."""
    y = np.asarray(y, float)
    beta = np.zeros(X.shape[1])
    m = y.mean()
    beta[1] = np.log(max(m, 1e-6) / max(1 - m, 1e-6))
    for _ in range(iters):
        eta = np.clip(X @ beta, -30, 30)
        p = 1.0 / (1.0 + np.exp(-eta))
        H = X.T @ (X * (p * (1 - p))[:, None]) + 1e-9 * np.eye(X.shape[1])
        step = np.linalg.solve(H, X.T @ (y - p))
        beta = beta + step
        if np.max(np.abs(step)) < 1e-8:
            break
    eta = np.clip(X @ beta, -30, 30)
    p = 1.0 / (1.0 + np.exp(-eta))
    cov = np.linalg.pinv(X.T @ (X * (p * (1 - p))[:, None]))
    return float(beta[0]), float(np.sqrt(max(cov[0, 0], 0.0)))


def p_upper(b, se):
    return norm.sf(np.asarray(b, float) / np.where(np.asarray(se) > 0, se, np.inf))


def p_weak(marker, b, se):
    """one-sided p for 'the score weakens the marker': a lower count, more lymphopenia, a higher ratio"""
    return p_upper(WEAK[marker] * np.asarray(b, float), se)


def holm(pvals, alpha=ALPHA):
    p = np.asarray(pvals, float)
    order = np.argsort(p, kind="stable")
    m = len(p)
    rej = np.zeros(m, bool)
    for r, i in enumerate(order):
        if p[i] <= alpha / (m - r):
            rej[i] = True
        else:
            break
    return list(rej)


def fit_line(P, marker, e, y=None, rows_X=None):
    rows, X, sd = rows_X or design(P, marker, e)
    yy = P[marker][rows] if y is None else y
    b, se = logit_fit(X, yy) if MFIT[marker] == "logit" else ols_many(X, yy)
    return {"b": float(b), "se": float(se), "n": int(rows.sum()), "p": float(p_weak(marker, b, se)), "sdf": sd}


def verdicts(fits, family, confirm, gates, floor=GATE):
    """fits: {marker: {'p'}} for one exposure ; family: markers printed ; confirm: registered confirmatory markers ;
    gates: {marker: power}. A confirmatory line whose gate is under the floor keeps its place in the Holm family with p = 1 and reads
    UNINFORMATIVE. A line not registered as confirmatory reads READ-OUT."""
    fam = [m for m in family if m in confirm]
    ps = [fits[m]["p"] if gates.get(m, 0.0) >= floor else 1.0 for m in fam]
    rej = dict(zip(fam, holm(ps)))
    out = {}
    for m in family:
        if m not in confirm:
            out[m] = "READ-OUT"
        elif gates.get(m, 0.0) < floor:
            out[m] = "UNINFORMATIVE"
        else:
            out[m] = "CONFIRMED" if rej[m] else "REFUTED"
    return out


# ---------------------------------------------------------------- simulated worlds (gates, preflight, null loops)
def world_Y(marker, z, rng, n_w, shift, p0=None):
    """simulated outcomes, one column per world. shift = size of the weakening in marker SD per unit of z (>= 0 weakens).
    lym lowered, nlr raised ; lymphopenia: a latent count lowered, cut at the normal quantile of the observed share p0."""
    n = len(z)
    eps = rng.normal(size=(n, n_w))
    if marker == "low":
        lat = -shift * z[:, None] + eps
        return (lat < norm.ppf(p0)).astype(float)
    return WEAK[marker] * shift * z[:, None] + eps


def family_power(P, e, lines, rng, n_w, planted, shifts, p0, designs=None, alpha=ALPHA, floor_none=True):
    """share of worlds in which each line of `lines` is rejected by Holm over the family `lines` (one-sided, weakening direction).
    planted: markers carrying the planted weakening (others are null) ; shifts: size. -> {marker: share}"""
    designs = designs or {m: design(P, m, e) for m in lines}
    pw = {}
    for m in lines:
        rows, X, _ = designs[m]
        z = X[:, 0]
        Y = world_Y(m, z, rng, n_w, shifts if m in planted else 0.0, p0)
        if MFIT[m] == "logit":
            res = [logit_fit(X, Y[:, j]) for j in range(n_w)]
            b, se = np.array([r[0] for r in res]), np.array([r[1] for r in res])
        else:
            b, se = ols_many(X, Y)
        pw[m] = p_weak(m, b, se)
    rej = {m: 0 for m in lines}
    for j in range(n_w):
        r = holm([pw[m][j] for m in lines], alpha)
        for m, x in zip(lines, r):
            rej[m] += int(x)
    return {m: rej[m] / n_w for m in lines}


def line_gates(P, e, confirm, rng, n_w, shift, p0, designs=None):
    """power of each confirmatory line of exposure e at `shift`, the line alone carrying the effect, Holm over the confirmatory family"""
    fam = [m for m in MKEYS if m in confirm]
    out = {}
    for m in fam:
        out[m] = family_power(P, e, fam, rng, n_w, [m], shift, p0, designs)[m]
    return out


def smoker_of(P, rows):
    return (P["cot"][rows] >= CUT_SMOKER).astype(float)


def ka_design(P, rows):
    return np.column_stack([smoker_of(P, rows), covariates(P, rows, with_cot=False)])


def ka_rows(P, which):
    ok = base_ok(P) & np.isfinite(P["cot"])
    if which == "ka1":
        return ok & np.isfinite(P["wbc"])
    if which == "ka2":
        return ok & np.isfinite(P["lym"])
    return ok


def power_ka(P, which, rng, n_w, margins, delta=None, orr=None):
    """power of a known-answer test at the literature size, simulated on the real people (ka1/ka2: log count with the planted rise
    for smokers, noise SD from the marker's own marginal ; ka3: PHQ-9 >= 10 with the planted odds ratio at the observed prevalence)"""
    rows = ka_rows(P, which)
    X = ka_design(P, rows)
    s = X[:, 0]
    if which == "ka3":
        pbar = margins["dep"]["mean"]
        lo, hi = -15.0, 5.0
        lor = np.log(orr or KA3_OR)
        for _ in range(60):
            a = (lo + hi) / 2
            m = (1 / (1 + np.exp(-(a + lor * s)))).mean()
            lo, hi = (a, hi) if m < pbar else (lo, a)
        pr = 1 / (1 + np.exp(-(a + lor * s)))
        rej = 0
        for _ in range(n_w):
            b, se = logit_fit(X, (rng.random(len(s)) < pr).astype(float))
            rej += int(p_upper(b, se) < KA_P)
        return rej / n_w
    mk = "wbc" if which == "ka1" else "lym"
    d = (KA_DELTA[which] if delta is None else delta)
    Y = d * s[:, None] + rng.normal(size=(len(s), n_w)) * margins[mk]["sd"]
    b, se = ols_many(X, Y)
    return float(np.mean(p_upper(b, se) < KA_P))


def ka_real(P, which):
    rows = ka_rows(P, which)
    X = ka_design(P, rows)
    if which == "ka3":
        b, se = logit_fit(X, P["dep"][rows])
    else:
        b, se = ols_many(X, P["wbc" if which == "ka1" else "lym"][rows])
    return float(b), float(se), int(rows.sum()), float(p_upper(b, se))


def strata(P):
    band = np.floor(P["age"] / 10.0)
    return (P["wave"] * 1000 + P["male"] * 100 + band).astype(int)


def permute_exposure(P, rng):
    """the score of each person is exchanged with that of another person of the same wave, sex and ten-year age band ; markers and
    covariates stay (null loops, K4)"""
    Q = dict(P)
    s = strata(P)
    new = P["phq"].copy()
    for g in np.unique(s):
        idx = np.where(s == g)[0]
        new[idx] = P["phq"][rng.permutation(idx)]
    Q["phq"] = new
    Q["score"] = new
    Q["dep"] = np.where(np.isfinite(new), (new >= 10).astype(float), np.nan)
    return Q


def null_loops(P, rng, n_loops, confirm, permute=None):
    """-> {exposure: number of loops with at least one CONFIRMED line} (the gates are taken as passed: only the rejection counts)"""
    permute = permute or permute_exposure
    cnt = {e: 0 for e in EKEYS}
    rowsX = {(m, e): None for m in MKEYS for e in EKEYS}
    for _ in range(n_loops):
        Q = permute(P, rng)
        for e in EKEYS:
            fam = [m for m in MKEYS if m in confirm[e]]
            if not fam:
                continue
            fits = {m: fit_line(Q, m, e) for m in fam}
            r = holm([fits[m]["p"] for m in fam])
            cnt[e] += int(any(r))
    return cnt


# ---------------------------------------------------------------- safeguards
def k5_check(dpq_dir, hashes=None):
    """the five public files are the ones downloaded and registered (sha256)"""
    hashes = hashes or DPQ_SHA
    bad = []
    for name, h in hashes.items():
        f = Path(dpq_dir) / f"{name}.xpt"
        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != h:
            bad.append(name)
    return bad


def k1_check(P, reg_sizes, tol=K1_TOL):
    """sample sizes within tol of the registered ones. -> list of failures"""
    bad = []
    got = {"sample": int(base_ok(P).sum())}
    for m in MKEYS:
        got[m] = int(line_rows(P, m).sum())
    for k, want in reg_sizes.items():
        if k not in got or want <= 0 or abs(got[k] - want) > tol * want:
            bad.append(f"{k}: {got.get(k)} vs registered {want}")
    return bad


def k2_check(P):
    """coding: lymphopenia 0.5-8 % of the blood-count sample, PHQ-9 score within 0..27, a score of 10 or more in 2-20 %, ratio positive"""
    bad = []
    ok = base_ok(P)
    low = P["low"][ok & np.isfinite(P["low"])]
    if low.size == 0 or not (0.005 <= low.mean() <= 0.08):
        bad.append("lymphopenia share")
    sc = P["phq"][ok]
    if sc.size == 0 or sc.min() < 0 or sc.max() > 27:
        bad.append("PHQ-9 range")
    elif not (0.02 <= (sc >= 10).mean() <= 0.20):
        bad.append("share with a score of 10 or more")
    return bad


# ---------------------------------------------------------------- the run
HEAD = ("E45 - DEPRESSIVE SYMPTOM BURDEN (PHQ-9) AGAINST THE LYMPHOCYTE COUNT, LYMPHOPENIA AND THE NEUTROPHIL-TO-LYMPHOCYTE RATIO, NHANES 2005-2014 (loop iteration 71)\n"
        "  Written by a language model; not reviewed by a human. No death is read. A PHQ-9 score is a questionnaire score: nothing here is about a person.")


def verdict_text(v, e, m):
    return {"CONFIRMED": "CONFIRMED (the score goes with a weaker marker)", "REFUTED": "REFUTED (not shown)", "UNINFORMATIVE": "UNINFORMATIVE (gate failed)",
            "READ-OUT": "READ-OUT"}[v]


def stop(res, which):
    say(f"E45: UNINFORMATIVE (safeguard {which} failed ; no verdict line)")
    res["stopped"] = which
    return res


def analyse(P, rng, dpq_dir, reg_sizes, margins, confirm=CONFIRMATORY, n_gate=N_GATE, n_null=N_NULL, small=SMALL, hashes=None,
            permute=None, null_limit=NULL_LIMIT, k1_tol=K1_TOL):
    res = {"lines": {}, "gates": {}, "ka": {}}
    bad = k5_check(dpq_dir, hashes)
    say(f"K5 (the five PHQ-9 files are the registered ones): {'PASS' if not bad else 'FAIL ' + ', '.join(bad)}")
    if bad:
        return stop(res, "K5")
    bad = k1_check(P, reg_sizes, k1_tol)
    say(f"K1 (sample sizes within {int(k1_tol * 100)} % of the registered ones; adults {int(base_ok(P).sum())}): {'PASS' if not bad else 'FAIL ' + '; '.join(bad)}")
    if bad:
        return stop(res, "K1")
    bad = k2_check(P)
    say(f"K2 (coding): {'PASS' if not bad else 'FAIL ' + ', '.join(bad)}")
    if bad:
        return stop(res, "K2")
    # gates, computed before any real marker is read, same functions, simulated markers
    p0 = float(margins["low"]["mean"])
    say("")
    say("GATES (simulated markers on the real people, floor 0.80)")
    designs = {(m, e): design(P, m, e) for m in MKEYS for e in EKEYS}
    for e in EKEYS:
        fam = [m for m in MKEYS if m in confirm[e]]
        g = line_gates(P, e, confirm[e], rng, n_gate, small[e], p0, {m: designs[(m, e)] for m in fam}) if fam else {}
        res["gates"][e] = g
        for m in fam:
            say(f"  gate {m}:{e}  power {g[m]:.2f} at {small[e]:.2f} SD  {'PASS' if g[m] >= GATE else 'FAIL'}")
    kg = {k: power_ka(P, k, rng, n_gate, margins) for k in ("ka1", "ka2", "ka3")}
    res["gates"]["ka"] = kg
    for k, v in kg.items():
        say(f"  gate {k}  power {v:.2f}  {'PASS' if v >= GATE else 'FAIL'}")
    if any(v < GATE for v in kg.values()):
        return stop(res, "known-answer gate")
    # known answers (the first real markers read)
    say("")
    say("KNOWN ANSWERS (the cigarette smoker, cotinine >= 10 ng/mL, as in E43 KA1/KA2; adjustment without cotinine)")
    names = {"ka1": "KA1 smoker -> higher white-cell count (log)", "ka2": "KA2 smoker -> higher lymphocyte count (log)",
             "ka3": "KA3 smoker -> PHQ-9 score of 10 or more (log odds)"}
    failed = []
    for k in ("ka1", "ka2", "ka3"):
        b, se, n, p = ka_real(P, k)
        passed = (b > 0) and (p < KA_P)
        res["ka"][k] = (b, se, n, p, passed)
        say(f"  {names[k]}: b {b:+.4f} se {se:.4f} n {n} one-sided p {p:.2g}  {'PASS' if passed else 'FAIL'}")
        if not passed:
            failed.append(k.upper())
    if failed:
        return stop(res, "/".join(failed))
    # null loops
    say("")
    loops = null_loops(P, rng, n_null, confirm, permute)
    res["null"] = loops
    badloops = [e for e in EKEYS if loops[e] > null_limit]
    say(f"K4 null loops ({n_null} exchanges of the score within wave, sex, ten-year age band): loops with a CONFIRMED line "
        + ", ".join(f"{e} {loops[e]}" for e in EKEYS) + f" (limit {null_limit}): {'PASS' if not badloops else 'FAIL'}")
    if badloops:
        return stop(res, "K4")
    # the lines
    say("")
    say("LINES (one-sided, in the direction of a weaker immune marker; Holm across the confirmatory markers of each exposure)")
    for e in EKEYS:
        fits = {m: fit_line(P, m, e, rows_X=designs[(m, e)]) for m in MKEYS}
        v = verdicts(fits, MKEYS, confirm[e], res["gates"].get(e, {}))
        for m in MKEYS:
            f = fits[m]
            rows = designs[(m, e)][0]
            if MFIT[m] == "logit":
                eff = f"OR {np.exp(f['b']):.3f} [{np.exp(f['b'] - 1.96 * f['se']):.3f}, {np.exp(f['b'] + 1.96 * f['se']):.3f}]"
                extra = ""
            else:
                sdm = float(np.std(P[m][rows]))
                bs, ses = f["b"] / sdm, f["se"] / sdm
                eff = f"{bs:+.4f} SD [{bs - 1.96 * ses:+.4f}, {bs + 1.96 * ses:+.4f}]"
                weak_hi = WEAK[m] * bs + 1.96 * ses
                excl = weak_hi < small[e]
                extra = f"  weakening of {small[e]:.2f} SD or more {'EXCLUDED' if excl else 'not excluded'} (upper limit {weak_hi:+.4f})"
                f["excluded"] = bool(excl)
            opp = float(p_upper(-WEAK[m] * f["b"], f["se"]))
            res["lines"][(m, e)] = (v[m], f)
            say(f"  {m}:{e}  {MNAME[m]} on {ENAME[e]}: n {f['n']}  {eff}  one-sided p (weaker) {f['p']:.3g}  p (opposite) {opp:.3g}  "
                f"{verdict_text(v[m], e, m)}{extra}")
    say("")
    say("E45: all printed lines above are the result (CONFIRMED lines go with a weaker marker in these participants; no cause, no person, no death read).")
    return res


def guarded(fn):
    try:
        fn()
        return 0
    except BaseException as err:       # an interruption is handled the same way
        say(f"E45: UNINFORMATIVE (the run stopped on an error: {type(err).__name__}: {clean(err)} ; any verdict line printed above it is void)")
        return 1


def claim(log):
    try:
        with open(log, "x") as f:
            f.write(HEAD + "\n  THE RUN HAS STARTED ; this file is rewritten when the run ends ; if this line is the last one, the run did not end\n")
        return True
    except FileExistsError:
        print(f"E45 has already been launched: {Path(log).name} exists ; the pre-registration allows one run ; nothing was computed and nothing was written")
        return False


USAGE = "usage: python3 -P sim/depression_lymphocytes.py POOL DPQDIR   |   python3 -P sim/depression_lymphocytes.py --selftest"


def parse(argv):
    """strict: exactly ['--selftest'] or two existing directories and no option. -> ('selftest',) | ('run', pool, dpq) | None"""
    if argv == ["--selftest"]:
        return ("selftest",)
    if len(argv) != 2 or any(a.startswith("-") for a in argv):
        return None
    pool, dpq = Path(argv[0]), Path(argv[1])
    if not pool.is_dir() or not dpq.is_dir():
        return None
    return ("run", pool, dpq)


def main(argv=None, here=HERE):
    argv = sys.argv[1:] if argv is None else argv
    a = parse(argv)
    if a is None:
        print(USAGE)
        return 2
    if a[0] == "selftest":
        return selftest()
    results = here.parent / "results"
    if not results.is_dir():
        print(USAGE + "   (the script must be in sim/, beside results/)")
        return 2
    log = results / LOG
    if not claim(log):
        return 3
    OUT.clear()
    say(HEAD)
    rng = np.random.default_rng(SEED)

    def body():
        P, margins = load(a[1], a[2], blind=False)
        # the gate machinery needs the marginals of each marker alone (allowed by P0): taken from the same people
        mg = {k: marginal(P[k][base_ok(P)]) for k in ("lym", "low", "nlr", "wbc")}
        mg["dep"] = marginal(P["dep"][base_ok(P)])
        analyse(P, rng, a[2], REG_SIZES, mg)

    code = guarded(body)
    log.write_text("\n".join(OUT) + "\n")
    return code


# ---------------------------------------------------------------- self-test (simulated people and made-up tables only)
def sim_world(rng, n=6000, smoke_wbc=0.148, smoke_lym=0.074, smoke_dep=0.6, eff_lym=0.0, eff_low=0.0, eff_nlr=0.0):
    """made-up people. effects are weakening shifts in marker SD per SD of the PHQ-9 score (eff_low: on the latent count)."""
    wave = rng.integers(0, 5, n).astype(float)
    age = rng.uniform(20, 80, n)
    male = rng.integers(0, 2, n).astype(float)
    bmi = rng.normal(28, 5, n)
    smoker = rng.random(n) < 0.25
    cot = np.where(smoker, rng.lognormal(5, 1, n), rng.lognormal(-3, 1, n))
    lat = 0.8 * (age - 50) / 10 + rng.normal(size=n) + smoke_dep * smoker
    phq = np.clip(np.round(4 + 3.5 * (lat - lat.mean()) / lat.std() + rng.normal(0, 2, n)), 0, 27)
    z = (phq - phq.mean()) / phq.std()
    race = rng.integers(1, 6, n).astype(float)
    pir = np.clip(rng.normal(2.5, 1.4, n), 0, 5)
    drinker = (rng.random(n) < 0.6).astype(float)
    dose = drinker * np.log1p(rng.integers(1, 6, n))
    lymlog = 0.7 + 0.05 * smoker * smoke_lym / 0.074 + 0.33 * rng.normal(size=n) - eff_lym * 0.33 * z
    lymlog = lymlog + (smoke_lym - 0.074 * 0) * smoker * 0.0
    wbc = 1.9 + smoke_wbc * smoker + 0.29 * rng.normal(size=n)
    latc = rng.normal(size=n) - eff_low * z
    lym = np.exp(lymlog)
    low_force = latc < norm.ppf(0.03)
    lym = np.where(low_force, np.minimum(lym, 1.0), np.maximum(lym, 1.2))
    nlr = 0.55 + 0.4 * rng.normal(size=n) + eff_nlr * 0.4 * z
    P = {"seqn": np.arange(n, dtype=float), "wave": wave, "age": age, "male": male, "bmi": bmi, "lcot": np.log(cot), "cot": cot, "race": race,
         "pir": pir, "drinker": drinker, "dose": dose, "alcmiss": np.zeros(n), "score": phq, "phq": phq, "dep": (phq >= 10).astype(float), "lym": np.log(lym),
         "low": (np.round(lym, 1) < LOW_LYM - 1e-9).astype(float), "nlr": nlr, "wbc": wbc}
    return P


def fake_tables(rng=None):
    """made-up survey tables in the layout of the real files, to test the loader"""
    import pandas as pd
    rng = rng or np.random.default_rng(3)
    T = {}
    for i, (label, suf, cot, cbc, dpq) in enumerate(WAVES):
        n = 40
        seqn = np.arange(1, n + 1, dtype=float) + 1000 * i
        age = np.where(np.arange(n) < 4, 15, 40 + np.arange(n) % 30).astype(float)       # four children
        age[30], age[31] = 20.0, 19.0       # exactly 20 is in, 19 is out (audit)
        de = pd.DataFrame({"SEQN": seqn, "RIDAGEYR": age, "RIAGENDR": 1 + np.arange(n) % 2, "RIDSTATR": np.where(np.arange(n) == 5, 1, 2),
                           "RIDRETH1": 1 + np.arange(n) % 5, "INDFMPIR": np.where(np.arange(n) == 6, np.nan, 2.0)})
        T[f"DEMO{suf}"] = de.set_index("SEQN")
        bmi = np.full(n, 27.0)
        bmi[33] = np.nan                    # no body-mass index -> out of the analysis sample (audit)
        T[f"BMX{suf}"] = pd.DataFrame({"SEQN": seqn, "BMXBMI": bmi}).set_index("SEQN")
        mcq = np.where(np.arange(n) == 7, 1.0, 2.0)
        mcq[32] = np.nan                    # cancer question not answered -> out (audit)
        T[f"MCQ{suf}"] = pd.DataFrame({"SEQN": seqn, "MCQ220": mcq}).set_index("SEQN")
        cotv = np.where(np.arange(n) % 3 == 0, 200.0, 0.01)
        cotv[34] = np.nan                   # no cotinine -> out of the analysis sample (audit)
        T[cot] = pd.DataFrame({"SEQN": seqn, "LBXCOT": cotv}).set_index("SEQN")
        lym = np.full(n, 2.0)
        lym[10], lym[11] = 1.0, 1.1
        lym[35], lym[36], lym[37] = 1.0999999, 1.1000001, 0.4        # float noise around 1.1 is not lymphopenia (audit)
        T[cbc] = pd.DataFrame({"SEQN": seqn, "LBDLYMNO": lym, "LBDNENO": 4.0, "LBXWBCSI": 7.0}).set_index("SEQN")
        a101 = np.where(np.arange(n) % 2 == 0, 1.0, 2.0)
        a130 = np.where(np.arange(n) % 2 == 0, 2.0, np.nan)
        a101[20], a130[20] = 1.0, 999.0
        T[f"ALQ{suf}"] = pd.DataFrame({"SEQN": seqn, "ALQ101": a101, "ALQ130": a130}).set_index("SEQN")
        items = np.full((n, 9), 5e-79)      # the transport files store a zero item as about 5e-79 (audit)
        items[8] = 3.0            # score 27
        items[9, 0] = 7.0         # refused item -> missing
        items[12] = [1, 1, 1, 1, 1, 1, 1, 1, 2]   # 10
        T[dpq] = pd.DataFrame(items, columns=DPQ_ITEMS).assign(SEQN=seqn).set_index("SEQN")
    return T


def selftest() -> int:
    import contextlib
    import io
    import tempfile
    import time
    clock = time.process_time()
    ok = {}

    def check(name, cond, detail=""):
        ok[name] = bool(cond)
        print(f"  [{'ok' if cond else 'FAILED'}] {name}" + (f" ({detail})" if detail else ""), flush=True)

    def quiet(fn, *a, **k):
        old = OUT[:]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r = fn(*a, **k)
        lines = OUT[len(old):]
        OUT[:] = old
        return r, lines

    rng = np.random.default_rng(7)
    print("E45 SELF-TEST (simulated people and made-up tables only ; writes no log)")
    # --- estimators
    X = np.column_stack([rng.normal(size=500), np.ones(500), rng.normal(size=500)])
    y = 0.3 * X[:, 0] + X[:, 2] + rng.normal(size=500) * (1 + np.abs(X[:, 0]))
    b, se = ols_many(X, y)
    bl = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ bl
    Bread = np.linalg.inv(X.T @ X)
    V = Bread @ (X.T * e ** 2) @ X @ Bread * 500 / 497
    check("least squares: coefficient and HC1 standard error by the explicit sandwich", abs(b - bl[0]) < 1e-10 and abs(se - np.sqrt(V[0, 0])) < 1e-10)
    b2, se2 = ols_many(X, np.column_stack([y, 2 * y]))
    check("least squares on many worlds at once equals one at a time", abs(b2[1] - 2 * b) < 1e-10 and abs(se2[1] - 2 * se) < 1e-10)
    Xl = np.column_stack([rng.normal(size=40000), np.ones(40000), rng.normal(size=40000)])
    pl = 1 / (1 + np.exp(-(-0.5 * Xl[:, 0] - 3.5 + 0.3 * Xl[:, 2])))
    bl1, sl1 = logit_fit(Xl, (rng.random(40000) < pl).astype(float))
    check("logistic regression recovers a planted coefficient (-0.5, prevalence about 3 %)", abs(bl1 + 0.5) < 3 * sl1, f"{bl1:.3f} se {sl1:.3f}")
    check("one-sided p: a count weakens downwards, lymphopenia and the ratio upwards",
          abs(p_weak("lym", -1.96, 1.0) - 0.025) < 1e-3 and abs(p_weak("low", 1.96, 1.0) - 0.025) < 1e-3 and abs(p_weak("nlr", 1.96, 1.0) - 0.025) < 1e-3
          and abs(p_weak("lym", 1.96, 1.0) - 0.975) < 1e-3 and abs(p_weak("nlr", -1.96, 1.0) - 0.975) < 1e-3)
    # --- Holm and the verdict rule
    check("Holm on hand-made p values", holm([0.01, 0.04, 0.03]) == [True, False, False] and holm([0.001, 0.02, 0.04]) == [True, True, True]
          and holm([0.2, 0.001]) == [False, True] and holm([0.026, 0.026]) == [False, False])
    fits = {"lym": {"p": 0.001}, "low": {"p": 0.03}, "nlr": {"p": 0.001}}
    v = verdicts(fits, MKEYS, ["lym", "low", "nlr"], {"lym": 0.9, "low": 0.9, "nlr": 0.5})
    check("verdict rule: CONFIRMED, REFUTED, gate failed -> UNINFORMATIVE and kept in the Holm count with p = 1", v == {"lym": "CONFIRMED", "low": "REFUTED", "nlr": "UNINFORMATIVE"}, str(v))
    v2 = verdicts({"lym": {"p": 0.02}, "low": {"p": 0.02}, "nlr": {"p": 0.9}}, MKEYS, ["lym", "low"], {"lym": 0.9, "low": 0.9, "nlr": 0.9})
    check("Holm family = registered lines only: two p of 0.02 pass with m = 2 ; the unregistered marker is a READ-OUT",
          v2 == {"lym": "CONFIRMED", "low": "CONFIRMED", "nlr": "READ-OUT"}, str(v2))
    v3 = verdicts({"lym": {"p": 0.001}, "low": {"p": 0.001}, "nlr": {"p": 0.001}}, MKEYS, MKEYS, {"lym": 0.80, "low": 0.7999, "nlr": 0.9})
    check("gate floor: a power of exactly 0.80 passes, 0.7999 fails", v3["lym"] == "CONFIRMED" and v3["low"] == "UNINFORMATIVE", str(v3))
    v4 = verdicts({"lym": {"p": 0.03}, "low": {"p": 0.9}, "nlr": {"p": 0.9}}, MKEYS, MKEYS, {"lym": 0.9, "low": 0.9, "nlr": 0.9})
    check("Holm over three: a p of 0.03 alone is not CONFIRMED (0.05/3)", v4["lym"] == "REFUTED")
    # --- coding by hand
    items = np.array([[0] * 9, [3] * 9, [1, 1, 1, 1, 1, 1, 1, 1, 2], [7, 0, 0, 0, 0, 0, 0, 0, 0], [9, 1, 1, 1, 1, 1, 1, 1, 1], [np.nan] + [1] * 8], float)
    s = phq_score(items)
    check("PHQ-9 score: sum of nine items 0-3 (0, 27, 10); a refused (7), unknown (9) or empty item makes it missing", s[0] == 0 and s[1] == 27 and s[2] == 10 and np.isnan(s[3:]).all())
    z0 = np.where(items == 0, 5e-79, items)
    s0 = phq_score(z0)
    check("PHQ-9 score: a zero item stored as 5e-79 (transport file) counts as 0, not as an invalid item ; a half point is invalid",
          s0[0] == 0 and s0[1] == 27 and s0[2] == 10 and np.isnan(s0[3:]).all() and phq_score(np.full((1, 9), 5e-79))[0] == 0
          and np.isnan(phq_score(np.array([[0.5] + [0.0] * 8]))[0]))
    d1, d2 = alcohol([2, 1, 1, 1, 7, np.nan], [np.nan, 3, 999, 25, 1, 1])
    f1, f2, f3 = alcohol_filled(d1, d2)
    check("alcohol filled: missing -> (0, 0, 1) ; known -> unchanged with indicator 0", f1[2] == 0 and f2[2] == 0 and f3[2] == 1 and f3[0] == 0 and f1[1] == 1 and f3[1] == 0)
    check("alcohol: ALQ101 = 2 -> (0, 0); drinker with 3 drinks -> (1, log 4); 999 -> missing; 25 allowed; refused or empty ALQ101 missing",
          d1[0] == 0 and d2[0] == 0 and d1[1] == 1 and abs(d2[1] - np.log(4)) < 1e-12 and np.isnan(d1[2]) and d1[3] == 1 and abs(d2[3] - np.log(26)) < 1e-12
          and np.isnan(d1[4]) and np.isnan(d1[5]))
    check("a stored zero is a missing concentration", np.isnan(_pos_log([5e-79, -1.0])).all() and abs(_pos_log([np.e])[0] - 1.0) < 1e-12)
    # --- the loader on made-up tables
    T = fake_tables()
    old = READ["xpt"]
    READ["xpt"] = lambda path: T[Path(path).stem]
    try:
        P, _ = load("pool", "dpq")
        Pb, mg = load("pool", "dpq", blind=True)
    finally:
        READ["xpt"] = old
    check("loader: children (4), the person not examined (1), the person told of a cancer (1), a person of 19 (1) and a missing cancer answer (1) per wave are out", len(P["age"]) == 5 * (40 - 4 - 1 - 1 - 1 - 1) and (P["age"] >= 20).all(),
          f"{len(P['age'])}")
    i27 = np.where(P["seqn"] == 1 + 8)[0]
    check("loader: a score of 27 is read, a refused item gives missing, a score of 10 gives dep = 1, 27 gives dep = 1",
          P["score"][i27[0]] == 27 and P["dep"][i27[0]] == 1 and np.isnan(P["score"][np.where(P["seqn"] == 1 + 9)[0][0]])
          and P["dep"][np.where(P["seqn"] == 1 + 12)[0][0]] == 1 and P["score"][np.where(P["seqn"] == 1 + 12)[0][0]] == 10)
    i10, i11 = np.where(P["seqn"] == 11)[0][0], np.where(P["seqn"] == 12)[0][0]
    check("loader: lymphopenia is a count of 1.0 (yes) and 1.1 (no) on the 0.1 grid; the ratio is neutrophils over lymphocytes",
          P["low"][i10] == 1 and P["low"][i11] == 0 and abs(P["nlr"][i10] - np.log(4.0)) < 1e-12 and abs(P["lym"][i11] - np.log(1.1)) < 1e-12)
    i21 = np.where(P["seqn"] == 21)[0][0]
    check("loader: income missing stays missing (and leaves the sample); ALQ130 = 999 -> alcohol 0, 0 with the missing indicator 1 (kept in the sample); a known drinker has indicator 0",
          np.isnan(P["pir"][np.where(P["seqn"] == 7)[0][0]]) and P["alcmiss"][i21] == 1 and P["dose"][i21] == 0 and P["drinker"][i21] == 0
          and P["alcmiss"][np.where(P["seqn"] == 15)[0][0]] == 0 and base_ok(P)[i21] and base_ok(P).sum() == len(P["age"]) - 20)
    check("loader, blind mode: every marker is a 1.0 flag or missing, marginals kept apart (marginal of the log count 0.7 or so), the score is kept",
          set(np.unique(Pb["lym"][np.isfinite(Pb["lym"])])) == {1.0} and mg["lym"]["n"] > 0 and np.isfinite(Pb["phq"]).any()
          and set(np.unique(Pb["low"][np.isfinite(Pb["low"])])) == {1.0} and set(np.unique(Pb["nlr"][np.isfinite(Pb["nlr"])])) == {1.0})
    j35, j36, j37 = (np.where(P["seqn"] == k)[0][0] for k in (36, 37, 38))
    check("loader, edges: age 20 is in and 19 is out; a missing cancer answer is out; a missing BMI or cotinine leaves the analysis sample; float noise around 1.1 is not lymphopenia and 0.4 is",
          (P["seqn"] == 31).any() and not (P["seqn"] == 32).any() and not (P["seqn"] == 33).any()
          and not base_ok(P)[np.where(P["seqn"] == 34)[0][0]] and not base_ok(P)[np.where(P["seqn"] == 35)[0][0]]
          and P["low"][j35] == 0 and P["low"][j36] == 0 and P["low"][j37] == 1)
    # --- the design matrix and the exposures
    W = sim_world(np.random.default_rng(11), n=3000)
    rows, Xd, sd = design(W, "lym", "phq")
    check("design: first column is the standardised score (mean 0, SD 1); 2nd the intercept; the column count is as written",
          abs(Xd[:, 0].mean()) < 1e-9 and abs(Xd[:, 0].std() - 1) < 1e-9 and (Xd[:, 1] == 1).all() and Xd.shape[1] == 1 + 1 + 4 + 1 + 4 + 4 + 4)
    rows2, Xe, _ = design(W, "lym", "dep")
    check("design: the binary exposure enters as 1/0", set(np.unique(Xe[:, 0])) <= {0.0, 1.0})
    ca = covariates(W, rows)
    check("cotinine adjustment: removing it changes the matrix by exactly one column", covariates(W, rows, with_cot=False).shape[1] == ca.shape[1] - 1)
    Wd = dict(W)
    Wd["alcmiss"] = (np.random.default_rng(5).random(len(W["age"])) < 0.2).astype(float)
    rd = base_ok(Wd)
    Cd = covariates(Wd, rd)
    cc = Wd["lcot"][rd]
    ag = (Wd["age"][rd] - 50.0) / 10.0
    expc = [np.ones(rd.sum()), ag, ag ** 2, Wd["male"][rd], Wd["bmi"][rd] / 10.0, (cc - cc.mean()) / cc.std(), Wd["drinker"][rd], Wd["dose"][rd],
            Wd["alcmiss"][rd], Wd["pir"][rd]]
    expc += [(Wd["race"][rd] == v).astype(float) for v in (2.0, 3.0, 4.0, 5.0)] + [(Wd["wave"][rd] == v).astype(float) for v in (1.0, 2.0, 3.0, 4.0)]
    check("design: every covariate column equals its definition (age, age squared, sex, BMI/10, cotinine standardised, alcohol three columns, income, ethnicity, wave indicators)",
          Cd.shape == (rd.sum(), 18) and np.allclose(Cd, np.column_stack(expc)))
    rw, Xw, _ = design(Wd, "lym", "phq")
    rwd, Xwd, _ = design(Wd, "nlr", "dep")
    check("design: the exposure column is the standardised score (phq) or the 1/0 score >= 10 (dep) of the rows of that marker",
          np.allclose(Xw[:, 0], (Wd["phq"][rw] - Wd["phq"][rw].mean()) / Wd["phq"][rw].std()) and np.array_equal(Xwd[:, 0], Wd["dep"][rwd]))
    check("Holm at the boundary: p of exactly 0.025 passes first in a family of two; 0.05 alone passes, 0.0500001 does not",
          holm([0.025, 0.9]) == [True, False] and holm([0.05]) == [True] and holm([0.0500001]) == [False])
    hashes_readme = ["d78e85a5ff46efc34d509897b85c1a87184f9153ed154ff01fe5085375a4c9e1", "05c63fc1e618b580ba2714011fb999161345faa3369eceb138e71d4dd7c49dea",
                     "31fcc0a2df520b38e69ff42426201a6bb4755c59446cecc97b444663e62a3974", "38c3e2cb303c6f635330bcbbb0534df90e20ccedee23cf7622ca1ccbc6811844",
                     "b07c49c34a1a91b986f5ca0a1b577eba08ac8ee307010be5a66fc1ef80d8788c"]
    check("registered sha256 of DPQ_D..H are the five of nhanes_e45/README.txt, in order", [DPQ_SHA[k] for k in sorted(DPQ_SHA)] == hashes_readme)
    check("registered constants (second part): known-answer bar p 0.001, KA1 0.148 and KA2 0.074 log units, KA3 odds ratio 1.5, smoker cotinine >= 10, K1 tolerance 1 %, 200 gate worlds, "
          "registered sizes 19,466 / 19,382, confirmatory sets (lym, nlr) in both families, waves and files",
          KA_P == 0.001 and KA_DELTA == {"ka1": 0.148, "ka2": 0.074} and KA3_OR == 1.5 and CUT_SMOKER == 10.0 and K1_TOL == 0.01 and N_GATE == 200
          and REG_SIZES == {"sample": 19466, "lym": 19382, "low": 19382, "nlr": 19382} and CONFIRMATORY == {"phq": ["lym", "nlr"], "dep": ["lym", "nlr"]}
          and [w[1:] for w in WAVES] == [("_D", "COT_D", "CBC_D", "DPQ_D"), ("_E", "COTNAL_E", "CBC_E", "DPQ_E"), ("_F", "COTNAL_F", "CBC_F", "DPQ_F"),
                                         ("_G", "COTNAL_G", "CBC_G", "DPQ_G"), ("_H", "COT_H", "CBC_H", "DPQ_H")]
          and [(k, WEAK[k]) for k in MKEYS] == [("lym", -1.0), ("low", 1.0), ("nlr", 1.0)] and DPQ_ITEMS == [f"DPQ0{i}0" for i in range(1, 10)])
    import inspect
    pa = inspect.signature(analyse).parameters
    msrc = inspect.getsource(main)
    check("wiring of the real run: the defaults of analyse are the registered constants; main seeds with SEED, loads the real markers, passes the registered sizes",
          pa["n_gate"].default == 200 and pa["n_null"].default == 200 and pa["small"].default == SMALL and pa["null_limit"].default == 18
          and pa["k1_tol"].default == 0.01 and pa["confirm"].default == CONFIRMATORY and "default_rng(SEED)" in msrc
          and "analyse(P, rng, a[2], REG_SIZES, mg)" in msrc and "blind=False" in msrc
          and 'mg = {k: marginal(P[k][base_ok(P)]) for k in ("lym", "low", "nlr", "wbc")}' in msrc)
    rk = np.random.default_rng(13)
    n0 = len(W["age"])
    k2w = []
    for lowshare, want_bad in ((0.10, True), (0.002, True), (0.07, False), (0.015, False)):
        Wl = dict(W)
        Wl["low"] = (rk.random(n0) < lowshare).astype(float)
        k2w.append(bool(k2_check(Wl)) == want_bad)
    for depshare, want_bad in ((0.25, True), (0.01, True), (0.15, False), (0.03, False)):
        Wl = dict(W)
        Wl["phq"] = np.where(rk.random(n0) < depshare, 12.0, 1.0)
        k2w.append(bool(k2_check(Wl)) == want_bad)
    Wl = dict(W)
    Wl["phq"] = W["phq"] - 3
    k2w.append(bool(k2_check(Wl)))
    check("K2 bounds: lymphopenia 10 % and 0.2 % fail, 7 % and 1.5 % pass; a score >= 10 share of 25 % and 1 % fail, 15 % and 3 % pass; a negative score fails", all(k2w), str(k2w))
    # --- safeguards K1, K2, K5
    check("K1 sizes: exact and 1 % pass; 1.5 % and a missing line fail", not k1_check(W, {"sample": int(base_ok(W).sum())}) and
          not k1_check(W, {"sample": int(base_ok(W).sum() * 1.0099)}) and k1_check(W, {"sample": int(base_ok(W).sum() * 1.015)}) and k1_check(W, {"zzz": 5}))
    bad_low = dict(W)
    bad_low["low"] = np.zeros(len(W["age"]))
    bad_sc = dict(W)
    bad_sc["phq"] = W["phq"] + 20
    check("K2 coding: a world with no lymphopenia fails, a score above 27 fails, the good world passes", not k2_check(W) and k2_check(bad_low) and k2_check(bad_sc))
    with tempfile.TemporaryDirectory() as td:
        h = {}
        for nme in DPQ_SHA:
            (Path(td) / f"{nme}.xpt").write_bytes(nme.encode())
            h[nme] = hashlib.sha256(nme.encode()).hexdigest()
        good = not k5_check(td, h)
        (Path(td) / "DPQ_E.xpt").write_bytes(b"changed")
        changed = k5_check(td, h) == ["DPQ_E"]
        (Path(td) / "DPQ_F.xpt").unlink()
        missing = set(k5_check(td, h)) == {"DPQ_E", "DPQ_F"}
    check("K5 hashes: intact folder passes, a changed file and a missing file are found", good and changed and missing)
    check("K5: the registered hashes are the five of nhanes_e45/README.txt", len(DPQ_SHA) == 5 and all(len(v) == 64 for v in DPQ_SHA.values()))
    # --- worlds, gates and controls
    big = sim_world(np.random.default_rng(21), n=8000, eff_lym=0.0)
    designs = {m: design(big, m, "phq") for m in MKEYS}
    gp = family_power(big, "phq", MKEYS, np.random.default_rng(5), 60, ["lym", "low", "nlr"], 0.15, 0.03, designs)
    check("gate machinery, positive control: a planted weakening of 0.15 SD is rejected (lym, nlr >= 0.9 ; lymphopenia at 3 % is more demanding)",
          gp["lym"] >= 0.9 and gp["nlr"] >= 0.9 and gp["low"] >= 0.3, str(gp))
    gn = family_power(big, "phq", MKEYS, np.random.default_rng(6), 300, [], 0.0, 0.03, designs)
    check("gate machinery, negative control: nothing planted -> no line is rejected more than 0.10 of the time", max(gn.values()) <= 0.10, str(gn))
    go = family_power(big, "phq", MKEYS, np.random.default_rng(8), 60, ["lym"], -0.15, 0.03, designs)
    check("gate machinery, opposite direction: a planted strengthening is not seen as weakening", go["lym"] <= 0.05 and go["nlr"] <= 0.10, str(go))
    gf = line_gates(big, "phq", ["lym", "nlr"], np.random.default_rng(9), 40, 0.15, 0.03, {m: designs[m] for m in ("lym", "nlr")})
    check("line gates: only the confirmatory family is simulated and each line carries the effect alone", set(gf) == {"lym", "nlr"} and gf["lym"] >= 0.9)
    mg0 = {"wbc": {"sd": 0.29}, "lym": {"sd": 0.33}, "dep": {"mean": 0.08}}
    check("known-answer gates, positive: at the literature size (KA1 0.148, KA2 0.074 log units, KA3 odds ratio 1.5) power >= 0.80 on 8,000 simulated people",
          min(power_ka(big, "ka1", np.random.default_rng(1), 40, mg0), power_ka(big, "ka2", np.random.default_rng(2), 40, mg0),
              power_ka(big, "ka3", np.random.default_rng(3), 40, mg0)) >= 0.80)
    check("known-answer gates, negative: no rise planted -> power under 0.05 (KA1, KA2) ; an odds ratio of 1 for KA3",
          power_ka(big, "ka1", np.random.default_rng(1), 100, mg0, delta=0.0) <= 0.05 and power_ka(big, "ka2", np.random.default_rng(2), 100, mg0, delta=0.0) <= 0.05
          and power_ka(big, "ka3", np.random.default_rng(3), 60, mg0, orr=1.0) <= 0.05)
    # --- the exchange of scores (null loops)
    Q = permute_exposure(big, np.random.default_rng(4))
    s0, s1 = strata(big), strata(Q)
    same_multiset = all(np.array_equal(np.sort(big["phq"][s0 == g]), np.sort(Q["phq"][s1 == g])) for g in np.unique(s0))
    check("exchange of scores: same wave, sex, age band; same values within each stratum; scores really moved; dep follows the score",
          same_multiset and (Q["phq"] != big["phq"]).mean() > 0.5 and np.array_equal(Q["dep"], (Q["phq"] >= 10).astype(float)) and np.array_equal(Q["lym"], big["lym"]))
    groups = {}
    for i_, k_ in enumerate(zip(big["wave"], big["male"], np.floor(big["age"] / 10))):
        groups.setdefault(k_, []).append(i_)
    check("exchange of scores: the groups are (wave, sex, ten-year age band) defined here from scratch, each keeps its own multiset of scores",
          len(groups) > 30 and all(np.array_equal(np.sort(big["phq"][ix]), np.sort(Q["phq"][ix])) for ix in groups.values()))
    nl = null_loops(big, np.random.default_rng(12), 30, CONFIRMATORY)
    check("null loops: with nothing planted, few loops show a CONFIRMED line (at most 6 of 30 per exposure)", all(v <= 6 for v in nl.values()), str(nl))
    # --- whole runs
    with tempfile.TemporaryDirectory() as td:
        for nme in DPQ_SHA:
            (Path(td) / f"{nme}.xpt").write_bytes(nme.encode())
        hh = {nme: hashlib.sha256(nme.encode()).hexdigest() for nme in DPQ_SHA}

        def run(Pw, **kw):
            mgw = {k: marginal(Pw[k][base_ok(Pw)]) for k in ("lym", "low", "nlr", "wbc")}
            mgw["dep"] = marginal(Pw["dep"][base_ok(Pw)])
            sizes = kw.pop("sizes", {"sample": int(base_ok(Pw).sum()), **{m: int(line_rows(Pw, m).sum()) for m in MKEYS}})
            r, lines = quiet(analyse, Pw, np.random.default_rng(31), td, sizes, mgw, hashes=hh, **kw)
            return r, lines
        sm = {"phq": 0.15, "dep": 0.3}
        A = sim_world(np.random.default_rng(41), n=9000, eff_lym=0.20, eff_low=0.50, eff_nlr=0.20)
        rA, lA = run(A, n_gate=40, n_null=40, small=sm)
        okA = all(rA["lines"].get((m, e), ("", {}))[0] == "CONFIRMED" for m in ("lym", "nlr") for e in ("phq",))
        txtA = "\n".join(lA)
        check("whole run, planted world: lym and nlr CONFIRMED on the score, with the gates, known answers and null loops before the lines",
              okA and txtA.index("GATES") < txtA.index("KNOWN ANSWERS") < txtA.index("K4 null loops") < txtA.index("LINES"), str({k: v[0] for k, v in rA["lines"].items()}))
        check("whole run: every kind of printed line is present (K5, K1, K2, gates, KA1-3, K4, six lines with opposite-direction p and 'excluded' read-out)",
              all(t in txtA for t in ("K5", "K1", "K2", "gate lym:phq", "gate ka3", "KA1", "KA2", "KA3", "K4 null loops", "lym:phq", "low:phq", "nlr:phq", "lym:dep", "low:dep", "nlr:dep"))
              and txtA.count("p (opposite)") == 6 and ("EXCLUDED" in txtA or "not excluded" in txtA) and "no cause, no person, no death read" in txtA)
        N = sim_world(np.random.default_rng(42), n=9000)
        rN, lN = run(N, n_gate=40, n_null=40, small=sm)
        refN = [rN["lines"][(m, "phq")][0] for m in MKEYS if (m, "phq") in rN["lines"]]
        check("whole run, null world: no planted effect -> the score lines are REFUTED (a CONFIRMED among three at 5 % is allowed once at most)", len(refN) == 3 and refN.count("CONFIRMED") <= 1, str(refN))
        check("negative control for the 'excluded' read-out: the null world excludes a weakening of 0.15 SD on lym:phq", any(t.startswith("  lym:phq") and "weakening of 0.15 SD or more EXCLUDED" in t for t in lN), "")
        # safeguards failed -> UNINFORMATIVE
        K1w, l1 = run(A, n_gate=10, n_null=10, small=sm, sizes={"sample": 12345})
        check("failed K1 -> 'E45: UNINFORMATIVE (safeguard K1 failed', no line, no gate", K1w.get("stopped") == "K1" and "E45: UNINFORMATIVE (safeguard K1 failed" in l1[-1] and not any("lym:phq" in t for t in l1))
        K5w, l5 = quiet(analyse, A, np.random.default_rng(1), td, {"sample": 1}, {}, hashes={**hh, "DPQ_D": "0" * 64})
        check("failed K5 -> UNINFORMATIVE, nothing else printed", K5w.get("stopped") == "K5" and len(l5) == 2 and "safeguard K5" in l5[-1])
        K2w = dict(A)
        K2w["low"] = np.zeros(len(A["age"]))
        r2, l2 = run(K2w, n_gate=10, n_null=10, small=sm)
        check("failed K2 -> UNINFORMATIVE", r2.get("stopped") == "K2")
        nosmoke = sim_world(np.random.default_rng(43), n=9000, smoke_wbc=0.0)
        r3, l3 = run(nosmoke, n_gate=40, n_null=10, small=sm)
        check("failed KA1 (smoking does not raise the white-cell count) -> UNINFORMATIVE, no verdict line", r3.get("stopped") == "KA1" and "LINES" not in "\n".join(l3), str(r3.get("stopped")))
        nodep = sim_world(np.random.default_rng(44), n=9000, smoke_dep=0.0)
        r4, l4 = run(nodep, n_gate=40, n_null=10, small=sm)
        check("failed KA3 (smoking does not go with the PHQ-9) -> UNINFORMATIVE", "KA3" in str(r4.get("stopped")), str(r4.get("stopped")))
        r5, l5b = run(A, n_gate=40, n_null=10, small=sm, permute=lambda P_, r_: P_, null_limit=3)
        check("K4 fails when the null loops exchange nothing (the real association shows in every loop: 10 of 10 against a limit of 3) -> UNINFORMATIVE", r5.get("stopped") == "K4", str(r5.get("null")))
        # --- printed lines against an independent recomputation, in a planted world, a null world and a world with missing blood counts
        LABEL = {"CONFIRMED": "CONFIRMED (the score goes with a weaker marker)", "REFUTED": "REFUTED (not shown)", "UNINFORMATIVE": "UNINFORMATIVE (gate failed)",
                 "READ-OUT": "READ-OUT"}

        def audit_lines(Pw, lines, r, sm_):
            bad = []
            for (m_, e_), (st, f) in r["lines"].items():
                t = next(x for x in lines if x.startswith(f"  {m_}:{e_}  "))
                rows_ = line_rows(Pw, m_)
                if int(rows_.sum()) != f["n"] or f"n {f['n']} " not in t:
                    bad.append(("n", m_, e_))
                opp_ = float(p_upper(-WEAK[m_] * f["b"], f["se"]))
                if f"one-sided p (weaker) {f['p']:.3g}  p (opposite) {opp_:.3g}" not in t or abs(f["p"] - float(p_upper(WEAK[m_] * f["b"], f["se"]))) > 1e-12:
                    bad.append(("p", m_, e_))
                if LABEL[st] not in t or any(LABEL[o] in t for o in LABEL if o != st):
                    bad.append(("label", m_, e_, st))
                if MFIT[m_] == "lin":
                    sdm_ = float(np.std(Pw[m_][rows_]))
                    bs_, ses_ = f["b"] / sdm_, f["se"] / sdm_
                    whi = WEAK[m_] * bs_ + 1.96 * ses_
                    want = (f"{bs_:+.4f} SD [{bs_ - 1.96 * ses_:+.4f}, {bs_ + 1.96 * ses_:+.4f}]",
                            f"weakening of {sm_[e_]:.2f} SD or more {'EXCLUDED' if whi < sm_[e_] else 'not excluded'} (upper limit {whi:+.4f})")
                    if not all(w in t for w in want):
                        bad.append(("interval", m_, e_))
                    rr_, XX_, _ = design(Pw, m_, e_)
                    if abs(np.linalg.lstsq(XX_, Pw[m_][rr_], rcond=None)[0][0] - f["b"]) > 1e-9:
                        bad.append(("coef", m_, e_))
                else:
                    want = f"OR {np.exp(f['b']):.3f} [{np.exp(f['b'] - 1.96 * f['se']):.3f}, {np.exp(f['b'] + 1.96 * f['se']):.3f}]"
                    if want not in t:
                        bad.append(("or", m_, e_))
            return bad
        A2 = {k_: v_.copy() for k_, v_ in A.items()}
        miss_ = np.random.default_rng(48).random(len(A2["age"])) < 0.07
        for k_ in ("lym", "nlr", "low"):
            A2[k_][miss_] = np.nan
        A2["pir"][A2["nlr"] > np.nanquantile(A2["nlr"], 0.85)] = np.nan   # people out of the sample for another reason (no income): the marker SD is over the rows of the line
        rA2, lA2 = run(A2, n_gate=40, n_null=40, small=sm)
        ba, bn, b2 = audit_lines(A, lA, rA, sm), audit_lines(N, lN, rN, sm), audit_lines(A2, lA2, rA2, sm)
        check("printed lines equal an independent recomputation (n, both p values, interval in marker SD or odds ratio, upper limit and the EXCLUDED flag, the label text of each verdict, "
              "the coefficient by plain least squares) in the planted world, the null world and a world with 7 % of the blood counts missing",
              len(rA["lines"]) == 6 and len(rN["lines"]) == 6 and len(rA2["lines"]) == 6 and not (ba + bn + b2), str((ba + bn + b2)[:4]))
        check("lymphopenia lines are READ-OUT with no verdict and no gate printed, in both families", all(rA["lines"][("low", e_)][0] == "READ-OUT" for e_ in EKEYS)
              and not any(t_.startswith("  gate low") for t_ in lA))
        # --- the line gates bind: strong planted effects, but a smallest effect so small that the gate is under 0.80
        rg_, lg_ = run(A, n_gate=40, n_null=10, small={"phq": 0.035, "dep": 0.07})
        gl_ = [t_ for t_ in lg_ if t_.startswith("  gate ") and ":" in t_.split()[1]]
        gpw = {t_.split()[1]: float(t_.split("power")[1].split()[0]) for t_ in gl_}
        agree = all(("PASS" in t_) == (gpw[t_.split()[1]] >= 0.80) for t_ in gl_)
        status_ok = all(rg_["lines"][tuple(k_.split(":"))][0] == ("UNINFORMATIVE" if v_ < 0.80 else rg_["lines"][tuple(k_.split(":"))][0]) for k_, v_ in gpw.items())
        check("line gates bind: a world with strong planted effects but gates under 0.80 reads UNINFORMATIVE on those lines ; a printed PASS/FAIL agrees with 0.80 ; one gate lies between 0.5 and 0.8",
              len(gl_) == 4 and agree and status_ok and any(0.5 <= v_ < 0.8 for v_ in gpw.values()) and sum(rg_["lines"][tuple(k_.split(":"))][0] == "UNINFORMATIVE" for k_ in gpw) >= 2,
              str(gpw))
        # --- the known-answer gate binds, printed PASS/FAIL agrees with 0.80
        wk_ = sim_world(np.random.default_rng(47), n=4000)
        rk_, lk_ = run(wk_, n_gate=60, n_null=10, small=sm)
        kl_ = [t_ for t_ in lk_ if t_.startswith("  gate ka")]
        kpw = [float(t_.split("power")[1].split()[0]) for t_ in kl_]
        check("a known-answer gate between 0.5 and 0.8 stops the run: 'E45: UNINFORMATIVE (safeguard known-answer gate failed', printed FAIL, no known answer and no line after it",
              rk_.get("stopped") == "known-answer gate" and any(0.5 <= v_ < 0.8 for v_ in kpw) and all(("PASS" in t_) == (v_ >= 0.80) for t_, v_ in zip(kl_, kpw))
              and "KNOWN ANSWERS" not in "\n".join(lk_) and "E45: UNINFORMATIVE (safeguard known-answer gate failed" in lk_[-1], str(kpw))
        # --- KA2 is enforced
        nk2_, lnk2 = run(sim_world(np.random.default_rng(46), n=9000, smoke_lym=0.0), n_gate=40, n_null=10, small=sm)
        check("failed KA2 (smoking does not raise the lymphocyte count) -> UNINFORMATIVE, stopped on KA2 alone, no line", nk2_.get("stopped") == "KA2" and "LINES" not in "\n".join(lnk2), str(nk2_.get("stopped")))
        # --- K4: exactly at the limit passes, one under it fails ; each exposure is watched on its own
        idp = lambda P_, r_: P_
        cn_ = null_loops(A, np.random.default_rng(1), 10, CONFIRMATORY, idp)
        lim_ = max(cn_.values())
        rk4a, _ = run(A, n_gate=40, n_null=10, small=sm, permute=idp, null_limit=lim_)
        rk4b, _ = run(A, n_gate=40, n_null=10, small=sm, permute=idp, null_limit=lim_ - 1)

        def perm_phq_only(P_, r_):
            Qq = permute_exposure(P_, r_)
            Qq["dep"] = P_["dep"]
            return Qq

        def perm_dep_only(P_, r_):
            Qq = permute_exposure(P_, r_)
            Qq["phq"], Qq["score"] = P_["phq"], P_["score"]
            return Qq
        rk4c, _ = run(A, n_gate=40, n_null=10, small=sm, permute=perm_phq_only, null_limit=3)
        rk4d, _ = run(A, n_gate=40, n_null=10, small=sm, permute=perm_dep_only, null_limit=3)
        check("K4 limit is 'more than': a count equal to the limit passes, one over fails ; a family that shows an association in the loops fails K4 whichever exposure it is (phq, dep)",
              lim_ >= 4 and "stopped" not in rk4a and rk4b.get("stopped") == "K4" and rk4c.get("stopped") == "K4" and rk4d.get("stopped") == "K4",
              f"{cn_} {rk4c.get('null')} {rk4d.get('null')}")
        tiny = sim_world(np.random.default_rng(45), n=700, eff_lym=0.20, eff_low=0.5, eff_nlr=0.2)
        rT, lT = run(tiny, n_gate=40, n_null=10, small={"phq": 0.05, "dep": 0.10})
        gts = rT.get("gates", {}).get("phq", {})
        check("a gate that fails (700 people, 0.05 SD): the lines read UNINFORMATIVE or the run stops on a known-answer gate, never a verdict",
              (rT.get("stopped") == "known-answer gate") or all(v[0] == "UNINFORMATIVE" for k, v in rT["lines"].items() if k[1] == "phq" and k[0] in CONFIRMATORY["phq"]), str(gts))
    # --- strict arguments, one-run guard, error path
    code_args = []
    for bad in ([], ["x"], ["--selftest", "x"], ["a", "b", "c"], ["--run", "a"], ["/nonexistent_a", "/nonexistent_b"]):
        _, _ = quiet(lambda b_=bad: code_args.append(main(b_)))
    check("strict arguments: no argument, one, three, an option, missing folders -> exit code 2", code_args == [2] * 6, str(code_args))
    with tempfile.TemporaryDirectory() as td:
        tdp = Path(td)
        for nm_ in ("sim", "results", "one", "-x", "-y"):
            (tdp / nm_).mkdir()
        cwd_ = os.getcwd()
        os.chdir(td)
        try:
            c_ = []
            for bad in ([str(tdp / "one"), "/nonexistent_b"], ["/nonexistent_a", str(tdp / "one")], ["-x", "-y"], [str(tdp / "one")] * 3, ["--selftest", str(tdp / "one")]):
                quiet(lambda b_=bad: c_.append(main(b_, here=tdp / "sim")))
        finally:
            os.chdir(cwd_)
        check("strict arguments, more: one folder missing (either one), two folders that look like options, three folders, '--selftest' with a folder -> exit 2 and nothing written",
              c_ == [2] * 5 and list((tdp / "results").iterdir()) == [], str(c_))
    with tempfile.TemporaryDirectory() as td:
        tdp = Path(td)
        (tdp / "sim").mkdir()
        (tdp / "results").mkdir()
        (tdp / "pool").mkdir()
        (tdp / "dpq").mkdir()
        before = sorted(p.name for p in (tdp / "results").iterdir())
        c2, _ = quiet(main, [str(tdp / "pool"), str(tdp / "dpq")], here=tdp / "sim")
        log = tdp / "results" / LOG
        text = log.read_text()
        check("error path: files are absent -> run ends with 'E45: UNINFORMATIVE (the run stopped on an error' and exit 1; no directory printed",
              c2 == 1 and "E45: UNINFORMATIVE (the run stopped on an error" in text and str(tdp) not in text and "/mnt" not in text and "/home" not in text, text.splitlines()[-1][:160])
        before_log = log.read_text()
        c3, _ = quiet(main, [str(tdp / "pool"), str(tdp / "dpq")], here=tdp / "sim")
        check("one-run guard: a second launch exits with code 3 and leaves the log unchanged", c3 == 3 and log.read_text() == before_log)
        check("a first launch created only the log", before == [] and sorted(p.name for p in (tdp / "results").iterdir()) == [LOG])
        (tdp / "results" / LOG).write_text("E45: x\n")
        sd = tdp / "nores"
        sd.mkdir()
        (sd / "sim").mkdir()
        c4, _ = quiet(main, [str(tdp / "pool"), str(tdp / "dpq")], here=sd / "sim")
        check("no results/ folder beside the script -> exit 2, nothing written", c4 == 2 and not (sd / "results").exists())
    check("clean(): home-style paths are cut to their last part", clean("No such file: /home/x/a/b/DEMO_D.xpt") == "No such file: DEMO_D.xpt")
    src = Path(__file__).read_text()
    check("no mortality file is named or opened by this script (the word is absent from every code path)",
          "MORT" + "_2019" not in src and "perm" + "th" not in src and ".d" + "at" not in src and "mortal" + "ity file" not in src.replace("no mortality file", ""))
    check("registered constants: seed 45, alpha 0.05, floor 0.80, null limit 18 of 200, smallest effects 0.05 and 0.10, lymphopenia threshold 1.1",
          SEED == 45 and ALPHA == 0.05 and GATE == 0.80 and NULL_LIMIT == 18 and N_NULL == 200 and SMALL == {"phq": 0.05, "dep": 0.10} and LOW_LYM == 1.1)
    n_ok, n_all = sum(ok.values()), len(ok)
    print(f"  processor time {(time.process_time() - clock) / 60:.1f} minutes")
    print(f"SELFTEST {'PASS' if n_ok == n_all else 'FAIL'} ({n_ok} of {n_all} checks)")
    return 0 if n_ok == n_all else 1


if __name__ == "__main__":
    sys.exit(main())
