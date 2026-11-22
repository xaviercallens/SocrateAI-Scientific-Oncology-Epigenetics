#!/usr/bin/env python3
"""E31 — avoided combination: does carrying a combination of genes the cohort avoids say more about the
site of the sequenced sample (primary or metastasis) than carrying a rare combination?

Pre-registration: protocol/PREREG-E31-avoided-combination.md

Not a dual model: a regression at the level of the tumour, with adjustment terms. The complex and the
random tables are those of E23 Part B (sim/comutation_topology.py).

Order of the real run, fixed: K1 checksum, K2 reproduction of E23, K3 the floor on the number of
discordant tumours, K5 power on the real design. The column that holds the sample site is opened only
if all four pass.

Data (not redistributed): MSK-IMPACT 2017 (Zehir et al., Nat Med 2017, doi 10.1038/nm.4333), cBioPortal
datahub. Files expected in the directory named by ELENCHUS_COMUT (default as in E23).

Usage:  python3 -P sim/avoided_combination.py --selftest
        python3 -P sim/avoided_combination.py            (one run)
"""
from __future__ import annotations

import hashlib
import os
import sys
import time
from itertools import combinations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
import comutation_topology as ct  # noqa: E402

LOG = HERE.parent / "results" / "avoided_combination_log.txt"
K = ct.K_MAIN                      # a set of genes is a face when at least K tumours carry all of them
FLOOR = 200                        # discordant tumours needed (plan, rank 5)
N_NULL = 200                       # random tables for the excess
N_LOOPS = 200                      # null loops
N_POWER = 200                      # simulated outcomes for the power
SEED = 31
SHARE = 0.6                        # development ; the rest is the locked control
BAR = 3.84                         # likelihood ratio, one degree of freedom, 0.05
RIDGE = 1.0                        # penalty on the adjustment terms only
OR_REG = 1.5                       # registered effect for the power: odds ratio of a metastatic sample, carriers of A against the others
POWER_MIN = 0.8
PREV = 0.43                        # share of metastatic first samples, seen in the plan (4,456 of 10,336)
K4_MAX = 0.10                      # largest share of null loops allowed to pass the bar on development
GENE_CLASSES = ((0, 2), (3, 4), (5, 8), (9, 10 ** 6))
E23 = {"tumours": 10336, "pairs": 435, "triples": 3899, "quadruples": 21128, "avoided triples": 161, "avoided quadruples": 3301}
N_MET_PLAN, N_COHORT_PLAN = 4456, 9822
OUT = []


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


def safeguard(tag, ok, text):
    say(f"[{'PASS' if ok else 'FAIL'}] {tag} {text}")
    return bool(ok)


def stop(why):
    say(f"  stopped, no verdict: {why}")
    say("E31: UNINFORMATIVE")
    return None


def header():
    say("E31 — AVOIDED COMBINATION: SITE OF THE SEQUENCED SAMPLE AGAINST AVOIDED AND RARE COMBINATIONS OF MUTATED GENES (MSK-IMPACT 2017; one sample per patient; glioma left out)")


def cohort_line(n):
    say(f"  analysed cohort: {n} tumours other than glioma ({N_COHORT_PLAN} in the plan) ; the complex is built on these tumours with the 30 genes of E23")


def k6(n_met, expected=N_MET_PLAN):
    return safeguard("K6", n_met == expected, f"metastatic first samples among all patients: {n_met} ({expected} in the plan)")


# ---------------------------------------------------------------- avoided and rare combinations
def combos(M):
    """-> (avoided, rare): lists of triples and quadruples of genes carried by 1 to K-1 tumours.
    avoided: every sub-combination one gene smaller is a face (a minimal non-face of the complex of E23).
    rare: no condition on the sub-combinations."""
    pair, tri, quad = ct.supports(ct.bitsets(M))
    E = {e for e, c in pair.items() if c >= K}
    T = {t for t, c in tri.items() if c >= K}
    rare = [t for t, c in tri.items() if c < K] + [q for q, c in quad.items() if c < K]
    avoided = [t for t, c in tri.items() if c < K and all(f in E for f in combinations(t, 2))]
    avoided += [q for q, c in quad.items() if c < K and all(f in T for f in combinations(q, 3))]
    return avoided, rare


