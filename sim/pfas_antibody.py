#!/usr/bin/env python3
"""E44 -- serum PFAS against vaccine- and infection-derived antibody (link b, FUNCTION, not counts), NHANES.

Pre-registration: protocol/PREREG-E44-pfas-vaccine-antibody.md

NHANES 1999-2000, 2003-2004, 2005-2012, unweighted, people aged 12 to 49 with a serum PFAS measure and an antibody
measure. Exposure: the sum of PFOS, PFOA, PFHxS and PFNA (the four of the EFSA 2020 group), in log, plus each alone
(read-out). Outcomes: rubella IgG (log IU/mL, among seropositive people, 1999-2000 and 2003-2004) and anti-HBs
seropositivity (yes/no, 1999-2012). Confirmatory lines: 12-49 pooled; 12-19 and 20-49 are read-outs. Adjustment: age, age squared, sex, race/ethnicity,
body-mass index, serum cotinine (log), survey wave, birth-era indicators.

NO CLAIM ABOUT A PERSON: nothing here is a diagnosis, a screening, a vaccination advice or a treatment.
Written by a language model; not reviewed by a human.

Usage:  python3 -P sim/pfas_antibody.py --selftest
        python3 -P sim/pfas_antibody.py --preflight POOL E44DIR  (rule P0: simulated antibodies on the real design; the
                                                                   antibody values are replaced by a "known" flag at load)
        python3 -P sim/pfas_antibody.py POOL E44DIR              (one run ; POOL = the survey .xpt files, E44DIR = the
                                                                   files downloaded for this test)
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
from scipy.stats import binom, norm  # noqa: E402

warnings.filterwarnings("ignore")

HERE = Path(__file__).resolve().parent
LOG = "pfas_antibody_log.txt"
OUT = []
SEED = 44
ALPHA = 0.05                    # one-sided, Holm across the registered confirmatory lines
KA_P = 0.01                     # known answer: one-sided p under this, in the known direction
GATE = 0.80                     # power floor of every gate
N_GATE = 400                    # simulated worlds per gate
N_NULL = 200                    # permutation loops
LN2 = float(np.log(2.0))
RUB_CUT = 10.0                  # IU/mL: the assay's own cut-off standard (LAB19 documentation): seropositive at 10 or more
CUT_ADULT = (20, 50)            # ages 20-49
CUT_TEEN = (12, 20)             # ages 12-19

# effect sizes (per doubling of the exposure) used by the gates; sources in the pre-registration, section 3
STEIN = 0.867                   # Stein et al. 2016, doi 10.1038/pr.2015.213: PFOS doubling -> rubella antibody -13.3 % (12-19 y, seropositive)
D_KA = float(np.log(STEIN))     # known answer, planted in its gate
D_RU = float(np.log(1 - 0.133 / 2))   # smallest effect worth knowing, rubella in adults: half of Stein's (-6.65 % per doubling)
D_HB = float(np.log(0.90))      # smallest effect worth knowing, anti-HBs: odds of seropositivity x 0.90 per doubling

# wave: (label, file suffix, PFAS file, PFAS columns pfos/pfoa/pfhxs/pfna, cotinine file, rubella file, anti-HBs file, mid-year)
WAVES = [("1999-2000", "", "SSPFC_A", ("SPFOS", "SPFOA", "SPFHS", "SPFNA"), "LAB06", "LAB19", "L02HBS", 2000.0),
         ("2003-2004", "_C", "L24PFC_C", ("LBXPFOS", "LBXPFOA", "LBXPFHS", "LBXPFNA"), "L06COT_C", "L19_C", "L02HBS_C", 2004.0),
         ("2005-2006", "_D", "PFC_D", ("LBXPFOS", "LBXPFOA", "LBXPFHS", "LBXPFNA"), "COT_D", None, "HEPB_S_D", 2006.0),
         ("2007-2008", "_E", "PFC_E", ("LBXPFOS", "LBXPFOA", "LBXPFHS", "LBXPFNA"), "COTNAL_E", None, "HEPB_S_E", 2008.0),
         ("2009-2010", "_F", "PFC_F", ("LBXPFOS", "LBXPFOA", "LBXPFHS", "LBXPFNA"), "COTNAL_F", None, "HEPB_S_F", 2010.0),
         ("2011-2012", "_G", "PFC_G", ("LBXPFOS", "LBXPFOA", "LBXPFHS", "LBXPFNA"), "COTNAL_G", None, "HEPB_S_G", 2012.0)]

EXPOS = [("sum", "sum of PFOS+PFOA+PFHxS+PFNA"), ("pfos", "PFOS"), ("pfoa", "PFOA"), ("pfhs", "PFHxS"), ("pfna", "PFNA")]
EKEYS = [k for k, _ in EXPOS]
ENAME = dict(EXPOS)
CUT_ALL = (12, 50)
STRATA = [("ru_all", "rubella IgG, seropositive, 12-49 y", "ru", CUT_ALL), ("hb_all", "anti-HBs seropositive, 12-49 y", "hb", CUT_ALL),
          ("ru_teen", "rubella IgG, seropositive, 12-19 y", "ru", CUT_TEEN), ("ru_adult", "rubella IgG, seropositive, 20-49 y", "ru", CUT_ADULT),
          ("hb_teen", "anti-HBs seropositive, 12-19 y", "hb", CUT_TEEN), ("hb_adult", "anti-HBs seropositive, 20-49 y", "hb", CUT_ADULT)]
SKEYS = [k for k, _, _, _ in STRATA]
SNAME = {k: n for k, n, _, _ in STRATA}
SKIND = {k: o for k, _, o, _ in STRATA}
SAGE = {k: a for k, _, _, a in STRATA}
CONFIRMATORY = [("ru_all", "sum"), ("hb_all", "sum")]      # the Holm family (pooled 12-49 after P0 showed the split lines under the floor)
KA_LINE = ("ru_teen", "pfos")                                                     # known answer: Stein 2016
D_PLANT = {"ru_all": D_RU, "ru_adult": D_RU, "hb_all": D_HB, "hb_teen": D_HB, "hb_adult": D_HB}

# line sizes fixed by the power preflight (people with the covariates, the exposure and the antibody; rubella: seropositive only).
# The run stops UNINFORMATIVE if any size differs (the files are fixed ; a difference means other files or a loader fault).
REG_SIZES = {"ru_all:sum": 2143, "ru_all:pfos": 2143, "ru_all:pfoa": 2143, "ru_all:pfhs": 2143, "ru_all:pfna": 2143, "hb_all:sum": 7376, "hb_all:pfos": 7376, "hb_all:pfoa": 7376, "hb_all:pfhs": 7376, "hb_all:pfna": 7376, "ru_teen:sum": 1082, "ru_teen:pfos": 1082, "ru_teen:pfoa": 1082, "ru_teen:pfhs": 1082, "ru_teen:pfna": 1082, "ru_adult:sum": 1061, "ru_adult:pfos": 1061, "ru_adult:pfoa": 1061, "ru_adult:pfhs": 1061, "ru_adult:pfna": 1061, "hb_teen:sum": 2807, "hb_teen:pfos": 2807, "hb_teen:pfoa": 2807, "hb_teen:pfhs": 2807, "hb_teen:pfna": 2807, "hb_adult:sum": 4569, "hb_adult:pfos": 4569, "hb_adult:pfoa": 4569, "hb_adult:pfhs": 4569, "hb_adult:pfna": 4569}      # from power_preflight.txt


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


def _get(dirs, name, cols):
    import pandas as pd
    if name is None:
        return pd.DataFrame(columns=cols, dtype=float)
    last = None
    for d in dirs:
        p = Path(d) / f"{name}.xpt"
        try:
            return READ["xpt"](p).reindex(columns=cols)
        except FileNotFoundError as e:
            last = e
    raise last


def _pos_log(v):
    """log of a measured concentration ; a stored zero (about 5e-79 in transport files) or a negative is missing"""
    v = np.asarray(v, float)
    ok = v > 1e-6
    return np.where(ok, np.log(np.where(ok, v, 1.0)), np.nan)


def load(pool, e44dir, blind=False):
    """people and columns. blind=True: antibody values are replaced by 1.0 where known (NaN otherwise) and the marginal
    summaries of each antibody alone are returned apart, so nothing can set an antibody against a PFAS (P0)."""
    import pandas as pd
    dirs = [e44dir, pool]
    rows = []
    for i, (label, suf, pfc, pcols, cot, rub, hbs, mid) in enumerate(WAVES):
        de = _get(dirs, f"DEMO{suf}", ["RIDAGEYR", "RIAGENDR", "RIDSTATR", "RIDRETH1"])
        x = pd.DataFrame({"wave": float(i), "mid": mid, "age": de["RIDAGEYR"], "male": (de["RIAGENDR"] == 1).astype(float),
                          "exam": de["RIDSTATR"], "race": de["RIDRETH1"]}, index=de.index)
        x["bmi"] = _get(dirs, f"BMX{suf}", ["BMXBMI"])["BMXBMI"].reindex(x.index)
        x["cot"] = _get(dirs, cot, ["LBXCOT"])["LBXCOT"].reindex(x.index)
        p = _get(dirs, pfc, list(pcols)).reindex(x.index)
        for k, c in zip(("pfos", "pfoa", "pfhs", "pfna"), pcols):
            x[k + "_raw"] = p[c]
        x["rub_raw"] = _get(dirs, rub, ["LBDRUIU"])["LBDRUIU"].reindex(x.index) if rub else np.nan
        x["hbs_raw"] = _get(dirs, hbs, ["LBXHBS"])["LBXHBS"].reindex(x.index)
        rows.append(x)
    df = pd.concat(rows)
    df = df[~df.index.duplicated()]
    df = df[(df["age"] >= 12) & (df["age"] < 50) & (df["exam"] == 2)]
    P = {"seqn": df.index.to_numpy(float), "wave": df["wave"].to_numpy(float), "age": df["age"].to_numpy(float),
         "male": df["male"].to_numpy(float), "race": df["race"].to_numpy(float), "bmi": df["bmi"].to_numpy(float),
         "lcot": _pos_log(df["cot"]), "birth": (df["mid"] - df["age"] - 0.5).to_numpy(float)}
    raw = {k: df[k + "_raw"].to_numpy(float) for k in ("pfos", "pfoa", "pfhs", "pfna")}
    ok = np.all([raw[k] > 1e-6 for k in raw], axis=0)
    for k in raw:
        P[k] = _pos_log(raw[k])
    P["sum"] = np.where(ok, np.log(np.where(ok, raw["pfos"] + raw["pfoa"] + raw["pfhs"] + raw["pfna"], 1.0)), np.nan)
    rub = df["rub_raw"].to_numpy(float)
    P["rub"] = rub                                            # IU/mL
    hbs = df["hbs_raw"].to_numpy(float)
    P["hbs"] = np.where(hbs == 1, 1.0, np.where(hbs == 2, 0.0, np.nan))      # 1 positive, 2 negative ; 3 (indeterminate) missing
    if not blind:
        return P, None
    margins = {}
    for s in SKEYS:
        sel = stratum_people(P, s) & base_ok(P)
        if SKIND[s] == "ru":
            r = rub[sel]
            r = r[np.isfinite(r) & (r >= 1e-6)]
            pos = r >= RUB_CUT
            lr = np.log(r[pos])
            margins[s] = {"n_known": int(r.size), "prev": float(pos.mean()), "sd": float(lr.std(ddof=1)), "mean": float(lr.mean())}
        else:
            h = P["hbs"][sel]
            h = h[np.isfinite(h)]
            margins[s] = {"n_known": int(h.size), "prev": float(h.mean())}
    P["rub"] = np.where(np.isfinite(rub) & (rub >= 1e-6), 1.0, np.nan)        # blind: a flag only ; positives assigned at random later
    P["hbs"] = np.where(np.isfinite(P["hbs"]), 1.0, np.nan)
    return P, margins


# ---------------------------------------------------------------- samples and design matrices
def base_ok(P):
    return (np.isfinite(P["age"]) & np.isfinite(P["male"]) & np.isfinite(P["bmi"]) & np.isfinite(P["lcot"]) & np.isfinite(P["wave"])
            & np.isfinite(P["race"]))


def stratum_people(P, s):
    lo, hi = SAGE[s]
    return (P["age"] >= lo) & (P["age"] < hi)


def stratum_rows(P, s, seropos=None):
    """people of a stratum: covariates known and the outcome known ; rubella: seropositive only (>= 10 IU/mL).
    seropos: in the blind preflight, the random seropositive flag replacing the real one."""
    ok = base_ok(P) & stratum_people(P, s)
    if SKIND[s] == "ru":
        if seropos is not None:
            return ok & np.isfinite(P["rub"]) & seropos
        return ok & np.isfinite(P["rub"]) & (P["rub"] >= RUB_CUT)
    return ok & np.isfinite(P["hbs"])


def line_rows(P, s, e, seropos=None):
    return stratum_rows(P, s, seropos) & np.isfinite(P[e])


def covariates(P, rows, kind):
    """age, age squared, sex, race/ethnicity indicators, body-mass index, log cotinine (standardised), wave indicators and
    birth-era indicators (rubella: born 1957 or later, 1983 or later ; anti-HBs: born 1991 or later). A column without
    variation in the rows is dropped."""
    n = int(rows.sum())
    age = (P["age"][rows] - 30.0) / 10.0
    cols = [np.ones(n), age, age ** 2, P["male"][rows], P["bmi"][rows] / 10.0]
    c = P["lcot"][rows]
    cols.append((c - c.mean()) / (c.std() or 1.0))
    for v in sorted(set(P["race"][rows]))[1:]:
        cols.append((P["race"][rows] == v).astype(float))
    for v in sorted(set(P["wave"][rows]))[1:]:
        cols.append((P["wave"][rows] == v).astype(float))
    b = P["birth"][rows]
    for cut in ((1957.0, 1983.0) if kind == "ru" else (1991.0,)):
        ind = (b >= cut).astype(float)
        if 0 < ind.sum() < n:
            cols.append(ind)
    return np.column_stack(cols)


def exposure(P, rows, e):
    """the exposure as it enters: (log value - mean) / SD over the line's people ; -> (z, sd)"""
    z = P[e][rows].astype(float)
    sd = z.std()
    return (z - z.mean()) / (sd or 1.0), float(sd)


