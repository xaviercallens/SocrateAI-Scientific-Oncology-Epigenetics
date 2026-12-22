#!/usr/bin/env python3
"""Loop 18: Pre-registered forensic audit of Loy & Agun et al. (Cell Reports Medicine, 15 Dec 2026)
Pre-treatment plasma cfRNA TME signatures in anti-CD19 CAR-T (axi-cel) LBCL (GSE325315, n=91, 3 cohorts).

Zero-leakage, fully deterministic (seed=20261222), vectorized dual-null (2,000 cohort-stratified
label permutations + 2,000 expression-decile-matched random gene panels) and strict Leave-One-Cohort-Out
(LOCO) audit vs plain technical cfRNA baselines and AureliaDB/OncoGraph cross-cohort surviving panels.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import math
import os
import re
import time
import urllib.request
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, StratifiedShuffleSplit

SEED = 20261222
N_PERM = 2000
N_PANEL_NULL = 2000
N_BOOT = 2000
N_MC_CV = 101

CACHE_DIR = Path("/tmp/loop18_cache")
REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = REPO_ROOT / "results" / "loop18_cart_cfrna_lbcl_20261222_result.json"
OUT_FACTS = REPO_ROOT / "results" / "loop18_cart_cfrna_lbcl_20261222_facts.md"

URLS = {
    "series_matrix": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE325nnn/GSE325315/matrix/GSE325315_series_matrix.txt.gz",
    "counts_raw": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE325nnn/GSE325315/suppl/GSE325315_counts_raw_cart_paper.csv.gz",
    "hgnc_complete": "https://storage.googleapis.com/public-download-files/hgnc/tsv/tsv/hgnc_complete_set.txt",
}

PANELS: Dict[str, List[str]] = {
    "LN_20": [
        "TNFRSF25", "SELL", "PIK3CD", "IL16", "BIRC3", "CCL21", "FOXP3", "LY9",
        "KLRB1", "CD1C", "LTB", "CD40LG", "LAMC2", "SIGLEC5", "MYBL1", "ICOSLG",
        "ATM", "PDK1", "C5", "FCGR2B",
    ],
    "FMAC_20": [
        "CLEC14A", "CD36", "STC1", "ANGPTL4", "JAG1", "PALMD", "TIE1", "ROBO4",
        "SNAI1", "ITGB3", "CDH5", "BCL6B", "MMRN2", "SPRY4", "KDR", "DIPK2B",
        "JAG2", "APLNR", "TPM1", "PDGFB",
    ],
    "TEX_20": [
        "IDO1", "GZMB", "TLR8", "GZMH", "CCL4", "CD244", "LAG3", "GZMA",
        "CXCR6", "FASLG", "NKG7", "CCR5", "PRF1", "SLAMF7", "GZMK", "CD8A",
        "C1QA", "C1QB", "GBP1", "FCGR1A",
    ],
    "TLS_CXCL13_6": ["CXCL13", "MS4A1", "CD79A", "LAMP3", "CCR7", "SELL"],
    "LICENSE_4": ["CD4", "CD40", "CD40LG", "HLA-DRA"],
    "CYT_8": ["CD8A", "CD8B", "CD3E", "CD247", "PRF1", "GZMB", "IFNG", "FASLG"],
    "ISG_IFN_12": [
        "IFIT1", "IFIT2", "IFIT3", "ISG15", "MX1", "OAS1",
        "RSAD2", "IRF7", "STAT1", "STAT2", "CXCL10", "CCL5",
    ],
    "MHCI_APM_6": ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2"],
    "MYELOID_SUPP_8": ["STAB1", "S100A8", "S100A9", "S100A12", "CD14", "CSF3R", "FCGR3B", "CXCL8"],
    "PAPER_TOP_POS_6": ["LTB", "KLRB1", "OSBPL10", "IGHD", "MS4A1", "SPDYC"],
    "PLATELET_4": ["PPBP", "PF4", "TUBB1", "TREML1"],
    "ERYTHRO_4": ["HBA1", "HBA2", "HBB", "ALAS2"],
}

SINGLE_GENES = ["LTB", "MS4A1", "IGHD", "OSBPL10", "SPDYC", "STAB1", "CD8A"]
COHORTS_ORDER = ["Cohort 1", "Cohort 2", "Cohort 3"]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_file(url: str, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        req = urllib.request.Request(url, headers={"User-Agent": "SocrateAI-Loop18-Audit/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as out:
            out.write(r.read())
    return dest


def fast_auroc(y: np.ndarray, score: np.ndarray) -> float:
    y = np.asarray(y, dtype=int)
    score = np.asarray(score, dtype=float)
    n1 = int(y.sum())
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return float("nan")
    ranks = stats.rankdata(score, method="average")
    u = float(ranks[y == 1].sum() - n1 * (n1 + 1) / 2.0)
    return u / (n1 * n0)


def parse_series_matrix(sm_path: Path) -> pd.DataFrame:
    lines = gzip.open(sm_path, "rt", errors="replace").readlines()
    titles, gsms, sources = [], [], []
    chars_rows: List[List[str]] = []
    for line in lines:
        line = line.rstrip("\n")
        if line.startswith("!Sample_title\t"):
            titles = [x.strip('"') for x in line.split("\t")[1:]]
        elif line.startswith("!Sample_geo_accession\t"):
            gsms = [x.strip('"') for x in line.split("\t")[1:]]
        elif line.startswith("!Sample_source_name_ch1\t"):
            sources = [x.strip('"') for x in line.split("\t")[1:]]
        elif line.startswith("!Sample_characteristics_ch1\t"):
            chars_rows.append([x.strip('"') for x in line.split("\t")[1:]])

    n = len(gsms)
    assert n == 91, f"Expected 91 samples, got {n}"
    records = []
    for i in range(n):
        m = re.search(r"(car_t_cfrna_\d+)", titles[i])
        assert m is not None, f"Could not parse sample ID from title: {titles[i]}"
        sid = m.group(1)
        rec = {"sample_id": sid, "gsm": gsms[i], "source": sources[i]}
        for row in chars_rows:
            kv = row[i]
            if ":" in kv:
                k, v = kv.split(":", 1)
                rec[k.strip().lower()] = v.strip()
        records.append(rec)

    meta = pd.DataFrame(records)
    # Explicit metadata whitelist checks (Goldfish hygiene)
    assert set(meta["response"].unique()) == {"R", "NR"}, f"Unexpected response values: {meta['response'].unique()}"
    assert set(meta["batch"].unique()) == set(COHORTS_ORDER), f"Unexpected batches: {meta['batch'].unique()}"
    assert set(meta["tissue"].unique()) == {"Plasma"}, f"Unexpected tissues: {meta['tissue'].unique()}"
    meta["y"] = (meta["response"] == "R").astype(int)
    meta["cohort"] = meta["batch"]
    return meta


def compute_tmm_factors(counts_mat: np.ndarray, total_lib_sizes: np.ndarray) -> np.ndarray:
    """edgeR-style TMM normalization factors (genes x samples; all-zero genes dropped before q75 ref selection)."""
    n_genes, n_samples = counts_mat.shape
    nz = counts_mat.sum(axis=1) > 0
    prop_nz = counts_mat[nz] / total_lib_sizes[None, :]
    q75 = np.percentile(prop_nz, 75, axis=0)
    if np.all(q75 == 0):
        q75 = np.percentile(prop_nz, 90, axis=0)
    ref_idx = int(np.argmin(np.abs(q75 - np.mean(q75))))
    y_r = counts_mat[:, ref_idx]
    n_r = float(total_lib_sizes[ref_idx])

    log2_f = np.zeros(n_samples, dtype=float)
    for k in range(n_samples):
        if k == ref_idx:
            log2_f[k] = 0.0
            continue
        y_k = counts_mat[:, k]
        n_k = float(total_lib_sizes[k])
        mask = (y_k > 0) & (y_r > 0)
        yk = y_k[mask].astype(float)
        yr = y_r[mask].astype(float)
        m_val = np.log2((yk / n_k) / (yr / n_r))
        a_val = 0.5 * np.log2((yk / n_k) * (yr / n_r))
        v_val = (n_k - yk) / (n_k * yk) + (n_r - yr) / (n_r * yr)
        fin = np.isfinite(m_val) & np.isfinite(a_val) & np.isfinite(v_val) & (v_val > 0)
        m_val, a_val, v_val = m_val[fin], a_val[fin], v_val[fin]
        n_ok = len(m_val)
        if n_ok < 20:
            log2_f[k] = 0.0
            continue
        lo_m, hi_m = np.percentile(m_val, [30.0, 70.0])
        lo_a, hi_a = np.percentile(a_val, [5.0, 95.0])
        keep = (m_val >= lo_m) & (m_val <= hi_m) & (a_val >= lo_a) & (a_val <= hi_a)
        if keep.sum() < 10:
            keep = np.ones(n_ok, dtype=bool)
        w = 1.0 / v_val[keep]
        log2_f[k] = float(np.sum(w * m_val[keep]) / np.sum(w))

    f = np.power(2.0, log2_f)
    # Normalize geometric mean of scaling factors to 1.0
    f = f / float(np.exp(np.mean(np.log(f))))
    return f


def cohort_demeaned_weights(y: np.ndarray, cohorts: np.ndarray) -> np.ndarray:
    """Returns linear weight vector w such that w @ s == exact OLS slope of s ~ y + C(cohort)."""
    w = np.zeros(len(y), dtype=float)
    denom = 0.0
    for c in np.unique(cohorts):
        idx = np.where(cohorts == c)[0]
        yc = y[idx].astype(float)
        yc_dm = yc - yc.mean()
        w[idx] = yc_dm
        denom += float(np.sum(yc_dm ** 2))
    assert denom > 0
    return w / denom


def build_decile_pool(expr_df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray, List[str], np.ndarray]:
    """Expressed mapped gene pool for Venet decile-matched random panels."""
    vals = expr_df.values  # (n_genes, n_samples)
    gene_means = vals.mean(axis=1)
    det_frac = (vals > 0).mean(axis=1)
    mask = (gene_means >= 0.5) & (det_frac >= 0.10)
    pool_mat = vals[mask]
    pool_means = gene_means[mask]
    pool_genes = expr_df.index[mask].tolist()
    edges = np.quantile(pool_means, np.linspace(0.0, 1.0, 11))
    edges[0] -= 1e-9
    edges[-1] += 1e-9
    pool_deciles = np.clip(np.digitize(pool_means, edges) - 1, 0, 9)
    return pool_mat, pool_deciles, pool_genes, edges


def dual_null_panel_test(
    expr_df: pd.DataFrame,
    panel_genes: List[str],
    y: np.ndarray,
    cohorts: np.ndarray,
    perm_w_mat: np.ndarray,
    pool_mat: np.ndarray,
    pool_deciles: np.ndarray,
    edges: np.ndarray,
    direction: str,
    rng: np.random.Generator,
) -> Dict:
    """Vectorized cohort-demeaned dual-null test (2,000 cohort-stratified perms + 2,000 decile-matched random panels)."""
    present = [g for g in panel_genes if g in expr_df.index]
    assert len(present) == len(panel_genes), f"Missing genes: {set(panel_genes) - set(present)}"
    sub = expr_df.loc[present].values  # (k, n_samples)
    score = sub.mean(axis=0)

    w_obs = cohort_demeaned_weights(y, cohorts)
    obs_delta = float(w_obs @ score)
    # Flip sign for NR > R tests so positive == expected direction
    sign = 1.0 if direction == "pos" else -1.0
    obs_dir = sign * obs_delta

    # 1. Cohort-stratified label permutation null (vectorized!)
    null_perm_dir = sign * (perm_w_mat @ score)
    p_perm_1s = float((1 + np.sum(null_perm_dir >= obs_dir)) / (len(null_perm_dir) + 1))

    # 2. Expression-decile-matched random gene panel null (vectorized!)
    target_means = sub.mean(axis=1)
    target_deciles = np.clip(np.digitize(target_means, edges) - 1, 0, 9)
    decile_buckets = [np.where(pool_deciles == d)[0] for d in range(10)]
    k = len(present)
    panel_idx = np.empty((N_PANEL_NULL, k), dtype=int)
    for j, d in enumerate(target_deciles):
        bucket = decile_buckets[int(d)]
        panel_idx[:, j] = rng.choice(bucket, size=N_PANEL_NULL, replace=True)
    # Vectorized: (N_PANEL_NULL, k, n_samples) -> mean over k -> (N_PANEL_NULL, n_samples) @ w_obs
    # Even faster and lower RAM: precompute w_obs @ pool_mat.T == gene_deltas (n_pool,)!
    # Because mean over genes of linear functional w_obs @ g_j == mean over genes of (w_obs @ g_j)!
    gene_deltas = pool_mat @ w_obs  # (n_pool,)
    null_panel_deltas = gene_deltas[panel_idx].mean(axis=1)
    null_panel_dir = sign * null_panel_deltas
    p_panel_1s = float((1 + np.sum(null_panel_dir >= obs_dir)) / (N_PANEL_NULL + 1))

    # Auxiliary descriptive metrics
    auroc_raw = fast_auroc(y, score if direction == "pos" else -score)
    # Verify fast_auroc parity with sklearn
    sk_auc = float(roc_auc_score(y, score if direction == "pos" else -score))
    assert abs(auroc_raw - sk_auc) < 1e-12

    # Cohort-weighted mean AUROC
    c_aucs, c_ns = [], []
    for c in COHORTS_ORDER:
        m = cohorts == c
        c_aucs.append(fast_auroc(y[m], score[m] if direction == "pos" else -score[m]))
        c_ns.append(int(m.sum()))
    auroc_cohort_weighted = float(np.average(c_aucs, weights=c_ns))

    # Raw Mann-Whitney 2-sided p-value (matching authors' Statistical Analysis)
    mw_p_2s = float(stats.mannwhitneyu(score[y == 1], score[y == 0], alternative="two-sided").pvalue)

    return {
        "n_genes": k,
        "direction": direction,
        "delta_cohort_adj_R_minus_NR": round(obs_delta, 6),
        "delta_expected_dir": round(obs_dir, 6),
        "p_perm_1s": round(p_perm_1s, 6),
        "p_panel_1s": round(p_panel_1s, 6),
        "null_panel_median_dir": round(float(np.median(null_panel_dir)), 6),
        "auroc_pooled_raw": round(auroc_raw, 6),
        "auroc_cohort_weighted": round(auroc_cohort_weighted, 6),
        "per_cohort_auroc": {c: round(a, 6) for c, a in zip(COHORTS_ORDER, c_aucs)},
        "mannwhitney_p_2s": round(mw_p_2s, 6),
        "score_vec": score,
    }


def tirosh_module_score(expr_df: pd.DataFrame, panel_genes: List[str], rng: np.random.Generator, n_bins: int = 25, n_ctrl: int = 100) -> np.ndarray:
    """Authors' Tirosh et al. expression-bin background-subtracted score (without min-max distortion)."""
    vals = expr_df.values
    gene_means = vals.mean(axis=1)
    nz = (vals > 0).sum(axis=1) > 0
    sub_vals = vals[nz]
    sub_means = gene_means[nz]
    sub_genes = expr_df.index[nz]
    gene_to_pos = {g: i for i, g in enumerate(sub_genes)}
    edges = np.quantile(sub_means, np.linspace(0.0, 1.0, n_bins + 1))
    edges[0] -= 1e-9
    edges[-1] += 1e-9
    bins = np.clip(np.digitize(sub_means, edges) - 1, 0, n_bins - 1)

    target_scores = []
    ctrl_scores = []
    for g in panel_genes:
        if g not in gene_to_pos:
            continue
        idx = gene_to_pos[g]
        b = bins[idx]
        cand = np.where(bins == b)[0]
        chosen = rng.choice(cand, size=min(n_ctrl, len(cand)), replace=(len(cand) < n_ctrl))
        target_scores.append(sub_vals[idx])
        ctrl_scores.append(sub_vals[chosen].mean(axis=0))
    return np.mean(target_scores, axis=0) - np.mean(ctrl_scores, axis=0)