def carried(M, sets):
    out = np.zeros(M.shape[0], int)
    for s in sets:
        out += M[:, list(s)].all(1)
    return out


def counts(M):
    """number of avoided (a) and of rare (r) combinations carried by each tumour."""
    avoided, rare = combos(M)
    return carried(M, avoided), carried(M, rare), len(avoided), len(rare)


def excess(M, strata, a, r, n_null, seed):
    """log(1 + count) minus its mean over random tables that keep the counts within cancer type; the whole
    pipeline (complex, avoided, rare) is redone on each random table."""
    rng = np.random.default_rng(seed)
    rows = [set(np.flatnonzero(M[i])) for i in range(M.shape[0])]
    sa, sr = np.zeros(M.shape[0]), np.zeros(M.shape[0])
    for _ in range(n_null):
        Rm = ct.to_matrix(ct.curveball(rows, strata, rng), M.shape[1])
        an, rn, _, _ = counts(Rm)
        sa += np.log1p(an)
        sr += np.log1p(rn)
    return np.log1p(a) - sa / n_null, np.log1p(r) - sr / n_null


# ---------------------------------------------------------------- the regression
def codes(x):
    return np.unique(np.asarray(x), return_inverse=True)[1]


def dummies(c):
    c = codes(c)
    return np.eye(c.max() + 1)[c][:, 1:]


def std(x):
    s = x.std()
    return (x - x.mean()) / s if s > 0 else x * 0.0


def gene_class(ng):
    return np.array([next(j for j, (lo, hi) in enumerate(GENE_CLASSES) if lo <= v <= hi) for v in ng])


def nuisance(meta, ng):
    """adjustment terms: cancer type, panel, exact number of mutated genes (0 to 8, 9+), mutation burden,
    purity with an indicator for a missing value."""
    pur = np.asarray(meta["purity"], float)
    miss = np.isnan(pur)
    pur = np.where(miss, np.nanmean(pur) if (~miss).any() else 0.0, pur)
    tmb = np.asarray(meta["tmb"], float)
    tmb = np.where(np.isnan(tmb), np.nanmedian(tmb), tmb)
    cols = [dummies(meta["stratum"]), np.asarray(meta["panel"], float)[:, None], dummies(np.minimum(ng, 9)),
            std(np.log1p(tmb))[:, None], std(pur)[:, None], miss.astype(float)[:, None]]
    X = np.hstack(cols)
    return X[:, X.std(0) > 0]


def logit_fit(X, y, pen, start=None):
    """penalised logistic regression (Newton) -> coefficients, penalised log-likelihood."""
    b = np.zeros(X.shape[1]) if start is None else start.copy()
    for _ in range(50):
        eta = np.clip(X @ b, -30, 30)
        p = 1.0 / (1.0 + np.exp(-eta))
        H = (X * (p * (1 - p))[:, None]).T @ X + np.diag(pen) + 1e-9 * np.eye(len(b))
        step = np.linalg.solve(H, X.T @ (y - p) - pen * b)
        b = b + step
        if np.abs(step).max() < 1e-8:
            break
    eta = np.clip(X @ b, -30, 30)
    return b, float((y * eta - np.logaddexp(0, eta)).sum() - 0.5 * (pen * b * b).sum())


def gate_fit(N, R, A, y):
    """-> likelihood ratio of A added to R, coefficient of A, and the read-outs for R alone and A alone."""
    one = np.ones((len(y), 1))
    X0 = np.hstack([one, N])
    p0 = np.r_[0.0, np.full(N.shape[1], RIDGE)]
    b0, l0 = logit_fit(X0, y, p0)
    bR, lR = logit_fit(np.hstack([X0, R[:, None]]), y, np.r_[p0, 0.0], np.r_[b0, 0.0])
    bA, lA = logit_fit(np.hstack([X0, A[:, None]]), y, np.r_[p0, 0.0], np.r_[b0, 0.0])
    bF, lF = logit_fit(np.hstack([X0, R[:, None], A[:, None]]), y, np.r_[p0, 0.0, 0.0], np.r_[bR, 0.0])
    return {"lr": 2 * (lF - lR), "b": bF[-1], "lr_R": 2 * (lR - l0), "b_R": bR[-1], "lr_A": 2 * (lA - l0), "b_A": bA[-1]}


