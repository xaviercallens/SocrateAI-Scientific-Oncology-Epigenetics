#!/usr/bin/env python3
"""
Loop 7: Cross-Platform Transfer (Microarray GPL570 -> Bulk RNA-seq & Mass-Spec Proteomics)
and Stromal/CMS4 Confounding Control (STROMA_6) in Human CRC across TCGA-COADREAD (n=557),
CPTAC-COAD (n=105 RNA-seq, n=95 MS proteomics), and Sidra-LUMC AC-ICAM (n=348, CMS1-4).

Pre-registered in protocol/CRC-RNASEQ-CROSSPLATFORM-STROMA-PREREG.md.
Research only; not human-checked; zero clinical claims.
"""

from __future__ import annotations

import argparse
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
from scipy.stats import fisher_exact, rankdata

EXPECTED_SHA256 = {
    "GPL570.annot.gz": "d7cd44352127b1e34f3a720ebea86093ef255a38f1612a85a2962b71bde8f394",
    "GSE39582_series_matrix.txt.gz": "5b88fa71c5268fa1a6ac52b062ee6e676def6c997ab4a09c36ea7acd90ef3968",
    "coadread_tcga_pan_can_atlas_2018.tar.gz": "0896a0ed8a1a411171081cccb5ff7b647e4929c56fd8e95e1e4192c5b30ba6ba",
    "coad_cptac_2019.tar.gz": "652689936d47e9b64735f79e753543792299635135520d601503a42e1a522d6a",
    "coad_silu_2022.tar.gz": "a397c3edf2c8ea9b2dacf4c412e4589de1f4b41aa1e28489f1effd0bcdf2b709",
}

WNT_9 = ["AXIN2", "LGR5", "MYC", "CCND1", "LEF1", "TCF7", "ASCL2", "NKD1", "SP5"]
CYT_8 = ["CD8A", "CD8B", "CD3E", "CD247", "PRF1", "GZMB", "IFNG", "FASLG"]
CYT_6 = ["CD8A", "CD8B", "CD3E", "CD247", "PRF1", "GZMB"]  # CPTAC RNA-seq subset (IFNG/FASLG absent)
STROMA_6 = ["POSTN", "FAP", "COL1A1", "COL3A1", "FN1", "VIM"]
MHCI_2 = ["MLH1", "B2M"]
ALL_TARGETS = set(WNT_9 + CYT_8 + STROMA_6 + MHCI_2)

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


def zscore_rows(X: np.ndarray) -> np.ndarray:
    mu = X.mean(axis=1, keepdims=True)
    sd = X.std(axis=1, ddof=0, keepdims=True)
    Z = np.zeros_like(X, dtype=np.float64)
    mask = sd[:, 0] > 1e-12
    Z[mask] = (X[mask] - mu[mask]) / sd[mask]
    return Z


def zscore_vec(v: np.ndarray) -> np.ndarray:
    v = np.asarray(v, dtype=np.float64)
    sd = float(v.std(ddof=0))
    if sd <= 1e-12 or not math.isfinite(sd):
        return np.zeros_like(v, dtype=np.float64)
    return (v - float(v.mean())) / sd


def residualize_linear(y: np.ndarray, cov: np.ndarray) -> np.ndarray:
    """Unsupervised OLS linear residualization of y on cov (handles constant cov cleanly)."""
    y = np.asarray(y, dtype=np.float64)
    cov = np.asarray(cov, dtype=np.float64)
    c = cov - float(cov.mean())
    denom = float(np.dot(c, c))
    if denom <= 1e-12:
        return y - float(y.mean())
    yc = y - float(y.mean())
    slope = float(np.dot(c, yc) / denom)
    return yc - slope * c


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
    return float(max(-1.0, min(1.0, np.dot(rx, ry) / denom)))


def safe_auroc(scores: np.ndarray, labels: np.ndarray) -> float:
    scores = np.asarray(scores, dtype=np.float64)
    labels = np.asarray(labels, dtype=np.int64)
    n_pos = int(np.sum(labels == 1))
    n_neg = int(np.sum(labels == 0))
    if n_pos == 0 or n_neg == 0 or np.all(scores == scores[0]):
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


def fit_l2_logistic(X_train: np.ndarray, y_train: np.ndarray, reg: float = 1.0) -> Tuple[np.ndarray, float]:
    n, p = X_train.shape
    y = y_train.astype(np.float64)

    def loss_and_grad(params: np.ndarray) -> Tuple[float, np.ndarray]:
        w = params[:p]
        b = params[p]
        z = np.clip(X_train @ w + b, -30.0, 30.0)
        loss = float(np.mean(np.logaddexp(0.0, z) - y * z) + 0.5 * (reg / n) * np.dot(w, w))
        prob = 1.0 / (1.0 + np.exp(-z))
        diff = (prob - y) / n
        gw = X_train.T @ diff + (reg / n) * w
        gb = float(np.sum(diff))
        return loss, np.concatenate([gw, [gb]])

    res = minimize(loss_and_grad, np.zeros(p + 1, dtype=np.float64), jac=True, method="L-BFGS-B")
    return res.x[:p].copy(), float(res.x[p])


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


def read_cbio_tsv(path: str) -> List[Dict[str, str]]:
    hdr: List[str] | None = None
    rows: List[Dict[str, str]] = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            if line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if hdr is None:
                hdr = parts
            else:
                rows.append(dict(zip(hdr, parts)))
    return rows


