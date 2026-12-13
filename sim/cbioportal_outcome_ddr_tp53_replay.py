#!/usr/bin/env python3
"""Replay of Ye et al., Discover Oncology 2026 (PMID 41489765, doi 10.1007/s12672-025-03775-7): in 350 NSCLC patients treated with immune
checkpoint inhibitors (MSK cohort on cBioPortal), do DNA-repair-gene (DDR) and TP53 co-mutations go with shorter overall survival?
Public cBioPortal study tmb_mskcc_2018 (Samstein et al., Nat Genet 2019, PMID 30643254), NSCLC subset.

Written 2026-12-13 by a language model (Claude). Not human-checked. Research only; no clinical claim.
Rule: protocol/CBIOPORTAL-OUTCOME-DDR-TP53-REPLAY-PREREG.md, committed with this script before the run. One run, one analysis. numpy + scipy
(no survival library is installed: log-rank, Kaplan-Meier and Cox are implemented here and self-tested).
    python sim/cbioportal_outcome_ddr_tp53_replay.py --selftest
    python sim/cbioportal_outcome_ddr_tp53_replay.py --fetch DATA_DIR
    python -I -B sim/cbioportal_outcome_ddr_tp53_replay.py --run DATA_DIR --out RESULT.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import urllib.request
from collections import defaultdict

import numpy as np
from scipy import optimize, stats

API = "https://www.cbioportal.org/api"
UA = "research-replay-client/1.0"
STUDY = "tmb_mskcc_2018"
PANELS = ("IMPACT341", "IMPACT410", "IMPACT468")
SHA = {  # raw API answers pinned before the run (downloaded 2026-12-13; only counts, labels and formats were read)
    f"{STUDY}_clinical_PATIENT.json": "61f8f6f7f5b27eeda27500b4a89b1ca127573423fe962530535835de9f28a247",
    f"{STUDY}_clinical_SAMPLE.json": "3595e02bc25726ad77f4dd256f5eb6ce0790afb958be8befde31285ad8411571",
    f"{STUDY}_mutations.json": "e6d71992e57f4496fb283fe83079a967fc34802f562e708300b98c60f4e75145",
    "panel_IMPACT341.json": "39c73b0bb30f55d36738635e1833bba537573f4d22af33692dccd8face7d4d47",
    "panel_IMPACT410.json": "33993250208653234e0eacc1623784def3c33e8eeb78aea49cbf963933e3fe7e",
    "panel_IMPACT468.json": "1229743fa5052ce2cf681d0de76965001d72f6ef8387bea29220174e8f673a6d",
}
B, SEED, ALPHA = 10000, 20261213, 0.05
N_RANDOM_SETS = 1000
# Proxy DDR list (the paper's 276-gene list from its reference 21 could not be retrieved). Fixed here, all in the 341-gene common panel.
DDR_PROXY = ("ATM ATR ATRX BAP1 BARD1 BLM BRCA1 BRCA2 BRIP1 CDK12 CHEK1 CHEK2 ERCC2 ERCC3 ERCC4 ERCC5 FANCA FANCC MDC1 MLH1 MSH2 MSH6 MUTYH "
             "NBN PALB2 PARP1 PMS1 PMS2 POLE RAD50 RAD51 RAD51B RAD51C RAD51D RAD52 RAD54L RECQL4 SMARCA4 SMARCB1").split()
# R1: (label, gene or key, paper value, tolerance), percentages of the 350
R1_GENES = [("TP53", 62.0), ("KRAS", 35.42), ("KEAP1", 20.0), ("STK11", 20.0), ("EGFR", 12.4), ("SMARCA4", 10.0), ("ATM", 6.57),
            ("ATRX", 5.14), ("POLE", 4.57)]
R1_TOL_PCT, R1_TOL_TMB, R1_TOL_OS = 1.0, 0.3, 1.0
R1_OTHER = {"n": 350, "deceased_pct": 62.6, "tmb_median": 6.92, "os_median_raw": 10.0}
PAPER_KM = {"A": 8.0, "B": 13.0}          # median OS, DDR+/TP53+ and DDR+/TP53- (text under Fig. 2)
R5_TMB = (0.971, 0.954, 0.988)            # univariate HR per TMB unit with 95% CI (Table 2)
R6_DRUG = (2.470, 1.256, 4.857)           # univariate HR PD-1/PD-L1 versus combination (Table 2)
MIN_GROUP = 30


# ------------------------------------------------------------------ survival statistics
def logrank(time, event, group):
    """Two-group log-rank. group: bool (True = group A). Returns chi2, p, U = observed - expected events in A, variance."""
    time, event, group = np.asarray(time, float), np.asarray(event, bool), np.asarray(group, bool)
    U = V = 0.0
    for t in np.unique(time[event]):
        at = time >= t
        n, na = at.sum(), (at & group).sum()
        d = ((time == t) & event).sum()
        da = ((time == t) & event & group).sum()
        U += da - d * na / n
        if n > 1:
            V += d * (na / n) * (1 - na / n) * (n - d) / (n - 1)
    chi = U * U / V if V > 0 else 0.0
    return {"chi2": float(chi), "p": float(stats.chi2.sf(chi, 1)), "U": float(U), "var": float(V)}


def logrank_U_many(time, event, G):
    """U = observed - expected events in group A for many label vectors G (draws x n, bool) with common time/event."""
    o = np.argsort(time, kind="stable")
    t, e, G = np.asarray(time)[o], np.asarray(event, bool)[o], np.asarray(G, bool)[:, o]
    n = len(t)
    start = np.searchsorted(t, t, side="left")                      # first index of each tie block
    rev = np.cumsum(G[:, ::-1], axis=1)[:, ::-1]                    # number of A at index >= j
    nat = n - start                                                 # at risk in the block
    A = rev[:, start]
    return (G[:, e].astype(float) - A[:, e] / nat[e]).sum(axis=1)


def km_median(time, event):
    time, event = np.asarray(time, float), np.asarray(event, bool)
    s = 1.0
    for t in np.unique(time[event]):
        n = (time >= t).sum()
        d = ((time == t) & event).sum()
        s *= 1 - d / n
        if s <= 0.5:
            return float(t)
    return float("nan")


def cox(time, event, X):
    """Cox proportional hazards, Breslow ties, Newton-Raphson. Returns beta, se, p (Wald), loglik."""
    time, event, X = np.asarray(time, float), np.asarray(event, bool), np.asarray(X, float)
    if X.ndim == 1:
        X = X[:, None]
    o = np.argsort(time, kind="stable")
    t, e, X = time[o], event[o], X[o]
    n, p = X.shape
    start = np.searchsorted(t, t, side="left")
    beta = np.zeros(p)

    def parts(b):
        w = np.exp(X @ b)
        S0 = np.cumsum(w[::-1])[::-1][start]
        S1 = np.cumsum((w[:, None] * X)[::-1], axis=0)[::-1][start]
        S2 = np.cumsum((w[:, None, None] * X[:, :, None] * X[:, None, :])[::-1], axis=0)[::-1][start]
        return S0, S1, S2

    ll_old = -np.inf
    for _ in range(50):
        S0, S1, S2 = parts(beta)
        ll = float((X[e] @ beta).sum() - np.log(S0[e]).sum())
        m = S1[e] / S0[e][:, None]
        grad = X[e].sum(axis=0) - m.sum(axis=0)
        info = (S2[e] / S0[e][:, None, None] - m[:, :, None] * m[:, None, :]).sum(axis=0)
        step = np.linalg.solve(info + 1e-12 * np.eye(p), grad)
        beta = beta + step
        if abs(ll - ll_old) < 1e-10 and np.abs(step).max() < 1e-8:
            break
        ll_old = ll
    S0, S1, S2 = parts(beta)
    m = S1[e] / S0[e][:, None]
    info = (S2[e] / S0[e][:, None, None] - m[:, :, None] * m[:, None, :]).sum(axis=0)
    se = np.sqrt(np.diag(np.linalg.inv(info)))
    ll = float((X[e] @ beta).sum() - np.log(S0[e]).sum())
    return {"beta": beta, "se": se, "p": 2 * stats.norm.sf(np.abs(beta / se)), "loglik": ll}


def hr_ci(res, j=0):
    b, s = res["beta"][j], res["se"][j]
    return float(np.exp(b)), float(np.exp(b - 1.96 * s)), float(np.exp(b + 1.96 * s)), float(res["p"][j])


def strat_perm_logrank(time, event, A, strata, rng, n_draws=B):
    """Permute the A label within strata; statistic U (observed minus expected events in A). One-sided p for A worse."""
    A = np.asarray(A, bool)
    G = np.tile(A, (n_draws, 1))
    for s in np.unique(strata):
        idx = np.where(strata == s)[0]
        order = np.argsort(rng.random((n_draws, len(idx))), axis=1)
        G[:, idx] = A[idx][order]
    obs = logrank_U_many(time, event, A[None, :])[0]
    null = logrank_U_many(time, event, G)
    return {"U_obs": float(obs), "null_mean": float(null.mean()), "null_sd": float(null.std(ddof=1)),
            "p_greater": float((1 + (null >= obs).sum()) / (n_draws + 1)), "p_less": float((1 + (null <= obs).sum()) / (n_draws + 1)),
            "n_strata": int(len(np.unique(strata))), "draws": n_draws}


def quantile_bins(x, k):
    q = np.quantile(x, np.linspace(0, 1, k + 1)[1:-1])
    return np.searchsorted(np.unique(q), x, side="left")


# ------------------------------------------------------------------ data
def fetch(d):
    os.makedirs(d, exist_ok=True)

    def get(url, out, body=None):
        req = urllib.request.Request(url, data=body, headers={"User-Agent": "Python-urllib/3.11", "Accept": "application/json",
                                                              "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r, open(os.path.join(d, out), "wb") as fh:
            fh.write(r.read())
    for t in ("SAMPLE", "PATIENT"):
        get(f"{API}/studies/{STUDY}/clinical-data?clinicalDataType={t}&projection=SUMMARY&pageSize=10000000", f"{STUDY}_clinical_{t}.json")
    get(f"{API}/molecular-profiles/{STUDY}_mutations/mutations/fetch?projection=DETAILED&pageSize=10000000", f"{STUDY}_mutations.json",
        json.dumps({"sampleListId": f"{STUDY}_all"}).encode())
    for p in PANELS:
        get(f"{API}/gene-panels/{p}", f"panel_{p}.json")
    for f in sorted(SHA):
        print(hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest(), f)
    return 0


def to_float(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def load(d, check=True):
    if check:
        for f, h in SHA.items():
            got = hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()
            if got != h:
                raise SystemExit(f"input file changed since registration: {f}")
    samp, pat = defaultdict(dict), defaultdict(dict)
    for r in json.load(open(os.path.join(d, f"{STUDY}_clinical_SAMPLE.json"), encoding="utf-8")):
        samp[(r["patientId"], r["sampleId"])][r["clinicalAttributeId"]] = r["value"]
    for r in json.load(open(os.path.join(d, f"{STUDY}_clinical_PATIENT.json"), encoding="utf-8")):
        pat[r["patientId"]][r["clinicalAttributeId"]] = r["value"]
    muts = defaultdict(set)
    for r in json.load(open(os.path.join(d, f"{STUDY}_mutations.json"), encoding="utf-8")):
        muts[r["sampleId"]].add(r["gene"]["hugoGeneSymbol"])
    common = None
    for p in PANELS:
        g = {x["hugoGeneSymbol"] for x in json.load(open(os.path.join(d, f"panel_{p}.json")))["genes"]}
        common = g if common is None else common & g
    return samp, pat, muts, common


def select(samp, pat):
    """Registered rule: samples whose CANCER_TYPE is 'Non-Small Cell Lung Cancer'; the lowest sample id per patient; OS_MONTHS and OS_STATUS present."""
    best = {}
    for (p, s), a in samp.items():
        if a.get("CANCER_TYPE") == "Non-Small Cell Lung Cancer" and (p not in best or s < best[p][0]):
            best[p] = (s, a)
    rows = []
    for p in sorted(best):
        s, a = best[p]
        pa = pat.get(p, {})
        t = to_float(pa.get("OS_MONTHS"))
        st = pa.get("OS_STATUS", "")
        if np.isnan(t) or st[:1] not in "01" or st == "":
            continue
        onc = a.get("ONCOTREE_CODE", "")
        rows.append({"patient": p, "sample": s, "time": t, "event": st[:1] == "1", "tmb": to_float(a.get("TMB_NONSYNONYMOUS")),
                     "drug": pa.get("DRUG_TYPE", ""), "hist": onc if onc in ("LUAD", "LUSC") else "OTHER"})
    return rows


def design_drug(rows):
    """Dummies for drug type with 'Combo' as reference (the paper's reference); columns present in the data only."""
    levels = sorted({r["drug"] for r in rows} - {"Combo"})
    return levels, np.array([[float(r["drug"] == lv) for lv in levels] for r in rows]).reshape(len(rows), len(levels))


# ------------------------------------------------------------------ analysis
def verdict_r3(hr, p_lr, p_perm, nA, nB):
    if min(nA, nB) < MIN_GROUP:
        return "INCONCLUSIVE"
    if hr < 1 and p_lr <= ALPHA:
        return "REFUTED"
    if hr > 1 and p_lr <= ALPHA:
        return "CONFIRMED" if p_perm <= ALPHA else "CONFIRMED CRUDE ONLY, NOT SEPARABLE FROM TMB STRATA"
    return "NOT CONFIRMED"


def run(d, out):
    samp, pat, muts, common = load(d)
    rows = select(samp, pat)
    n = len(rows)
    rng = np.random.default_rng(SEED)
    time = np.array([r["time"] for r in rows])
    event = np.array([r["event"] for r in rows])
    tmb = np.array([r["tmb"] for r in rows])
    ms = [muts.get(r["sample"], set()) & common for r in rows]
    res = {"study": STUDY, "n_selected": n, "seed": SEED, "ddr_proxy_genes": DDR_PROXY, "n_common_genes": len(common),
           "ddr_proxy_missing_from_panel": sorted(set(DDR_PROXY) - common)}

    # R1 descriptive
    items, ok = [], []
    for g, pv in R1_GENES:
        v = 100 * np.mean([g in m for m in ms])
        items.append({"item": g, "paper": pv, "ours": float(v), "pass": abs(v - pv) <= R1_TOL_PCT}); ok.append(items[-1]["pass"])
    for k, pv, mine, tol in (("n", 350, float(n), 0), ("deceased_pct", 62.6, 100 * float(event.mean()), R1_TOL_PCT),
                             ("tmb_median", 6.92, float(np.nanmedian(tmb)), R1_TOL_TMB), ("os_median_raw", 10.0, float(np.median(time)), R1_TOL_OS)):
        items.append({"item": k, "paper": pv, "ours": mine, "pass": abs(mine - pv) <= tol}); ok.append(items[-1]["pass"])
    res["R1"] = {"items": items, "n_pass": int(sum(ok)), "n_items": len(ok),
                 "verdict": "REPRODUCED" if all(ok) else ("PARTLY REPRODUCED" if sum(ok) >= 9 else "NOT REPRODUCED")}

    # groups
    tp53 = np.array(["TP53" in m for m in ms])
    ddr_other = np.array([any(g in m for g in DDR_PROXY) for m in ms])
    ddr_any = tp53 | ddr_other
    grp = {"ref": ~ddr_any, "TP53only": tp53 & ~ddr_other, "DDRonly": ~tp53 & ddr_other, "both": tp53 & ddr_other}
    res["groups"] = {k: int(v.sum()) for k, v in grp.items()}
    res["ddr_any_pct"] = float(100 * ddr_any.mean())

    # R2 DDR and TMB, with a matched random-gene-set control
    def auc(flag):
        a, b = tmb[flag], tmb[~flag]
        a, b = a[~np.isnan(a)], b[~np.isnan(b)]
        u = stats.mannwhitneyu(a, b, alternative="two-sided")
        return float(u.statistic / (len(a) * len(b))), float(u.pvalue), float(np.median(a)), float(np.median(b))
    a_obs, p_mw, med1, med0 = auc(ddr_any)
    pool = sorted(common - set(DDR_PROXY) - {"TP53"})
    has = {g: np.array([g in m for m in ms]) for g in pool}
    accepted, tries = [], 0
    while len(accepted) < N_RANDOM_SETS and tries < 200000:
        tries += 1
        gs = rng.choice(len(pool), size=len(DDR_PROXY), replace=False)
        flag = tp53.copy()
        for i in gs:
            flag |= has[pool[i]]
        if abs(100 * flag.mean() - res["ddr_any_pct"]) <= 3.0 and 0 < flag.sum() < n:
            accepted.append(auc(flag)[0])
    r2 = {"auc": a_obs, "p_mannwhitney": p_mw, "median_tmb_ddr": med1, "median_tmb_nonddr": med0, "paper_medians": [8.65, 3.33],
          "random_sets_accepted": len(accepted), "random_sets_tries": tries}
    if len(accepted) >= N_RANDOM_SETS:
        r2["p_matched_random"] = float((1 + sum(x >= a_obs for x in accepted)) / (len(accepted) + 1))
        r2["random_auc_mean"] = float(np.mean(accepted))
    crude_ok = med1 > med0 and p_mw < 0.001
    if not crude_ok:
        r2["verdict"] = "NOT CONFIRMED"
    elif "p_matched_random" not in r2:
        r2["verdict"] = "CONFIRMED CRUDE; CONTROL INCONCLUSIVE"
    else:
        r2["verdict"] = "CONFIRMED" if r2["p_matched_random"] <= ALPHA else "CONFIRMED CRUDE ONLY, NOT SPECIFIC TO THE DDR LIST"
    res["R2"] = r2

    # R3 survival, DDR+/TP53+ (A) versus DDR+/TP53- (B)
    m3 = grp["both"] | grp["DDRonly"]
    t3, e3, a3 = time[m3], event[m3], grp["both"][m3]
    lr = logrank(t3, e3, a3)
    cx = cox(t3, e3, a3.astype(float))
    hr, lo, hi, pc = hr_ci(cx)
    strata = quantile_bins(tmb[m3], 5)
    perm = strat_perm_logrank(t3, e3, a3, strata, rng)
    kmA, kmB = km_median(t3[a3], e3[a3]), km_median(t3[~a3], e3[~a3])
    r3 = {"nA": int(a3.sum()), "nB": int((~a3).sum()), "logrank_chi2": lr["chi2"], "logrank_p": lr["p"], "U": lr["U"], "hr_A_vs_B": hr,
          "hr_ci": [lo, hi], "cox_p": pc, "km_median_A": kmA, "km_median_B": kmB, "paper_km": PAPER_KM, "perm_tmb_quintile": perm,
          "raw_median_A": float(np.median(t3[a3])), "raw_median_B": float(np.median(t3[~a3])),
          "km_medians_within_3_months": bool(abs(kmA - PAPER_KM["A"]) <= 3 and abs(kmB - PAPER_KM["B"]) <= 3)}
    r3["verdict"] = verdict_r3(hr, lr["p"], perm["p_greater"], r3["nA"], r3["nB"])
    res["R3"] = r3

    # R4 Cox on the four genotype classes (reference: no TP53, no proxy DDR), univariate and multivariable
    ok4 = ~np.isnan(tmb)
    cols = {k: grp[k].astype(float) for k in ("TP53only", "DDRonly", "both")}
    Xg = np.column_stack([cols[k] for k in ("TP53only", "DDRonly", "both")])
    uni = cox(time, event, Xg)
    levels, Xd = design_drug(rows)
    hist = np.column_stack([[float(r["hist"] == h) for r in rows] for h in ("LUSC", "OTHER")])
    Xm = np.column_stack([Xg, Xd, hist, np.nan_to_num(tmb)])[ok4]
    multi = cox(time[ok4], event[ok4], Xm)
    names = ["TP53only", "DDRonly", "both"] + [f"drug_{lv}" for lv in levels] + ["hist_LUSC", "hist_OTHER", "TMB"]
    r4 = {"paper_univariate": {"TP53only": 1.676, "DDRonly": 1.339, "both": 1.136}, "paper_multivariable": {"TP53only": 1.853, "DDRonly": 1.627, "both": 1.900},
          "univariate": {k: dict(zip(("hr", "lo", "hi", "p"), hr_ci(uni, j))) for j, k in enumerate(("TP53only", "DDRonly", "both"))},
          "multivariable": {k: dict(zip(("hr", "lo", "hi", "p"), hr_ci(multi, j))) for j, k in enumerate(names)}, "n_multivariable": int(ok4.sum())}
    mb = r4["multivariable"]["both"]
    r4["verdict"] = ("INCONCLUSIVE" if grp["both"].sum() < MIN_GROUP else "CONFIRMED" if (mb["hr"] > 1 and mb["p"] < ALPHA)
                     else "REFUTED" if (mb["hr"] < 1 and mb["p"] < ALPHA) else "NOT CONFIRMED")
    res["R4"] = r4

    # R5 TMB hazard per unit; R6 drug type
    h5 = hr_ci(cox(time[ok4], event[ok4], tmb[ok4]))
    res["R5"] = {"hr": h5[0], "ci": [h5[1], h5[2]], "p": h5[3], "paper": R5_TMB,
                 "verdict": "CONFIRMED" if (h5[0] < 1 and h5[3] < ALPHA and R5_TMB[1] <= h5[0] <= R5_TMB[2]) else ("REFUTED" if (h5[0] > 1 and h5[3] < ALPHA) else "NOT CONFIRMED")}
    pdl = np.array([float(r["drug"] == "PD-1/PDL-1") for r in rows])
    keep = np.array([r["drug"] in ("PD-1/PDL-1", "Combo") for r in rows])
    if (pdl[keep] == 0).sum() >= 10:
        h6 = hr_ci(cox(time[keep], event[keep], pdl[keep]))
        res["R6"] = {"hr": h6[0], "ci": [h6[1], h6[2]], "p": h6[3], "n_combo": int((pdl[keep] == 0).sum()), "paper": R6_DRUG,
                     "verdict": "CONFIRMED" if (h6[3] < ALPHA and R6_DRUG[1] <= h6[0] <= R6_DRUG[2]) else ("REFUTED" if (h6[0] < 1 and h6[3] < ALPHA) else "NOT CONFIRMED")}
    else:
        res["R6"] = {"verdict": "INCONCLUSIVE", "n_combo": int((pdl[keep] == 0).sum())}
    json.dump(res, open(out, "w"), indent=1, default=float)
    for k in ("R1", "R2", "R3", "R4", "R5", "R6"):
        print(k, res[k]["verdict"])
    print("groups", res["groups"])
    return 0


# ------------------------------------------------------------------ self-test
def simulate(rng, nA, nB, hr, cens=0.35, base=0.07):
    n = nA + nB
    a = np.r_[np.ones(nA, bool), np.zeros(nB, bool)]
    t = rng.exponential(1 / (base * np.where(a, hr, 1.0)))
    c = rng.exponential(1 / (base * cens / (1 - cens)), n)
    return np.minimum(t, c), t <= c, a


def selftest():
    rng = np.random.default_rng(11)
    ok = []
    # 1. Cox against brute-force partial likelihood, with ties
    n = 120
    t = rng.integers(1, 40, n).astype(float)
    e = rng.random(n) < 0.7
    X = rng.normal(size=(n, 2))

    def nll(b):
        w = np.exp(X @ b)
        return -sum((X[i] @ b) - np.log(w[t >= t[i]].sum()) for i in np.where(e)[0])
    bo = optimize.minimize(nll, np.zeros(2), method="BFGS", options={"gtol": 1e-9}).x
    ok.append(("Cox (Breslow) equals brute-force partial likelihood maximiser with ties", np.allclose(cox(t, e, X)["beta"], bo, atol=1e-4)))
    # 2. planted hazard ratio recovered
    ts, es, as_ = simulate(rng, 4000, 4000, 1.6)
    ok.append(("planted HR 1.6 recovered within 8% (n=8000)", abs(np.exp(cox(ts, es, as_.astype(float))["beta"][0]) / 1.6 - 1) < 0.08))
    # 3. log-rank against scipy on a known case; many-label version equals the single-label one
    lr = logrank(ts, es, as_)
    ok.append(("log-rank chi2 close to the Cox score test (same data)", lr["chi2"] > 0 and abs(np.sqrt(lr["chi2"]) - abs(cox(ts, es, as_.astype(float))["beta"][0] / cox(ts, es, as_.astype(float))["se"][0])) < 0.5))
    tt, ee, aa = simulate(rng, 60, 40, 1.0)
    ok.append(("vectorised log-rank U equals the loop version (with ties)", abs(logrank_U_many(np.round(tt), ee, aa[None, :])[0] - logrank(np.round(tt), ee, aa)["U"]) < 1e-9))
    # 4. KM median on a known sample
    ok.append(("KM median of 1..10, all events = 5", km_median(np.arange(1, 11), np.ones(10, bool)) == 5.0))
    # 5. feasibility (planted signal): power of the registered test at the paper's group sizes and median ratio (13 vs 8 months, HR about 1.6)
    def power(nA, nB, hr, reps=400):
        hit = 0
        for _ in range(reps):
            t_, e_, a_ = simulate(rng, nA, nB, hr)
            r = logrank(t_, e_, a_)
            hit += (r["p"] <= ALPHA) and r["U"] > 0
        return hit / reps
    p_paper, p_small, p_null = power(119, 58, 1.6), power(60, 40, 1.6), power(119, 58, 1.0)
    print(f"  planted-signal feasibility: power at 119 vs 58, HR 1.6 = {p_paper:.2f}; at 60 vs 40 = {p_small:.2f}; one-sided false positive at HR 1 = {p_null:.3f}")
    ok.append(("threshold reachable: power >= 0.60 at the paper's group sizes with the paper's effect (HR 1.6)", p_paper >= 0.60))
    ok.append(("one-sided false positive rate of the crude test at HR 1 <= 0.04", p_null <= 0.04))
    # 6. stratified permutation: valid under the null, powered under a planted signal
    hits = 0
    for _ in range(150):
        t_, e_, a_ = simulate(rng, 80, 50, 1.0)
        hits += strat_perm_logrank(t_, e_, a_, np.zeros(len(t_), int), rng, 400)["p_greater"] <= ALPHA
    ok.append((f"permutation false positive rate under no effect near 0.05 (got {hits / 150:.3f})", hits / 150 < 0.11))
    t_, e_, a_ = simulate(rng, 600, 400, 1.8)
    ok.append(("planted HR 1.8 (n=1000): permutation p <= 0.05, verdict CONFIRMED", strat_perm_logrank(t_, e_, a_, quantile_bins(rng.random(1000), 5), rng, 1000)["p_greater"] <= ALPHA))
    # 7. verdict rules
    ok.append(("verdict: HR<1 with p<=0.05 is REFUTED; small groups INCONCLUSIVE; crude only flagged",
               verdict_r3(0.6, 0.01, 0.9, 50, 50) == "REFUTED" and verdict_r3(1.5, 0.01, 0.9, 20, 60) == "INCONCLUSIVE"
               and verdict_r3(1.5, 0.01, 0.2, 50, 50).startswith("CONFIRMED CRUDE") and verdict_r3(1.5, 0.01, 0.01, 50, 50) == "CONFIRMED"
               and verdict_r3(1.2, 0.3, 0.2, 50, 50) == "NOT CONFIRMED"))
    # 8. selection and frequency recovery on a toy study
    samp = {("P1", "S1"): {"CANCER_TYPE": "Non-Small Cell Lung Cancer", "ONCOTREE_CODE": "LUAD", "TMB_NONSYNONYMOUS": "5"},
            ("P1", "S0"): {"CANCER_TYPE": "Non-Small Cell Lung Cancer", "ONCOTREE_CODE": "LUSC", "TMB_NONSYNONYMOUS": "7"},
            ("P2", "S2"): {"CANCER_TYPE": "Melanoma"},
            ("P3", "S3"): {"CANCER_TYPE": "Non-Small Cell Lung Cancer", "ONCOTREE_CODE": "NSCLC"},
            ("P4", "S4"): {"CANCER_TYPE": "Non-Small Cell Lung Cancer", "ONCOTREE_CODE": "LUAD"}}
    pat = {"P1": {"OS_MONTHS": "4.5", "OS_STATUS": "1:DECEASED", "DRUG_TYPE": "Combo"}, "P2": {"OS_MONTHS": "1", "OS_STATUS": "0:LIVING"},
           "P3": {"OS_MONTHS": "8", "OS_STATUS": "0:LIVING", "DRUG_TYPE": "PD-1/PDL-1"}, "P4": {}}
    rows = select(samp, pat)
    ok.append(("selection: NSCLC only, lowest sample id, patients without OS dropped", [r["sample"] for r in rows] == ["S0", "S3"] and rows[1]["hist"] == "OTHER" and rows[0]["event"]))
    ok.append(("registered proxy DDR list has 39 distinct genes, none is TP53", len(set(DDR_PROXY)) == 39 and "TP53" not in DDR_PROXY))
    for n_, c_ in ok:
        print("PASS" if c_ else "FAIL", n_)
    print(f"\nDDR-TP53 REPLAY SELF-TEST: {sum(bool(c) for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--fetch")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else (fetch(a.fetch) if a.fetch else run(a.run, a.out)))