def design(P, s, e, seropos=None):
    rows = line_rows(P, s, e, seropos)
    z, sd = exposure(P, rows, e)
    return rows, np.column_stack([z, covariates(P, rows, SKIND[s])]), sd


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
    """logistic regression by Newton ; -> (coefficient of the first column, model-based standard error). Column 1 = intercept."""
    y = np.asarray(y, float)
    beta = np.zeros(X.shape[1])
    m = min(max(y.mean(), 1e-6), 1 - 1e-6)
    beta[1] = np.log(m / (1 - m))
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


def p_lower(b, se):
    """one-sided p for 'the exposure goes with a LOWER antibody' (coefficient below 0)"""
    return float(norm.cdf(b / se)) if se > 0 else 1.0


def p_upper(b, se):
    return float(norm.sf(b / se)) if se > 0 else 1.0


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


def fit_line(P, s, e, y=None, rows_X=None, seropos=None):
    """one line. -> dict(b, se, n, p, sdf): b per SD of the log exposure"""
    rows, X, sd = rows_X or design(P, s, e, seropos)
    if y is None:
        y = np.log(P["rub"][rows]) if SKIND[s] == "ru" else P["hbs"][rows]
    b, se = logit_fit(X, y) if SKIND[s] == "hb" else ols_many(X, y)
    return {"b": float(b), "se": float(se), "n": int(rows.sum()), "p": p_lower(b, se), "sdf": sd}


def per_doubling(fit):
    """coefficient per doubling of the exposure and its 95 % limits (log scale for both outcomes)"""
    k = LN2 / fit["sdf"]
    return fit["b"] * k, (fit["b"] - 1.96 * fit["se"]) * k, (fit["b"] + 1.96 * fit["se"]) * k


def fmt_effect(s, fit):
    d, lo, hi = per_doubling(fit)
    if SKIND[s] == "ru":
        return f"{100 * (np.exp(d) - 1):+.1f} % [{100 * (np.exp(lo) - 1):+.1f}, {100 * (np.exp(hi) - 1):+.1f}] per doubling (titre)"
    return f"OR {np.exp(d):.3f} [{np.exp(lo):.3f}, {np.exp(hi):.3f}] per doubling (seropositivity)"


# ---------------------------------------------------------------- verdict rules
def line_verdicts(fits, gates, d_plant=None):
    """the confirmatory family. fits: {(s, e): fit}; gates: {(s, e): power}. A line whose gate failed keeps its place in the
    Holm count with p = 1 and reads UNINFORMATIVE. A line not rejected by Holm reads REFUTED if the effect planted in its gate
    (the smallest worth knowing) is excluded (one-sided test of 'effect as strong as the planted one', p < 0.05), else INCONCLUSIVE.
    -> {(s, e): verdict}"""
    d_plant = d_plant or D_PLANT
    keys = list(fits)
    ps = [fits[k]["p"] if gates.get(k, 0.0) >= GATE else 1.0 for k in keys]
    rej = dict(zip(keys, holm(ps)))
    out = {}
    for k in keys:
        if gates.get(k, 0.0) < GATE:
            out[k] = "UNINFORMATIVE"
        elif rej[k]:
            out[k] = "CONFIRMED"
        else:
            bs = d_plant[k[0]] / LN2 * fits[k]["sdf"]          # planted effect in coefficient-per-SD units
            out[k] = "REFUTED" if p_upper(fits[k]["b"] - bs, fits[k]["se"]) < ALPHA else "INCONCLUSIVE"
    return out


def ka_rule(b, se, gate):
    """known answer (Stein 2016): the exposure goes with LOWER antibody, one-sided p under KA_P ; gate below 0.80 -> UNINFORMATIVE"""
    if gate < GATE:
        return "UNINFORMATIVE"
    return "PASS" if (b < 0 and p_lower(b, se) < KA_P) else "FAIL"


def era_rule(k1, n1, k2, n2):
    """data-coding safeguard (expectation from vaccination policy, not a published number): anti-HBs seropositive more often at
    12-19 than at 20-49 ; one-sided two-proportion z, p under 0.001"""
    p1, p2 = k1 / n1, k2 / n2
    pp = (k1 + k2) / (n1 + n2)
    se = np.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2))
    z = (p1 - p2) / se if se > 0 else 0.0
    return "PASS" if (p1 > p2 and norm.sf(z) < 0.001) else "FAIL"


