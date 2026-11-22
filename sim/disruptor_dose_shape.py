#!/usr/bin/env python3
"""E34 — disruptor dose shape: for the ten chemicals of E11, does a dose effect that need not follow the dose
(four classes of dose) fit better than no effect on later death from cancer? And one mixture measure.

Pre-registration: protocol/PREREG-E34-disruptor-dose-shape.md

Same people, same outcome and same adjustment as E11 Part A (sim/disruptors_epigenome_models.py): NHANES 2005-2014,
adults without a past cancer, Cox model with age, age squared, sex, wave, smoking status and log cotinine; unweighted.
Everyone is exposed: there is no unexposed group. Values under the detection limit are coded by the survey as the
limit divided by the square root of 2, with a comment code; the classes use that code.
The outcome is death from any cancer: nothing here bears on hormone-dependent cancers, and nothing shows a cause.

Usage:  python3 -P sim/disruptor_dose_shape.py --selftest
        python3 -P sim/disruptor_dose_shape.py POOL        (one run; POOL holds the NHANES files)
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.stats import binom, chi2, ncx2, norm, rankdata

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
from autoresearch_income_diet import cox_fit  # noqa: E402
from disruptors_epigenome_models import hr_last  # noqa: E402  (the linear model of E11, used to reproduce its numbers)

warnings.filterwarnings("ignore")
OUT = []
LOG = "disruptor_dose_shape_log.txt"
SEED, N_NULL = 34, 200
N_CHEM = 10
ALPHA_SHAPE = 0.05 / N_CHEM            # Bonferroni for ten chemicals, as E11
ALPHA_DEPART, ALPHA_MIX, NULL_RATE = 0.05, 0.05, 0.05
GATE_POWER = 0.80
U_RATIO = 2.0                          # registered U: the two outer classes carry twice the rate of the two middle ones
MIX_RATIO = 1.25                       # registered mixture effect: rate ratio per additional chemical in its top class
MIN_READABLE = 5                       # D1 can be REFUTED only if at least five of the nine are readable
# (key in the loaders of E2/E3/E11, printed name, counted in D1)
CHEM = [("bpa", "bisphenol A (urine)", True), ("mbp", "MnBP, a phthalate (urine)", True), ("mhh", "MEHHP, DEHP metabolite (urine)", True),
        ("dmtp", "DMTP, organophosphates (urine)", True),
        ("tcpy", "trans-DCCA, pyrethroids (urine; printed as 'TCPy, chlorpyrifos' by E3 and E11)", True),
        ("pba", "3-PBA, pyrethroids (urine)", True), ("d24", "2,4-D, herbicide (urine)", True), ("pfos", "PFOS (serum)", True),
        ("pfoa", "PFOA (serum)", True), ("lead", "lead (blood)", False)]
KEYS = [c[0] for c in CHEM]
NINE = [c[0] for c in CHEM if c[2]]
NAME = {c[0]: c[1] for c in CHEM}
SHORT = {"bpa": "bisphenol A", "mbp": "MnBP", "mhh": "MEHHP", "dmtp": "DMTP", "tcpy": "trans-DCCA", "pba": "3-PBA", "d24": "2,4-D",
         "pfos": "PFOS", "pfoa": "PFOA", "lead": "lead"}
PANELS = {"A": ("bpa", "mbp", "mhh"), "B": ("tcpy", "pba", "d24")}     # measured in two disjoint thirds of the survey
# what E11 printed (results/disruptors_epigenome_models_log.txt, Part A): adults, cancer deaths, hazard ratio per standard deviation of the log
E11 = {"bpa": (7548, 176, 1.144), "mbp": (7548, 176, 1.207), "mhh": (7548, 176, 1.039), "dmtp": (4327, 118, 0.911), "tcpy": (6080, 125, 1.096),
       "pba": (6087, 127, 1.037), "d24": (6179, 127, 1.145), "pfos": (6024, 155, 0.987), "pfoa": (6024, 155, 1.018), "lead": (20948, 510, 1.071)}
E11_KA = 1.288
# raw variable, comment code, files (NHANES 2005-2014); the comment code is 1 for a result under the detection limit
SOURCE = {"bpa": ("URXBPH", "URDBPHLC", ["EPH_D", "EPH_E", "EPH_F", "EPH_G", "EPHPP_H"]),
          "mbp": ("URXMBP", "URDMBPLC", [f"PHTHTE_{c}" for c in "DEFGH"]), "mhh": ("URXMHH", "URDMHHLC", [f"PHTHTE_{c}" for c in "DEFGH"]),
          "dmtp": ("URXOP3", "URDOP3LC", ["OPD_D", "OPD_E", "OPD_G"]), "tcpy": ("URXTCC", "URDTCCLC", [f"UPHOPM_{c}" for c in "EFGH"]),
          "pba": ("URXOPM", "URDOPMLC", [f"UPHOPM_{c}" for c in "EFGH"]), "d24": ("URX24D", "URD24DLC", [f"UPHOPM_{c}" for c in "EFGH"]),
          "pfos": ("LBXPFOS", "LBDPFOSL", [f"PFC_{c}" for c in "DEFG"]), "pfoa": ("LBXPFOA", "LBDPFOAL", [f"PFC_{c}" for c in "DEFG"]),
          "lead": ("LBXBPB", "LBDBPBLC", [f"PBCD_{c}" for c in "DEFGH"])}
AGE_BANDS = [40, 50, 60, 70, 80]


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- Cox pieces
def cox_parts(X, t, e, b):
    """log partial likelihood, gradient and information at b; same ordering and tie handling as cox_fit (no ridge)."""
    n = len(t)
    o = np.argsort(-t, kind="stable")
    X, t, e = X[o], t[o], e[o].astype(float)
    last = np.r_[np.where(np.diff(t) != 0)[0], n - 1]
    grp = np.searchsorted(-t[last], -t, side="left")
    eta = np.clip(X @ b, -30, 30)
    w = np.exp(eta)
    S0 = np.cumsum(w)[last][grp]
    S1 = np.cumsum(w[:, None] * X, 0)[last][grp]
    ll = float((e * (eta - np.log(S0))).sum())
    g = (e[:, None] * (X - S1 / S0[:, None])).sum(0)
    d_g = np.bincount(grp, weights=e / S0, minlength=len(last))
    A = np.cumsum(d_g[::-1])[::-1][grp]
    H = (X * (w * A)[:, None]).T @ X
    m = S1 / S0[:, None]
    H -= (m * e[:, None]).T @ m
    return ll, g, H


def clean(X):
    """columns standardised; constant columns and columns that are a combination of earlier ones are dropped. -> (Xs, kept, sd)"""
    sd = X.std(0)
    kept, cols = [], []
    for j in range(X.shape[1]):
        if sd[j] <= 1e-9:
            continue
        v = (X[:, j] - X[:, j].mean()) / sd[j]
        if cols:
            B = np.column_stack(cols)
            r = v - B @ np.linalg.lstsq(B, v, rcond=None)[0]
            if np.sqrt((r ** 2).mean()) < 1e-6:
                continue
        kept.append(j)
        cols.append(v)
    return (np.column_stack(cols) if cols else np.zeros((len(X), 0))), kept, sd[kept]


def fit(Xs, t, e):
    """-> (coefficients, covariance, log partial likelihood) for cleaned columns."""
    if Xs.shape[1] == 0:
        return np.zeros(0), np.zeros((0, 0)), cox_parts(np.zeros((len(t), 1)), t, e, np.zeros(1))[0]
    b, cov = cox_fit(Xs, t, e)
    return b, cov, cox_parts(Xs, t, e, b)[0]


def lr_added(Zs, A, t, e, ll0=None):
    """likelihood-ratio test of the columns A added to the cleaned covariates Zs.
    -> dict(stat, df, p, b (per raw unit of A, nan for a dropped column), se, ll0)"""
    if ll0 is None:
        ll0 = fit(Zs, t, e)[2]
    As, kept, sd = clean(np.column_stack([Zs, A]))
    kept_a = [j - Zs.shape[1] for j in kept if j >= Zs.shape[1]]
    b, cov, ll1 = fit(As, t, e)
    q = len(kept_a)
    stat = max(0.0, 2 * (ll1 - ll0))
    braw, se = np.full(A.shape[1], np.nan), np.full(A.shape[1], np.nan)
    if q:
        braw[kept_a] = b[-q:] / sd[-q:]
        se[kept_a] = np.sqrt(np.diag(cov)[-q:]) / sd[-q:]
    return {"stat": stat, "df": q, "p": float(chi2.sf(stat, q)) if q else 1.0, "b": braw, "se": se, "ll0": ll0}


def design_pieces(Zs, A, t, e):
    """What the power of a likelihood-ratio test of the columns A needs from the design: the covariates, the classes, the times
    and who died. The link between a person's own class and that person's death is never used."""
    A = A - A.mean(0)
    keep = A.std(0) > 1e-9
    A = A[:, keep]
    q = int(keep.sum())
    if q == 0:
        return {"q": 0, "keep": keep}
    b0 = cox_fit(Zs, t, e)[0] if Zs.shape[1] else np.zeros(0)
    o = np.argsort(-t, kind="stable")
    ts = t[o]
    last = np.r_[np.where(np.diff(ts) != 0)[0], len(ts) - 1]
    return {"q": q, "keep": keep, "X": np.column_stack([Zs, A]), "t": t, "e": e, "b0": b0, "pz": Zs.shape[1], "es": e[o].astype(float), "As": A[o],
            "last": last, "grp": np.searchsorted(-ts[last], -ts, side="left"),
            "w0": np.exp(np.clip(Zs[o] @ b0, -30, 30)) if Zs.shape[1] else np.ones(len(t))}


def power_from(P, beta, alpha):
    """Power for a planted effect beta (log rate per unit of each column). Noncentrality = twice the expected gain in log partial
    likelihood under the planted effect, over the observed risk sets (weights from the model without the columns), times the
    share of the information on beta left after adjustment, that share being taken under the planted effect.
    -> (power, noncentrality)"""
    if P["q"] == 0:
        return 0.0, 0.0
    beta = np.asarray(beta, float)[P["keep"]]
    pz = P["pz"]
    H = cox_parts(P["X"], P["t"], P["e"], np.r_[P["b0"], beta])[2]
    Hcc = H[pz:, pz:]
    S = Hcc - (H[pz:, :pz] @ np.linalg.solve(H[:pz, :pz] + 1e-9 * np.eye(pz), H[:pz, pz:]) if pz else 0.0)
    raw = float(beta @ Hcc @ beta)
    if raw <= 0:
        return 0.0, 0.0
    left = float(beta @ S @ beta) / raw
    s = P["As"] @ beta
    w0, last, grp = P["w0"], P["last"], P["grp"]
    w1 = w0 * np.exp(s)
    S00, S01, S11 = np.cumsum(w0)[last][grp], np.cumsum(w1)[last][grp], np.cumsum(w1 * s)[last][grp]
    ncp = max(0.0, 2.0 * float((P["es"] * (S11 / S01 - np.log(S01 / S00))).sum()) * left)
    return float(ncx2.sf(chi2.isf(alpha, P["q"]), P["q"], ncp)), ncp


def design_power(Zs, A, beta, t, e, alpha):
    P = design_pieces(Zs, A, t, e)
    pw, ncp = power_from(P, beta, alpha)
    return pw, ncp, P["q"]


def smallest_ratio(P, make_beta, alpha, hi=50.0):
    """smallest rate ratio of the registered form that the design reads with the power of the gate (inf if none up to `hi`)."""
    if power_from(P, make_beta(hi), alpha)[0] < GATE_POWER:
        return float("inf")
    a, b = 0.0, float(np.log(hi))
    for _ in range(12):
        mid = (a + b) / 2
        if power_from(P, make_beta(float(np.exp(mid))), alpha)[0] < GATE_POWER:
            a = mid
        else:
            b = mid
    return float(np.exp(b))


# ---------------------------------------------------------------- the registered classes
def classes(v, nd, wave):
    """Four classes of dose, within each wave, among the people given (pre-registration, section 1).
    Order: results under the detection limit first, then by value. Class 1 = the lowest quarter in that order, or all the
    results under the limit if they are more than a quarter. The other people are cut in three equal groups by value.
    Equal values stay together. -> integer array 1..4"""
    out = np.zeros(len(v), int)
    under = np.nan_to_num(nd, nan=0.0) == 1
    for w in np.unique(wave):
        i = np.flatnonzero(wave == w)
        n, u = len(i), under[i]
        r = np.empty(n)
        if u.any():
            r[u] = rankdata(v[i][u])
        if (~u).any():
            r[~u] = u.sum() + rankdata(v[i][~u])
        first = u.copy() if u.mean() > 0.25 else ((r - 0.5) / n < 0.25)
        c = np.ones(n, int)
        rest = ~first
        if rest.any():
            r2 = rankdata(r[rest])
            c[rest] = 2 + np.minimum((3 * (r2 - 0.5) / rest.sum()).astype(int), 2)
        out[i] = c
    return out


def dummies(c):
    return np.column_stack([(c == k).astype(float) for k in (2, 3, 4)])


def u_beta(ratio=U_RATIO):
    """the registered U on the three class columns (reference class 1): classes 2 and 3 lower by ln(ratio), class 4 equal to class 1."""
    return np.array([-np.log(ratio), -np.log(ratio), 0.0])


def spline3(x):
    """restricted cubic spline with three knots at the 10th, 50th and 90th percentiles: the linear term and one curved term."""
    k1, k2, k3 = np.percentile(x, [10, 50, 90])
    if not (k3 > k2 > k1):
        return x[:, None]

    def p(u):
        return np.maximum(u, 0.0) ** 3

    nl = (p(x - k1) - p(x - k2) * (k3 - k1) / (k3 - k2) + p(x - k3) * (k2 - k1) / (k3 - k2)) / (k3 - k1) ** 2
    return np.column_stack([x, nl])


def shape_word(b):
    """a word for the fitted class pattern (description only). b: log rate of classes 2, 3, 4 against class 1."""
    if not np.all(np.isfinite(b)):
        return "not defined"
    v = np.r_[0.0, b]
    if max(v[1], v[2]) < min(v[0], v[3]):
        return "U (both ends above the middle)"
    if min(v[1], v[2]) > max(v[0], v[3]):
        return "inverted U (the middle above both ends)"
    if np.all(np.diff(v) >= 0):
        return "rising"
    if np.all(np.diff(v) <= 0):
        return "falling"
    return "irregular"


# ---------------------------------------------------------------- the people
def covariates(D):
    """the adjustment of E11: age, age squared, sex, wave, former smoker, current smoker, log cotinine."""
    waves = np.unique(D["wave"])
    former = np.where(D["smk"] < 0, np.nan, (D["smk"] == 1).astype(float))
    cur = np.where(D["smk"] < 0, np.nan, (D["smk"] == 2).astype(float))
    base = [D["age"], D["age"] ** 2, D["male"]] + [(D["wave"] == w).astype(float) for w in waves[1:]]
    return np.column_stack(base), np.column_stack(base + [former, cur, D["lcot"]])


def prepare(D):
    """-> per chemical: rows analysed (as E11), log value, classes, share under the limit; and the mixture sample."""
    Zb, Z = covariates(D)
    okz = ~np.isnan(Z).any(1)
    S = {}
    for key in KEYS:
        v = D["chem"][key]
        lv = np.log(np.where(v > 0, v, np.nan))
        k = ~np.isnan(lv) & okz
        idx = np.flatnonzero(k)
        c = classes(v[idx], D["nd"][key][idx], D["wave"][idx]) if len(idx) else np.zeros(0, int)
        u = D["nd"][key][idx] == 1
        S[key] = {"idx": idx, "lv": lv[idx], "c": c, "under": float(u.mean()) if len(idx) else float("nan"),
                  "wide": [int(w) for w in np.unique(D["wave"][idx]) if u[D["wave"][idx] == w].mean() > 0.25]}
    n = len(D["t"])
    panel, m = np.full(n, -1), np.zeros(n)
    tops = np.zeros((n, sum(len(v) for v in PANELS.values())))
    lins = np.zeros_like(tops)
    col = 0
    for code, (_, keys) in enumerate(PANELS.items()):
        top = np.zeros((n, len(keys)))
        have = np.ones(n, bool)
        for j, key in enumerate(keys):
            full = np.zeros(n, int)
            full[S[key]["idx"]] = S[key]["c"]
            have &= full > 0
            top[:, j] = full == 4
        new = have & (panel < 0)
        panel[new], m[new] = code, top[new].sum(1)
        tops[new, col:col + len(keys)] = top[new]
        for j, key in enumerate(keys):
            z = np.zeros(n)
            z[S[key]["idx"]] = (S[key]["lv"] - S[key]["lv"].mean()) / S[key]["lv"].std()
            lins[new, col + j] = z[new]
        col += len(keys)
    S["mix"] = {"idx": np.flatnonzero(panel >= 0), "m": m[panel >= 0], "panel": panel[panel >= 0].astype(float), "top": tops[panel >= 0],
                "lin": lins[panel >= 0]}
    return Z, Zb, S


def strata(D):
    band = np.digitize(D["age"], AGE_BANDS)
    return ((D["wave"].astype(int) * 2 + D["male"].astype(int)) * 6 + band) * 4 + (D["smk"].astype(int) + 1)


def permuted(D, st, rng):
    """the outcome (time and death together) permuted among the people of the same stratum."""
    perm = np.arange(len(st))
    o = np.argsort(st, kind="stable")
    bounds = np.r_[0, np.flatnonzero(np.diff(st[o])) + 1, len(o)]
    for a, b in zip(bounds[:-1], bounds[1:]):
        perm[o[a:b]] = o[a:b][rng.permutation(b - a)]
    return D["t"][perm], D["e"][perm]


# ---------------------------------------------------------------- one chemical, the mixture
def designs(Z, S, D, only=None):
    """cleaned covariates per chemical and for the mixture, built once (they do not change in a null loop)."""
    out = {}
    for key in KEYS:
        i = S[key]["idx"]
        if len(i) == 0 or (only is not None and key not in only):
            continue
        Zs = clean(Z[i])[0]
        lin = ((S[key]["lv"] - S[key]["lv"].mean()) / S[key]["lv"].std())[:, None]
        out[key] = {"i": i, "Zs": Zs, "A": dummies(S[key]["c"]), "lin": lin, "ZL": clean(np.column_stack([Zs, lin]))[0]}
    i = S["mix"]["idx"]
    if len(i) and (only is None or "mix" in only):
        out["mix"] = {"i": i, "Zs": clean(np.column_stack([Z[i], S["mix"]["panel"], S["mix"]["lin"]]))[0], "A": S["mix"]["m"][:, None],
                      "top": S["mix"]["top"], "Z0": clean(np.column_stack([Z[i], S["mix"]["panel"]]))[0]}
    return out


def test_shape(d, t, e, full=False):
    """the registered test of one chemical. p3: classes against no effect (3 df); pd: classes added to the straight line (3 df)."""
    t, e = t[d["i"]], e[d["i"]]
    r3 = lr_added(d["Zs"], d["A"], t, e)
    res = {"p3": r3["p"], "lr3": r3["stat"], "df3": r3["df"], "b": r3["b"], "se": r3["se"], "pd": float("nan"), "lrd": float("nan")}
    if full or r3["p"] < ALPHA_SHAPE:
        rd = lr_added(d["ZL"], d["A"], t, e)
        res.update(pd=rd["p"], lrd=rd["stat"], dfd=rd["df"])
    res["passes"] = bool(res["p3"] < ALPHA_SHAPE and res["pd"] < ALPHA_DEPART)
    if full:
        rs = lr_added(d["Zs"], spline3(d["lin"][:, 0]), t, e, ll0=r3["ll0"])
        rl = lr_added(d["Zs"], d["lin"], t, e, ll0=r3["ll0"])
        res.update(ps=rs["p"], lrs=rs["stat"], dfs=rs["df"], lin=float(rl["b"][0]), lin_se=float(rl["se"][0]),
                   deaths=[int(e[(d["A"].sum(1) == 0)].sum())] + [int(e[d["A"][:, j] == 1].sum()) for j in range(3)])
    return res


def test_mix(d, t, e, full=False):
    """the registered mixture test: the count of the person's three panel chemicals in their top class, added to the model
    that already holds the straight-line term of each of these chemicals."""
    t, e = t[d["i"]], e[d["i"]]
    r = lr_added(d["Zs"], d["A"], t, e)
    res = {"p": r["p"], "lr": r["stat"], "b": float(r["b"][0]), "se": float(r["se"][0])}
    res["passes"] = bool(np.isfinite(res["b"]) and res["b"] > 0 and res["p"] < ALPHA_MIX)
    if full:
        m = d["A"][:, 0]
        cls = np.column_stack([(m == 1), (m == 2), (m >= 3)]).astype(float)
        rc = lr_added(d["Zs"], cls, t, e, ll0=r["ll0"])
        rj = lr_added(clean(np.column_stack([d["Zs"], d["top"]]))[0], (m >= 2).astype(float)[:, None], t, e)
        res.update(joint_b=float(rj["b"][0]), joint_se=float(rj["se"][0]), joint_p=rj["p"])
        r0 = lr_added(d["Z0"], d["A"], t, e)
        res.update(plain_b=float(r0["b"][0]), plain_se=float(r0["se"][0]), plain_p=r0["p"])
        res.update(cls_b=rc["b"], cls_se=rc["se"], cls_p=rc["p"], counts=[int((m == k).sum()) for k in (0, 1, 2)] + [int((m >= 3).sum())],
                   deaths=[int(e[m == k].sum()) for k in (0, 1, 2)] + [int(e[m >= 3].sum())])
    return res


def gates(Ds, D):
    """power of each registered test for its registered effect, from the design alone (binding).
    -> {key: (power, noncentrality, degrees of freedom, smallest ratio readable)}"""
    G = {}
    for key in KEYS + ["mix"]:
        if key not in Ds:
            G[key] = (0.0, 0.0, 0, float("inf"))
            continue
        d = Ds[key]
        P = design_pieces(d["Zs"], d["A"], D["t"][d["i"]], D["e"][d["i"]])
        make, alpha = (u_beta, ALPHA_SHAPE) if key != "mix" else ((lambda r: np.array([np.log(r)])), ALPHA_MIX)
        pw, ncp = power_from(P, make(U_RATIO if key != "mix" else MIX_RATIO), alpha)
        G[key] = (pw, ncp, P["q"], smallest_ratio(P, make, alpha))
    return G


def null_loops(Ds, D, read, mix_read, n_loops, rng):
    """outcome permuted within strata of wave, sex, age band and smoking status; the registered rules replayed.
    -> loops in which D1 would be CONFIRMED, loops in which lead passes, loops in which D2 would be CONFIRMED"""
    st = strata(D)
    n1 = nl = n2 = 0
    for _ in range(n_loops):
        t, e = permuted(D, st, rng)
        hit = [key for key in read if test_shape(Ds[key], t, e)["passes"]]
        n1 += any(key in NINE for key in hit)
        nl += "lead" in hit
        if mix_read:
            n2 += test_mix(Ds["mix"], t, e)["passes"]
    return n1, nl, n2


def null_limit(n_loops):
    """largest count of loops compatible with a rate of 5 % (99th percentile of the binomial count)."""
    return int(binom.ppf(0.99, n_loops, NULL_RATE))


# ---------------------------------------------------------------- safeguards
def flag(ok):
    return "PASS" if ok else "FAIL"


def line_k1(sizes, ref):
    bad = [key for key in KEYS if tuple(sizes[key]) != tuple(ref[key])]
    ok = not bad
    say(f"[{flag(ok)}] K1 the people of E11: adults and cancer deaths per chemical " +
        " ; ".join(f"{SHORT[key]} {sizes[key][0]}/{sizes[key][1]} ({ref[key][0]}/{ref[key][1]})" for key in KEYS) +
        (f" ; DIFFERENT for {', '.join(SHORT[key] for key in bad)}" if bad else " ; all as printed by E11"))
    return bool(ok)


def line_k2(hr, ref, ka, ka_ref):
    diff = max(abs(hr[key] - ref[key]) for key in KEYS)
    ok = diff <= 0.0006 and abs(ka - ka_ref) <= 0.0006
    say(f"[{flag(ok)}] K2 the straight-line numbers of E11 are reproduced (hazard ratio per standard deviation of the log): largest difference "
        f"{diff:.4f} over {len(KEYS)} chemicals (allowed 0.0006) ; cotinine on the bisphenol subsample {ka:.3f} ({ka_ref:.3f})")
    return bool(ok)


def line_k3(r, n, deaths):
    ok = bool(r["p"] < ALPHA_SHAPE and np.isfinite(r["b"][2]) and r["b"][2] > 0)
    say(f"[{flag(ok)}] K3 the four classes see tobacco (positive control): classes of serum cotinine, age, sex and wave in the model, no smoking term, "
        f"on the lead subsample ({n} adults, {deaths} cancer deaths): likelihood ratio {r['stat']:.1f} on {r['df']} degrees of freedom, p {r['p']:.2g} "
        f"(needs under {ALPHA_SHAPE}) ; top class against bottom class {np.exp(r['b'][2]):.2f} (needs above 1)")
    return ok


def line_k4(n1, nl, n2, n_loops, n_read, mix_read):
    lim = null_limit(n_loops)
    ok = max(n1, nl, n2) <= lim
    say(f"[{flag(ok)}] K4 null loops (time and death permuted together within wave, sex, age band and smoking status, {n_loops} loops ; "
        f"{n_read} readable chemicals{'' if mix_read else ' ; mixture not readable'}): D1 would be CONFIRMED in {n1} loops, lead would pass in {nl}, "
        f"D2 would be CONFIRMED in {n2} ; limit {lim} each (a rate of 5 %)")
    return bool(ok)


def line_k5(checks):
    """checks: [(file, variable, results under the limit, their distinct values, detected results at or below that value, has a code)]"""
    bad = [c for c in checks if c[5] and (c[3] > 1 or c[4] > 0)]
    nocode = [c[0] for c in checks if not c[5]]
    ok = not bad and len(checks) > 0
    say(f"[{flag(ok)}] K5 detection limits are coded as documented: in {sum(c[5] for c in checks)} file-variable pairs every result with comment code 1 holds one "
        f"single value and no detected result is at or below it ({len(bad)} pairs differ" + (": " + ", ".join(f"{c[0]} {c[1]}" for c in bad[:6]) if bad else "") +
        f") ; no comment code in {len(nocode)} files" + (f" ({', '.join(nocode)}: results counted as detected)" if nocode else ""))
    return bool(ok)


# ---------------------------------------------------------------- printed lines and verdicts
def lines_counts(D, S):
    n = len(D["t"])
    say(f"  {n} adults without a past cancer examined in 2005-2014, {int(D['e'].sum())} deaths from cancer ; follow-up {D['t'].sum() / 12:.0f} person-years")
    say("  everyone carries each chemical at some level: there is no unexposed group ; class 1 is the lowest dose, not no dose")
    sizes = {}
    for key in KEYS:
        i = S[key]["idx"]
        sizes[key] = (len(i), int(D["e"][i].sum()))
        cs = [int((S[key]["c"] == k).sum()) for k in (1, 2, 3, 4)]
        say(f"    {NAME[key].ljust(34)} {len(i):>6} adults, {sizes[key][1]:>4} cancer deaths ; under the detection limit {100 * S[key]['under']:.1f} % "
            f"; people per class {cs[0]}/{cs[1]}/{cs[2]}/{cs[3]}"
            + (f" ; class 1 = exactly the results under the limit in {len(S[key]['wide'])} of {len(np.unique(D['wave'][i]))} waves" if S[key]["wide"] else ""))
    i = S["mix"]["idx"]
    sizes["mix"] = (len(i), int(D["e"][i].sum()))
    say(f"    mixture sample (all three chemicals of a panel measured: {' + '.join(SHORT[k] for k in PANELS['A'])}, or {' + '.join(SHORT[k] for k in PANELS['B'])}): "
        f"{len(i)} adults, {sizes['mix'][1]} cancer deaths ; panel A {int((S['mix']['panel'] == 0).sum())}, panel B {int((S['mix']['panel'] == 1).sum())} ; "
        f"people with 0/1/2/3 chemicals in the top class " + "/".join(str(int((S["mix"]["m"] == k).sum())) for k in range(4)))
    return sizes


def lines_gate(G):
    read = []
    def least(x):
        return f"{x:.2f}" if np.isfinite(x) else "none up to 50"

    for key in KEYS:
        pw, ncp, q, mde = G[key]
        ok = pw >= GATE_POWER
        if ok:
            read.append(key)
        say(f"[{flag(ok)}] G {SHORT[key]}: power {pw:.2f} to see the registered U (outer classes at {U_RATIO:.1f} times the rate of the middle ones) at the bar "
            f"{ALPHA_SHAPE} on {q} degrees of freedom (needs {GATE_POWER:.2f}) ; smallest U this design reads: {least(mde)}" + ("" if ok else f" -> {SHORT[key]}: UNINFORMATIVE, not fitted, not read"))
    pw, ncp, q, mde = G["mix"]
    mix_read = pw >= GATE_POWER
    say(f"[{flag(mix_read)}] G mixture: power {pw:.2f} to see a rate ratio of {MIX_RATIO:.2f} per additional chemical in its top class, the straight-line terms "
        f"in the model, at {ALPHA_MIX} "
        f"(needs {GATE_POWER:.2f}) ; smallest ratio this design reads: {least(mde)}" + ("" if mix_read else " -> mixture: UNINFORMATIVE, not fitted, not read"))
    return read, mix_read


def ratio(b, s):
    return f"{np.exp(b):.2f} [{np.exp(b - 1.96 * s):.2f}, {np.exp(b + 1.96 * s):.2f}]" if np.isfinite(b) and np.isfinite(s) else "not estimated"


def lines_shape(R, read):
    say("  readable chemicals (rate ratios of death from cancer against class 1, the lowest dose ; 95 % intervals, not corrected):")
    for key in read:
        r = R[key]
        say(f"    {NAME[key]}: deaths per class {'/'.join(str(x) for x in r['deaths'])} ; class 2 {ratio(r['b'][0], r['se'][0])} ; class 3 {ratio(r['b'][1], r['se'][1])} ; "
            f"class 4 {ratio(r['b'][2], r['se'][2])} ; pattern: {shape_word(r['b'])}")
        say(f"      classes against no effect: likelihood ratio {r['lr3']:.2f} on {r['df3']} df, p {r['p3']:.4f} (bar {ALPHA_SHAPE}) ; classes added to the straight line: "
            f"{r['lrd']:.2f} on {r['dfd']} df, p {r['pd']:.4f} (bar {ALPHA_DEPART}) ; read-out, spline with 3 knots against no effect: {r['lrs']:.2f} on {r['dfs']} df, "
            f"p {r['ps']:.4f} ; straight line per standard deviation {ratio(r['lin'], r['lin_se'])} -> {'PASSES both bars' if r['passes'] else 'does not pass'}")


def verdict_d1(R, read):
    nine = [key for key in NINE if key in read]
    hits = [key for key in nine if R[key]["passes"]]
    state = "CONFIRMED" if hits else ("REFUTED" if len(nine) >= MIN_READABLE else "UNINFORMATIVE")
    say(f"D1 (for at least one of the nine disruptors or pesticides, four classes of dose fit better than no effect at {ALPHA_SHAPE}, the bar for ten chemicals, "
        f"and better than a straight line at {ALPHA_DEPART} ; readable {len(nine)} of 9, needs {MIN_READABLE} to refute ; passing {len(hits)}"
        f"{': ' + ', '.join(SHORT[k] for k in hits) if hits else ''}): {state}")
    return state


def line_lead(R, read):
    if "lead" in read:
        say(f"  lead (blood), not a disruptor of the list, not counted in D1, same bars: {'PASSES both bars' if R['lead']['passes'] else 'does not pass'}")
    else:
        say("  lead (blood), not counted in D1: not readable")


def verdict_d2(M, mix_read):
    text = (f"D2 (the number of a person's three panel chemicals in the top class goes with a higher rate of death from cancer, beyond the straight-line "
            f"term of each of them, one test at {ALPHA_MIX}")
    if not mix_read:
        say(f"{text} ; power under {GATE_POWER:.2f}, not fitted): UNINFORMATIVE")
        return "UNINFORMATIVE"
    state = "CONFIRMED" if M["passes"] else "REFUTED"
    say(f"{text} ; rate ratio per additional chemical {ratio(M['b'], M['se'])}, p {M['p']:.4f}): {state}")
    return state


def lines_mix(M):
    say(f"  mixture, read-out: people with 0/1/2/3 chemicals in the top class {'/'.join(str(x) for x in M['counts'])}, deaths {'/'.join(str(x) for x in M['deaths'])} ; "
        f"against 0: one {ratio(M['cls_b'][0], M['cls_se'][0])}, two {ratio(M['cls_b'][1], M['cls_se'][1])}, three {ratio(M['cls_b'][2], M['cls_se'][2])} ; "
        f"three classes against none p {M['cls_p']:.4f}")
    say(f"  mixture, read-out without the straight-line terms in the model (not independent of what E11 printed for these people): rate ratio per additional "
        f"chemical in its top class {ratio(M['plain_b'], M['plain_se'])}, p {M['plain_p']:.4f}")
    say(f"  mixture, read-out on potentiation: two or more chemicals in the top class, beyond what each chemical in its top class carries alone: "
        f"{ratio(M['joint_b'], M['joint_se'])}, p {M['joint_p']:.4f} (no verdict ; D2 itself cannot tell several chemicals from one)")


# ---------------------------------------------------------------- the whole analysis (real data and self-test)
def analyse(D, rng, n_loops, ref=None, checks=None, k_force=None):
    """everything after the people are loaded. ref: the numbers of E11 (None in the self-test: the world's own numbers).
    -> dict (verdicts under "v", None if a safeguard failed)."""
    k_force = k_force or {}
    Z, Zb, S = prepare(D)
    sizes = lines_counts(D, S)
    res = {"sizes": sizes, "v": None, "k": {}, "S": S}
    hr = {}
    for key in KEYS:
        i = S[key]["idx"]
        hr[key] = float(hr_last(np.column_stack([D["Z11"][i], S[key]["lv"]]), D["t"][i], D["e"][i])[0]) if len(i) else float("nan")
    ib = S["bpa"]["idx"]
    ka = float(hr_last(D["Z11"][ib], D["t"][ib], D["e"][ib])[0])
    res.update(hr=hr, ka=ka)
    ref_sizes = {key: (ref[key][0], ref[key][1]) for key in KEYS} if ref else {key: sizes[key] for key in KEYS}
    ref_hr = {key: ref[key][2] for key in KEYS} if ref else hr
    k = res["k"]
    k["K1"] = line_k1({key: sizes[key] for key in KEYS}, k_force.get("sizes", ref_sizes))
    k["K5"] = line_k5(checks if checks is not None else [])
    if not (k["K1"] and k["K5"]):
        say(f"E34: UNINFORMATIVE ({', '.join(x for x, ok in k.items() if not ok)} failed)")
        return res
    k["K2"] = line_k2(hr, k_force.get("hr", ref_hr), ka, k_force.get("ka", E11_KA if ref else ka))
    il = S["lead"]["idx"]
    lc = D["lcot"][il]
    cc = classes(lc, np.zeros(len(il)), D["wave"][il])
    r3 = lr_added(clean(Zb[il])[0], dummies(cc), D["t"][il], D["e"][il])
    k["K3"] = line_k3(r3, len(il), int(D["e"][il].sum()))
    if not (k["K2"] and k["K3"]):
        say(f"E34: UNINFORMATIVE ({', '.join(x for x, ok in k.items() if not ok)} failed)")
        return res
    Ds = designs(Z, S, D)
    G = res["G"] = gates(Ds, D)
    read, mix_read = lines_gate(G)
    res.update(read=read, mix_read=mix_read)
    n1, nl, n2 = null_loops(Ds, D, read, mix_read, n_loops, rng)
    k["K4"] = line_k4(n1, nl, n2, n_loops, len(read), mix_read)
    if not k["K4"]:
        say("E34: UNINFORMATIVE (K4 failed)")
        return res
    R = res["R"] = {key: test_shape(Ds[key], D["t"], D["e"], full=True) for key in read}
    if read:
        lines_shape(R, read)
    v = {"D1": verdict_d1(R, read)}
    line_lead(R, read)
    M = res["M"] = test_mix(Ds["mix"], D["t"], D["e"], full=True) if mix_read else None
    if mix_read:
        lines_mix(M)
    v["D2"] = verdict_d2(M, mix_read)
    res["v"] = v
    return res


def line_header():
    say("E34 — DISRUPTOR DOSE SHAPE: FOUR CLASSES OF DOSE AND ONE MIXTURE MEASURE AGAINST LATER DEATH FROM CANCER "
        "(NHANES 2005-2014; the people, outcome and adjustment of E11 Part A; unweighted)")


def run(loader, n_loops, ref, rng, log_path):
    """one run: header, people, analysis ; an error keeps the lines printed so far and prints no verdict ; the log is written if a path is given."""
    line_header()
    code = 0
    try:
        D, checks = loader()
        analyse(D, rng, n_loops, ref=ref, checks=checks)
    except Exception as err:
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {err}) ; no further line, no verdict")
        code = 1
    if log_path is not None:
        log_path.write_text("\n".join(OUT) + "\n")
    return code


# ---------------------------------------------------------------- real data
def check_codes(d):
    """K5 on the raw files: (file, variable, results under the limit, their distinct values, detected results at or below, has a code)."""
    import pandas as pd
    out, flags = [], {}
    for key, (var, code, files) in SOURCE.items():
        parts = []
        for f in files:
            x = pd.read_sas(d / f"{f}.xpt", format="xport").set_index("SEQN")
            v = x[var]
            if code in x.columns:
                c = x[code].round()
                under = v[(c == 1) & v.notna()]
                det = v[(c == 0) & v.notna()]
                out.append((f, var, len(under), int(under.round(6).nunique()), int((det <= under.max() + 1e-9).sum()) if len(under) else 0, True))
                parts.append(c.where(v.notna()))
            else:
                out.append((f, var, 0, 0, 0, False))
                parts.append(v.where(v.isna(), 0.0))            # no comment code in this file: counted as detected
        s = pd.concat(parts)
        flags[key] = s[~s.index.duplicated()]
    return out, flags


def load(d):
    """the people of E11 Part A, built by the same code, restricted to the waves that carry the chemicals (2005-2014)."""
    from exposure_work_income import load as load_chem
    from mediators_and_ml import build as build_pool
    from pesticides_organic import add
    from pooled_risk_factors import WAVES
    df = build_pool(d)
    chem = add(load_chem(d), d)
    df = df.join(chem[KEYS], rsuffix="_c")
    waves = [w[0] for w in WAVES]
    for w in waves[1:]:
        df["w" + w] = (df["wave"] == w).astype(float)
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    checks, flags = check_codes(d)
    late = df["wave"].isin(waves[3:]).to_numpy()
    df = df[late]
    smk = np.where(~df["smk_known"].to_numpy(), -1, np.where(df["current"].to_numpy(), 2, np.where(df["former_"].to_numpy(), 1, 0)))
    D = {"age": df["age"].to_numpy(float), "male": df["male"].to_numpy(float), "wave": np.array([waves.index(w) for w in df["wave"]]),
         "smk": smk, "lcot": df["lcot"].to_numpy(float), "t": df["t"].to_numpy(float), "e": df["cancer"].to_numpy(bool),
         "Z11": df[["age", "age2", "male"] + ["w" + w for w in waves[1:]] + ["former", "cur", "lcot"]].to_numpy(float),
         "chem": {key: df[key].to_numpy(float) for key in KEYS},
         "nd": {key: flags[key].reindex(df.index).to_numpy(float) for key in KEYS}}
    return D, checks


# ---------------------------------------------------------------- self-test (simulated people only)
N_SIM = 22650
FMAX = np.array([162.0, 138.0, 114.0, 90.0, 66.0])           # months of possible follow-up by wave, to the end of 2019
UNDER = {"bpa": 0.07, "mbp": 0.02, "mhh": 0.01, "dmtp": 0.25, "tcpy": 0.80, "pba": 0.20, "d24": 0.35, "pfos": 0.002, "pfoa": 0.003, "lead": 0.004}
TARGET_LEAD = 510


def world(rng, n, level, shape=None, linear=None, mix=0.0, tobacco=True):
    """simulated survey: three disjoint thirds for the urine panels, serum and blood measured apart, results under a limit coded with a fill value.
    shape: {chemical: ratio of the registered U}; linear: {chemical: log rate per standard deviation of the log}; mix: log rate per chemical in its top class."""
    shape, linear = shape or {}, linear or {}
    wave = rng.integers(0, 5, n)
    age = rng.uniform(20, 85, n)
    male = (rng.random(n) < 0.48).astype(float)
    smk = rng.choice(3, n, p=[0.55, 0.24, 0.21])
    lcot = np.where(smk == 2, rng.normal(5.2, 1.0, n), rng.normal(-3.2, 1.3, n))
    third = rng.integers(0, 3, n)
    serum = (rng.random(n) < 0.33) & (wave < 4)
    measured = {"bpa": third == 0, "mbp": third == 0, "mhh": third == 0, "dmtp": (third == 1) & np.isin(wave, (0, 1, 3)),
                "tcpy": (third == 1) & (wave >= 1), "pba": (third == 1) & (wave >= 1), "d24": (third == 1) & (wave >= 1),
                "pfos": serum, "pfoa": serum, "lead": rng.random(n) < np.where(wave == 4, 0.745, 0.97)}
    common = {"A": rng.normal(0, 1, n), "B": rng.normal(0, 1, n), "S": rng.normal(0, 1, n)}
    group = {"bpa": "A", "mbp": "A", "mhh": "A", "dmtp": "B", "tcpy": "B", "pba": "B", "d24": "B", "pfos": "S", "pfoa": "S"}
    creat = np.exp(rng.normal(0, 0.6, n))
    chem, nd = {}, {}
    for key in KEYS:
        z = rng.normal(0, 1, n) if key == "lead" else np.sqrt(0.3) * common[group[key]] + np.sqrt(0.7) * rng.normal(0, 1, n)
        if key in ("lead", "pfos", "pfoa"):
            z = (z + 0.5 * (age - 52) / 19 + 0.3 * male) / 1.16
        thr = norm.ppf(UNDER[key])
        under = z < thr
        v = np.where(under, np.exp(thr) / np.sqrt(2), np.exp(z))
        if key not in ("lead", "pfos", "pfoa"):
            v = v / creat
        chem[key] = np.where(measured[key], v, np.nan)
        nd[key] = np.where(measured[key], under.astype(float), np.nan)
    D = {"age": age, "male": male, "wave": wave, "smk": smk, "lcot": lcot, "chem": chem, "nd": nd, "t": np.ones(n), "e": np.zeros(n, bool)}
    _, _, S = prepare(D)
    lin = level + 0.085 * (age - 60) + 0.35 * male
    if tobacco:
        lin = lin + 0.9 * (smk == 2) + 0.25 * (smk == 1) + 0.12 * (lcot - 5.2) * (smk == 2)
    for key, r in shape.items():
        c = np.zeros(n, int)
        c[S[key]["idx"]] = S[key]["c"]
        lin = lin + np.log(r) * np.isin(c, (1, 4)) - np.log(r) * 0.5 * (c > 0)
    for key, b in linear.items():
        s = np.zeros(n)
        s[S[key]["idx"]] = (S[key]["lv"] - S[key]["lv"].mean()) / S[key]["lv"].std()
        lin = lin + b * s
    if mix:
        m = np.zeros(n)
        m[S["mix"]["idx"]] = S["mix"]["m"] - S["mix"]["m"].mean()
        lin = lin + mix * m
    fmax = FMAX[wave] + rng.uniform(-12, 12, n)
    tc = rng.exponential(1.0, n) / np.exp(lin)
    to = rng.exponential(1.0, n) / np.exp(-8.6 + 0.09 * (age - 60) + 0.5 * (smk == 2))
    tt = np.minimum(np.minimum(tc, to), fmax)
    D["t"], D["e"] = np.floor(tt) + 0.5, (tc <= to) & (tc <= fmax)
    D["Z11"] = covariates(D)[1]
    return D


def calibrate(rng, n, **kw):
    """level of the simulated cancer death rate such that the lead subsample has about the number of deaths of E11."""
    level = -9.3
    for _ in range(4):
        got = 0
        for _ in range(2):
            D = world(rng, n, level, **kw)
            got += int(D["e"][~np.isnan(D["chem"]["lead"])].sum())
        level += float(np.log(2 * TARGET_LEAD / max(got, 1)))
    return level


def power_worlds(rng, n, n_worlds):
    """simulated power of the full registered rule against the power computed from the design, chemical by chemical and for the mixture."""
    configs = [({"bpa": U_RATIO, "pba": U_RATIO, "pfos": U_RATIO}, 0.0), ({"mhh": U_RATIO, "tcpy": U_RATIO, "dmtp": U_RATIO, "pfoa": U_RATIO}, 0.0),
               ({"mbp": U_RATIO, "d24": U_RATIO}, 0.0), ({}, float(np.log(MIX_RATIO))),
               ({"bpa": 1.5, "lead": 1.5}, 0.0)]                      # the last one is a read-out: a weaker U, and lead (a U of 2.0 on lead is world A)
    out = {}
    for ci, (shape, mix) in enumerate(configs):
        level = calibrate(rng, n, shape=shape, mix=mix)
        for _ in range(n_worlds):
            D = world(rng, n, level, shape=shape, mix=mix)
            Z, _, S = prepare(D)
            Ds = designs(Z, S, D, only=list(shape) + (["mix"] if mix else []))
            for key, r in shape.items():
                d = Ds[key]
                t, e = D["t"][d["i"]], D["e"][d["i"]]
                pw = design_power(d["Zs"], d["A"], u_beta(r), t, e, ALPHA_SHAPE)[0]
                ts = test_shape(d, D["t"], D["e"])
                out.setdefault((key, r), []).append((ts["passes"], ts["p3"] < ALPHA_SHAPE, pw, int(e.sum())))
            if mix:
                d = Ds["mix"]
                pw = design_power(d["Zs"], d["A"], np.array([mix]), D["t"][d["i"]], D["e"][d["i"]], ALPHA_MIX)[0]
                tm = test_mix(d, D["t"], D["e"])
                out.setdefault(("mix", MIX_RATIO), []).append((tm["passes"], tm["p"] < ALPHA_MIX, pw, int(D["e"][d["i"]].sum())))
    return out


def lines_power(tally, n_worlds):
    say(f"  POWER at the sizes of E11 ({n_worlds} simulated worlds per configuration ; 'rule' = share of worlds in which the full registered rule passes ; "
        f"'design' = mean power computed from the design alone, the number used by gate G in the real run):")
    worst, excess, readable = 0.0, [], []
    for (key, r), rows in tally.items():
        a = np.array(rows, float)
        rule, first, design, deaths = a[:, 0].mean(), a[:, 1].mean(), a[:, 2].mean(), a[:, 3].mean()
        if key == "mix":
            say(f"    mixture, rate ratio {r:.2f} per chemical in its top class, about {deaths:.0f} deaths: rule {rule:.2f} ; design {design:.2f}")
        else:
            say(f"    {SHORT[key].ljust(11)} U of {r:.1f}, about {deaths:.0f} deaths: rule {rule:.2f} (classes against none alone {first:.2f}) ; design {design:.2f}")
        if r in (U_RATIO, MIX_RATIO):
            worst = max(worst, design - rule)
            excess.append(design - rule)
            if design >= GATE_POWER:
                readable.append(key)
    say(f"    expected readable at the sizes of E11 (design power at least {GATE_POWER:.2f}): {', '.join(SHORT.get(k, 'mixture') for k in readable) or 'none'} ; "
        f"of the nine disruptors or pesticides: {sum(k in NINE for k in readable)}")
    mean = float(np.mean(excess))
    say(f"    design power minus simulated rule, registered effects: mean over the {len(excess)} configurations {mean:+.3f} (allowed +0.05) ; "
        f"largest {worst:+.2f} (allowed +0.15, the sampling error of one configuration being about 0.05)")
    return worst, mean, readable


def selftest() -> int:
    global null_limit
    rng = np.random.default_rng(SEED)
    ok = {}
    say("SELFTEST (simulated people only ; nothing is written to results/)")

    # ---- pieces checked by hand
    v = np.r_[np.full(10, 0.2), np.arange(1, 31)].astype(float)
    nd = np.r_[np.ones(10), np.zeros(30)]
    c = classes(v, nd, np.zeros(40, int))
    v2 = np.r_[np.full(20, 0.2), np.arange(1, 21)].astype(float)
    c2 = classes(v2, np.r_[np.ones(20), np.zeros(20)], np.zeros(40, int))
    v3 = np.r_[np.arange(40.0), np.arange(40.0) * 10]
    c3 = classes(v3, np.zeros(80), np.r_[np.zeros(40, int), np.ones(40, int)])
    tie = classes(np.r_[np.zeros(12), np.arange(1, 29)].astype(float), np.zeros(40), np.zeros(40, int))
    dil = classes(np.r_[5.0, 1.0, 2.0, 3.0, 4.0, 6.0, 7.0, 8.0], np.r_[1.0, np.zeros(7)], np.zeros(8, int))      # a diluted result under the limit ranks first
    ok["classes"] = (list(np.bincount(c)[1:]) == [10, 10, 10, 10] and set(c[:10]) == {1} and list(np.bincount(c2)[1:]) == [20, 7, 6, 7] and set(c2[:20]) == {1}
                     and np.array_equal(c3[:40], c3[40:]) and list(np.bincount(c3)[1:]) == [20, 20, 20, 20] and set(tie[:12]) == {1} and (tie[12:] > 1).all()
                     and dil[0] == 1 and dil[1] == 1 and dil[2] == 2 and dil[4] == 3 and np.array_equal(dummies(np.array([1, 2, 3, 4])), np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1.0]])))
    n = 3000
    X = rng.normal(0, 1, (n, 3))
    X = np.column_stack([X, X[:, 0] - 2 * X[:, 1], np.ones(n)])
    T = rng.exponential(1 / np.exp(0.5 * X[:, 0] - 0.3 * X[:, 2]))
    C = rng.exponential(1.0, n)
    t, e = np.floor(np.minimum(T, C) * 20) + 0.5, T <= C
    Xs, kept, _ = clean(X)
    b, cov = cox_fit(Xs, t, e)
    ll, g, H = cox_parts(Xs, t, e, b)
    eps = 1e-5
    num = (cox_parts(Xs, t, e, b + np.r_[eps, 0, 0])[0] - cox_parts(Xs, t, e, b - np.r_[eps, 0, 0])[0]) / (2 * eps)
    ok["cox pieces"] = kept == [0, 1, 2] and np.abs(g - 1e-3 * b).max() < 1e-4 and np.abs(np.linalg.inv(H + 1e-3 * np.eye(3)) - cov).max() < 1e-6 \
        and abs(num - g[0]) < 1e-3 and abs(b[0] - 0.5) < 0.08 and abs(b[2] + 0.3) < 0.08
    r = lr_added(Xs[:, :2], Xs[:, 2:3], t, e)
    r0 = lr_added(Xs, rng.normal(0, 1, (n, 2)), t, e)
    ok["likelihood ratio"] = r["p"] < 1e-6 and r["df"] == 1 and abs(r["b"][0] + 0.3) < 0.08 and r0["df"] == 2 and r0["p"] > 0.001 \
        and lr_added(Xs, np.column_stack([Xs[:, 0], np.ones(n)]), t, e)["df"] == 0
    x = rng.normal(0, 1, 500)
    sp = spline3(x)
    xs = np.r_[x, 50.0, 51.0, 52.0, -50.0, -51.0]
    sx = spline3(xs)
    ok["spline"] = sp.shape == (500, 2) and abs((sx[-4, 1] - sx[-5, 1]) - (sx[-3, 1] - sx[-4, 1])) < 1e-6 and abs(sx[-1, 1]) < 1e-12 and abs(sx[-2, 1]) < 1e-12 \
        and spline3(np.ones(50)).shape == (50, 1)
    ok["words"] = shape_word(np.array([-0.5, -0.6, 0.1])) == "U (both ends above the middle)" and shape_word(np.array([0.5, 0.6, 0.1])).startswith("inverted U") \
        and shape_word(np.array([0.1, 0.2, 0.3])) == "rising" and shape_word(np.array([-0.1, -0.2, -0.3])) == "falling" \
        and shape_word(np.array([0.3, -0.2, 0.5])) == "irregular" and shape_word(np.array([np.nan, 0, 0])) == "not defined"
    st = np.array([0, 0, 0, 1, 1, 2, 2, 2, 2, 3])
    Dp = {"t": np.arange(10.0), "e": np.arange(10) % 2 == 0}
    tp, ep = permuted(Dp, st, np.random.default_rng(1))
    ok["permutation"] = all(sorted(tp[st == s]) == sorted(Dp["t"][st == s]) for s in range(4)) and np.array_equal(ep, (tp % 2 == 0)) and not np.array_equal(tp, Dp["t"]) \
        and null_limit(200) == 18 and abs(ALPHA_SHAPE - 0.005) < 1e-12 and len(NINE) == 9 and np.allclose(u_beta(), [-np.log(2), -np.log(2), 0])
    say(f"  pieces checked by hand: {', '.join(k for k in ok)} -> {'all hold' if all(ok.values()) else 'A CHECK FAILED'}")

    # ---- world A: planted shapes must be found
    say("  WORLD A — planted: a U of 3.0 on bisphenol A and a U of 2.0 on lead ; nothing else")
    shapeA = {"bpa": 3.0, "lead": 2.0}
    DA = world(rng, N_SIM, calibrate(rng, N_SIM, shape=shapeA), shape=shapeA)
    good = [("EPH_D", "URXBPH", 182, 1, 0, True), ("PBCD_D", "LBXBPB", 0, 0, 0, False)]
    A = analyse(DA, rng, 30, checks=good)
    RA = A.get("R", {})
    ok["A found"] = A["v"] is not None and A["v"]["D1"] == "CONFIRMED" and "bpa" in RA and RA["bpa"]["passes"] \
        and "lead" in RA and RA["lead"]["passes"] and shape_word(RA["bpa"]["b"]).startswith("U") and shape_word(RA["lead"]["b"]).startswith("U")
    ok["A recovered"] = "lead" in RA and abs(RA["lead"]["b"][0] + np.log(2)) < 0.3 and abs(RA["lead"]["b"][1] + np.log(2)) < 0.3 and abs(RA["lead"]["b"][2]) < 0.3 \
        and "bpa" in RA and abs(RA["bpa"]["b"][0] + np.log(3)) < 0.45 and abs(RA["bpa"]["b"][1] + np.log(3)) < 0.45 and abs(RA["bpa"]["b"][2]) < 0.45
    ok["A sizes"] = all(abs(A["sizes"][key][0] / E11[key][0] - 1) < 0.15 for key in KEYS) and all(abs(A["sizes"][key][1] / E11[key][1] - 1) < 0.45 for key in KEYS)
    ok["A under the limit"] = A["S"]["tcpy"]["under"] > 0.7 and abs((A["S"]["tcpy"]["c"] == 1).mean() - A["S"]["tcpy"]["under"]) < 1e-9 \
        and abs((A["S"]["bpa"]["c"] == 1).mean() - 0.25) < 0.01 and len(A["S"]["mix"]["idx"]) > 12000 \
        and 1.5 < A["G"]["bpa"][3] < U_RATIO and A["G"]["tcpy"][3] > U_RATIO and A["G"]["bpa"][0] >= GATE_POWER

    # ---- world A2: a straight line is not a shape ; a planted mixture effect must be found
    say("  WORLD A2 — planted: a straight-line effect of 1.5 per standard deviation on lead, a mixture effect of 1.40 per chemical in its top class ; nothing else ; "
        "three times the deaths of E11, so that the mixture gate passes")
    linA, mixA = {"lead": float(np.log(1.5))}, float(np.log(1.40))
    DA2 = world(rng, N_SIM, calibrate(rng, N_SIM, linear=linA, mix=mixA) + float(np.log(3.0)), linear=linA, mix=mixA)
    A2 = analyse(DA2, rng, 10, checks=good)
    R2 = A2.get("R", {})
    ok["A2 straight line is not a shape"] = "lead" in R2 and R2["lead"]["p3"] < ALPHA_SHAPE and not R2["lead"]["passes"] and shape_word(R2["lead"]["b"]) == "rising" \
        and abs(R2["lead"]["lin"] - np.log(1.5)) < 0.15 and R2["lead"]["ps"] < ALPHA_SHAPE
    ok["A2 mixture found"] = A2["v"] is not None and A2["v"]["D2"] == "CONFIRMED" and A2["mix_read"] and abs(A2["M"]["b"] - mixA) < 0.25 and np.isfinite(A2["M"]["joint_p"]) \
        and abs(A2["M"]["plain_b"] - mixA) < 0.15

    # ---- two checks added by the audit of 2026-11-22 (they draw nothing from the main random stream, so every other line is unchanged)
    Zm, _, Sm = prepare(DA2)
    dm = designs(Zm, Sm, DA2, only=["mix"])["mix"]
    back = test_mix(dict(dm, A=-dm["A"]), DA2["t"], DA2["e"])
    ok["D2 needs a positive coefficient"] = bool(back["p"] < ALPHA_MIX and back["b"] < 0 and not back["passes"])
    say(f"  D2 needs a positive coefficient: the count of world A2 turned round by hand gives p {back['p']:.2g} with a coefficient of {back['b']:+.2f} "
        f"-> {'not confirmed, as wanted' if not back['passes'] else 'CONFIRMED, WRONG'}")
    say("  WORLD A3 — planted: a straight-line effect of 1.5 per standard deviation on each of bisphenol A, MnBP and MEHHP ; no mixture effect ; "
        "three times the deaths of E11")
    rngl = np.random.default_rng(SEED + 2)
    linP = {key: float(np.log(1.5)) for key in PANELS["A"]}
    DL = world(rngl, N_SIM, calibrate(rngl, N_SIM, linear=linP) + float(np.log(3.0)), linear=linP)
    Zl, _, Sl = prepare(DL)
    ML = test_mix(designs(Zl, Sl, DL, only=["mix"])["mix"], DL["t"], DL["e"], full=True)
    ok["straight lines alone do not confirm D2"] = bool(ML["plain_p"] < 1e-4 and ML["plain_b"] > 0 and not ML["passes"])
    say(f"    the count alone, without the straight-line terms: rate ratio per additional chemical {ratio(ML['plain_b'], ML['plain_se'])}, p {ML['plain_p']:.2g} "
        f"(it restates the straight lines) ; the registered test, with the straight-line terms: {ratio(ML['b'], ML['se'])}, p {ML['p']:.4f} "
        f"-> {'not confirmed, as wanted' if not ML['passes'] else 'CONFIRMED, WRONG'}")

    # ---- world B: null world (its own seed, see the pre-registration, section 6)
    say("  WORLD B — null world: tobacco and age only, no chemical does anything")
    rngb = np.random.default_rng(SEED + 1)
    level0 = calibrate(rngb, N_SIM)
    DB = world(rngb, N_SIM, level0)
    B = analyse(DB, rngb, 60, checks=good)
    ok["B not flagged"] = B["v"] is not None and B["v"]["D1"] != "CONFIRMED" and B["v"]["D2"] != "CONFIRMED" and B["k"]["K4"] \
        and not any(r["passes"] for r in B["R"].values())
    nn = 100
    fam = mixhit = 0
    small = np.zeros(2)
    for _ in range(nn):
        Dn = world(rngb, N_SIM, level0)
        Zn, _, Sn = prepare(Dn)
        Dsn = designs(Zn, Sn, Dn, only=list(PANELS["A"]) + ["mix"])
        ts = [test_shape(Dsn[key], Dn["t"], Dn["e"]) for key in PANELS["A"]]
        fam += any(x["passes"] for x in ts)
        small += [sum(x["p3"] < 0.05 for x in ts), sum(x["p3"] < ALPHA_SHAPE for x in ts)]
        mixhit += test_mix(Dsn["mix"], Dn["t"], Dn["e"])["passes"]
    lim = int(binom.ppf(0.99, nn, NULL_RATE))
    say(f"  size of the tests in {nn} null worlds (bisphenol A, MnBP, MEHHP and the mixture): the rule passes for at least one chemical in {fam} worlds, "
        f"D2 would be CONFIRMED in {mixhit} (limit {lim} each, a rate of 5 %) ; share of the {3 * nn} class tests with p under 0.05: {small[0] / (3 * nn):.3f}, "
        f"under {ALPHA_SHAPE}: {small[1] / (3 * nn):.4f}")
    ok["null size"] = fam <= lim and mixhit <= lim and small[0] / (3 * nn) < 0.09

    # ---- the stops
    say("  the safeguards bite (the [FAIL] lines below are wanted: each is a hand-made bad case):")

    def stopped(res, mark, name):
        new = OUT[mark:]
        return res["v"] is None and new[-1] == f"E34: UNINFORMATIVE ({name} failed)" and not any(s.startswith(("D1 ", "D2 ")) for s in new) \
            and not any("readable chemicals (rate ratios" in s for s in new)

    mark = len(OUT)
    bad_sizes = {key: B["sizes"][key] for key in KEYS}
    bad_sizes["pba"] = (bad_sizes["pba"][0] + 1, bad_sizes["pba"][1])
    S1 = analyse(DB, rng, 2, checks=good, k_force={"sizes": bad_sizes})
    ok["K1 stops"] = stopped(S1, mark, "K1") and "K2" not in S1["k"] and "G" not in S1
    mark = len(OUT)
    S5 = analyse(DB, rng, 2, checks=[("EPH_D", "URXBPH", 182, 2, 0, True)])
    S5b = analyse(DB, rng, 2, checks=[("EPH_D", "URXBPH", 182, 1, 3, True)])
    S5c = analyse(DB, rng, 2, checks=[])
    ok["K5 stops"] = stopped(S5, mark, "K5") and S5b["v"] is None and S5c["v"] is None and "G" not in S5
    mark = len(OUT)
    bad_hr = dict(B["hr"])
    bad_hr["d24"] += 0.002
    S2 = analyse(DB, rng, 2, checks=good, k_force={"hr": bad_hr})
    S2b = analyse(DB, rng, 2, checks=good, k_force={"ka": B["ka"] + 0.002})
    ok["K2 stops"] = stopped(S2, mark, "K2") and S2b["v"] is None and "G" not in S2
    say("  WORLD C — tobacco does nothing: K3 must fail ([FAIL] wanted) and nothing may be read")
    mark = len(OUT)
    DC = world(rng, N_SIM, calibrate(rng, N_SIM, tobacco=False), tobacco=False)
    S3 = analyse(DC, rng, 2, checks=good)
    ok["K3 stops"] = stopped(S3, mark, "K3") and not S3["k"]["K3"] and "G" not in S3
    say("  K4 failed (the limit is set below zero by hand, [FAIL] wanted): nothing may be read")
    kept_limit = null_limit
    null_limit = lambda n_loops: -1                                      # noqa: E731
    mark = len(OUT)
    try:
        S4 = analyse(DB, rng, 2, checks=good)
    finally:
        null_limit = kept_limit
    ok["K4 stops"] = stopped(S4, mark, "K4") and "R" not in S4 and null_limit(200) == 18
    say("  WORLD D — a survey four times smaller: every gate must fail and both verdicts must be UNINFORMATIVE without any fit of a chemical")
    DD = world(rng, N_SIM // 4, level0)
    mark = len(OUT)
    Dd = analyse(DD, rng, 2, checks=good)
    ok["gate stops"] = Dd["v"] == {"D1": "UNINFORMATIVE", "D2": "UNINFORMATIVE"} and Dd["read"] == [] and Dd["R"] == {} and Dd["M"] is None \
        and sum("not fitted, not read" in s for s in OUT[mark:]) == 11 and not any("readable chemicals (rate ratios" in s for s in OUT[mark:])

    say("  the run wrapper: a run on world D, then a run whose loader fails (the error line is wanted ; no log is written in the self-test)")
    mark = len(OUT)
    c0 = run(lambda: (DD, good), 2, None, rng, None)
    mid = len(OUT)

    def broken():
        raise FileNotFoundError("a file of the survey is missing")

    c1 = run(broken, 2, None, rng, None)
    ok["run wrapper"] = c0 == 0 and c1 == 1 and OUT[mark].startswith("E34 — DISRUPTOR DOSE SHAPE") and OUT[mid - 1].startswith("D2 (") \
        and len(OUT) - mid == 2 and OUT[-1].startswith("  THE RUN STOPPED ON AN ERROR")

    # ---- the verdict rules on hand-made tables
    say("  the verdict rules on hand-made tables (the verdict lines below are not results):")

    def fake(passing=()):
        return {key: {"passes": key in passing} for key in KEYS}

    five = ["bpa", "mbp", "mhh", "pfos", "pfoa"]
    ok["verdict rules"] = (verdict_d1(fake(), five) == "REFUTED" and verdict_d1(fake(), five[:4] + ["lead"]) == "UNINFORMATIVE"
                           and verdict_d1(fake(["bpa"]), ["bpa"]) == "CONFIRMED" and verdict_d1(fake(["lead"]), five + ["lead"]) == "REFUTED"
                           and verdict_d1(fake(["pba"]), five) == "REFUTED" and verdict_d1(fake(), []) == "UNINFORMATIVE"
                           and verdict_d2(None, False) == "UNINFORMATIVE" and verdict_d2({"passes": True, "b": 0.2, "se": 0.05, "p": 0.001}, True) == "CONFIRMED"
                           and verdict_d2({"passes": False, "b": -0.2, "se": 0.05, "p": 0.001}, True) == "REFUTED")
    line_lead(fake(["lead"]), ["lead"])
    line_lead(fake(), [])

    # ---- power
    nw = 100
    tally = power_worlds(rng, N_SIM, nw)
    worst, mean, readable = lines_power(tally, nw)
    ok["design power is not optimistic"] = worst <= 0.15 and mean <= 0.05
    ok["power read"] = len(readable) >= 1
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", ok)
    return 0 if all(ok.values()) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    log_path = HERE.parent / "results" / LOG
    if log_path.exists():
        print(f"{log_path} exists: E34 has been run. It is run once ; nothing is done.")
        return 2
    d = Path(args[0])
    return run(lambda: load(d), N_NULL, E11, np.random.default_rng(SEED), log_path)


if __name__ == "__main__":
    sys.exit(main())
