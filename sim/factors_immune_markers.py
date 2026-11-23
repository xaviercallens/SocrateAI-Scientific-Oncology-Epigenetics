#!/usr/bin/env python3
"""E43 — candidate immune-weakening factors against measured immune markers (maillon b), then model R composed with
those effects against the cancer-death associations already printed in this programme's logs.

Pre-registration: protocol/PREREG-E43-factors-immune-markers.md

NHANES 1999-2014, adults aged 20 or more never told they had a cancer, unweighted. Factors: PFOS, PFOA (serum,
2005-2012), blood cadmium and lead, C-reactive protein (1999-2010), hepatitis C (antibody or RNA). Markers: the
lymphocyte count (log) and lymphopenia (count under 1.1 x 10^9/L) of the blood count, all waves; the methylation
estimates of CD8 T, CD4 T, NK and B cell fractions (1999-2002, aged 50 or more). Adjustment: age, age squared, sex,
serum cotinine (log), body-mass index, survey wave.

NO DEATH IS READ IN THIS TEST: the cancer-death side comes only from numbers already printed in results/ (checked
verbatim by safeguard K5). Nothing here is about a person, a diagnosis, a screening or a treatment.
Written by a language model; not reviewed by a human.

Usage:  python3 -P sim/factors_immune_markers.py --selftest
        python3 -P sim/factors_immune_markers.py POOL DNAM      (one run ; POOL = directory of the survey .xpt files,
                                                                  DNAM = the file dnmepi.sas7bdat)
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
LOG = "factors_immune_markers_log.txt"
OUT = []
SEED = 43
ALPHA = 0.05                    # one-sided, Holm across the factors of one marker
KA_P = 0.001                    # known answers: one-sided p under this, in the known direction
GATE = 0.80                     # power floor of every gate
N_GATE, N_BP, N_NULL, N_MC = 200, 100, 200, 20000
SMALL = {"cont": -0.10, "bin": -0.20}   # the smallest effect worth knowing, marker SD per factor SD (continuous) or per positive (binary)
LOW_LYM = 1.1                   # Warny et al. 2020: lymphopenia, count under 1.1 x 10^9/L
CUT_SMOKER = 10.0               # serum cotinine, ng/mL, used only to plant the known answers in the gate worlds

# ---------------------------------------------------------------- the numbers taken from elsewhere (checked by K5)
GAMMA = (0.802, 0.761, 0.857)           # E38, immunity.json pop_gamma_specific_transplant (all cancer deaths)
GAMMA_NH = (0.536, 0.495, 0.591)        # E38, immunity.json pop_gamma_specific_transplant_nonhaem
DE_L = (1.250, 0.769, 1.804)            # E38 line W: deficit of E of Warny's lymphopenic group, SPECIFIC
WARNY = (1.67, 1.42, 1.97)              # Warny et al. 2020, doi 10.1503/cmaj.191024 (E38 transcription)
# logged cancer-death associations: key -> (point, low, high, source, log file, text that must be found in it)
LOGGED = {
    "pfos": (0.987, 0.819, 1.189, "E11 Part A, per SD of log, at fixed tobacco, 2005-2012",
             "disruptors_epigenome_models_log.txt", "PFOS (serum) 6024 adults, 155 cancer deaths : 0.987 [0.819, 1.189]"),
    "pfoa": (1.018, 0.846, 1.223, "E11 Part A, per SD of log, at fixed tobacco, 2005-2012",
             "disruptors_epigenome_models_log.txt", "PFOA (serum) 6024 adults, 155 cancer deaths : 1.018 [0.846, 1.223]"),
    "cd": (float(np.exp(0.197)), float(np.exp(0.093)), float(np.exp(0.289)), "E27 F10, tobacco dose (blood cadmium) in S, per SD, 1999-2004 (log rate ratio +0.197 [+0.093, +0.289])",
           "specificity_log.txt", "F10 tobacco dose (blood cadmium) cancer +0.197 [+0.093, +0.289]"),
    "pb": (1.071, 0.960, 1.194, "E11 Part A, per SD of log, at fixed tobacco, 2005-2014",
           "disruptors_epigenome_models_log.txt", "lead (blood) 20948 adults, 510 cancer deaths : 1.071 [0.960, 1.194]"),
    "crp": (1.167, 1.059, 1.287, "E9, per SD of log CRP, pooled over six waves",
            "pooled_risk_factors_b_log.txt", "CRP (log) 1.167 [1.059, 1.287]"),
    "hcv": (float(np.exp(0.395)), float(np.exp(0.395 - 1.959964 * 0.395 / np.sqrt(4.81))), float(np.exp(0.395 + 1.959964 * 0.395 / np.sqrt(4.81))),
            "E20 Part B, positive against negative; interval DERIVED here from the printed likelihood ratio (se = |a|/sqrt(LR)), not printed by E20",
            "cell_leads_model_log.txt", "a = +0.395 (rate x 1.48), likelihood ratio 4.81"),
}
GAMMA_TEXT = [("immune_known_answer_log.txt", "Gamma (SPECIFIC, transplant, all cancer deaths; E_d = 0): 0.802 [0.761, 0.857]"),
              ("immune_known_answer_log.txt", "Gamma (SPECIFIC, transplant, deaths other than haematological; E_d = 0): 0.536 [0.495, 0.591]"),
              ("immune_known_answer_log.txt", "deficit of E needed 1.250 [0.769, 1.804]")]

# ---------------------------------------------------------------- factors, markers, families
FACTORS = [("pfos", "PFOS (serum, log)", "cont"), ("pfoa", "PFOA (serum, log)", "cont"), ("cd", "cadmium (blood, log)", "cont"),
           ("pb", "lead (blood, log)", "cont"), ("crp", "C-reactive protein (log)", "cont"), ("hcv", "hepatitis C, antibody or RNA positive", "bin")]
FNAME = {k: n for k, n, _ in FACTORS}
FKIND = {k: t for k, _, t in FACTORS}
FKEYS = [k for k, _, _ in FACTORS]
MARKERS = [("lym", "lymphocyte count (log)", "cbc", "lin"), ("low", "lymphopenia (count under 1.1)", "cbc", "logit"),
           ("cd8", "CD8 T fraction (methylation)", "dnam", "lin"), ("cd4", "CD4 T fraction (methylation)", "dnam", "lin"),
           ("nk", "NK fraction (methylation)", "dnam", "lin"), ("bc", "B cell fraction (methylation)", "dnam", "lin")]
MNAME = {k: n for k, n, _, _ in MARKERS}
MSAMPLE = {k: s for k, _, s, _ in MARKERS}
MFIT = {k: f for k, _, _, f in MARKERS}
MKEYS = [k for k, _, _, _ in MARKERS]
# direction of immune weakening on each marker's scale: a lower count or fraction (-1 x coefficient), MORE lymphopenia (+1)
WEAK = {m: (+1.0 if m == "low" else -1.0) for m in MKEYS}
DNAM_COLS = {"cd8": "CD8TPP", "cd4": "CD4TPP", "nk": "Nkcell", "bc": "Bcell"}
# factors that can be read against each marker: PFAS were not measured in 1999-2002 in any file held (no overlap with methylation)
FAMILY = {m: ([f for f in FKEYS] if MSAMPLE[m] == "cbc" else [f for f in FKEYS if f not in ("pfos", "pfoa")]) for m in MKEYS}
# Registered from the power preflight (P0): lines that are confirmatory. Every other line is a read-out (gate not reachable).
# Filled at registration time from power_preflight.txt ; the run recomputes every gate.
CONFIRMATORY = {
    "lym": ["pfos", "pfoa", "cd", "pb", "crp", "hcv"],
    "low": ["cd", "pb", "crp"],
    "cd8": ["cd", "pb", "crp"], "cd4": ["cd", "pb", "crp"], "nk": ["cd", "pb", "crp"], "bc": ["cd", "pb", "crp"],
}
# B-P (proportional mapping) is printed for these markers ; B-T (tail mapping) is a read-out on the count
BP_MARKERS = ["lym", "cd8", "cd4", "nk", "bc"]
# B-P verdicts are confirmatory on the count only (audit): a methylation fraction is a share of all leukocytes, so a
# factor that raises neutrophils lowers it with no loss of lymphocytes ; mapping that share onto E would turn
# neutrophilia into immune loss. The fraction B-P lines are read-outs.
BP_CONFIRM = ["lym"]
# sizes fixed at registration from the preflight (K1 allows 1 % either way)
REG_SIZES = {"cbc": 34718, "dnam": 2053, "lym:pfos": 5937, "lym:pfoa": 5937, "lym:cd": 32297, "lym:pb": 32297, "lym:crp": 25475, "lym:hcv":
             30012, "low:pfos": 5937, "low:pfoa": 5937, "low:cd": 32297, "low:pb": 32297, "low:crp": 25475, "low:hcv": 30012, "cd8:cd":
             2052, "cd8:pb": 2052, "cd8:crp": 2053, "cd8:hcv": 2052, "cd4:cd": 2052, "cd4:pb": 2052, "cd4:crp": 2053, "cd4:hcv": 2052,
             "nk:cd": 2052, "nk:pb": 2052, "nk:crp": 2053, "nk:hcv": 2052, "bc:cd": 2052, "bc:pb": 2052, "bc:crp": 2053, "bc:hcv": 2052}

WAVES = [("1999-2000", "", "LAB06", "LAB25", "LAB06", "LAB11", "LAB02", None),
         ("2001-2002", "_B", "L06_B", "L25_B", "L06_B", "L11_B", "L02_B", None),
         ("2003-2004", "_C", "L06COT_C", "L25_C", "L06BMT_C", "L11_C", "L02_C", None),
         ("2005-2006", "_D", "COT_D", "CBC_D", "PBCD_D", "CRP_D", "HEPC_D", "PFC_D"),
         ("2007-2008", "_E", "COTNAL_E", "CBC_E", "PBCD_E", "CRP_E", "HEPC_E", "PFC_E"),
         ("2009-2010", "_F", "COTNAL_F", "CBC_F", "PBCD_F", "CRP_F", "HEPC_F", "PFC_F"),
         ("2011-2012", "_G", "COTNAL_G", "CBC_G", "PBCD_G", None, "HEPC_G", "PFC_G"),
         ("2013-2014", "_H", "COT_H", "CBC_H", "PBCD_H", None, "HEPC_H", None)]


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


def _get(pool, name, cols):
    import pandas as pd
    if name is None:
        return pd.DataFrame(columns=cols, dtype=float)
    x = READ["xpt"](Path(pool) / f"{name}.xpt")
    return x.reindex(columns=cols)


def _pos_log(v):
    """log of a measured concentration ; a stored zero (about 5e-79 in transport files) or a negative is missing"""
    v = np.asarray(v, float)
    ok = v > 1e-6
    return np.where(ok, np.log(np.where(ok, v, 1.0)), np.nan)


def load(pool, dnam_path, blind=False, read_dnam=None):
    """people and columns of E43. blind=True: the marker values are replaced by 1.0 where known (NaN otherwise) and
    their marginal summaries are returned apart, so nothing can set a marker against a factor (power preflight)."""
    import pandas as pd
    rows = []
    for i, (label, suf, cot, cbc, met, crp, hcv, pfc) in enumerate(WAVES):
        de = _get(pool, f"DEMO{suf}", ["RIDAGEYR", "RIAGENDR", "RIDSTATR"])
        x = pd.DataFrame({"wave": float(i), "age": de["RIDAGEYR"], "male": (de["RIAGENDR"] == 1).astype(float),
                          "exam": de["RIDSTATR"]}, index=de.index)
        x["bmi"] = _get(pool, f"BMX{suf}", ["BMXBMI"])["BMXBMI"].reindex(x.index)
        x["mcq220"] = _get(pool, f"MCQ{suf}", ["MCQ220"])["MCQ220"].reindex(x.index)
        x["cot"] = _get(pool, cot, ["LBXCOT"])["LBXCOT"].reindex(x.index)
        c = _get(pool, cbc, ["LBDLYMNO", "LBXWBCSI", "LBXLYPCT"]).reindex(x.index)
        x["lymno"], x["wbc"], x["lypct"] = c["LBDLYMNO"], c["LBXWBCSI"], c["LBXLYPCT"]
        m = _get(pool, met, ["LBXBCD", "LBXBPB"]).reindex(x.index)
        x["cd_raw"], x["pb_raw"] = m["LBXBCD"], m["LBXBPB"]
        x["crp_raw"] = _get(pool, crp, ["LBXCRP"])["LBXCRP"].reindex(x.index) if crp else np.nan
        h = _get(pool, hcv, ["LBDHCV", "LBXHCR"]).reindex(x.index)
        ab, rna = h["LBDHCV"].map({1: 1.0, 2: 0.0}), h["LBXHCR"].map({1: 1.0, 2: 0.0})
        x["hcv"] = pd.concat([ab, rna], axis=1).max(axis=1)            # E20's definition (cell_leads_model.leads)
        if pfc:
            p = _get(pool, pfc, ["LBXPFOS", "LBXPFOA"]).reindex(x.index)
            x["pfos_raw"], x["pfoa_raw"] = p["LBXPFOS"], p["LBXPFOA"]
        else:
            x["pfos_raw"], x["pfoa_raw"] = np.nan, np.nan
        rows.append(x)
    df = pd.concat(rows)
    df = df[~df.index.duplicated()]
    rd = read_dnam or (lambda p: pd.read_sas(p, format="sas7bdat").set_index("SEQN"))
    dn = rd(dnam_path).reindex(columns=list(DNAM_COLS.values()))
    dn.index = dn.index.astype(float)
    df.index = df.index.astype(float)
    for k, col in DNAM_COLS.items():
        df[k] = dn[col].reindex(df.index)
    keep = (df["age"] >= 20) & (df["exam"] == 2) & (df["mcq220"] == 2)
    df = df[keep]
    P = {"seqn": df.index.to_numpy(float), "wave": df["wave"].to_numpy(float), "age": df["age"].to_numpy(float),
         "male": df["male"].to_numpy(float), "bmi": df["bmi"].to_numpy(float), "lcot": _pos_log(df["cot"]),
         "cot": df["cot"].to_numpy(float)}
    for k in ("pfos", "pfoa", "cd", "pb", "crp"):
        P[k] = _pos_log(df[f"{k}_raw"])
    P["hcv"] = df["hcv"].to_numpy(float)
    lym = df["lymno"].to_numpy(float)
    P["lym"] = _pos_log(lym)
    P["low"] = np.where(np.isfinite(lym), (np.round(lym, 1) < LOW_LYM - 1e-9).astype(float), np.nan)
    P["wbc"] = _pos_log(df["wbc"])
    P["lypct"] = df["lypct"].to_numpy(float)
    for k in DNAM_COLS:
        P[k] = df[k].to_numpy(float)
    P["dnam_lym"] = P["cd8"] + P["cd4"] + P["nk"] + P["bc"]
    marker_keys = ["lym", "low", "wbc", "lypct", "cd8", "cd4", "nk", "bc", "dnam_lym"]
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
    return np.isfinite(P["age"]) & np.isfinite(P["male"]) & np.isfinite(P["bmi"]) & np.isfinite(P["lcot"]) & np.isfinite(P["wave"])


def sample_of(P, marker):
    """people of a marker's sample: covariates known and the marker known (count: the blood count ; methylation: the four fractions)"""
    ok = base_ok(P)
    if MSAMPLE[marker] == "cbc":
        return ok & np.isfinite(P["lym"])
    return ok & np.isfinite(P["cd8"]) & np.isfinite(P["cd4"]) & np.isfinite(P["nk"]) & np.isfinite(P["bc"])