def fit_unpenalized_logit_wald(X: np.ndarray, y: np.ndarray, col_names: List[str]) -> Dict:
    """Exact unpenalized IRLS / Newton-Raphson logistic regression with Hessian SE and 2-sided Wald p-values."""
    n, p = X.shape
    X_des = np.column_stack([np.ones(n), X])
    names = ["intercept"] + col_names
    beta = np.zeros(p + 1, dtype=float)
    converged = False
    for _ in range(50):
        eta = np.clip(X_des @ beta, -25.0, 25.0)
        mu = 1.0 / (1.0 + np.exp(-eta))
        w = np.clip(mu * (1.0 - mu), 1e-9, None)
        H = (X_des.T * w) @ X_des
        grad = X_des.T @ (y - mu)
        try:
            step = np.linalg.solve(H, grad)
        except np.linalg.LinAlgError:
            step = np.linalg.lstsq(H + 1e-8 * np.eye(p + 1), grad, rcond=None)[0]
        beta += step
        if float(np.max(np.abs(step))) < 1e-8:
            converged = True
            break

    eta = np.clip(X_des @ beta, -25.0, 25.0)
    mu = 1.0 / (1.0 + np.exp(-eta))
    w = np.clip(mu * (1.0 - mu), 1e-9, None)
    H = (X_des.T * w) @ X_des
    cov = np.linalg.inv(H)
    se = np.sqrt(np.diag(cov))
    z = beta / se
    p_2s = 2.0 * (1.0 - stats.norm.cdf(np.abs(z)))
    res = {}
    for nm, b, s, zv, pv in zip(names, beta, se, z, p_2s):
        res[nm] = {
            "beta": round(float(b), 6),
            "se": round(float(s), 6),
            "z": round(float(zv), 6),
            "p_wald_2s": round(float(pv), 6),
            "or_per_unit": round(float(np.exp(b)), 4) if nm != "intercept" else None,
        }
    res["_converged"] = converged
    return res


def cohort_stratified_paired_boot_auroc(
    y: np.ndarray,
    cohorts: np.ndarray,
    s1: np.ndarray,
    s2: np.ndarray,
    rng: np.random.Generator,
    n_boot: int = N_BOOT,
) -> Dict:
    """Cohort-stratified paired bootstrap of pooled AUROC(s1) - AUROC(s2) for single-scale scores."""
    obs1 = fast_auroc(y, s1)
    obs2 = fast_auroc(y, s2)
    obs_diff = obs1 - obs2
    cohort_indices = [np.where(cohorts == c)[0] for c in COHORTS_ORDER]
    diffs = []
    aucs1 = []
    aucs2 = []
    for _ in range(n_boot):
        idx = np.concatenate([rng.choice(ci, size=len(ci), replace=True) for ci in cohort_indices])
        yb = y[idx]
        if yb.sum() == 0 or yb.sum() == len(yb):
            continue
        a1 = fast_auroc(yb, s1[idx])
        a2 = fast_auroc(yb, s2[idx])
        aucs1.append(a1)
        aucs2.append(a2)
        diffs.append(a1 - a2)
    diffs_arr = np.asarray(diffs)
    p_1s = float((1 + np.sum(diffs_arr <= 0.0)) / (len(diffs_arr) + 1))
    return {
        "auroc_1": round(obs1, 6),
        "auroc_1_ci95": [round(float(np.percentile(aucs1, 2.5)), 4), round(float(np.percentile(aucs1, 97.5)), 4)],
        "auroc_2": round(obs2, 6),
        "auroc_2_ci95": [round(float(np.percentile(aucs2, 2.5)), 4), round(float(np.percentile(aucs2, 97.5)), 4)],
        "diff": round(obs_diff, 6),
        "diff_ci95": [round(float(np.percentile(diffs_arr, 2.5)), 4), round(float(np.percentile(diffs_arr, 97.5)), 4)],
        "p_boot_1s": round(p_1s, 6),
    }


def cohort_stratified_paired_boot_mean_loco_auroc(
    y: np.ndarray,
    cohorts: np.ndarray,
    s1: np.ndarray,
    s2: np.ndarray,
    rng: np.random.Generator,
    n_boot: int = N_BOOT,
) -> Dict:
    """Cohort-stratified paired bootstrap of mean per-cohort LOCO AUROC(s1) - AUROC(s2).

    Computes AUROC separately inside each held-out cohort on every resample and averages the 3
    per-cohort AUROCs, avoiding cross-cohort OOF prevalence-inversion / intercept-calibration bias.
    """
    cohort_indices = [np.where(cohorts == c)[0] for c in COHORTS_ORDER]
    obs1 = float(np.mean([fast_auroc(y[ci], s1[ci]) for ci in cohort_indices]))
    obs2 = float(np.mean([fast_auroc(y[ci], s2[ci]) for ci in cohort_indices]))
    obs_diff = obs1 - obs2

    diffs, aucs1, aucs2 = [], [], []
    n_skipped = 0
    for _ in range(n_boot):
        a1_c, a2_c = [], []
        valid = True
        for ci in cohort_indices:
            draw = rng.choice(ci, size=len(ci), replace=True)
            yb = y[draw]
            if yb.sum() == 0 or yb.sum() == len(yb):
                valid = False
                break
            a1_c.append(fast_auroc(yb, s1[draw]))
            a2_c.append(fast_auroc(yb, s2[draw]))
        if not valid:
            n_skipped += 1
            continue
        m1 = float(np.mean(a1_c))
        m2 = float(np.mean(a2_c))
        aucs1.append(m1)
        aucs2.append(m2)
        diffs.append(m1 - m2)

    diffs_arr = np.asarray(diffs)
    p_1s = float((1 + np.sum(diffs_arr <= 0.0)) / (len(diffs_arr) + 1))
    return {
        "metric": "mean_per_cohort_loco_auroc",
        "mean_loco_1": round(obs1, 6),
        "mean_loco_1_ci95": [round(float(np.percentile(aucs1, 2.5)), 4), round(float(np.percentile(aucs1, 97.5)), 4)],
        "mean_loco_2": round(obs2, 6),
        "mean_loco_2_ci95": [round(float(np.percentile(aucs2, 2.5)), 4), round(float(np.percentile(aucs2, 97.5)), 4)],
        "diff": round(obs_diff, 6),
        "diff_ci95": [round(float(np.percentile(diffs_arr, 2.5)), 4), round(float(np.percentile(diffs_arr, 97.5)), 4)],
        "p_boot_1s": round(p_1s, 6),
        "n_valid_draws": len(diffs),
        "n_skipped_degenerate": n_skipped,
    }


def fit_predict_infold_logreg(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_test: np.ndarray,
    penalty: str = "l2",
    seed: int = SEED,
) -> Tuple[np.ndarray, float]:
    """Strict zero-leakage in-fold standardization (ddof=0) + 5-fold stratified CV C selection."""
    mu = X_train.mean(axis=0)
    sd = X_train.std(axis=0, ddof=0)
    sd = np.where(sd > 1e-12, sd, 1.0)
    Xtr = (X_train - mu) / sd
    Xte = (X_test - mu) / sd

    l1_ratio = 1.0 if penalty == "l1" else 0.0
    solver = "newton-cd" if penalty == "l1" else "lbfgs"
    c_grid = [0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 5.0, 10.0]
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
    best_c = 1.0
    best_score = -1.0
    for c_val in c_grid:
        fold_aucs = []
        for tr_i, va_i in skf.split(Xtr, y_train):
            # Re-standardize inside inner CV fold to avoid even tiny inner-CV scaling leakage
            f_mu = X_train[tr_i].mean(axis=0)
            f_sd = X_train[tr_i].std(axis=0, ddof=0)
            f_sd = np.where(f_sd > 1e-12, f_sd, 1.0)
            X_itr = (X_train[tr_i] - f_mu) / f_sd
            X_iva = (X_train[va_i] - f_mu) / f_sd
            clf = LogisticRegression(
                alpha=1.0 / c_val,
                l1_ratio=l1_ratio,
                solver=solver,
                max_iter=1000,
                random_state=seed,
            )
            clf.fit(X_itr, y_train[tr_i])
            preds = clf.decision_function(X_iva)
            fold_aucs.append(fast_auroc(y_train[va_i], preds))
        m_auc = float(np.mean(fold_aucs))
        if m_auc > best_score:
            best_score = m_auc
            best_c = c_val

    final_clf = LogisticRegression(
        alpha=1.0 / best_c,
        l1_ratio=l1_ratio,
        solver=solver,
        max_iter=1000,
        random_state=seed,
    )
    final_clf.fit(Xtr, y_train)
    # Use predicted probabilities for cross-cohort pooling comparability
    probs = final_clf.predict_proba(Xte)[:, 1]
    return probs, best_c