def null_limit(n):
    """largest count of loops with a CONFIRMED line still compatible with a family rate of 5 % (99th percentile)"""
    return int(binom.ppf(0.99, n, 0.05))


# ---------------------------------------------------------------- simulated outcomes on the real design (P0 and gates)
def solve_intercept(eta0, prev):
    lo, hi = -15.0, 15.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if (1 / (1 + np.exp(-(eta0 + mid)))).mean() > prev:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def sim_outcomes(P, s, rows, e, rng, n_w, d, prev, sd_y):
    """n_w simulated outcome vectors for rows: planted effect d (per doubling, log scale) on the exposure + noise.
    rubella: ln titre = d/ln2 * (x - mean) + sd_y N(0,1) ; anti-HBs: Bernoulli with logit = a + d/ln2 * (x - mean), a such that the mean is prev."""
    x = P[e][rows]
    x = x - x.mean()
    lin = d / LN2 * x
    if SKIND[s] == "ru":
        return lin[:, None] + sd_y * rng.standard_normal((x.size, n_w))
    a = solve_intercept(lin, prev)
    pr = 1 / (1 + np.exp(-(lin + a)))
    return (rng.random((x.size, n_w)) < pr[:, None]).astype(float)


def seropos_flag(P, s, prev, rng):
    """blind preflight: rubella seropositive status drawn at random with the marginal seroprevalence (independent of every exposure)"""
    return rng.random(P["age"].size) < prev


def line_p(P, s, e, rows_X, Y):
    """one-sided p values over simulated worlds (columns of Y)"""
    rows, X, sd = rows_X
    if SKIND[s] == "ru":
        b, se = ols_many(X, Y)
        return norm.cdf(b / np.where(se > 0, se, np.inf)), b, se
    bs, ses = [], []
    for j in range(Y.shape[1]):
        b, se = logit_fit(X, Y[:, j])
        bs.append(b)
        ses.append(se)
    b, se = np.array(bs), np.array(ses)
    return norm.cdf(b / np.where(se > 0, se, np.inf)), b, se


def family_power(P, rng, margins, n_w=N_GATE, d_plant=None, seropos=None, lines=None):
    """power of each confirmatory line under Holm, all lines planted at once (their own planted effect). margins: per stratum
    prevalence of seropositivity (and the SD of ln titre for rubella). -> {(s, e): power}"""
    d_plant = d_plant or D_PLANT
    lines = lines or CONFIRMATORY
    pm = {}
    for (s, e) in lines:
        rx = design(P, s, e, seropos.get(s) if seropos else None)
        rows = rx[0]
        Y = sim_outcomes(P, s, rows, e, rng, n_w, d_plant[s], margins[s]["prev"], margins[s].get("sd", 1.0))
        pm[(s, e)] = line_p(P, s, e, rx, Y)[0]
    rej = np.zeros((len(lines), n_w), bool)
    for j in range(n_w):
        r = holm([pm[k][j] for k in lines])
        rej[:, j] = r
    return {k: float(rej[i].mean()) for i, k in enumerate(lines)}


def power_ka(P, rng, margins, n_w=N_GATE, seropos=None):
    """power of the known-answer line: Stein's -13.3 % per doubling planted on PFOS, one-sided p < KA_P"""
    s, e = KA_LINE
    rx = design(P, s, e, seropos.get(s) if seropos else None)
    Y = sim_outcomes(P, s, rx[0], e, rng, n_w, D_KA, margins[s]["prev"], margins[s]["sd"])
    return float((line_p(P, s, e, rx, Y)[0] < KA_P).mean())


def strata_of(P, rows):
    """permutation cells: wave, sex, five-year age band"""
    band = np.floor(np.clip(P["age"][rows], 12, 49) / 5.0)
    return P["wave"][rows] * 1000 + P["male"][rows] * 100 + band


def permute_exposures(P, rng):
    """the block of exposures of each person is exchanged with that of another person of the same wave, sex and five-year age band
    (people with covariates) ; outcomes and covariates stay. -> a copy of P"""
    Q = dict(P)
    rows = base_ok(P)
    idx = np.flatnonzero(rows)
    st = strata_of(P, rows)
    new = idx.copy()
    for c in np.unique(st):
        sel = np.flatnonzero(st == c)
        new[sel] = idx[sel][rng.permutation(sel.size)]
    for e in EKEYS:
        v = P[e].copy()
        v[idx] = P[e][new]
        Q[e] = v
    return Q


def null_loops(P, rng, n_loops, lines=None):
    """-> number of loops with at least one CONFIRMED line (all gates taken as passed)"""
    lines = lines or CONFIRMATORY
    hits = 0
    for _ in range(n_loops):
        Q = permute_exposures(P, rng)
        fits = {k: fit_line(Q, *k) for k in lines}
        v = line_verdicts(fits, {k: 1.0 for k in lines})
        hits += any(x == "CONFIRMED" for x in v.values())
    return hits


# ---------------------------------------------------------------- the run
HEAD = ("E44 -- SERUM PFAS AGAINST VACCINE- AND INFECTION-DERIVED ANTIBODY (LINK b, FUNCTION), NHANES 1999-2012. Loop iteration 70. "
        "Written by a language model; not reviewed by a human. No clinical claim.")


def real_margins(P):
    """marginals of each antibody alone, in the stratum's people with covariates (no exposure involved)"""
    m = {}
    for s in SKEYS:
        sel = base_ok(P) & stratum_people(P, s)
        if SKIND[s] == "ru":
            r = P["rub"][sel]
            r = r[np.isfinite(r) & (r >= 1e-6)]
            lr = np.log(r[r >= RUB_CUT])
            m[s] = {"prev": float((r >= RUB_CUT).mean()), "sd": float(lr.std(ddof=1))}
        else:
            h = P["hbs"][sel]
            h = h[np.isfinite(h)]
            m[s] = {"prev": float(h.mean())}
    return m


def analyse(P, rng, reg_sizes, n_gate=N_GATE, n_null=N_NULL):
    res = {"stopped": None}
    say("")
    say("SAMPLE SIZES (people with covariates, the exposure and the antibody; rubella: seropositive only)")
    sizes = {}
    for s in SKEYS:
        for e in EKEYS:
            sizes[f"{s}:{e}"] = int(line_rows(P, s, e).sum())
    for s in SKEYS:
        say(f"  {SNAME[s]:<38} " + "  ".join(f"{e} {sizes[f'{s}:{e}']}" for e in EKEYS))
    bad = [k for k, v in reg_sizes.items() if sizes.get(k) != v]
    if bad or set(reg_sizes) != set(sizes):
        return stop(res, f"K0 (a line size differs from the registered preflight: {', '.join(bad[:4]) or 'keys'})")
    say("  [K0 ok] every line size equals the registered one")
    mg = real_margins(P)
    # known answer 1: Stein 2016, PFOS and rubella antibody in 12-19 y
    ka_gate = power_ka(P, rng, mg, n_gate)
    ks, ke = KA_LINE
    kfit = fit_line(P, ks, ke)
    kv = ka_rule(kfit["b"], kfit["se"], ka_gate)
    say("")
    say("KNOWN ANSWERS (safeguards)")
    say(f"  KA1 Stein et al. 2016 (doi 10.1038/pr.2015.213): PFOS goes with LOWER rubella antibody, 12-19 y, seropositive: "
        f"{fmt_effect(ks, kfit)} ; n {kfit['n']} ; one-sided p {kfit['p']:.4g} ; gate (power at -13.3 % per doubling, p < {KA_P}) {ka_gate:.2f} -> {kv}")
    if kv != "PASS":
        return stop(res, "KA1")
    n1, n2 = int((line_rows(P, "hb_teen", "sum")).sum()), int((line_rows(P, "hb_adult", "sum")).sum())
    k1 = int(P["hbs"][line_rows(P, "hb_teen", "sum")].sum())
    k2 = int(P["hbs"][line_rows(P, "hb_adult", "sum")].sum())
    ev = era_rule(k1, n1, k2, n2)
    say(f"  KA2 vaccination era (coding check, policy expectation, not a published number): anti-HBs seropositive {k1}/{n1} at 12-19 y vs "
        f"{k2}/{n2} at 20-49 y -> {ev}")
    if ev != "PASS":
        return stop(res, "KA2")
    # null loops
    lim = null_limit(n_null)
    hits = null_loops(P, rng, n_null)
    say(f"  NULL LOOPS: {hits} of {n_null} permutations of the exposures gave a CONFIRMED line (limit {lim}, 99th percentile of Binomial({n_null}, 0.05)) "
        f"-> {'PASS' if hits <= lim else 'FAIL'}")
    if hits > lim:
        return stop(res, "NULL")
    # gates and lines
    gates = family_power(P, rng, mg, n_gate)
    fits = {k: fit_line(P, *k) for k in CONFIRMATORY}
    v = line_verdicts(fits, gates)
    say("")
    say("CONFIRMATORY LINES (one-sided: PFAS goes with LOWER antibody ; Holm over the two lines at 0.05 ; gate = power at the smallest effect worth knowing)")
    for k in CONFIRMATORY:
        say(f"  {SNAME[k[0]]:<38} {ENAME[k[1]]:<28} {fmt_effect(k[0], fits[k])} ; n {fits[k]['n']} ; p {fits[k]['p']:.4g} ; "
            f"gate {gates[k]:.2f} -> {v[k]}")
    say("")
    say("READ-OUT LINES (not registered as confirmatory ; no verdict ; one-sided p of 'lower')")
    for s in SKEYS:
        for e in EKEYS:
            if (s, e) in CONFIRMATORY:
                continue
            f = fit_line(P, s, e)
            say(f"  {SNAME[s]:<38} {ENAME[e]:<28} {fmt_effect(s, f)} ; n {f['n']} ; p {f['p']:.4g} -> READ-OUT")
    res["verdicts"] = v
    res["fits"] = fits
    say("")
    say("E44 " + "; ".join(f"{SNAME[k[0]]}: {v[k]}" for k in CONFIRMATORY))
    say("E44: cross-sectional; an antibody level mixes vaccine response, waning, natural infection and age cohort; nothing here is a cause or a clinical statement.")
    return res