def load_gse39582_source(geo_dir: str, probe_to_gene: Dict[str, str]) -> Tuple[Dict[str, np.ndarray], np.ndarray]:
    """Load GSE39582 (519 labeled primary colon cancers) strictly to train frozen microarray L2 models."""
    mpath = os.path.join(geo_dir, "GSE39582_series_matrix.txt.gz")
    char_rows: List[List[str]] = []
    needed = set(CYT_8 + WNT_9)
    gene_sums: Dict[str, np.ndarray] = {}
    gene_cnts: Dict[str, int] = {}
    with gzip.open(mpath, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            if line.startswith("!Sample_characteristics_ch1"):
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
                    g = probe_to_gene.get(parts[0].strip('"'))
                    if g not in needed:
                        continue
                    vals = np.array([float(x.strip().strip('"')) for x in parts[1:]], dtype=np.float64)
                    if g not in gene_sums:
                        gene_sums[g] = vals
                        gene_cnts[g] = 1
                    else:
                        gene_sums[g] += vals
                        gene_cnts[g] += 1
                break

    labels = np.full(n_cols, -1, dtype=np.int64)
    is_norm = np.zeros(n_cols, dtype=bool)
    for row in char_rows:
        if any("Non Tumoral" in v for v in row):
            for i, v in enumerate(row):
                if "Non Tumoral" in v:
                    is_norm[i] = True
        if any(v.startswith("mmr.status:") for v in row):
            for i, v in enumerate(row):
                vl = v.lower()
                if "dmmr" in vl:
                    labels[i] = 1
                elif "pmmr" in vl:
                    labels[i] = 0
    labels[is_norm] = -1
    keep = labels >= 0
    y = labels[keep]
    z_map: Dict[str, np.ndarray] = {}
    for g in sorted(needed):
        z_map[g] = zscore_vec((gene_sums[g] / gene_cnts[g])[keep])
    return z_map, y


def load_tcga_rna(cbio_dir: str) -> Dict[str, object]:
    sdir = os.path.join(cbio_dir, "coadread_tcga_pan_can_atlas_2018")
    prows = read_cbio_tsv(os.path.join(sdir, "data_clinical_patient.txt"))
    srows = read_cbio_tsv(os.path.join(sdir, "data_clinical_sample.txt"))
    pat_map = {r["PATIENT_ID"]: r for r in prows}
    smp_map = {r["SAMPLE_ID"]: r for r in srows}

    with open(os.path.join(sdir, "data_mrna_seq_v2_rsem.txt"), "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        sids = hdr[2:]
        keep_cols: List[int] = []
        y_list: List[int] = []
        for ci, sid in enumerate(sids):
            sr = smp_map.get(sid, {})
            pr = pat_map.get(sr.get("PATIENT_ID", sid[:12]), {})
            ms = sr.get("MSI_SCORE_MANTIS", "")
            sub = pr.get("SUBTYPE", "")
            is_msi = None
            if ms not in ("", "NA"):
                try:
                    is_msi = float(ms) >= 0.4
                except ValueError:
                    pass
            elif "MSI" in sub:
                is_msi = True
            elif sub in ("COAD_CIN", "READ_CIN", "COAD_GS", "READ_GS", "COAD_POLE", "READ_POLE"):
                is_msi = False
            if is_msi is None:
                continue
            keep_cols.append(ci)
            y_list.append(1 if is_msi else 0)

        gene_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < len(hdr):
                continue
            sym = parts[0].strip()
            if not sym or sym in gene_map:
                continue
            raw_cells = parts[2:]
            if any(c.strip() in ("", "NA", "NaN", "nan", "null") for c in raw_cells):
                continue
            vals = np.array([float(raw_cells[ci]) for ci in keep_cols], dtype=np.float64)
            if not np.all(np.isfinite(vals)):
                continue
            gene_map[sym] = np.log2(np.maximum(0.0, vals) + 1.0)

    genes = sorted(gene_map.keys())
    return {
        "name": "TCGA_COADREAD",
        "genes": genes,
        "X": np.vstack([gene_map[g] for g in genes]),
        "y": np.array(y_list, dtype=np.int64),
        "cyt_genes": CYT_8,
    }


def load_cptac_rna_and_prot(cbio_dir: str) -> Tuple[Dict[str, object], Dict[str, object]]:
    sdir = os.path.join(cbio_dir, "coad_cptac_2019")
    srows = read_cbio_tsv(os.path.join(sdir, "data_clinical_sample.txt"))
    smp_map = {r["SAMPLE_ID"]: r for r in srows}

    # 1. CPTAC RNA-seq
    with open(os.path.join(sdir, "data_mrna_seq_v2_rsem.txt"), "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        sids = hdr[1:]
        keep_cols: List[int] = []
        keep_sids: List[str] = []
        y_list: List[int] = []
        for ci, sid in enumerate(sids):
            msi = smp_map.get(sid, {}).get("MSI_STATUS", "")
            if msi == "MSI-H":
                keep_cols.append(ci)
                keep_sids.append(sid)
                y_list.append(1)
            elif msi == "MSS":
                keep_cols.append(ci)
                keep_sids.append(sid)
                y_list.append(0)
        gene_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < len(hdr):
                continue
            sym = parts[0].strip()
            if not sym or sym in gene_map:
                continue
            vals = np.array([float(parts[1 + ci]) for ci in keep_cols], dtype=np.float64)
            if not np.all(np.isfinite(vals)):
                continue
            gene_map[sym] = vals
    rna_genes = sorted(gene_map.keys())
    rna_obj = {
        "name": "CPTAC_COAD",
        "genes": rna_genes,
        "sample_ids": keep_sids,
        "X": np.vstack([gene_map[g] for g in rna_genes]),
        "y": np.array(y_list, dtype=np.int64),
        "cyt_genes": CYT_6,
    }

    # 2. CPTAC Mass-Spec Proteomics (preserve NaNs explicitly for detection-aware analysis!)
    with open(os.path.join(sdir, "data_protein_quantification.txt"), "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        psids = hdr[1:]
        p_keep_cols: List[int] = []
        p_keep_sids: List[str] = []
        p_y: List[int] = []
        for ci, sid in enumerate(psids):
            msi = smp_map.get(sid, {}).get("MSI_STATUS", "")
            if msi == "MSI-H":
                p_keep_cols.append(ci)
                p_keep_sids.append(sid)
                p_y.append(1)
            elif msi == "MSS":
                p_keep_cols.append(ci)
                p_keep_sids.append(sid)
                p_y.append(0)
        prot_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < len(hdr):
                continue
            sym = parts[0].split("|")[0].strip()
            if not sym or sym in prot_map:
                continue
            arr = np.full(len(p_keep_cols), np.nan, dtype=np.float64)
            for k, ci in enumerate(p_keep_cols):
                c = parts[1 + ci].strip()
                if c not in ("", "NA", "NaN", "nan", "null"):
                    v = float(c)
                    if math.isfinite(v):
                        arr[k] = v
            prot_map[sym] = arr

    prot_genes = sorted(prot_map.keys())
    prot_obj = {
        "name": "CPTAC_COAD_PROT",
        "genes": prot_genes,
        "sample_ids": p_keep_sids,
        "P": np.vstack([prot_map[g] for g in prot_genes]),
        "y": np.array(p_y, dtype=np.int64),
    }
    return rna_obj, prot_obj


def load_silu_cms(cbio_dir: str) -> Dict[str, object]:
    sdir = os.path.join(cbio_dir, "coad_silu_2022")
    prows = read_cbio_tsv(os.path.join(sdir, "data_clinical_patient.txt"))
    srows = read_cbio_tsv(os.path.join(sdir, "data_clinical_sample.txt"))
    pat_map = {r["PATIENT_ID"]: r for r in prows}
    smp_by_sid = {r["SAMPLE_ID"]: r for r in srows}

    with open(os.path.join(sdir, "data_mrna_seq_expression.txt"), "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        val_start = 2 if (len(hdr) > 1 and "entrez" in hdr[1].lower()) else 1
        sids = hdr[val_start:]
        cms_list = [pat_map.get(smp_by_sid.get(sid, {}).get("PATIENT_ID", sid), {}).get("CMS", "") for sid in sids]
        gene_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < len(hdr):
                continue
            sym = parts[0].strip()
            if not sym or sym in gene_map:
                continue
            vals = np.array([float(x) for x in parts[val_start:]], dtype=np.float64)
            if not np.all(np.isfinite(vals)):
                continue
            gene_map[sym] = vals

    genes = sorted(gene_map.keys())
    return {
        "name": "SIDRA_LUMC_ACICAM",
        "genes": genes,
        "X": np.vstack([gene_map[g] for g in genes]),
        "cms": cms_list,
    }


def evaluate_rnaseq_msi_cohort(
    cohort: Dict[str, object],
    frozen_model: Tuple[np.ndarray, float],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
    b_boot: int = B_BOOT,
) -> Dict[str, object]:
    genes: List[str] = cohort["genes"]  # type: ignore[assignment]
    cyt_genes: List[str] = cohort["cyt_genes"]  # type: ignore[assignment]
    g2i = {g: i for i, g in enumerate(genes)}
    X: np.ndarray = cohort["X"]  # type: ignore[assignment]
    y: np.ndarray = cohort["y"]  # type: ignore[assignment]
    Z = zscore_rows(X)
    means = X.mean(axis=1)
    bg_indices = np.array([i for i, g in enumerate(genes) if g not in ALL_TARGETS], dtype=np.int64)

    wnt_idx = np.array([g2i[g] for g in WNT_9], dtype=np.int64)
    cyt_idx = np.array([g2i[g] for g in cyt_genes], dtype=np.int64)
    str_idx = np.array([g2i[g] for g in STROMA_6], dtype=np.int64)

    z_wnt = Z[wnt_idx].mean(axis=0)
    z_cyt = Z[cyt_idx].mean(axis=0)
    z_str = zscore_vec(Z[str_idx].mean(axis=0))
    s_cross = z_cyt - z_wnt
    s_cross_adj = residualize_linear(s_cross, z_str)

    # Frozen microarray L2 model score
    feat_idx = np.concatenate([cyt_idx, wnt_idx])
    w_fr, b_fr = frozen_model
    s_frozen = Z[feat_idx].T @ w_fr + b_fr

    # X1 metrics
    auc_sc = safe_auroc(s_cross, y)
    ci_sc = list(bootstrap_auroc_ci(s_cross, y, rng, n_boot=b_boot))
    auc_fr = safe_auroc(s_frozen, y)
    ci_fr = list(bootstrap_auroc_ci(s_frozen, y, rng, n_boot=b_boot))

    # X2 stroma metrics
    auc_str = safe_auroc(z_str, y)
    auc_adj = safe_auroc(s_cross_adj, y)
    ci_adj = list(bootstrap_auroc_ci(s_cross_adj, y, rng, n_boot=b_boot))
    rho_sc_str = safe_spearman(s_cross, z_str)
    rho_cyt_str = safe_spearman(z_cyt, z_str)

    # Stratified by median STROMA_6
    med_str = float(np.median(z_str))
    hi_mask = z_str >= med_str
    lo_mask = ~hi_mask
    auc_str_hi = safe_auroc(s_cross[hi_mask], y[hi_mask])
    auc_str_lo = safe_auroc(s_cross[lo_mask], y[lo_mask])

    # Permutations for X1 (S_cross) and X2 (S_cross_adj)
    perm_sc_ge = 0
    perm_adj_ge = 0
    for _ in range(b_perm):
        yp = rng.permutation(y)
        if safe_auroc(s_cross, yp) >= auc_sc - 1e-12:
            perm_sc_ge += 1
        if safe_auroc(s_cross_adj, yp) >= auc_adj - 1e-12:
            perm_adj_ge += 1
    p_perm_x1 = float((1 + perm_sc_ge) / (b_perm + 1))
    p_perm_x2 = float((1 + perm_adj_ge) / (b_perm + 1))

    # 2,000 matched random panels (both raw and stroma-residualized!)
    pools_cyt = build_matched_pools(means, g2i, bg_indices, cyt_genes)
    pools_wnt = build_matched_pools(means, g2i, bg_indices, WNT_9)
    rc_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools_cyt])
    rw_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools_wnt])
    null_auc_x1 = np.empty(b_panel, dtype=np.float64)
    null_auc_x2 = np.empty(b_panel, dtype=np.float64)
    for b in range(b_panel):
        sc_b = Z[rc_idx[:, b]].mean(axis=0) - Z[rw_idx[:, b]].mean(axis=0)
        null_auc_x1[b] = safe_auroc(sc_b, y)
        null_auc_x2[b] = safe_auroc(residualize_linear(sc_b, z_str), y)

    p_panel_x1 = float((1 + np.sum(null_auc_x1 >= auc_sc - 1e-12)) / (b_panel + 1))
    p_panel_x2 = float((1 + np.sum(null_auc_x2 >= auc_adj - 1e-12)) / (b_panel + 1))
    null_mean_x1 = float(null_auc_x1.mean())
    null_share_x1 = float((null_mean_x1 - 0.5) / max(1e-12, auc_sc - 0.5)) if auc_sc > 0.5 else 1.0

    idx_msi = np.where(y == 1)[0]
    idx_mss = np.where(y == 0)[0]
    c_wnt = float(X[wnt_idx][:, idx_mss].mean() - X[wnt_idx][:, idx_msi].mean())
    c_cyt = float(X[cyt_idx][:, idx_msi].mean() - X[cyt_idx][:, idx_mss].mean())
    mlh1_fc = float(X[g2i["MLH1"], idx_msi].mean() - X[g2i["MLH1"], idx_mss].mean())

    x1 = {
        "c_wnt_mss_minus_msi": c_wnt,
        "c_cyt_msi_minus_mss": c_cyt,
        "mlh1_log2fc": mlh1_fc,
        "auroc_s_cross": auc_sc,
        "ci95_s_cross": ci_sc,
        "auroc_frozen_gse39582_l2": auc_fr,
        "ci95_frozen_gse39582_l2": ci_fr,
        "p_perm": p_perm_x1,
        "p_panel": p_panel_x1,
        "null_panel_auroc_mean": null_mean_x1,
        "matched_null_share": null_share_x1,
        "pass": bool(auc_sc >= 0.80 and auc_fr >= 0.80 and p_perm_x1 < 0.05 and p_panel_x1 < 0.05),
    }

    x2 = {
        "auroc_stroma6_alone": auc_str,
        "auroc_s_cross_stroma_adj": auc_adj,
        "ci95_s_cross_stroma_adj": ci_adj,
        "delta_over_stroma6": float(auc_adj - auc_str),
        "rho_s_cross_stroma6": rho_sc_str,
        "rho_cyt_stroma6": rho_cyt_str,
        "auroc_within_stroma_high": auc_str_hi,
        "auroc_within_stroma_low": auc_str_lo,
        "n_msi_stroma_high": int(np.sum(y[hi_mask] == 1)),
        "n_msi_stroma_low": int(np.sum(y[lo_mask] == 1)),
        "p_perm": p_perm_x2,
        "p_panel": p_panel_x2,
        "null_panel_adj_mean": float(null_auc_x2.mean()),
        "pass": bool(
            auc_adj >= 0.80
            and (auc_adj - auc_str) >= 0.15
            and p_perm_x2 < 0.05
            and p_panel_x2 < 0.05
            and auc_str_hi >= 0.75
            and auc_str_lo >= 0.75
        ),
    }

    return {
        "name": cohort["name"],
        "n_total": int(y.size),
        "n_msi": int(idx_msi.size),
        "n_mss": int(idx_mss.size),
        "n_genes": len(genes),
        "n_cyt_genes": len(cyt_genes),
        "X1": x1,
        "X2": x2,
    }


def evaluate_silu_cms_x3(
    silu: Dict[str, object],
    frozen_model_17: Tuple[np.ndarray, float],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
    b_boot: int = B_BOOT,
) -> Dict[str, object]:
    genes: List[str] = silu["genes"]  # type: ignore[assignment]
    g2i = {g: i for i, g in enumerate(genes)}
    X: np.ndarray = silu["X"]  # type: ignore[assignment]
    cms: List[str] = silu["cms"]  # type: ignore[assignment]
    Z = zscore_rows(X)
    means = X.mean(axis=1)
    bg_indices = np.array([i for i, g in enumerate(genes) if g not in ALL_TARGETS], dtype=np.int64)

    wnt_idx = np.array([g2i[g] for g in WNT_9], dtype=np.int64)
    cyt_idx = np.array([g2i[g] for g in CYT_8], dtype=np.int64)
    str_idx = np.array([g2i[g] for g in STROMA_6], dtype=np.int64)

    z_wnt = Z[wnt_idx].mean(axis=0)
    z_cyt = Z[cyt_idx].mean(axis=0)
    z_str = zscore_vec(Z[str_idx].mean(axis=0))
    s_cross = z_cyt - z_wnt
    s_cross_adj = residualize_linear(s_cross, z_str)
    w_fr, b_fr = frozen_model_17
    s_frozen = Z[np.concatenate([cyt_idx, wnt_idx])].T @ w_fr + b_fr

    pools_cyt = build_matched_pools(means, g2i, bg_indices, CYT_8)
    pools_wnt = build_matched_pools(means, g2i, bg_indices, WNT_9)
    rc_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools_cyt])
    rw_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools_wnt])

    # Precompute B_panel stroma-residualized random panel scores across all 348 samples
    rand_adj_all = np.empty((b_panel, X.shape[1]), dtype=np.float64)
    for b in range(b_panel):
        sc_b = Z[rc_idx[:, b]].mean(axis=0) - Z[rw_idx[:, b]].mean(axis=0)
        rand_adj_all[b] = residualize_linear(sc_b, z_str)

    def run_pair(pos_cms: str, neg_cms: str) -> Dict[str, object]:
        idx_p = [i for i, c in enumerate(cms) if c == pos_cms]
        idx_n = [i for i, c in enumerate(cms) if c == neg_cms]
        sub = np.array(idx_p + idx_n, dtype=np.int64)
        y_sub = np.array([1] * len(idx_p) + [0] * len(idx_n), dtype=np.int64)

        sc_sub = s_cross[sub]
        adj_sub = s_cross_adj[sub]
        fr_sub = s_frozen[sub]
        str_sub = z_str[sub]

        auc_sc = safe_auroc(sc_sub, y_sub)
        auc_adj = safe_auroc(adj_sub, y_sub)
        ci_adj = list(bootstrap_auroc_ci(adj_sub, y_sub, rng, n_boot=b_boot))
        auc_fr = safe_auroc(fr_sub, y_sub)
        ci_fr = list(bootstrap_auroc_ci(fr_sub, y_sub, rng, n_boot=b_boot))
        auc_str = safe_auroc(str_sub, y_sub)
        stroma_diff_neg_minus_pos = float(str_sub[y_sub == 0].mean() - str_sub[y_sub == 1].mean())

        perm_ge = 0
        for _ in range(b_perm):
            if safe_auroc(adj_sub, rng.permutation(y_sub)) >= auc_adj - 1e-12:
                perm_ge += 1
        p_perm = float((1 + perm_ge) / (b_perm + 1))

        null_aucs = np.array([safe_auroc(rand_adj_all[b, sub], y_sub) for b in range(b_panel)], dtype=np.float64)
        p_panel = float((1 + np.sum(null_aucs >= auc_adj - 1e-12)) / (b_panel + 1))

        return {
            "contrast": f"{pos_cms}_vs_{neg_cms}",
            "n_pos": len(idx_p),
            "n_neg": len(idx_n),
            "auroc_s_cross_raw": auc_sc,
            "auroc_s_cross_stroma_adj": auc_adj,
            "ci95_stroma_adj": ci_adj,
            "auroc_frozen_gse39582_l2": auc_fr,
            "ci95_frozen_l2": ci_fr,
            "auroc_stroma6": auc_str,
            "stroma6_neg_minus_pos_z": stroma_diff_neg_minus_pos,
            "p_perm": p_perm,
            "p_panel": p_panel,
            "null_panel_mean": float(null_aucs.mean()),
        }

    x3a = run_pair("CMS1", "CMS2")
    x3a["pass"] = bool(
        x3a["auroc_s_cross_stroma_adj"] >= 0.85
        and x3a["auroc_frozen_gse39582_l2"] >= 0.85
        and x3a["p_perm"] < 0.05
        and x3a["p_panel"] < 0.05
    )

    x3b = run_pair("CMS1", "CMS4")
    x3b["pass"] = bool(
        x3b["auroc_s_cross_stroma_adj"] >= 0.75
        and x3b["p_perm"] < 0.05
        and x3b["p_panel"] < 0.05
        and x3b["stroma6_neg_minus_pos_z"] >= 0.50
    )

    return {"X3a_CMS1_vs_CMS2": x3a, "X3b_CMS1_vs_CMS4": x3b}