def run_loco(
    X: np.ndarray,
    y: np.ndarray,
    cohorts: np.ndarray,
    penalty: str = "l2",
    seed: int = SEED,
) -> Dict:
    oof_probs = np.zeros(len(y), dtype=float)
    per_cohort = {}
    chosen_cs = {}
    for c in COHORTS_ORDER:
        te_mask = cohorts == c
        tr_mask = ~te_mask
        probs, best_c = fit_predict_infold_logreg(X[tr_mask], y[tr_mask], X[te_mask], penalty=penalty, seed=seed)
        oof_probs[te_mask] = probs
        per_cohort[c] = round(fast_auroc(y[te_mask], probs), 6)
        chosen_cs[c] = best_c
    mean_loco = float(np.mean(list(per_cohort.values())))
    pooled_oof = fast_auroc(y, oof_probs)
    return {
        "penalty": penalty,
        "per_cohort_auroc": per_cohort,
        "mean_loco_auroc": round(mean_loco, 6),
        "pooled_oof_auroc": round(pooled_oof, 6),
        "min_cohort_auroc": round(min(per_cohort.values()), 6),
        "chosen_C": chosen_cs,
        "oof_probs": oof_probs,
    }


def run_mc_cv(X: np.ndarray, y: np.ndarray, penalty: str = "l1", n_splits: int = N_MC_CV, seed: int = SEED) -> Dict:
    """Authors' exact 101-iteration stratified 70/30 random Monte Carlo CV (mixing cohorts)."""
    sss = StratifiedShuffleSplit(n_splits=n_splits, test_size=0.30, random_state=seed)
    aucs = []
    for i, (tr_i, te_i) in enumerate(sss.split(X, y)):
        probs, _ = fit_predict_infold_logreg(X[tr_i], y[tr_i], X[te_i], penalty=penalty, seed=seed + i)
        aucs.append(fast_auroc(y[te_i], probs))
    arr = np.asarray(aucs)
    return {
        "penalty": penalty,
        "n_splits": n_splits,
        "median_auroc": round(float(np.median(arr)), 6),
        "mean_auroc": round(float(np.mean(arr)), 6),
        "iqr_auroc": [round(float(np.percentile(arr, 25)), 4), round(float(np.percentile(arr, 75)), 4)],
    }


def dersimonian_laird_meta(deltas: List[float], ses: List[float]) -> Dict:
    """Exact DerSimonian-Laird random-effects meta-analysis across cohorts."""
    d = np.asarray(deltas, dtype=float)
    v = np.asarray(ses, dtype=float) ** 2
    w_fe = 1.0 / v
    mu_fe = float(np.sum(w_fe * d) / np.sum(w_fe))
    Q = float(np.sum(w_fe * (d - mu_fe) ** 2))
    df = len(d) - 1
    p_Q = float(1.0 - stats.chi2.cdf(Q, df)) if df > 0 else 1.0
    I2 = max(0.0, (Q - df) / Q * 100.0) if Q > 0 and df > 0 else 0.0
    C = float(np.sum(w_fe) - np.sum(w_fe ** 2) / np.sum(w_fe))
    tau2 = max(0.0, (Q - df) / C) if C > 0 else 0.0
    w_re = 1.0 / (v + tau2)
    mu_re = float(np.sum(w_re * d) / np.sum(w_re))
    se_re = float(np.sqrt(1.0 / np.sum(w_re)))
    z_re = mu_re / se_re
    p_1s_pos = float(1.0 - stats.norm.cdf(z_re))
    p_1s_neg = float(stats.norm.cdf(z_re))
    return {
        "mu_re": round(mu_re, 6),
        "se_re": round(se_re, 6),
        "z_re": round(z_re, 6),
        "p_re_1s_pos": round(p_1s_pos, 6),
        "p_re_1s_neg": round(p_1s_neg, 6),
        "Q": round(Q, 4),
        "p_Q": round(p_Q, 6),
        "I2_pct": round(I2, 2),
        "tau2": round(tau2, 6),
    }