def kept(fd, fc):
    return fd["lr"] >= BAR and fc["lr"] >= BAR and fd["b"] * fc["b"] > 0


def verdict(fd, fc, q95):
    """the registered rule: the bar on development and on the locked control, same sign, and the locked control
    above the 95th percentile of the null loops."""
    return bool(kept(fd, fc) and fc["lr"] > q95)


def split(rng, strata):
    dev = np.zeros(len(strata), bool)
    for s in np.unique(strata):
        idx = rng.permutation(np.flatnonzero(strata == s))
        dev[idx[:int(round(SHARE * len(idx)))]] = True
    return dev


def shuffled(rng, cells):
    """a permutation of the tumours inside each cell (cancer type x class of number of mutated genes)."""
    perm = np.arange(len(cells))
    for c in np.unique(cells):
        idx = np.flatnonzero(cells == c)
        perm[idx] = rng.permutation(idx)
    return perm


def power(N, R, A, dev, carrier, odds, n, seed, prev=PREV):
    """share of simulated outcomes (odds of a metastatic sample multiplied by `odds` in the tumours that carry
    an avoided combination ; no other effect) where A passes the bar on development and on the locked control
    with the same sign ; also the share that passes on the locked control alone."""
    rng = np.random.default_rng(seed)
    eta = np.log(prev / (1 - prev)) + np.log(odds) * carrier
    both = one = 0
    for _ in range(n):
        y = (rng.random(len(A)) < 1 / (1 + np.exp(-eta))).astype(float)
        fd, fc = gate_fit(N[dev], R[dev], A[dev], y[dev]), gate_fit(N[~dev], R[~dev], A[~dev], y[~dev])
        both += kept(fd, fc)
        one += fc["lr"] >= BAR
    return both / n, one / n


# ---------------------------------------------------------------- printed lines
def fit_line(name, f, n, n_met, gap):
    say(f"    {name.ljust(14)} {n:>5} tumours, {n_met:>5} metastatic samples : A added to R: coefficient {f['b']:+.3f} per SD, likelihood ratio {f['lr']:.2f} (bar {BAR})"
        f" ; implied odds ratio, one avoided combination against none, {np.exp(f['b'] * gap):.2f}"
        f" ; read-outs, no verdict: R alone {f['b_R']:+.3f} ({f['lr_R']:.2f}), A alone {f['b_A']:+.3f} ({f['lr_A']:.2f})")