def evaluate_cptac_proteomics_x4(
    cptac_rna: Dict[str, object],
    cptac_prot: Dict[str, object],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
    b_boot: int = B_BOOT,
) -> Dict[str, object]:
    # Align RNA and Proteomics samples by sample_id
    r_sids: List[str] = cptac_rna["sample_ids"]  # type: ignore[assignment]
    p_sids: List[str] = cptac_prot["sample_ids"]  # type: ignore[assignment]
    r_s2i = {s: i for i, s in enumerate(r_sids)}
    p_s2i = {s: i for i, s in enumerate(p_sids)}
    shared_sids = [s for s in p_sids if s in r_s2i]
    r_col = np.array([r_s2i[s] for s in shared_sids], dtype=np.int64)
    p_col = np.array([p_s2i[s] for s in shared_sids], dtype=np.int64)

    r_genes: List[str] = cptac_rna["genes"]  # type: ignore[assignment]
    p_genes: List[str] = cptac_prot["genes"]  # type: ignore[assignment]
    rg2i = {g: i for i, g in enumerate(r_genes)}
    pg2i = {g: i for i, g in enumerate(p_genes)}
    X_r: np.ndarray = cptac_rna["X"]  # type: ignore[assignment]
    P_all: np.ndarray = cptac_prot["P"]  # type: ignore[assignment]
    y_p: np.ndarray = cptac_prot["y"]  # type: ignore[assignment]

    # X4a: RNA-to-Protein concordance for STROMA_6 (and B2M) vs 2,000 random 6-protein panels (>=70% non-NA)
    n_shared = shared_sids.__len__()
    shared_bg_rhos: List[float] = []
    stroma_rhos: Dict[str, float] = {}
    for g in p_genes:
        if g not in rg2i:
            continue
        pv = P_all[pg2i[g], p_col]
        rv = X_r[rg2i[g], r_col]
        ok = np.isfinite(pv) & np.isfinite(rv)
        if int(ok.sum()) < int(0.7 * n_shared):
            continue
        rho = safe_spearman(rv[ok], pv[ok])
        if g in STROMA_6:
            stroma_rhos[g] = rho
        elif g not in ALL_TARGETS:
            shared_bg_rhos.append(rho)
    b2m_ok = np.isfinite(P_all[pg2i["B2M"], p_col]) & np.isfinite(X_r[rg2i["B2M"], r_col])
    b2m_rho = safe_spearman(X_r[rg2i["B2M"], r_col][b2m_ok], P_all[pg2i["B2M"], p_col][b2m_ok])

    mean_str_rho = float(np.mean([stroma_rhos[g] for g in STROMA_6]))
    bg_rho_arr = np.array(shared_bg_rhos, dtype=np.float64)
    null_str_rhos = rng.choice(bg_rho_arr, size=(b_panel, len(STROMA_6)), replace=True).mean(axis=1)
    p_panel_x4a = float((1 + np.sum(null_str_rhos >= mean_str_rho - 1e-12)) / (b_panel + 1))

    # Also compute PROT_STROMA_6 MSI-H AUROC (complete 95/95!)
    p_str_mat = np.vstack([zscore_vec(P_all[pg2i[g]]) for g in STROMA_6])
    prot_stroma6_auc = safe_auroc(p_str_mat.mean(axis=0), y_p)

    x4a = {
        "n_shared_rna_prot_samples": n_shared,
        "n_bg_proteins_ge70pct": int(bg_rho_arr.size),
        "per_gene_rna_prot_spearman": stroma_rhos,
        "b2m_rna_prot_spearman": b2m_rho,
        "mean_stroma6_rna_prot_spearman": mean_str_rho,
        "null_panel_mean_spearman": float(null_str_rhos.mean()),
        "p_panel": p_panel_x4a,
        "prot_stroma6_auroc_msi": prot_stroma6_auc,
        "pass": bool(mean_str_rho >= 0.50 and p_panel_x4a < 0.05),
    }

    # X4b: Detection-aware cytotoxic CD8 protein enrichment (CD8A + CD3E) in MSI-H (n=22) vs MSS (n=73)
    def det_aware_rank_score(row: np.ndarray) -> np.ndarray:
        """Assign undetected (NaN) mass-spec entries strictly below min observed value, then rank-normalize."""
        ok = np.isfinite(row)
        if not np.any(ok):
            return np.zeros_like(row, dtype=np.float64)
        floor = float(np.nanmin(row)) - 1.0
        filled = np.where(ok, row, floor)
        return zscore_vec(rankdata(filled))

    def det_summary(sym: str) -> Dict[str, object]:
        row = P_all[pg2i[sym]]
        det = np.isfinite(row)
        a = int(np.sum(det & (y_p == 1)))
        b_c = int(np.sum((~det) & (y_p == 1)))
        c_c = int(np.sum(det & (y_p == 0)))
        d_c = int(np.sum((~det) & (y_p == 0)))
        odds, p_fish = fisher_exact([[a, b_c], [c_c, d_c]], alternative="two-sided")
        auc_det = safe_auroc(det_aware_rank_score(row), y_p)
        obs_msi = row[det & (y_p == 1)]
        obs_mss = row[det & (y_p == 0)]
        obs_diff = float(obs_msi.mean() - obs_mss.mean()) if (obs_msi.size > 0 and obs_mss.size > 0) else 0.0
        return {
            "detected_msi": f"{a}/{a+b_c}",
            "detected_mss": f"{c_c}/{c_c+d_c}",
            "fisher_or": float(odds) if math.isfinite(odds) else 999.0,
            "fisher_p_two_sided": float(p_fish),
            "det_aware_auroc": auc_det,
            "obs_only_diff_msi_minus_mss": obs_diff,
        }

    cd8a_info = det_summary("CD8A")
    cd3e_info = det_summary("CD3E")
    mlh1_info = det_summary("MLH1")

    cyt_prot_score = 0.5 * (det_aware_rank_score(P_all[pg2i["CD8A"]]) + det_aware_rank_score(P_all[pg2i["CD3E"]]))
    auc_x4b = safe_auroc(cyt_prot_score, y_p)
    ci_x4b = list(bootstrap_auroc_ci(cyt_prot_score, y_p, rng, n_boot=b_boot))

    perm_ge = 0
    for _ in range(b_perm):
        if safe_auroc(cyt_prot_score, rng.permutation(y_p)) >= auc_x4b - 1e-12:
            perm_ge += 1
    p_perm_x4b = float((1 + perm_ge) / (b_perm + 1))

    # Build detection-rate matched pools (+/- 15% non-NA rate) for CD8A and CD3E
    n_p = P_all.shape[1]
    det_rates = np.isfinite(P_all).mean(axis=1)
    r_cd8a = float(det_rates[pg2i["CD8A"]])
    r_cd3e = float(det_rates[pg2i["CD3E"]])
    bg_mask = np.array([g not in ALL_TARGETS for g in p_genes], dtype=bool)
    pool_cd8a = np.where(bg_mask & (np.abs(det_rates - r_cd8a) <= 0.15))[0]
    pool_cd3e = np.where(bg_mask & (np.abs(det_rates - r_cd3e) <= 0.15))[0]

    # Precompute det-aware rank scores for unique indices in both pools
    uniq_p = np.unique(np.concatenate([pool_cd8a, pool_cd3e]))
    score_cache = {int(i): det_aware_rank_score(P_all[int(i)]) for i in uniq_p}
    draw1 = rng.choice(pool_cd8a, size=b_panel, replace=True)
    draw2 = rng.choice(pool_cd3e, size=b_panel, replace=True)
    null_x4b = np.array(
        [safe_auroc(0.5 * (score_cache[int(draw1[b])] + score_cache[int(draw2[b])]), y_p) for b in range(b_panel)],
        dtype=np.float64,
    )
    p_panel_x4b = float((1 + np.sum(null_x4b >= auc_x4b - 1e-12)) / (b_panel + 1))

    x4b = {
        "n_msi": int(np.sum(y_p == 1)),
        "n_mss": int(np.sum(y_p == 0)),
        "CD8A": cd8a_info,
        "CD3E": cd3e_info,
        "MLH1_sanity": mlh1_info,
        "combined_cd8a_cd3e_auroc": auc_x4b,
        "ci95": ci_x4b,
        "p_perm": p_perm_x4b,
        "p_panel": p_panel_x4b,
        "null_panel_mean_auroc": float(null_x4b.mean()),
        "pool_sizes": {"CD8A_matched": int(pool_cd8a.size), "CD3E_matched": int(pool_cd3e.size)},
        "pass": bool(auc_x4b >= 0.70 and p_perm_x4b < 0.05 and p_panel_x4b < 0.05),
    }
    return {"X4a_RNA_to_Prot_STROMA6": x4a, "X4b_DetAware_CD8A_CD3E_Prot": x4b}