def stop(res, which):
    say(f"E44: UNINFORMATIVE (safeguard {which} failed ; no verdict line)")
    res["stopped"] = which
    return res


def guarded(fn):
    try:
        fn()
        return 0
    except BaseException as err:       # an interruption is handled the same way
        say(f"E44: UNINFORMATIVE (the run stopped on an error: {type(err).__name__}: {clean(err)} ; any verdict line printed above it is void)")
        return 1


def claim(log):
    try:
        with open(log, "x") as f:
            f.write(HEAD + "\n  THE RUN HAS STARTED ; this file is rewritten when the run ends ; if this line is the last one, the run did not end\n")
        return True
    except FileExistsError:
        print(f"E44 has already been launched: {Path(log).name} exists ; the pre-registration allows one run ; nothing was computed and nothing was written")
        return False


USAGE = ("usage: python3 -P sim/pfas_antibody.py POOL E44DIR   |   python3 -P sim/pfas_antibody.py --preflight POOL E44DIR   |   "
         "python3 -P sim/pfas_antibody.py --selftest")


def parse(argv):
    """strict: ['--selftest'], ['--preflight', dir, dir] or [dir, dir]. -> tuple | None"""
    if argv == ["--selftest"]:
        return ("selftest",)
    if len(argv) == 3 and argv[0] == "--preflight" and not argv[1].startswith("-") and not argv[2].startswith("-"):
        if Path(argv[1]).is_dir() and Path(argv[2]).is_dir():
            return ("preflight", Path(argv[1]), Path(argv[2]))
        return None
    if len(argv) != 2 or any(a.startswith("-") for a in argv):
        return None
    if not Path(argv[0]).is_dir() or not Path(argv[1]).is_dir():
        return None
    return ("run", Path(argv[0]), Path(argv[1]))


def preflight(pool, e44dir, n_w=1000):
    """rule P0: simulated antibodies on the real design. Prints sizes, marginals of each antibody alone, power per line."""
    rng = np.random.default_rng(SEED)
    P, mg = load(pool, e44dir, blind=True)
    print("E44 POWER PREFLIGHT (rule P0): antibody values replaced by a known-flag at load ; only marginals of each antibody alone are kept")
    print("\nSIZES with the exposure (people with covariates and a known antibody ; rubella: all known, before the seropositive split)")
    for s in SKEYS:
        print(f"  {SNAME[s]:<38} marginal: n known {mg[s]['n_known']}, seropositive share {mg[s]['prev']:.3f}"
              + (f", SD of ln titre among seropositive {mg[s]['sd']:.3f}" if SKIND[s] == "ru" else ""))
    Preal, _ = load(pool, e44dir)
    print("\nREGISTERED LINE SIZES (counts of people only: covariates, exposure and the antibody known ; rubella: seropositive at 10 IU/mL or more ; no antibody value is set against an exposure)")
    print("REG_SIZES = {" + ", ".join(f'"{s}:{e}": {int(line_rows(Preal, s, e).sum())}' for s in SKEYS for e in EKEYS) + "}")
    del Preal
    seropos = {s: seropos_flag(P, s, mg[s]["prev"], rng) for s in SKEYS if SKIND[s] == "ru"}
    print("\nLINE SIZES in the blind design (rubella: a random seropositive subset at the marginal share ; close to the registered sizes above)")
    for s in SKEYS:
        print(f"  {SNAME[s]:<38} " + "  ".join(f"{e} {int(line_rows(P, s, e, seropos.get(s)).sum())}" for e in EKEYS))
    print("\nPOWER (simulated antibodies, planted effect on the real exposures and covariates, one-sided p, Holm over the 2 confirmatory lines)")
    for lab, dp in (("smallest effect worth knowing (registered)", D_PLANT),
                    ("twice that effect", {k: 2 * v for k, v in D_PLANT.items()}),
                    ("Stein's -13.3 % per doubling on rubella; anti-HBs OR 0.80", {"ru_all": D_KA, "hb_all": float(np.log(0.8))}),
                    ("no effect (type I error of each line under Holm)", {k: 0.0 for k in D_PLANT})):
        pw = family_power(P, rng, mg, n_w, dp, seropos)
        print(f"  {lab}:")
        for k in CONFIRMATORY:
            print(f"     {SNAME[k[0]]:<38} d = {dp[k[0]]:+.4f} per doubling  power {pw[k]:.3f}")
    pka = power_ka(P, rng, mg, n_w, seropos)
    print(f"\nKNOWN ANSWER KA1: Stein -13.3 % per doubling on PFOS, 12-19 y, one-sided p < {KA_P}: power {pka:.3f} (floor {GATE})")
    print("\nSINGLE COMPOUNDS (read-out, power of each alone, no Holm, at the registered effect, for information)")
    for s in SKEYS:
        for e in EKEYS[1:]:
            rx = design(P, s, e, seropos.get(s))
            Y = sim_outcomes(P, s, rx[0], e, rng, 300, D_PLANT.get(s, D_KA), mg[s]["prev"], mg[s].get("sd", 1.0))
            print(f"  {SNAME[s]:<38} {ENAME[e]:<10} power {(line_p(P, s, e, rx, Y)[0] < ALPHA).mean():.3f}")
    print("\nNULL LOOPS in simulated worlds (no effect): confirmed-line rate of the whole family")
    NW0 = 1000
    hits = 0
    for _ in range(NW0):
        pm = {}
        for (s, e) in CONFIRMATORY:
            rx = design(P, s, e, seropos.get(s))
            Y = sim_outcomes(P, s, rx[0], e, rng, 1, 0.0, mg[s]["prev"], mg[s].get("sd", 1.0))
            pm[(s, e)] = line_p(P, s, e, rx, Y)[0][0]
        hits += any(holm([pm[k] for k in CONFIRMATORY]))
    print(f"  {hits} of {NW0} worlds with a rejected line (rate {hits / NW0:.3f}; a family rate of at most 0.05 expected; 99th percentile of Binomial({NW0}, 0.05) = {null_limit(NW0)})")
    return 0


def main(argv=None, here=HERE):
    argv = sys.argv[1:] if argv is None else argv
    a = parse(argv)
    if a is None:
        print(USAGE)
        return 2
    if a[0] == "selftest":
        return selftest()
    if a[0] == "preflight":
        try:
            return preflight(a[1], a[2])
        except BaseException as err:
            print(f"E44 preflight stopped on an error: {type(err).__name__}: {clean(err)}")
            return 1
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
        P, _ = load(a[1], a[2])
        analyse(P, rng, REG_SIZES)

    code = guarded(body)
    log.write_text("\n".join(OUT) + "\n")
    return code


# ---------------------------------------------------------------- self-test (simulated people and made-up tables only)
def sim_world(rng, n=6000, d_ru=0.0, d_hb=0.0, age_conf=True):
    """made-up people. Exposures: a common log-normal factor; age raises PFAS (confounding) and lowers anti-HBs and rubella titre.
    d_ru, d_hb: planted effect per doubling of the true exposure on ln titre / log odds."""
    age = rng.uniform(12, 50, n)
    wave = rng.integers(0, 6, n).astype(float)
    male = (rng.random(n) < 0.5).astype(float)
    race = rng.integers(1, 6, n).astype(float)
    bmi = 18 + 0.1 * age + rng.normal(0, 3, n)
    lcot = rng.normal(-1, 1.5, n)
    common = rng.normal(0, 0.8, n) + (0.05 * (age - 30) if age_conf else 0.0)
    P = {"seqn": np.arange(n, dtype=float), "wave": wave, "age": age, "male": male, "race": race, "bmi": bmi, "lcot": lcot,
         "birth": 2005.0 - age}
    base = {"pfos": 1.5, "pfoa": 0.8, "pfhs": 0.3, "pfna": -0.5}
    raw = {k: np.exp(base[k] + common + rng.normal(0, 0.3, n)) for k in base}
    for k in raw:
        P[k] = np.log(raw[k])
    P["sum"] = np.log(sum(raw.values()))
    xs = (P["sum"] - P["sum"].mean()) / LN2
    ru_in = wave < 2
    lt = 3.5 - 0.02 * (age - 30) + d_ru * xs + rng.normal(0, 0.9, n)
    rub = np.exp(lt)
    seroneg = rng.random(n) < 0.08
    P["rub"] = np.where(ru_in, np.where(seroneg, rng.uniform(1, 9.5, n), np.maximum(rub, 10.5)), np.nan)
    eta = -0.3 - 0.04 * (age - 30) + d_hb * xs + 0.3 * (P["birth"] >= 1991)
    P["hbs"] = (rng.random(n) < 1 / (1 + np.exp(-eta))).astype(float)
    return P