def line_rows(P, marker, factor):
    return sample_of(P, marker) & np.isfinite(P[factor])


def covariates(P, rows, with_cot=True):
    """age, age squared, sex, log cotinine (standardised), body-mass index, wave indicators (first wave of the rows as reference)"""
    age = (P["age"][rows] - 50.0) / 10.0
    cols = [np.ones(rows.sum()), age, age ** 2, P["male"][rows], P["bmi"][rows] / 10.0]
    if with_cot:
        c = P["lcot"][rows]
        cols.append((c - c.mean()) / (c.std() or 1.0))
    w = P["wave"][rows]
    for v in sorted(set(w))[1:]:
        cols.append((w == v).astype(float))
    return np.column_stack(cols)


def exposure(P, rows, factor):
    """the factor as it enters: (log value - mean) / SD over the line's people ; a positive/negative factor as 1/0"""
    z = P[factor][rows].astype(float)
    if FKIND.get(factor, "cont") == "bin":
        return z, 1.0
    sd = z.std()
    return (z - z.mean()) / (sd or 1.0), float(sd)


def design(P, marker, factor, with_cot=True):
    rows = line_rows(P, marker, factor)
    z, sd = exposure(P, rows, factor)
    X = np.column_stack([z, covariates(P, rows, with_cot)])
    return rows, X, sd


# ---------------------------------------------------------------- estimators
def ols_many(X, Y):
    """least squares of each column of Y on X ; HC1 standard error of the first coefficient. -> (b, se) arrays over columns"""
    Y = np.asarray(Y, float)
    one = Y.ndim == 1
    if one:
        Y = Y[:, None]
    XtX_inv = np.linalg.pinv(X.T @ X)
    A = XtX_inv @ X.T
    B = A @ Y
    E = Y - X @ B
    n, p = X.shape
    a0 = A[0]
    var = (a0 ** 2) @ (E ** 2) * n / max(n - p, 1)
    b, se = B[0], np.sqrt(var)
    return (b[0], se[0]) if one else (b, se)


def logit_fit(X, y, iters=30):
    """logistic regression by Newton ; -> (coefficient of the first column, its model-based standard error)"""
    y = np.asarray(y, float)
    beta = np.zeros(X.shape[1])
    m = y.mean()
    beta[1] = np.log(max(m, 1e-6) / max(1 - m, 1e-6))   # column 1 is the intercept (column 0 is the factor)
    for _ in range(iters):
        eta = np.clip(X @ beta, -30, 30)
        p = 1.0 / (1.0 + np.exp(-eta))
        W = p * (1 - p)
        H = X.T @ (X * W[:, None]) + 1e-9 * np.eye(X.shape[1])
        g = X.T @ (y - p)
        step = np.linalg.solve(H, g)
        beta = beta + step
        if np.max(np.abs(step)) < 1e-8:
            break
    eta = np.clip(X @ beta, -30, 30)
    p = 1.0 / (1.0 + np.exp(-eta))
    H = X.T @ (X * (p * (1 - p))[:, None])
    cov = np.linalg.pinv(H)
    return float(beta[0]), float(np.sqrt(max(cov[0, 0], 0.0)))


def p_lower(b, se):
    """one-sided p for 'the factor lowers the marker' (coefficient below 0)"""
    return norm.cdf(np.asarray(b, float) / np.where(np.asarray(se) > 0, se, np.inf))


def p_weak(marker, b, se):
    """one-sided p for 'the factor weakens the marker': a lower count or fraction, more lymphopenia"""
    return p_upper(WEAK[marker] * np.asarray(b, float), se)


def p_upper(b, se):
    return norm.sf(np.asarray(b, float) / np.where(np.asarray(se) > 0, se, np.inf))


def holm(pvals, alpha=ALPHA):
    """Holm step-down ; -> list of booleans (rejected) in the order given"""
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


def fit_line(P, marker, factor, y=None, rows_X=None):
    """one line: marker on the factor and the covariates. -> dict(b, se, n, p)"""
    rows, X, sd = rows_X or design(P, marker, factor)
    yy = P[marker][rows] if y is None else y
    if MFIT[marker] == "logit":
        b, se = logit_fit(X, yy)
    else:
        b, se = ols_many(X, yy)
    return {"b": float(b), "se": float(se), "n": int(rows.sum()), "p": float(p_weak(marker, b, se)), "sdf": sd}


# ---------------------------------------------------------------- verdict rules
def b_verdicts(lines, family, confirm, gates):
    """maillon b for one marker. lines: {factor: fit}. Holm over the registered confirmatory factors of the marker ;
    a confirmatory line whose gate failed keeps its place in the Holm count with p = 1 and reads UNINFORMATIVE.
    -> {factor: verdict}"""
    conf = [f for f in family if f in confirm]
    ps = [lines[f]["p"] if gates.get(f, 0.0) >= GATE else 1.0 for f in conf]
    rej = dict(zip(conf, holm(ps))) if conf else {}
    out = {}
    for f in family:
        if f not in confirm:
            out[f] = "READ-OUT"
        elif gates.get(f, 0.0) < GATE:
            out[f] = "UNINFORMATIVE"
        else:
            out[f] = "CONFIRMED" if rej[f] else "REFUTED"
    return out


def threshold(factor, gamma=GAMMA[0]):
    """relative loss of the marker per SD of the factor (or for a positive) at which R, through the proportional mapping,
    predicts the logged upper limit: (U - 1) / Gamma"""
    return (LOGGED[factor][2] - 1.0) / gamma


def rel_loss(marker, b, mean):
    """relative loss of the marker implied by a coefficient: count on the log scale -> 1 - exp(b) ; fraction -> -b / mean"""
    if marker == "lym":
        return 1.0 - np.exp(b)
    return -np.asarray(b, float) / mean


def predicted_bp(marker, b, se, mean, rng, n=N_MC):
    """R with the proportional mapping: E falls by the relative loss of the marker ; HR = 1 + Gamma * max(loss, 0).
    Draws: the coefficient (normal), Gamma (normal from its interval). -> (median, 2.5th, 97.5th)"""
    g = rng.normal(GAMMA[0], (GAMMA[2] - GAMMA[1]) / 3.92, n)
    bb = rng.normal(b, se, n)
    hr = 1.0 + g * np.maximum(rel_loss(marker, bb, mean), 0.0)
    return float(np.median(hr)), float(np.percentile(hr, 2.5)), float(np.percentile(hr, 97.5))