def run(M, meta, outcome, n_null=N_NULL, n_loops=N_LOOPS, n_power=N_POWER, odds=OR_REG):
    """M: tumours x genes boolean (the analysed cohort) ; meta: stratum, panel, tmb, purity ; outcome: a
    function called only after the floor and the power have passed. -> dict of what was computed, or None."""
    strata = codes(meta["stratum"])
    ng = M.sum(1)
    a, r, n_av, n_rare = counts(M)
    ca, cr = a > 0, r > 0
    disc = int((ca != cr).sum())
    say(f"  {M.shape[0]} tumours, {M.shape[1]} genes, {strata.max() + 1} cancer-type strata ; faces at {K} tumours ; avoided combinations carried by 1 to {K - 1} tumours: {n_av}"
        f" ; rare combinations: {n_rare}")
    say(f"  tumours carrying an avoided combination (A > 0): {int(ca.sum())} ; a rare combination (R > 0): {int(cr.sum())} ; both: {int((ca & cr).sum())}"
        f" ; of the carriers of A, with 5 mutated genes or more: {int((ca & (ng >= 5)).sum())}")
    if not safeguard("K3", disc >= FLOOR, f"tumours where A > 0 and R > 0 disagree: {disc} (floor {FLOOR}) ; the sample site has not been opened"):
        return stop("K3: too few discordant tumours ; the sample site is not read")
    t0 = time.time()
    A, R = excess(M, strata, a, r, n_null, SEED)
    say(f"  excess over {n_null} random tables that keep the counts within cancer type, on the scale log(1 + count): A mean {A.mean():+.3f}, SD {A.std():.3f} ; R mean {R.mean():+.3f}, SD {R.std():.3f}"
        f" ; correlation of A and R {np.corrcoef(A, R)[0, 1] if A.std() > 0 and R.std() > 0 else float('nan'):.3f} ; {time.time() - t0:.0f} s")
    gap = float(np.log(2) / A.std()) if A.std() > 0 else 0.0     # one avoided combination against none, at the same random expectation, in SD of A
    A, R = std(A), std(R)
    N = nuisance(meta, ng)
    dev = split(np.random.default_rng(SEED), strata)
    say(f"  development {int(dev.sum())} tumours ({int((ca != cr)[dev].sum())} discordant) ; locked control {int((~dev).sum())} tumours ({int((ca != cr)[~dev].sum())} discordant)"
        f" ; {N.shape[1]} adjustment terms")
    pw = {o: power(N, R, A, dev, ca, o, n_power, SEED + 1 + i) for i, o in enumerate((1.0, OR_REG, 2.0, 3.0, 4.0))}
    say(f"  power on this design, {n_power} simulated outcomes each (kept on development and locked control, same sign ; in brackets: locked control alone): "
        + " ; ".join(f"odds ratio {o} for the carriers of A: {b:.2f} ({c:.2f})" for o, (b, c) in pw.items()))
    if not safeguard("K5", pw[odds][0] >= POWER_MIN, f"power at the {'registered ' if odds == OR_REG else 'self-test '}odds ratio {odds} for the carriers of an avoided combination: {pw[odds][0]:.2f} (at least {POWER_MIN}) ; the sample site has not been opened"):
        return stop("K5: power under 0.8 ; the sample site is not read")
    y = outcome()
    if y is None:
        return stop("K6: the sample site could not be read as registered")
    y = np.asarray(y, float)
    say(f"  the sample site, opened now: {int(y.sum())} metastatic samples of {len(y)} ({100 * y.mean():.1f} %)")
    fd, fc = gate_fit(N[dev], R[dev], A[dev], y[dev]), gate_fit(N[~dev], R[~dev], A[~dev], y[~dev])
    fit_line("development", fd, int(dev.sum()), int(y[dev].sum()), gap)
    fit_line("locked control", fc, int((~dev).sum()), int(y[~dev].sum()), gap)
    rng = np.random.default_rng(SEED + 10)
    cells = strata * 10 + gene_class(ng)
    ld, lc, nk = [], [], 0
    for _ in range(n_loops):
        p = shuffled(rng, cells)
        As, Rs = A[p], R[p]
        nd, nc = gate_fit(N[dev], Rs[dev], As[dev], y[dev]), gate_fit(N[~dev], Rs[~dev], As[~dev], y[~dev])
        ld.append(nd["lr"])
        lc.append(nc["lr"])
        nk += kept(nd, nc)
    q95 = float(np.percentile(lc, 95))
    share = float(np.mean(np.array(ld) >= BAR))
    say(f"  {n_loops} null loops (A and R shuffled together inside cancer type x class of number of mutated genes): loops that keep A: {nk}"
        f" ; 95th percentile of the likelihood ratio on the locked control {q95:.2f}")
    if not safeguard("K4", share <= K4_MAX, f"null loops passing the bar on development: {100 * share:.1f} % (at most {100 * K4_MAX:.0f} %)"):
        return stop("K4: the null loops pass the bar too often")
    ok = verdict(fd, fc, q95)
    say(f"X1 (carrying an avoided combination adds to carrying a rare one, for the site of the sequenced sample: likelihood ratio at least {BAR} on development, {fd['lr']:.2f},"
        f" and on the locked control, {fc['lr']:.2f}, same sign, and above the 95th percentile of the null loops, {q95:.2f}): {'CONFIRMED' if ok else 'REFUTED'}")
    say("  an association with the site of the sample, not with stage, cause or outcome ; no statement about any person")
    return {"dev": fd, "ctl": fc, "kept": ok, "disc": disc, "gap": gap, "power": pw, "null_kept": nk, "null_share": share}