def evaluate_tcga_b2m_low_x5(
    tcga: Dict[str, object],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
) -> Dict[str, object]:
    genes: List[str] = tcga["genes"]  # type: ignore[assignment]
    g2i = {g: i for i, g in enumerate(genes)}
    X: np.ndarray = tcga["X"]  # type: ignore[assignment]
    y: np.ndarray = tcga["y"]  # type: ignore[assignment]
    idx_msi = np.where(y == 1)[0]
    idx_mss = np.where(y == 0)[0]

    b2m_i = g2i["B2M"]
    cyt_idx = np.array([g2i[g] for g in CYT_8], dtype=np.int64)
    q25_n = max(1, int(idx_msi.size // 4))
    order = np.argsort(X[b2m_i, idx_msi])
    idx_low = idx_msi[order[:q25_n]]
    idx_hi = idx_msi[order[q25_n:]]

    diff_all = X[:, idx_low].mean(axis=1) - X[:, idx_mss].mean(axis=1)
    per_gene = diff_all[cyt_idx]
    obs = float(per_gene.mean())

    # Sample-label permutation
    idx_ab = np.concatenate([idx_low, idx_mss])
    sub_score = X[cyt_idx][:, idx_ab].mean(axis=0)
    n_a = idx_low.size
    n_b = idx_mss.size
    tot = float(sub_score.sum())
    perm_ge = 0
    for _ in range(b_perm):
        sel = rng.choice(sub_score.size, size=n_a, replace=False)
        sa = float(sub_score[sel].sum())
        if (sa / n_a - (tot - sa) / n_b) >= obs - 1e-12:
            perm_ge += 1
    p_perm = float((1 + perm_ge) / (b_perm + 1))

    # Matched random 8-gene panels
    means = X.mean(axis=1)
    bg_indices = np.array([i for i, g in enumerate(genes) if g not in ALL_TARGETS], dtype=np.int64)
    pools = build_matched_pools(means, g2i, bg_indices, CYT_8)
    r_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools])
    null_c = diff_all[r_idx].mean(axis=0)
    p_panel = float((1 + np.sum(null_c >= obs - 1e-12)) / (b_panel + 1))

    return {
        "n_b2m_low_msi": int(idx_low.size),
        "n_b2m_hi_msi": int(idx_hi.size),
        "n_mss": int(idx_mss.size),
        "b2m_mean_low_msi": float(X[b2m_i, idx_low].mean()),
        "b2m_mean_hi_msi": float(X[b2m_i, idx_hi].mean()),
        "b2m_mean_mss": float(X[b2m_i, idx_mss].mean()),
        "composite_cyt8_b2m_low_vs_mss": obs,
        "composite_cyt8_b2m_hi_vs_mss": float((X[cyt_idx][:, idx_hi].mean(axis=1) - X[cyt_idx][:, idx_mss].mean(axis=1)).mean()),
        "n_pos_genes": int(np.sum(per_gene > 0.0)),
        "per_gene": dict(zip(CYT_8, [float(v) for v in per_gene])),
        "p_perm": p_perm,
        "p_panel": p_panel,
        "null_panel_mean": float(null_c.mean()),
        "pass": bool(obs >= 0.25 and p_perm < 0.05 and p_panel < 0.05),
    }