def bp_verdict(bverdict, pred, factor):
    """R refuted for this factor if the whole interval of its predicted HR lies above the logged upper limit"""
    U = LOGGED[factor][2]
    if threshold(factor) > 1.0:
        return "CANNOT REFUTE (a loss above 100 % would be needed ; read-out)"
    if bverdict != "CONFIRMED":
        return "NOT READ (maillon b not CONFIRMED)"
    _, lo, hi = pred
    if lo > U:
        return "REFUTED"
    if hi <= U:
        return "SURVIVES"
    return "UNINFORMATIVE"


def bp_final(m, f, bverdict, pred, confirm_m, bpgate):
    """the printed B-P label: the rule ; a read-out on a fraction or for a read-out factor ; UNINFORMATIVE if the B-P gate failed"""
    v = bp_verdict(bverdict, pred, f)
    if (f not in confirm_m or m not in BP_CONFIRM) and not v.startswith("CANNOT"):
        return f"READ-OUT (the rule would give: {v}{' ; a share of leukocytes' if m not in BP_CONFIRM else ''})"
    if not v.startswith(("CANNOT", "NOT READ")) and bpgate < GATE:
        return "UNINFORMATIVE (B-P gate)"
    return v


def bt_predicted(dp, de_l=DE_L[0], gamma=GAMMA[0]):
    """R with the tail mapping (E38 B2): E lower by min(DE_L, 1) in the lymphopenic only ; a factor that changes the
    share of lymphopenia by dp predicts HR = 1 + Gamma * min(DE_L, 1) * dp"""
    return 1.0 + gamma * min(de_l, 1.0) * dp


def bt_max(pl, sd_res, gamma=GAMMA[2]):
    """the largest HR the tail mapping can predict for one factor (audit: the bound of the ADJUSTED slope). The slope of the
    lymphopenia indicator L on the entered factor z, at fixed covariates, is cov(L, z_res) / var(z_res), z_res the part of z
    not explained by the covariates ; |cov(L, z_res)| <= sd(L) sd(z_res), so |dp| <= sqrt(pl (1 - pl)) / sd(z_res), pl the
    share of lymphopenia among the line's people. The unadjusted bound sqrt(p0 (1 - p0)) holds only without covariates.
    Gamma at its upper limit and min(DE_L, 1) = 1: the largest value the mapping allows."""
    return 1.0 + gamma * 1.0 * np.sqrt(pl * (1 - pl)) / sd_res


def resid_sd(X):
    """SD of the entered factor (column 0) once the covariates (other columns) are removed by least squares"""
    z, C = X[:, 0], X[:, 1:]
    r = z - C @ np.linalg.lstsq(C, z, rcond=None)[0]
    return float(r.std())


def bt_line(f, dp, sdp, pl, sd_res):
    hmax = bt_max(pl, sd_res)
    tail = "cannot refute: the largest HR is under U" if hmax <= LOGGED[f][2] else "could refute in principle (bound above U)"
    return (f"B-T read-out {FNAME[f]} (tail mapping of E38 B2): change in the share of lymphopenia {dp:+.4f} [{dp - 1.96 * sdp:+.4f}, "
            f"{dp + 1.96 * sdp:+.4f}] ; predicted HR {bt_predicted(dp):.4f} ; largest HR this mapping can predict {hmax:.3f} "
            f"(lymphopenia {100 * pl:.2f} % in the line, factor SD at fixed covariates {sd_res:.3f}, Gamma {GAMMA[2]}) against U "
            f"{LOGGED[f][2]:.3f} : {tail}")


def abs_line(P, m, f):
    """read-out (audit): the methylation fraction turned into an estimated cell count (fraction x white-cell count, 10^9/L),
    which a rise of neutrophils does not lower. -> dict(b, se, n, p, mean, rel)"""
    rows = line_rows(P, m, f) & np.isfinite(P["wbc"])
    y = (P[m] * np.exp(P["wbc"]))[rows]
    z, _ = exposure(P, rows, f)
    X = np.column_stack([z, covariates(P, rows)])
    b, se = ols_many(X, y)
    mean = float(y.mean())
    return {"b": float(b), "se": float(se), "n": int(rows.sum()), "p": float(p_weak(m, b, se)), "mean": mean, "rel": float(-b / mean)}


def ka_rule(b, se, gate):
    if gate < GATE:
        return "UNINFORMATIVE"
    return "PASS" if (b > 0 and p_upper(b, se) < KA_P) else "FAIL"


def null_limit(n):
    """largest count of loops with a CONFIRMED line that is still compatible with a rate of 5 % (99th percentile)"""
    return int(binom.ppf(0.99, n, 0.05))


# ---------------------------------------------------------------- power on the real design (simulated markers)
def world_marker(P, marker, rng, n_w, planted=None, beta=0.0, p0=None):
    """simulated markers for the marker's sample, in marker-SD units: beta * z(planted factor) + N(0, 1) noise ; the
    covariates are left out because least squares removes them exactly (a residual SD of 1 is conservative: the real
    residual SD is below the marginal one). Lymphopenia: a latent count below the p0 quantile. -> (rows, Y n x n_w)"""
    rows = sample_of(P, marker)
    n = rows.sum()
    Y = rng.standard_normal((n, n_w))
    if planted is not None and beta != 0.0:
        fr = line_rows(P, marker, planted)[rows]
        z, _ = exposure(P, line_rows(P, marker, planted), planted)
        Y[fr] += beta * z[:, None]
    if MFIT[marker] == "logit":
        Y = (Y < norm.ppf(p0)).astype(float)
    return rows, Y


def family_rejections(P, marker, rows, Y, confirm, designs=None):
    """for each world (column of Y): which confirmatory factors pass Holm. -> {factor: bool array}, {factor: (b, se) arrays}"""
    fam = [f for f in FAMILY[marker] if f in confirm]
    est, ps = {}, {}
    for f in fam:
        r, X, _ = designs[f] if designs else design(P, marker, f)
        sub = Y[r[rows]]
        if MFIT[marker] == "logit":
            bs, ses = zip(*[logit_fit(X, sub[:, j]) for j in range(sub.shape[1])])
            b, se = np.array(bs), np.array(ses)
        else:
            b, se = ols_many(X, sub)
        est[f], ps[f] = (b, se), p_weak(marker, b, se)
    nw = Y.shape[1]
    rej = {f: np.zeros(nw, bool) for f in fam}
    for j in range(nw):
        rr = holm([ps[f][j] for f in fam]) if fam else []
        for f, v in zip(fam, rr):
            rej[f][j] = v
    return rej, est


def power_b(P, marker, factor, rng, confirm, n_w=N_GATE, beta=None, p0=None, designs=None):
    """share of worlds where the planted factor's line is CONFIRMED (Holm over the marker's confirmatory factors)"""
    beta = SMALL[FKIND[factor]] if beta is None else beta
    rows, Y = world_marker(P, marker, rng, n_w, factor, beta, p0)
    rej, _ = family_rejections(P, marker, rows, Y, confirm if factor in confirm else list(confirm) + [factor], designs)
    return float(rej[factor].mean())


def power_bp(P, marker, factor, rng, margin, scale=1.0, n_w=N_BP, designs=None, confirm=None):
    """B-P on the real design: the factor lowers the marker by scale x the threshold relative loss. -> shares of
    (not SURVIVES, REFUTED), the B line read only where maillon b is CONFIRMED"""
    r_star = threshold(factor) * scale
    mean, sd = margin["mean"], margin["sd"]
    if r_star >= 1.0:
        return float("nan"), float("nan")
    b_raw = np.log(1.0 - r_star) if marker == "lym" else -r_star * mean
    beta = b_raw / sd
    confirm = confirm or [factor]
    rows, Y = world_marker(P, marker, rng, n_w, factor, beta)
    rej, est = family_rejections(P, marker, rows, Y, confirm if factor in confirm else list(confirm) + [factor], designs)
    b, se = est[factor]
    notsurv, refuted = 0, 0
    for j in range(n_w):
        bv = "CONFIRMED" if rej[factor][j] else "REFUTED"
        pred = predicted_bp(marker, b[j] * sd, se[j] * sd, mean, rng, n=2000)
        v = bp_verdict(bv, pred, factor)
        notsurv += v != "SURVIVES"
        refuted += v == "REFUTED"
    return notsurv / n_w, refuted / n_w


def power_ka(P, which, rng, margins, n_w=N_GATE):
    """known answers on the real design with the effect planted from the literature:
    KA1 white cells (log) +0.148 for cotinine of 10 ng/mL or more (Tollerud 1989: 8.50 against 7.33) ;
    KA2 lymphocytes (log) +0.074 (half of it, Higuchi 2016 gives no size) ; KA3 r = 0.30 between the methylation
    lymphocyte share and the counted lymphocyte percentage (half of Koestler 2013's 0.61)."""
    if which in ("KA1", "KA2"):
        rows = base_ok(P) & np.isfinite(P["lym"]) & np.isfinite(P["wbc"])
        X = ka_design(P, rows)
        smoker = (P["cot"][rows] >= CUT_SMOKER).astype(float)
        key = "wbc" if which == "KA1" else "lym"
        size = (0.148 if which == "KA1" else 0.074) / margins[key]["sd"]
        Y = rng.standard_normal((rows.sum(), n_w)) + size * smoker[:, None]
        b, se = ols_many(X, Y)
        return float(np.mean((b > 0) & (p_upper(b, se) < KA_P)))
    rows = ka3_rows(P)
    n = rows.sum()
    x = rng.standard_normal((n, n_w))
    y = 0.30 * x + np.sqrt(1 - 0.09) * rng.standard_normal((n, n_w))
    hits = 0
    for j in range(n_w):
        b, se = ols_many(np.column_stack([x[:, j], np.ones(n)]), y[:, j])
        hits += (b > 0) and (p_upper(b, se) < KA_P)
    return hits / n_w


def ka_design(P, rows):
    c = P["lcot"][rows]
    z = (c - c.mean()) / c.std()
    return np.column_stack([z, covariates(P, rows, with_cot=False)])


def ka3_rows(P):
    return sample_of(P, "cd8") & np.isfinite(P["lypct"])


# ---------------------------------------------------------------- null loops
def strata(P, rows):
    band = np.floor(np.clip(P["age"][rows], 20, 89) / 10.0)
    return P["wave"][rows] * 100 + P["male"][rows] * 10 + band


def permute_factors(P, rng):
    """the block of factors of each person is exchanged with that of another person of the same wave, sex and ten-year age
    band (all people of the file with covariates) ; markers and covariates stay. -> a copy of P"""
    Q = dict(P)
    rows = base_ok(P)
    idx = np.flatnonzero(rows)
    st = strata(P, rows)
    new = idx.copy()
    for s in np.unique(st):
        sel = np.flatnonzero(st == s)
        new[sel] = idx[sel][rng.permutation(sel.size)]
    for f in FKEYS:
        v = P[f].copy()
        v[idx] = P[f][new]
        Q[f] = v
    return Q


def null_loops(P, rng, n_loops, confirm):
    """-> {marker: number of loops with at least one CONFIRMED line}"""
    hits = {m: 0 for m in MKEYS if confirm.get(m)}
    for _ in range(n_loops):
        Q = permute_factors(P, rng)
        for m in hits:
            fits = {f: fit_line(Q, m, f) for f in confirm[m]}
            v = b_verdicts(fits, FAMILY[m], confirm[m], {f: 1.0 for f in confirm[m]})
            hits[m] += any(x == "CONFIRMED" for x in v.values())
    return hits