def e23_check(M):
    m = ct.measures(ct.bitsets(M), ks=(K,))[0][K]
    got = {"tumours": M.shape[0], **{s: m[s] for s in E23 if s != "tumours"}}
    return got == E23, got


# ---------------------------------------------------------------- data
def load():
    """the first sample of each patient ; the sample site is NOT read here."""
    import pandas as pd
    M, _, genes, _ = ct.load()
    cl = pd.read_csv(os.path.join(ct.DATA, "data_clinical_sample.txt"), sep="\t", comment="#",
                     usecols=["PATIENT_ID", "SAMPLE_ID", "CANCER_TYPE", "TUMOR_PURITY", "TMB_NONSYNONYMOUS"])
    cl = cl.drop_duplicates("PATIENT_ID", keep="first").reset_index(drop=True)
    assert len(cl) == M.shape[0]
    return M, cl, genes


def cohort(M, cl):
    """tumours other than glioma (a glioma has no metastatic sample) ; types with fewer than 20 tumours pooled."""
    keep = (cl["CANCER_TYPE"].fillna("unknown") != "Glioma").values
    c = cl[keep]
    t = c["CANCER_TYPE"].fillna("unknown")
    stratum = t.where(t.map(t.value_counts()) >= 20, "other").values
    meta = {"stratum": stratum, "panel": c["SAMPLE_ID"].str.endswith("IM5").values.astype(float),
            "tmb": c["TMB_NONSYNONYMOUS"].values.astype(float), "purity": c["TUMOR_PURITY"].values.astype(float)}
    return M[keep], meta, keep, c["SAMPLE_ID"].values


def read_site(sample_ids):
    """opened only after K3 and K5. 1 = metastasis, 0 = any other value."""
    import pandas as pd
    cl = pd.read_csv(os.path.join(ct.DATA, "data_clinical_sample.txt"), sep="\t", comment="#", usecols=["PATIENT_ID", "SAMPLE_ID", "SAMPLE_TYPE"])
    cl = cl.drop_duplicates("PATIENT_ID", keep="first")
    met = (cl["SAMPLE_TYPE"] == "Metastasis")
    if not k6(int(met.sum())):
        return None
    return met.set_axis(cl["SAMPLE_ID"]).reindex(sample_ids).values.astype(float)