def assign_verdicts(
    tcga_res: Dict[str, object],
    cptac_res: Dict[str, object],
    x3_res: Dict[str, object],
    x4_res: Dict[str, object],
    x5_res: Dict[str, object],
) -> Dict[str, str]:
    # X1
    x1_pass = int(tcga_res["X1"]["pass"]) + int(cptac_res["X1"]["pass"])  # type: ignore[index]
    x1_mean = 0.5 * (tcga_res["X1"]["auroc_s_cross"] + cptac_res["X1"]["auroc_s_cross"])  # type: ignore[index]
    v_x1 = "CONFIRMED" if x1_pass == 2 else ("REFUTED" if x1_mean <= 0.55 else "NOT CONFIRMED")

    # X2
    x2_pass = int(tcga_res["X2"]["pass"]) + int(cptac_res["X2"]["pass"])  # type: ignore[index]
    x2_ref = (
        tcga_res["X2"]["auroc_s_cross_stroma_adj"] <= tcga_res["X2"]["auroc_stroma6_alone"]  # type: ignore[index]
        and cptac_res["X2"]["auroc_s_cross_stroma_adj"] <= cptac_res["X2"]["auroc_stroma6_alone"]  # type: ignore[index]
    )
    v_x2 = "CONFIRMED" if x2_pass == 2 else ("REFUTED" if x2_ref else "NOT CONFIRMED")

    # X3
    x3a_p = bool(x3_res["X3a_CMS1_vs_CMS2"]["pass"])  # type: ignore[index]
    x3b_p = bool(x3_res["X3b_CMS1_vs_CMS4"]["pass"])  # type: ignore[index]
    x3b_auc = float(x3_res["X3b_CMS1_vs_CMS4"]["auroc_s_cross_stroma_adj"])  # type: ignore[index]
    v_x3 = "CONFIRMED" if (x3a_p and x3b_p) else ("REFUTED" if x3b_auc <= 0.55 else "NOT CONFIRMED")

    # X4
    x4a_p = bool(x4_res["X4a_RNA_to_Prot_STROMA6"]["pass"])  # type: ignore[index]
    x4b_p = bool(x4_res["X4b_DetAware_CD8A_CD3E_Prot"]["pass"])  # type: ignore[index]
    x4a_r = float(x4_res["X4a_RNA_to_Prot_STROMA6"]["mean_stroma6_rna_prot_spearman"])  # type: ignore[index]
    x4b_auc = float(x4_res["X4b_DetAware_CD8A_CD3E_Prot"]["combined_cd8a_cd3e_auroc"])  # type: ignore[index]
    v_x4 = "CONFIRMED" if (x4a_p and x4b_p) else ("REFUTED" if (x4a_r <= 0.0 and x4b_auc <= 0.55) else "NOT CONFIRMED")

    # X5
    if int(x5_res["n_b2m_low_msi"]) < 10:  # type: ignore[arg-type]
        v_x5 = "INCONCLUSIVE"
    elif bool(x5_res["pass"]):
        v_x5 = "CONFIRMED"
    elif float(x5_res["composite_cyt8_b2m_low_vs_mss"]) <= 0.0:  # type: ignore[arg-type]
        v_x5 = "REFUTED"
    else:
        v_x5 = "NOT CONFIRMED"

    return {"X1": v_x1, "X2": v_x2, "X3": v_x3, "X4": v_x4, "X5": v_x5}


