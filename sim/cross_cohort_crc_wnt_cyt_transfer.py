#!/usr/bin/env python3
"""
Loop 5 (Cross-Cohort Synthesis): Testing surviving AureliaDB / OncoGraph signals
from Loops 1, 2, and 4 across three independent European human CRC cohorts
(GSE39582 France, GSE13294 Denmark/Australia, GSE18088 Germany; n=744 tumors).

Pre-registered in protocol/CROSS-COHORT-CRC-WNT-CYT-TRANSFER-PREREG.md.
Research only; not human-checked; zero clinical claims.
"""

from __future__ import annotations

import argparse
import collections
import gzip
import hashlib
import json
import math
import os
import sys
import time
from typing import Dict, List, Sequence, Tuple

import numpy as np
from scipy.optimize import minimize
from scipy.stats import rankdata

# Pinned input SHA-256 hashes (verified before pre-registration lock)
EXPECTED_SHA256 = {
    "GPL570.annot.gz": "d7cd44352127b1e34f3a720ebea86093ef255a38f1612a85a2962b71bde8f394",
    "GSE39582_series_matrix.txt.gz": "5b88fa71c5268fa1a6ac52b062ee6e676def6c997ab4a09c36ea7acd90ef3968",
    "GSE13294_series_matrix.txt.gz": "80b213836353e3beec13a120772e829643f4eda149bd83afdeb6cf23778b658f",
    "GSE18088_series_matrix.txt.gz": "e1888c1a8e495f7ee98ca9b376af3cd8beeecef3614a41af1f79fbf20a30699a",
}

# Verbatim surviving gene programs from AureliaDB / OncoGraph (Loops 1, 2, 4)
WNT_9 = ["AXIN2", "LGR5", "MYC", "CCND1", "LEF1", "TCF7", "ASCL2", "NKD1", "SP5"]
CYT_8 = ["CD8A", "CD8B", "CD3E", "CD247", "PRF1", "GZMB", "IFNG", "FASLG"]
BRD9_3 = ["BRD9", "CDK4", "CDKN1B"]
MHCI_2 = ["MLH1", "B2M"]
ALL_TARGETS = set(WNT_9 + CYT_8 + BRD9_3 + MHCI_2)

SEED = 20261215
B_PERM = 2000
B_PANEL = 2000
B_BOOT = 2000
K_POOL = 200

VERDICT_WORDS = ("CONFIRMED", "NOT CONFIRMED", "REFUTED", "INCONCLUSIVE")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_spearman(x: np.ndarray, y: np.ndarray) -> float:
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    if x.size < 3 or x.size != y.size:
        return 0.0
    if np.all(x == x[0]) or np.all(y == y[0]):
        return 0.0
    rx = rankdata(x)
    ry = rankdata(y)
    rx = rx - rx.mean()
    ry = ry - ry.mean()
    denom = float(np.sqrt(np.dot(rx, rx) * np.dot(ry, ry)))
    if denom <= 0.0 or not math.isfinite(denom):
        return 0.0
    val = float(np.dot(rx, ry) / denom)
    return max(-1.0, min(1.0, val))


def safe_auroc(scores: np.ndarray, labels: np.ndarray) -> float:
    scores = np.asarray(scores, dtype=np.float64)
    labels = np.asarray(labels, dtype=np.int64)
    n_pos = int(np.sum(labels == 1))
    n_neg = int(np.sum(labels == 0))
    if n_pos == 0 or n_neg == 0:
        return 0.5
    if np.all(scores == scores[0]):
        return 0.5
    ranks = rankdata(scores)
    sum_pos = float(np.sum(ranks[labels == 1]))
    auc = (sum_pos - n_pos * (n_pos + 1) / 2.0) / float(n_pos * n_neg)
    return float(max(0.0, min(1.0, auc)))


def bootstrap_auroc_ci(
    scores: np.ndarray, labels: np.ndarray, rng: np.random.Generator, n_boot: int = B_BOOT
) -> Tuple[float, float]:
    n = scores.size
    aucs = []
    for _ in range(n_boot):
        idx = rng.integers(0, n, size=n)
        lab = labels[idx]
        if np.any(lab == 1) and np.any(lab == 0):
            aucs.append(safe_auroc(scores[idx], lab))
    if not aucs:
        return 0.5, 0.5
    lo, hi = np.percentile(aucs, [2.5, 97.5])
    return float(lo), float(hi)


def zscore_rows(X: np.ndarray) -> np.ndarray:
    """Unsupervised gene-wise z-score across columns (handles zero-SD rows cleanly)."""
    mu = X.mean(axis=1, keepdims=True)
    sd = X.std(axis=1, ddof=0, keepdims=True)
    Z = np.zeros_like(X, dtype=np.float64)
    mask = sd[:, 0] > 1e-12
    Z[mask] = (X[mask] - mu[mask]) / sd[mask]
    return Z


def fit_l2_logistic(X_train: np.ndarray, y_train: np.ndarray, reg: float = 1.0) -> Tuple[np.ndarray, float]:
    """L2-regularized logistic regression via L-BFGS-B. X_train is (n_samples, n_features)."""
    n, p = X_train.shape
    y = y_train.astype(np.float64)

    def loss_and_grad(params: np.ndarray) -> Tuple[float, np.ndarray]:
        w = params[:p]
        b = params[p]
        z = np.clip(X_train @ w + b, -30.0, 30.0)
        # Stable log(1 + exp(z)) - y*z
        loss = float(np.mean(np.logaddexp(0.0, z) - y * z) + 0.5 * (reg / n) * np.dot(w, w))
        prob = 1.0 / (1.0 + np.exp(-z))
        diff = (prob - y) / n
        gw = X_train.T @ diff + (reg / n) * w
        gb = float(np.sum(diff))
        return loss, np.concatenate([gw, [gb]])

    res = minimize(loss_and_grad, np.zeros(p + 1, dtype=np.float64), jac=True, method="L-BFGS-B")
    return res.x[:p].copy(), float(res.x[p])


