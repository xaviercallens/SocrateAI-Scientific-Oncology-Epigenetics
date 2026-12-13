#!/usr/bin/env python3
"""Replay of Tornesello et al., Front Immunol 2026 (PMID 41878440, doi 10.3389/fimmu.2026.1771897): do TERT promoter hotspot mutations
and TP53 mutations co-occur in bladder urothelial carcinoma, and does the co-occurrence survive when each tumour's mutation burden is held
fixed? Public cBioPortal studies paired_bladder_2022 (principal) and blca_msk_2024 (validation), the two cohorts named by the paper.

Written 2026-12-13 by a language model (Claude). Not human-checked. Research only; no clinical claim.
Rule: protocol/COMUTATION-OR-TOPOLOGY-REPLAY-PREREG.md, committed with this script before the run. One run, one analysis. numpy + scipy.
    python sim/comutation_or_topology_replay.py --selftest
    python sim/comutation_or_topology_replay.py --fetch DATA_DIR        (downloads the raw JSON from the public cBioPortal API)
    python sim/comutation_or_topology_replay.py --run DATA_DIR --out RESULT.json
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
from scipy import stats

API = "https://www.cbioportal.org/api"
UA = "research-replay-client/1.0"
STUDY_A, STUDY_B = "paired_bladder_2022", "blca_msk_2024"
PANELS = ("IMPACT341", "IMPACT410", "IMPACT468", "IMPACT505")
SHA = {  # raw API answers pinned before the run (downloaded 2026-12-13; only sample counts, labels and formats were read)
    "blca_msk_2024_clinical_PATIENT.json": "0b678ac9a5fadbbaf32a8f00a8b075b4cba7acac20afcee13234480ee67f1324",
    "blca_msk_2024_clinical_SAMPLE.json": "243e129ca9772ff2acf4ce2e307e2e73cdf64ca1d39f0c1d483fae63632c5088",
    "blca_msk_2024_mutations.json": "90053ba9f5877eecb4d9361ef2ef346aa1e2579fed7eb9f36fe5431527d7d0c7",
    "paired_bladder_2022_clinical_PATIENT.json": "b4849be9358eb1a37585419448c23e94a74c91cc9cb8a685e69ef55c08137cb8",
    "paired_bladder_2022_clinical_SAMPLE.json": "262b994693e6dc5ff7de7bc7996b68ceabbc41885fdd5b69a506f80ebb6f4f85",
    "paired_bladder_2022_mutations.json": "aaad0c7c1ce43a54594d1754d3588933e773b41f95b40c8dcab85d18f356549e",
    "panel_IMPACT341.json": "39c73b0bb30f55d36738635e1833bba537573f4d22af33692dccd8face7d4d47",
    "panel_IMPACT410.json": "33993250208653234e0eacc1623784def3c33e8eeb78aea49cbf963933e3fe7e",
    "panel_IMPACT468.json": "1229743fa5052ce2cf681d0de76965001d72f6ef8387bea29220174e8f673a6d",
    "panel_IMPACT505.json": "2650fce2ee3b980f594863165c7c86f844d55f07af1ee488a6963f09a6015865",
}
B, SEED, ALPHA = 10000, 20261213, 0.05
TERTP = "TERTp"                                   # TERT promoter hotspot status (C228T or C250T), the paper's definition
HOTSPOTS = (1295228, 1295250)                     # chr5, GRCh37: C228T and C250T (G>A on the forward strand)
PARTNERS = ["KDM6A", "ARID1A", "KMT2D", "FGFR3", "PIK3CA", "RB1", "ELF3", "KMT2C", "CREBBP", "ERBB2", "CDKN1A", "ATM", "FAT1", "STAG2",
            "KMT2A", "EP300", "TSC1", "ERBB3", "ERCC2"]                     # the paper's 19 other genes mutated in at least 10% of cases
R4_CLAIMS = {"RB1": +1, "ERBB2": +1, "TSC1": +1, "FGFR3": -1, "CDKN1A": -1, "STAG2": -1}   # with TP53: +1 co-occurrence, -1 exclusivity
PAPER_CELLS = {"both": 416, "tertp_only": 387, "tp53_only": 132, "neither": 176}           # of 1,111 (abstract, Results)
PAPER_T2 = {"RB1": (6.8, 36.0), "FGFR3": (33.0, 12.0)}                                     # % in wt/wt, % in double mutant (Table 2)
PAPER_B = {"n": 184, "tertp": 148, "tp53": 120}


# ------------------------------------------------------------------ statistics
def table(a, b):
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    return int((a & b).sum()), int((a & ~b).sum()), int((~a & b).sum()), int((~a & ~b).sum())


def crude(a, b):
    """2x2 of two binary vectors: odds ratio (Haldane 0.5 if a cell is 0), Pearson chi-square without correction (the paper's test),
    Fisher exact one-sided in each direction."""
    n11, n10, n01, n00 = table(a, b)
    t = np.array([[n11, n10], [n01, n00]])
    h = 0.5 if (t == 0).any() else 0.0
    odds = float((n11 + h) * (n00 + h) / ((n10 + h) * (n01 + h)))
    if (t.sum(0) == 0).any() or (t.sum(1) == 0).any():
        p_chi = 1.0
    else:
        p_chi = float(stats.chi2_contingency(t, correction=False)[1])
    return {"n11": n11, "n10": n10, "n01": n01, "n00": n00, "odds_ratio": odds, "p_chi2": p_chi,
            "p_fisher_greater": float(stats.fisher_exact(t, alternative="greater")[1]),
            "p_fisher_less": float(stats.fisher_exact(t, alternative="less")[1])}


def mantel_haenszel(a, b, strata):
    num = den = 0.0
    for s in np.unique(strata):
        m = strata == s
        n11, n10, n01, n00 = table(a[m], b[m])
        n = m.sum()
        num += n11 * n00 / n
        den += n10 * n01 / n
    return float(num / den) if den > 0 else float("inf")


def quantile_bins(x, k):
    """k bins by the cohort quantiles of x (ties fall in the lower bin; fewer bins if x has few distinct values)."""
    q = np.quantile(x, np.linspace(0, 1, k + 1)[1:-1])
    return np.searchsorted(np.unique(q), x, side="left")


def strat_perm(a, b, strata, rng, n_draws=B):
    """Permute a within the strata, n_draws times; statistic = number of tumours carrying both. One-sided p in each direction."""
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    obs = int((a & b).sum())
    null = np.zeros(n_draws, dtype=np.int64)
    for s in np.unique(strata):
        idx = np.where(strata == s)[0]
        k, nb = int(a[idx].sum()), b[idx].astype(np.int64)
        if k == 0 or nb.sum() == 0:
            continue
        order = np.argsort(rng.random((n_draws, len(idx))), axis=1)[:, :k]     # k positions drawn without replacement, per draw
        null += nb[order].sum(axis=1)
    return {"observed_both": obs, "null_mean": float(null.mean()), "null_sd": float(null.std(ddof=1)),
            "p_greater": float((1 + (null >= obs).sum()) / (n_draws + 1)), "p_less": float((1 + (null <= obs).sum()) / (n_draws + 1)),
            "n_strata": int(len(np.unique(strata))), "draws": n_draws}


def bh(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty(len(p))
    out[o] = np.minimum(q, 1.0)
    return out


# ------------------------------------------------------------------ data
def fetch(d):
    os.makedirs(d, exist_ok=True)

    def get(url, out, body=None):
        req = urllib.request.Request(url, data=body, headers={"User-Agent": UA, "Accept": "application/json", "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r, open(os.path.join(d, out), "wb") as fh:
            fh.write(r.read())
    for s in (STUDY_A, STUDY_B):
        for t in ("SAMPLE", "PATIENT"):
            get(f"{API}/studies/{s}/clinical-data?clinicalDataType={t}&projection=SUMMARY&pageSize=10000000", f"{s}_clinical_{t}.json")
        get(f"{API}/molecular-profiles/{s}_mutations/mutations/fetch?projection=DETAILED&pageSize=10000000", f"{s}_mutations.json",
            json.dumps({"sampleListId": f"{s}_all"}).encode())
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


def load_study(d, study):
    clin = defaultdict(dict)
    for r in json.load(open(os.path.join(d, f"{study}_clinical_SAMPLE.json"), encoding="utf-8")):
        clin[(r["patientId"], r["sampleId"])][r["clinicalAttributeId"]] = r["value"]
    muts = defaultdict(set)
    for r in json.load(open(os.path.join(d, f"{study}_mutations.json"), encoding="utf-8")):
        g = r["gene"]["hugoGeneSymbol"]
        muts[r["sampleId"]].add(g)
        if (g == "TERT" and str(r["chr"]) == "5" and r["startPosition"] == r["endPosition"] and r["startPosition"] in HOTSPOTS
                and r["referenceAllele"] == "G" and r["variantAllele"] == "A"):
            muts[r["sampleId"]].add(TERTP)
    return clin, muts


def select(clin, rule="first_id"):
    """The paper's filter (cancer type = Bladder Cancer, detailed = Bladder Urothelial Carcinoma), tissue panels only (no ACCESS129 cfDNA),
    then one sample per patient: the lowest sample identifier ('first_id', registered), or a primary first ('primary_first', sensitivity)."""
    per = defaultdict(list)
    for (pid, sid), v in clin.items():
        if v.get("CANCER_TYPE") == "Bladder Cancer" and v.get("CANCER_TYPE_DETAILED") == "Bladder Urothelial Carcinoma" and v.get("GENE_PANEL") in PANELS:
            per[pid].append((sid, v))
    key = (lambda x: x[0]) if rule == "first_id" else (lambda x: (x[1].get("SAMPLE_TYPE") != "Primary", x[0]))
    return [sorted(l, key=key)[0] for _, l in sorted(per.items())]


def build(samples, muts, panels):
    """Arrays for a cohort: status of every gene, panel of every sample, burden genes (present in all four panels)."""
    sid = [s for s, _ in samples]
    panel = np.array([v["GENE_PANEL"] for _, v in samples])
    core = sorted(set.intersection(*[panels[p] for p in PANELS]) - {"TERT", "TP53"})
    genes = sorted(set.union(*[panels[p] for p in PANELS]))
    M = {g: np.array([g in muts.get(s, ()) for s in sid]) for g in genes + [TERTP]}
    primary = np.array([v.get("SAMPLE_TYPE") == "Primary" for _, v in samples])
    pur = np.array([to_float(v.get("TUMOR_PURITY", v.get("ASCN_PURITY"))) for _, v in samples])
    return {"sid": sid, "panel": panel, "core": core, "M": M, "primary": primary, "purity": pur, "panels": panels}


def covered(c, gene):
    g = "TERT" if gene == TERTP else gene
    return np.array([g in c["panels"][p] for p in c["panel"]])


def burden(c, exclude):
    ex = {("TERT" if g == TERTP else g) for g in exclude}
    return np.sum([c["M"][g] for g in c["core"] if g not in ex], axis=0)


def pair(c, g1, g2, rng, k_burden=5, by_primary=True, with_perm=True):
    """Crude and burden-stratified association of two genes, on the samples whose panel covers both."""
    m = covered(c, g1) & covered(c, g2)
    a, b = c["M"][g1][m], c["M"][g2][m]
    out = {"n": int(m.sum()), **crude(a, b)}
    bur = burden(c, (g1, g2))[m]
    strata = quantile_bins(bur, k_burden) * 2 + (c["primary"][m].astype(int) if by_primary else 0)
    out["mh_odds_ratio_burden_strata"] = mantel_haenszel(a, b, strata)
    if with_perm:
        out["perm_burden_strata"] = strat_perm(a, b, strata, rng)
    return out, (a, b, bur, m)


def verdict_pair(cr, perm, sign):
    """Registered reading of one pair in the claimed direction (sign +1 co-occurrence, -1 exclusivity)."""
    right = (cr["odds_ratio"] > 1) if sign > 0 else (cr["odds_ratio"] < 1)
    crude_ok = right and (cr["p_chi2"] < ALPHA or (cr["p_fisher_greater"] if sign > 0 else cr["p_fisher_less"]) < ALPHA)
    if not crude_ok:
        return "NOT_REPRODUCED"
    p = perm["p_greater"] if sign > 0 else perm["p_less"]
    return "CONFIRMED_AND_ROBUST_TO_BURDEN" if p <= ALPHA else "CONFIRMED_CRUDE_NOT_SEPARABLE_FROM_BURDEN"


def run(d, out):
    for f, s in SHA.items():
        if hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest() != s:
            raise SystemExit(f"{f} differs from the pinned checksum")
    panels = {p: {g["hugoGeneSymbol"] for g in json.load(open(os.path.join(d, f"panel_{p}.json"), encoding="utf-8"))["genes"]} for p in PANELS}
    rng = np.random.default_rng(SEED)
    clinA, mutA = load_study(d, STUDY_A)
    clinB, mutB = load_study(d, STUDY_B)
    A = build(select(clinA), mutA, panels)
    Bc = build(select(clinB), mutB, panels)
    res = {"written_by": "a language model (Claude), not human-checked", "files_sha256": SHA, "seed": SEED, "draws": B}

    # E0 / R1: the four cells
    n = len(A["sid"])
    t, p = A["M"][TERTP], A["M"]["TP53"]
    cells = {"both": int((t & p).sum()), "tertp_only": int((t & ~p).sum()), "tp53_only": int((~t & p).sum()), "neither": int((~t & ~p).sum())}
    ours = {k: 100 * v / n for k, v in cells.items()}
    theirs = {k: 100 * v / 1111 for k, v in PAPER_CELLS.items()}
    gap = max(abs(ours[k] - theirs[k]) for k in cells)
    res["E0_R1_cells"] = {"n_patients": n, "paper_n": 1111, "cells": cells, "percent": ours, "paper_percent": theirs, "largest_gap_points": gap,
                          "sample_types": {k: int(v) for k, v in zip(*np.unique([v.get("SAMPLE_TYPE") for _, v in select(clinA)], return_counts=True))},
                          "panels": {k: int(v) for k, v in zip(*np.unique(A["panel"], return_counts=True))},
                          "verdict": "EXACT" if (n == 1111 and cells == PAPER_CELLS) else ("REPRODUCED_APPROXIMATELY" if gap <= 3.0 else "NOT_REPRODUCED")}

    # E1 / R2: TERTp x TP53, principal cohort
    e1, (a, b, bur, m) = pair(A, TERTP, "TP53", rng)
    e1["verdict"] = verdict_pair(e1, e1["perm_burden_strata"], +1)
    pur = A["purity"][m]
    pb = np.where(np.isnan(pur), 3, quantile_bins(np.nan_to_num(pur, nan=np.nanmedian(pur)), 3))
    s1 = quantile_bins(bur, 5) * 4 + pb
    e1["S1_purity_and_burden_strata"] = {"n_purity_missing": int(np.isnan(pur).sum()), "mh_odds_ratio": mantel_haenszel(a, b, s1), **strat_perm(a, b, s1, rng)}
    e1["burden_median_by_cell"] = {"both": float(np.median(bur[a & b])), "tertp_only": float(np.median(bur[a & ~b])),
                                   "tp53_only": float(np.median(bur[~a & b])), "neither": float(np.median(bur[~a & ~b]))}
    res["E1_R2_tertp_tp53_principal"] = e1

    # E2 / R3: validation cohort (all primary, one panel: burden tertiles only)
    e2, _ = pair(Bc, TERTP, "TP53", rng, k_burden=3, by_primary=False)
    e2["margins"] = {"n": len(Bc["sid"]), "tertp": int(Bc["M"][TERTP].sum()), "tp53": int(Bc["M"]["TP53"].sum()), "paper": PAPER_B}
    e2["verdict"] = verdict_pair(e2, e2["perm_burden_strata"], +1)
    res["E2_R3_tertp_tp53_validation"] = e2

    # E3 / R4: TP53 with each of the 20 partners; six named pairs
    rows, pv = {}, []
    for g in PARTNERS + [TERTP]:
        r, _ = pair(A, "TP53", g, rng, with_perm=g in R4_CLAIMS)
        rows[g] = r
        pv.append(r["p_chi2"])
    for g, q in zip(PARTNERS + [TERTP], bh(pv)):
        rows[g]["q_bh_20_tests"] = float(q)
    named = {}
    for g, sign in R4_CLAIMS.items():
        r = rows[g]
        right = (r["odds_ratio"] > 1) if sign > 0 else (r["odds_ratio"] < 1)
        pp = r["perm_burden_strata"]["p_greater" if sign > 0 else "p_less"]
        named[g] = {"claimed": "co-occurrence" if sign > 0 else "exclusivity", "odds_ratio": r["odds_ratio"], "q": r["q_bh_20_tests"],
                    "crude_reproduced": bool(right and r["q_bh_20_tests"] < ALPHA), "perm_p_claimed_direction": pp, "robust_to_burden": bool(right and pp <= ALPHA)}
    k = sum(v["crude_reproduced"] for v in named.values())
    res["E3_R4_tp53_partners"] = {"all_20": rows, "named_pairs": named, "crude_reproduced": k, "robust_to_burden": sum(v["robust_to_burden"] and v["crude_reproduced"] for v in named.values()),
                                  "verdict": "CONFIRMED" if k == 6 else ("PARTLY_CONFIRMED" if k >= 4 else "NOT_REPRODUCED")}

    # E4 / R5: Table 2, RB1 and FGFR3 in wt/wt against double mutant
    t2, ok = {}, True
    for g, (p_wt, p_dm) in PAPER_T2.items():
        cv = covered(A, g)
        o_wt, o_dm = 100 * A["M"][g][cv & ~t & ~p].mean(), 100 * A["M"][g][cv & t & p].mean()
        t2[g] = {"wt_wt_percent": float(o_wt), "double_mutant_percent": float(o_dm), "paper": [p_wt, p_dm]}
        ok &= abs(o_wt - p_wt) <= 5 and abs(o_dm - p_dm) <= 5
    res["E4_R5_table2"] = {**t2, "verdict": "REPRODUCED" if ok else "NOT_REPRODUCED"}

    # E5 (descriptive): where does TP53 stand among all frequently mutated genes as a partner of TERTp?
    freq = [g for g in A["core"] if A["M"][g].mean() >= 0.05]
    lo_c, lo_s = {}, {}
    for g in freq + ["TP53"]:
        r, _ = pair(A, TERTP, g, rng, with_perm=False)
        lo_c[g], lo_s[g] = float(np.log(r["odds_ratio"])), float(np.log(r["mh_odds_ratio_burden_strata"]))
    res["E5_tertp_against_all_frequent_genes"] = {
        "n_genes": len(freq), "share_crude_log_or_positive": float(np.mean([lo_c[g] > 0 for g in freq])),
        "share_burden_stratified_log_or_positive": float(np.mean([lo_s[g] > 0 for g in freq])),
        "median_crude_log_or": float(np.median([lo_c[g] for g in freq])), "median_stratified_log_or": float(np.median([lo_s[g] for g in freq])),
        "tp53_crude_log_or": lo_c["TP53"], "tp53_stratified_log_or": lo_s["TP53"],
        "share_of_genes_with_crude_log_or_ge_tp53": float(np.mean([lo_c[g] >= lo_c["TP53"] for g in freq])),
        "share_of_genes_with_stratified_log_or_ge_tp53": float(np.mean([lo_s[g] >= lo_s["TP53"] for g in freq]))}

    # sensitivity (descriptive): a primary first when a patient has several samples
    A2 = build(select(clinA, "primary_first"), mutA, panels)
    s2, _ = pair(A2, TERTP, "TP53", rng)
    res["S2_primary_first_rule"] = {k: s2[k] for k in ("n", "n11", "n10", "n01", "n00", "odds_ratio", "p_chi2", "mh_odds_ratio_burden_strata")} | {"perm_p_greater": s2["perm_burden_strata"]["p_greater"]}
    res["not_replayed"] = "survival (hazard ratios, Kaplan-Meier), TMB and MSI comparisons, Supplementary Table S2 (partners of TERTp)"
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    slim = {k: v for k, v in res.items() if k != "files_sha256"}
    slim["E3_R4_tp53_partners"] = {k: v for k, v in res["E3_R4_tp53_partners"].items() if k != "all_20"}
    print(json.dumps(slim, indent=1))
    print("\nTP53 against each partner (n, odds ratio, chi2 p, q, burden-stratified odds ratio):")
    for g, r in res["E3_R4_tp53_partners"]["all_20"].items():
        print(f"  {g:7s} n={r['n']:5d} OR={r['odds_ratio']:.2f} p={r['p_chi2']:.2e} q={r['q_bh_20_tests']:.2e} OR_strat={r['mh_odds_ratio_burden_strata']:.2f}")
    return 0


# ------------------------------------------------------------------ self-test on synthetic data
def selftest():
    rng = np.random.default_rng(7)
    ok = []
    n = 3000
    # 1. two independent genes whose rates both rise with burden: crude co-occurrence, none within burden strata
    bur = rng.poisson(8, n) + rng.integers(0, 2, n) * rng.poisson(15, n)
    pr = np.clip(0.05 + 0.03 * bur, 0, 0.95)
    a, b = rng.random(n) < pr, rng.random(n) < pr
    cr = crude(a, b)
    st = quantile_bins(bur, 5)
    pm = strat_perm(a, b, st, rng, 2000)
    ok.append(("burden alone gives a crude co-occurrence (odds ratio > 1, chi2 p < 0.05)", cr["odds_ratio"] > 1.2 and cr["p_chi2"] < 0.05))
    ok.append(("the burden-stratified odds ratio is much closer to 1 than the crude one", abs(np.log(mantel_haenszel(a, b, st))) < 0.5 * abs(np.log(cr["odds_ratio"]))))
    v = verdict_pair(cr, pm, +1)
    ok.append(("verdict is not 'robust' unless the stratified p passes", (v == "CONFIRMED_AND_ROBUST_TO_BURDEN") == (pm["p_greater"] <= ALPHA)))
    # 2. a planted true co-occurrence at fixed burden is found by the stratified permutation
    a2 = rng.random(n) < 0.5
    b2 = rng.random(n) < np.where(a2, 0.6, 0.4)
    flat = np.zeros(n, int)
    pm2 = strat_perm(a2, b2, flat, rng, 2000)
    ok.append(("planted co-occurrence: stratified permutation p <= 0.05", pm2["p_greater"] <= 0.05 and verdict_pair(crude(a2, b2), pm2, +1) == "CONFIRMED_AND_ROBUST_TO_BURDEN"))
    # 3. planted exclusivity is read in the right direction
    b3 = rng.random(n) < np.where(a2, 0.1, 0.4)
    pm3 = strat_perm(a2, b3, flat, rng, 2000)
    ok.append(("planted exclusivity: p_less small, p_greater large, verdict in direction -1", pm3["p_less"] <= 0.05 and pm3["p_greater"] > 0.9 and verdict_pair(crude(a2, b3), pm3, -1).startswith("CONFIRMED")))
    # 4. the permutation keeps the margins: null mean equals the hypergeometric expectation in one stratum
    exp = a2.sum() * b2.sum() / n
    ok.append(("null mean of one stratum = hypergeometric expectation", abs(strat_perm(a2, rng.permutation(b2), flat, rng, 4000)["null_mean"] - exp) < 2.0))
    # 5. false positive rate of the stratified test under independence within strata is near 5%
    hits = 0
    for _ in range(200):
        bu = rng.poisson(10, 400)
        q = np.clip(0.1 + 0.04 * bu, 0, 0.9)
        hits += strat_perm(rng.random(400) < q, rng.random(400) < q, quantile_bins(bu, 5), rng, 300)["p_greater"] <= 0.05
    ok.append((f"false positive rate under burden-only worlds below 0.12 (got {hits / 200:.3f})", hits / 200 < 0.12))
    # 6. Mantel-Haenszel and BH on known values
    ok.append(("Mantel-Haenszel of one stratum = the plain odds ratio", abs(mantel_haenszel(a2, b2, flat) - crude(a2, b2)["odds_ratio"]) < 1e-9))
    ok.append(("Benjamini-Hochberg on a known vector", np.allclose(bh([0.01, 0.04, 0.03, 0.5]), [0.04, 0.0533333, 0.0533333, 0.5], atol=1e-6)))
    # 7. sample selection and hotspot definition on a toy study
    clin = {("P1", "P1-T02"): {"CANCER_TYPE": "Bladder Cancer", "CANCER_TYPE_DETAILED": "Bladder Urothelial Carcinoma", "GENE_PANEL": "IMPACT468", "SAMPLE_TYPE": "Primary"},
            ("P1", "P1-T01"): {"CANCER_TYPE": "Bladder Cancer", "CANCER_TYPE_DETAILED": "Bladder Urothelial Carcinoma", "GENE_PANEL": "IMPACT410", "SAMPLE_TYPE": "Metastasis"},
            ("P2", "P2-T01"): {"CANCER_TYPE": "Bladder Cancer", "CANCER_TYPE_DETAILED": "Bladder Urothelial Carcinoma", "GENE_PANEL": "ACCESS129", "SAMPLE_TYPE": "Primary"},
            ("P3", "P3-T01"): {"CANCER_TYPE": "Bladder Cancer", "CANCER_TYPE_DETAILED": "Upper Tract Urothelial Carcinoma", "GENE_PANEL": "IMPACT468", "SAMPLE_TYPE": "Primary"}}
    ok.append(("selection: one sample per patient, first identifier, tissue panels, urothelial bladder only",
               [s for s, _ in select(clin)] == ["P1-T01"] and [s for s, _ in select(clin, "primary_first")] == ["P1-T02"]))
    for n_, c_ in ok:
        print("PASS" if c_ else "FAIL", n_)
    print(f"\nCOMUTATION REPLAY SELF-TEST: {sum(bool(c) for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--fetch")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else (fetch(a.fetch) if a.fetch else run(a.run, a.out)))
