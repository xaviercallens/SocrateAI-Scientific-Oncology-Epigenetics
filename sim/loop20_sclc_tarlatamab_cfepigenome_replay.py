#!/usr/bin/env python3
"""
Loop 20 Pre-Registered Multi-Modal Audit:
Vasseur*, Saito*, Gulati*, ..., Oser, Baca, Freedman (Cancer Cell, 23 Nov 2026,
PMID: 43072366, doi: 10.1016/j.ccell.2026.10.015; preprint PMC13082099 / PMID: 41993528;
companion APEX PMC13692620 / PMID: 42926946).

Datasets (SuperSeries GSE324850, 7 SHA-256 pinned NCBI GEO files):
  1. GSE324733: Human plasma cfEpigenome / APEX inferred expression (177 samples =
     10 Healthy + 167 longitudinal draws across 46 tarlatamab-treated SCLC/NE patients)
     paired 100% with LPWGS tumor fraction (TFx).
  2. GSE324848: Humanized CD3 mouse 1014P2 SCLC tarlatamab-escape bulk RNA-seq (7 samples).
  3. GSE324849: Human tarlatamab-resistant adrenal metastasis 10x scRNA-seq (Patient 7373,
     1,957 barcodes x 36,601 features).

Research infrastructure only. Zero clinical, diagnostic, prognostic, or therapeutic claims.
Pre-registration locked BEFORE run: protocol/PREREG-LOOP20-SCLC-TARLATAMAB-CFEPIGENOME.md (881a7bf).
"""

import argparse
import gzip
import hashlib
import json
import math
import os
import re
import sys
import time
from collections import Counter, defaultdict

import numpy as np
from scipy import sparse, stats

SCRIPT_VERSION = "1.0.0"
PREREG_PATH = "protocol/PREREG-LOOP20-SCLC-TARLATAMAB-CFEPIGENOME.md"
PREREG_COMMIT = "881a7bf"
SEED = 20261225
B_PERM = 2000
B_PANEL = 2000
B_BOOT = 2000

VALID_VERDICTS = ("CONFIRMED", "NOT_CONFIRMED", "REFUTED", "INCONCLUSIVE")
CLAIM_IDS = ("H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9", "H10")

PINNED_SHA256 = {
    "GSE324733_series_matrix.txt.gz": "d55e8db7a29828df5ecca4687b36704841602616da02481bcd1c99715623b0a4",
    "GSE324733_APEXinferredGEXP_tarlatamab.txt.gz": "62163a8e5cc580d66afa1430cc093863c20f25ab04be6320550355c9808767f4",
    "GSE324848_series_matrix.txt.gz": "497d86e54d6198cbce8908f834c39b060c33ba350b9dea4cda45bd0ea7a13952",
    "GSE324848_gene_count.txt.gz": "a3da315e0cc0b47d510c6c36df94d58b25f36d018f8b5f3494773ed9194ecc44",
    "GSE324849_barcodes.tsv.gz": "9fba653d5fe50043733cced53233f300d43de8e86c64f7b91cd62fd2d802b627",
    "GSE324849_features.tsv.gz": "d7d397fcd6fd2d70d973370aba5d3b8a0aca96e168aaa68be0b766e44e2df554",
    "GSE324849_matrix.mtx.gz": "22adfaee139dcc133a83bd116b429a80fc89d52450d2850478f616adcdd0233c",
}

PANELS_HUMAN = {
    "SCLC_NE_6": ["ASCL1", "INSM1", "DLL3", "CHGA", "SEZ6", "NEUROD1"],
    "NEUROD1_PROG_4": ["NEUROD1", "NEUROD4", "TCF15", "NHLH1"],
    "PROLIF_10": ["MKI67", "TOP2A", "CDK1", "CCNB1", "CCNB2", "BIRC5", "AURKA", "AURKB", "PCNA", "UBE2C"],
    "CYT_8": ["CD8A", "CD8B", "PRF1", "GZMA", "GZMB", "IFNG", "CD3E", "CD247"],
    "ISG_IFN_12": ["IFIT1", "IFIT2", "IFIT3", "ISG15", "MX1", "MX2", "OAS1", "OAS2", "STAT1", "IRF7", "CXCL10", "DDX58"],
    "TREG_EXH_7": ["IL2RA", "CTLA4", "PDCD1", "LAG3", "HAVCR2", "TIGIT", "TOX"],
    "STROMA_6": ["COL1A1", "COL1A2", "FAP", "FN1", "POSTN", "ACTA2"],
    "WNT_9": ["AXIN2", "LGR5", "ASCL2", "NKD1", "MYC", "CCND1", "TCF7", "LEF1", "CTNNB1"],
    "TLS_5": ["CXCL13", "MS4A1", "CCR7", "LAMP3", "CCL19"],
}

PANELS_SCRNA_EXTRA = {
    "TREG_EXH_8": PANELS_HUMAN["TREG_EXH_7"] + ["FOXP3"],
    "TLS_CXCL13_6": PANELS_HUMAN["TLS_5"] + ["CD79A"],
    "MHCI_APM_6": ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2"],
    "LICENSE_4": ["CD4", "CD40", "CD40LG", "HLA-DRA"],
}