def parse_gpl570(annot_path: str) -> Dict[str, str]:
    probe_to_gene: Dict[str, str] = {}
    with gzip.open(annot_path, "rt", encoding="utf-8", errors="replace") as f:
        in_table = False
        for line in f:
            if line.startswith("!platform_table_begin"):
                in_table = True
                f.readline()
                continue
            if line.startswith("!platform_table_end"):
                break
            if in_table:
                parts = line.rstrip("\n").split("\t")
                if len(parts) < 3:
                    continue
                pid = parts[0].strip()
                raw_sym = parts[2].strip()
                if not raw_sym or "///" in raw_sym:
                    continue
                probe_to_gene[pid] = raw_sym
    return probe_to_gene


def load_geo_cohort(
    matrix_path: str,
    probe_to_gene: Dict[str, str],
    cohort_name: str,
) -> Dict[str, object]:
    """Load GEO series matrix, verify numeric completeness, aggregate single-symbol genes."""
    sample_gsms: List[str] = []
    char_rows: List[List[str]] = []
    gene_sums: Dict[str, np.ndarray] = {}
    gene_cnts: Dict[str, int] = {}
    n_rows = 0
    n_cols = 0
    bad_rows = 0

    with gzip.open(matrix_path, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            if line.startswith("!Sample_geo_accession"):
                sample_gsms = [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith("!Sample_characteristics_ch1"):
                char_rows.append([x.strip('"') for x in line.rstrip("\n").split("\t")[1:]])
            elif line.startswith("!series_matrix_table_begin"):
                hdr = f.readline().rstrip("\n").split("\t")
                n_cols = len(hdr) - 1
                for row in f:
                    if row.startswith("!series_matrix_table_end"):
                        break
                    parts = row.rstrip("\n").split("\t")
                    if not parts or not parts[0]:
                        continue
                    n_rows += 1
                    if len(parts) - 1 != n_cols:
                        bad_rows += 1
                        continue
                    pid = parts[0].strip('"')
                    g = probe_to_gene.get(pid)
                    try:
                        vals = np.array([float(x.strip().strip('"')) for x in parts[1:]], dtype=np.float64)
                    except ValueError:
                        bad_rows += 1
                        continue
                    if not np.all(np.isfinite(vals)):
                        bad_rows += 1
                        continue
                    if g is not None:
                        if g not in gene_sums:
                            gene_sums[g] = vals
                            gene_cnts[g] = 1
                        else:
                            gene_sums[g] += vals
                            gene_cnts[g] += 1
                break

    if bad_rows > 0:
        raise ValueError(f"{cohort_name}: detected {bad_rows} bad/nonfinite rows")

    # Parse cohort-specific MMR/MSI labels and optional sidedness
    labels = np.full(n_cols, -1, dtype=np.int64)  # 1 = dMMR/MSI, 0 = pMMR/MSS, -1 = excluded/normal
    is_normal = np.zeros(n_cols, dtype=bool)
    sidedness = ["" for _ in range(n_cols)]

    if cohort_name == "GSE39582":
        for row in char_rows:
            if any("Non Tumoral" in v for v in row):
                for i, v in enumerate(row):
                    if "Non Tumoral" in v:
                        is_normal[i] = True
            if any(v.startswith("mmr.status:") for v in row):
                for i, v in enumerate(row):
                    vl = v.lower()
                    if "dmmr" in vl:
                        labels[i] = 1
                    elif "pmmr" in vl:
                        labels[i] = 0
            if any(v.startswith("tumor.location:") for v in row):
                for i, v in enumerate(row):
                    vl = v.lower()
                    if "proximal" in vl:
                        sidedness[i] = "proximal"
                    elif "distal" in vl:
                        sidedness[i] = "distal"
        labels[is_normal] = -1
    elif cohort_name == "GSE13294":
        for row in char_rows:
            if any(v in ("MSI", "MSS") for v in row):
                for i, v in enumerate(row):
                    if v == "MSI":
                        labels[i] = 1
                    elif v == "MSS":
                        labels[i] = 0
    elif cohort_name == "GSE18088":
        for row in char_rows:
            if any("microsatellite status:" in v.lower() for v in row):
                for i, v in enumerate(row):
                    vl = v.lower()
                    if "msi-high" in vl or "msi-h" in vl:
                        labels[i] = 1
                    elif "mss" in vl:
                        labels[i] = 0
    else:
        raise ValueError(f"Unknown cohort_name: {cohort_name}")

    genes = sorted(gene_sums.keys())
    X_all = np.vstack([gene_sums[g] / gene_cnts[g] for g in genes])
    keep = labels >= 0
    X_tumor = X_all[:, keep]
    y_tumor = labels[keep]
    side_tumor = [sidedness[i] for i in range(n_cols) if keep[i]]

    return {
        "name": cohort_name,
        "genes": genes,
        "X_tumor": X_tumor,
        "y_tumor": y_tumor,
        "sidedness": side_tumor,
        "n_probes_total": n_rows,
        "n_samples_total": n_cols,
        "n_normal": int(np.sum(is_normal)),
        "n_labeled_tumor": int(np.sum(keep)),
        "n_dmmr_msi": int(np.sum(y_tumor == 1)),
        "n_pmmr_mss": int(np.sum(y_tumor == 0)),
        "bad_rows": bad_rows,
    }


def build_matched_pools(
    means: np.ndarray,
    g2i: Dict[str, int],
    bg_indices: np.ndarray,
    target_genes: Sequence[str],
    k_pool: int = K_POOL,
) -> List[np.ndarray]:
    bg_means = means[bg_indices]
    order = np.argsort(bg_means)
    bg_sorted = bg_indices[order]
    bg_means_sorted = bg_means[order]
    k_eff = min(k_pool, bg_sorted.size)
    pools: List[np.ndarray] = []
    for g in target_genes:
        m = means[g2i[g]]
        pos = int(np.searchsorted(bg_means_sorted, m))
        lo = max(0, pos - k_eff // 2)
        hi = min(bg_sorted.size, lo + k_eff)
        lo = max(0, hi - k_eff)
        pools.append(bg_sorted[lo:hi])
    return pools


def panel_diff_test(
    X: np.ndarray,
    group_a: np.ndarray,
    group_b: np.ndarray,
    target_idx: np.ndarray,
    pools: List[np.ndarray],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
) -> Dict[str, object]:
    """Directional composite mean(group_a) - mean(group_b) with dual-null controls."""
    n_a = int(group_a.size)
    n_b = int(group_b.size)
    idx_ab = np.concatenate([group_a, group_b])
    diff_all = X[:, group_a].mean(axis=1) - X[:, group_b].mean(axis=1)
    per_gene = diff_all[target_idx]
    obs = float(per_gene.mean())

    # 1. Sample-label permutation (vectorized over target genes)
    sub = X[target_idx][:, idx_ab]  # (k, n_a + n_b)
    sub_score = sub.mean(axis=0)  # (n_ab,)
    n_ab = sub_score.size
    total_sum = float(sub_score.sum())
    # Draw b_perm random group_a selections
    perm_ge = 0
    for _ in range(b_perm):
        sel = rng.choice(n_ab, size=n_a, replace=False)
        sum_a = float(sub_score[sel].sum())
        d = sum_a / n_a - (total_sum - sum_a) / n_b
        if d >= obs - 1e-12:
            perm_ge += 1
    p_perm = float((1 + perm_ge) / (b_perm + 1))

    # 2. Expression-matched random panels
    rand_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools])  # (k, b_panel)
    null_comp = diff_all[rand_idx].mean(axis=0)
    p_panel = float((1 + np.sum(null_comp >= obs - 1e-12)) / (b_panel + 1))

    return {
        "composite": obs,
        "n_pos_genes": int(np.sum(per_gene > 0.0)),
        "n_genes": int(target_idx.size),
        "per_gene_diff": [float(v) for v in per_gene],
        "p_perm": p_perm,
        "p_panel": p_panel,
        "null_panel_mean": float(null_comp.mean()),
        "null_panel_sd": float(null_comp.std()),
    }


def evaluate_cohort(
    cohort: Dict[str, object],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
    b_boot: int = B_BOOT,
) -> Dict[str, object]:
    genes: List[str] = cohort["genes"]  # type: ignore[assignment]
    g2i = {g: i for i, g in enumerate(genes)}
    X: np.ndarray = cohort["X_tumor"]  # type: ignore[assignment]
    y: np.ndarray = cohort["y_tumor"]  # type: ignore[assignment]
    n_samples = int(y.size)
    idx_msi = np.where(y == 1)[0]
    idx_mss = np.where(y == 0)[0]

    means = X.mean(axis=1)
    bg_indices = np.array([i for i, g in enumerate(genes) if g not in ALL_TARGETS], dtype=np.int64)
    Z = zscore_rows(X)

    wnt_idx = np.array([g2i[g] for g in WNT_9], dtype=np.int64)
    cyt_idx = np.array([g2i[g] for g in CYT_8], dtype=np.int64)
    brd9_i, cdk4_i, cdkn1b_i = g2i["BRD9"], g2i["CDK4"], g2i["CDKN1B"]
    mlh1_i, b2m_i = g2i["MLH1"], g2i["B2M"]

    pools_wnt = build_matched_pools(means, g2i, bg_indices, WNT_9)
    pools_cyt = build_matched_pools(means, g2i, bg_indices, CYT_8)
    pools_cdk = build_matched_pools(means, g2i, bg_indices, ["CDK4", "CDKN1B"])

    # Sanity readout: MLH1 drop in dMMR/MSI vs pMMR/MSS
    mlh1_diff = float(X[mlh1_i, idx_msi].mean() - X[mlh1_i, idx_mss].mean())

    # H1: WNT_9 higher in pMMR/MSS than dMMR/MSI
    h1 = panel_diff_test(X, idx_mss, idx_msi, wnt_idx, pools_wnt, rng, b_perm=b_perm, b_panel=b_panel)
    h1["per_gene"] = dict(zip(WNT_9, h1.pop("per_gene_diff")))
    h1["pass"] = bool(h1["composite"] >= 0.25 and h1["p_perm"] < 0.05 and h1["p_panel"] < 0.05)

    # H2: CYT_8 higher in dMMR/MSI than pMMR/MSS
    h2 = panel_diff_test(X, idx_msi, idx_mss, cyt_idx, pools_cyt, rng, b_perm=b_perm, b_panel=b_panel)
    h2["per_gene"] = dict(zip(CYT_8, h2.pop("per_gene_diff")))
    h2["pass"] = bool(h2["composite"] >= 0.25 and h2["p_perm"] < 0.05 and h2["p_panel"] < 0.05)

    # H3: Inverse coupling Spearman(z_WNT_9, z_CYT_8) <= -0.15
    z_wnt = Z[wnt_idx].mean(axis=0)
    z_cyt = Z[cyt_idx].mean(axis=0)
    obs_rho = safe_spearman(z_wnt, z_cyt)
    rho_within_mss = safe_spearman(z_wnt[idx_mss], z_cyt[idx_mss])
    rho_within_msi = safe_spearman(z_wnt[idx_msi], z_cyt[idx_msi])

    # Patient-shuffle permutation for H3 (one-sided negative)
    rw = rankdata(z_wnt)
    rc = rankdata(z_cyt)
    rw_c = rw - rw.mean()
    rc_c = rc - rc.mean()
    denom_h3 = float(np.sqrt(np.dot(rw_c, rw_c) * np.dot(rc_c, rc_c)))
    perm_le = 0
    for _ in range(b_perm):
        r_p = float(np.dot(rw_c, rc_c[rng.permutation(n_samples)]) / denom_h3) if denom_h3 > 0 else 0.0
        if r_p <= obs_rho + 1e-12:
            perm_le += 1
    p_perm_h3 = float((1 + perm_le) / (b_perm + 1))

    # Matched-random (9, 8) panel pairs for H3 & H4 (shared random panel draws)
    rand_wnt_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools_wnt])  # (9, B)
    rand_cyt_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools_cyt])  # (8, B)

    null_rhos = np.empty(b_panel, dtype=np.float64)
    null_aucs = np.empty(b_panel, dtype=np.float64)
    for b in range(b_panel):
        zw_b = Z[rand_wnt_idx[:, b]].mean(axis=0)
        zc_b = Z[rand_cyt_idx[:, b]].mean(axis=0)
        null_rhos[b] = safe_spearman(zw_b, zc_b)
        null_aucs[b] = safe_auroc(zc_b - zw_b, y)

    p_panel_h3 = float((1 + np.sum(null_rhos <= obs_rho + 1e-12)) / (b_panel + 1))
    h3 = {
        "spearman_rho": obs_rho,
        "rho_within_pmmr_mss": rho_within_mss,
        "rho_within_dmmr_msi": rho_within_msi,
        "p_perm": p_perm_h3,
        "p_panel": p_panel_h3,
        "null_panel_mean": float(null_rhos.mean()),
        "null_panel_sd": float(null_rhos.std()),
        "pass": bool(obs_rho <= -0.15 and p_perm_h3 < 0.05 and p_panel_h3 < 0.05),
    }

    # H4: Parameter-free zero-refit surviving composite S_cross = z_CYT - z_WNT
    s_cross = z_cyt - z_wnt
    obs_auc = safe_auroc(s_cross, y)
    auc_ci_lo, auc_ci_hi = bootstrap_auroc_ci(s_cross, y, rng, n_boot=b_boot)
    perm_ge_h4 = 0
    for _ in range(b_perm):
        if safe_auroc(s_cross, rng.permutation(y)) >= obs_auc - 1e-12:
            perm_ge_h4 += 1
    p_perm_h4 = float((1 + perm_ge_h4) / (b_perm + 1))
    p_panel_h4 = float((1 + np.sum(null_aucs >= obs_auc - 1e-12)) / (b_panel + 1))
    null_auc_mean = float(null_aucs.mean())
    null_share = float((null_auc_mean - 0.5) / max(1e-12, obs_auc - 0.5)) if obs_auc > 0.5 else 1.0
    h4 = {
        "auroc": obs_auc,
        "ci95": [auc_ci_lo, auc_ci_hi],
        "p_perm": p_perm_h4,
        "p_panel": p_panel_h4,
        "null_panel_auroc_mean": null_auc_mean,
        "null_panel_auroc_sd": float(null_aucs.std()),
        "null_panel_auroc_p95": float(np.percentile(null_aucs, 95)),
        "matched_null_share": null_share,
        "pass": bool(obs_auc >= 0.80 and p_perm_h4 < 0.05 and p_panel_h4 < 0.05),
    }

    # H5: Loop 1 BRD9 -> CDK4 (+) / CDKN1B (-) boundary check
    r_brd9_cdk4 = safe_spearman(X[brd9_i], X[cdk4_i])
    r_brd9_cdkn1b = safe_spearman(X[brd9_i], X[cdkn1b_i])
    d_brd9 = float(r_brd9_cdk4 - r_brd9_cdkn1b)

    # Vectorized Spearman of BRD9 with every background gene in the two pools
    r_brd9 = rankdata(X[brd9_i])
    r_brd9_c = r_brd9 - r_brd9.mean()
    n_brd9 = float(np.sqrt(np.dot(r_brd9_c, r_brd9_c)))
    r_cdk4 = rankdata(X[cdk4_i])
    r_cdkn1b = rankdata(X[cdkn1b_i])
    r_cdk4_c = r_cdk4 - r_cdk4.mean()
    r_cdkn1b_c = r_cdkn1b - r_cdkn1b.mean()
    n_cdk4 = float(np.sqrt(np.dot(r_cdk4_c, r_cdk4_c)))
    n_cdkn1b = float(np.sqrt(np.dot(r_cdkn1b_c, r_cdkn1b_c)))

    perm_ge_h5 = 0
    for _ in range(b_perm):
        p_idx = rng.permutation(n_samples)
        rb_p = r_brd9_c[p_idx]
        c1 = float(np.dot(rb_p, r_cdk4_c) / (n_brd9 * n_cdk4)) if (n_brd9 > 0 and n_cdk4 > 0) else 0.0
        c2 = float(np.dot(rb_p, r_cdkn1b_c) / (n_brd9 * n_cdkn1b)) if (n_brd9 > 0 and n_cdkn1b > 0) else 0.0
        if (c1 - c2) >= d_brd9 - 1e-12:
            perm_ge_h5 += 1
    p_perm_h5 = float((1 + perm_ge_h5) / (b_perm + 1))

    # Precompute Spearman(BRD9, g) for all unique genes in pools_cdk[0] union pools_cdk[1]
    uniq_cdk_bg = np.unique(np.concatenate([pools_cdk[0], pools_cdk[1]]))
    rho_map = {int(gi): safe_spearman(X[brd9_i], X[int(gi)]) for gi in uniq_cdk_bg}
    r_pool0 = np.array([rho_map[int(gi)] for gi in pools_cdk[0]], dtype=np.float64)
    r_pool1 = np.array([rho_map[int(gi)] for gi in pools_cdk[1]], dtype=np.float64)
    null_d_brd9 = rng.choice(r_pool0, size=b_panel, replace=True) - rng.choice(r_pool1, size=b_panel, replace=True)
    p_panel_h5 = float((1 + np.sum(null_d_brd9 >= d_brd9 - 1e-12)) / (b_panel + 1))

    h5 = {
        "rho_brd9_cdk4": r_brd9_cdk4,
        "rho_brd9_cdkn1b": r_brd9_cdkn1b,
        "d_brd9": d_brd9,
        "p_perm": p_perm_h5,
        "p_panel": p_panel_h5,
        "null_panel_mean": float(null_d_brd9.mean()),
        "null_panel_sd": float(null_d_brd9.std()),
        "pass": bool(d_brd9 >= 0.15 and r_brd9_cdk4 > 0.0 and r_brd9_cdkn1b < 0.0 and p_perm_h5 < 0.05 and p_panel_h5 < 0.05),
    }

    # H6: B2M-low (bottom quartile within dMMR/MSI) vs pMMR/MSS CYT_8 persistence
    b2m_msi_vals = X[b2m_i, idx_msi]
    q25_n = max(1, int(idx_msi.size // 4))
    order_b2m = np.argsort(b2m_msi_vals)
    idx_b2m_low_msi = idx_msi[order_b2m[:q25_n]]
    idx_b2m_hi_msi = idx_msi[order_b2m[q25_n:]]
    h6 = panel_diff_test(X, idx_b2m_low_msi, idx_mss, cyt_idx, pools_cyt, rng, b_perm=b_perm, b_panel=b_panel)
    h6["per_gene"] = dict(zip(CYT_8, h6.pop("per_gene_diff")))
    h6["n_b2m_low_msi"] = int(idx_b2m_low_msi.size)
    h6["b2m_mean_low_msi"] = float(X[b2m_i, idx_b2m_low_msi].mean())
    h6["b2m_mean_hi_msi"] = float(X[b2m_i, idx_b2m_hi_msi].mean())
    h6["b2m_mean_mss"] = float(X[b2m_i, idx_mss].mean())
    h6["pass"] = bool(h6["composite"] >= 0.25 and h6["p_perm"] < 0.05 and h6["p_panel"] < 0.05)

    # Descriptive anatomical sidedness sensitivity check (GSE39582 only)
    sidedness_sensitivity: Dict[str, object] = {}
    sides: List[str] = cohort["sidedness"]  # type: ignore[assignment]
    if any(s in ("proximal", "distal") for s in sides):
        for sname in ("proximal", "distal"):
            s_idx = np.array([i for i, s in enumerate(sides) if s == sname], dtype=np.int64)
            s_msi = s_idx[y[s_idx] == 1]
            s_mss = s_idx[y[s_idx] == 0]
            if s_msi.size >= 3 and s_mss.size >= 3:
                c_wnt_s = float(X[wnt_idx][:, s_mss].mean() - X[wnt_idx][:, s_msi].mean())
                c_cyt_s = float(X[cyt_idx][:, s_msi].mean() - X[cyt_idx][:, s_mss].mean())
                rho_s = safe_spearman(z_wnt[s_idx], z_cyt[s_idx])
                auc_s = safe_auroc(s_cross[s_idx], y[s_idx])
                sidedness_sensitivity[sname] = {
                    "n_dmmr_msi": int(s_msi.size),
                    "n_pmmr_mss": int(s_mss.size),
                    "c_wnt": c_wnt_s,
                    "c_cyt": c_cyt_s,
                    "rho_wnt_cyt": rho_s,
                    "auroc_s_cross": auc_s,
                }

    # Export 17-gene standardized feature matrix (CYT_8 + WNT_9) for frozen cross-cohort L2 logistic transfer
    feat17_idx = np.concatenate([cyt_idx, wnt_idx])
    X17_z = Z[feat17_idx].T.copy()  # (n_samples, 17)

    return {
        "name": cohort["name"],
        "n_probes_total": cohort["n_probes_total"],
        "n_samples_total": cohort["n_samples_total"],
        "n_normal": cohort["n_normal"],
        "n_labeled_tumor": cohort["n_labeled_tumor"],
        "n_dmmr_msi": cohort["n_dmmr_msi"],
        "n_pmmr_mss": cohort["n_pmmr_mss"],
        "mlh1_log2fc_dmmr_vs_pmmr": mlh1_diff,
        "H1": h1,
        "H2": h2,
        "H3": h3,
        "H4": h4,
        "H5": h5,
        "H6": h6,
        "sidedness_sensitivity": sidedness_sensitivity,
        "_X17_z": X17_z,
        "_y": y,
    }


def evaluate_frozen_transfers(
    cohort_results: Dict[str, Dict[str, object]],
    rng: np.random.Generator,
    b_boot: int = B_BOOT,
) -> Dict[str, Dict[str, object]]:
    """Train L2 logistic on 17 standardized surviving genes in source cohort ONLY; test frozen in unseen targets."""
    pairs = [
        ("GSE39582", "GSE13294"),
        ("GSE39582", "GSE18088"),
        ("GSE13294", "GSE39582"),
        ("GSE13294", "GSE18088"),
    ]
    transfers: Dict[str, Dict[str, object]] = {}
    for src, dst in pairs:
        X_tr: np.ndarray = cohort_results[src]["_X17_z"]  # type: ignore[assignment]
        y_tr: np.ndarray = cohort_results[src]["_y"]  # type: ignore[assignment]
        X_te: np.ndarray = cohort_results[dst]["_X17_z"]  # type: ignore[assignment]
        y_te: np.ndarray = cohort_results[dst]["_y"]  # type: ignore[assignment]
        w, b = fit_l2_logistic(X_tr, y_tr, reg=1.0)
        scores_te = X_te @ w + b
        auc = safe_auroc(scores_te, y_te)
        lo, hi = bootstrap_auroc_ci(scores_te, y_te, rng, n_boot=b_boot)
        transfers[f"{src}_to_{dst}"] = {
            "source": src,
            "target": dst,
            "auroc": auc,
            "ci95": [lo, hi],
            "pass_ge_080": bool(auc >= 0.80),
        }
    return transfers


def assign_verdicts(
    cohort_results: Dict[str, Dict[str, object]],
    frozen_transfers: Dict[str, Dict[str, object]],
) -> Dict[str, str]:
    c_names = ["GSE39582", "GSE13294", "GSE18088"]

    # H1
    h1_pass = sum(1 for c in c_names if cohort_results[c]["H1"]["pass"])  # type: ignore[index]
    h1_le0 = all(cohort_results[c]["H1"]["composite"] <= 0.0 for c in c_names)  # type: ignore[index]
    v_h1 = "CONFIRMED" if h1_pass == 3 else ("REFUTED" if h1_le0 else "NOT CONFIRMED")

    # H2
    h2_pass = sum(1 for c in c_names if cohort_results[c]["H2"]["pass"])  # type: ignore[index]
    h2_le0 = all(cohort_results[c]["H2"]["composite"] <= 0.0 for c in c_names)  # type: ignore[index]
    v_h2 = "CONFIRMED" if h2_pass == 3 else ("REFUTED" if h2_le0 else "NOT CONFIRMED")

    # H3
    h3_pass = sum(1 for c in c_names if cohort_results[c]["H3"]["pass"])  # type: ignore[index]
    h3_ge0 = all(cohort_results[c]["H3"]["spearman_rho"] >= 0.0 for c in c_names)  # type: ignore[index]
    v_h3 = "CONFIRMED" if h3_pass == 3 else ("REFUTED" if h3_ge0 else "NOT CONFIRMED")

    # H4
    h4_pass = sum(1 for c in c_names if cohort_results[c]["H4"]["pass"])  # type: ignore[index]
    ft_pass = sum(1 for v in frozen_transfers.values() if v["pass_ge_080"])
    mean_scross_auc = float(np.mean([cohort_results[c]["H4"]["auroc"] for c in c_names]))  # type: ignore[index]
    mean_ft_auc = float(np.mean([v["auroc"] for v in frozen_transfers.values()]))  # type: ignore[misc]
    if h4_pass == 3 and ft_pass == len(frozen_transfers):
        v_h4 = "CONFIRMED"
    elif mean_scross_auc <= 0.55 or mean_ft_auc <= 0.55:
        v_h4 = "REFUTED"
    else:
        v_h4 = "NOT CONFIRMED"

    # H5
    h5_pass = sum(1 for c in c_names if cohort_results[c]["H5"]["pass"])  # type: ignore[index]
    h5_pos_all = all(cohort_results[c]["H5"]["d_brd9"] > 0.0 for c in c_names)  # type: ignore[index]
    h5_le0_all = all(cohort_results[c]["H5"]["d_brd9"] <= 0.0 for c in c_names)  # type: ignore[index]
    if h5_pass >= 2 and h5_pos_all:
        v_h5 = "CONFIRMED"
    elif h5_le0_all:
        v_h5 = "REFUTED"
    else:
        v_h5 = "NOT CONFIRMED"

    # H6 (two large cohorts: GSE39582 and GSE13294)
    large = ["GSE39582", "GSE13294"]
    h6_pass = sum(1 for c in large if cohort_results[c]["H6"]["pass"])  # type: ignore[index]
    h6_le0 = all(cohort_results[c]["H6"]["composite"] <= 0.0 for c in large)  # type: ignore[index]
    h6_small_n = any(cohort_results[c]["H6"]["n_b2m_low_msi"] < 10 for c in large)  # type: ignore[index]
    if h6_small_n:
        v_h6 = "INCONCLUSIVE"
    elif h6_pass == 2:
        v_h6 = "CONFIRMED"
    elif h6_le0:
        v_h6 = "REFUTED"
    else:
        v_h6 = "NOT CONFIRMED"

    return {"H1": v_h1, "H2": v_h2, "H3": v_h3, "H4": v_h4, "H5": v_h5, "H6": v_h6}


def run_analysis(data_dir: str, out_path: str) -> Dict[str, object]:
    t0 = time.time()
    # 1. Verify pinned SHA-256 hashes
    verified_hashes: Dict[str, str] = {}
    for fname, expected in EXPECTED_SHA256.items():
        fpath = os.path.join(data_dir, fname)
        if not os.path.exists(fpath):
            raise FileNotFoundError(f"Missing required input file: {fname}")
        actual = sha256_file(fpath)
        if actual != expected:
            raise ValueError(f"SHA-256 mismatch for {fname}: got {actual}, expected {expected}")
        verified_hashes[fname] = actual

    # 2. Parse GPL570 single-symbol annotation
    probe_to_gene = parse_gpl570(os.path.join(data_dir, "GPL570.annot.gz"))

    # 3. Load and evaluate all three independent cohorts
    rng = np.random.default_rng(SEED)
    cohort_results: Dict[str, Dict[str, object]] = {}
    for cname in ("GSE39582", "GSE13294", "GSE18088"):
        c_data = load_geo_cohort(os.path.join(data_dir, f"{cname}_series_matrix.txt.gz"), probe_to_gene, cname)
        cohort_results[cname] = evaluate_cohort(c_data, rng)

    # 4. Frozen cross-cohort L2 logistic transfer
    frozen_transfers = evaluate_frozen_transfers(cohort_results, rng)

    # 5. Assign pre-registered verdicts
    verdicts = assign_verdicts(cohort_results, frozen_transfers)

    # Strip internal numpy arrays before JSON serialization
    clean_cohorts: Dict[str, Dict[str, object]] = {}
    for cname, res in cohort_results.items():
        clean_cohorts[cname] = {k: v for k, v in res.items() if not k.startswith("_")}

    payload: Dict[str, object] = {
        "experiment": "cross_cohort_crc_wnt_cyt_transfer_20261215",
        "preregistration": "protocol/CROSS-COHORT-CRC-WNT-CYT-TRANSFER-PREREG.md",
        "seed": SEED,
        "b_perm": B_PERM,
        "b_panel": B_PANEL,
        "b_boot": B_BOOT,
        "p_floor": 1.0 / (B_PERM + 1),
        "gene_programs": {
            "WNT_9": WNT_9,
            "CYT_8": CYT_8,
            "BRD9_3": BRD9_3,
            "MHCI_2": MHCI_2,
        },
        "verified_input_sha256": verified_hashes,
        "cohorts": clean_cohorts,
        "frozen_cross_cohort_logistic_transfers": frozen_transfers,
        "verdicts": verdicts,
        "runtime_sec": round(time.time() - t0, 2),
    }

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    return payload


def run_selftest() -> int:
    """Comprehensive synthetic & edge-case self-test covering H1..H6 and all verdict words."""
    checks: List[Tuple[str, bool]] = []

    def chk(name: str, cond: bool) -> None:
        checks.append((name, bool(cond)))
        if not cond:
            print(f"FAIL: {name}")

    # 1. Constant-vector & edge-case tests (11-2)
    chk("safe_spearman_constant_x", safe_spearman(np.ones(20), np.arange(20)) == 0.0)
    chk("safe_spearman_constant_y", safe_spearman(np.arange(20), np.full(20, 5.0)) == 0.0)
    chk("safe_spearman_perfect_neg", abs(safe_spearman(np.arange(20), -np.arange(20)) + 1.0) < 1e-12)
    chk("safe_auroc_constant", safe_auroc(np.ones(10), np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])) == 0.5)
    chk("safe_auroc_perfect", safe_auroc(np.arange(10), np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])) == 1.0)
    Z_const = zscore_rows(np.array([[3.0, 3.0, 3.0], [1.0, 2.0, 3.0]]))
    chk("zscore_constant_row_zero", np.all(Z_const[0] == 0.0) and np.all(np.isfinite(Z_const)))

    # 2. Build realistic 3,000-gene synthetic 3-cohort generator
    rng = np.random.default_rng(42)
    n_genes = 3000
    target_list = sorted(ALL_TARGETS)
    genes = target_list + [f"BG_{i:04d}" for i in range(n_genes - len(target_list))]
    g2i = {g: i for i, g in enumerate(genes)}

    def make_synth_cohort(
        name: str, n_mss: int, n_msi: int, signal_mode: str, rng_c: np.random.Generator
    ) -> Dict[str, object]:
        n = n_mss + n_msi
        y = np.array([0] * n_mss + [1] * n_msi, dtype=np.int64)
        base_means = rng_c.uniform(3.0, 11.0, size=(n_genes, 1))
        X = base_means + rng_c.normal(0.0, 0.5, size=(n_genes, n))
        w_idx = [g2i[g] for g in WNT_9]
        c_idx = [g2i[g] for g in CYT_8]
        if signal_mode == "planted":
            # MSS higher WNT, MSI higher CYT, inverse coupling, BRD9->CDK4(+), CDKN1B(-), B2M-low keeps CYT
            X[w_idx, :n_mss] += 1.2
            X[c_idx, n_mss:] += 1.2
            latent = rng_c.normal(0.0, 0.6, size=n)
            X[g2i["BRD9"]] += latent
            X[g2i["CDK4"]] += 0.8 * latent
            X[g2i["CDKN1B"]] -= 0.8 * latent
            X[g2i["MLH1"], n_mss:] -= 1.5
        elif signal_mode == "refuted":
            # Opposite signs on H1, H2, H4 (S_cross), H5, H6 AND positive shared latent for H3 (> 0)
            shared_pos = rng_c.normal(0.0, 0.9, size=n)
            X[w_idx] += shared_pos
            X[c_idx] += shared_pos
            X[w_idx, :n_mss] -= 0.6
            X[c_idx, n_mss:] -= 0.6
            latent = rng_c.normal(0.0, 0.6, size=n)
            X[g2i["BRD9"]] += latent
            X[g2i["CDK4"]] -= 0.8 * latent
            X[g2i["CDKN1B"]] += 0.8 * latent
        elif signal_mode == "mixed":
            # Modest positive shift (~0.08 log2, composite < 0.25, AUROC ~0.68 in (0.55, 0.80))
            X[w_idx, :n_mss] += 0.08
            X[c_idx, n_mss:] += 0.08
        return {
            "name": name,
            "genes": genes,
            "X_tumor": X,
            "y_tumor": y,
            "sidedness": ["" for _ in range(n)],
            "n_probes_total": n_genes,
            "n_samples_total": n,
            "n_normal": 0,
            "n_labeled_tumor": n,
            "n_dmmr_msi": n_msi,
            "n_pmmr_mss": n_mss,
            "bad_rows": 0,
        }

    # 3. Planted 3-cohort recovery -> ALL H1..H6 CONFIRMED
    res_pos = {}
    for cname, nmss, nmsi in [("GSE39582", 60, 40), ("GSE13294", 50, 50), ("GSE18088", 34, 20)]:
        res_pos[cname] = evaluate_cohort(
            make_synth_cohort(cname, nmss, nmsi, "planted", rng), rng, b_perm=150, b_panel=150, b_boot=100
        )
    ft_pos = evaluate_frozen_transfers(res_pos, rng, b_boot=100)
    v_pos = assign_verdicts(res_pos, ft_pos)
    for hid in ("H1", "H2", "H3", "H4", "H5", "H6"):
        chk(f"planted_{hid}_CONFIRMED", v_pos[hid] == "CONFIRMED")
    chk("planted_frozen_transfer_ge_090", all(v["auroc"] >= 0.90 for v in ft_pos.values()))

    # 4. Opposite-sign 3-cohort -> ALL H1..H6 REFUTED
    res_ref = {}
    for cname, nmss, nmsi in [("GSE39582", 60, 40), ("GSE13294", 50, 50), ("GSE18088", 34, 20)]:
        res_ref[cname] = evaluate_cohort(
            make_synth_cohort(cname, nmss, nmsi, "refuted", rng), rng, b_perm=100, b_panel=100, b_boot=50
        )
    ft_ref = evaluate_frozen_transfers(res_ref, rng, b_boot=50)
    v_ref = assign_verdicts(res_ref, ft_ref)
    for hid in ("H1", "H2", "H3", "H4", "H5", "H6"):
        chk(f"refuted_{hid}_REFUTED", v_ref[hid] == "REFUTED")

    # 5. Weak/partial signal -> NOT CONFIRMED across H1..H6
    res_nc = {
        "GSE39582": evaluate_cohort(make_synth_cohort("GSE39582", 60, 40, "planted", rng), rng, b_perm=100, b_panel=100, b_boot=50),
        "GSE13294": evaluate_cohort(make_synth_cohort("GSE13294", 50, 50, "mixed", rng), rng, b_perm=100, b_panel=100, b_boot=50),
        "GSE18088": evaluate_cohort(make_synth_cohort("GSE18088", 34, 20, "mixed", rng), rng, b_perm=100, b_panel=100, b_boot=50),
    }
    ft_nc = evaluate_frozen_transfers(res_nc, rng, b_boot=50)
    v_nc = assign_verdicts(res_nc, ft_nc)
    for hid in ("H1", "H2", "H3", "H4", "H5", "H6"):
        chk(f"partial_{hid}_NOT_CONFIRMED", v_nc[hid] == "NOT CONFIRMED")

    # 6. INCONCLUSIVE verdict branch tested explicitly (H6 small B2M-low quartile < 10)
    res_inc = dict(res_pos)
    res_inc["GSE13294"] = dict(res_pos["GSE13294"])
    res_inc["GSE13294"]["H6"] = dict(res_pos["GSE13294"]["H6"])  # type: ignore[arg-type]
    res_inc["GSE13294"]["H6"]["n_b2m_low_msi"] = 4  # type: ignore[index]
    v_inc = assign_verdicts(res_inc, ft_pos)
    chk("small_n_H6_INCONCLUSIVE", v_inc["H6"] == "INCONCLUSIVE")

    # 7. Verify all four verdict words and all six claim IDs exercised
    seen_verdicts = set(v_pos.values()) | set(v_ref.values()) | set(v_nc.values()) | set(v_inc.values())
    chk("all_verdict_words_exercised", set(VERDICT_WORDS).issubset(seen_verdicts))
    chk("all_six_claim_ids_present", set(v_pos.keys()) == {"H1", "H2", "H3", "H4", "H5", "H6"})

    n_pass = sum(1 for _, ok in checks if ok)
    print(f"CROSS-COHORT LOOP 5 SELFTEST: {n_pass}/{len(checks)} pass")
    return 0 if n_pass == len(checks) else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Loop 5 cross-cohort CRC Wnt/Cytotoxic transfer")
    ap.add_argument("--selftest", action="store_true", help="Run synthetic & edge-case self-tests")
    ap.add_argument("--run", dest="data_dir", help="Directory containing pinned GEO matrices & GPL570.annot.gz")
    ap.add_argument("--out", dest="out_path", help="Output JSON path")
    args = ap.parse_args()

    if args.selftest:
        return run_selftest()
    if not args.data_dir or not args.out_path:
        ap.error("Provide --selftest OR both --run DATA_DIR and --out OUT_JSON")
    payload = run_analysis(args.data_dir, args.out_path)
    print(json.dumps({"verdicts": payload["verdicts"], "runtime_sec": payload["runtime_sec"]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