# ---------------------------------------------------------------- self-test
def world(rng, n, sparse=True):
    """simulated tumours in four cancer types. sparse: forty genes in two groups, each group mutated in two of
    the types and seldom in the other two, so that some pairs of genes are found together in fewer than K
    tumours and some rare combinations are not minimal non-faces. dense: twelve frequent genes."""
    stratum = rng.integers(0, 4, n)
    if sparse:
        g = 40
        own = (np.arange(g) >= g // 2)[:, None] == (np.arange(4) >= 2)[None, :]
        freq = np.where(own, rng.uniform(0.035, 0.065, (g, 4)), 0.004)
        load_ = np.exp(rng.normal(0, 0.1, n))
    else:
        g = 12
        freq = rng.uniform(0.15, 0.35, (g, 4))
        load_ = np.ones(n)
    M = rng.random((n, g)) < np.clip(freq[:, stratum].T * load_[:, None], 0, 0.9)
    pur = rng.uniform(10, 90, n)
    pur[rng.random(n) < 0.05] = np.nan
    meta = {"stratum": np.array([f"type{s}" for s in stratum]), "panel": (rng.random(n) < 0.7).astype(float),
            "tmb": M.sum(1) * 2.0 + rng.exponential(2.0, n), "purity": pur}
    return M, meta


def outcome_of(rng, M, meta, or_a, or_r):
    """planted: the odds of a metastatic sample depend on cancer type and number of mutated genes, and are
    multiplied by or_a in the carriers of an avoided combination and by or_r in the carriers of a rare one."""
    a, r, _, _ = counts(M)
    eta = -0.5 + np.array([-0.4, 0.0, 0.3, 0.6])[codes(meta["stratum"])] + 0.08 * np.minimum(M.sum(1), 9) + np.log(or_r) * (r > 0) + np.log(or_a) * (a > 0)
    y = (rng.random(len(eta)) < 1 / (1 + np.exp(-eta))).astype(float)
    return lambda: y


def selftest() -> int:
    ok = []
    t0 = time.process_time()
    say("SELFTEST (simulated tumours only ; no real file is opened)")
    header()
    cohort_line(0)
    ok.append(k6(N_MET_PLAN) and not k6(0))                     # the second line must read FAIL
    # the definitions, on a table built by hand: genes 0,1,2 found two by two in 6 tumours each, the three together in 2 ;
    # genes 3,4 together in 2 tumours only, each time with gene 0
    T = np.zeros((40, 5), bool)
    for j, (x, y) in enumerate(((0, 1), (0, 2), (1, 2))):
        T[6 * j:6 * j + 6, [x, y]] = True
    T[18:20, :3] = True
    T[20:22, [0, 3, 4]] = True
    T[22:30, [0, 3]] = True
    T[30:38, [0, 4]] = True
    av, ra = combos(T)
    a, r, _, _ = counts(T)
    ok.append(av == [(0, 1, 2)] and sorted(ra) == [(0, 1, 2), (0, 3, 4)])
    ok.append(int(((a > 0) != (r > 0)).sum()) == 2 and a[18] == 1 and r[20] == 1 and a[20] == 0)
    say(f"  hand-built table: avoided {av}, rare {sorted(ra)}, discordant tumours {int(((a > 0) != (r > 0)).sum())} (expected 2) : {'agree' if all(ok) else 'DISAGREE'}")
    good, got = e23_check(T)
    ok.append(not good and got["pairs"] == 5 and got["avoided triples"] == 1)
    safeguard("K1", True, "(self-test of the line) the mutation table has the registered checksum")
    safeguard("K2", not good, f"(self-test of the line ; a mismatch is expected here) the complex of E23 is reproduced: {got}")
    # the logistic fit against a closed form: one binary factor, no penalty
    x = np.r_[np.ones(100), np.zeros(100)]
    yy = np.r_[np.ones(70), np.zeros(30), np.ones(40), np.zeros(60)]
    b, _ = logit_fit(np.c_[np.ones(200), x], yy, np.zeros(2))
    ok.append(abs(b[1] - np.log((70 / 30) / (40 / 60))) < 1e-6)
    say(f"  logistic fit against the closed form: log odds ratio {b[1]:.6f} ({np.log((70 / 30) / (40 / 60)):.6f})")
    # the gate is "A added to R", not "A against nothing": two correlated variables, the outcome made from one of them
    g = np.random.default_rng(SEED + 200)
    Rg = g.normal(size=4000)
    Ag = 0.8 * Rg + 0.6 * g.normal(size=4000)
    Ng = g.normal(size=(4000, 1))
    u = g.random(4000)
    f_r = gate_fit(Ng, Rg, Ag, (u < 1 / (1 + np.exp(-0.8 * Rg))).astype(float))
    f_a = gate_fit(Ng, Rg, Ag, (u < 1 / (1 + np.exp(-0.8 * Ag))).astype(float))
    ok.append(f_r["lr_A"] > 50 and f_r["lr"] < 0.2 * f_r["lr_A"] and f_a["lr"] > 50 and f_a["b"] > 0)
    say(f"  gate on two correlated variables: outcome made from R only: A alone {f_r['lr_A']:.1f}, A added to R {f_r['lr']:.2f} ; outcome made from A only: A added to R {f_a['lr']:.1f}")
    hi, lo, neg = {"lr": 5.0, "b": 1.0}, {"lr": 3.0, "b": 1.0}, {"lr": 5.0, "b": -1.0}
    ok.append(kept(hi, hi) and not kept(hi, neg) and not kept(lo, hi) and not kept(hi, lo)
              and verdict(hi, hi, 4.9) and not verdict(hi, hi, 5.0) and not verdict(hi, neg, 0.0) and not verdict(lo, hi, 0.0))
    say(f"  verdict rule on made-up fits (bar, same sign, above the null percentile ; a tie fails): {'agree' if ok[-1] else 'DISAGREE'}")

    def forbidden():
        raise AssertionError("the outcome was opened although a safeguard had failed")

    rng = np.random.default_rng(SEED)
    ST = 4.0                                                    # odds ratio planted in the self-test worlds
    M1, meta1 = world(rng, 20000)
    say(f"WORLD 1 (sparse table ; planted: odds of a metastatic sample x {ST} in the carriers of an avoided combination, x 1.2 in the carriers of a rare one ; power safeguard read at {ST}, self-test only)")
    res1 = run(M1, meta1, outcome_of(np.random.default_rng(SEED + 100), M1, meta1, ST, 1.2),      # own seed: see the pre-registration, section 6
                n_null=10, n_loops=200, n_power=100, odds=ST)
    ok.append(res1 is not None and res1["kept"] and res1["ctl"]["b"] > 0 and 1.5 < np.exp(res1["ctl"]["b"] * res1["gap"]) < ST * 2)
    ok.append(res1 is not None and res1["power"][1.0][1] <= 0.12 and res1["power"][1.0][0] <= 0.03)     # calibrated when nothing is planted
    ok.append(res1 is not None and res1["null_kept"] <= 4)
    say(f"WORLD 2 (the table of world 1 ; planted: odds x 2.0 in the carriers of a rare combination, nothing more in the carriers of an avoided one ; power safeguard read at {ST}, self-test only)")
    res2 = run(M1, meta1, outcome_of(np.random.default_rng(SEED + 101), M1, meta1, 1.0, 2.0), n_null=10, n_loops=200, n_power=100, odds=ST)
    ok.append(res2 is not None and not res2["kept"])
    say("WORLD 3 (dense table: every pair of genes is a face ; the floor must stop the run before the outcome is opened)")
    M3, meta3 = world(rng, 4000, sparse=False)
    res3 = run(M3, meta3, forbidden, n_null=5, n_loops=5, n_power=5)
    ok.append(res3 is None and OUT[-1] == "E31: UNINFORMATIVE" and "K3" in OUT[-2])
    say(f"WORLD 4 (the table of world 1 with the registered odds ratio {OR_REG}: the power safeguard must stop the run before the outcome is opened)")
    res4 = run(M1, meta1, forbidden, n_null=10, n_loops=5, n_power=100)
    ok.append(res4 is None and OUT[-1] == "E31: UNINFORMATIVE" and "K5" in OUT[-2])
    say("WORLD 5 (world 1 again, the sample site unreadable: the run must stop without a verdict)")
    res5 = run(M1, meta1, lambda: None, n_null=10, n_loops=5, n_power=100, odds=ST)
    ok.append(res5 is None and OUT[-1] == "E31: UNINFORMATIVE" and "K6" in OUT[-2])
    say(f"  CPU time of the self-test: {time.process_time() - t0:.0f} s")
    print("SELFTEST", "PASS" if all(ok) else "FAIL", ok)
    return 0 if all(ok) else 1


def main() -> int:
    header()
    try:
        digest = hashlib.sha256(open(os.path.join(ct.DATA, "data_mutations.txt"), "rb").read()).hexdigest()
        if not safeguard("K1", digest == ct.SHA, "the mutation table has the registered checksum"):
            stop("K1")
            return 0
        M, cl, genes = load()
        good, got = e23_check(M)
        if not safeguard("K2", good, f"the complex of E23 is reproduced: {got}"):
            stop("K2")
            return 0
        Mk, meta, keep, ids = cohort(M, cl)
        cohort_line(Mk.shape[0])
        run(Mk, meta, lambda: read_site(ids))
    finally:
        LOG.parent.mkdir(exist_ok=True)
        LOG.write_text("\n".join(OUT) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv else main())