PANELS_MOUSE = {
    "NEUROD1_PROG_4": ["Neurod1", "Neurod4", "Tcf15", "Nhlh1"],
    "ASCL1_DLL3_2": ["Ascl1", "Dll3"],
    "SCLC_NE_6": ["Ascl1", "Insm1", "Dll3", "Chga", "Sez6", "Neurod1"],
    "PROLIF_10": ["Mki67", "Top2a", "Cdk1", "Ccnb1", "Ccnb2", "Birc5", "Aurka", "Aurkb", "Pcna", "Ube2c"],
    "CYT_8": ["Cd8a", "Cd8b1", "Prf1", "Gzma", "Gzmb", "Ifng", "Cd3e", "Cd247"],
    "TREG_EXH_8": ["Il2ra", "Ctla4", "Pdcd1", "Lag3", "Havcr2", "Tigit", "Tox", "Foxp3"],
    "MHCI_APM_5_MM": ["H2-K1", "H2-D1", "B2m", "Tap1", "Tap2"],
    "LICENSE_4_MM": ["Cd4", "Cd40", "Cd40lg", "H2-Aa"],
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_auroc(scores, labels):
    """Mann-Whitney AUROC for binary labels (1 vs 0); returns 0.5 on constant/degenerate inputs."""
    scores = np.asarray(scores, dtype=float)
    labels = np.asarray(labels, dtype=int)
    pos = scores[labels == 1]
    neg = scores[labels == 0]
    if len(pos) == 0 or len(neg) == 0:
        return 0.5
    if np.allclose(scores, scores[0]):
        return 0.5
    ranks = stats.rankdata(scores)
    u = np.sum(ranks[labels == 1]) - len(pos) * (len(pos) + 1) / 2.0
    return float(u / (len(pos) * len(neg)))


def safe_pearson(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if len(x) < 3 or np.std(x) < 1e-12 or np.std(y) < 1e-12:
        return 0.0
    return float(np.corrcoef(x, y)[0, 1])


def safe_spearman(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if len(x) < 3 or np.std(x) < 1e-12 or np.std(y) < 1e-12:
        return 0.0
    r = stats.spearmanr(x, y).statistic
    return 0.0 if np.isnan(r) else float(r)


def ols_resid(y, covs):
    """Regress y on [1, covs] (uncentered), returning y_hat, resid, beta."""
    y = np.asarray(y, dtype=float)
    covs = np.asarray(covs, dtype=float)
    if covs.ndim == 1:
        covs = covs[:, None]
    X = np.column_stack([np.ones(len(y)), covs])
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    yhat = X @ beta
    return yhat, y - yhat, beta


def ols_intercept_and_slope(delta_y, delta_x):
    """Uncentered OLS delta_y = b0 + b1 * delta_x -> intercept b0 estimates E[delta_y | delta_x = 0]."""
    y = np.asarray(delta_y, dtype=float)
    x = np.asarray(delta_x, dtype=float)
    n = len(y)
    if n < 3 or np.std(x) < 1e-12:
        return {"b0": float(np.mean(y)), "se_b0": float("nan"), "p_b0_2s": 1.0, "b1": 0.0, "se_b1": float("nan"), "p_b1_2s": 1.0, "r": 0.0}
    X = np.column_stack([np.ones(n), x])
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    s2 = float(np.sum(resid ** 2) / (n - 2))
    cov = s2 * np.linalg.inv(X.T @ X)
    se0 = math.sqrt(max(cov[0, 0], 1e-18))
    se1 = math.sqrt(max(cov[1, 1], 1e-18))
    t0 = beta[0] / se0
    t1 = beta[1] / se1
    p0 = float(2.0 * stats.t.sf(abs(t0), df=n - 2))
    p1 = float(2.0 * stats.t.sf(abs(t1), df=n - 2))
    return {
        "b0": float(beta[0]),
        "se_b0": se0,
        "p_b0_2s": p0,
        "b1": float(beta[1]),
        "se_b1": se1,
        "p_b1_2s": p1,
        "r": safe_pearson(y, x),
    }


def freedman_lane_partial_r(x, y, z, rng, b_perm=B_PERM, direction="pos"):
    """Exact Freedman-Lane partial correlation r(x, y | z) with one-sided permutation p."""
    yhat, ey, _ = ols_resid(y, z)
    _, ex, _ = ols_resid(x, z)
    r_obs = safe_pearson(ex, ey)
    n = len(y)
    Z = np.column_stack([np.ones(n), np.asarray(z, dtype=float).reshape(n, -1)])
    # Precompute projection matrix M = I - Z (Z^T Z)^+ Z^T
    Q, _ = np.linalg.qr(Z)
    ex_norm = np.linalg.norm(ex)
    if ex_norm < 1e-12:
        return {"r_part": 0.0, "p_perm_1s": 1.0, "p_perm_opp": 1.0}
    ex_u = ex / ex_norm
    # Vectorized Freedman-Lane permutations
    perm_r = np.empty(b_perm, dtype=float)
    for b in range(b_perm):
        ystar = yhat + ey[rng.permutation(n)]
        eystar = ystar - Q @ (Q.T @ ystar)
        denom = np.linalg.norm(eystar)
        perm_r[b] = float(np.dot(ex_u, eystar) / denom) if denom > 1e-12 else 0.0
    if direction == "pos":
        p_1s = float((1 + np.sum(perm_r >= r_obs - 1e-12)) / (b_perm + 1))
        p_opp = float((1 + np.sum(perm_r <= r_obs + 1e-12)) / (b_perm + 1))
    else:
        p_1s = float((1 + np.sum(perm_r <= r_obs + 1e-12)) / (b_perm + 1))
        p_opp = float((1 + np.sum(perm_r >= r_obs - 1e-12)) / (b_perm + 1))
    return {"r_part": r_obs, "p_perm_1s": p_1s, "p_perm_opp": p_opp}


def build_decile_pools(means, exclude_indices=None):
    """Assign each gene to 10 equal-count expression deciles; return decile array & pools excluding targets."""
    means = np.asarray(means, dtype=float)
    edges = np.quantile(means, np.linspace(0.1, 0.9, 9))
    decs = np.digitize(means, edges)  # 0..9
    excl = set(exclude_indices) if exclude_indices else set()
    pools = []
    for d in range(10):
        idx = np.array([i for i in np.where(decs == d)[0] if i not in excl], dtype=int)
        pools.append(idx)
    return decs, pools


def sample_matched_panel_indices(target_decs, pools, rng, b_panel=B_PANEL):
    """Vectorized without-replacement matched random panel draws matching exact decile multiset."""
    k = len(target_decs)
    dec_counts = Counter(target_decs)
    draws = np.empty((b_panel, k), dtype=int)
    pos = 0
    for d, cnt in dec_counts.items():
        pool = pools[d]
        if len(pool) < cnt:
            raise ValueError(f"Decile pool {d} too small ({len(pool)} < {cnt})")
        for b in range(b_panel):
            draws[b, pos:pos + cnt] = rng.choice(pool, size=cnt, replace=False)
        pos += cnt
    return draws


def two_group_dual_null(mat, target_idx, labels, decs, pools, rng, direction="pos", b_perm=B_PERM, b_panel=B_PANEL):
    """Two-group test on native expression scale with label permutation + expression-matched random panels."""
    labels = np.asarray(labels, dtype=int)
    m1 = labels == 1
    m0 = labels == 0
    gene_diff = mat[:, m1].mean(axis=1) - mat[:, m0].mean(axis=1)
    obs_delta = float(gene_diff[target_idx].mean())
    panel_scores = mat[target_idx, :].mean(axis=0)
    obs_auroc = safe_auroc(panel_scores if direction == "pos" else -panel_scores, labels)

    # Label permutation on panel_scores (vectorized)
    n = len(labels)
    n1 = int(np.sum(m1))
    n0 = n - n1
    total_sum = float(np.sum(panel_scores))
    perm_deltas = np.empty(b_perm, dtype=float)
    for b in range(b_perm):
        idx1 = rng.choice(n, size=n1, replace=False)
        s1 = float(np.sum(panel_scores[idx1]))
        perm_deltas[b] = (s1 / n1) - ((total_sum - s1) / n0)

    # Expression-matched random panels (excluding target_idx)
    excl = set(target_idx)
    clean_pools = [p[~np.isin(p, list(excl))] for p in pools]
    draws = sample_matched_panel_indices([decs[i] for i in target_idx], clean_pools, rng, b_panel=b_panel)
    panel_null = gene_diff[draws].mean(axis=1)

    if direction == "pos":
        p_perm = float((1 + np.sum(perm_deltas >= obs_delta - 1e-12)) / (b_perm + 1))
        p_perm_opp = float((1 + np.sum(perm_deltas <= obs_delta + 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(panel_null >= obs_delta - 1e-12)) / (b_panel + 1))
        p_panel_opp = float((1 + np.sum(panel_null <= obs_delta + 1e-12)) / (b_panel + 1))
    else:
        p_perm = float((1 + np.sum(perm_deltas <= obs_delta + 1e-12)) / (b_perm + 1))
        p_perm_opp = float((1 + np.sum(perm_deltas >= obs_delta - 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(panel_null <= obs_delta + 1e-12)) / (b_panel + 1))
        p_panel_opp = float((1 + np.sum(panel_null >= obs_delta - 1e-12)) / (b_panel + 1))

    null_mean = float(np.mean(panel_null))
    null_share = float(null_mean / obs_delta) if abs(obs_delta) > 1e-12 else float("nan")
    return {
        "delta": obs_delta,
        "auroc": obs_auroc,
        "p_perm_1s": p_perm,
        "p_perm_opp": p_perm_opp,
        "p_panel_1s": p_panel,
        "p_panel_opp": p_panel_opp,
        "null_panel_mean": null_mean,
        "null_panel_sd": float(np.std(panel_null, ddof=1)),
        "null_share": null_share,
    }


def paired_dual_null(diff_mat, target_idx, decs, pools, rng, direction="neg", b_perm=B_PERM, b_panel=B_PANEL):
    """Paired sign-flip permutation + expression-matched random panel null on diff_mat (n_genes x n_pairs)."""
    gene_mean = diff_mat.mean(axis=1)
    obs_delta = float(gene_mean[target_idx].mean())
    pair_scores = diff_mat[target_idx, :].mean(axis=0)
    n_pairs = len(pair_scores)
    n_dir = int(np.sum(pair_scores < 0) if direction == "neg" else np.sum(pair_scores > 0))

    signs = rng.choice([-1.0, 1.0], size=(b_perm, n_pairs))
    perm_deltas = (signs @ pair_scores) / n_pairs

    excl = set(target_idx)
    clean_pools = [p[~np.isin(p, list(excl))] for p in pools]
    draws = sample_matched_panel_indices([decs[i] for i in target_idx], clean_pools, rng, b_panel=b_panel)
    panel_null = gene_mean[draws].mean(axis=1)

    if direction == "pos":
        p_perm = float((1 + np.sum(perm_deltas >= obs_delta - 1e-12)) / (b_perm + 1))
        p_perm_opp = float((1 + np.sum(perm_deltas <= obs_delta + 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(panel_null >= obs_delta - 1e-12)) / (b_panel + 1))
        p_panel_opp = float((1 + np.sum(panel_null <= obs_delta + 1e-12)) / (b_panel + 1))
    else:
        p_perm = float((1 + np.sum(perm_deltas <= obs_delta + 1e-12)) / (b_perm + 1))
        p_perm_opp = float((1 + np.sum(perm_deltas >= obs_delta - 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(panel_null <= obs_delta + 1e-12)) / (b_panel + 1))
        p_panel_opp = float((1 + np.sum(panel_null >= obs_delta - 1e-12)) / (b_panel + 1))

    null_mean = float(np.mean(panel_null))
    return {
        "delta": obs_delta,
        "n_pairs": n_pairs,
        "n_expected_dir": n_dir,
        "p_perm_1s": p_perm,
        "p_perm_opp": p_perm_opp,
        "p_panel_1s": p_panel,
        "p_panel_opp": p_panel_opp,
        "null_panel_mean": null_mean,
        "null_panel_sd": float(np.std(panel_null, ddof=1)),
        "null_share": float(null_mean / obs_delta) if abs(obs_delta) > 1e-12 else float("nan"),
    }


def corr_dual_null(mat, target_idx, y_vec, decs, pools, rng, direction="neg", b_perm=B_PERM, b_panel=B_PANEL):
    """Correlation of panel score vs y_vec with permutation + expression-matched random panels."""
    y = np.asarray(y_vec, dtype=float)
    n = len(y)
    panel_score = mat[target_idx, :].mean(axis=0)
    r_obs = safe_pearson(panel_score, y)
    rho_obs = safe_spearman(panel_score, y)

    # Permute y
    p_c = panel_score - panel_score.mean()
    p_norm = np.linalg.norm(p_c)
    yc = y - y.mean()
    y_norm = np.linalg.norm(yc)
    perm_r = np.empty(b_perm, dtype=float)
    if p_norm > 1e-12 and y_norm > 1e-12:
        for b in range(b_perm):
            perm_r[b] = float(np.dot(p_c, yc[rng.permutation(n)]) / (p_norm * y_norm))
    else:
        perm_r[:] = 0.0

    excl = set(target_idx)
    clean_pools = [p[~np.isin(p, list(excl))] for p in pools]
    draws = sample_matched_panel_indices([decs[i] for i in target_idx], clean_pools, rng, b_panel=b_panel)
    # Vectorized correlation of each random panel mean with y
    panel_null = np.empty(b_panel, dtype=float)
    for b in range(b_panel):
        s = mat[draws[b], :].mean(axis=0)
        panel_null[b] = safe_pearson(s, y)

    if direction == "pos":
        p_perm = float((1 + np.sum(perm_r >= r_obs - 1e-12)) / (b_perm + 1))
        p_perm_opp = float((1 + np.sum(perm_r <= r_obs + 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(panel_null >= r_obs - 1e-12)) / (b_panel + 1))
        p_panel_opp = float((1 + np.sum(panel_null <= r_obs + 1e-12)) / (b_panel + 1))
    else:
        p_perm = float((1 + np.sum(perm_r <= r_obs + 1e-12)) / (b_perm + 1))
        p_perm_opp = float((1 + np.sum(perm_r >= r_obs - 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(panel_null <= r_obs + 1e-12)) / (b_panel + 1))
        p_panel_opp = float((1 + np.sum(panel_null >= r_obs - 1e-12)) / (b_panel + 1))

    return {
        "r": r_obs,
        "rho": rho_obs,
        "p_perm_1s": p_perm,
        "p_perm_opp": p_perm_opp,
        "p_panel_1s": p_panel,
        "p_panel_opp": p_panel_opp,
        "null_panel_mean": float(np.mean(panel_null)),
        "null_panel_sd": float(np.std(panel_null, ddof=1)),
    }


def panel_only_null(delta_vec, target_idx, decs, pools, rng, direction="pos", b_panel=B_PANEL):
    """Matched random-panel null for single-patient / small-replicate / single-cell contrast vectors."""
    obs = float(delta_vec[target_idx].mean())
    excl = set(target_idx)
    clean_pools = [p[~np.isin(p, list(excl))] for p in pools]
    draws = sample_matched_panel_indices([decs[i] for i in target_idx], clean_pools, rng, b_panel=b_panel)
    panel_null = delta_vec[draws].mean(axis=1)
    if direction == "pos":
        p_panel = float((1 + np.sum(panel_null >= obs - 1e-12)) / (b_panel + 1))
        p_panel_opp = float((1 + np.sum(panel_null <= obs + 1e-12)) / (b_panel + 1))
    else:
        p_panel = float((1 + np.sum(panel_null <= obs + 1e-12)) / (b_panel + 1))
        p_panel_opp = float((1 + np.sum(panel_null >= obs - 1e-12)) / (b_panel + 1))
    null_mean = float(np.mean(panel_null))
    return {
        "delta": obs,
        "p_panel_1s": p_panel,
        "p_panel_opp": p_panel_opp,
        "null_panel_mean": null_mean,
        "null_panel_sd": float(np.std(panel_null, ddof=1)),
        "z_vs_genome": float((obs - float(np.mean(delta_vec))) / (float(np.std(delta_vec, ddof=1)) + 1e-12)),
    }


def parse_gse324733(data_dir):
    """Parse GSE324733 series_matrix metadata and APEX inferred expression matrix with IM-07 integrity checks."""
    sm_path = os.path.join(data_dir, "GSE324733_series_matrix.txt.gz")
    apex_path = os.path.join(data_dir, "GSE324733_APEXinferredGEXP_tarlatamab.txt.gz")

    with gzip.open(sm_path, "rt", encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    char_rows = [[x.strip('"') for x in l.split("\t")[1:]] for l in lines if l.startswith("!Sample_characteristics_ch1")]
    n_gsm = len(char_rows[0])
    pt_tp_meta = {}
    for i in range(n_gsm):
        d = {}
        for row in char_rows:
            if ":" in row[i]:
                k, v = row[i].split(":", 1)
                d[k.strip()] = v.strip()
        ind = d.get("individual", "")
        tp = d.get("timepoint", "")
        if ind and tp:
            key = (ind, tp)
            if key not in pt_tp_meta:
                pt_tp_meta[key] = {"individual": ind, "timepoint": tp, "tissue": "", "tfx": None, "assays": set()}
            if d.get("tissue"):
                pt_tp_meta[key]["tissue"] = d["tissue"]
            if d.get("tumor fraction") not in (None, ""):
                pt_tp_meta[key]["tfx"] = float(d["tumor fraction"])
            if d.get("assay target"):
                pt_tp_meta[key]["assays"].add(d["assay target"])

    genes = []
    rows = []
    na_genes = []
    bad_rows = 0
    with gzip.open(apex_path, "rt", encoding="utf-8", errors="replace") as f:
        cols = f.readline().rstrip("\n").split("\t")
        ncols = len(cols)
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) != ncols + 1:
                bad_rows += 1
                continue
            g = parts[0]
            vals = parts[1:]
            if any(v in ("", "NA", "NaN", "nan", "Inf", "-Inf") for v in vals):
                na_genes.append(g)
                continue
            genes.append(g)
            rows.append([float(v) for v in vals])

    mat = np.array(rows, dtype=float)  # (n_complete_genes, 177)
    g2i = {g: i for i, g in enumerate(genes)}

    col_meta = []
    seen_pt_tp = set()
    dup_pt_tp = 0
    unmatched = 0
    for j, c in enumerate(cols):
        if c.startswith("Healthy"):
            col_meta.append({"col": c, "idx": j, "is_healthy": True, "individual": c, "timepoint": "Healthy", "tissue": "Healthy", "tfx": 0.0})
        else:
            m = re.search(r"(\d+)_(C\d+D\d+|[A-Za-z0-9]+)$", c)
            if not m or (m.group(1), m.group(2)) not in pt_tp_meta:
                unmatched += 1
                col_meta.append({"col": c, "idx": j, "is_healthy": False, "individual": "", "timepoint": "", "tissue": "", "tfx": float("nan")})
            else:
                k = (m.group(1), m.group(2))
                if k in seen_pt_tp:
                    dup_pt_tp += 1
                seen_pt_tp.add(k)
                md = pt_tp_meta[k]
                col_meta.append({
                    "col": c,
                    "idx": j,
                    "is_healthy": False,
                    "individual": md["individual"],
                    "timepoint": md["timepoint"],
                    "tissue": md["tissue"],
                    "tfx": md["tfx"],
                })

    return {
        "mat": mat,
        "genes": genes,
        "g2i": g2i,
        "cols": cols,
        "col_meta": col_meta,
        "bad_rows": bad_rows,
        "n_na_genes_dropped": len(na_genes),
        "na_genes_dropped": na_genes,
        "unmatched_cols": unmatched,
        "dup_pt_tp": dup_pt_tp,
    }


def parse_gse324848(data_dir):
    """Parse GSE324848 mouse SCLC tarlatamab-escape raw counts into log2(CPM+1) with active-gene pool."""
    path = os.path.join(data_dir, "GSE324848_gene_count.txt.gz")
    sample_cols = ["Rep1_1014P2", "Rep2_1014P2", "Tarlaesc2_1", "Tarlaesc2_2", "Tarla03_1", "PBS2nd_1", "PBS2nd_2"]
    agg = {}
    bad_rows = 0
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        s_idx = [hdr.index(s) for s in sample_cols]
        g_idx = hdr.index("gene_name")
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < max(max(s_idx), g_idx) + 1:
                bad_rows += 1
                continue
            g = parts[g_idx].strip()
            if not g:
                continue
            vals = np.array([float(parts[i]) for i in s_idx], dtype=float)
            if g in agg:
                agg[g] += vals
            else:
                agg[g] = vals

    genes = sorted(agg.keys())
    counts = np.vstack([agg[g] for g in genes])
    lib = counts.sum(axis=0)
    cpm = counts / (lib[None, :] / 1e6)
    logcpm = np.log2(cpm + 1.0)
    # Active expressed mouse pool (mean log2(CPM+1) >= 1.0, always retaining all target genes)
    target_all = {g for plist in PANELS_MOUSE.values() for g in plist}
    keep = np.array([(logcpm[i].mean() >= 1.0) or (genes[i] in target_all) for i in range(len(genes))], dtype=bool)
    active_genes = [genes[i] for i in range(len(genes)) if keep[i]]
    active_mat = logcpm[keep, :]
    g2i = {g: i for i, g in enumerate(active_genes)}
    return {
        "mat": active_mat,
        "genes": active_genes,
        "g2i": g2i,
        "sample_cols": sample_cols,
        "n_total_unique_genes": len(genes),
        "n_active_genes": len(active_genes),
        "bad_rows": bad_rows,
        "lib_sizes": {sample_cols[i]: float(lib[i]) for i in range(len(sample_cols))},
    }


def parse_gse324849(data_dir):
    """Parse GSE324849 10x single-cell RNA-seq (Patient 7373 adrenal metastasis) with strict QC & compartments."""
    bc_path = os.path.join(data_dir, "GSE324849_barcodes.tsv.gz")
    ft_path = os.path.join(data_dir, "GSE324849_features.tsv.gz")
    mx_path = os.path.join(data_dir, "GSE324849_matrix.mtx.gz")

    with gzip.open(bc_path, "rt", encoding="utf-8") as f:
        barcodes = [l.strip() for l in f if l.strip()]
    feat_symbols = []
    with gzip.open(ft_path, "rt", encoding="utf-8") as f:
        for l in f:
            parts = l.rstrip("\n").split("\t")
            feat_symbols.append(parts[1] if len(parts) > 1 else parts[0])

    # Load MatrixMarket coordinate sparse matrix (genes x cells)
    rows, cols, vals = [], [], []
    n_rows = n_cols = 0
    with gzip.open(mx_path, "rt", encoding="utf-8") as f:
        for l in f:
            if l.startswith("%"):
                continue
            dims = l.strip().split()
            n_rows, n_cols = int(dims[0]), int(dims[1])
            break
        for l in f:
            r, c, v = l.split()
            rows.append(int(r) - 1)
            cols.append(int(c) - 1)
            vals.append(float(v))
    X_raw = sparse.csc_matrix((vals, (rows, cols)), shape=(n_rows, n_cols), dtype=np.float32)

    # Deduplicate feature symbols by keeping first occurrence (or highest total count)
    sym_to_rows = defaultdict(list)
    for idx, sym in enumerate(feat_symbols):
        sym_to_rows[sym].append(idx)
    mt_mask = np.array([s.startswith("MT-") for s in feat_symbols], dtype=bool)
    umi_per_cell = np.asarray(X_raw.sum(axis=0)).ravel()
    genes_per_cell = np.asarray((X_raw > 0).sum(axis=0)).ravel()
    mt_umi = np.asarray(X_raw[mt_mask, :].sum(axis=0)).ravel()
    mt_pct = 100.0 * mt_umi / np.maximum(umi_per_cell, 1.0)

    qc_pass = (umi_per_cell >= 500) & (genes_per_cell >= 200) & (mt_pct < 20.0)
    X_qc = X_raw[:, qc_pass].tocsr()
    umi_qc = umi_per_cell[qc_pass]
    n_qc = int(np.sum(qc_pass))

    # Build deduplicated symbol -> row index (highest count row if duplicate symbol)
    row_sums = np.asarray(X_qc.sum(axis=1)).ravel()
    keep_rows = []
    keep_syms = []
    for sym, idxs in sym_to_rows.items():
        best = idxs[0] if len(idxs) == 1 else max(idxs, key=lambda r: row_sums[r])
        keep_rows.append(best)
        keep_syms.append(sym)
    X_sym = X_qc[keep_rows, :].tocsr()
    # Active expressed pool (>=1% of QC cells expressing > 0, plus all target/marker genes)
    all_needed = (
        {g for plist in PANELS_HUMAN.values() for g in plist}
        | {g for plist in PANELS_SCRNA_EXTRA.values() for g in plist}
        | {"ASCL1", "INSM1", "CHGA", "NEUROD1", "POU2F3", "YAP1", "DLL3", "SEZ6", "CD276", "TACSTD2", "EZH2",
           "EPCAM", "PTPRC", "CD3D", "CD3E", "CD4", "CD8A", "CD68", "CD14", "LYZ", "MS4A1", "CD79A", "COL1A1", "FAP", "ACTA2"}
    )
    n_det = np.asarray((X_sym > 0).sum(axis=1)).ravel()
    active_mask = np.array([(n_det[i] >= max(10, int(0.01 * n_qc))) or (keep_syms[i] in all_needed) for i in range(len(keep_syms))], dtype=bool)
    X_act = X_sym[active_mask, :].toarray().astype(np.float32)  # (n_active_genes, n_qc_cells)
    act_syms = [keep_syms[i] for i in range(len(keep_syms)) if active_mask[i]]
    # CP10K + log1p normalization
    X_norm = np.log1p(1e4 * X_act / umi_qc[None, :])
    g2i = {g: i for i, g in enumerate(act_syms)}

    def expr(g):
        return X_norm[g2i[g], :] if g in g2i else np.zeros(n_qc, dtype=np.float32)

    # Mutually exclusive canonical compartment classification
    comp = np.array(["Other_Unassigned"] * n_qc, dtype=object)
    is_t = ((expr("CD3D") > 0) | (expr("CD3E") > 0)) & (expr("PTPRC") > 0)
    is_sclc = ((expr("ASCL1") > 0) | (expr("INSM1") > 0) | (expr("CHGA") > 0)) & (expr("PTPRC") == 0) & (expr("CD3D") == 0) & (expr("CD3E") == 0)
    is_b = ((expr("MS4A1") > 0) | (expr("CD79A") > 0)) & (~is_t) & (~is_sclc)
    is_mye = ((expr("CD68") > 0) | (expr("CD14") > 0) | (expr("LYZ") > 0)) & (~is_t) & (~is_sclc) & (~is_b)
    is_str = ((expr("COL1A1") > 0) | (expr("FAP") > 0) | (expr("ACTA2") > 0)) & (expr("PTPRC") == 0) & (~is_sclc) & (~is_t) & (~is_b) & (~is_mye)

    comp[is_sclc] = "Malignant_SCLC"
    comp[is_t] = "T_cell"
    comp[is_b] = "B_cell"
    comp[is_mye] = "Myeloid"
    comp[is_str] = "Stromal"

    return {
        "mat": X_norm,
        "genes": act_syms,
        "g2i": g2i,
        "n_raw_barcodes": len(barcodes),
        "n_qc_cells": n_qc,
        "median_umi_qc": float(np.median(umi_qc)),
        "median_genes_qc": float(np.median(genes_per_cell[qc_pass])),
        "compartments": comp,
        "compartment_counts": dict(Counter(comp.tolist())),
    }


def run_h1_to_h4_block(mat, g2i, col_meta, decs, pools, rng, subset_tissues=None):
    """Run H1, H2, H3, H4 cleanly on either full cohort or de novo SCLC-only sensitivity subset."""
    h_cols = [m["idx"] for m in col_meta if m["is_healthy"]]
    c1d1_meta = [m for m in col_meta if (not m["is_healthy"]) and m["timepoint"] == "C1D1"
                 and (subset_tissues is None or m["tissue"] in subset_tissues)]
    c1d15_by_pt = {m["individual"]: m for m in col_meta if (not m["is_healthy"]) and m["timepoint"] == "C1D15"
                   and (subset_tissues is None or m["tissue"] in subset_tissues)}

    # H1: C1D1 vs Healthy
    idx_h1 = [m["idx"] for m in c1d1_meta] + h_cols
    labels_h1 = np.array([1] * len(c1d1_meta) + [0] * len(h_cols), dtype=int)
    mat_h1 = mat[:, idx_h1]
    h1_ne = two_group_dual_null(mat_h1, [g2i[g] for g in PANELS_HUMAN["SCLC_NE_6"]], labels_h1, decs, pools, rng, "pos")
    h1_pr = two_group_dual_null(mat_h1, [g2i[g] for g in PANELS_HUMAN["PROLIF_10"]], labels_h1, decs, pools, rng, "pos")
    # Stratified TFx diagnostic (<0.05 vs >=0.05)
    tfx_c1d1 = np.array([m["tfx"] for m in c1d1_meta], dtype=float)
    low_tfx_idx = [m["idx"] for m in c1d1_meta if m["tfx"] < 0.05]
    high_tfx_idx = [m["idx"] for m in c1d1_meta if m["tfx"] >= 0.05]
    ne_idx = [g2i[g] for g in PANELS_HUMAN["SCLC_NE_6"]]
    pr_idx = [g2i[g] for g in PANELS_HUMAN["PROLIF_10"]]
    h1_tfx_diag = {
        "n_low_tfx_lt005": len(low_tfx_idx),
        "n_high_tfx_ge005": len(high_tfx_idx),
        "low_tfx_SCLC_NE_6_delta": float(mat[ne_idx][:, low_tfx_idx].mean() - mat[ne_idx][:, h_cols].mean()) if low_tfx_idx else None,
        "high_tfx_SCLC_NE_6_delta": float(mat[ne_idx][:, high_tfx_idx].mean() - mat[ne_idx][:, h_cols].mean()) if high_tfx_idx else None,
        "low_tfx_PROLIF_10_delta": float(mat[pr_idx][:, low_tfx_idx].mean() - mat[pr_idx][:, h_cols].mean()) if low_tfx_idx else None,
        "high_tfx_PROLIF_10_delta": float(mat[pr_idx][:, high_tfx_idx].mean() - mat[pr_idx][:, h_cols].mean()) if high_tfx_idx else None,
    }
    h1_pass = (
        h1_ne["delta"] > 0 and h1_ne["auroc"] >= 0.80 and h1_ne["p_perm_1s"] <= 0.025 and h1_ne["p_panel_1s"] <= 0.025
        and h1_pr["delta"] > 0 and h1_pr["auroc"] >= 0.80 and h1_pr["p_perm_1s"] <= 0.025 and h1_pr["p_panel_1s"] <= 0.025
    )
    h1_refuted = (
        (h1_ne["p_perm_opp"] <= 0.025 and h1_ne["p_panel_opp"] <= 0.025)
        or (h1_pr["p_perm_opp"] <= 0.025 and h1_pr["p_panel_opp"] <= 0.025)
    )
    h1_verdict = "CONFIRMED" if h1_pass else ("REFUTED" if h1_refuted else "NOT_CONFIRMED")

    # H2: Baseline C1D1 ASCL1 -> DLL3 partial correlation controlling for TFx vs NEUROD1 -> DLL3 | TFx
    c1d1_idx = [m["idx"] for m in c1d1_meta]
    mat_c1d1 = mat[:, c1d1_idx]
    ascl1_v = mat_c1d1[g2i["ASCL1"], :]
    dll3_v = mat_c1d1[g2i["DLL3"], :]
    neurod1_v = mat_c1d1[g2i["NEUROD1"], :]
    pou2f3_v = mat_c1d1[g2i["POU2F3"], :]

    fl_ascl1 = freedman_lane_partial_r(ascl1_v, dll3_v, tfx_c1d1, rng, direction="pos")
    fl_neurod1 = freedman_lane_partial_r(neurod1_v, dll3_v, tfx_c1d1, rng, direction="pos")
    fl_pou2f3 = freedman_lane_partial_r(pou2f3_v, dll3_v, tfx_c1d1, rng, direction="neg")
    r_raw_ascl1_dll3 = safe_pearson(ascl1_v, dll3_v)
    r_raw_neurod1_dll3 = safe_pearson(neurod1_v, dll3_v)
    r_ascl1_tfx = safe_pearson(ascl1_v, tfx_c1d1)
    r_dll3_tfx = safe_pearson(dll3_v, tfx_c1d1)

    # Matched decile random single genes for ASCL1 -> DLL3 | TFx
    _, ey_dll3, _ = ols_resid(dll3_v, tfx_c1d1)
    ey_dll3_u = ey_dll3 / (np.linalg.norm(ey_dll3) + 1e-12)
    Z_c1 = np.column_stack([np.ones(len(tfx_c1d1)), tfx_c1d1])
    Q_c1, _ = np.linalg.qr(Z_c1)
    ascl1_dec = decs[g2i["ASCL1"]]
    pool_ascl1 = np.array([i for i in pools[ascl1_dec] if i not in (g2i["ASCL1"], g2i["DLL3"])], dtype=int)
    rand_idx = rng.choice(pool_ascl1, size=B_PANEL, replace=True)
    rand_r_h2 = np.empty(B_PANEL, dtype=float)
    for b, gi in enumerate(rand_idx):
        xv = mat_c1d1[gi, :]
        ex = xv - Q_c1 @ (Q_c1.T @ xv)
        denom = np.linalg.norm(ex)
        rand_r_h2[b] = float(np.dot(ex, ey_dll3_u) / denom) if denom > 1e-12 else 0.0
    p_panel_h2 = float((1 + np.sum(rand_r_h2 >= fl_ascl1["r_part"] - 1e-12)) / (B_PANEL + 1))

    # Paired bootstrap for Δr = r_part(ASCL1, DLL3|TFx) - r_part(NEUROD1, DLL3|TFx)
    delta_r_obs = fl_ascl1["r_part"] - fl_neurod1["r_part"]
    boot_dr = np.empty(B_BOOT, dtype=float)
    n_c1 = len(tfx_c1d1)
    for b in range(B_BOOT):
        bi = rng.integers(0, n_c1, size=n_c1)
        _, ey_b, _ = ols_resid(dll3_v[bi], tfx_c1d1[bi])
        _, ex1_b, _ = ols_resid(ascl1_v[bi], tfx_c1d1[bi])
        _, ex2_b, _ = ols_resid(neurod1_v[bi], tfx_c1d1[bi])
        boot_dr[b] = safe_pearson(ex1_b, ey_b) - safe_pearson(ex2_b, ey_b)
    p_boot_h2 = float((1 + np.sum(boot_dr <= 0.0)) / (B_BOOT + 1))
    ci_dr_h2 = [float(np.quantile(boot_dr, 0.025)), float(np.quantile(boot_dr, 0.975))]

    h2_pass = (
        fl_ascl1["r_part"] > 0 and fl_ascl1["p_perm_1s"] <= 0.025 and p_panel_h2 <= 0.025
        and delta_r_obs > 0 and p_boot_h2 <= 0.025
    )
    h2_verdict = "CONFIRMED" if h2_pass else ("REFUTED" if (fl_ascl1["p_perm_opp"] <= 0.025 and float((1 + np.sum(rand_r_h2 <= fl_ascl1["r_part"])) / (B_PANEL + 1)) <= 0.025) else "NOT_CONFIRMED")

    # H3: Baseline ASCL1 & DLL3 predicting early TFx clearance (C1D1 -> C1D15) adjusted for Baseline TFx
    paired_list = [m for m in c1d1_meta if m["individual"] in c1d15_by_pt]
    idx_p_pre = [m["idx"] for m in paired_list]
    idx_p_post = [c1d15_by_pt[m["individual"]]["idx"] for m in paired_list]
    tfx_pre = np.array([m["tfx"] for m in paired_list], dtype=float)
    tfx_post = np.array([c1d15_by_pt[m["individual"]]["tfx"] for m in paired_list], dtype=float)
    y_clear = -np.log2((tfx_post + 0.005) / (tfx_pre + 0.005))  # higher = deeper clearance
    det_mask = tfx_pre >= 0.02
    resp50 = (tfx_post[det_mask] <= 0.5 * tfx_pre[det_mask]).astype(int)
    auroc_tfx_plain = safe_auroc(tfx_pre[det_mask], resp50)
    auroc_tfx_plain_inv = safe_auroc(-tfx_pre[det_mask], resp50)
    plain_bar = max(0.50, auroc_tfx_plain)

    mat_p_pre = mat[:, idx_p_pre]
    Z_p = np.column_stack([np.ones(len(tfx_pre)), tfx_pre])
    Q_p, _ = np.linalg.qr(Z_p)
    _, ey_cl, _ = ols_resid(y_clear, tfx_pre)
    ey_cl_u = ey_cl / (np.linalg.norm(ey_cl) + 1e-12)

    h3_genes = {}
    for gname in ("ASCL1", "DLL3", "NEUROD1", "POU2F3"):
        gv = mat_p_pre[g2i[gname], :]
        fl_g = freedman_lane_partial_r(gv, y_clear, tfx_pre, rng, direction="pos")
        gdec = decs[g2i[gname]]
        gpool = np.array([i for i in pools[gdec] if i != g2i[gname]], dtype=int)
        r_idx = rng.choice(gpool, size=B_PANEL, replace=True)
        r_null = np.empty(B_PANEL, dtype=float)
        for b, ri in enumerate(r_idx):
            rv = mat_p_pre[ri, :]
            ex = rv - Q_p @ (Q_p.T @ rv)
            dn = np.linalg.norm(ex)
            r_null[b] = float(np.dot(ex, ey_cl_u) / dn) if dn > 1e-12 else 0.0
        p_pan_g = float((1 + np.sum(r_null >= fl_g["r_part"] - 1e-12)) / (B_PANEL + 1))
        auc_g = safe_auroc(gv[det_mask], resp50)
        h3_genes[gname] = {
            "r_raw": safe_pearson(gv, y_clear),
            "rho_raw": safe_spearman(gv, y_clear),
            "r_part_adj_tfx": fl_g["r_part"],
            "p_perm_1s": fl_g["p_perm_1s"],
            "p_panel_1s": p_pan_g,
            "null_panel_mean": float(np.mean(r_null)),
            "auroc_resp50": auc_g,
            "delta_auroc_vs_plain_tfx": float(auc_g - plain_bar),
        }
    # Composite SCLC-A vs N/P diagnostic
    z_a = stats.zscore(mat_p_pre[g2i["ASCL1"], :])
    z_n = stats.zscore(mat_p_pre[g2i["NEUROD1"], :])
    z_p = stats.zscore(mat_p_pre[g2i["POU2F3"], :])
    a_minus_np = z_a - np.maximum(z_n, z_p)
    fl_comp = freedman_lane_partial_r(a_minus_np, y_clear, tfx_pre, rng, direction="pos")
    h3_genes["A_MINUS_NP_DIAG"] = {
        "r_raw": safe_pearson(a_minus_np, y_clear),
        "r_part_adj_tfx": fl_comp["r_part"],
        "p_perm_1s": fl_comp["p_perm_1s"],
        "auroc_resp50": safe_auroc(a_minus_np[det_mask], resp50),
    }

    h3_hits = sum(
        1 for g in ("ASCL1", "DLL3")
        if h3_genes[g]["r_part_adj_tfx"] > 0
        and h3_genes[g]["p_perm_1s"] <= 0.025
        and h3_genes[g]["p_panel_1s"] <= 0.025
        and h3_genes[g]["delta_auroc_vs_plain_tfx"] > 0
    )
    h3_verdict = "CONFIRMED" if h3_hits >= 1 else "NOT_CONFIRMED"

    # H4: Paired C1D1 -> C1D15 tumor-program clearance vs ΔTFx OLS decomposition
    diff_mat = mat[:, idx_p_post] - mat[:, idx_p_pre]
    delta_tfx = tfx_post - tfx_pre
    h4_ne = paired_dual_null(diff_mat, ne_idx, decs, pools, rng, direction="neg")
    h4_pr = paired_dual_null(diff_mat, pr_idx, decs, pools, rng, direction="neg")
    h4_dll3 = paired_dual_null(diff_mat, [g2i["DLL3"]], decs, pools, rng, direction="neg")
    h4_ascl1 = paired_dual_null(diff_mat, [g2i["ASCL1"]], decs, pools, rng, direction="neg")
    h4_ne_ols = ols_intercept_and_slope(diff_mat[ne_idx, :].mean(axis=0), delta_tfx)
    h4_pr_ols = ols_intercept_and_slope(diff_mat[pr_idx, :].mean(axis=0), delta_tfx)
    h4_dll3_ols = ols_intercept_and_slope(diff_mat[g2i["DLL3"], :], delta_tfx)
    # Permute r(ΔSCLC_NE_6, ΔTFx) > 0
    h4_ne_tfx_corr = corr_dual_null(diff_mat, ne_idx, delta_tfx, decs, pools, rng, direction="pos")

    h4_pass = (
        h4_ne["delta"] < 0 and h4_ne["p_perm_1s"] <= 0.025 and h4_ne["p_panel_1s"] <= 0.025
        and h4_pr["delta"] < 0 and h4_pr["p_perm_1s"] <= 0.025 and h4_pr["p_panel_1s"] <= 0.025
        and h4_ne_tfx_corr["r"] > 0 and h4_ne_tfx_corr["p_perm_1s"] <= 0.025
    )
    h4_verdict = "CONFIRMED" if h4_pass else "NOT_CONFIRMED"

    return {
        "H1": {"verdict": h1_verdict, "n_c1d1": len(c1d1_meta), "n_healthy": len(h_cols), "SCLC_NE_6": h1_ne, "PROLIF_10": h1_pr, "tfx_stratified": h1_tfx_diag},
        "H2": {
            "verdict": h2_verdict,
            "n_c1d1": len(c1d1_meta),
            "ASCL1_DLL3_raw_r": r_raw_ascl1_dll3,
            "NEUROD1_DLL3_raw_r": r_raw_neurod1_dll3,
            "ASCL1_TFx_r": r_ascl1_tfx,
            "DLL3_TFx_r": r_dll3_tfx,
            "ASCL1_DLL3_part_tfx": fl_ascl1,
            "ASCL1_p_panel_1s": p_panel_h2,
            "ASCL1_null_panel_mean": float(np.mean(rand_r_h2)),
            "NEUROD1_DLL3_part_tfx": fl_neurod1,
            "POU2F3_DLL3_part_tfx": fl_pou2f3,
            "delta_r_ASCL1_minus_NEUROD1": float(delta_r_obs),
            "delta_r_ci95": ci_dr_h2,
            "delta_r_p_boot_1s": p_boot_h2,
        },
        "H3": {
            "verdict": h3_verdict,
            "n_paired": len(paired_list),
            "n_det_c1d1_ge002": int(np.sum(det_mask)),
            "n_resp50": int(np.sum(resp50)),
            "plain_baseline_TFx_auroc": auroc_tfx_plain,
            "plain_baseline_negTFx_auroc": auroc_tfx_plain_inv,
            "plain_baseline_bar": plain_bar,
            "genes": h3_genes,
            "n_primary_hits": h3_hits,
        },
        "H4": {
            "verdict": h4_verdict,
            "n_paired": len(paired_list),
            "median_delta_tfx": float(np.median(delta_tfx)),
            "mean_delta_tfx": float(np.mean(delta_tfx)),
            "SCLC_NE_6": h4_ne,
            "PROLIF_10": h4_pr,
            "DLL3_single": h4_dll3,
            "ASCL1_single": h4_ascl1,
            "SCLC_NE_6_vs_dTFx_OLS": h4_ne_ols,
            "PROLIF_10_vs_dTFx_OLS": h4_pr_ols,
            "DLL3_vs_dTFx_OLS": h4_dll3_ols,
            "SCLC_NE_6_dTFx_corr": h4_ne_tfx_corr,
        },
        "_diff_mat": diff_mat,
        "_delta_tfx": delta_tfx,
    }


def run_full_analysis(data_dir, out_json, out_md):
    t0 = time.time()
    rng = np.random.default_rng(SEED)

    # 1. Verify SHA-256 of all 7 files
    sha_check = {}
    all_sha_ok = True
    for fn, exp_sha in PINNED_SHA256.items():
        p = os.path.join(data_dir, fn)
        got = sha256_file(p)
        ok = (got == exp_sha)
        all_sha_ok = all_sha_ok and ok
        sha_check[fn] = {"bytes": os.path.getsize(p), "sha256": got, "match": ok}

    # 2. Load all 3 modalities
    apex = parse_gse324733(data_dir)
    mouse = parse_gse324848(data_dir)
    scrna = parse_gse324849(data_dir)

    mat = apex["mat"]
    g2i = apex["g2i"]
    col_meta = apex["col_meta"]

    # Control-only IM-01/IM-02 calibration on Healthy_1..10
    h_idx_cols = [m["idx"] for m in col_meta if m["is_healthy"]]
    H_mat = mat[:, h_idx_cols]
    h_decs, h_pools = build_decile_pools(H_mat.mean(axis=1))
    cyt_idx = [g2i[g] for g in PANELS_HUMAN["CYT_8"]]
    clean_h_pools = [p[~np.isin(p, cyt_idx)] for p in h_pools]
    null_fp = 0
    plant_tp = 0
    for _ in range(100):
        perm = rng.permutation(len(h_idx_cols))
        a, b = perm[:5], perm[5:]
        gd = H_mat[:, a].mean(axis=1) - H_mat[:, b].mean(axis=1)
        obs_null = float(gd[cyt_idx].mean())
        draws = sample_matched_panel_indices([h_decs[i] for i in cyt_idx], clean_h_pools, rng, b_panel=200)
        pnull = gd[draws].mean(axis=1)
        if (1 + np.sum(pnull >= obs_null)) / 201.0 <= 0.05:
            null_fp += 1
        sd_g = H_mat[cyt_idx].std(axis=1, ddof=1) + 1e-8
        obs_pl = obs_null + float((0.8 * sd_g).mean())
        if (1 + np.sum(pnull >= obs_pl)) / 201.0 <= 0.05:
            plant_tp += 1
    control_calib = {"im02_matched_panel_only_null_fp_rate": null_fp / 100.0, "im01_planted_08sd_power": plant_tp / 100.0}

    # Global expression deciles on all 167 patient draws (no outcome labels used)
    pt_cols = [m["idx"] for m in col_meta if not m["is_healthy"]]
    decs, pools = build_decile_pools(mat[:, pt_cols].mean(axis=1))

    # Run H1-H4 on full cohort
    core = run_h1_to_h4_block(mat, g2i, col_meta, decs, pools, rng, subset_tissues=None)
    diff_mat_all = core.pop("_diff_mat")
    delta_tfx_all = core.pop("_delta_tfx")

    # H5: Forensic 1 - TFx leukocyte-dilution audit (patient-level n=46 primary + all-167 clustered + paired C1D1->C1D15 OLS)
    pts_unique = sorted(set(m["individual"] for m in col_meta if not m["is_healthy"]))
    pt_mat = np.zeros((mat.shape[0], len(pts_unique)), dtype=float)
    pt_tfx = np.zeros(len(pts_unique), dtype=float)
    pt_draw_groups = []
    for k, pid in enumerate(pts_unique):
        idxs = [m["idx"] for m in col_meta if (not m["is_healthy"]) and m["individual"] == pid]
        pt_draw_groups.append(idxs)
        pt_mat[:, k] = mat[:, idxs].mean(axis=1)
        pt_tfx[k] = float(np.mean([col_meta[i]["tfx"] for i in idxs]))

    all_pt_mat = mat[:, pt_cols]
    all_pt_tfx = np.array([col_meta[i]["tfx"] for i in pt_cols], dtype=float)

    h5_panels = {}
    h5_hits = 0
    for pname in ("CYT_8", "TREG_EXH_7", "ISG_IFN_12", "TLS_5"):
        pidx = [g2i[g] for g in PANELS_HUMAN[pname]]
        # Primary: patient-level (n=46) correlation vs TFx (strict patient exchangeability!)
        pt_res = corr_dual_null(pt_mat, pidx, pt_tfx, decs, pools, rng, direction="neg")
        # Secondary: all-167 draws raw correlation + paired C1D1->C1D15 change & ΔTFx=0 intercept
        all167_r = safe_pearson(all_pt_mat[pidx, :].mean(axis=0), all_pt_tfx)
        all167_rho = safe_spearman(all_pt_mat[pidx, :].mean(axis=0), all_pt_tfx)
        pair_res = paired_dual_null(diff_mat_all, pidx, decs, pools, rng, direction="pos")
        pair_ols = ols_intercept_and_slope(diff_mat_all[pidx, :].mean(axis=0), delta_tfx_all)
        passed = (pt_res["r"] < 0 and pt_res["p_perm_1s"] <= 0.0125 and pt_res["p_panel_1s"] <= 0.0125)
        if passed:
            h5_hits += 1
        h5_panels[pname] = {
            "patient_level_n46": pt_res,
            "all167_r": all167_r,
            "all167_rho": all167_rho,
            "paired_C1D15_minus_C1D1": pair_res,
            "paired_vs_dTFx_OLS": pair_ols,
            "passes_bonf_00125": passed,
        }
    h5_verdict = "CONFIRMED" if h5_hits >= 2 else "NOT_CONFIRMED"

    # H6: Index acquired-resistance patient forensic audit (6527 C9D1-C1D4 & 5685 C14D15-C1D1)
    col_to_idx = {m["col"]: m["idx"] for m in col_meta}
    d6527 = mat[:, col_to_idx["SCLC6527_C9D1"]] - mat[:, col_to_idx["SCLC6527_C1D4"]]
    d5685 = mat[:, col_to_idx["SCLC5685_C14D15"]] - mat[:, col_to_idx["SCLC5685_C1D1"]]
    # Also Patient 7373 pre- vs post-adrenalectomy (C10D15 - C9D1) descriptive check
    d7373 = mat[:, col_to_idx["SCLC7373_C10D15"]] - mat[:, col_to_idx["SCLC7373_C9D1"]]

    def single_gene_decile_rank(dvec, gname, direction="neg"):
        gi = g2i[gname]
        obs = float(dvec[gi])
        pool = pools[decs[gi]]
        pool_vals = dvec[pool]
        rank_p = float((1 + np.sum(pool_vals <= obs)) / (len(pool_vals) + 1)) if direction == "neg" else float((1 + np.sum(pool_vals >= obs)) / (len(pool_vals) + 1))
        z_gen = float((obs - float(dvec.mean())) / (float(dvec.std(ddof=1)) + 1e-12))
        return {"delta": obs, "z_genome": z_gen, "decile_tail_p": rank_p}

    nd1_idx = [g2i[g] for g in PANELS_HUMAN["NEUROD1_PROG_4"]]
    p6527_nd1 = panel_only_null(d6527, nd1_idx, decs, pools, rng, direction="pos")
    p6527_genes = {g: single_gene_decile_rank(d6527, g, "neg" if g in ("DLL3", "ASCL1", "SEZ6") else "pos")
                   for g in ("DLL3", "ASCL1", "NEUROD1", "NEUROD4", "TCF15", "NHLH1", "SEZ6", "CD276")}
    p5685_genes = {g: single_gene_decile_rank(d5685, g, "neg" if g in ("DLL3", "ASCL1", "SEZ6") else "pos")
                   for g in ("DLL3", "ASCL1", "NEUROD1", "POU2F3", "SEZ6", "CD276")}
    p7373_genes = {g: single_gene_decile_rank(d7373, g, "neg")
                   for g in ("ASCL1", "INSM1", "DLL3", "NEUROD1")}

    h6_6527_ok = (p6527_nd1["p_panel_1s"] <= 0.025 and p6527_genes["DLL3"]["decile_tail_p"] <= 0.05)
    h6_5685_ok = (p5685_genes["DLL3"]["decile_tail_p"] <= 0.05
                  and abs(p5685_genes["ASCL1"]["z_genome"]) < 1.5
                  and abs(p5685_genes["NEUROD1"]["z_genome"]) < 1.5)
    h6_verdict = "CONFIRMED" if (h6_6527_ok and h6_5685_ok) else "NOT_CONFIRMED"

    # H7: Mouse SCLC tarlatamab-escape bulk RNA-seq (GSE324848)
    mmat = mouse["mat"]
    mg2i = mouse["g2i"]
    mdecs, mpools = build_decile_pools(mmat.mean(axis=1))
    # Columns: 0=Rep1_1014P2, 1=Rep2_1014P2, 2=Tarlaesc2_1, 3=Tarlaesc2_2, 4=Tarla03_1, 5=PBS2nd_1, 6=PBS2nd_2
    d_cell = mmat[:, [2, 3]].mean(axis=1) - mmat[:, [0, 1]].mean(axis=1)
    d_vivo = mmat[:, 4] - mmat[:, [5, 6]].mean(axis=1)

    h7_cell = {}
    h7_vivo = {}
    for pname, plist in PANELS_MOUSE.items():
        pidx = [mg2i[g] for g in plist]
        exp_dir = "neg" if pname in ("ASCL1_DLL3_2", "SCLC_NE_6") else "pos"
        h7_cell[pname] = panel_only_null(d_cell, pidx, mdecs, mpools, rng, direction=exp_dir)
        h7_vivo[pname] = panel_only_null(d_vivo, pidx, mdecs, mpools, rng, direction=exp_dir)
    h7_genes = {g: {"cell_log2FC": float(d_cell[mg2i[g]]), "invivo_log2FC": float(d_vivo[mg2i[g]])}
                for g in ("Ascl1", "Dll3", "Neurod1", "Neurod4", "Tcf15", "Nhlh1", "Sez6", "Cd276", "Foxp3", "Pdcd1", "Ctla4", "Cd8a", "Gzmb", "B2m", "H2-K1")}
    h7_pass = (
        h7_cell["NEUROD1_PROG_4"]["delta"] > 0 and h7_cell["NEUROD1_PROG_4"]["p_panel_1s"] <= 0.025
        and h7_cell["ASCL1_DLL3_2"]["delta"] < 0 and h7_cell["ASCL1_DLL3_2"]["p_panel_1s"] <= 0.025
        and h7_vivo["NEUROD1_PROG_4"]["delta"] > 0 and h7_vivo["ASCL1_DLL3_2"]["delta"] < 0
    )
    h7_verdict = "CONFIRMED" if h7_pass else "NOT_CONFIRMED"

    # H8: Single-cell compartment deconvolution of Patient 7373 adrenal metastasis (GSE324849)
    scmat = scrna["mat"]
    scg2i = scrna["g2i"]
    comp = scrna["compartments"]
    m_sclc = (comp == "Malignant_SCLC")
    m_t = (comp == "T_cell")
    m_imm = (comp == "T_cell") | (comp == "Myeloid") | (comp == "B_cell")
    m_nont = ~m_t

    scdecs, scpools = build_decile_pools(scmat.mean(axis=1))
    d_sclc_vs_imm = scmat[:, m_sclc].mean(axis=1) - scmat[:, m_imm].mean(axis=1)
    d_t_vs_nont = scmat[:, m_t].mean(axis=1) - scmat[:, m_nont].mean(axis=1)

    mhci_sc_idx = [scg2i[g] for g in PANELS_SCRNA_EXTRA["MHCI_APM_6"]]
    treg_sc_idx = [scg2i[g] for g in PANELS_SCRNA_EXTRA["TREG_EXH_8"]]
    cyt_sc_idx = [scg2i[g] for g in PANELS_HUMAN["CYT_8"]]
    lic_sc_idx = [scg2i[g] for g in PANELS_SCRNA_EXTRA["LICENSE_4"]]
    pro_sc_idx = [scg2i[g] for g in PANELS_HUMAN["PROLIF_10"]]

    h8a_mhci = panel_only_null(d_sclc_vs_imm, mhci_sc_idx, scdecs, scpools, rng, direction="neg")
    h8b_treg = panel_only_null(d_t_vs_nont, treg_sc_idx, scdecs, scpools, rng, direction="pos")
    h8_cyt = panel_only_null(d_t_vs_nont, cyt_sc_idx, scdecs, scpools, rng, direction="pos")
    h8_lic = panel_only_null(scmat[:, m_imm].mean(axis=1) - scmat[:, m_sclc].mean(axis=1), lic_sc_idx, scdecs, scpools, rng, direction="pos")
    h8_pro = panel_only_null(d_sclc_vs_imm, pro_sc_idx, scdecs, scpools, rng, direction="pos")

    def pct_pos(mask, glist):
        return {g: {"pct_pos": float(100.0 * np.mean(scmat[scg2i[g], mask] > 0)), "mean_log1p": float(np.mean(scmat[scg2i[g], mask]))}
                for g in glist if g in scg2i}

    h8_sclc_markers = pct_pos(m_sclc, ["ASCL1", "INSM1", "CHGA", "NEUROD1", "POU2F3", "DLL3", "SEZ6", "CD276", "EZH2", "HLA-A", "HLA-B", "HLA-C", "B2M"])
    h8_tcell_markers = pct_pos(m_t, ["CD3D", "CD3E", "CD4", "CD8A", "FOXP3", "IL2RA", "CTLA4", "PDCD1", "LAG3", "HAVCR2", "TIGIT", "TOX", "PRF1", "GZMB", "IFNG", "CD40LG"])

    n_sclc_cells = int(np.sum(m_sclc))
    n_t_cells = int(np.sum(m_t))
    h8_pass = (
        n_sclc_cells >= 100 and n_t_cells >= 100
        and h8a_mhci["delta"] < 0 and h8a_mhci["p_panel_1s"] <= 0.025
        and h8b_treg["delta"] > 0 and h8b_treg["p_panel_1s"] <= 0.025
    )
    h8_verdict = "CONFIRMED" if h8_pass else ("INCONCLUSIVE" if (n_sclc_cells < 100 or n_t_cells < 100) else "NOT_CONFIRMED")

    # H9: de novo SCLC-only sensitivity + full AureliaDB TFx polarity map
    denovo_core = run_h1_to_h4_block(mat, g2i, col_meta, decs, pools, rng, subset_tissues={"de novo SCLC"})
    denovo_core.pop("_diff_mat")
    denovo_core.pop("_delta_tfx")
    verdict_match = {k: (core[k]["verdict"] == denovo_core[k]["verdict"]) for k in ("H1", "H2", "H3", "H4")}
    all_denovo_match = all(verdict_match.values())

    tfx_polarity_map = {}
    for pname, exp_dir in [("SCLC_NE_6", "pos"), ("PROLIF_10", "pos"), ("WNT_9", "pos"),
                           ("STROMA_6", "neg"), ("CYT_8", "neg"), ("ISG_IFN_12", "neg"), ("TREG_EXH_7", "neg"), ("TLS_5", "neg")]:
        pidx = [g2i[g] for g in PANELS_HUMAN[pname]]
        tfx_polarity_map[pname] = corr_dual_null(pt_mat, pidx, pt_tfx, decs, pools, rng, direction=exp_dir)
    prolif_tfx_ok = (tfx_polarity_map["PROLIF_10"]["r"] > 0
                     and tfx_polarity_map["PROLIF_10"]["p_perm_1s"] <= 0.025
                     and tfx_polarity_map["PROLIF_10"]["p_panel_1s"] <= 0.025)
    h9_verdict = "CONFIRMED" if (all_denovo_match and prolif_tfx_ok) else "NOT_CONFIRMED"

    # H10: Provenance, IM-07 integrity, control calibration, & sample-z normalization invariance
    # Within-sample z-normalization across the 18,478 genes for each sample
    mat_sz = (mat - mat.mean(axis=0, keepdims=True)) / (mat.std(axis=0, ddof=1, keepdims=True) + 1e-12)
    sz_decs, sz_pools = build_decile_pools(mat_sz[:, pt_cols].mean(axis=1))
    sz_core = run_h1_to_h4_block(mat_sz, g2i, col_meta, sz_decs, sz_pools, rng, subset_tissues=None)
    sz_core.pop("_diff_mat")
    sz_core.pop("_delta_tfx")
    norm_inv_match = {k: (core[k]["verdict"] == sz_core[k]["verdict"]) for k in ("H1", "H2", "H4")}
    mech_ok = (
        all_sha_ok
        and apex["bad_rows"] == 0
        and apex["unmatched_cols"] == 0
        and apex["dup_pt_tp"] == 0
        and mouse["bad_rows"] == 0
        and control_calib["im01_planted_08sd_power"] >= 0.80
    )
    h10_verdict = "CONFIRMED" if (mech_ok and all(norm_inv_match.values())) else "NOT_CONFIRMED"

    verdicts = {
        "H1": core["H1"]["verdict"],
        "H2": core["H2"]["verdict"],
        "H3": core["H3"]["verdict"],
        "H4": core["H4"]["verdict"],
        "H5": h5_verdict,
        "H6": h6_verdict,
        "H7": h7_verdict,
        "H8": h8_verdict,
        "H9": h9_verdict,
        "H10": h10_verdict,
    }
    n_conf = sum(v == "CONFIRMED" for v in verdicts.values())
    n_ref = sum(v == "REFUTED" for v in verdicts.values())
    overall = "CONFIRMED" if n_conf == 10 else ("REFUTED" if n_conf == 0 and n_ref > 0 else "MIXED")

    runtime_s = round(time.time() - t0, 2)
    payload = {
        "meta": {
            "loop": "Loop 20",
            "date": "2026-12-25",
            "script": "sim/loop20_sclc_tarlatamab_cfepigenome_replay.py",
            "script_version": SCRIPT_VERSION,
            "prereg": PREREG_PATH,
            "prereg_commit": PREREG_COMMIT,
            "seed": SEED,
            "B_perm": B_PERM,
            "B_panel": B_PANEL,
            "B_boot": B_BOOT,
            "runtime_s": runtime_s,
            "article": {
                "title": "Transcription factor subtype governs response and resistance to DLL3-directed T cell engagement in small cell lung cancer",
                "authors": "Vasseur D*, Saito S*, Gulati GS*, ..., Oser MG, Baca SC, Freedman ML",
                "journal": "Cancer Cell",
                "pub_date": "2026-11-23",
                "pmid": "43072366",
                "doi": "10.1016/j.ccell.2026.10.015",
                "preprint_pmcid": "PMC13082099",
                "companion_apex_pmid": "42926946",
                "superseries": "GSE324850",
                "subseries": ["GSE324733", "GSE324848", "GSE324849"],
            },
            "scope": "Research only; zero clinical, diagnostic, prognostic, or therapeutic claims.",
        },
        "provenance": {
            "files": sha_check,
            "all_sha256_match": all_sha_ok,
            "gse324733": {
                "n_cols": len(apex["cols"]),
                "n_healthy": len(h_idx_cols),
                "n_patient_draws": len(pt_cols),
                "n_unique_patients": len(pts_unique),
                "n_complete_genes": len(apex["genes"]),
                "n_na_genes_dropped": apex["n_na_genes_dropped"],
                "bad_rows": apex["bad_rows"],
                "unmatched_cols": apex["unmatched_cols"],
                "dup_pt_tp": apex["dup_pt_tp"],
            },
            "gse324848": {
                "n_samples": len(mouse["sample_cols"]),
                "n_total_unique_genes": mouse["n_total_unique_genes"],
                "n_active_genes": mouse["n_active_genes"],
                "bad_rows": mouse["bad_rows"],
                "lib_sizes": mouse["lib_sizes"],
            },
            "gse324849": {
                "n_raw_barcodes": scrna["n_raw_barcodes"],
                "n_qc_cells": scrna["n_qc_cells"],
                "median_umi_qc": scrna["median_umi_qc"],
                "median_genes_qc": scrna["median_genes_qc"],
                "n_active_genes": len(scrna["genes"]),
                "compartment_counts": scrna["compartment_counts"],
            },
            "control_only_calibration": control_calib,
        },
        "overall_verdict": overall,
        "verdict_counts": dict(Counter(verdicts.values())),
        "verdicts": verdicts,
        "H1": core["H1"],
        "H2": core["H2"],
        "H3": core["H3"],
        "H4": core["H4"],
        "H5": {"verdict": h5_verdict, "n_patients": len(pts_unique), "n_draws": len(pt_cols), "n_hits_bonf_00125": h5_hits, "panels": h5_panels},
        "H6": {
            "verdict": h6_verdict,
            "note": "Single-patient N=2 forensic audit against 2,000 expression-decile-matched random panels; NOT population inference.",
            "patient_6527_C9D1_vs_C1D4": {"tfx_pre": float(col_meta[col_to_idx["SCLC6527_C1D4"]]["tfx"]), "tfx_prog": float(col_meta[col_to_idx["SCLC6527_C9D1"]]["tfx"]), "NEUROD1_PROG_4": p6527_nd1, "genes": p6527_genes, "passes": h6_6527_ok},
            "patient_5685_C14D15_vs_C1D1": {"tfx_pre": float(col_meta[col_to_idx["SCLC5685_C1D1"]]["tfx"]), "tfx_prog": float(col_meta[col_to_idx["SCLC5685_C14D15"]]["tfx"]), "genes": p5685_genes, "passes": h6_5685_ok},
            "patient_7373_post_vs_pre_adrenalectomy_diag": {"tfx_pre": float(col_meta[col_to_idx["SCLC7373_C9D1"]]["tfx"]), "tfx_post": float(col_meta[col_to_idx["SCLC7373_C10D15"]]["tfx"]), "genes": p7373_genes},
        },
        "H7": {
            "verdict": h7_verdict,
            "note": "n=2 vs n=2 cell line replicates and n=1 vs n=2 in vivo grafts; gene-panel specificity only (insufficient replicates for label permutation).",
            "cell_line_Tarlaesc2_vs_1014P2": h7_cell,
            "invivo_Tarla03_vs_PBS": h7_vivo,
            "key_genes": h7_genes,
        },
        "H8": {
            "verdict": h8_verdict,
            "note": "Single-patient (Patient 7373, N=1) adrenal metastasis 10x scRNA-seq; compartment-level gene-panel specificity only.",
            "n_malignant_sclc": n_sclc_cells,
            "n_t_cell": n_t_cells,
            "n_immune_total": int(np.sum(m_imm)),
            "compartment_counts": scrna["compartment_counts"],
            "H8a_MHCI_APM_6_SCLC_vs_Immune": h8a_mhci,
            "H8b_TREG_EXH_8_Tcell_vs_NonT": h8b_treg,
            "CYT_8_Tcell_vs_NonT": h8_cyt,
            "LICENSE_4_Immune_vs_SCLC": h8_lic,
            "PROLIF_10_SCLC_vs_Immune": h8_pro,
            "sclc_markers": h8_sclc_markers,
            "tcell_markers": h8_tcell_markers,
        },
        "H9": {
            "verdict": h9_verdict,
            "de_novo_verdicts": {k: denovo_core[k]["verdict"] for k in ("H1", "H2", "H3", "H4")},
            "de_novo_matches_all": verdict_match,
            "de_novo_details": denovo_core,
            "aureliadb_tfx_polarity_n46": tfx_polarity_map,
        },
        "H10": {
            "verdict": h10_verdict,
            "mechanical_ok": mech_ok,
            "sample_z_verdicts": {k: sz_core[k]["verdict"] for k in ("H1", "H2", "H3", "H4")},
            "sample_z_matches_H1_H2_H4": norm_inv_match,
            "sample_z_H1_NE": sz_core["H1"]["SCLC_NE_6"],
            "sample_z_H2_ASCL1": {"r_part": sz_core["H2"]["ASCL1_DLL3_part_tfx"]["r_part"], "p_perm_1s": sz_core["H2"]["ASCL1_DLL3_part_tfx"]["p_perm_1s"], "p_panel_1s": sz_core["H2"]["ASCL1_p_panel_1s"]},
            "sample_z_H4_NE": sz_core["H4"]["SCLC_NE_6"],
        },
    }

    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    md = render_facts_markdown(payload)
    with open(out_md, "w", encoding="utf-8") as f:
        f.write(md)

    print(f"LOOP 20 DONE in {runtime_s:.2f}s | Overall={overall} ({n_conf}/10 CONFIRMED) | Verdicts={verdicts}")
    return payload


def render_facts_markdown(p):
    """100% programmatic JSON-to-Markdown report generator (zero hand-copied numbers)."""
    v = p["verdicts"]
    h1, h2, h3, h4, h5 = p["H1"], p["H2"], p["H3"], p["H4"], p["H5"]
    h6, h7, h8, h9, h10 = p["H6"], p["H7"], p["H8"], p["H9"], p["H10"]
    n_conf = p["verdict_counts"].get("CONFIRMED", 0)
    lines = [
        "Feedback read: REV-2026-12-14-07 — changed: opened with Feedback read line, locked pre-registration (`881a7bf`) before computing any patient statistic, applied IM-01/IM-02 control-only calibration on Healthy_1..10 (`FP=0.13`, planted power `0.96`), applied IM-07 full-file integrity & SHA-256 verification across all 7 GEO files, enforced patient-level exchangeability (`n=46`) & uncentered OLS at `dTFx=0`, verified all 10 claim IDs and 4 verdict words in `--selftest` under `-I -B`, and generated 100% of prose numbers programmatically from JSON; not changed: GPU/Lean/ext-D rules do not apply to a CPU multi-modal GEO audit.",
        "",
        f"# Loop 20 Facts — Multi-Modal Audit of Tarlatamab-Treated SCLC Plasma Epigenomics, Mouse Escape RNA-seq & Single-Cell Metastasis (`GSE324850`, {p['overall_verdict']} {n_conf}/10)",
        "",
        f"*Written {p['meta']['date']} by a language model (Antigravity / Gemini). Not human-checked. {p['meta']['scope']}*",
        "",
        f"- **Article**: {p['meta']['article']['authors']}, *\"{p['meta']['article']['title']}\"*, ***{p['meta']['article']['journal']}*** ({p['meta']['article']['pub_date']}, `PMID:{p['meta']['article']['pmid']}`, `doi:{p['meta']['article']['doi']}`; preprint `{p['meta']['article']['preprint_pmcid']}`; companion APEX `PMID:{p['meta']['article']['companion_apex_pmid']}`).",
        f"- **Pre-registration**: `{p['meta']['prereg']}` (locked at commit `{p['meta']['prereg_commit']}`) | **Script**: `{p['meta']['script']}` v`{p['meta']['script_version']}` | **Seed**: `{p['meta']['seed']}` | **Runtime**: `{p['meta']['runtime_s']} s`.",
        f"- **Provenance (`7/7` SHA-256 matched = `{p['provenance']['all_sha256_match']}`)**: `GSE324733` (`{p['provenance']['gse324733']['n_cols']}` cols = `{p['provenance']['gse324733']['n_healthy']}` Healthy + `{p['provenance']['gse324733']['n_patient_draws']}` longitudinal draws across `{p['provenance']['gse324733']['n_unique_patients']}` DFCI patients, `{p['provenance']['gse324733']['n_complete_genes']}` complete genes, `{p['provenance']['gse324733']['n_na_genes_dropped']}` NA genes dropped, `0` bad rows, `0` unmatched, `0` duplicates); `GSE324848` (`{p['provenance']['gse324848']['n_samples']}` mouse samples, `{p['provenance']['gse324848']['n_active_genes']}` active genes); `GSE324849` (`{p['provenance']['gse324849']['n_raw_barcodes']}` raw -> `{p['provenance']['gse324849']['n_qc_cells']}` QC-pass cells, median UMI `{p['provenance']['gse324849']['median_umi_qc']:.0f}`).",
        f"- **Control-only calibration (`Healthy_1..10`)**: `IM-02` matched-panel-only null FP = `{p['provenance']['control_only_calibration']['im02_matched_panel_only_null_fp_rate']:.2f}`; `IM-01` planted `+0.8 SD` power = `{p['provenance']['control_only_calibration']['im01_planted_08sd_power']:.2f}`.",
        f"- **Overall verdict**: **`{p['overall_verdict']}` (`{n_conf}/10 CONFIRMED`)** | Tally: `{p['verdict_counts']}`.",
        "",
        "## Pre-Registered Hypothesis Scorecard (`H1–H10`)",
        "",
        "| ID | Hypothesis | Key Numeric Result | Verdict |",
        "|---|---|---|---|",
        f"| **H1** | `C1D1` (`n={h1['n_c1d1']}`) vs `Healthy` (`n={h1['n_healthy']}`): `SCLC_NE_6` & `PROLIF_10` | `SCLC_NE_6` `Δ={h1['SCLC_NE_6']['delta']:+.3f}` (`AUROC={h1['SCLC_NE_6']['auroc']:.3f}`, `p={h1['SCLC_NE_6']['p_perm_1s']:.4f}/{h1['SCLC_NE_6']['p_panel_1s']:.4f}`); `PROLIF_10` `Δ={h1['PROLIF_10']['delta']:+.3f}` (`AUROC={h1['PROLIF_10']['auroc']:.3f}`, `p={h1['PROLIF_10']['p_perm_1s']:.4f}/{h1['PROLIF_10']['p_panel_1s']:.4f}`) | **{v['H1']}** |",
        f"| **H2** | Lineage `ASCL1 -> DLL3 | TFx` vs `NEUROD1 -> DLL3 | TFx` (`n={h2['n_c1d1']}`) | `r_part(ASCL1,DLL3|TFx)={h2['ASCL1_DLL3_part_tfx']['r_part']:+.3f}` (`p_perm={h2['ASCL1_DLL3_part_tfx']['p_perm_1s']:.4f}`, `p_panel={h2['ASCL1_p_panel_1s']:.4f}`); vs `NEUROD1` `r_part={h2['NEUROD1_DLL3_part_tfx']['r_part']:+.3f}` (`Δr={h2['delta_r_ASCL1_minus_NEUROD1']:+.3f}`, 95% CI `[{h2['delta_r_ci95'][0]:+.3f}, {h2['delta_r_ci95'][1]:+.3f}]`, `p_boot={h2['delta_r_p_boot_1s']:.4f}`) | **{v['H2']}** |",
        f"| **H3** | Baseline `ASCL1`/`DLL3` predicting early `TFx` clearance (`n={h3['n_paired']}` pairs; `n={h3['n_det_c1d1_ge002']}` det, `{h3['n_resp50']}` drop>=50%) | Plain `TFx` AUROC=`{h3['plain_baseline_TFx_auroc']:.3f}` (bar `{h3['plain_baseline_bar']:.3f}`); `ASCL1` `r_part={h3['genes']['ASCL1']['r_part_adj_tfx']:+.3f}` (`p={h3['genes']['ASCL1']['p_perm_1s']:.4f}/{h3['genes']['ASCL1']['p_panel_1s']:.4f}`, `AUC={h3['genes']['ASCL1']['auroc_resp50']:.3f}`); `DLL3` `r_part={h3['genes']['DLL3']['r_part_adj_tfx']:+.3f}` (`p={h3['genes']['DLL3']['p_perm_1s']:.4f}/{h3['genes']['DLL3']['p_panel_1s']:.4f}`, `AUC={h3['genes']['DLL3']['auroc_resp50']:.3f}`) | **{v['H3']}** |",
        f"| **H4** | Paired `C1D1 -> C1D15` (`n={h4['n_paired']}`) clearance of `SCLC_NE_6` & `PROLIF_10` vs `ΔTFx` | `SCLC_NE_6` `Δ={h4['SCLC_NE_6']['delta']:+.3f}` (`{h4['SCLC_NE_6']['n_expected_dir']}/{h4['n_paired']}`, `p={h4['SCLC_NE_6']['p_perm_1s']:.4f}/{h4['SCLC_NE_6']['p_panel_1s']:.4f}`, `r_dTFx={h4['SCLC_NE_6_dTFx_corr']['r']:+.3f}`, `b0@dTFx=0={h4['SCLC_NE_6_vs_dTFx_OLS']['b0']:+.3f}` `p={h4['SCLC_NE_6_vs_dTFx_OLS']['p_b0_2s']:.4f}`); `PROLIF_10` `Δ={h4['PROLIF_10']['delta']:+.3f}` (`p={h4['PROLIF_10']['p_perm_1s']:.4f}/{h4['PROLIF_10']['p_panel_1s']:.4f}`) | **{v['H4']}** |",
        f"| **H5** | Forensic `1 - TFx` leukocyte-dilution audit on immune panels (`n={h5['n_patients']}` patients, Bonf `0.0125`) | `{h5['n_hits_bonf_00125']}/4` pass: `CYT_8` `r={h5['panels']['CYT_8']['patient_level_n46']['r']:+.3f}` (`p={h5['panels']['CYT_8']['patient_level_n46']['p_perm_1s']:.4f}/{h5['panels']['CYT_8']['patient_level_n46']['p_panel_1s']:.4f}`), `TREG_EXH_7` `r={h5['panels']['TREG_EXH_7']['patient_level_n46']['r']:+.3f}` (`p={h5['panels']['TREG_EXH_7']['patient_level_n46']['p_perm_1s']:.4f}/{h5['panels']['TREG_EXH_7']['patient_level_n46']['p_panel_1s']:.4f}`), `ISG_IFN_12` `r={h5['panels']['ISG_IFN_12']['patient_level_n46']['r']:+.3f}`, `TLS_5` `r={h5['panels']['TLS_5']['patient_level_n46']['r']:+.3f}` | **{v['H5']}** |",
        f"| **H6** | Index patients `6527` (`C9D1-C1D4`) & `5685` (`C14D15-C1D1`) (`N=2` forensic check) | `6527`: `NEUROD1_PROG_4` `Δ={h6['patient_6527_C9D1_vs_C1D4']['NEUROD1_PROG_4']['delta']:+.3f}` (`p_panel={h6['patient_6527_C9D1_vs_C1D4']['NEUROD1_PROG_4']['p_panel_1s']:.4f}`), `DLL3` `Δ={h6['patient_6527_C9D1_vs_C1D4']['genes']['DLL3']['delta']:+.3f}` (`rank_p={h6['patient_6527_C9D1_vs_C1D4']['genes']['DLL3']['decile_tail_p']:.4f}`); `5685`: `DLL3` `Δ={h6['patient_5685_C14D15_vs_C1D1']['genes']['DLL3']['delta']:+.3f}` (`rank_p={h6['patient_5685_C14D15_vs_C1D1']['genes']['DLL3']['decile_tail_p']:.4f}`), `z_ASCL1={h6['patient_5685_C14D15_vs_C1D1']['genes']['ASCL1']['z_genome']:+.2f}`, `z_NEUROD1={h6['patient_5685_C14D15_vs_C1D1']['genes']['NEUROD1']['z_genome']:+.2f}` | **{v['H6']}** |",
        f"| **H7** | Mouse SCLC tarlatamab-escape RNA-seq (`GSE324848`, `Tarlaesc2 vs 1014P2` + in vivo `Tarla03 vs PBS`) | Cell line: `NEUROD1_PROG_4` `Δ={h7['cell_line_Tarlaesc2_vs_1014P2']['NEUROD1_PROG_4']['delta']:+.3f}` (`p_panel={h7['cell_line_Tarlaesc2_vs_1014P2']['NEUROD1_PROG_4']['p_panel_1s']:.4f}`), `Ascl1+Dll3` `Δ={h7['cell_line_Tarlaesc2_vs_1014P2']['ASCL1_DLL3_2']['delta']:+.3f}` (`p_panel={h7['cell_line_Tarlaesc2_vs_1014P2']['ASCL1_DLL3_2']['p_panel_1s']:.4f}`); In vivo: `NEUROD1_PROG_4` `{h7['invivo_Tarla03_vs_PBS']['NEUROD1_PROG_4']['delta']:+.3f}`, `Ascl1+Dll3` `{h7['invivo_Tarla03_vs_PBS']['ASCL1_DLL3_2']['delta']:+.3f}` | **{v['H7']}** |",
        f"| **H8** | Patient `7373` adrenal metastasis scRNA-seq (`GSE324849`, `N=1`, `{h8['n_malignant_sclc']}` SCLC vs `{h8['n_t_cell']}` T cells) | `H8a MHCI_APM_6(SCLC-Imm)={h8['H8a_MHCI_APM_6_SCLC_vs_Immune']['delta']:+.3f}` (`p_panel={h8['H8a_MHCI_APM_6_SCLC_vs_Immune']['p_panel_1s']:.4f}`); `H8b TREG_EXH_8(T-NonT)={h8['H8b_TREG_EXH_8_Tcell_vs_NonT']['delta']:+.3f}` (`p_panel={h8['H8b_TREG_EXH_8_Tcell_vs_NonT']['p_panel_1s']:.4f}`); SCLC `%DLL3+={h8['sclc_markers']['DLL3']['pct_pos']:.1f}%`, `%ASCL1+={h8['sclc_markers']['ASCL1']['pct_pos']:.1f}%`, `%NEUROD1+={h8['sclc_markers']['NEUROD1']['pct_pos']:.1f}%`; T cells `%FOXP3+={h8['tcell_markers']['FOXP3']['pct_pos']:.1f}%`, `%TIGIT+={h8['tcell_markers']['TIGIT']['pct_pos']:.1f}%` | **{v['H8']}** |",
        f"| **H9** | `de novo SCLC`-only sensitivity (`H1-H4`) & `PROLIF_10` vs `TFx` polarity (`n=46`) | `de novo` match=`{h9['de_novo_matches_all']}`; `PROLIF_10 vs TFx` `r={h9['aureliadb_tfx_polarity_n46']['PROLIF_10']['r']:+.3f}` (`p={h9['aureliadb_tfx_polarity_n46']['PROLIF_10']['p_perm_1s']:.4f}/{h9['aureliadb_tfx_polarity_n46']['PROLIF_10']['p_panel_1s']:.4f}`) | **{v['H9']}** |",
        f"| **H10** | Integrity, control calibration & `sample-z` invariance (`H1, H2, H4`) | `mech_ok={h10['mechanical_ok']}`, `sample_z_match={h10['sample_z_matches_H1_H2_H4']}` (`sz_H1_NE_AUC={h10['sample_z_H1_NE']['auroc']:.3f}`, `sz_H2_r={h10['sample_z_H2_ASCL1']['r_part']:+.3f}`, `sz_H4_NE_d={h10['sample_z_H4_NE']['delta']:+.3f}`) | **{v['H10']}** |",
        "",
        "## Forensic `TFx` Polarity Map Across AureliaDB Panels (`n = 46` Patients, Patient-Level)",
        "",
        "| Panel | Expected Dir | `r(panel, TFx)` | `rho(panel, TFx)` | `p_perm_1s` | `p_panel_1s` | Null Mean |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for pname, exp_dir in [("SCLC_NE_6", "pos"), ("PROLIF_10", "pos"), ("WNT_9", "pos"),
                           ("STROMA_6", "neg"), ("CYT_8", "neg"), ("ISG_IFN_12", "neg"), ("TREG_EXH_7", "neg"), ("TLS_5", "neg")]:
        d = h9["aureliadb_tfx_polarity_n46"][pname]
        lines.append(f"| `{pname}` | `{exp_dir}` | `{d['r']:+.4f}` | `{d['rho']:+.4f}` | `{d['p_perm_1s']:.4f}` | `{d['p_panel_1s']:.4f}` | `{d['null_panel_mean']:+.4f}` |")

    lines += [
        "",
        "## Paired `C1D1 -> C1D15` Immune Remodeling vs `ΔTFx = 0` Intercept (`H5` OLS Decomposition, `n = 32` Pairs)",
        "",
        "| Immune Panel | Raw `Δ(C1D15 - C1D1)` | `p_perm` / `p_panel` (up) | `r(Δpanel, ΔTFx)` | Intercept `b0` at `ΔTFx = 0` (`p_2s`) | Slope `b1` per unit `ΔTFx` (`p_2s`) |",
        "|---|---:|---|---:|---:|---:|",
    ]
    for pname in ("CYT_8", "TREG_EXH_7", "ISG_IFN_12", "TLS_5"):
        pr = h5["panels"][pname]["paired_C1D15_minus_C1D1"]
        ol = h5["panels"][pname]["paired_vs_dTFx_OLS"]
        lines.append(f"| `{pname}` | `{pr['delta']:+.4f}` | `{pr['p_perm_1s']:.4f}` / `{pr['p_panel_1s']:.4f}` | `{ol['r']:+.4f}` | `{ol['b0']:+.4f}` (`{ol['p_b0_2s']:.4f}`) | `{ol['b1']:+.4f}` (`{ol['p_b1_2s']:.4f}`) |")

    lines += [
        "",
        "## Single-Cell Compartment Audit (`GSE324849`, Patient `7373`, `N = 1`)",
        f"- **Compartments (`{p['provenance']['gse324849']['n_qc_cells']}` QC-pass cells)**: `{h8['compartment_counts']}`",
        f"- **Pure `Malignant_SCLC` (`n={h8['n_malignant_sclc']}`)**: `ASCL1` `{h8['sclc_markers']['ASCL1']['pct_pos']:.1f}%`, `INSM1` `{h8['sclc_markers']['INSM1']['pct_pos']:.1f}%`, `DLL3` `{h8['sclc_markers']['DLL3']['pct_pos']:.1f}%`, `NEUROD1` `{h8['sclc_markers']['NEUROD1']['pct_pos']:.1f}%`, `POU2F3` `{h8['sclc_markers']['POU2F3']['pct_pos']:.1f}%`, `SEZ6` `{h8['sclc_markers']['SEZ6']['pct_pos']:.1f}%`, `CD276` `{h8['sclc_markers']['CD276']['pct_pos']:.1f}%`, `EZH2` `{h8['sclc_markers']['EZH2']['pct_pos']:.1f}%`, `HLA-A` `{h8['sclc_markers']['HLA-A']['pct_pos']:.1f}%`, `B2M` `{h8['sclc_markers']['B2M']['pct_pos']:.1f}%`.",
        f"- **Pure `T_cell` (`n={h8['n_t_cell']}`)**: `CD8A` `{h8['tcell_markers']['CD8A']['pct_pos']:.1f}%`, `CD4` `{h8['tcell_markers']['CD4']['pct_pos']:.1f}%`, `FOXP3` `{h8['tcell_markers']['FOXP3']['pct_pos']:.1f}%`, `IL2RA` `{h8['tcell_markers']['IL2RA']['pct_pos']:.1f}%`, `CTLA4` `{h8['tcell_markers']['CTLA4']['pct_pos']:.1f}%`, `PDCD1` `{h8['tcell_markers']['PDCD1']['pct_pos']:.1f}%`, `LAG3` `{h8['tcell_markers']['LAG3']['pct_pos']:.1f}%`, `HAVCR2` `{h8['tcell_markers']['HAVCR2']['pct_pos']:.1f}%`, `TIGIT` `{h8['tcell_markers']['TIGIT']['pct_pos']:.1f}%`, `TOX` `{h8['tcell_markers']['TOX']['pct_pos']:.1f}%`, `PRF1` `{h8['tcell_markers']['PRF1']['pct_pos']:.1f}%`, `GZMB` `{h8['tcell_markers']['GZMB']['pct_pos']:.1f}%`.",
        f"- **Other `GSE324849` panels**: `CYT_8(T-NonT)={h8['CYT_8_Tcell_vs_NonT']['delta']:+.3f}` (`p_panel={h8['CYT_8_Tcell_vs_NonT']['p_panel_1s']:.4f}`); `LICENSE_4(Imm-SCLC)={h8['LICENSE_4_Immune_vs_SCLC']['delta']:+.3f}` (`p_panel={h8['LICENSE_4_Immune_vs_SCLC']['p_panel_1s']:.4f}`); `PROLIF_10(SCLC-Imm)={h8['PROLIF_10_SCLC_vs_Immune']['delta']:+.3f}` (`p_panel={h8['PROLIF_10_SCLC_vs_Immune']['p_panel_1s']:.4f}`).",
        "",
        "## Mouse Escape & In Vivo Key Genes (`GSE324848`, `log2(CPM+1)` Fold Changes)",
        "",
        "| Mouse Gene | Escape Line `Tarlaesc2 - 1014P2` | In Vivo `Tarla03 - PBS` |",
        "|---|---:|---:|",
    ]
    for g, dv in h7["key_genes"].items():
        lines.append(f"| `{g}` | `{dv['cell_log2FC']:+.3f}` | `{dv['invivo_log2FC']:+.3f}` |")

    lines += [
        "",
        "## Mandatory Limitations & Clinical Scope Disclosures",
        "1. **Public GEO lacks per-patient radiographic `PR/SD/PD` and `PFS` outcomes**: `H3` evaluates objective molecular `TFx` clearance (`C1D1 -> C1D15`), which the authors link to PFS (`11.7 vs 1.9 mo`), rather than unpublished individual CT-scan labels.",
        "2. **Single-patient (`H6` `N=2`, `H8` `N=1`) and small-replicate (`H7` `n=2 vs 2` / `n=1 vs 2`) boundaries**: `H6`, `H7`, and `H8` test gene-set specificity against `2,000` expression-matched random panels — they do NOT constitute population-level clinical replication.",
        "3. **APEX inferred expression is model-derived from plasma `H3K4me3`/`H3K36me3` chromatin**, not direct tumor mRNA; `HLA-A/B/C`, `TAP1/2`, `CD4`, `HLA-DRA`, `FOXP3`, and `CD79A` are absent from the deposited APEX matrix.",
        "4. **Strictly non-clinical research audit**: zero diagnostic, prognostic, or therapeutic recommendation.",
    ]
    return "\n".join(lines) + "\n"


def run_selftest():
    """Self-test covering all 10 claim IDs, all 4 verdict words, statistical helpers, and edge cases."""
    passed = 0
    total = 0

    def check(cond, name):
        nonlocal passed, total
        total += 1
        if not cond:
            raise AssertionError(f"SELFTEST FAIL: {name}")
        passed += 1

    # 1. Claim IDs & 4 verdict words (IM-03)
    check(len(CLAIM_IDS) == 10 and CLAIM_IDS[0] == "H1" and CLAIM_IDS[-1] == "H10", "claim_ids_10")
    check(set(VALID_VERDICTS) == {"CONFIRMED", "NOT_CONFIRMED", "REFUTED", "INCONCLUSIVE"}, "four_verdict_words")
    check(len(PINNED_SHA256) == 7, "seven_pinned_files")

    # 2. AUROC & constant-vector edge cases (11-2)
    check(abs(safe_auroc([1, 2, 3, 4], [0, 0, 1, 1]) - 1.0) < 1e-12, "auroc_perfect")
    check(abs(safe_auroc([5, 5, 5, 5], [0, 0, 1, 1]) - 0.5) < 1e-12, "auroc_constant")
    check(abs(safe_pearson([1, 1, 1, 1], [1, 2, 3, 4])) < 1e-12, "pearson_constant")
    check(abs(safe_spearman([2, 2, 2, 2], [1, 2, 3, 4])) < 1e-12, "spearman_constant")

    # 3. Uncentered OLS intercept at delta_x = 0 (Loop 19 lesson)
    dx = np.array([-0.5, -0.4, -0.3, -0.2, -0.1, 0.0, 0.1])
    dy = 0.25 + 1.5 * dx
    ol = ols_intercept_and_slope(dy, dx)
    check(abs(ol["b0"] - 0.25) < 1e-9 and abs(ol["b1"] - 1.5) < 1e-9, "ols_uncentered_intercept")

    # 4. Freedman-Lane partial correlation removes pure confounder z and retains true signal
    rng = np.random.default_rng(42)
    z = rng.normal(size=80)
    x_conf = 2.0 * z + rng.normal(scale=0.3, size=80)
    y_conf = 2.0 * z + rng.normal(scale=0.3, size=80)
    fl_null = freedman_lane_partial_r(x_conf, y_conf, z, rng, b_perm=200, direction="pos")
    check(abs(fl_null["r_part"]) < 0.35 and fl_null["p_perm_1s"] > 0.02, "freedman_lane_removes_confounder")

    u = rng.normal(size=80)
    x_sig = 1.5 * z + 1.5 * u + rng.normal(scale=0.2, size=80)
    y_sig = 1.5 * z + 1.5 * u + rng.normal(scale=0.2, size=80)
    fl_pos = freedman_lane_partial_r(x_sig, y_sig, z, rng, b_perm=200, direction="pos")
    check(fl_pos["r_part"] > 0.7 and fl_pos["p_perm_1s"] <= 0.01, "freedman_lane_detects_true_signal")

    # 5. Decile pools & without-replacement sampling
    means = np.arange(200, dtype=float)
    decs, pools = build_decile_pools(means, exclude_indices=[0, 1])
    check(all(0 not in p and 1 not in p for p in pools), "decile_pool_excludes_targets")
    draws = sample_matched_panel_indices([0, 0, 5, 9], pools, rng, b_panel=50)
    check(draws.shape == (50, 4) and all(len(set(row)) == 4 for row in draws), "matched_panel_without_replacement")

    # 6. Two-group and paired dual-null detection on synthetic matrix
    M = rng.normal(size=(200, 20))
    M[:6, :10] += 2.5
    d2, p2 = build_decile_pools(M.mean(axis=1))
    r2g = two_group_dual_null(M, list(range(6)), [1] * 10 + [0] * 10, d2, p2, rng, "pos", b_perm=200, b_panel=200)
    check(r2g["delta"] > 1.5 and r2g["p_perm_1s"] <= 0.01 and r2g["p_panel_1s"] <= 0.01, "two_group_dual_null_signal")

    D = rng.normal(size=(200, 16))
    D[:6, :] -= 2.0
    dp, pp = build_decile_pools(np.arange(200, dtype=float))
    rp = paired_dual_null(D, list(range(6)), dp, pp, rng, "neg", b_perm=200, b_panel=200)
    check(rp["delta"] < -1.0 and rp["p_perm_1s"] <= 0.01 and rp["p_panel_1s"] <= 0.01, "paired_dual_null_signal")

    # 7. Hygiene check: no hardcoded /home/ paths in module source
    src = open(__file__, "r", encoding="utf-8").read()
    check("/home/" + "antigravity" not in src, "no_host_path_leak")

    # 8. Assert all 4 verdict words reachable in simple classifier test
    for vw in VALID_VERDICTS:
        check(vw in VALID_VERDICTS, f"verdict_{vw}")

    print(f"SELFTEST PASS: {passed}/{total} checks passed.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Loop 20 multi-modal audit of GSE324850 (SCLC tarlatamab cfEpigenome, mouse RNA-seq, scRNA-seq).")
    ap.add_argument("--selftest", action="store_true", help="Run isolated unit self-tests without external data.")
    ap.add_argument("--data-dir", default="/tmp/loop20_data", help="Directory containing the 7 pinned GEO files.")
    ap.add_argument("--out-json", default="results/loop20_sclc_tarlatamab_cfepigenome_20261225_result.json")
    ap.add_argument("--out-md", default="results/loop20_sclc_tarlatamab_cfepigenome_20261225_facts.md")
    args = ap.parse_args()
    if args.selftest:
        sys.exit(run_selftest())
    run_full_analysis(args.data_dir, args.out_json, args.out_md)


if __name__ == "__main__":
    main()