def run_analysis(geo_dir: str, cbio_dir: str, out_path: str) -> Dict[str, object]:
    t0 = time.time()
    verified: Dict[str, str] = {}
    pin_paths = {
        "GPL570.annot.gz": os.path.join(geo_dir, "GPL570.annot.gz"),
        "GSE39582_series_matrix.txt.gz": os.path.join(geo_dir, "GSE39582_series_matrix.txt.gz"),
        "coadread_tcga_pan_can_atlas_2018.tar.gz": os.path.join(cbio_dir, "coadread_tcga_pan_can_atlas_2018.tar.gz"),
        "coad_cptac_2019.tar.gz": os.path.join(cbio_dir, "coad_cptac_2019.tar.gz"),
        "coad_silu_2022.tar.gz": os.path.join(cbio_dir, "coad_silu_2022.tar.gz"),
    }
    for fname, fpath in pin_paths.items():
        actual = sha256_file(fpath)
        if actual != EXPECTED_SHA256[fname]:
            raise ValueError(f"SHA-256 mismatch for {fname}: {actual} != {EXPECTED_SHA256[fname]}")
        verified[fname] = actual

    # 1. Fit frozen L2 logistic models strictly on France Microarray GSE39582
    probe_to_gene = parse_gpl570(pin_paths["GPL570.annot.gz"])
    src_z, src_y = load_gse39582_source(geo_dir, probe_to_gene)
    X_src_17 = np.column_stack([src_z[g] for g in CYT_8 + WNT_9])
    X_src_15 = np.column_stack([src_z[g] for g in CYT_6 + WNT_9])
    frozen_17 = fit_l2_logistic(X_src_17, src_y, reg=1.0)
    frozen_15 = fit_l2_logistic(X_src_15, src_y, reg=1.0)

    # 2. Load RNA-seq & Mass-Spec Proteomics targets
    tcga = load_tcga_rna(cbio_dir)
    cptac_rna, cptac_prot = load_cptac_rna_and_prot(cbio_dir)
    silu = load_silu_cms(cbio_dir)

    rng = np.random.default_rng(SEED)
    tcga_res = evaluate_rnaseq_msi_cohort(tcga, frozen_17, rng)
    cptac_res = evaluate_rnaseq_msi_cohort(cptac_rna, frozen_15, rng)
    x3_res = evaluate_silu_cms_x3(silu, frozen_17, rng)
    x4_res = evaluate_cptac_proteomics_x4(cptac_rna, cptac_prot, rng)
    x5_res = evaluate_tcga_b2m_low_x5(tcga, rng)

    verdicts = assign_verdicts(tcga_res, cptac_res, x3_res, x4_res, x5_res)
    payload: Dict[str, object] = {
        "experiment": "crc_rnaseq_crossplatform_stroma_20261215",
        "preregistration": "protocol/CRC-RNASEQ-CROSSPLATFORM-STROMA-PREREG.md",
        "seed": SEED,
        "b_perm": B_PERM,
        "b_panel": B_PANEL,
        "b_boot": B_BOOT,
        "p_floor": 1.0 / (B_PERM + 1),
        "frozen_source": "GSE39582 (Microarray GPL570, n=519: 75 dMMR, 444 pMMR)",
        "verified_input_sha256": verified,
        "X1_X2_TCGA_COADREAD": tcga_res,
        "X1_X2_CPTAC_COAD": cptac_res,
        "X3_SIDRA_LUMC_CMS": x3_res,
        "X4_CPTAC_PROTEOMICS": x4_res,
        "X5_TCGA_B2M_LOW": x5_res,
        "verdicts": verdicts,
        "runtime_sec": round(time.time() - t0, 2),
    }
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    return payload