# ---------------------------------------------------------------- safeguard K5: the borrowed numbers are printed in the logs
def norm_space(s):
    return re.sub(r"\s+", " ", s).strip()


def k5_check(results_dir, immunity_json=None):
    """every logged number used here is found verbatim in its log (spaces normalised) ; Gamma matches immunity.json"""
    import json
    bad = []
    for key, (*_, fname, text) in LOGGED.items():
        p = Path(results_dir) / fname
        if not p.is_file() or norm_space(text) not in norm_space(p.read_text(encoding="utf-8", errors="replace")):
            bad.append(key)
    for fname, text in GAMMA_TEXT:
        p = Path(results_dir) / fname
        if not p.is_file() or norm_space(text) not in norm_space(p.read_text(encoding="utf-8", errors="replace")):
            bad.append(text[:30])
    if immunity_json is not None:
        j = json.loads(Path(immunity_json).read_text(encoding="utf-8"))
        g, gn = j["pop_gamma_specific_transplant"], j["pop_gamma_specific_transplant_nonhaem"]
        if (g["value"], g["low"], g["high"]) != GAMMA or (gn["value"], gn["low"], gn["high"]) != GAMMA_NH:
            bad.append("immunity.json")
    return bad


# ---------------------------------------------------------------- the analysis
HEAD = ("E43 — CANDIDATE IMMUNE-WEAKENING FACTORS AGAINST MEASURED IMMUNE MARKERS, THEN MODEL R AGAINST THE CANCER-DEATH "
        "ASSOCIATIONS ALREADY PRINTED (NHANES 1999-2014; adults never told they had a cancer; unweighted; NO DEATH IS READ "
        "IN THIS TEST; associations, not causes; nothing here is about a person)")


def fmt_hr(t):
    return f"{t[0]:.3f} [{t[1]:.3f}, {t[2]:.3f}]"


def analyse(P, rng, results_dir, immunity_json, reg_sizes, confirm=CONFIRMATORY, n_gate=N_GATE, n_bp=N_BP, n_null=N_NULL,
            n_mc=N_MC, record=None):
    """the run, in the registered order. -> dict of verdicts (or {'stopped': reason})"""
    rec = record if record is not None else []
    res = {}
    # K1 sizes
    sizes = {"cbc": int(sample_of(P, "lym").sum()), "dnam": int(sample_of(P, "cd8").sum())}
    for m in MKEYS:
        for f in FAMILY[m]:
            sizes[f"{m}:{f}"] = int(line_rows(P, m, f).sum())
    bad = [k for k, v in reg_sizes.items() if abs(sizes.get(k, -10 ** 9) - v) > max(0.01 * v, 2)]
    say(f"[{'PASS' if not bad else 'FAIL'}] K1 sample sizes against the registered ones (1 % allowed): blood-count sample {sizes['cbc']}, "
        f"methylation sample {sizes['dnam']}" + (f" ; differ: {', '.join(bad)}" if bad else ""))
    if bad:
        return stop(res, "K1")
    # K2 coding
    p0 = float(np.nanmean(P["low"][sample_of(P, "lym")]))
    hpos = int(np.nansum(P["hcv"][sample_of(P, "lym")]))
    k2 = (0.005 < p0 < 0.08) and all(np.nanmin(P[k][sample_of(P, "cd8")]) >= 0 and np.nanmax(P[k][sample_of(P, "cd8")]) <= 1 for k in DNAM_COLS)
    say(f"[{'PASS' if k2 else 'FAIL'}] K2 coding: lymphopenia in the blood-count sample {100 * p0:.2f} % (0.5 to 8 % needed) ; "
        f"hepatitis C positive {hpos} ; methylation fractions within [0, 1]")
    if not k2:
        return stop(res, "K2")
    # K5 borrowed numbers
    bad5 = k5_check(results_dir, immunity_json)
    say(f"[{'PASS' if not bad5 else 'FAIL'}] K5 the borrowed numbers are printed verbatim: " + " ; ".join(
        f"{FNAME[k].split(' (')[0]} {fmt_hr(LOGGED[k][:3])} ({LOGGED[k][4]})" for k in FKEYS) + " ; Gamma 0.802 [0.761, 0.857], "
        "0.536 [0.495, 0.591], deficit of E 1.250 [0.769, 1.804] (immune_known_answer_log.txt, immunity.json)" + (f" ; missing: {bad5}" if bad5 else ""))
    if bad5:
        return stop(res, "K5")
    margins = {k: marginal(P[k][sample_of(P, "lym" if k in ("lym", "wbc") else "cd8")]) for k in ("lym", "wbc", "cd8", "cd4", "nk", "bc")}
    # gates (simulated markers on the real design ; no real marker is set against a factor)
    rec.append("gates")
    say("POWER GATES (simulated markers on the real people, factors and covariates ; smallest effect worth knowing "
        f"{SMALL['cont']} SD per SD, {SMALL['bin']} SD for a positive ; one-sided Holm 0.05 ; floor {GATE})")
    gates = {}
    for m in MKEYS:
        des = {f: design(P, m, f) for f in FAMILY[m]}
        gates[m] = {}
        for f in FAMILY[m]:
            gates[m][f] = power_b(P, m, f, rng, confirm[m], n_w=n_gate, p0=p0, designs=des)
        say(f"  {MNAME[m]}: " + " ; ".join(f"{f} {gates[m][f]:.2f}{'' if f in confirm[m] else ' (read-out)'}" for f in FAMILY[m]))
    bpg = {}
    say("  B-P gates (the factor lowers the marker by the threshold loss (U - 1)/Gamma ; share of worlds that do NOT print SURVIVES, floor 0.80 ; "
        "and, read-out, share REFUTED at 1.5 x the threshold)")
    for m in BP_CONFIRM:
        des = {f: design(P, m, f) for f in FAMILY[m]}
        for f in confirm[m]:
            if threshold(f) > 1.0:
                bpg[(m, f)] = float("nan")
                continue
            ns, _ = power_bp(P, m, f, rng, margins[m], 1.0, n_bp, des, confirm[m])
            _, rf = power_bp(P, m, f, rng, margins[m], 1.5, n_bp, des, confirm[m])
            bpg[(m, f)] = ns
            say(f"    {MNAME[m]} / {f}: threshold loss {threshold(f):.3f} ; not SURVIVES {ns:.2f} ; REFUTED at 1.5 x {rf:.2f}")
    kag = {k: power_ka(P, k, rng, margins, n_gate) for k in ("KA1", "KA2", "KA3")}
    say("  known answers: " + " ; ".join(f"{k} {v:.2f}" for k, v in kag.items()))
    # known answers (real markers against cotinine ; methylation against the count)
    rec.append("known answers")
    rows = base_ok(P) & np.isfinite(P["lym"]) & np.isfinite(P["wbc"])
    X = ka_design(P, rows)
    b1, s1 = ols_many(X, P["wbc"][rows])
    b2, s2 = ols_many(X, P["lym"][rows])
    r3 = ka3_rows(P)
    xs = P["dnam_lym"][r3]
    ys = P["lypct"][r3]
    xs, ys = (xs - xs.mean()) / xs.std(), (ys - ys.mean()) / ys.std()
    b3, s3 = ols_many(np.column_stack([xs, np.ones(xs.size)]), ys)
    ka = {"KA1": ka_rule(b1, s1, kag["KA1"]), "KA2": ka_rule(b2, s2, kag["KA2"]), "KA3": ka_rule(b3, s3, kag["KA3"])}
    say(f"[{ka['KA1']}] KA1 cotinine raises the white-cell count (Tollerud 1989 ; Higuchi 2016): {b1:+.4f} log units per SD of log cotinine "
        f"[{b1 - 1.96 * s1:+.4f}, {b1 + 1.96 * s1:+.4f}], {rows.sum()} adults (one-sided p under {KA_P} needed ; gate {kag['KA1']:.2f})")
    say(f"[{ka['KA2']}] KA2 cotinine raises the lymphocyte count (Higuchi 2016 ; Tollerud 1989): {b2:+.4f} log units per SD "
        f"[{b2 - 1.96 * s2:+.4f}, {b2 + 1.96 * s2:+.4f}] (gate {kag['KA2']:.2f})")
    say(f"[{ka['KA3']}] KA3 the methylation lymphocyte share (CD8 T + CD4 T + NK + B) follows the counted lymphocyte percentage "
        f"(Koestler 2013): r {b3:+.3f} [{b3 - 1.96 * s3:+.3f}, {b3 + 1.96 * s3:+.3f}], {r3.sum()} adults (gate {kag['KA3']:.2f})")
    if any(v != "PASS" for v in ka.values()):
        return stop(res, "known answer")
    # K4 null loops (real markers, factors exchanged)
    rec.append("null loops")
    hits = null_loops(P, rng, n_null, confirm)
    lim = null_limit(n_null)
    k4 = all(v <= lim for v in hits.values())
    say(f"[{'PASS' if k4 else 'FAIL'}] K4 null loops (the factors of each person exchanged within wave, sex and ten-year age band, {n_null} loops): "
        "loops with a CONFIRMED line " + " ; ".join(f"{MNAME[m].split(' (')[0]} {v}" for m, v in hits.items()) + f" ; limit {lim} each")
    if not k4:
        return stop(res, "K4")
    # maillon b
    rec.append("maillon b")
    say("MAILLON b — DOES THE FACTOR LOWER THE MARKER? (coefficient per SD of the log factor, or for a positive ; marker in its own SD for the "
        "fractions and in log units for the count ; one-sided Holm 0.05 over the confirmatory factors of each marker)")
    fits, bv = {}, {}
    for m in MKEYS:
        fits[m] = {f: fit_line(P, m, f) for f in FAMILY[m]}
        bv[m] = b_verdicts(fits[m], FAMILY[m], confirm[m], gates[m])
        for f in FAMILY[m]:
            r = fits[m][f]
            up = p_weak(m, -r["b"], r["se"])
            say(f"b {MNAME[m]} / {FNAME[f]}: {r['b']:+.4f} [{r['b'] - 1.96 * r['se']:+.4f}, {r['b'] + 1.96 * r['se']:+.4f}], {r['n']} adults, "
                f"one-sided p (weakens: lower, or more lymphopenia) {r['p']:.3g} ; (the other way, read-out) {up:.3g} ; gate {gates[m][f]:.2f} : {bv[m][f]}")
    res["b"] = bv
    # R chain
    rec.append("R chain")
    say("R CHAIN — PREDICTED EFFECT ON DEATH FROM CANCER = 1 + Gamma x (loss of E), against the logged upper limit U")
    sub = np.random.default_rng(SEED + 1)
    res["bp"] = {}
    for m in BP_MARKERS:
        mean = margins[m]["mean"]
        for f in FAMILY[m]:
            r = fits[m][f]
            pred = predicted_bp(m, r["b"], r["se"], mean, sub, n=n_mc)
            v = bp_final(m, f, bv[m][f], pred, confirm[m], bpg.get((m, f), 0.0))
            res["bp"][(m, f)] = v
            say(f"B-P {MNAME[m]} / {FNAME[f]} (R AND the proportional mapping, jointly ; an assumption): relative loss {float(rel_loss(m, r['b'], mean)):+.3f} per unit ; "
                f"predicted HR {fmt_hr(pred)} ; logged {fmt_hr(LOGGED[f][:3])} ; threshold loss {threshold(f):.3f} : {v}")
    for f in FAMILY["low"]:
        rr, X, _ = design(P, "low", f)
        dp, sdp = ols_many(X, P["low"][rr])
        say(bt_line(f, dp, sdp, float(np.mean(P["low"][rr])), resid_sd(X)))
    rec.append("read-outs")
    say("READ-OUT (audit) — METHYLATION FRACTIONS AS ESTIMATED CELL COUNTS (fraction x white-cell count of the same visit ; a rise of "
        "neutrophils does not lower these) ; no verdict")
    res["abs"] = {}
    for m in ("cd8", "cd4", "nk", "bc"):
        for f in FAMILY[m]:
            a = abs_line(P, m, f)
            res["abs"][(m, f)] = a
            say(f"b-abs read-out {MNAME[m].split(' (')[0]} count (estimated) / {FNAME[f]}: {a['b']:+.5f} x 10^9/L [{a['b'] - 1.96 * a['se']:+.5f}, "
                f"{a['b'] + 1.96 * a['se']:+.5f}], {a['n']} adults ; relative loss {a['rel']:+.3f} ; one-sided p (lower) {a['p']:.3g} : READ-OUT")
    say("E43: lines printed above ; one run ; no death was read")
    return res