def fake_tables():
    """made-up survey tables for the loader: five people per wave with edge cases"""
    import pandas as pd
    T = {}
    for i, (label, suf, pfc, pcols, cot, rub, hbs, mid) in enumerate(WAVES):
        s = [1000 * i + j for j in range(1, 7)]
        T[f"DEMO{suf}"] = pd.DataFrame({"SEQN": s, "RIDAGEYR": [15, 30, 55, 10, 45, 19], "RIAGENDR": [1, 2, 1, 2, 1, 2],
                                        "RIDSTATR": [2, 2, 2, 2, 1, 2], "RIDRETH1": [1, 3, 4, 5, 3, 2]})
        T[f"BMX{suf}"] = pd.DataFrame({"SEQN": s, "BMXBMI": [22.0, 25.0, 28.0, 17.0, 30.0, 21.0]})
        T[cot] = pd.DataFrame({"SEQN": s, "LBXCOT": [0.05, 1.0, 1.0, 1.0, 1.0, 5e-79]})
        T[pfc] = pd.DataFrame({"SEQN": s, **{c: [5.0, 4.0, 1.0, 1.0, 1.0, 2.0] for c in pcols}})
        T[pfc].loc[1, pcols[3]] = 5e-79                     # a missing PFNA: the sum is missing for that person
        T[hbs] = pd.DataFrame({"SEQN": s, "LBXHBS": [1, 2, 3, 1, 1, 2]})
        if rub:
            T[rub] = pd.DataFrame({"SEQN": s, "LBDRUIU": [40.0, 9.0, 5.0, 40.0, 40.0, 100.0]})
    return T