def run_selftest() -> int:
    checks: List[Tuple[str, bool]] = []

    def chk(name: str, cond: bool) -> None:
        checks.append((name, bool(cond)))
        if not cond:
            print(f"FAIL: {name}")

    # 1. Edge cases & constant vectors (11-2)
    chk("residualize_constant_cov", np.all(np.isfinite(residualize_linear(np.arange(10.0), np.ones(10)))))
    r_orth = residualize_linear(2.0 * np.arange(10.0) + np.sin(np.arange(10.0)), np.arange(10.0))
    chk("residualize_orthogonal", abs(float(np.dot(r_orth, np.arange(10.0) - 4.5))) < 1e-10)
    chk("safe_auroc_constant", safe_auroc(np.ones(10), np.array([0] * 5 + [1] * 5)) == 0.5)
    chk("safe_spearman_constant", safe_spearman(np.ones(10), np.arange(10)) == 0.0)

    # 2. Synthetic cross-platform + stroma + proteomics + B2M-low test
    rng = np.random.default_rng(77)
    n_genes = 1500
    target_list = sorted(ALL_TARGETS)
    genes = target_list + [f"BG_{i:04d}" for i in range(n_genes - len(target_list))]
    g2i = {g: i for i, g in enumerate(genes)}

    # Synthetic frozen microarray source model (positive on CYT, negative on WNT)
    w17 = np.array([0.4] * 8 + [-0.4] * 9, dtype=np.float64)
    w15 = np.array([0.4] * 6 + [-0.4] * 9, dtype=np.float64)

    def make_msi_rna(name: str, n_mss: int, n_msi: int, cyt_list: List[str], mode: str) -> Dict[str, object]:
        n = n_mss + n_msi
        y = np.array([0] * n_mss + [1] * n_msi, dtype=np.int64)
        X = rng.uniform(3.0, 11.0, size=(n_genes, 1)) + rng.normal(0.0, 0.5, size=(n_genes, n))
        w_i = [g2i[g] for g in WNT_9]
        c_i = [g2i[g] for g in cyt_list]
        s_i = [g2i[g] for g in STROMA_6]
        stroma_lat = rng.normal(0.0, 1.0, size=n)
        X[s_i] += 0.9 * stroma_lat
        if mode == "planted":
            X[w_i, :n_mss] += 1.1
            X[c_i, n_mss:] += 1.1
        elif mode == "refuted":
            # Stroma predicts MSI while CYT/WNT are flipped/noise
            X[s_i, n_mss:] += 1.5
            X[w_i, :n_mss] -= 0.5
            X[c_i, n_mss:] -= 0.5
        elif mode == "mixed":
            X[w_i, :n_mss] += 0.12
            X[c_i, n_mss:] += 0.12
        return {"name": name, "genes": genes, "sample_ids": [f"S{i}" for i in range(n)], "X": X, "y": y, "cyt_genes": cyt_list}

    def make_cms(mode: str) -> Dict[str, object]:
        cms = ["CMS1"] * 40 + ["CMS2"] * 50 + ["CMS3"] * 40 + ["CMS4"] * 50
        n = len(cms)
        X = rng.uniform(3.0, 11.0, size=(n_genes, 1)) + rng.normal(0.0, 0.5, size=(n_genes, n))
        w_i = [g2i[g] for g in WNT_9]
        c_i = [g2i[g] for g in CYT_8]
        s_i = [g2i[g] for g in STROMA_6]
        if mode == "planted":
            X[c_i, :40] += 1.3  # CMS1 cytotoxic high
            X[w_i, 40:90] += 1.3  # CMS2 Wnt high
            X[s_i, 130:] += 1.6  # CMS4 stroma high
        elif mode == "refuted":
            X[c_i, :40] -= 0.5
            X[s_i, :40] += 1.0
        elif mode == "mixed":
            X[c_i, :40] += 1.2
            X[w_i, 40:90] += 1.2
            # CMS4 NOT stroma-separated -> X3b fails, X3a passes
            X[c_i, 130:] += 1.0
        return {"name": "SIDRA", "genes": genes, "X": X, "cms": cms}

    def make_prot(rna_obj: Dict[str, object], mode: str) -> Dict[str, object]:
        X_r: np.ndarray = rna_obj["X"]  # type: ignore[assignment]
        y: np.ndarray = rna_obj["y"]  # type: ignore[assignment]
        n = y.size
        P = rng.normal(0.0, 1.0, size=(n_genes, n))
        s_i = [g2i[g] for g in STROMA_6]
        if mode == "planted":
            for gi in s_i:
                P[gi] = X_r[gi] + rng.normal(0.0, 0.3, size=n)
            # CD8A & CD3E detected mostly in MSI-H
            for sym in ("CD8A", "CD3E"):
                row = np.full(n, np.nan)
                det_msi = rng.random(np.sum(y == 1)) < 0.85
                det_mss = rng.random(np.sum(y == 0)) < 0.20
                row[np.where(y == 1)[0][det_msi]] = rng.normal(1.0, 0.4, size=int(det_msi.sum()))
                row[np.where(y == 0)[0][det_mss]] = rng.normal(-0.5, 0.4, size=int(det_mss.sum()))
                P[g2i[sym]] = row
        elif mode == "refuted":
            for gi in s_i:
                P[gi] = -X_r[gi] + rng.normal(0.0, 0.3, size=n)
            for sym in ("CD8A", "CD3E"):
                row = np.full(n, np.nan)
                det_msi = rng.random(np.sum(y == 1)) < 0.25
                det_mss = rng.random(np.sum(y == 0)) < 0.65
                row[np.where(y == 1)[0][det_msi]] = rng.normal(-0.5, 0.4, size=int(det_msi.sum()))
                row[np.where(y == 0)[0][det_mss]] = rng.normal(0.5, 0.4, size=int(det_mss.sum()))
                P[g2i[sym]] = row
        else:
            for gi in s_i:
                P[gi] = X_r[gi] + rng.normal(0.0, 0.3, size=n)
            # CD8A/CD3E random -> X4a passes, X4b fails
            for sym in ("CD8A", "CD3E"):
                row = np.full(n, np.nan)
                det = rng.random(n) < 0.45
                row[det] = rng.normal(0.0, 0.5, size=int(det.sum()))
                P[g2i[sym]] = row
        # Add matching detection-rate background proteins (~45% detected)
        for bi in range(100, 350):
            m = rng.random(n) < 0.45
            P[bi, ~m] = np.nan
        return {"name": "CPTAC_PROT", "genes": genes, "sample_ids": rna_obj["sample_ids"], "P": P, "y": y}

    # 3. Planted -> ALL X1..X5 CONFIRMED
    t_pos = make_msi_rna("TCGA", 80, 40, CYT_8, "planted")
    c_pos = make_msi_rna("CPTAC", 70, 24, CYT_6, "planted")
    v_pos = assign_verdicts(
        evaluate_rnaseq_msi_cohort(t_pos, (w17, 0.0), rng, b_perm=120, b_panel=120, b_boot=60),
        evaluate_rnaseq_msi_cohort(c_pos, (w15, 0.0), rng, b_perm=120, b_panel=120, b_boot=60),
        evaluate_silu_cms_x3(make_cms("planted"), (w17, 0.0), rng, b_perm=120, b_panel=120, b_boot=60),
        evaluate_cptac_proteomics_x4(c_pos, make_prot(c_pos, "planted"), rng, b_perm=120, b_panel=120, b_boot=60),
        evaluate_tcga_b2m_low_x5(t_pos, rng, b_perm=120, b_panel=120),
    )
    for k in ("X1", "X2", "X3", "X4", "X5"):
        chk(f"planted_{k}_CONFIRMED", v_pos[k] == "CONFIRMED")

    # 4. Refuted -> ALL X1..X5 REFUTED
    t_ref = make_msi_rna("TCGA", 80, 40, CYT_8, "refuted")
    c_ref = make_msi_rna("CPTAC", 70, 24, CYT_6, "refuted")
    v_ref = assign_verdicts(
        evaluate_rnaseq_msi_cohort(t_ref, (w17, 0.0), rng, b_perm=80, b_panel=80, b_boot=40),
        evaluate_rnaseq_msi_cohort(c_ref, (w15, 0.0), rng, b_perm=80, b_panel=80, b_boot=40),
        evaluate_silu_cms_x3(make_cms("refuted"), (w17, 0.0), rng, b_perm=80, b_panel=80, b_boot=40),
        evaluate_cptac_proteomics_x4(c_ref, make_prot(c_ref, "refuted"), rng, b_perm=80, b_panel=80, b_boot=40),
        evaluate_tcga_b2m_low_x5(t_ref, rng, b_perm=80, b_panel=80),
    )
    for k in ("X1", "X2", "X3", "X4", "X5"):
        chk(f"refuted_{k}_REFUTED", v_ref[k] == "REFUTED")

    # 5. Partial -> ALL X1..X5 NOT CONFIRMED
    t_nc = make_msi_rna("TCGA", 80, 40, CYT_8, "mixed")
    c_nc = make_msi_rna("CPTAC", 70, 24, CYT_6, "planted")
    x5_nc = evaluate_tcga_b2m_low_x5(t_nc, rng, b_perm=80, b_panel=80)
    x5_nc["composite_cyt8_b2m_low_vs_mss"] = 0.12
    x5_nc["pass"] = False
    v_nc = assign_verdicts(
        evaluate_rnaseq_msi_cohort(t_nc, (w17, 0.0), rng, b_perm=80, b_panel=80, b_boot=40),
        evaluate_rnaseq_msi_cohort(c_nc, (w15, 0.0), rng, b_perm=80, b_panel=80, b_boot=40),
        evaluate_silu_cms_x3(make_cms("mixed"), (w17, 0.0), rng, b_perm=80, b_panel=80, b_boot=40),
        evaluate_cptac_proteomics_x4(c_nc, make_prot(c_nc, "mixed"), rng, b_perm=80, b_panel=80, b_boot=40),
        x5_nc,
    )
    for k in ("X1", "X2", "X3", "X4", "X5"):
        chk(f"partial_{k}_NOT_CONFIRMED", v_nc[k] == "NOT CONFIRMED")

    # 6. Small n -> INCONCLUSIVE on X5
    x5_inc = dict(x5_nc)
    x5_inc["n_b2m_low_msi"] = 5
    v_inc = assign_verdicts(
        evaluate_rnaseq_msi_cohort(t_pos, (w17, 0.0), rng, b_perm=50, b_panel=50, b_boot=30),
        evaluate_rnaseq_msi_cohort(c_pos, (w15, 0.0), rng, b_perm=50, b_panel=50, b_boot=30),
        evaluate_silu_cms_x3(make_cms("planted"), (w17, 0.0), rng, b_perm=50, b_panel=50, b_boot=30),
        evaluate_cptac_proteomics_x4(c_pos, make_prot(c_pos, "planted"), rng, b_perm=50, b_panel=50, b_boot=30),
        x5_inc,
    )
    chk("small_n_X5_INCONCLUSIVE", v_inc["X5"] == "INCONCLUSIVE")

    # 7. All verdict words & claim IDs verified (IM-03)
    seen = set(v_pos.values()) | set(v_ref.values()) | set(v_nc.values()) | set(v_inc.values())
    chk("all_verdict_words_exercised", set(VERDICT_WORDS).issubset(seen))
    chk("all_five_claim_ids_present", set(v_pos.keys()) == {"X1", "X2", "X3", "X4", "X5"})

    n_pass = sum(1 for _, ok in checks if ok)
    print(f"LOOP 7 CROSS-PLATFORM STROMA SELFTEST: {n_pass}/{len(checks)} pass")
    return 0 if n_pass == len(checks) else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Loop 7 cross-platform CRC RNA-seq/proteomics + stroma test")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--geo-dir", dest="geo_dir")
    ap.add_argument("--cbio-dir", dest="cbio_dir")
    ap.add_argument("--out", dest="out_path")
    args = ap.parse_args()
    if args.selftest:
        return run_selftest()
    if not args.geo_dir or not args.cbio_dir or not args.out_path:
        ap.error("Provide --selftest OR --geo-dir, --cbio-dir, and --out")
    payload = run_analysis(args.geo_dir, args.cbio_dir, args.out_path)
    print(json.dumps({"verdicts": payload["verdicts"], "runtime_sec": payload["runtime_sec"]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