def stop(res, which):
    say(f"E43: UNINFORMATIVE (safeguard {which} failed ; no verdict line)")
    res["stopped"] = which
    return res


def guarded(fn):
    try:
        fn()
        return 0
    except BaseException as err:       # an interruption is handled the same way
        say(f"E43: UNINFORMATIVE (the run stopped on an error: {type(err).__name__}: {clean(err)} ; any verdict line printed above it is void)")
        return 1


def claim(log):
    try:
        with open(log, "x") as f:
            f.write(HEAD + "\n  THE RUN HAS STARTED ; this file is rewritten when the run ends ; if this line is the last one, the run did not end\n")
        return True
    except FileExistsError:
        print(f"E43 has already been launched: {Path(log).name} exists ; the pre-registration allows one run ; nothing was computed and nothing was written")
        return False


USAGE = "usage: python3 -P sim/factors_immune_markers.py POOL DNAM   |   python3 -P sim/factors_immune_markers.py --selftest"


def parse(argv):
    """strict: exactly ['--selftest'] or two existing paths (a directory, a file) and no option. -> ('selftest',) | ('run', pool, dnam) | None"""
    if argv == ["--selftest"]:
        return ("selftest",)
    if len(argv) != 2 or any(a.startswith("-") for a in argv):
        return None
    pool, dnam = Path(argv[0]), Path(argv[1])
    if not pool.is_dir() or not dnam.is_file():
        return None
    return ("run", pool, dnam)


def main(argv=None, here=HERE):
    argv = sys.argv[1:] if argv is None else argv
    a = parse(argv)
    if a is None:
        print(USAGE)
        return 2
    if a[0] == "selftest":
        return selftest()
    results = here.parent / "results"
    immunity = here.parent / "callens_maurin" / "immunity.json"
    if not results.is_dir() or not immunity.is_file():
        print(USAGE + "   (the script must be in sim/, beside results/ and callens_maurin/)")
        return 2
    log = results / LOG
    if not claim(log):
        return 3
    OUT.clear()
    say(HEAD)
    rng = np.random.default_rng(SEED)

    def body():
        P, _ = load(a[1], a[2])
        analyse(P, rng, results, immunity, REG_SIZES)

    code = guarded(body)
    log.write_text("\n".join(OUT) + "\n")
    return code


# ---------------------------------------------------------------- self-test (simulated people and made-up tables only)
def sim_world(rng, n=12000, n_dnam=2000, lym=None, frac=None, smoke_wbc=0.148, smoke_lym=0.074, ka3_r=True, hcv_rate=0.04):
    """simulated people of the schema of load(). lym: {factor: log units per SD} on the count ; frac: {(marker, factor):
    fraction units per SD} on a methylation fraction. Smoking raises white cells and lymphocytes (the known answers)."""
    lym, frac = lym or {}, frac or {}
    wave = rng.integers(0, 8, n).astype(float)
    age = rng.uniform(20, 85, n)
    male = rng.integers(0, 2, n).astype(float)
    bmi = rng.normal(28, 6, n)
    smoker = (rng.random(n) < 0.25).astype(float)
    cot = np.exp(np.where(smoker == 1, rng.normal(5, 1, n), rng.normal(-3, 1.5, n)))
    P = {"seqn": np.arange(n, dtype=float), "wave": wave, "age": age, "male": male, "bmi": bmi, "cot": cot, "lcot": np.log(cot)}
    P["cd"] = -1 + 0.8 * smoker + 0.01 * (age - 50) + rng.normal(0, 0.6, n)
    P["pb"] = 0.3 + 0.01 * (age - 50) + 0.3 * male + rng.normal(0, 0.6, n)
    P["crp"] = np.where(wave <= 5, -1.5 + 0.05 * (bmi - 28) + rng.normal(0, 1.1, n), np.nan)
    pf = (wave >= 3) & (wave <= 6) & (rng.random(n) < 1 / 3)
    P["pfos"] = np.where(pf, 2.4 + rng.normal(0, 0.9, n), np.nan)
    P["pfoa"] = np.where(pf, 1.1 + 0.5 * (P["pfos"] - 2.4) + rng.normal(0, 0.6, n), np.nan)
    P["hcv"] = (rng.random(n) < hcv_rate * (1 + smoker)).astype(float)
    z = {f: np.where(np.isfinite(P[f]), (P[f] - np.nanmean(P[f])) / np.nanstd(P[f]), 0.0) for f in FKEYS}
    z["hcv"] = P["hcv"]
    sd_all = np.sqrt(0.31 ** 2 + sum(b ** 2 for b in lym.values()))
    ll = np.log(1.05) + 1.93 * sd_all - smoke_lym * 0.25 + smoke_lym * smoker + rng.normal(0, 0.31, n)   # about 2.7 % under 1.1
    for f, b in lym.items():
        ll = ll + b * z[f]
    P["lym"] = ll
    cnt = np.round(np.exp(ll), 1)
    P["low"] = (cnt < LOW_LYM - 1e-9).astype(float)
    P["wbc"] = 1.94 + smoke_wbc * smoker + rng.normal(0, 0.27, n)
    dn = (wave <= 1) & (age >= 50)
    dn &= np.cumsum(dn) <= n_dnam
    base = {"cd8": 0.094, "cd4": 0.167, "nk": 0.06, "bc": 0.068}
    for m, mu in base.items():
        v = mu + rng.normal(0, 0.45 * mu, n)
        for (mm, f), b in frac.items():
            if mm == m:
                v = v + b * z[f]
        P[m] = np.where(dn, np.clip(v, 0, 1), np.nan)
    P["dnam_lym"] = P["cd8"] + P["cd4"] + P["nk"] + P["bc"]
    noise = rng.normal(0, 6, n)
    P["lypct"] = 30 + (60 * (np.nan_to_num(P["dnam_lym"], nan=0.39) - 0.39) if ka3_r else 0) + noise
    return P


def fake_results(d, drop=None):
    """a results/ directory holding the lines K5 looks for (one dropped on request) and a callens_maurin/immunity.json"""
    d = Path(d)
    (d / "results").mkdir(parents=True, exist_ok=True)
    (d / "callens_maurin").mkdir(exist_ok=True)
    texts = {}
    for key, (*_, fname, text) in LOGGED.items():
        if key != drop:
            texts.setdefault(fname, []).append("    " + text.replace(" ", "   ", 1) + " Bonferroni [...]")
    for fname, text in GAMMA_TEXT:
        texts.setdefault(fname, []).append("  " + text)
    for fname, lines in texts.items():
        (d / "results" / fname).write_text("header\n" + "\n".join(lines) + "\n")
    import json
    (d / "callens_maurin" / "immunity.json").write_text(json.dumps({
        "pop_gamma_specific_transplant": {"value": 0.802, "low": 0.761, "high": 0.857},
        "pop_gamma_specific_transplant_nonhaem": {"value": 0.536, "low": 0.495, "high": 0.591}}))
    return d / "results", d / "callens_maurin" / "immunity.json"


def fake_tables():
    """made-up survey tables for the loader: two people per wave plus edge cases, and a methylation table"""
    import pandas as pd
    T = {}
    for i, (label, suf, cot, cbc, met, crp, hcv, pfc) in enumerate(WAVES):
        s = [1000 * i + j for j in range(1, 6)]
        T[f"DEMO{suf}"] = pd.DataFrame({"SEQN": s, "RIDAGEYR": [30, 55, 19, 60, 70], "RIAGENDR": [1, 2, 1, 2, 1], "RIDSTATR": [2, 2, 2, 1, 2]})
        T[f"BMX{suf}"] = pd.DataFrame({"SEQN": s, "BMXBMI": [25.0, 30.0, 22.0, 27.0, 31.0]})
        T[f"MCQ{suf}"] = pd.DataFrame({"SEQN": s, "MCQ220": [2, 2, 2, 2, 1]})
        T[cot] = pd.DataFrame({"SEQN": s, "LBXCOT": [0.05, 200.0, 1.0, 1.0, 1.0]})
        T[cbc] = pd.DataFrame({"SEQN": s, "LBDLYMNO": [1.0, 1.1, 2.0, 2.0, 2.0], "LBXWBCSI": [6.0, 7.0, 6.0, 6.0, 6.0], "LBXLYPCT": [20.0, 30.0, 30.0, 30.0, 30.0]})
        if met in T:
            T[met] = T[met].assign(LBXBCD=[0.2, 0.5, 0.3, 0.3, 0.3], LBXBPB=[1.0, 2.0, 1.0, 1.0, 1.0])
        else:
            T[met] = pd.DataFrame({"SEQN": s, "LBXBCD": [0.2, 0.5, 0.3, 0.3, 0.3], "LBXBPB": [1.0, 2.0, 1.0, 1.0, 1.0]})
        if crp:
            T[crp] = pd.DataFrame({"SEQN": s, "LBXCRP": [0.1, 5e-79, 0.2, 0.2, 0.2]})
        cols = {"SEQN": s, "LBXHCR": [2, 1, 2, 2, 2]}
        if suf != "_H":
            cols["LBDHCV"] = [1, 2, 2, 2, 2]
        T[hcv] = pd.DataFrame(cols) if hcv not in T else T[hcv].assign(**{k: v for k, v in cols.items() if k != "SEQN"})
        if pfc:
            T[pfc] = pd.DataFrame({"SEQN": s, "LBXPFOS": [5.0, 10.0, 1.0, 1.0, 1.0], "LBXPFOA": [2.0, 4.0, 1.0, 1.0, 1.0]})
    dn = pd.DataFrame({"SEQN": [1002.0, 2.0, 7002.0], "CD8TPP": [0.1, 0.2, 0.3], "CD4TPP": [0.2, 0.1, 0.1], "Nkcell": [0.05, 0.05, 0.05],
                       "Bcell": [0.06, 0.06, 0.06]}).set_index("SEQN")
    return T, dn