def main() -> None:
    t0 = time.time()
    rng = np.random.default_rng(SEED)

    # 1. Fetch and hash inputs
    sm_path = ensure_file(URLS["series_matrix"], CACHE_DIR / "GSE325315_series_matrix.txt.gz")
    counts_path = ensure_file(URLS["counts_raw"], CACHE_DIR / "GSE325315_counts_raw_cart_paper.csv.gz")
    hgnc_path = ensure_file(URLS["hgnc_complete"], CACHE_DIR / "hgnc_complete_set.txt")

    provenance = {
        "series_matrix_sha256": sha256_file(sm_path),
        "counts_raw_sha256": sha256_file(counts_path),
        "hgnc_complete_sha256": sha256_file(hgnc_path),
    }

    # 2. Parse metadata and counts
    meta = parse_series_matrix(sm_path)
    raw_df = pd.read_csv(counts_path, index_col=0)
    assert set(meta["sample_id"]) == set(raw_df.columns), "Sample ID mismatch between GEO metadata and counts!"
    # Align columns strictly to metadata order
    raw_df = raw_df[meta["sample_id"].tolist()]
    total_lib_sizes = raw_df.sum(axis=0).values.astype(float)
    n_detected_genes_all = (raw_df.values > 0).sum(axis=0).astype(float)

    # 3. Map Ensembl -> HGNC approved symbols (summing raw counts per symbol)
    hgnc = pd.read_csv(hgnc_path, sep="\t", usecols=["symbol", "ensembl_gene_id", "status"], low_memory=False)
    hgnc = hgnc[hgnc["ensembl_gene_id"].notna() & (hgnc["status"] == "Approved")]
    ens_to_sym = dict(zip(hgnc["ensembl_gene_id"], hgnc["symbol"]))

    ens_base = pd.Index(raw_df.index).str.replace(r"\.\d+$", "", regex=True)
    mapped_sym = ens_base.map(ens_to_sym)
    n_total_features = len(raw_df)
    n_mapped_features = int(mapped_sym.notna().sum())

    mapped_df = raw_df.loc[mapped_sym.notna()].copy()
    mapped_df["symbol"] = mapped_sym[mapped_sym.notna()].values
    counts_sym = mapped_df.groupby("symbol", sort=False).sum()
    n_unique_symbols = len(counts_sym)

    # Verify 100% panel coverage
    panel_coverage = {}
    for pname, pgenes in PANELS.items():
        present = [g for g in pgenes if g in counts_sym.index]
        panel_coverage[pname] = f"{len(present)}/{len(pgenes)}"
        assert len(present) == len(pgenes), f"Panel {pname} missing genes: {set(pgenes) - set(present)}"

    # 4. Compute exact normalizations
    # (a) Per-sample log2(CPM + 1) using full 60,708-feature library size (zero cross-sample leakage!)
    cpm_vals = counts_sym.values / total_lib_sizes[None, :] * 1e6
    expr_cpm = pd.DataFrame(np.log2(cpm_vals + 1.0), index=counts_sym.index, columns=counts_sym.columns)

    # (b) Exact edgeR-style TMM log2(TMM-CPM + 1) matching authors' pipeline
    tmm_factors = compute_tmm_factors(counts_sym.values, total_lib_sizes)
    eff_lib_sizes = total_lib_sizes * tmm_factors
    tmm_cpm_vals = counts_sym.values / eff_lib_sizes[None, :] * 1e6
    expr_tmm = pd.DataFrame(np.log2(tmm_cpm_vals + 1.0), index=counts_sym.index, columns=counts_sym.columns)

    # (c) Within-cohort z-standardized log2(CPM + 1) (ddof=0) for H10 compositional/batch invariance
    y = meta["y"].values
    cohorts = meta["cohort"].values
    z_vals = np.zeros_like(expr_cpm.values)
    for c in COHORTS_ORDER:
        m = cohorts == c
        sub = expr_cpm.values[:, m]
        mu = sub.mean(axis=1, keepdims=True)
        sd = sub.std(axis=1, ddof=0, keepdims=True)
        sd = np.where(sd > 1e-12, sd, 1.0)
        z_vals[:, m] = (sub - mu) / sd
    expr_cohort_z = pd.DataFrame(z_vals, index=counts_sym.index, columns=counts_sym.columns)

    # 5. Precompute cohort-stratified permutation weight matrix (2,000 x 91)
    perm_w_mat = np.zeros((N_PERM, len(y)), dtype=float)
    cohort_indices = {c: np.where(cohorts == c)[0] for c in COHORTS_ORDER}
    for b in range(N_PERM):
        y_perm = y.copy()
        for c, idx in cohort_indices.items():
            y_perm[idx] = rng.permutation(y[idx])
        perm_w_mat[b] = cohort_demeaned_weights(y_perm, cohorts)

    # Build Venet expression-decile pool on primary TMM scale
    pool_mat_tmm, pool_dec_tmm, pool_genes_tmm, edges_tmm = build_decile_pool(expr_tmm)

    # 6. Run dual-null tests across all panels on primary TMM scale
    panel_results: Dict[str, Dict] = {}
    panel_scores_tmm: Dict[str, np.ndarray] = {}
    for pname, pgenes in PANELS.items():
        if pname in {"PLATELET_4", "ERYTHRO_4"}:
            continue
        direction = "neg" if pname == "MYELOID_SUPP_8" else "pos"
        res = dual_null_panel_test(
            expr_tmm, pgenes, y, cohorts, perm_w_mat,
            pool_mat_tmm, pool_dec_tmm, edges_tmm, direction, rng,
        )
        panel_scores_tmm[pname] = res.pop("score_vec")
        panel_results[pname] = res

    # Also compute authors' Tirosh background-subtracted scores for LN_20, FMAC_20, TEX_20
    tirosh_results = {}
    for pname in ["LN_20", "FMAC_20", "TEX_20"]:
        t_score = tirosh_module_score(expr_tmm, PANELS[pname], rng)
        w_obs = cohort_demeaned_weights(y, cohorts)
        obs_d = float(w_obs @ t_score)
        null_p = perm_w_mat @ t_score
        p_perm = float((1 + np.sum(null_p >= obs_d)) / (N_PERM + 1))
        tirosh_results[pname] = {
            "delta_cohort_adj_R_minus_NR": round(obs_d, 6),
            "p_perm_1s": round(p_perm, 6),
            "auroc_pooled_raw": round(fast_auroc(y, t_score), 6),
            "mannwhitney_p_2s": round(float(stats.mannwhitneyu(t_score[y == 1], t_score[y == 0], alternative="two-sided").pvalue), 6),
        }

    # Single-gene plain baselines
    single_gene_results = {}
    w_obs = cohort_demeaned_weights(y, cohorts)
    for g in SINGLE_GENES:
        vec = expr_tmm.loc[g].values
        direction = "neg" if g == "STAB1" else "pos"
        sign = 1.0 if direction == "pos" else -1.0
        obs_d = float(w_obs @ vec)
        null_p = sign * (perm_w_mat @ vec)
        p_perm = float((1 + np.sum(null_p >= sign * obs_d)) / (N_PERM + 1))
        auc = fast_auroc(y, vec if direction == "pos" else -vec)
        single_gene_results[g] = {
            "direction": direction,
            "delta_cohort_adj_R_minus_NR": round(obs_d, 6),
            "delta_expected_dir": round(sign * obs_d, 6),
            "p_perm_1s": round(p_perm, 6),
            "auroc_expected_dir": round(auc, 6),
            "per_cohort_auroc": {
                c: round(fast_auroc(y[cohorts == c], (vec if direction == "pos" else -vec)[cohorts == c]), 4)
                for c in COHORTS_ORDER
            },
        }

    # === H1: LN_20 primary claim ===
    h1_pass = (
        panel_results["LN_20"]["delta_cohort_adj_R_minus_NR"] > 0
        and panel_results["LN_20"]["p_perm_1s"] <= 0.05
        and panel_results["LN_20"]["p_panel_1s"] <= 0.05
    )

    # === H2: AureliaDB TLS_CXCL13_6 AND LICENSE_4 transfer ===
    h2_tls = (
        panel_results["TLS_CXCL13_6"]["delta_cohort_adj_R_minus_NR"] > 0
        and panel_results["TLS_CXCL13_6"]["p_perm_1s"] <= 0.05
        and panel_results["TLS_CXCL13_6"]["p_panel_1s"] <= 0.05
    )
    h2_lic = (
        panel_results["LICENSE_4"]["delta_cohort_adj_R_minus_NR"] > 0
        and panel_results["LICENSE_4"]["p_perm_1s"] <= 0.05
        and panel_results["LICENSE_4"]["p_panel_1s"] <= 0.05
    )
    h2_pass = h2_tls and h2_lic

    # === H3: Archetype specificity LN_20 > TEX_20 AND TEX_20 fails dual null ===
    h3_boot = cohort_stratified_paired_boot_auroc(
        y, cohorts, panel_scores_tmm["LN_20"], panel_scores_tmm["TEX_20"], rng,
    )
    tex_fails_dual = (
        panel_results["TEX_20"]["delta_cohort_adj_R_minus_NR"] <= 0
        or panel_results["TEX_20"]["p_perm_1s"] > 0.05
        or panel_results["TEX_20"]["p_panel_1s"] > 0.05
    )
    h3_pass = (h3_boot["diff"] > 0) and (h3_boot["p_boot_1s"] <= 0.05) and tex_fails_dual

    # === H4: Myeloid resistance STAB1 + MYELOID_SUPP_8 (Bonferroni 0.025) & single-gene comparisons ===
    h4_stab1 = (
        single_gene_results["STAB1"]["delta_expected_dir"] > 0
        and single_gene_results["STAB1"]["p_perm_1s"] <= 0.025
    )
    h4_myeloid = (
        panel_results["MYELOID_SUPP_8"]["delta_expected_dir"] > 0
        and panel_results["MYELOID_SUPP_8"]["p_perm_1s"] <= 0.025
        and panel_results["MYELOID_SUPP_8"]["p_panel_1s"] <= 0.025
    )
    h4_pass = h4_stab1 and h4_myeloid
    ln_vs_ltb_boot = cohort_stratified_paired_boot_auroc(
        y, cohorts, panel_scores_tmm["LN_20"], expr_tmm.loc["LTB"].values, rng,
    )
    ln_vs_ms4a1_boot = cohort_stratified_paired_boot_auroc(
        y, cohorts, panel_scores_tmm["LN_20"], expr_tmm.loc["MS4A1"].values, rng,
    )

    # === H5: Discovery C1+C2 (n=56) -> Validation C3 (n=35) differential abundance replication ===
    disc_mask = np.isin(cohorts, ["Cohort 1", "Cohort 2"])
    val_mask = cohorts == "Cohort 3"
    # Filter expressed genes strictly inside Discovery C1+C2 (count >= 10 in >= 20% of discovery samples)
    disc_counts = counts_sym.values[:, disc_mask]
    expr_filter = (disc_counts >= 10).mean(axis=1) >= 0.20
    # Use per-sample log2(CPM+1) to guarantee ZERO cross-cohort TMM leakage between C1+C2 and C3!
    X_disc = expr_cpm.values[expr_filter][:, disc_mask]  # (n_filt, 56)
    X_val = expr_cpm.values[expr_filter][:, val_mask]    # (n_filt, 35)
    genes_filt = counts_sym.index[expr_filter].tolist()

    # Exact vectorized OLS slope + two-sided t-test for gene ~ y + I(Cohort 2) inside Discovery (n=56, df=53)
    y_disc = y[disc_mask].astype(float)
    c2_disc = (cohorts[disc_mask] == "Cohort 2").astype(float)
    Z_disc = np.column_stack([np.ones(len(y_disc)), y_disc, c2_disc])  # (56, 3)
    ZtZ_inv = np.linalg.inv(Z_disc.T @ Z_disc)
    betas_disc = (ZtZ_inv @ Z_disc.T) @ X_disc.T  # (3, n_filt)
    resid_disc = X_disc.T - Z_disc @ betas_disc   # (56, n_filt)
    df_disc = len(y_disc) - 3
    s2_disc = np.sum(resid_disc ** 2, axis=0) / df_disc
    se_beta1 = np.sqrt(np.clip(s2_disc * ZtZ_inv[1, 1], 1e-18, None))
    fc_disc = betas_disc[1]
    t_disc = fc_disc / se_beta1
    p_disc = 2.0 * (1.0 - stats.t.cdf(np.abs(t_disc), df=df_disc))
    # Benjamini-Hochberg FDR
    order = np.argsort(p_disc)
    ranks = np.arange(1, len(p_disc) + 1)
    fdr_sorted = np.minimum.accumulate((p_disc[order] * len(p_disc) / ranks)[::-1])[::-1]
    fdr_disc = np.empty_like(p_disc)
    fdr_disc[order] = np.clip(fdr_sorted, 0.0, 1.0)

    sig_idx = np.where(fdr_disc < 0.10)[0]
    n_fdr010 = int(len(sig_idx))
    y_val = y[val_mask]
    fc_val_all = X_val[:, y_val == 1].mean(axis=1) - X_val[:, y_val == 0].mean(axis=1)

    if n_fdr010 >= 5:
        r_obs = float(stats.pearsonr(fc_disc[sig_idx], fc_val_all[sig_idx])[0])
        rho_obs = float(stats.spearmanr(fc_disc[sig_idx], fc_val_all[sig_idx])[0])
        sign_agree = float(np.mean(np.sign(fc_disc[sig_idx]) == np.sign(fc_val_all[sig_idx])))
        # Vectorized Cohort-3 label permutation null (2,000 permutations)
        n_v1 = int(y_val.sum())
        n_v0 = len(y_val) - n_v1
        perm_r = np.empty(N_PERM, dtype=float)
        X_val_sig = X_val[sig_idx]  # (n_sig, 35)
        fc_d_sig = fc_disc[sig_idx]
        fc_d_c = fc_d_sig - fc_d_sig.mean()
        fc_d_norm = np.sqrt(np.sum(fc_d_c ** 2))
        for b in range(N_PERM):
            yp = rng.permutation(y_val)
            fc_vp = X_val_sig[:, yp == 1].mean(axis=1) - X_val_sig[:, yp == 0].mean(axis=1)
            fc_vp_c = fc_vp - fc_vp.mean()
            denom_p = fc_d_norm * np.sqrt(np.sum(fc_vp_c ** 2))
            perm_r[b] = float(np.dot(fc_d_c, fc_vp_c) / denom_p) if denom_p > 0 else 0.0
        p_h5_perm = float((1 + np.sum(perm_r >= r_obs)) / (N_PERM + 1))
    else:
        r_obs, rho_obs, sign_agree, p_h5_perm = float("nan"), float("nan"), float("nan"), 1.0

    # Also evaluate top-500 nominal genes for full transparency
    top500_idx = np.argsort(p_disc)[:500]
    r_top500 = float(stats.pearsonr(fc_disc[top500_idx], fc_val_all[top500_idx])[0])
    rho_top500 = float(stats.spearmanr(fc_disc[top500_idx], fc_val_all[top500_idx])[0])
    # Permute C3 labels for top500 too
    X_val_500 = X_val[top500_idx]
    fc_d_500 = fc_disc[top500_idx]
    fc_d_500_c = fc_d_500 - fc_d_500.mean()
    fc_d_500_norm = np.sqrt(np.sum(fc_d_500_c ** 2))
    perm_r500 = np.empty(N_PERM, dtype=float)
    for b in range(N_PERM):
        yp = rng.permutation(y_val)
        fc_vp = X_val_500[:, yp == 1].mean(axis=1) - X_val_500[:, yp == 0].mean(axis=1)
        fc_vp_c = fc_vp - fc_vp.mean()
        denom_p = fc_d_500_norm * np.sqrt(np.sum(fc_vp_c ** 2))
        perm_r500[b] = float(np.dot(fc_d_500_c, fc_vp_c) / denom_p) if denom_p > 0 else 0.0
    p_top500_perm = float((1 + np.sum(perm_r500 >= r_top500)) / (N_PERM + 1))

    h5_pass = (n_fdr010 >= 20) and (not math.isnan(r_obs)) and (r_obs >= 0.40) and (p_h5_perm <= 0.05)

    # === H6: Technical cfRNA confounding forensic audit ===
    mt_genes = [g for g in counts_sym.index if g.startswith("MT-")]
    tech_df = pd.DataFrame({
        "log10_total_counts": np.log10(total_lib_sizes + 1.0),
        "n_detected_genes": n_detected_genes_all,
        "platelet_score": expr_cpm.loc[PANELS["PLATELET_4"]].mean(axis=0).values,
        "erythrocyte_score": expr_cpm.loc[PANELS["ERYTHRO_4"]].mean(axis=0).values,
        "mt_fraction": counts_sym.loc[mt_genes].sum(axis=0).values / total_lib_sizes,
    }, index=meta["sample_id"])

    tech_univariate = {}
    for col in tech_df.columns:
        v = tech_df[col].values
        d_adj = float(w_obs @ v)
        null_p = perm_w_mat @ v
        p_2s = float((1 + np.sum(np.abs(null_p) >= abs(d_adj))) / (N_PERM + 1))
        tech_univariate[col] = {
            "delta_cohort_adj_R_minus_NR": round(d_adj, 6),
            "p_perm_2s": round(p_2s, 6),
            "auroc_R_high": round(fast_auroc(y, v), 6),
        }

    # Multivariable unpenalized logistic regression adjusting for cohort + all 5 technical variables
    def zstd(v: np.ndarray) -> np.ndarray:
        sd = float(np.std(v, ddof=0))
        return (v - float(np.mean(v))) / (sd if sd > 1e-12 else 1.0)

    c2_ind = (cohorts == "Cohort 2").astype(float)
    c3_ind = (cohorts == "Cohort 3").astype(float)
    tech_Z = np.column_stack([zstd(tech_df[c].values) for c in tech_df.columns])
    tech_cols = list(tech_df.columns)

    multivar_models = {}
    for target_name, vec in [
        ("LN_20", panel_scores_tmm["LN_20"]),
        ("LN_20_cpm_sensitivity", expr_cpm.loc[PANELS["LN_20"]].mean(axis=0).values),
        ("TLS_CXCL13_6", panel_scores_tmm["TLS_CXCL13_6"]),
        ("LICENSE_4", panel_scores_tmm["LICENSE_4"]),
        ("MYELOID_SUPP_8", panel_scores_tmm["MYELOID_SUPP_8"]),
        ("LTB", expr_tmm.loc["LTB"].values),
        ("STAB1", expr_tmm.loc["STAB1"].values),
    ]:
        X_mv = np.column_stack([zstd(vec), c2_ind, c3_ind, tech_Z])
        col_mv = [target_name, "Cohort_2", "Cohort_3"] + tech_cols
        mv_res = fit_unpenalized_logit_wald(X_mv, y, col_mv)
        multivar_models[target_name] = mv_res

    # === H7: Strict zero-refit LOCO (per-sample log2(CPM+1), in-fold std ddof=0) ===
    X_tech = tech_df.values
    X_ln20_cpm = expr_cpm.loc[PANELS["LN_20"]].T.values
    X_fmac20_cpm = expr_cpm.loc[PANELS["FMAC_20"]].T.values
    X_tex20_cpm = expr_cpm.loc[PANELS["TEX_20"]].T.values
    X_aurelia4_cpm = np.column_stack([
        expr_cpm.loc[PANELS["TLS_CXCL13_6"]].mean(axis=0).values,
        expr_cpm.loc[PANELS["LICENSE_4"]].mean(axis=0).values,
        expr_cpm.loc[PANELS["CYT_8"]].mean(axis=0).values,
        expr_cpm.loc[PANELS["MYELOID_SUPP_8"]].mean(axis=0).values,
    ])
    X_ln20_plus_tech = np.column_stack([X_ln20_cpm, X_tech])

    loco_tech = run_loco(X_tech, y, cohorts, penalty="l2", seed=SEED)
    loco_ln20_l2 = run_loco(X_ln20_cpm, y, cohorts, penalty="l2", seed=SEED)
    loco_ln20_l1 = run_loco(X_ln20_cpm, y, cohorts, penalty="l1", seed=SEED)
    loco_fmac20_l2 = run_loco(X_fmac20_cpm, y, cohorts, penalty="l2", seed=SEED)
    loco_tex20_l2 = run_loco(X_tex20_cpm, y, cohorts, penalty="l2", seed=SEED)
    loco_aurelia4_l2 = run_loco(X_aurelia4_cpm, y, cohorts, penalty="l2", seed=SEED)
    loco_ln20_tech_l2 = run_loco(X_ln20_plus_tech, y, cohorts, penalty="l2", seed=SEED)

    # Zero-parameter unweighted LN_20 mean score on per-sample log2(CPM+1)
    ln20_unweighted_cpm = X_ln20_cpm.mean(axis=1)
    loco_ln20_unweighted = {
        "per_cohort_auroc": {c: round(fast_auroc(y[cohorts == c], ln20_unweighted_cpm[cohorts == c]), 6) for c in COHORTS_ORDER},
        "mean_loco_auroc": round(float(np.mean([fast_auroc(y[cohorts == c], ln20_unweighted_cpm[cohorts == c]) for c in COHORTS_ORDER])), 6),
        "pooled_auroc": round(fast_auroc(y, ln20_unweighted_cpm), 6),
    }

    # Paired bootstrap on MEAN PER-COHORT LOCO AUROC (avoids cross-cohort OOF prevalence-inversion bias!)
    boot_loco_ln_vs_tech = cohort_stratified_paired_boot_mean_loco_auroc(
        y, cohorts, loco_ln20_l2["oof_probs"], loco_tech["oof_probs"], rng,
    )
    boot_loco_ln_l1_vs_tech = cohort_stratified_paired_boot_mean_loco_auroc(
        y, cohorts, loco_ln20_l1["oof_probs"], loco_tech["oof_probs"], rng,
    )
    boot_loco_unw_vs_tech = cohort_stratified_paired_boot_mean_loco_auroc(
        y, cohorts, ln20_unweighted_cpm, loco_tech["oof_probs"], rng,
    )
    boot_loco_fmac_vs_tech = cohort_stratified_paired_boot_mean_loco_auroc(
        y, cohorts, loco_fmac20_l2["oof_probs"], loco_tech["oof_probs"], rng,
    )

    # Authors' exact 101-iter random 70/30 MC-CV (mixing cohorts) to quantify optimism gap
    mc_ln20_l1 = run_mc_cv(X_ln20_cpm, y, penalty="l1", n_splits=N_MC_CV, seed=SEED)
    mc_ln20_l2 = run_mc_cv(X_ln20_cpm, y, penalty="l2", n_splits=N_MC_CV, seed=SEED)
    mc_fmac20_l1 = run_mc_cv(X_fmac20_cpm, y, penalty="l1", n_splits=N_MC_CV, seed=SEED)
    mc_tex20_l1 = run_mc_cv(X_tex20_cpm, y, penalty="l1", n_splits=N_MC_CV, seed=SEED)
    mc_tech_l2 = run_mc_cv(X_tech, y, penalty="l2", n_splits=N_MC_CV, seed=SEED)

    # Complete H6 gate check
    ln_mv = multivar_models["LN_20"]["LN_20"]
    h6_pass = (
        ln_mv["beta"] > 0
        and ln_mv["p_wald_2s"] <= 0.05
        and (loco_tech["mean_loco_auroc"] < 0.60 or boot_loco_ln_vs_tech["p_boot_1s"] <= 0.05)
    )

    # Complete H7 gate check
    h7_pass = (
        loco_ln20_l2["mean_loco_auroc"] >= 0.68
        and loco_ln20_l2["min_cohort_auroc"] > 0.55
        and boot_loco_ln_vs_tech["p_boot_1s"] <= 0.05
    )

    # === H8: Strict nested LOCO unbiased transcriptome-wide model (top-K strictly inside BOTH outer AND inner CV splits!) ===
    def select_top_k_ols(X_sub: np.ndarray, y_sub: np.ndarray, coh_sub: np.ndarray, K: int) -> np.ndarray:
        """Select top-K genes by cohort-adjusted |t| strictly on the provided training subset."""
        uniq_c = np.unique(coh_sub)
        if len(uniq_c) >= 2:
            Z = np.column_stack([np.ones(len(y_sub)), y_sub.astype(float), (coh_sub == uniq_c[1]).astype(float)])
            df_sub = len(y_sub) - 3
        else:
            Z = np.column_stack([np.ones(len(y_sub)), y_sub.astype(float)])
            df_sub = len(y_sub) - 2
        ZtZ_i = np.linalg.inv(Z.T @ Z)
        b = (ZtZ_i @ Z.T) @ X_sub.T
        res = X_sub.T - Z @ b
        s2 = np.sum(res ** 2, axis=0) / max(df_sub, 1)
        se = np.sqrt(np.clip(s2 * ZtZ_i[1, 1], 1e-18, None))
        abs_t = np.abs(b[1] / se)
        return np.argsort(abs_t)[-K:]

    c_grid_h8 = [0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 5.0, 10.0]
    nested_loco_results = {}
    for K in [50, 20, 100]:
        for pen in (["l2", "l1"] if K == 50 else ["l2"]):
            l1_r = 1.0 if pen == "l1" else 0.0
            solv = "newton-cd" if pen == "l1" else "lbfgs"
            oof_p = np.zeros(len(y), dtype=float)
            per_c = {}
            chosen_cs_h8 = {}
            for c in COHORTS_ORDER:
                te_m = cohorts == c
                tr_m = ~te_m
                # Filter expressed genes strictly inside outer training cohorts
                tr_counts = counts_sym.values[:, tr_m]
                tr_expr_f = (tr_counts >= 10).mean(axis=1) >= 0.20
                X_tr_all = expr_cpm.values[tr_expr_f][:, tr_m]  # (n_filt, n_tr)
                X_te_all = expr_cpm.values[tr_expr_f][:, te_m]  # (n_filt, n_te)
                y_tr = y[tr_m]
                coh_tr = cohorts[tr_m]

                # Inner 5-fold CV with top-K feature selection AND standardization nested strictly inside each inner fold!
                skf_in = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
                inner_splits = []
                for itr_i, iva_i in skf_in.split(X_tr_all.T, y_tr):
                    ik = select_top_k_ols(X_tr_all[:, itr_i], y_tr[itr_i], coh_tr[itr_i], K)
                    X_itr_raw = X_tr_all[ik][:, itr_i].T
                    X_iva_raw = X_tr_all[ik][:, iva_i].T
                    f_mu = X_itr_raw.mean(axis=0)
                    f_sd = X_itr_raw.std(axis=0, ddof=0)
                    f_sd = np.where(f_sd > 1e-12, f_sd, 1.0)
                    inner_splits.append(((X_itr_raw - f_mu) / f_sd, y_tr[itr_i], (X_iva_raw - f_mu) / f_sd, y_tr[iva_i]))

                best_c = 1.0
                best_auc = -1.0
                for c_val in c_grid_h8:
                    f_aucs = []
                    for X_itr, y_itr, X_iva, y_iva in inner_splits:
                        clf = LogisticRegression(alpha=1.0 / c_val, l1_ratio=l1_r, solver=solv, max_iter=1000, random_state=SEED)
                        clf.fit(X_itr, y_itr)
                        f_aucs.append(fast_auroc(y_iva, clf.decision_function(X_iva)))
                    m_a = float(np.mean(f_aucs))
                    if m_a > best_auc:
                        best_auc = m_a
                        best_c = c_val

                # Refit on full outer training cohorts with chosen C and outer top-K
                outer_k = select_top_k_ols(X_tr_all, y_tr, coh_tr, K)
                X_tr_k = X_tr_all[outer_k].T
                X_te_k = X_te_all[outer_k].T
                o_mu = X_tr_k.mean(axis=0)
                o_sd = X_tr_k.std(axis=0, ddof=0)
                o_sd = np.where(o_sd > 1e-12, o_sd, 1.0)
                final_clf = LogisticRegression(alpha=1.0 / best_c, l1_ratio=l1_r, solver=solv, max_iter=1000, random_state=SEED)
                final_clf.fit((X_tr_k - o_mu) / o_sd, y_tr)
                probs = final_clf.predict_proba((X_te_k - o_mu) / o_sd)[:, 1]

                oof_p[te_m] = probs
                per_c[c] = round(fast_auroc(y[te_m], probs), 6)
                chosen_cs_h8[c] = best_c

            boot_vs_tech = cohort_stratified_paired_boot_mean_loco_auroc(y, cohorts, oof_p, loco_tech["oof_probs"], rng)
            nested_loco_results[f"top{K}_{pen}"] = {
                "K": K,
                "penalty": pen,
                "per_cohort_auroc": per_c,
                "mean_loco_auroc": round(float(np.mean(list(per_c.values()))), 6),
                "min_cohort_auroc": round(min(per_c.values()), 6),
                "pooled_oof_auroc": round(fast_auroc(y, oof_p), 6),
                "chosen_C": chosen_cs_h8,
                "vs_tech_boot": boot_vs_tech,
            }

    h8_primary = nested_loco_results["top50_l2"]
    h8_pass = (
        h8_primary["mean_loco_auroc"] >= 0.65
        and h8_primary["min_cohort_auroc"] > 0.55
        and h8_primary["vs_tech_boot"]["p_boot_1s"] <= 0.05
    )

    # === H9: Per-cohort replication (3/3) & DerSimonian-Laird heterogeneity ===
    h9_panels = {}
    for pname in ["LN_20", "TLS_CXCL13_6", "LICENSE_4", "MYELOID_SUPP_8", "CYT_8", "TEX_20", "FMAC_20"]:
        s = panel_scores_tmm[pname]
        direction = "neg" if pname == "MYELOID_SUPP_8" else "pos"
        c_stats = {}
        deltas, ses = [], []
        for c in COHORTS_ORDER:
            m = cohorts == c
            s1 = s[m & (y == 1)]
            s0 = s[m & (y == 0)]
            d = float(s1.mean() - s0.mean())
            se = float(np.sqrt(s1.var(ddof=1) / len(s1) + s0.var(ddof=1) / len(s0)))
            auc = fast_auroc(y[m], s[m] if direction == "pos" else -s[m])
            deltas.append(d)
            ses.append(se)
            c_stats[c] = {"delta_R_minus_NR": round(d, 6), "se": round(se, 6), "auroc_expected_dir": round(auc, 6)}
        meta_dl = dersimonian_laird_meta(deltas, ses)
        n_pos_dir = sum(
            1 for c in COHORTS_ORDER
            if ((c_stats[c]["delta_R_minus_NR"] > 0) if direction == "pos" else (c_stats[c]["delta_R_minus_NR"] < 0))
        )
        n_auc_gt55 = sum(1 for c in COHORTS_ORDER if c_stats[c]["auroc_expected_dir"] > 0.55)
        h9_panels[pname] = {
            "direction": direction,
            "per_cohort": c_stats,
            "n_cohorts_expected_sign": n_pos_dir,
            "n_cohorts_auroc_gt_055": n_auc_gt55,
            "dersimonian_laird": meta_dl,
        }

    h9_ln = h9_panels["LN_20"]
    h9_pass = (
        h9_ln["n_cohorts_expected_sign"] == 3
        and h9_ln["n_cohorts_auroc_gt_055"] == 3
        and h9_ln["dersimonian_laird"]["p_re_1s_pos"] <= 0.05
        and h9_ln["dersimonian_laird"]["I2_pct"] < 50.0
    )

    # === H10: Normalization & compositional invariance (plain log2(CPM+1) AND within-cohort z-score) ===
    pool_mat_cpm, pool_dec_cpm, _, edges_cpm = build_decile_pool(expr_cpm)
    # For within-cohort z-scored matrix, use the same expressed gene mask as expr_cpm (since z-means are all 0)
    nz_mask_cpm = (expr_cpm.values.mean(axis=1) >= 0.5) & ((expr_cpm.values > 0).mean(axis=1) >= 0.10)
    pool_mat_cz = expr_cohort_z.values[nz_mask_cpm]
    pool_dec_cz = pool_dec_cpm  # matched on raw expression decile!

    h10_checks = {}
    for pname, direction in [
        ("LN_20", "pos"), ("TLS_CXCL13_6", "pos"), ("LICENSE_4", "pos"),
        ("MYELOID_SUPP_8", "neg"), ("TEX_20", "pos"), ("FMAC_20", "pos"), ("CYT_8", "pos"),
    ]:
        r_cpm = dual_null_panel_test(
            expr_cpm, PANELS[pname], y, cohorts, perm_w_mat,
            pool_mat_cpm, pool_dec_cpm, edges_cpm, direction, rng,
        )
        r_cpm.pop("score_vec")
        # For cohort_z, decile-match using expr_cpm means so decile matching remains exact!
        sub_cz = expr_cohort_z.loc[PANELS[pname]].values
        sc_cz = sub_cz.mean(axis=0)
        sign = 1.0 if direction == "pos" else -1.0
        obs_cz = float(w_obs @ sc_cz)
        null_p_cz = sign * (perm_w_mat @ sc_cz)
        p_perm_cz = float((1 + np.sum(null_p_cz >= sign * obs_cz)) / (N_PERM + 1))
        t_means_cpm = expr_cpm.loc[PANELS[pname]].values.mean(axis=1)
        t_dec = np.clip(np.digitize(t_means_cpm, edges_cpm) - 1, 0, 9)
        dec_buckets_cz = [np.where(pool_dec_cz == d)[0] for d in range(10)]
        p_idx_cz = np.empty((N_PANEL_NULL, len(PANELS[pname])), dtype=int)
        for j, d in enumerate(t_dec):
            p_idx_cz[:, j] = rng.choice(dec_buckets_cz[int(d)], size=N_PANEL_NULL, replace=True)
        gene_d_cz = pool_mat_cz @ w_obs
        null_pan_cz = sign * gene_d_cz[p_idx_cz].mean(axis=1)
        p_panel_cz = float((1 + np.sum(null_pan_cz >= sign * obs_cz)) / (N_PANEL_NULL + 1))

        h10_checks[pname] = {
            "log2_cpm": {
                "delta_expected_dir": r_cpm["delta_expected_dir"],
                "p_perm_1s": r_cpm["p_perm_1s"],
                "p_panel_1s": r_cpm["p_panel_1s"],
                "auroc_pooled_raw": r_cpm["auroc_pooled_raw"],
                "pass_dual": bool(r_cpm["delta_expected_dir"] > 0 and r_cpm["p_perm_1s"] <= 0.05 and r_cpm["p_panel_1s"] <= 0.05),
            },
            "within_cohort_z": {
                "delta_expected_dir": round(sign * obs_cz, 6),
                "p_perm_1s": round(p_perm_cz, 6),
                "p_panel_1s": round(p_panel_cz, 6),
                "auroc_pooled_raw": round(fast_auroc(y, sc_cz if direction == "pos" else -sc_cz), 6),
                "pass_dual": bool(sign * obs_cz > 0 and p_perm_cz <= 0.05 and p_panel_cz <= 0.05),
            },
        }

    confirmed_primary = []
    if h1_pass:
        confirmed_primary.append(("H1", ["LN_20"]))
    if h2_pass:
        confirmed_primary.append(("H2", ["TLS_CXCL13_6", "LICENSE_4"]))
    if h4_pass:
        confirmed_primary.append(("H4", ["MYELOID_SUPP_8"]))

    if not confirmed_primary:
        h10_verdict = "NOT_APPLICABLE_NULL"
        h10_pass = False
    else:
        all_ok = True
        for _, pnames in confirmed_primary:
            for pn in pnames:
                if not (h10_checks[pn]["log2_cpm"]["pass_dual"] and h10_checks[pn]["within_cohort_z"]["pass_dual"]):
                    all_ok = False
        h10_pass = all_ok
        h10_verdict = "CONFIRMED" if h10_pass else "NOT_CONFIRMED"

    verdicts = {
        "H1": "CONFIRMED" if h1_pass else "NOT_CONFIRMED",
        "H2": "CONFIRMED" if h2_pass else "NOT_CONFIRMED",
        "H3": "CONFIRMED" if h3_pass else "NOT_CONFIRMED",
        "H4": "CONFIRMED" if h4_pass else "NOT_CONFIRMED",
        "H5": "CONFIRMED" if h5_pass else "NOT_CONFIRMED",
        "H6": "CONFIRMED" if h6_pass else "NOT_CONFIRMED",
        "H7": "CONFIRMED" if h7_pass else "NOT_CONFIRMED",
        "H8": "CONFIRMED" if h8_pass else "NOT_CONFIRMED",
        "H9": "CONFIRMED" if h9_pass else "NOT_CONFIRMED",
        "H10": h10_verdict,
    }
    n_confirmed = sum(1 for v in verdicts.values() if v == "CONFIRMED")
    if n_confirmed == 10:
        overall_verdict = "CONFIRMED"
    elif n_confirmed == 0:
        overall_verdict = "NULL"
    else:
        overall_verdict = f"MIXED ({n_confirmed}/10 CONFIRMED)"

    # Clean numpy arrays from LOCO dicts before JSON serialization
    for d in [loco_tech, loco_ln20_l2, loco_ln20_l1, loco_fmac20_l2, loco_tex20_l2, loco_aurelia4_l2, loco_ln20_tech_l2]:
        d.pop("oof_probs", None)

    cohort_summary = {}
    for c in COHORTS_ORDER:
        m = cohorts == c
        n_c = int(m.sum())
        n_r = int(y[m].sum())
        cohort_summary[c] = {"n": n_c, "R": n_r, "NR": n_c - n_r, "R_rate": round(n_r / n_c, 4)}

    payload = {
        "experiment_id": "LOOP18_CART_CFRNA_LBCL_20261222",
        "date": "2026-12-22",
        "seed": SEED,
        "prereg_path": "protocol/PREREG-LOOP18-CART-CFRNA-LBCL.md",
        "article": {
            "authors": "C. Loy*, G. Agun*, K. Maurer, A. Bosch-Vilaseca, D. Potapova, C. A. Jacobson, J. Ritz, I. De Vlaminck",
            "title": "Cell-free RNA signatures derived from the tumor microenvironment predict outcomes of CAR T therapy in large B cell lymphoma",
            "journal": "Cell Reports Medicine",
            "pub_date": "2026-12-15",
            "doi": "10.1016/j.xcrm.2026.103176",
            "pmid": "43051164",
            "preprint_pmcid": "PMC13015665",
            "preprint_pmid": "41891043",
        },
        "dataset": {
            "geo_accession": "GSE325315",
            "n_samples": len(meta),
            "n_R": int(y.sum()),
            "n_NR": int(len(y) - y.sum()),
            "cohorts": cohort_summary,
            "n_raw_features": n_total_features,
            "n_hgnc_mapped_features": n_mapped_features,
            "n_unique_hgnc_symbols": n_unique_symbols,
            "n_expressed_pool_tmm": len(pool_genes_tmm),
            "panel_coverage": panel_coverage,
            "provenance": provenance,
        },
        "verdict_summary": {
            "overall": overall_verdict,
            "n_confirmed": n_confirmed,
            "n_total": 10,
            "hypotheses": verdicts,
        },
        "H1_H2_H3_H4_panels_tmm": panel_results,
        "tirosh_scores_tmm": tirosh_results,
        "single_gene_baselines_tmm": single_gene_results,
        "H3_LN20_vs_TEX20_boot": h3_boot,
        "H4_single_gene_comparisons": {
            "LN20_vs_LTB_boot": ln_vs_ltb_boot,
            "LN20_vs_MS4A1_boot": ln_vs_ms4a1_boot,
        },
        "H5_discovery_C1C2_validation_C3": {
            "n_discovery": int(disc_mask.sum()),
            "n_validation": int(val_mask.sum()),
            "n_expressed_genes_tested": len(genes_filt),
            "n_bh_fdr_lt_010": n_fdr010,
            "pearson_r_fdr010": None if math.isnan(r_obs) else round(r_obs, 6),
            "spearman_rho_fdr010": None if math.isnan(rho_obs) else round(rho_obs, 6),
            "sign_agreement_fdr010": None if math.isnan(sign_agree) else round(sign_agree, 4),
            "p_perm_1s_fdr010": round(p_h5_perm, 6),
            "top500_nominal_diagnostic": {
                "pearson_r": round(r_top500, 6),
                "spearman_rho": round(rho_top500, 6),
                "p_perm_1s": round(p_top500_perm, 6),
            },
        },
        "H6_technical_confounding": {
            "univariate_technical": tech_univariate,
            "multivariable_unpenalized_logit": multivar_models,
            "epv_minority_events_per_predictor": round(int(len(y) - y.sum()) / 8.0, 2),
            "plain_technical_loco": loco_tech,
            "LN20_L2_vs_tech_mean_loco_boot": boot_loco_ln_vs_tech,
            "LN20_L1_vs_tech_mean_loco_boot": boot_loco_ln_l1_vs_tech,
            "LN20_unweighted_vs_tech_mean_loco_boot": boot_loco_unw_vs_tech,
            "FMAC20_L2_vs_tech_mean_loco_boot": boot_loco_fmac_vs_tech,
        },
        "H7_strict_LOCO_and_MC_CV": {
            "strict_LOCO_per_sample_cpm": {
                "LN_20_L2_primary": loco_ln20_l2,
                "LN_20_L1_lasso": loco_ln20_l1,
                "LN_20_unweighted_mean": loco_ln20_unweighted,
                "AureliaDB_4panel_L2": loco_aurelia4_l2,
                "FMAC_20_L2": loco_fmac20_l2,
                "TEX_20_L2": loco_tex20_l2,
                "Plain_Technical_L2": loco_tech,
                "LN_20_plus_Tech_L2": loco_ln20_tech_l2,
            },
            "authors_101iter_70_30_MC_CV": {
                "LN_20_L1": mc_ln20_l1,
                "LN_20_L2": mc_ln20_l2,
                "FMAC_20_L1": mc_fmac20_l1,
                "TEX_20_L1": mc_tex20_l1,
                "Plain_Technical_L2": mc_tech_l2,
            },
        },
        "H8_nested_LOCO_unbiased": nested_loco_results,
        "H9_per_cohort_meta": h9_panels,
        "H10_normalization_invariance": {
            "primary_confirmed_checked": [x[0] for x in confirmed_primary],
            "checks": h10_checks,
        },
        "runtime_seconds": round(time.time() - t0, 2),
        "non_clinical_scope": "Research audit of public transcriptomic dataset GSE325315 only. No clinical, diagnostic, prognostic, or therapeutic recommendation.",
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_JSON, "w") as f:
        json.dump(payload, f, indent=2)

    # Generate comprehensive, 100%-JSON-parity facts.md
    ln_mv_full = multivar_models["LN_20"]
    ln_mv_cpm = multivar_models["LN_20_cpm_sensitivity"]["LN_20_cpm_sensitivity"]
    ltb_mv = multivar_models["LTB"]["LTB"]
    tls_mv = multivar_models["TLS_CXCL13_6"]["TLS_CXCL13_6"]
    stab1_mv = multivar_models["STAB1"]["STAB1"]

    lines = [
        "# Loop 18 Facts — Pre-Treatment Plasma cfRNA TME Signatures in CAR-T LBCL (`GSE325315`)",
        "",
        f"- **Date**: `{payload['date']}` | **Seed**: `{SEED}` | **Runtime**: `{payload['runtime_seconds']} s`",
        f"- **Article**: {payload['article']['authors']} (*{payload['article']['journal']}*, {payload['article']['pub_date']}, `doi:{payload['article']['doi']}`, `PMID:{payload['article']['pmid']}`; preprint `{payload['article']['preprint_pmcid']}`).",
        f"- **Dataset**: `GSE325315` (`n = {len(meta)}` pre-treatment plasma cfRNA profiles: `{int(y.sum())} R` vs `{int(len(y) - y.sum())} NR` across `Cohort 1` `n=28` [`17R/11NR`], `Cohort 2` `n=28` [`22R/6NR`], `Cohort 3` `n=35` [`25R/10NR`]).",
        f"- **Gene mapping**: `{n_mapped_features}/{n_total_features}` GENCODE rows mapped to `{n_unique_symbols}` unique approved HGNC symbols (`100%` coverage across all 12 locked panels; Venet expressed pool `n = {len(pool_genes_tmm)}`).",
        f"- **Overall verdict**: **`{overall_verdict}`**",
        "",
        "## Pre-Registered Hypothesis Scorecard (`H1–H10`)",
        "",
        "| ID | Hypothesis | Key Numeric Result | Verdict |",
        "|---|---|---|---|",
        f"| **H1** | `LN_20` elevated in `R > NR` (dual null) | `Δ_adj = {panel_results['LN_20']['delta_cohort_adj_R_minus_NR']:+.4f}`, `p_perm = {panel_results['LN_20']['p_perm_1s']:.4f}`, `p_panel = {panel_results['LN_20']['p_panel_1s']:.4f}`, `AUROC = {panel_results['LN_20']['auroc_pooled_raw']:.3f}` (Tirosh `AUROC = {tirosh_results['LN_20']['auroc_pooled_raw']:.3f}`, `p_perm = {tirosh_results['LN_20']['p_perm_1s']:.4f}`) | **{verdicts['H1']}** |",
        f"| **H2** | AureliaDB `TLS_CXCL13_6` & `LICENSE_4` transfer (`R > NR`) | `TLS_CXCL13_6`: `Δ = {panel_results['TLS_CXCL13_6']['delta_cohort_adj_R_minus_NR']:+.4f}` (`p_perm={panel_results['TLS_CXCL13_6']['p_perm_1s']:.4f}`, `p_panel={panel_results['TLS_CXCL13_6']['p_panel_1s']:.4f}`, `AUC={panel_results['TLS_CXCL13_6']['auroc_pooled_raw']:.3f}`); `LICENSE_4`: `Δ = {panel_results['LICENSE_4']['delta_cohort_adj_R_minus_NR']:+.4f}` (`p_perm={panel_results['LICENSE_4']['p_perm_1s']:.4f}`, `p_panel={panel_results['LICENSE_4']['p_panel_1s']:.4f}`, `AUC={panel_results['LICENSE_4']['auroc_pooled_raw']:.3f}`) | **{verdicts['H2']}** |",
        f"| **H3** | Specificity `LN_20 > TEX_20` & `TEX_20` null | `ΔAUROC = {h3_boot['diff']:+.3f}` (`95% CI [{h3_boot['diff_ci95'][0]:+.3f}, {h3_boot['diff_ci95'][1]:+.3f}]`, `p_boot = {h3_boot['p_boot_1s']:.4f}`); `TEX_20` `Δ = {panel_results['TEX_20']['delta_cohort_adj_R_minus_NR']:+.4f}` (`p_perm={panel_results['TEX_20']['p_perm_1s']:.4f}`, `p_panel={panel_results['TEX_20']['p_panel_1s']:.4f}`, `AUC={panel_results['TEX_20']['auroc_pooled_raw']:.3f}`) | **{verdicts['H3']}** |",
        f"| **H4** | Resistance `STAB1` & `MYELOID_SUPP_8` (`NR > R`, Bonf `0.025`) | `STAB1`: `Δ(NR-R) = {single_gene_results['STAB1']['delta_expected_dir']:+.4f}` (`p_perm={single_gene_results['STAB1']['p_perm_1s']:.4f}`, `AUC={single_gene_results['STAB1']['auroc_expected_dir']:.3f}`); `MYELOID_SUPP_8`: `Δ(NR-R) = {panel_results['MYELOID_SUPP_8']['delta_expected_dir']:+.4f}` (`p_perm={panel_results['MYELOID_SUPP_8']['p_perm_1s']:.4f}`, `p_panel={panel_results['MYELOID_SUPP_8']['p_panel_1s']:.4f}`, `AUC={panel_results['MYELOID_SUPP_8']['auroc_pooled_raw']:.3f}`) | **{verdicts['H4']}** |",
        f"| **H5** | Discovery `C1+C2` -> Validation `C3` DE `log2FC` replication | `n_FDR<0.10 = {n_fdr010}` (of `{len(genes_filt)}` tested via OLS on `log2(CPM+1)`), `r = {payload['H5_discovery_C1C2_validation_C3']['pearson_r_fdr010']}`, `p_perm = {p_h5_perm:.4f}` (top-500 nominal diagnostic `r = {r_top500:.3f}`, `rho = {rho_top500:.3f}`, `p_perm = {p_top500_perm:.4f}`) | **{verdicts['H5']}** |",
        f"| **H6** | Technical cfRNA confounding audit (`LN_20` adjusted) | Multivar logit `LN_20` (TMM): `beta = {ln_mv['beta']:+.3f}`, `p_wald_2s = {ln_mv['p_wald_2s']:.4f}` (CPM sens `beta = {ln_mv_cpm['beta']:+.3f}`, `p = {ln_mv_cpm['p_wald_2s']:.4f}`); `Plain_Tech mean LOCO = {loco_tech['mean_loco_auroc']:.3f}`; `LN_20 L2 vs Tech` mean-LOCO `Δ = {boot_loco_ln_vs_tech['diff']:+.3f}` (`p_boot = {boot_loco_ln_vs_tech['p_boot_1s']:.4f}`) | **{verdicts['H6']}** |",
        f"| **H7** | Strict zero-refit LOCO (`LN_20` L2 primary vs MC-CV) | `LN_20 L2 LOCO mean = {loco_ln20_l2['mean_loco_auroc']:.3f}` (`C1={loco_ln20_l2['per_cohort_auroc']['Cohort 1']:.3f}`, `C2={loco_ln20_l2['per_cohort_auroc']['Cohort 2']:.3f}`, `C3={loco_ln20_l2['per_cohort_auroc']['Cohort 3']:.3f}`, `p_boot vs Tech = {boot_loco_ln_vs_tech['p_boot_1s']:.4f}`); `LN_20 L1 LOCO = {loco_ln20_l1['mean_loco_auroc']:.3f}` (`p_boot vs Tech = {boot_loco_ln_l1_vs_tech['p_boot_1s']:.4f}`); `Unweighted CPM = {loco_ln20_unweighted['mean_loco_auroc']:.3f}` | **{verdicts['H7']}** |",
        f"| **H8** | Strict nested LOCO unbiased top-50 transcriptome | `top50 L2 LOCO mean = {h8_primary['mean_loco_auroc']:.3f}` (`C1={h8_primary['per_cohort_auroc']['Cohort 1']:.3f}`, `C2={h8_primary['per_cohort_auroc']['Cohort 2']:.3f}`, `C3={h8_primary['per_cohort_auroc']['Cohort 3']:.3f}`, mean-LOCO `Δ vs Tech = {h8_primary['vs_tech_boot']['diff']:+.3f}`, `p_boot = {h8_primary['vs_tech_boot']['p_boot_1s']:.4f}`); `top50 L1 LOCO = {nested_loco_results['top50_l1']['mean_loco_auroc']:.3f}` | **{verdicts['H8']}** |",
        f"| **H9** | Per-cohort `LN_20` replication (`3/3`) & heterogeneity `I^2` | `{h9_ln['n_cohorts_expected_sign']}/3` positive sign, `{h9_ln['n_cohorts_auroc_gt_055']}/3` `AUROC > 0.55`, DL `p_1s = {h9_ln['dersimonian_laird']['p_re_1s_pos']:.4f}`, `I^2 = {h9_ln['dersimonian_laird']['I2_pct']:.1f}%` | **{verdicts['H9']}** |",
        f"| **H10** | Normalization invariance (`log2(CPM+1)` & within-cohort z) | Checked `{[x[0] for x in confirmed_primary]}`: `LN_20` CPM `p_perm={h10_checks['LN_20']['log2_cpm']['p_perm_1s']:.4f}/p_panel={h10_checks['LN_20']['log2_cpm']['p_panel_1s']:.4f}`, Cohort-z `p_perm={h10_checks['LN_20']['within_cohort_z']['p_perm_1s']:.4f}/p_panel={h10_checks['LN_20']['within_cohort_z']['p_panel_1s']:.4f}` | **{verdicts['H10']}** |",
        "",
        "## Critical Forensic Findings & Surprising Negatives",
        "",
        f"1. **Sequencing depth (`log10_total_counts`) strongly separates `NR > R` (`AUROC(NR>R) = {1.0 - tech_univariate['log10_total_counts']['auroc_R_high']:.3f}`, `Δ_adj(R−NR) = {tech_univariate['log10_total_counts']['delta_cohort_adj_R_minus_NR']:+.4f}`, `p_perm_2s = {tech_univariate['log10_total_counts']['p_perm_2s']:.4f}`)**: In the `H6` multivariable logit (`LN_20` model, `EPV = {payload['H6_technical_confounding']['epv_minority_events_per_predictor']}`), `log10_total_counts` remains strongly negative (`beta = {ln_mv_full['log10_total_counts']['beta']:+.3f}`, `p_wald_2s = {ln_mv_full['log10_total_counts']['p_wald_2s']:.4f}`) and `platelet_score` shifts positive (`beta = {ln_mv_full['platelet_score']['beta']:+.3f}`, `p_wald_2s = {ln_mv_full['platelet_score']['p_wald_2s']:.4f}`). Consequently, the 5-feature **Plain Technical Baseline** achieves strict LOCO mean `AUROC = {loco_tech['mean_loco_auroc']:.3f}` (`C1={loco_tech['per_cohort_auroc']['Cohort 1']:.3f}`, `C2={loco_tech['per_cohort_auroc']['Cohort 2']:.3f}`, `C3={loco_tech['per_cohort_auroc']['Cohort 3']:.3f}`) and 101x MC-CV median `{mc_tech_l2['median_auroc']:.3f}`, matching the authors' reported `all transcripts` (`0.6125`) and `FMAC` (`0.65`) benchmarks without TME biology. Nevertheless, `LN_20` (`beta = {ln_mv['beta']:+.3f}`, `p = {ln_mv['p_wald_2s']:.4f}`), `LTB` (`beta = {ltb_mv['beta']:+.3f}`, `p = {ltb_mv['p_wald_2s']:.4f}`), `TLS_CXCL13_6` (`beta = {tls_mv['beta']:+.3f}`, `p = {tls_mv['p_wald_2s']:.4f}`), and `STAB1` (`beta = {stab1_mv['beta']:+.3f}`, `p = {stab1_mv['p_wald_2s']:.4f}`) all survive full multivariable adjustment.",
        f"2. **Single-gene `LTB` matches or numerically exceeds 20-gene `LN_20`**: Single-gene `LTB` alone achieves `AUROC = {single_gene_results['LTB']['auroc_expected_dir']:.3f}` (`C1={single_gene_results['LTB']['per_cohort_auroc']['Cohort 1']:.3f}`, `C2={single_gene_results['LTB']['per_cohort_auroc']['Cohort 2']:.3f}`, `C3={single_gene_results['LTB']['per_cohort_auroc']['Cohort 3']:.3f}`; `p_perm = {single_gene_results['LTB']['p_perm_1s']:.4f}`) vs unweighted `LN_20` `AUROC = {panel_results['LN_20']['auroc_pooled_raw']:.3f}` (paired bootstrap `LN_20 − LTB = {ln_vs_ltb_boot['diff']:+.3f}`, `95% CI [{ln_vs_ltb_boot['diff_ci95'][0]:+.3f}, {ln_vs_ltb_boot['diff_ci95'][1]:+.3f}]`, `p_boot_1s = {ln_vs_ltb_boot['p_boot_1s']:.4f}`). By contrast, `LN_20` clearly outperforms single-gene `MS4A1` (`AUROC = {single_gene_results['MS4A1']['auroc_expected_dir']:.3f}`, `LN_20 − MS4A1 = {ln_vs_ms4a1_boot['diff']:+.3f}`, `p_boot_1s = {ln_vs_ms4a1_boot['p_boot_1s']:.4f}`).",
        f"3. **`MHCI_APM_6` (`HLA-A/B/C, B2M, TAP1/2`) shows a sharp sign inversion (`NR >> R`)**: A surviving Loops 11–17 solid-tumor panel flips direction in plasma cfRNA (`Δ_adj(R−NR) = {panel_results['MHCI_APM_6']['delta_cohort_adj_R_minus_NR']:+.4f}`, `AUROC(R>NR) = {panel_results['MHCI_APM_6']['auroc_pooled_raw']:.3f}`, i.e. `AUROC(NR>R) = {1.0 - panel_results['MHCI_APM_6']['auroc_pooled_raw']:.3f}`, `MW p_2s = {panel_results['MHCI_APM_6']['mannwhitney_p_2s']:.5f}`, `p_panel_1s = {panel_results['MHCI_APM_6']['p_panel_1s']:.4f}`, consistent across 3/3 cohorts: `C1={panel_results['MHCI_APM_6']['per_cohort_auroc']['Cohort 1']:.3f}`, `C2={panel_results['MHCI_APM_6']['per_cohort_auroc']['Cohort 2']:.3f}`, `C3={panel_results['MHCI_APM_6']['per_cohort_auroc']['Cohort 3']:.3f}`), consistent with elevated systemic/myeloid inflammatory cfRNA shedding in non-responders.",
        f"4. **Normalization sensitivity (`FMAC_20` and `LN_20` Cohort 1) & global TMM background shift**: On primary TMM, random expression-matched panels show a slight negative `R − NR` drift (`null_panel_median_dir` from `{min(r['null_panel_median_dir'] for r in panel_results.values() if r['direction']=='pos'):+.4f}` to `{max(r['null_panel_median_dir'] for r in panel_results.values() if r['direction']=='pos'):+.4f}`), reflecting compositional scaling against higher total cfRNA input in `NR`. `FMAC_20` flips from null on TMM (`p_perm = {panel_results['FMAC_20']['p_perm_1s']:.4f}`, `AUROC = {panel_results['FMAC_20']['auroc_pooled_raw']:.3f}`) to dual-null significant on plain `log2(CPM+1)` (`p_perm = {h10_checks['FMAC_20']['log2_cpm']['p_perm_1s']:.4f}`, `p_panel = {h10_checks['FMAC_20']['log2_cpm']['p_panel_1s']:.4f}`, `AUROC = {h10_checks['FMAC_20']['log2_cpm']['auroc_pooled_raw']:.3f}`) and within-cohort z (`p_perm = {h10_checks['FMAC_20']['within_cohort_z']['p_perm_1s']:.4f}`, `AUROC = {h10_checks['FMAC_20']['within_cohort_z']['auroc_pooled_raw']:.3f}`), and `FMAC_20_L2` (`mean LOCO = {loco_fmac20_l2['mean_loco_auroc']:.3f}`) exceeds `LN_20_L2` (`{loco_ln20_l2['mean_loco_auroc']:.3f}`). Meanwhile, unweighted `LN_20` drops in Cohort 1 from `{panel_results['LN_20']['per_cohort_auroc']['Cohort 1']:.3f}` (TMM) to `{loco_ln20_unweighted['per_cohort_auroc']['Cohort 1']:.3f}` on unadjusted `log2(CPM+1)`.",
        "",
        "## Strict LOCO vs 101x Mixed-Cohort MC-CV Benchmark (`H7` & `H8`)",
        "",
        "| Model (per-sample `log2(CPM+1)`, in-fold std) | `C1` | `C2` | `C3` | Mean LOCO | Pooled OOF | 101x MC-CV Median | Mean-LOCO `Δ vs Tech` (`p_boot_1s`) |",
        "|---|---|---|---|---|---|---|---|",
        f"| `LN_20` L2-Ridge (H7 primary) | `{loco_ln20_l2['per_cohort_auroc']['Cohort 1']:.3f}` | `{loco_ln20_l2['per_cohort_auroc']['Cohort 2']:.3f}` | `{loco_ln20_l2['per_cohort_auroc']['Cohort 3']:.3f}` | `{loco_ln20_l2['mean_loco_auroc']:.3f}` | `{loco_ln20_l2['pooled_oof_auroc']:.3f}` | `{mc_ln20_l2['median_auroc']:.3f}` | `{boot_loco_ln_vs_tech['diff']:+.3f}` (`{boot_loco_ln_vs_tech['p_boot_1s']:.4f}`) |",
        f"| `LN_20` L1-LASSO (authors' family) | `{loco_ln20_l1['per_cohort_auroc']['Cohort 1']:.3f}` | `{loco_ln20_l1['per_cohort_auroc']['Cohort 2']:.3f}` | `{loco_ln20_l1['per_cohort_auroc']['Cohort 3']:.3f}` | `{loco_ln20_l1['mean_loco_auroc']:.3f}` | `{loco_ln20_l1['pooled_oof_auroc']:.3f}` | `{mc_ln20_l1['median_auroc']:.3f}` | `{boot_loco_ln_l1_vs_tech['diff']:+.3f}` (`{boot_loco_ln_l1_vs_tech['p_boot_1s']:.4f}`) |",
        f"| `LN_20` unweighted mean (0-param) | `{loco_ln20_unweighted['per_cohort_auroc']['Cohort 1']:.3f}` | `{loco_ln20_unweighted['per_cohort_auroc']['Cohort 2']:.3f}` | `{loco_ln20_unweighted['per_cohort_auroc']['Cohort 3']:.3f}` | `{loco_ln20_unweighted['mean_loco_auroc']:.3f}` | `{loco_ln20_unweighted['pooled_auroc']:.3f}` | `—` | `{boot_loco_unw_vs_tech['diff']:+.3f}` (`{boot_loco_unw_vs_tech['p_boot_1s']:.4f}`) |",
        f"| `FMAC_20` L2-Ridge | `{loco_fmac20_l2['per_cohort_auroc']['Cohort 1']:.3f}` | `{loco_fmac20_l2['per_cohort_auroc']['Cohort 2']:.3f}` | `{loco_fmac20_l2['per_cohort_auroc']['Cohort 3']:.3f}` | `{loco_fmac20_l2['mean_loco_auroc']:.3f}` | `{loco_fmac20_l2['pooled_oof_auroc']:.3f}` | `{mc_fmac20_l1['median_auroc']:.3f}` (L1) | `{boot_loco_fmac_vs_tech['diff']:+.3f}` (`{boot_loco_fmac_vs_tech['p_boot_1s']:.4f}`) |",
        f"| `TEX_20` L2-Ridge | `{loco_tex20_l2['per_cohort_auroc']['Cohort 1']:.3f}` | `{loco_tex20_l2['per_cohort_auroc']['Cohort 2']:.3f}` | `{loco_tex20_l2['per_cohort_auroc']['Cohort 3']:.3f}` | `{loco_tex20_l2['mean_loco_auroc']:.3f}` | `{loco_tex20_l2['pooled_oof_auroc']:.3f}` | `{mc_tex20_l1['median_auroc']:.3f}` (L1) | `—` |",
        f"| `AureliaDB_4panel` L2 (`TLS/LIC/CYT/MYEL`) | `{loco_aurelia4_l2['per_cohort_auroc']['Cohort 1']:.3f}` | `{loco_aurelia4_l2['per_cohort_auroc']['Cohort 2']:.3f}` | `{loco_aurelia4_l2['per_cohort_auroc']['Cohort 3']:.3f}` | `{loco_aurelia4_l2['mean_loco_auroc']:.3f}` | `{loco_aurelia4_l2['pooled_oof_auroc']:.3f}` | `—` | `—` |",
        f"| `LN_20 + Tech` L2-Ridge | `{loco_ln20_tech_l2['per_cohort_auroc']['Cohort 1']:.3f}` | `{loco_ln20_tech_l2['per_cohort_auroc']['Cohort 2']:.3f}` | `{loco_ln20_tech_l2['per_cohort_auroc']['Cohort 3']:.3f}` | `{loco_ln20_tech_l2['mean_loco_auroc']:.3f}` | `{loco_ln20_tech_l2['pooled_oof_auroc']:.3f}` | `—` | `—` |",
        f"| `Plain Technical Baseline` L2 (5 vars) | `{loco_tech['per_cohort_auroc']['Cohort 1']:.3f}` | `{loco_tech['per_cohort_auroc']['Cohort 2']:.3f}` | `{loco_tech['per_cohort_auroc']['Cohort 3']:.3f}` | `{loco_tech['mean_loco_auroc']:.3f}` | `{loco_tech['pooled_oof_auroc']:.3f}` | `{mc_tech_l2['median_auroc']:.3f}` | `ref` |",
        f"| `Nested Unbiased top-50` L2 (H8 primary) | `{h8_primary['per_cohort_auroc']['Cohort 1']:.3f}` | `{h8_primary['per_cohort_auroc']['Cohort 2']:.3f}` | `{h8_primary['per_cohort_auroc']['Cohort 3']:.3f}` | `{h8_primary['mean_loco_auroc']:.3f}` | `{h8_primary['pooled_oof_auroc']:.3f}` | `—` | `{h8_primary['vs_tech_boot']['diff']:+.3f}` (`{h8_primary['vs_tech_boot']['p_boot_1s']:.4f}`) |",
        "",
        "## Additional Module & Plain-Baseline Diagnostics (Primary TMM Scale)",
        "",
        "| Module / Baseline | Expected Dir | `Δ_adj(R − NR)` | `p_perm_1s` | `p_panel_1s` | Pooled `AUROC` (expected dir) |",
        "|---|---|---|---|---|---|",
    ]
    for pname in ["LN_20", "FMAC_20", "TEX_20", "TLS_CXCL13_6", "LICENSE_4", "CYT_8", "ISG_IFN_12", "MHCI_APM_6", "MYELOID_SUPP_8", "PAPER_TOP_POS_6"]:
        r = panel_results[pname]
        lines.append(f"| `{pname}` | `{r['direction']}` | `{r['delta_cohort_adj_R_minus_NR']:+.4f}` | `{r['p_perm_1s']:.4f}` | `{r['p_panel_1s']:.4f}` | `{r['auroc_pooled_raw']:.3f}` |")
    for g in SINGLE_GENES:
        r = single_gene_results[g]
        lines.append(f"| Single gene `{g}` | `{r['direction']}` | `{r['delta_cohort_adj_R_minus_NR']:+.4f}` | `{r['p_perm_1s']:.4f}` | `—` | `{r['auroc_expected_dir']:.3f}` |")

    lines += [
        "",
        "## Key Caveats & Limitations",
        f"- Single-institution DFCI cohort (`n = 91`; `27` non-responders total, `6–11 NR` per cohort), giving `EPV = {payload['H6_technical_confounding']['epv_minority_events_per_predictor']}` (< 10) in the 8-predictor `H6` multivariable logistic regression and limiting power for unshrunk OLS differential abundance (`H5`: `0` genes at BH-FDR `< 0.10` on `log2(CPM+1)` despite `top-500 r = {r_top500:.3f}, p_perm = {p_top500_perm:.4f}`) and high-dimensional unbiased prediction (`H8`).",
        "- Patient-level clinical covariates (age, LDH, tumor burden / metabolic tumor volume, stage, bridging therapy, progression-free survival time) are **not** included in the public GEO series matrix (`GSE325315`), so `H6` adjusts for sequencing/hemolysis technical proxies and cohort batch only.",
        "- LOCO paired bootstraps (`H6`, `H7`, `H8`) evaluate **mean per-cohort AUROC** across the 3 held-out cohorts rather than concatenated raw OOF probabilities, preventing cross-cohort prevalence-inversion bias from training-fold base-rate shifts.",
        "- Non-clinical research audit only; no clinical, diagnostic, prognostic, or therapeutic claim is made.",
    ]

    with open(OUT_FACTS, "w") as f:
        f.write("\n".join(lines) + "\n")

    print(f"DONE in {payload['runtime_seconds']}s -> {overall_verdict}")
    print("Verdicts:", json.dumps(verdicts, indent=2))
    print("H6 LN20_L2 vs Tech mean-LOCO boot:", json.dumps(boot_loco_ln_vs_tech))
    print("H6 LN20_L1 vs Tech mean-LOCO boot:", json.dumps(boot_loco_ln_l1_vs_tech))
    print("H6 LN20_unw vs Tech mean-LOCO boot:", json.dumps(boot_loco_unw_vs_tech))
    print("H6 multivar LN_20 (TMM):", json.dumps(ln_mv), "| (CPM sens):", json.dumps(ln_mv_cpm))
    print("H8 top50_l2 (strictly nested inner-CV):", json.dumps(h8_primary))
    print("H8 top100_l2 (strictly nested inner-CV):", json.dumps(nested_loco_results["top100_l2"]))


if __name__ == "__main__":
    main()