def selftest() -> int:
    import tempfile
    import time
    clock = time.process_time()
    ok = {}

    def check(name, cond, detail=""):
        ok[name] = bool(cond)
        print(f"  [{'ok' if cond else 'FAILED'}] {name}" + (f" ({detail})" if detail else ""), flush=True)

    rng = np.random.default_rng(7)
    print("E44 SELF-TEST (simulated people and made-up tables only ; writes no log)")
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
    pl = 1 / (1 + np.exp(-(-0.5 * Xl[:, 0] + 0.2 + 0.3 * Xl[:, 2])))
    bl1, sl1 = logit_fit(Xl, (rng.random(40000) < pl).astype(float))
    check("logistic regression recovers a planted coefficient (-0.5)", abs(bl1 + 0.5) < 3 * sl1, f"{bl1:.3f} se {sl1:.3f}")
    check("one-sided p: lower and upper", abs(p_lower(-1.96, 1.0) - 0.025) < 1e-3 and abs(p_upper(1.96, 1.0) - 0.025) < 1e-3 and p_lower(1.0, 0.0) == 1.0)
    # --- Holm and verdict rules by hand
    check("Holm on hand-made p values", holm([0.01, 0.04, 0.03]) == [True, False, False] and holm([0.001, 0.02, 0.04]) == [True, True, True]
          and holm([0.2, 0.001]) == [False, True] and holm([0.026, 0.026]) == [False, False])
    k1, k2, k3 = CONFIRMATORY[0], CONFIRMATORY[1], ("hb_adult", "sum")      # a third key only to exercise the Holm count by hand
    sdf = 1.0
    f = {k1: {"p": 0.001, "b": -0.2, "se": 0.05, "sdf": sdf}, k2: {"p": 0.5, "b": 0.0, "se": 0.02, "sdf": sdf},
         k3: {"p": 0.5, "b": 0.0, "se": 0.5, "sdf": sdf}}
    v = line_verdicts(f, {k1: 0.9, k2: 0.9, k3: 0.9})
    check("verdicts: CONFIRMED (Holm) ; REFUTED (not rejected, the smallest worth knowing excluded) ; INCONCLUSIVE (wide interval)",
          v == {k1: "CONFIRMED", k2: "REFUTED", k3: "INCONCLUSIVE"}, str(v))
    v = line_verdicts(f, {k1: 0.9, k2: 0.9, k3: 0.7999})
    check("gate floor: 0.7999 -> UNINFORMATIVE, 0.80 passes", v[k3] == "UNINFORMATIVE" and line_verdicts(f, {k1: 0.9, k2: 0.9, k3: 0.80})[k3] == "INCONCLUSIVE")
    f3 = {k1: {"p": 0.01, "b": -0.2, "se": 0.1, "sdf": 1.0}, k2: {"p": 0.02, "b": -0.2, "se": 0.1, "sdf": 1.0}, k3: {"p": 0.04, "b": -0.2, "se": 0.1, "sdf": 1.0}}
    check("Holm count over three lines: 0.01, 0.02, 0.04 -> all three rejected (thresholds 0.0167, 0.025, 0.05)",
          list(line_verdicts(f3, {k1: 1, k2: 1, k3: 1}).values()) == ["CONFIRMED", "CONFIRMED", "CONFIRMED"])
    f4 = {k1: {"p": 0.01, "b": -0.2, "se": 0.1, "sdf": 1.0}, k2: {"p": 0.04, "b": -0.2, "se": 0.1, "sdf": 1.0}, k3: {"p": 0.5, "b": 0.0, "se": 0.1, "sdf": 1.0}}
    v4 = line_verdicts(f4, {k1: 1, k2: 1, k3: 1})
    check("Holm: 0.01 passes (0.0167), 0.04 fails at its step (0.025), so it is not CONFIRMED", v4[k1] == "CONFIRMED" and v4[k2] != "CONFIRMED", str(v4))
    v5 = line_verdicts(f4, {k1: 0.5, k2: 1, k3: 1})
    check("a failed gate keeps its place in the Holm count (p = 1) and reads UNINFORMATIVE", v5[k1] == "UNINFORMATIVE" and v5[k2] != "CONFIRMED", str(v5))
    # --- known-answer rules
    check("KA1 rule: lower and p < 0.01 -> PASS ; higher -> FAIL ; p 0.02 -> FAIL ; gate 0.79 -> UNINFORMATIVE ; gate 0.80 passes",
          ka_rule(-0.3, 0.1, 0.9) == "PASS" and ka_rule(0.3, 0.1, 0.9) == "FAIL" and ka_rule(-0.2, 0.1, 0.9) == "FAIL"
          and ka_rule(-0.3, 0.1, 0.79) == "UNINFORMATIVE" and ka_rule(-0.3, 0.1, 0.80) == "PASS")
    check("KA2 rule: 60 % vs 30 % of 1000 -> PASS ; reversed -> FAIL ; equal -> FAIL", era_rule(600, 1000, 300, 1000) == "PASS"
          and era_rule(300, 1000, 600, 1000) == "FAIL" and era_rule(450, 1000, 450, 1000) == "FAIL")
    check("KA2 threshold: 58 % vs 50 % of 1000 -> PASS (p 0.0002) ; 56 % vs 50 % -> FAIL (p 0.004) ; 52 % vs 50 % -> FAIL", era_rule(580, 1000, 500, 1000) == "PASS"
          and era_rule(560, 1000, 500, 1000) == "FAIL" and era_rule(520, 1000, 500, 1000) == "FAIL")
    check("null-loop limit: 99th percentile of Binomial(200, 0.05) is 18", null_limit(200) == 18, str(null_limit(200)))
    # --- loader on made-up tables
    T = fake_tables()
    READ["xpt"] = lambda p: T[Path(p).stem].set_index("SEQN")
    try:
        P, _ = load("/nonexistent/pool", "/nonexistent/e44")
        Pb, mg = load("/nonexistent/pool", "/nonexistent/e44", blind=True)
    finally:
        pass
    check("loader: ages 12-49 and examined only (10, 55 and the unexamined are out): 3 people x 6 waves", P["age"].size == 18 and set(P["age"]) == {15.0, 30.0, 19.0}, str(P["age"].size))
    check("loader: exposure sum = PFOS+PFOA+PFHxS+PFNA ; a missing PFNA (stored 5e-79) makes the sum missing", abs(np.nanmax(np.exp(P["sum"])) - 20.0) < 1e-9 and np.isnan(P["sum"]).sum() == 6,
          f"{np.nanmax(np.exp(P['sum'])):.1f}")
    check("loader: anti-HBs 1 -> 1, 2 -> 0, 3 (indeterminate) is not used ; 1999-2000 and 2003-2004 carry rubella, later waves do not",
          set(np.unique(P["hbs"][np.isfinite(P["hbs"])])) == {0.0, 1.0} and np.isfinite(P["rub"]).sum() == 6 and np.isnan(P["rub"][P["wave"] >= 2]).all())
    check("loader: stored zero cotinine is missing ; birth year = mid-year - age - 0.5", np.isnan(P["lcot"]).sum() == 6 and abs(P["birth"][0] - (2000 - 15 - 0.5)) < 1e-9)
    sel = line_rows(P, "ru_teen", "pfos")
    check("rubella seropositive means 10 IU/mL or more (the 9.0 and 5.0 are out ; 40.0 and 100.0 are in)", np.all(P["rub"][sel] >= RUB_CUT) and sel.sum() == 2, str(sel.sum()))
    check("blind loader: antibody values are a flag (1.0) and marginals come back apart",
          set(np.unique(Pb["hbs"][np.isfinite(Pb["hbs"])])) == {1.0} and set(np.unique(Pb["rub"][np.isfinite(Pb["rub"])])) == {1.0} and "prev" in mg["hb_teen"])
    READ["xpt"] = read_xpt
    # --- simulated worlds: positive and negative controls through the whole analysis
    W1 = sim_world(rng, d_ru=-0.25, d_hb=-0.30)
    W0 = sim_world(rng, d_ru=0.0, d_hb=0.0)
    W0["rub"] = np.where(np.isfinite(W0["rub"]), W0["rub"], np.nan)
    ws = real_margins(W1)
    gates = family_power(W1, rng, ws, 80, {"ru_all": -0.25, "ru_adult": -0.25, "hb_all": -0.30, "hb_teen": -0.30, "hb_adult": -0.30})
    fits1 = {k: fit_line(W1, *k) for k in CONFIRMATORY}
    v1 = line_verdicts(fits1, gates, {"ru_all": -0.25, "ru_adult": -0.25, "hb_all": -0.30, "hb_teen": -0.30, "hb_adult": -0.30})
    check("positive control (planted -22 % titre, OR 0.74 per doubling): both confirmatory line CONFIRMED", all(x == "CONFIRMED" for x in v1.values()), str(v1))
    d1 = {k: per_doubling(fits1[k])[0] for k in fits1}
    check("planted effects recovered per doubling (rubella -0.25, anti-HBs -0.30, within 3 se)",
          all(abs(d1[k] - (-0.25 if k[0].startswith("ru") else -0.30)) < 3 * fits1[k]["se"] * LN2 / fits1[k]["sdf"] for k in fits1), str({k[0]: round(d1[k], 3) for k in d1}))
    ws0 = real_margins(W0)
    fits0 = {k: fit_line(W0, *k) for k in CONFIRMATORY}
    v0 = line_verdicts(fits0, {k: 1.0 for k in CONFIRMATORY}, {"ru_all": -0.25, "ru_adult": -0.25, "hb_all": -0.30, "hb_teen": -0.30, "hb_adult": -0.30})
    check("negative control (no effect, exposure confounded by age that lowers the antibody): no line CONFIRMED, all REFUTED at the planted size",
          all(x == "REFUTED" for x in v0.values()), str(v0))
    naive = np.column_stack([(W0["sum"] - W0["sum"].mean())[line_rows(W0, "hb_adult", "sum")], np.ones(line_rows(W0, "hb_adult", "sum").sum())])
    bn, sn = logit_fit(naive, W0["hbs"][line_rows(W0, "hb_adult", "sum")])
    check("the confounding in the made-up world is real: the unadjusted slope is clearly negative (so the adjusted null above is a test of the adjustment)", p_lower(bn, sn) < 0.001, f"p {p_lower(bn, sn):.2g}")
    small = sim_world(rng, n=300, d_ru=-0.05, d_hb=-0.05)
    gs = family_power(small, rng, real_margins(small), 80)
    check("tiny sample: the gates are under 0.80 (-> UNINFORMATIVE)", all(g < GATE for g in gs.values()), str({k[0]: round(g, 2) for k, g in gs.items()}))
    gl = family_power(W1, rng, ws, 80, {"ru_all": -0.25, "ru_adult": -0.25, "hb_all": -0.30, "hb_teen": -0.30, "hb_adult": -0.30})
    check("large effect, large sample: the gates reach 0.80 (positive control of the gate)", all(g >= GATE for g in gl.values()), str({k[0]: round(g, 2) for k, g in gl.items()}))
    g0 = family_power(W0, rng, real_margins(W0), 200, {k: 0.0 for k in D_PLANT})
    check("gate under no effect: rejection rate per line at most about 5 % (Holm)", all(g <= 0.10 for g in g0.values()), str({k[0]: round(g, 3) for k, g in g0.items()}))
    # permutation exchange keeps the exposure block together and stays inside cells
    Q = permute_exposures(W0, rng)
    same = np.allclose(np.sort(Q["sum"]), np.sort(W0["sum"])) and np.allclose(np.exp(Q["pfos"]) + np.exp(Q["pfoa"]) + np.exp(Q["pfhs"]) + np.exp(Q["pfna"]), np.exp(Q["sum"]))
    check("permutation: the four compounds move together with their sum, the set of values is unchanged, outcomes and covariates stay", same and np.array_equal(Q["hbs"], W0["hbs"], equal_nan=True))
    nl = null_loops(W0, rng, 20)
    check("null loops on a made-up null world (20 loops): count within the limit of 20 loops", nl <= null_limit(20), f"{nl} <= {null_limit(20)}")
    nl1 = null_loops(W1, rng, 6)
    check("null loops are not blind: permuting the exposures of the positive-control world removes the effect (at most 2 of 6)", nl1 <= 2, str(nl1))
    # --- the full analysis on simulated worlds, with registered sizes taken from the world
    sizes = {f"{s}:{e}": int(line_rows(W1, s, e).sum()) for s in SKEYS for e in EKEYS}
    keep = list(OUT)
    OUT.clear()
    import io
    import contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        W1b = sim_world(np.random.default_rng(11), n=9000, d_ru=-0.25, d_hb=-0.30)
        # known answer of the world: PFOS lowers the rubella titre too (the common factor acts through the true exposure)
        sz = {f"{s}:{e}": int(line_rows(W1b, s, e).sum()) for s in SKEYS for e in EKEYS}
        r_pos = analyse(W1b, np.random.default_rng(3), sz, n_gate=60, n_null=20)
        t_pos = "\n".join(OUT)
        OUT.clear()
        r_size = analyse(W1b, np.random.default_rng(3), {**sz, "hb_teen:sum": sz["hb_teen:sum"] + 1}, n_gate=60, n_null=20)
        t_size = "\n".join(OUT)
        OUT.clear()
        W2 = sim_world(np.random.default_rng(12), n=9000, d_ru=+0.25, d_hb=-0.30)      # KA1 direction reversed in the world: the safeguard must stop the run
        sz2 = {f"{s}:{e}": int(line_rows(W2, s, e).sum()) for s in SKEYS for e in EKEYS}
        r_ka = analyse(W2, np.random.default_rng(3), sz2, n_gate=60, n_null=20)
        t_ka = "\n".join(OUT)
        OUT.clear()
        W3 = sim_world(np.random.default_rng(13), n=9000, d_ru=-0.25, d_hb=-0.30)
        W3["hbs"] = np.where(W3["age"] < 20, 0.0, W3["hbs"])      # teen seropositive rate 0: the era coding check must stop the run
        sz3 = {f"{s}:{e}": int(line_rows(W3, s, e).sum()) for s in SKEYS for e in EKEYS}
        r_era = analyse(W3, np.random.default_rng(3), sz3, n_gate=60, n_null=20)
        t_era = "\n".join(OUT)
        OUT.clear()
    OUT.extend(keep)
    check("full run, positive world: safeguards pass, two lines CONFIRMED, verdict line printed",
          r_pos["stopped"] is None and "KA1" in t_pos and "-> PASS" in t_pos and t_pos.count("-> CONFIRMED") == 2 and "E44 " in t_pos and "NULL LOOPS" in t_pos, t_pos.count("-> CONFIRMED"))
    check("every printed comparison is exercised: KA1 PASS line, KA2 line, null-loop line, confirmatory lines with gate, read-out lines (28 of them)",
          "KA2" in t_pos and t_pos.count("-> READ-OUT") == 28 and "gate" in t_pos)
    check("registered size differs by one -> UNINFORMATIVE (K0), no verdict line", r_size["stopped"] and "UNINFORMATIVE (safeguard K0" in t_size and "CONFIRMED" not in t_size)
    check("failed known answer (KA1 direction reversed in the world) -> UNINFORMATIVE, no verdict line", r_ka["stopped"] == "KA1" and "UNINFORMATIVE (safeguard KA1" in t_ka and "-> CONFIRMED" not in t_ka)
    check("failed coding check (KA2) -> UNINFORMATIVE, no verdict line", r_era["stopped"] == "KA2" and "-> CONFIRMED" not in t_era, str(r_era["stopped"]))
    # --- one-run guard, strict arguments, error path
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        (d / "sim").mkdir()
        (d / "results").mkdir()
        (d / "pool").mkdir()
        (d / "e44").mkdir()
        lg = d / "results" / LOG
        first = claim(lg)
        second = claim(lg)
        check("one-run guard: the log is created once ; the second launch is refused", first and not second)
        import io as _io
        buf = _io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = main([str(d / "pool"), str(d / "e44")], here=d / "sim")
        check("main: an existing log -> exit 3, nothing computed", code == 3 and "already been launched" in buf.getvalue())
        buf = _io.StringIO()
        with contextlib.redirect_stdout(buf):
            code_a = main(["--bogus"], here=d / "sim")
            code_b = main([str(d / "pool")], here=d / "sim")
            code_c = main([str(d / "pool"), str(d / "nothere")], here=d / "sim")
            code_d = main(["--selftest", "x"], here=d / "sim")
            code_e = main(["--preflight", str(d / "pool")], here=d / "sim")
            code_f = main([str(d / "pool"), "--x"], here=d / "sim")
        check("strict arguments: unknown option, one path, a missing directory, extra argument, incomplete preflight, option as path -> exit 2",
              (code_a, code_b, code_c, code_d, code_e, code_f) == (2, 2, 2, 2, 2, 2))
        check("parse accepts exactly the three forms", parse(["--selftest"]) == ("selftest",) and parse(["--preflight", str(d / "pool"), str(d / "e44")])[0] == "preflight"
              and parse([str(d / "pool"), str(d / "e44")])[0] == "run")
        (d / "results" / LOG).unlink()
        keep = list(OUT)
        buf = _io.StringIO()
        with contextlib.redirect_stdout(buf):
            code_err = main([str(d / "pool"), str(d / "e44")], here=d / "sim")        # the pool is empty: the loader fails
        text = (d / "results" / LOG).read_text()
        OUT.clear()
        OUT.extend(keep)
        check("error path: a failing run exits 1, prints UNINFORMATIVE, voids earlier lines, and the log holds no directory path",
              code_err == 1 and "UNINFORMATIVE (the run stopped on an error" in text and "any verdict line printed above it is void" in text
              and "/" not in text.split("error:")[1].split(";")[0] and str(d) not in text and "/home" not in text, text.splitlines()[-1][:160])
    check("registered sizes: 30 keys, one per stratum and exposure, all positive", set(REG_SIZES) == {f"{a}:{b}" for a in SKEYS for b in EKEYS} and all(v > 0 for v in REG_SIZES.values()))
    check("clean(): directories are cut to the last path part", clean("No such file '/home/a/b/c.xpt'") == "No such file 'c.xpt'")
    # --- checks added by the audit (registered constants, loader boundaries, design matrix, permutation cells, wiring of the run)
    import pandas as pd
    EXPECT = {"ru_all": 2143, "hb_all": 7376, "ru_teen": 1082, "ru_adult": 1061, "hb_teen": 2807, "hb_adult": 4569}
    check("registered sizes are exactly the preflight's (2143, 7376, 1082, 1061, 2807, 4569 for each of the five exposures)",
          REG_SIZES == {f"{s}:{e}": EXPECT[s] for s in EXPECT for e in EKEYS})
    check("registered constants: alpha 0.05, floor 0.80, KA p 0.01, 400 gate worlds, 200 null loops, seed 44, rubella cut 10, ages, ln 2, effects (-13.3 %, -6.65 %, OR 0.90)",
          ALPHA == 0.05 and GATE == 0.80 and KA_P == 0.01 and N_GATE == 400 and N_NULL == 200 and SEED == 44 and RUB_CUT == 10.0
          and CUT_ALL == (12, 50) and CUT_TEEN == (12, 20) and CUT_ADULT == (20, 50) and abs(LN2 - np.log(2.0)) < 1e-15
          and abs(D_KA - np.log(0.867)) < 1e-12 and abs(D_RU - np.log(1 - 0.0665)) < 1e-12 and abs(D_HB - np.log(0.90)) < 1e-12)
    check("registered lines: C1 = ru_all/sum, C2 = hb_all/sum, KA1 on ru_teen/pfos, 28 read-outs, strata ages, planted effects per line",
          CONFIRMATORY == [("ru_all", "sum"), ("hb_all", "sum")] and KA_LINE == ("ru_teen", "pfos") and len(SKEYS) * len(EKEYS) - len(CONFIRMATORY) == 28
          and SAGE == {"ru_all": (12, 50), "hb_all": (12, 50), "ru_teen": (12, 20), "ru_adult": (20, 50), "hb_teen": (12, 20), "hb_adult": (20, 50)}
          and SKIND == {"ru_all": "ru", "hb_all": "hb", "ru_teen": "ru", "ru_adult": "ru", "hb_teen": "hb", "hb_adult": "hb"}
          and D_PLANT["ru_all"] == D_RU and D_PLANT["hb_all"] == D_HB and EKEYS == ["sum", "pfos", "pfoa", "pfhs", "pfna"])
    PF = ("LBXPFOS", "LBXPFOA", "LBXPFHS", "LBXPFNA")
    check("registered files and mid-years per wave (rubella only 1999-2000 and 2003-2004; anti-HBs all six; PFAS columns)",
          [w[1:] for w in WAVES] == [("", "SSPFC_A", ("SPFOS", "SPFOA", "SPFHS", "SPFNA"), "LAB06", "LAB19", "L02HBS", 2000.0),
                                     ("_C", "L24PFC_C", PF, "L06COT_C", "L19_C", "L02HBS_C", 2004.0),
                                     ("_D", "PFC_D", PF, "COT_D", None, "HEPB_S_D", 2006.0), ("_E", "PFC_E", PF, "COTNAL_E", None, "HEPB_S_E", 2008.0),
                                     ("_F", "PFC_F", PF, "COTNAL_F", None, "HEPB_S_F", 2010.0), ("_G", "PFC_G", PF, "COTNAL_G", None, "HEPB_S_G", 2012.0)])
    # loader boundaries: ages 12 and 49 in, 11 and 50 out ; rubella exactly 10.0 in, 9.99 out ; anti-HBs 3 is missing
    T2 = fake_tables()
    for (label, suf, pfc, pcols, cot, rub, hbs, mid) in WAVES:
        sq = T2[f"DEMO{suf}"]["SEQN"].tolist()
        T2[f"DEMO{suf}"] = pd.DataFrame({"SEQN": sq, "RIDAGEYR": [12, 49, 50, 11, 30, 45], "RIAGENDR": [1, 2, 1, 2, 1, 2],
                                         "RIDSTATR": [2, 2, 2, 2, 2, 1], "RIDRETH1": [1, 3, 4, 5, 3, 2]})
        T2[pfc] = pd.DataFrame({"SEQN": sq, **{c: [v] * 6 for c, v in zip(pcols, (8.0, 4.0, 2.0, 1.0))}})      # PFOS 8, PFOA 4, PFHxS 2, PFNA 1
        T2[cot] = pd.DataFrame({"SEQN": sq, "LBXCOT": [float(np.e)] * 6})
        T2[hbs] = pd.DataFrame({"SEQN": sq, "LBXHBS": [1, 1, 1, 1, 3, 1]})
        if rub:
            T2[rub] = pd.DataFrame({"SEQN": sq, "LBDRUIU": [10.0, 9.99, 40.0, 40.0, 40.0, 40.0]})
    READ["xpt"] = lambda p: T2[Path(p).stem].set_index("SEQN")
    try:
        P2, _ = load("/nonexistent/pool", "/nonexistent/e44")
    finally:
        READ["xpt"] = read_xpt
    check("loader boundaries: age 12 and 49 in, 11 and 50 out, unexamined out (3 people x 6 waves)", P2["age"].size == 18 and set(P2["age"]) == {12.0, 49.0, 30.0}, str(P2["age"].size))
    check("loader: each compound is read from its own column (PFOS 8, PFOA 4, PFHxS 2, PFNA 1), sum 15, natural logs ; cotinine in natural log ; sex (1 = male) ; BMI column",
          np.allclose(np.exp(P2["pfos"]), 8) and np.allclose(np.exp(P2["pfoa"]), 4) and np.allclose(np.exp(P2["pfhs"]), 2) and np.allclose(np.exp(P2["pfna"]), 1)
          and np.allclose(np.exp(P2["sum"]), 15) and np.allclose(P2["lcot"], 1.0) and set(P2["bmi"]) == {22.0, 25.0, 30.0}
          and all(m == (1.0 if a == 12 or a == 30 else 0.0) for a, m in zip(P2["age"], P2["male"])))
    check("loader: anti-HBs indeterminate (3) is missing, not negative (12 known, 12 positive: code 1 is positive)", int(np.isfinite(P2["hbs"]).sum()) == 12 and int(np.nansum(P2["hbs"])) == 12)
    check("loader: rubella 10.0 IU/mL is seropositive, 9.99 is not (4 line people in the two rubella waves)", int(line_rows(P2, "ru_all", "sum").sum()) == 4 and int(line_rows(P2, "ru_all", "pfos").sum()) == 4)
    # design matrix, column by column
    Pc = {"age": np.array([12., 20., 30., 40., 45., 49.]), "male": np.array([1., 0, 1, 0, 1, 0]), "bmi": np.array([20., 22, 24, 26, 28, 30]),
          "lcot": np.array([0., 1, 2, 3, 4, 5]), "race": np.array([1., 2, 2, 3, 1, 5]), "wave": np.array([0., 0, 1, 1, 2, 2]),
          "birth": np.array([1990.9, 1991.0, 1956.9, 1957.0, 1982.9, 1983.0])}
    allr = np.ones(6, bool)
    zc = (Pc["lcot"] - Pc["lcot"].mean()) / Pc["lcot"].std()
    base = [np.ones(6), (Pc["age"] - 30) / 10, ((Pc["age"] - 30) / 10) ** 2, Pc["male"], Pc["bmi"] / 10, zc,
            (Pc["race"] == 2) * 1., (Pc["race"] == 3) * 1., (Pc["race"] == 5) * 1., (Pc["wave"] == 1) * 1., (Pc["wave"] == 2) * 1.]
    Xhb = covariates(Pc, allr, "hb")
    Xru = covariates(Pc, allr, "ru")
    exp_hb = np.column_stack(base + [(Pc["birth"] >= 1991) * 1.])
    exp_ru = np.column_stack(base + [(Pc["birth"] >= 1957) * 1., (Pc["birth"] >= 1983) * 1.])
    check("design matrix, column by column: age, age squared, sex, BMI/10, standardised log cotinine, race and wave indicators, birth-era (anti-HBs 1991 ; rubella 1957 and 1983)",
          Xhb.shape == exp_hb.shape and np.allclose(Xhb, exp_hb) and Xru.shape == exp_ru.shape and np.allclose(Xru, exp_ru), f"{Xhb.shape} {Xru.shape}")
    zz, sdz = exposure({"x": np.array([1., 2., 3., 4., 10.])}, np.ones(5, bool), "x")
    check("exposure enters standardised: mean 0, SD 1, and the SD is returned for the per-doubling scale", abs(zz.mean()) < 1e-12 and abs(zz.std() - 1) < 1e-12 and abs(sdz - np.array([1., 2, 3, 4, 10]).std()) < 1e-12)
    # gate floor exactly 0.80 with a small p: CONFIRMED (the floor is >=)
    fg = {k1: {"p": 0.001, "b": -0.2, "se": 0.05, "sdf": 1.0}, k2: {"p": 0.5, "b": 0.0, "se": 0.02, "sdf": 1.0}}
    check("a line with p 0.001: gate 0.80 -> CONFIRMED, gate 0.7999 -> UNINFORMATIVE",
          line_verdicts(fg, {k1: 0.80, k2: 0.9})[k1] == "CONFIRMED" and line_verdicts(fg, {k1: 0.7999, k2: 0.9})[k1] == "UNINFORMATIVE")
    # a failed gate keeps its place in the Holm count (p = 1): the p of the failed line must not help another line
    f6 = {k1: {"p": 0.001, "b": -0.2, "se": 0.05, "sdf": 1.0}, k2: {"p": 0.02, "b": -0.2, "se": 0.1, "sdf": 1.0}, k3: {"p": 0.5, "b": 0.0, "se": 0.1, "sdf": 1.0}}
    v6 = line_verdicts(f6, {k1: 0.5, k2: 0.9, k3: 0.9})
    check("a failed gate: its small p does not lend a Holm step to another line (0.02 against 0.05/3 stays not CONFIRMED)", v6[k1] == "UNINFORMATIVE" and v6[k2] != "CONFIRMED", str(v6))
    # effect per doubling and its printing
    ff = {"b": -0.5, "se": 0.1, "sdf": 2.0}
    dd, lo_, hi_ = per_doubling(ff)
    check("per doubling: coefficient x ln 2 / SD and 95 % limits at 1.96 se", abs(dd - (-0.5 * LN2 / 2)) < 1e-12 and abs(lo_ - (-0.696 * LN2 / 2)) < 1e-12 and abs(hi_ - (-0.304 * LN2 / 2)) < 1e-12)
    ffr = {"b": 2 * np.log(0.9) / LN2, "se": 0.02, "sdf": 2.0}
    check("printed effect: rubella as a percentage change of the titre, anti-HBs as an odds ratio",
          fmt_effect("ru_all", ffr).startswith("-10.0 % [") and fmt_effect("hb_all", ffr).startswith("OR 0.900 [") and "titre" in fmt_effect("ru_all", ffr) and "seropositivity" in fmt_effect("hb_all", ffr))
    # simulated outcomes: planted slope, noise SD, prevalence
    rs = np.random.default_rng(5)
    Ws = sim_world(rs, n=4000)
    rws = line_rows(Ws, "hb_all", "sum")
    Ys = sim_outcomes(Ws, "ru_all", rws, "sum", rs, 400, -0.2, 0.9, 0.5)
    xs_ = Ws["sum"][rws] - Ws["sum"][rws].mean()
    slope = float(np.mean([np.polyfit(xs_, Ys[:, j], 1)[0] for j in range(0, 400, 20)]))
    Yh = sim_outcomes(Ws, "hb_all", rws, "sum", rs, 50, -0.2, 0.372, 1.0)
    check("simulated outcomes: rubella slope = planted effect / ln 2 per unit of log exposure, noise SD as given ; anti-HBs share = the marginal share",
          abs(slope - (-0.2 / LN2)) < 0.03 and abs((Ys[:, 0] + 0.2 / LN2 * xs_).std() - 0.5) < 0.05 and abs(Yh.mean() - 0.372) < 0.01, f"slope {slope:.3f} sd {(Ys[:, 0] + 0.2 / LN2 * xs_).std():.3f} share {Yh.mean():.3f}")
    # permutation stays inside the cell wave x sex x five-year age band (independent of strata_of)
    Wc = sim_world(rng, n=3000)
    ids = np.arange(3000.0)
    for e in EKEYS:
        Wc[e] = ids.copy()
    Qc = permute_exposures(Wc, rng)
    srci = Qc["sum"].astype(int)
    cellf = lambda i: (Wc["wave"][i], Wc["male"][i], np.floor(Wc["age"][i] / 5.0))
    same_cell = all(np.array_equal(a, b) for a, b in zip(cellf(np.arange(3000)), cellf(srci)))
    check("permutation: every person receives the exposure block of a person of the same wave, sex and five-year age band, and most people are moved", same_cell and (srci != ids).mean() > 0.9)
    # wiring of the run: worlds per gate, loops, enforced safeguards, K0 key set
    seen = {}
    og_fp, og_pk, og_nl = family_power, power_ka, null_loops

    def sp_fp(P_, r_, m_, n_w=N_GATE, *a, **k):
        seen["fp"] = n_w
        return og_fp(P_, r_, m_, n_w, *a, **k)

    def sp_pk(P_, r_, m_, n_w=N_GATE, *a, **k):
        seen["pk"] = n_w
        return og_pk(P_, r_, m_, n_w, *a, **k)

    def sp_nl(P_, r_, n_l, *a, **k):
        seen["nl"] = n_l
        return og_nl(P_, r_, n_l, *a, **k)
    keep = list(OUT)
    OUT.clear()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            globals().update(family_power=sp_fp, power_ka=sp_pk, null_loops=sp_nl)
            analyse(W1b, np.random.default_rng(3), sz, n_gate=60, n_null=20)
            globals().update(family_power=og_fp, power_ka=og_pk, null_loops=lambda *a, **k: 10 ** 6)
            OUT.clear()
            r_nl = analyse(W1b, np.random.default_rng(3), sz, n_gate=60, n_null=20)
            t_nl = "\n".join(OUT)
            globals().update(null_loops=og_nl, power_ka=lambda *a, **k: 0.5)
            OUT.clear()
            r_kg = analyse(W1b, np.random.default_rng(3), sz, n_gate=60, n_null=20)
            t_kg = "\n".join(OUT)
            globals().update(power_ka=og_pk)
            OUT.clear()
            r_k0a = analyse(W1b, np.random.default_rng(3), {k: v for k, v in sz.items() if k != "hb_adult:pfna"}, n_gate=60, n_null=20)
            OUT.clear()
            r_k0b = analyse(W1b, np.random.default_rng(3), {**sz, "extra:sum": 5}, n_gate=60, n_null=20)
    finally:
        globals().update(family_power=og_fp, power_ka=og_pk, null_loops=og_nl)
        OUT.clear()
        OUT.extend(keep)
    check("the run passes its own numbers on: gate worlds, known-answer gate worlds and null loops are the ones asked for", seen == {"fp": 60, "pk": 60, "nl": 20}, str(seen))
    check("null loops over the limit -> UNINFORMATIVE (safeguard NULL), no verdict line", r_nl["stopped"] == "NULL" and "UNINFORMATIVE (safeguard NULL" in t_nl and "-> CONFIRMED" not in t_nl)
    check("known-answer gate under 0.80 -> UNINFORMATIVE (safeguard KA1), no verdict line", r_kg["stopped"] == "KA1" and "-> UNINFORMATIVE" in t_kg and "-> CONFIRMED" not in t_kg)
    check("K0: a registered key missing from the run, or an unregistered key, stops the run", r_k0a["stopped"] is not None and r_k0b["stopped"] is not None)
    check("the printed text holds no directory path (verdict text, header)", not re.search(r"(/[A-Za-z0-9_.-]+){2,}", t_pos + HEAD))
    with tempfile.TemporaryDirectory() as td2:
        d2 = Path(td2)
        (d2 / "sim").mkdir()
        (d2 / "results").mkdir()
        (d2 / "pool").mkdir()
        (d2 / "e44").mkdir()
        with contextlib.redirect_stdout(io.StringIO()):
            code_x = main([str(d2 / "pool"), str(d2 / "e44"), "extra"], here=d2 / "sim")
        check("strict arguments: a third path is refused with exit 2 and the log is not created", code_x == 2 and not (d2 / "results" / LOG).exists())
        (d2 / "-pool").mkdir()
        (d2 / "-e44").mkdir()
        cwd0 = os.getcwd()
        try:
            os.chdir(d2)
            with contextlib.redirect_stdout(io.StringIO()):
                code_y = main(["-pool", "-e44"], here=d2 / "sim")
                code_z = main(["--preflight", "-pool", "-e44"], here=d2 / "sim")
        finally:
            os.chdir(cwd0)
        check("strict arguments: an existing directory whose name starts with a dash is still refused (exit 2), in both forms", code_y == 2 and code_z == 2 and not (d2 / "results" / LOG).exists())
    bad = [n for n, v in ok.items() if not v]
    print(f"\nE44 SELF-TEST: {'PASS' if not bad else 'FAIL'} ({len(ok) - len(bad)}/{len(ok)} checks, {time.process_time() - clock:.0f} s of processor)")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