def selftest() -> int:
    import json
    import tempfile
    import time
    clock = time.process_time()
    ok = {}

    def check(name, cond, detail=""):
        ok[name] = bool(cond)
        print(f"  [{'ok' if cond else 'FAILED'}] {name}" + (f" ({detail})" if detail else ""), flush=True)

    rng = np.random.default_rng(7)
    print("E43 SELF-TEST (simulated people and made-up tables only ; writes no log)")
    # --- estimators
    X = np.column_stack([rng.normal(size=500), np.ones(500), rng.normal(size=500)])
    y = 0.3 * X[:, 0] + X[:, 2] + rng.normal(size=500) * (1 + np.abs(X[:, 0]))
    b, se = ols_many(X, y)
    bl = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ bl
    Bread = np.linalg.inv(X.T @ X)
    V = Bread @ (X.T * e ** 2) @ X @ Bread * 500 / 497
    check("least squares: coefficient and HC1 standard error by the explicit sandwich", abs(b - bl[0]) < 1e-10 and abs(se - np.sqrt(V[0, 0])) < 1e-10)
    Y2 = np.column_stack([y, 2 * y])
    b2, se2 = ols_many(X, Y2)
    check("least squares on many worlds at once equals one at a time", abs(b2[1] - 2 * b) < 1e-10 and abs(se2[1] - 2 * se) < 1e-10)
    Xl = np.column_stack([rng.normal(size=40000), np.ones(40000), rng.normal(size=40000)])
    pl = 1 / (1 + np.exp(-(-0.5 * Xl[:, 0] - 3.5 + 0.3 * Xl[:, 2])))
    bl1, sl1 = logit_fit(Xl, (rng.random(40000) < pl).astype(float))
    check("logistic regression recovers a planted coefficient (-0.5, prevalence about 3 %)", abs(bl1 + 0.5) < 3 * sl1, f"{bl1:.3f} se {sl1:.3f}")
    check("one-sided p: lowers and raises ; lymphopenia weakens upwards, a count downwards",
          abs(p_lower(-1.96, 1.0) - 0.025) < 1e-3 and abs(p_upper(1.96, 1.0) - 0.025) < 1e-3 and abs(p_weak("low", 1.96, 1.0) - 0.025) < 1e-3
          and abs(p_weak("lym", -1.96, 1.0) - 0.025) < 1e-3 and abs(p_weak("cd8", 1.96, 1.0) - 0.975) < 1e-3)
    # --- Holm and the verdict rules on hand-made numbers
    check("Holm on hand-made p values", holm([0.01, 0.04, 0.03]) == [True, False, False] and holm([0.001, 0.02, 0.04]) == [True, True, True]
          and holm([0.2, 0.001]) == [False, True] and holm([0.026, 0.026]) == [False, False])
    fits = {"a": {"p": 0.001}, "b": {"p": 0.03}, "c": {"p": 0.001}, "d": {"p": 0.0001}}
    v = b_verdicts(fits, ["a", "b", "c", "d"], ["a", "b", "c"], {"a": 0.9, "b": 0.9, "c": 0.5})
    check("maillon b rule: CONFIRMED, REFUTED, gate failed -> UNINFORMATIVE and kept in the Holm count, not registered -> READ-OUT",
          v == {"a": "CONFIRMED", "b": "REFUTED", "c": "UNINFORMATIVE", "d": "READ-OUT"}, str(v))
    v2 = b_verdicts({"a": {"p": 0.02}, "b": {"p": 0.02}}, ["a", "b"], ["a", "b"], {"a": 0.9, "b": 0.9})
    check("maillon b rule: two p of 0.02 pass Holm at 0.05 (0.025 then 0.05)", v2 == {"a": "CONFIRMED", "b": "CONFIRMED"})
    v3 = b_verdicts({"a": {"p": 0.024}, "b": {"p": 0.04}, "d": {"p": 0.03}}, ["a", "b", "d"], ["a", "b"], {"a": 0.9, "b": 0.9, "d": 0.9})
    check("Holm family = registered confirmatory lines only: a read-out (p 0.03) does not enter the count (0.024 and 0.04 pass with m = 2)",
          v3 == {"a": "CONFIRMED", "b": "CONFIRMED", "d": "READ-OUT"}, str(v3))
    v4 = b_verdicts({"a": {"p": 0.001}, "b": {"p": 0.001}}, ["a", "b"], ["a", "b"], {"a": 0.80, "b": 0.7999})
    check("gate floor: a power of exactly 0.80 passes, 0.7999 fails", v4 == {"a": "CONFIRMED", "b": "UNINFORMATIVE"}, str(v4))
    # --- the borrowed numbers and the R arithmetic by hand
    se_h = 0.395 / np.sqrt(4.81)
    check("hepatitis C interval derived from E20's likelihood ratio by hand: 1.484 [1.043, 2.113]",
          abs(LOGGED["hcv"][2] - np.exp(0.395 + 1.96 * se_h)) < 1e-3 and abs(LOGGED["hcv"][2] - 2.113) < 1e-3 and abs(LOGGED["hcv"][1] - 1.043) < 1e-3)
    check("cadmium limits from E27's log rate ratios: 1.218 [1.097, 1.335]", abs(LOGGED["cd"][2] - 1.3351) < 1e-3 and abs(LOGGED["cd"][0] - 1.2177) < 1e-3)
    thr = {f: round(threshold(f), 3) for f in FKEYS}
    check("threshold losses (U - 1)/0.802 by hand", thr == {"pfos": 0.236, "pfoa": 0.278, "cd": 0.418, "pb": 0.242, "crp": 0.358, "hcv": 1.387}, str(thr))
    check("relative loss: count 1 - exp(b), fraction -b/mean", abs(rel_loss("lym", np.log(0.8), 0) - 0.2) < 1e-12 and abs(rel_loss("cd8", -0.02, 0.1) - 0.2) < 1e-12)
    r0 = np.random.default_rng(1)
    pr = predicted_bp("lym", np.log(1 - threshold("pb")), 1e-9, 0, r0)
    check("predicted HR at the threshold loss is centred on U (lead, 1.194)", abs(pr[0] - 1.194) < 0.002, fmt_hr(pr))
    pr0 = predicted_bp("cd8", +0.01, 1e-9, 0.1, r0)
    check("a marker that rises predicts no excess (HR 1)", pr0 == (1.0, 1.0, 1.0))
    check("B-P rule on hand-made intervals", bp_verdict("CONFIRMED", (1.3, 1.2, 1.4), "pb") == "REFUTED" and bp_verdict("CONFIRMED", (1.1, 1.0, 1.19), "pb") == "SURVIVES"
          and bp_verdict("CONFIRMED", (1.19, 1.1, 1.3), "pb") == "UNINFORMATIVE" and bp_verdict("REFUTED", (1.3, 1.2, 1.4), "pb").startswith("NOT READ")
          and bp_verdict("CONFIRMED", (3, 3, 3), "hcv").startswith("CANNOT") and bp_verdict("CONFIRMED", (1.1, 1.0, 1.194), "pb") == "SURVIVES")
    hi_ = (1.3, 1.2, 1.4)
    check("printed B-P label: the B-P gate binds (0.80 passes, 0.79 -> UNINFORMATIVE) ; a fraction or a read-out factor -> READ-OUT ; "
          "a failed gate does not hide NOT READ or CANNOT REFUTE",
          bp_final("lym", "pb", "CONFIRMED", hi_, ["pb"], 0.80) == "REFUTED" and bp_final("lym", "pb", "CONFIRMED", hi_, ["pb"], 0.79) == "UNINFORMATIVE (B-P gate)"
          and bp_final("lym", "pb", "CONFIRMED", (1.1, 1.0, 1.19), ["pb"], 0.79) == "UNINFORMATIVE (B-P gate)"
          and bp_final("cd8", "pb", "CONFIRMED", hi_, ["pb"], 1.0).startswith("READ-OUT (the rule would give: REFUTED ; a share")
          and bp_final("lym", "pb", "CONFIRMED", hi_, ["cd"], 1.0).startswith("READ-OUT (the rule would give: REFUTED)")
          and bp_final("lym", "pb", "REFUTED", hi_, ["pb"], 0.0).startswith("NOT READ") and bp_final("lym", "hcv", "CONFIRMED", hi_, ["hcv"], float("nan")).startswith("CANNOT"))
    check("tail mapping by hand: 1 + 0.802 x min(1.25, 1) x dp ; largest HR 1 + 0.857 sqrt(pl (1 - pl)) / sd(z at fixed covariates)",
          abs(bt_predicted(0.1) - 1.0802) < 1e-12 and abs(bt_predicted(0.1, de_l=0.8) - 1.06416) < 1e-12
          and abs(bt_max(0.0273, 0.8) - (1 + 0.857 * np.sqrt(0.0273 * 0.9727) / 0.8)) < 1e-12)
    # audit: the bound must hold for the ADJUSTED slope. The most adverse case: the part of the factor not explained by the
    # covariates IS the lymphopenia indicator (z = 0.3 (L - pl) + 0.95 c, c a covariate) ; then the bound is reached exactly.
    ra = np.random.default_rng(31)
    La = (ra.random(20000) < 0.0273).astype(float)
    ca = ra.normal(size=20000)
    za = 0.3 * (La - La.mean()) + 0.95 * ca
    Xa = np.column_stack([(za - za.mean()) / za.std(), np.ones(20000), ca])
    dpa, _ = ols_many(Xa, La)
    pla = La.mean()
    bound_adj = np.sqrt(pla * (1 - pla)) / resid_sd(Xa)
    check("tail bound: the adjusted slope reaches sqrt(pl (1 - pl)) / sd(z_res) in the most adverse case and never exceeds it, while it "
          "exceeds the unadjusted sqrt(pl (1 - pl)) (so the bound of the draft held only without covariates)",
          dpa <= bound_adj * (1 + 1e-9) and abs(dpa - bound_adj) < 1e-3 * bound_adj and dpa > np.sqrt(pla * (1 - pla)), f"{dpa:.4f} {bound_adj:.4f}")
    r2 = {"pfos": 0.277, "pfoa": 0.193, "cd": 0.442, "pb": 0.369, "crp": 0.229}
    check("tail mapping cannot refute any factor at the preflight's R2 and lymphopenia 2.73 % (hepatitis C: SD 0.145, R2 0.074)",
          all(bt_max(0.0273, np.sqrt(1 - r2[f])) <= LOGGED[f][2] for f in r2) and bt_max(0.0273, 0.145 * np.sqrt(1 - 0.074)) <= LOGGED["hcv"][2])
    check("deficit of E of Warny's group: (1.67 - 1)/0.536 = 1.250", abs((WARNY[0] - 1) / GAMMA_NH[0] - DE_L[0]) < 1e-3)
    check("known-answer bar: one-sided p 0.00089 passes, 0.00135 fails (bar 0.001)", ka_rule(0.1, 0.1 / 3.125, 0.9) == "PASS"
          and ka_rule(0.1, 0.1 / 3.0, 0.9) == "FAIL" and ka_rule(0.1, 0.1 / 3.125, 0.80) == "PASS")
    check("known-answer rule", ka_rule(0.1, 0.02, 0.9) == "PASS" and ka_rule(0.1, 0.05, 0.9) == "FAIL" and ka_rule(-0.1, 0.02, 0.9) == "FAIL"
          and ka_rule(0.1, 0.02, 0.5) == "UNINFORMATIVE")
    check("null limit: 18 of 200 (99th percentile at 5 %)", null_limit(200) == 18)
    # --- the registered sets, typed a second time from the pre-registration
    check("families: PFAS only against the count ; the methylation markers read cadmium, lead, CRP, hepatitis C",
          FAMILY["lym"] == ["pfos", "pfoa", "cd", "pb", "crp", "hcv"] and FAMILY["low"] == FAMILY["lym"] and all(FAMILY[m] == ["cd", "pb", "crp", "hcv"] for m in ("cd8", "cd4", "nk", "bc")))
    check("confirmatory sets as registered", CONFIRMATORY == REGISTERED_CONFIRMATORY, str(CONFIRMATORY))
    check("Gamma, Warny and the logged limits as registered", GAMMA == (0.802, 0.761, 0.857) and GAMMA_NH == (0.536, 0.495, 0.591) and WARNY == (1.67, 1.42, 1.97)
          and [round(LOGGED[f][2], 3) for f in FKEYS] == [1.189, 1.223, 1.335, 1.194, 1.287, 2.113])
    # --- K5 on made-up result folders
    with tempfile.TemporaryDirectory() as t:
        rdir, imm = fake_results(Path(t) / "good")
        check("K5 finds every borrowed number (spaces normalised)", k5_check(rdir, imm) == [])
        rdir2, imm2 = fake_results(Path(t) / "bad", drop="crp")
        check("K5 notices a missing logged line", k5_check(rdir2, imm2) == ["crp"])
        j = json.loads(imm.read_text())
        j["pop_gamma_specific_transplant"]["value"] = 0.9
        imm.write_text(json.dumps(j))
        check("K5 notices a changed Gamma in immunity.json", k5_check(rdir, imm) == ["immunity.json"])
    # --- the loader on made-up tables
    T, dn = fake_tables()
    old = READ["xpt"]
    READ["xpt"] = lambda p: T[Path(p).stem].set_index("SEQN")
    try:
        Pl, _ = load("pool", "dnam", read_dnam=lambda p: dn)
        Pb, mg = load("pool", "dnam", blind=True, read_dnam=lambda p: dn)
    finally:
        READ["xpt"] = old
    sq = list(Pl["seqn"].astype(int))
    check("loader keeps adults aged 20+, examined, never told of a cancer", sq == [1000 * i + j for i in range(8) for j in (1, 2)], str(sq[:6]))
    i0, i1 = sq.index(1), sq.index(2)
    check("loader: lymphopenia is a count of 1.0 or less (1.0 yes, 1.1 no)", Pl["low"][i0] == 1.0 and Pl["low"][i1] == 0.0)
    check("loader: hepatitis C = antibody or RNA (E20) ; 2013-2014 has RNA only", Pl["hcv"][i0] == 1 and Pl["hcv"][i1] == 1 and Pl["hcv"][sq.index(7001)] == 0
          and Pl["hcv"][sq.index(7002)] == 1)
    check("loader: PFAS only in 2005-2012 ; CRP not in 2011-2014 ; a stored zero is missing",
          np.isnan(Pl["pfos"][i0]) and np.isfinite(Pl["pfos"][sq.index(3001)]) and np.isnan(Pl["pfos"][sq.index(7001)])
          and np.isnan(Pl["crp"][sq.index(6001)]) and np.isfinite(Pl["crp"][i0]) and np.isnan(Pl["crp"][i1]))
    check("loader: logs of the factors and of cotinine", abs(Pl["pfos"][sq.index(3002)] - np.log(10)) < 1e-12 and abs(Pl["lcot"][i1] - np.log(200)) < 1e-12)
    check("loader: methylation fractions joined on SEQN", Pl["cd8"][i1] == 0.2 and Pl["cd8"][sq.index(7002)] == 0.3 and np.isnan(Pl["cd8"][i0]))
    check("blind loader: no marker value left, only 'known' flags ; marginals kept apart",
          all(np.all((Pb[k] == 1) | np.isnan(Pb[k])) for k in ("lym", "low", "wbc", "lypct", "cd8", "cd4", "nk", "bc", "dnam_lym"))
          and mg["low"]["n"] == 16 and abs(mg["low"]["mean"] - 0.5) < 1e-12 and np.all(Pb["pfos"][np.isfinite(Pb["pfos"])] == Pl["pfos"][np.isfinite(Pl["pfos"])]))
    # --- power on a simulated design: positive and negative controls
    W = sim_world(np.random.default_rng(11))
    conf = {m: list(FAMILY[m]) for m in MKEYS}
    pw = power_b(W, "lym", "cd", np.random.default_rng(2), conf["lym"], n_w=100)
    pn = power_b(W, "lym", "cd", np.random.default_rng(3), conf["lym"], n_w=200, beta=0.0)
    check("gate, positive control: -0.10 SD planted on cadmium is seen (Holm over six)", pw >= 0.8, f"{pw:.2f}")
    check("gate, negative control: nothing planted is rarely CONFIRMED (one line, Holm over six)", pn <= 0.03, f"{pn:.3f}")
    rows, Y = world_marker(W, "lym", np.random.default_rng(4), 400, None, 0.0)
    rej, _ = family_rejections(W, "lym", rows, Y, conf["lym"])
    fw = float(np.mean(np.any(np.column_stack(list(rej.values())), axis=1)))
    check("null loop of the gate machinery: family-wise error of one-sided Holm at most about 0.05", fw <= 0.08, f"{fw:.3f}")
    rows, Y = world_marker(W, "lym", np.random.default_rng(4), 400, "pb", 0.5)
    rej, _ = family_rejections(W, "lym", rows, Y, conf["lym"])
    check("a factor that RAISES the marker is not CONFIRMED (one-sided)", rej["pb"].mean() == 0.0)
    pl = power_b(W, "low", "pb", np.random.default_rng(5), [], n_w=60, p0=0.0273, beta=-0.30)
    pl0 = power_b(W, "low", "pb", np.random.default_rng(5), [], n_w=60, p0=0.0273, beta=0.0)
    check("lymphopenia gate (logistic, latent threshold): a latent count lowered by 0.30 SD per SD gives more lymphopenia and is seen ; nothing planted is not",
          pl >= 0.8 and pl0 <= 0.1, f"{pl:.2f} {pl0:.2f}")
    rw, Xw, sdw = design(W, "lym", "cd")
    cw = W["lcot"][rw]
    wv = sorted(set(W["wave"][rw]))
    check("design: factor (mean 0, SD 1), level, age, age squared, sex, BMI, cotinine (standardised), seven wave indicators",
          Xw.shape[1] == 7 + len(wv) - 1 and abs(Xw[:, 0].mean()) < 1e-9 and abs(Xw[:, 0].std() - 1) < 1e-9
          and abs(sdw - W["cd"][rw].std()) < 1e-12 and np.allclose(Xw[:, 6], (cw - cw.mean()) / cw.std())
          and np.allclose(Xw[:, 2], ((W["age"][rw] - 50) / 10)) and np.allclose(Xw[:, 3], ((W["age"][rw] - 50) / 10) ** 2)
          and np.allclose(Xw[:, 4], W["male"][rw]) and np.allclose(Xw[:, 5], W["bmi"][rw] / 10)
          and np.allclose(Xw[:, 7:], np.column_stack([(W["wave"][rw] == v) for v in wv[1:]])), str(Xw.shape))
    rh, Xh, sdh = design(W, "lym", "hcv")
    check("design: hepatitis C enters as 1/0, not standardised", np.array_equal(Xh[:, 0], W["hcv"][rh]) and sdh == 1.0)
    Wc = dict(W)
    Wc["lym"] = W["lym"] - 0.08 * W["lcot"]                             # tobacco LOWERS lymphocytes here (linear in log cotinine) ; cadmium has no effect
    fc = fit_line(Wc, "lym", "cd")
    rcd = line_rows(Wc, "lym", "cd")
    fc0 = ols_many(np.column_stack([design(Wc, "lym", "cd")[1][:, :6], design(Wc, "lym", "cd")[1][:, 7:]]), Wc["lym"][rcd])
    check("adjustment for cotinine is in the line: a smoking effect on the count is not read as a cadmium effect (without cotinine it would be)",
          fc["p"] > 0.01 and p_weak("lym", fc0[0], fc0[1]) < 1e-6, f"{fc['p']:.3g} {fc0[0]:+.4f}")
    mlym = marginal(W["lym"][sample_of(W, "lym")])
    ns, _ = power_bp(W, "lym", "pb", np.random.default_rng(6), mlym, 1.0, 40)
    _, rf = power_bp(W, "lym", "pb", np.random.default_rng(6), mlym, 1.5, 40)
    ns0, _ = power_bp(W, "lym", "pb", np.random.default_rng(6), mlym, 0.2, 40)
    check("B-P gate: at the threshold R is not cleared ; at 1.5 x it is REFUTED ; at a fifth of it it SURVIVES", ns >= 0.8 and rf >= 0.8 and ns0 <= 0.2,
          f"{ns:.2f} {rf:.2f} {ns0:.2f}")
    margins_w = {k: marginal(W[k][sample_of(W, "lym" if k in ("lym", "wbc") else "cd8")]) for k in ("lym", "wbc")}
    check("known-answer gates on the simulated design", power_ka(W, "KA1", np.random.default_rng(8), margins_w, 60) >= 0.8
          and power_ka(W, "KA3", np.random.default_rng(8), margins_w, 30) >= 0.8)
    # --- whole runs on simulated worlds
    with tempfile.TemporaryDirectory() as t:
        rdir, imm = fake_results(Path(t))
        small = dict(n_gate=60, n_bp=30, n_null=40, n_mc=4000)
        WA = sim_world(np.random.default_rng(21), lym={"pb": np.log(0.70), "crp": -0.05}, frac={("cd8", "cd"): -0.015})
        OUT.clear()
        rec = []
        resA = analyse(WA, np.random.default_rng(43), rdir, imm, {}, record=rec, **small)
        textA = list(OUT)
        check("whole run, world A: no safeguard stops it", "stopped" not in resA, str(resA.get("stopped")))
        bA = resA.get("b", {})
        check("world A: lead and CRP lower the count -> CONFIRMED ; cadmium, nothing planted -> REFUTED",
              bA.get("lym", {}).get("pb") == "CONFIRMED" and bA.get("lym", {}).get("crp") == "CONFIRMED" and bA.get("lym", {}).get("cd") == "REFUTED", str(bA.get("lym")))
        check("world A: cadmium lowers the CD8 fraction -> CONFIRMED ; lead on CD8 -> REFUTED",
              bA.get("cd8", {}).get("cd") == "CONFIRMED" and bA.get("cd8", {}).get("pb") == "REFUTED", str(bA.get("cd8")))
        check("world A: lead lowers the count -> more lymphopenia, CONFIRMED ; cadmium -> REFUTED ; PFOS a read-out",
              bA.get("low", {}).get("pb") == "CONFIRMED" and bA.get("low", {}).get("cd") == "REFUTED" and bA.get("low", {}).get("pfos") == "READ-OUT", str(bA.get("low")))
        bpA = resA.get("bp", {})
        check("world A, B-P: lead loses 30 % per SD (threshold 24 %) -> REFUTED ; CRP loses 5 % -> SURVIVES ; cadmium -> NOT READ ; hepatitis C -> CANNOT REFUTE",
              bpA.get(("lym", "pb")) == "REFUTED" and bpA.get(("lym", "crp")) == "SURVIVES" and str(bpA.get(("lym", "cd"))).startswith("NOT READ")
              and str(bpA.get(("lym", "hcv"))).startswith("CANNOT"), str({k: v for k, v in bpA.items() if k[0] == 'lym'}))
        check("world A, B-P on CD8 (a share of leukocytes): the rule gives SURVIVES but the line is a READ-OUT (audit)",
              str(bpA.get(("cd8", "cd"))).startswith("READ-OUT (the rule would give: SURVIVES"), str(bpA.get(("cd8", "cd"))))
        check("B-P fraction lines are all read-outs ; the count lines are not", all(str(v).startswith(("READ-OUT", "CANNOT")) for k, v in bpA.items() if k[0] != "lym")
              and not str(bpA.get(("lym", "pb"))).startswith("READ-OUT"))
        check("B-P gates are computed on the count only", any(s.startswith("    lymphocyte count (log) / pb") for s in textA)
              and not any(s.startswith("    CD8") for s in textA))
        absA = resA.get("abs", {})
        check("read-out of estimated counts: cadmium lowers the CD8 count in world A (planted on the fraction) ; 16 lines",
              len(absA) == 16 and absA[("cd8", "cd")]["b"] < 0 and absA[("cd8", "cd")]["p"] < 0.05, str(absA.get(("cd8", "cd"))))
        check("order of the run: gates, known answers, null loops, maillon b, R chain, read-outs",
              rec == ["gates", "known answers", "null loops", "maillon b", "R chain", "read-outs"], str(rec))
        iB = next(i for i, s in enumerate(textA) if s.startswith("[PASS] KA1"))
        iG = next(i for i, s in enumerate(textA) if s.startswith("POWER GATES"))
        iK = [next(i for i, s in enumerate(textA) if s.startswith(k)) for k in ("[PASS] K1", "[PASS] K2", "[PASS] K5")]
        check("K1, K2, K5 and every gate are printed before the first real marker is set against anything", max(iK) < iG < iB)
        prefixes = ["[PASS] K1", "[PASS] K2", "[PASS] K5", "POWER GATES", "  B-P gates", "  known answers:", "[PASS] KA1", "[PASS] KA2", "[PASS] KA3",
                    "[PASS] K4", "MAILLON b", "b lymphocyte count", "b lymphopenia", "b CD8", "b CD4", "b NK", "b B cell", "R CHAIN", "B-P lymphocyte",
                    "B-P CD8", "B-P CD4", "B-P NK", "B-P B cell", "B-T read-out", "READ-OUT (audit)", "b-abs read-out CD8", "b-abs read-out CD4",
                    "b-abs read-out NK", "b-abs read-out B cell", "E43: lines printed"]
        missing = [p for p in prefixes if not any(s.startswith(p) for s in textA)]
        check("every kind of line the real run prints was printed by the whole run on world A", not missing, str(missing))
        nb = sum(s.startswith("b ") for s in textA)
        check("one maillon-b line per factor and marker (28)", nb == sum(len(FAMILY[m]) for m in MKEYS), str(nb))
        check("nothing printed holds a directory", not any(("/home" in s or str(t) in s) for s in textA))
        # negative controls of the safeguards
        WB = sim_world(np.random.default_rng(22), smoke_wbc=0.0)
        OUT.clear()
        rec = []
        resB = analyse(WB, np.random.default_rng(43), rdir, imm, {}, record=rec, **small)
        check("world B (smoking does not raise white cells): KA1 FAIL -> E43 UNINFORMATIVE, no maillon-b line",
              resB.get("stopped") == "known answer" and any(s.startswith("[FAIL] KA1") for s in OUT) and "maillon b" not in rec
              and OUT[-1].startswith("E43: UNINFORMATIVE"))
        WL = sim_world(np.random.default_rng(25), smoke_lym=0.0)
        OUT.clear()
        resL = analyse(WL, np.random.default_rng(43), rdir, imm, {}, **small)
        check("world L (smoking does not raise lymphocytes): KA2 FAIL -> UNINFORMATIVE", resL.get("stopped") == "known answer"
              and any(s.startswith("[FAIL] KA2") for s in OUT) and any(s.startswith("[PASS] KA1") for s in OUT))
        WC = sim_world(np.random.default_rng(23), ka3_r=False)
        OUT.clear()
        resC = analyse(WC, np.random.default_rng(43), rdir, imm, {}, **small)
        check("world C (methylation share unrelated to the counted percentage): KA3 FAIL -> UNINFORMATIVE", resC.get("stopped") == "known answer"
              and any(s.startswith("[FAIL] KA3") for s in OUT))
        rdir2, imm2 = fake_results(Path(t) / "k5", drop="pfos")
        OUT.clear()
        rec = []
        resD = analyse(WA, np.random.default_rng(43), rdir2, imm2, {}, record=rec, **small)
        check("a logged line missing: K5 FAIL -> UNINFORMATIVE before any gate or marker", resD.get("stopped") == "K5" and rec == [] and not any(s.startswith("POWER") for s in OUT))
        OUT.clear()
        resE = analyse(WA, np.random.default_rng(43), rdir, imm, {"cbc": 99999}, **small)
        check("a sample size off the registered one: K1 FAIL -> UNINFORMATIVE", resE.get("stopped") == "K1")
        ncb = int(sample_of(WA, "lym").sum())
        OUT.clear()
        resE2 = analyse(WA, np.random.default_rng(43), rdir, imm, {"cbc": round(ncb * 1.015)}, n_gate=2, n_bp=2, n_null=2, n_mc=100)
        k1_fail = resE2.get("stopped") == "K1"
        OUT.clear()
        resE3 = analyse(WK_ := dict(WA, low=np.where(np.isfinite(WA["low"]), 1.0, np.nan)), np.random.default_rng(43), rdir, imm,
                        {"cbc": round(ncb * 1.005)}, n_gate=2, n_bp=2, n_null=2, n_mc=100)
        check("K1 tolerance 1 %: 1.5 % off fails ; 0.5 % off passes (the run then stops at K2 on purpose)", k1_fail and resE3.get("stopped") == "K2")
        WK = dict(WA)
        WK["low"] = np.where(np.isfinite(WA["low"]), 1.0, np.nan)
        OUT.clear()
        resK = analyse(WK, np.random.default_rng(43), rdir, imm, {}, **small)
        check("lymphopenia coded wrongly (everyone): K2 FAIL -> UNINFORMATIVE", resK.get("stopped") == "K2")
        global permute_factors
        real_perm = permute_factors
        permute_factors = lambda P, rng: dict(P)          # noqa: E731  (a broken null loop: nothing is exchanged)
        try:
            OUT.clear()
            resF = analyse(WA, np.random.default_rng(43), rdir, imm, {}, **small)
        finally:
            permute_factors = real_perm
        check("null loops that exchange nothing see the planted effects every time: K4 FAIL -> UNINFORMATIVE", resF.get("stopped") == "K4")
        conf_g = {m: list(v) for m, v in CONFIRMATORY.items()}
        conf_g["cd8"] = conf_g["cd8"] + ["hcv"]
        WG = sim_world(np.random.default_rng(24), hcv_rate=0.004)
        OUT.clear()
        resG = analyse(WG, np.random.default_rng(43), rdir, imm, {}, confirm=conf_g, **small)
        check("a confirmatory line whose gate fails (hepatitis C on CD8, few positives) prints UNINFORMATIVE", resG.get("b", {}).get("cd8", {}).get("hcv") == "UNINFORMATIVE",
              str(resG.get("b", {}).get("cd8")))
    # --- arguments, one run, error path
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        (root / "sim").mkdir()
        rdir, imm = fake_results(root)
        pool = root / "pool"
        pool.mkdir()
        dnf = root / "dnmepi.sas7bdat"
        dnf.write_text("not a real file")
        check("arguments: --selftest alone", parse(["--selftest"]) == ("selftest",))
        bad = [[], ["--selftest", str(pool)], [str(pool)], [str(pool), str(dnf), "x"], ["--run", str(pool), str(dnf)], [str(dnf), str(pool)],
               [str(pool), str(root / "missing")], ["--selfest"], [str(pool), "-v"], ["--selftest", "--selftest"]]
        check("arguments: unknown, repeated, missing, swapped or extra -> refused", all(parse(a) is None for a in bad))
        check("arguments: a directory and a file -> one run", parse([str(pool), str(dnf)]) == ("run", pool, dnf))
        codes = [main(a, here=root / "sim") for a in bad[:4]]
        check("a refused command line exits with code 2 and writes nothing", codes == [2, 2, 2, 2] and not (rdir / LOG).exists())
        code = main([str(pool), str(dnf)], here=root / "sim")
        log_text = (rdir / LOG).read_text() if (rdir / LOG).exists() else ""
        check("error path: a run that stops on an error writes E43: UNINFORMATIVE to its log, exit code 1, no directory in the log",
              code == 1 and "E43: UNINFORMATIVE (the run stopped on an error" in log_text and "/home" not in log_text and str(root) not in log_text, log_text[-200:])
        before = log_text
        code3 = main([str(pool), str(dnf)], here=root / "sim")
        check("one run: a second launch stops with exit code 3 and leaves the log as it was", code3 == 3 and (rdir / LOG).read_text() == before)
    check("clean() strips directories from a message", clean("No such file: '/home/x/y/z.xpt'") == "No such file: 'z.xpt'", clean("No such file: '/home/x/y/z.xpt'"))
    OUT.clear()
    print(f"  processor time of the self-test: {(time.process_time() - clock) / 60:.1f} minutes")
    n_ok = sum(ok.values())
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", f"({n_ok} of {len(ok)} checks)")
    return 0 if all(ok.values()) else 1


REGISTERED_CONFIRMATORY = {
    "lym": ["pfos", "pfoa", "cd", "pb", "crp", "hcv"],
    "low": ["cd", "pb", "crp"],
    "cd8": ["cd", "pb", "crp"], "cd4": ["cd", "pb", "crp"], "nk": ["cd", "pb", "crp"], "bc": ["cd", "pb", "crp"],
}


if __name__ == "__main__":
    sys.exit(main())
