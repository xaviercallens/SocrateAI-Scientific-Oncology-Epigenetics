#!/usr/bin/env python3
"""
Loop 8: Testing surviving AureliaDB/OncoGraph cytotoxic (CYT_8), CD4/CD40 licensing
(LICENSE_4), stromal (STROMA_6), and B2M-low signals across 4 independent human
ICB-treated cohorts (mel_dfci_2019, GSE91061 paired Pre/On, GSE176307 urothelial,
GSE179351 paired MSS CRC/PDAC cICB; 368 biopsies).

Pre-registered in protocol/ICB-TREATED-B2M-CD40-RESPONSE-PREREG.md.
Research only; not human-checked; zero clinical claims.
"""

from __future__ import annotations

import argparse
import collections
import csv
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
from scipy.stats import chi2, norm, rankdata

EXPECTED_SHA256 = {
    "mel_dfci_2019.tar.gz": "2452ad669c631c5c52ac58c28e0545480f75ea836ee3a1cd57980ee200876ad2",
    "GSE91061_series_matrix.txt.gz": "f3ebd04d019afab9f12af0b92cfcafa516bb2b170f5b45d22d5e330e2eebdca0",
    "GSE91061_fpkm.csv.gz": "987c7637e72ff5ad9c9630b0ee959064713cd8f57348d05003fb85a2f4cc43d5",
    "GSE176307_series_matrix.txt.gz": "8f01d22b604ba89d965e02751e080d50448fbf7d14f4279cdc59547f3c328bb9",
    "GSE176307_log.csv.gz": "2a59a9fccf8f8e370807e55f70e441bdce3403420d60d8f12433ec399f850b07",
    "GSE179351_series_matrix.txt.gz": "78a64666658d1090f40ddd22dfd6a4b29c271e198d913e56518f910e64c1b9aa",
    "GSE179351_norm.txt.gz": "b4fece707488dc45e0293223059c4afb38fe41179ff6ba5d51c936ae93437573",
}

CYT_8 = ["CD8A", "CD8B", "CD3E", "CD247", "PRF1", "GZMB", "IFNG", "FASLG"]
LICENSE_4 = ["CD4", "CD40", "CD40LG", "HLA-DRA"]
LICENSE_3 = ["CD4", "CD40", "HLA-DRA"]
STROMA_6 = ["POSTN", "FAP", "COL1A1", "COL3A1", "FN1", "VIM"]
MHCI_3 = ["B2M", "TAP1", "HLA-A"]
ALL_TARGETS = set(CYT_8 + LICENSE_4 + STROMA_6 + MHCI_3)

EXPLICIT_ENTREZ = {
    "925": "CD8A", "926": "CD8B", "916": "CD3E", "919": "CD247",
    "5551": "PRF1", "3002": "GZMB", "3458": "IFNG", "356": "FASLG",
    "920": "CD4", "958": "CD40", "959": "CD40LG", "3122": "HLA-DRA",
    "10631": "POSTN", "2191": "FAP", "1277": "COL1A1", "1281": "COL3A1",
    "2335": "FN1", "7431": "VIM", "567": "B2M", "6890": "TAP1", "3105": "HLA-A",
}

SEED = 20261216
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


def safe_auroc(scores: np.ndarray, labels: np.ndarray) -> float:
    scores = np.asarray(scores, dtype=np.float64)
    labels = np.asarray(labels, dtype=np.int64)
    n_pos = int(np.sum(labels == 1))
    n_neg = int(np.sum(labels == 0))
    if n_pos == 0 or n_neg == 0 or np.all(scores == scores[0]):
        return 0.5
    ranks = rankdata(scores)
    return float(max(0.0, min(1.0, (float(np.sum(ranks[labels == 1])) - n_pos * (n_pos + 1) / 2.0) / float(n_pos * n_neg))))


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


def fit_cox_breslow(X: np.ndarray, times: np.ndarray, events: np.ndarray, l2: float = 1e-5) -> Dict[str, object]:
    X = np.asarray(X, dtype=np.float64)
    if X.ndim == 1:
        X = X[:, None]
    times = np.asarray(times, dtype=np.float64)
    events = np.asarray(events, dtype=np.int64)
    n, p = X.shape
    order = np.argsort(-times, kind="mergesort")
    t_s = times[order]
    e_s = events[order]
    X_s = X[order]
    if not np.any(e_s == 1):
        return {"beta": np.zeros(p), "se": np.full(p, np.nan), "z": np.zeros(p), "loglik": 0.0, "cov": np.eye(p),
                "order": order, "X_s": X_s, "w_s": np.ones(n), "S0_u": np.array([]), "meanX_u": np.zeros((0, p)),
                "u_ends": np.array([], dtype=np.int64), "u_d": np.array([]), "martingale_s": np.zeros(n)}

    uniq_ends: List[int] = []
    uniq_d: List[float] = []
    uniq_sum_X: List[np.ndarray] = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and t_s[j + 1] == t_s[i]:
            j += 1
        d = int(np.sum(e_s[i : j + 1]))
        if d > 0:
            uniq_ends.append(j)
            uniq_d.append(float(d))
            ev_rows = np.where(e_s[i : j + 1] == 1)[0] + i
            uniq_sum_X.append(X_s[ev_rows].sum(axis=0))
        i = j + 1
    u_ends = np.array(uniq_ends, dtype=np.int64)
    u_d = np.array(uniq_d, dtype=np.float64)
    u_sumX = np.vstack(uniq_sum_X)

    def neg_ll_grad(beta: np.ndarray) -> Tuple[float, np.ndarray]:
        eta = np.clip(X_s @ beta, -30.0, 30.0)
        w = np.exp(eta)
        S0 = np.cumsum(w)[u_ends]
        S1 = np.cumsum(X_s * w[:, None], axis=0)[u_ends]
        ll = float(np.sum(u_sumX @ beta - u_d * np.log(S0))) - 0.5 * l2 * float(np.dot(beta, beta))
        grad = np.sum(u_sumX - (u_d / S0)[:, None] * S1, axis=0) - l2 * beta
        return -ll, -grad

    res = minimize(neg_ll_grad, np.zeros(p, dtype=np.float64), jac=True, method="L-BFGS-B")
    beta = res.x.copy()
    eta = np.clip(X_s @ beta, -30.0, 30.0)
    w = np.exp(eta)
    S0 = np.cumsum(w)[u_ends]
    S1 = np.cumsum(X_s * w[:, None], axis=0)[u_ends]
    meanX = S1 / S0[:, None]
    XX = (X_s[:, :, None] * X_s[:, None, :]) * w[:, None, None]
    S2 = np.cumsum(XX, axis=0)[u_ends]
    H = np.zeros((p, p), dtype=np.float64)
    for u in range(u_ends.size):
        H += u_d[u] * (S2[u] / S0[u] - np.outer(meanX[u], meanX[u]))
    H += l2 * np.eye(p)
    cov = np.linalg.pinv(H)
    se = np.sqrt(np.maximum(1e-18, np.diag(cov)))
    z = beta / se
    ll_unpen = float(np.sum(u_sumX @ beta - u_d * np.log(S0)))
    jumps = u_d / S0
    u_first = np.searchsorted(u_ends, np.arange(n), side="left")
    rev_cum = np.concatenate([np.cumsum(jumps[::-1])[::-1], [0.0]])
    mart_s = e_s.astype(np.float64) - rev_cum[u_first] * w
    return {
        "beta": beta, "se": se, "z": z, "loglik": ll_unpen, "cov": cov,
        "order": order, "X_s": X_s, "w_s": w, "S0_u": S0, "meanX_u": meanX,
        "u_ends": u_ends, "u_d": u_d, "martingale_s": mart_s,
    }


def cox_score_z_batch(G_mat: np.ndarray, null_fit: Dict[str, object]) -> np.ndarray:
    order: np.ndarray = null_fit["order"]  # type: ignore[assignment]
    w_s: np.ndarray = null_fit["w_s"]  # type: ignore[assignment]
    S0_u: np.ndarray = null_fit["S0_u"]  # type: ignore[assignment]
    meanX_u: np.ndarray = null_fit["meanX_u"]  # type: ignore[assignment]
    u_ends: np.ndarray = null_fit["u_ends"]  # type: ignore[assignment]
    u_d: np.ndarray = null_fit["u_d"]  # type: ignore[assignment]
    X_s: np.ndarray = null_fit["X_s"]  # type: ignore[assignment]
    mart_s: np.ndarray = null_fit["martingale_s"]  # type: ignore[assignment]
    H_inv: np.ndarray = null_fit["cov"]  # type: ignore[assignment]
    if u_ends.size == 0:
        return np.zeros(G_mat.shape[1], dtype=np.float64)
    G_s = G_mat[order]
    U = G_s.T @ mart_s
    wG = G_s * w_s[:, None]
    S1_g = np.cumsum(wG, axis=0)[u_ends]
    S2_gg = np.cumsum(wG * G_s, axis=0)[u_ends]
    meanG = S1_g / S0_u[:, None]
    I_gg = np.sum(u_d[:, None] * (S2_gg / S0_u[:, None] - meanG * meanG), axis=0)
    p = X_s.shape[1]
    if p > 0:
        I_gZ = np.zeros((G_mat.shape[1], p), dtype=np.float64)
        for j in range(p):
            S2_gj = np.cumsum(wG * X_s[:, j : j + 1], axis=0)[u_ends]
            I_gZ[:, j] = np.sum(u_d[:, None] * (S2_gj / S0_u[:, None] - meanG * meanX_u[:, j : j + 1]), axis=0)
        var_prof = I_gg - np.sum((I_gZ @ H_inv) * I_gZ, axis=1)
    else:
        var_prof = I_gg
    z = np.zeros_like(U)
    valid = var_prof > 1e-12
    z[valid] = U[valid] / np.sqrt(var_prof[valid])
    return z


def fit_cox_unadjusted_null(times: np.ndarray, events: np.ndarray) -> Dict[str, object]:
    """Baseline null fit with 0 covariates (for unadjusted STROMA_6 Rao score test)."""
    n = times.size
    order = np.argsort(-times, kind="mergesort")
    t_s = times[order]
    e_s = events[order]
    uniq_ends: List[int] = []
    uniq_d: List[float] = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and t_s[j + 1] == t_s[i]:
            j += 1
        d = int(np.sum(e_s[i : j + 1]))
        if d > 0:
            uniq_ends.append(j)
            uniq_d.append(float(d))
        i = j + 1
    u_ends = np.array(uniq_ends, dtype=np.int64)
    u_d = np.array(uniq_d, dtype=np.float64)
    w_s = np.ones(n, dtype=np.float64)
    S0 = np.cumsum(w_s)[u_ends]
    jumps = u_d / S0
    u_first = np.searchsorted(u_ends, np.arange(n), side="left")
    rev_cum = np.concatenate([np.cumsum(jumps[::-1])[::-1], [0.0]])
    mart_s = e_s.astype(np.float64) - rev_cum[u_first]
    return {
        "order": order, "X_s": np.zeros((n, 0)), "w_s": w_s, "S0_u": S0,
        "meanX_u": np.zeros((u_ends.size, 0)), "u_ends": u_ends, "u_d": u_d,
        "martingale_s": mart_s, "cov": np.zeros((0, 0)),
    }


def eval_auroc_dual_null(
    Z: np.ndarray,
    y: np.ndarray,
    target_idx: np.ndarray,
    pools: List[np.ndarray],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
    b_boot: int = B_BOOT,
) -> Dict[str, object]:
    score = Z[target_idx].mean(axis=0)
    obs = safe_auroc(score, y)
    ci = list(bootstrap_auroc_ci(score, y, rng, n_boot=b_boot))
    perm_ge = 0
    for _ in range(b_perm):
        if safe_auroc(score, rng.permutation(y)) >= obs - 1e-12:
            perm_ge += 1
    p_perm = float((1 + perm_ge) / (b_perm + 1))
    r_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools])
    null_aucs = np.array([safe_auroc(Z[r_idx[:, b]].mean(axis=0), y) for b in range(b_panel)], dtype=np.float64)
    p_panel = float((1 + np.sum(null_aucs >= obs - 1e-12)) / (b_panel + 1))
    return {
        "auroc": obs, "ci95": ci, "p_perm": p_perm, "p_panel": p_panel,
        "null_panel_mean": float(null_aucs.mean()), "null_panel_sd": float(null_aucs.std()),
    }


def eval_paired_surge_dual_null(
    D: np.ndarray,
    target_idx: np.ndarray,
    target_names: Sequence[str],
    pools: List[np.ndarray],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
) -> Dict[str, object]:
    """D is (n_genes, n_pairs) paired On - Pre log2 matrix. Exact sign-flip perm + matched panels."""
    n_pairs = D.shape[1]
    per_gene = D[target_idx].mean(axis=1)
    obs = float(per_gene.mean())
    pt_scores = D[target_idx].mean(axis=0)  # (n_pairs,)
    signs = rng.choice([-1.0, 1.0], size=(b_perm, n_pairs))
    perm_means = (signs @ pt_scores) / float(n_pairs)
    p_perm = float((1 + np.sum(perm_means >= obs - 1e-12)) / (b_perm + 1))
    gene_means = D.mean(axis=1)
    r_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools])
    null_deltas = gene_means[r_idx].mean(axis=0)
    p_panel = float((1 + np.sum(null_deltas >= obs - 1e-12)) / (b_panel + 1))
    return {
        "n_pairs": n_pairs,
        "mean_paired_delta": obs,
        "n_pos_genes": int(np.sum(per_gene > 0.0)),
        "per_gene_delta": dict(zip(target_names, [float(v) for v in per_gene])),
        "p_perm": p_perm,
        "p_panel": p_panel,
        "null_panel_mean": float(null_deltas.mean()),
    }


def eval_cox_dual_null(
    score_vec: np.ndarray,
    cov_mat: np.ndarray | None,
    times: np.ndarray,
    events: np.ndarray,
    rand_scores: np.ndarray,
    direction: str,
    rng: np.random.Generator,
    b_perm: int = B_PERM,
) -> Dict[str, object]:
    s_std = zscore_vec(score_vec)
    n = s_std.size
    if cov_mat is None or cov_mat.shape[1] == 0:
        null_fit = fit_cox_unadjusted_null(times, events)
        full_fit = fit_cox_breslow(s_std[:, None], times, events)
    else:
        null_fit = fit_cox_breslow(cov_mat, times, events)
        full_fit = fit_cox_breslow(np.column_stack([s_std, cov_mat]), times, events)
    beta = float(full_fit["beta"][0])  # type: ignore[index]
    se = float(full_fit["se"][0])  # type: ignore[index]
    wald_z = float(full_fit["z"][0])  # type: ignore[index]
    hr = float(math.exp(beta))
    z_obs = float(cox_score_z_batch(s_std[:, None], null_fit)[0])
    z_rand = cox_score_z_batch(rand_scores, null_fit)
    perm_mat = np.column_stack([s_std[rng.permutation(n)] for _ in range(b_perm)])
    z_perm = cox_score_z_batch(perm_mat, null_fit)
    if direction == "protective":
        p_perm = float((1 + np.sum(z_perm <= z_obs + 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(z_rand <= z_obs + 1e-12)) / (rand_scores.shape[1] + 1))
    else:
        p_perm = float((1 + np.sum(z_perm >= z_obs - 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(z_rand >= z_obs - 1e-12)) / (rand_scores.shape[1] + 1))
    return {
        "n_patients": n, "n_events": int(events.sum()), "beta": beta, "se": se,
        "hr": hr, "hr_ci95": [float(math.exp(beta - 1.96 * se)), float(math.exp(beta + 1.96 * se))],
        "wald_z": wald_z, "score_z": z_obs, "p_perm": p_perm, "p_panel": p_panel,
        "null_panel_z_mean": float(z_rand.mean()),
    }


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


def load_mel_dfci(icb_dir: str) -> Dict[str, object]:
    sdir = os.path.join(icb_dir, "mel_dfci_2019")
    prows = read_cbio_tsv(os.path.join(sdir, "data_clinical_patient.txt"))
    srows = read_cbio_tsv(os.path.join(sdir, "data_clinical_sample.txt"))
    pat_m = {r["PATIENT_ID"]: r for r in prows}
    smp_m = {r["SAMPLE_ID"]: r for r in srows}

    # Read B2M non-silent mutations
    b2m_mut_samples: Dict[str, List[str]] = collections.defaultdict(list)
    with open(os.path.join(sdir, "data_mutations.txt"), encoding="utf-8", errors="replace") as f:
        mh: List[str] | None = None
        for line in f:
            if line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if mh is None:
                mh = parts
                continue
            r = dict(zip(mh, parts))
            if r.get("Hugo_Symbol") == "B2M" and r.get("Variant_Classification") != "Silent":
                b2m_mut_samples[r["Tumor_Sample_Barcode"]].append(r["Variant_Classification"])

    with open(os.path.join(sdir, "data_mrna_seq_tpm.txt"), encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        val_start = 2 if (len(hdr) > 1 and "entrez" in hdr[1].lower()) else 1
        sids = hdr[val_start:]
        gene_map: Dict[str, np.ndarray] = {}
        entrez_map: Dict[str, str] = {}
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < len(hdr):
                continue
            sym = parts[0].strip()
            if val_start == 2 and sym and parts[1].strip():
                entrez_map[parts[1].strip()] = sym
            if not sym or sym in gene_map:
                continue
            vals = np.array([float(x) for x in parts[val_start:]], dtype=np.float64)
            gene_map[sym] = np.log2(np.maximum(0.0, vals) + 1.0)

    genes = sorted(gene_map.keys())
    X = np.vstack([gene_map[g] for g in genes])
    y_resp = np.full(len(sids), -1, dtype=np.int64)
    os_t = np.zeros(len(sids), dtype=np.float64)
    os_e = np.zeros(len(sids), dtype=np.int64)
    pfs_t = np.zeros(len(sids), dtype=np.float64)
    pfs_e = np.zeros(len(sids), dtype=np.int64)
    tmb = np.full(len(sids), np.nan)
    purity = np.full(len(sids), np.nan)
    b2m_mut_info: List[Dict[str, object]] = []

    for i, sid in enumerate(sids):
        sr = smp_m.get(sid, {})
        pr = pat_m.get(sr.get("PATIENT_ID", sid), {})
        br = pr.get("BR", "")
        if br in ("Complete Response", "Partial Response"):
            y_resp[i] = 1
        elif br in ("Progressive Disease", "Stable Disease"):
            y_resp[i] = 0
        os_t[i] = max(0.01, float(pr.get("OS_MONTHS", "0.01")))
        os_e[i] = 1 if pr.get("OS_STATUS", "").startswith("1:") else 0
        pfs_t[i] = max(0.01, float(pr.get("PFS_MONTHS", "0.01")))
        pfs_e[i] = 1 if pr.get("PFS_STATUS", "").startswith("1:") else 0
        try:
            tmb[i] = float(sr.get("TMB_NONSYNONYMOUS", ""))
        except ValueError:
            pass
        try:
            purity[i] = float(sr.get("PURITY", ""))
        except ValueError:
            pass
        if sid in b2m_mut_samples:
            b2m_mut_info.append({"sample_id": sid, "variants": b2m_mut_samples[sid], "response": br, "os_months": os_t[i], "os_event": int(os_e[i]), "idx": i})

    return {
        "name": "MEL_DFCI_2019", "genes": genes, "X": X, "sids": sids,
        "y_resp": y_resp, "os_t": os_t, "os_e": os_e, "pfs_t": pfs_t, "pfs_e": pfs_e,
        "tmb": tmb, "purity": purity, "b2m_mut_info": b2m_mut_info, "entrez_map": entrez_map,
    }


def load_gse91061(icb_dir: str, entrez_to_sym: Dict[str, str]) -> Dict[str, object]:
    with gzip.open(os.path.join(icb_dir, "GSE91061_series_matrix.txt.gz"), "rt", encoding="utf-8", errors="replace") as f:
        titles: List[str] = []
        visits: List[str] = []
        resps: List[str] = []
        for line in f:
            if line.startswith("!Sample_title"):
                titles = [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith("!Sample_characteristics_ch1"):
                vals = [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
                if vals[0].startswith("visit"):
                    visits = [v.split(": ", 1)[1] for v in vals]
                elif vals[0].startswith("response"):
                    resps = [v.split(": ", 1)[1] for v in vals]
    meta = {t: (t.split("_")[0], v, r) for t, v, r in zip(titles, visits, resps)}

    with gzip.open(os.path.join(icb_dir, "GSE91061_fpkm.csv.gz"), "rt", encoding="utf-8", errors="replace") as f:
        rdr = csv.reader(f)
        hdr = next(rdr)
        s_names = hdr[1:]
        gene_map: Dict[str, np.ndarray] = {}
        for row in rdr:
            sym = entrez_to_sym.get(row[0].strip())
            if not sym or sym in gene_map:
                continue
            vals = np.array([float(x) for x in row[1:]], dtype=np.float64)
            gene_map[sym] = np.log2(np.maximum(0.0, vals) + 1.0)

    genes = sorted(gene_map.keys())
    X = np.vstack([gene_map[g] for g in genes])
    pre_idx: List[int] = []
    pre_y: List[int] = []
    on_idx: List[int] = []
    on_y: List[int] = []
    by_pt: Dict[str, Dict[str, int]] = collections.defaultdict(dict)

    for ci, sn in enumerate(s_names):
        if sn not in meta:
            continue
        pt, vis, resp = meta[sn]
        by_pt[pt][vis] = ci
        if resp in ("PRCR", "SD", "PD"):
            y_val = 1 if resp == "PRCR" else 0
            if vis == "Pre":
                pre_idx.append(ci)
                pre_y.append(y_val)
            elif vis == "On":
                on_idx.append(ci)
                on_y.append(y_val)

    pair_pre: List[int] = []
    pair_on: List[int] = []
    pair_pts: List[str] = []
    for pt in sorted(by_pt.keys()):
        if "Pre" in by_pt[pt] and "On" in by_pt[pt]:
            pair_pts.append(pt)
            pair_pre.append(by_pt[pt]["Pre"])
            pair_on.append(by_pt[pt]["On"])

    return {
        "name": "GSE91061_RIAZ", "genes": genes, "X": X,
        "pre_idx": np.array(pre_idx, dtype=np.int64), "pre_y": np.array(pre_y, dtype=np.int64),
        "on_idx": np.array(on_idx, dtype=np.int64), "on_y": np.array(on_y, dtype=np.int64),
        "pair_pre": np.array(pair_pre, dtype=np.int64), "pair_on": np.array(pair_on, dtype=np.int64),
        "pair_pts": pair_pts,
    }


def load_gse176307(icb_dir: str) -> Dict[str, object]:
    with gzip.open(os.path.join(icb_dir, "GSE176307_series_matrix.txt.gz"), "rt", encoding="utf-8", errors="replace") as f:
        titles: List[str] = []
        char_rows: List[List[str]] = []
        for line in f:
            if line.startswith("!Sample_title"):
                titles = [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith("!Sample_characteristics_ch1"):
                char_rows.append([x.strip('"') for x in line.rstrip("\n").split("\t")[1:]])
    meta: Dict[str, Dict[str, str]] = {}
    for i, t in enumerate(titles):
        sid = t.split()[-1]
        d: Dict[str, str] = {}
        for row in char_rows:
            if i < len(row) and ": " in row[i]:
                k, v = row[i].split(": ", 1)
                d[k.strip()] = v.strip()
        meta[sid] = d

    with gzip.open(os.path.join(icb_dir, "GSE176307_log.csv.gz"), "rt", encoding="utf-8", errors="replace") as f:
        rdr = csv.reader(f)
        genes = [g.strip() for g in next(rdr)[1:]]
        sids: List[str] = []
        rows_list: List[np.ndarray] = []
        for row in rdr:
            sid = row[0].strip()
            if sid not in meta:
                continue
            sids.append(sid)
            rows_list.append(np.array([float(x) for x in row[1:]], dtype=np.float64))

    X = np.vstack(rows_list).T  # (n_genes, n_samples)
    y_resp = np.full(len(sids), -1, dtype=np.int64)
    os_t = np.full(len(sids), -1.0)
    os_e = np.full(len(sids), -1, dtype=np.int64)
    pfs_t = np.full(len(sids), -1.0)
    pfs_e = np.full(len(sids), -1, dtype=np.int64)

    for i, sid in enumerate(sids):
        d = meta[sid]
        resp = d.get("io.response", "")
        if resp in ("CR", "PR"):
            y_resp[i] = 1
        elif resp in ("PD", "SD"):
            y_resp[i] = 0
        try:
            ot = float(d.get("overall survival", ""))
            al = d.get("alive", "")
            if al in ("Yes", "No") and (ot > 0 or al == "No"):
                os_t[i] = max(0.01, ot)
                os_e[i] = 1 if al == "No" else 0
        except ValueError:
            pass
        try:
            pt = float(d.get("pfs", ""))
            pr = d.get("progressed", "")
            if pr in ("Yes", "No") and (pt > 0 or pr == "Yes"):
                pfs_t[i] = max(0.01, pt)
                pfs_e[i] = 1 if pr == "Yes" else 0
        except ValueError:
            pass

    return {
        "name": "GSE176307_UROTHELIAL", "genes": genes, "X": X, "sids": sids,
        "y_resp": y_resp, "os_t": os_t, "os_e": os_e, "pfs_t": pfs_t, "pfs_e": pfs_e,
    }


def load_gse179351(icb_dir: str) -> Dict[str, object]:
    with gzip.open(os.path.join(icb_dir, "GSE179351_series_matrix.txt.gz"), "rt", encoding="utf-8", errors="replace") as f:
        titles: List[str] = []
        ctypes: List[str] = []
        tpts: List[str] = []
        for line in f:
            if line.startswith("!Sample_title"):
                titles = [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith("!Sample_characteristics_ch1"):
                vals = [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
                if vals[0].startswith("cancer type"):
                    ctypes = [v.split(": ", 1)[1] for v in vals]
                elif vals[0].startswith("time point"):
                    tpts = [v.split(": ", 1)[1] for v in vals]
    # Sample titles like '4-Pre-Tx' map to column header 'X4.Pre.Tx'
    title_to_meta = {f"X{t.replace('-', '.')}": (t.split("-")[0], ct, tp) for t, ct, tp in zip(titles, ctypes, tpts)}

    with gzip.open(os.path.join(icb_dir, "GSE179351_norm.txt.gz"), "rt", encoding="utf-8", errors="replace") as f:
        hdr = [x.strip('"') for x in f.readline().rstrip("\n").split("\t")]
        s_cols = hdr[10:]
        gene_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = [x.strip('"') for x in line.rstrip("\n").split("\t")]
            if len(parts) != len(hdr) + 1:
                continue
            sym = parts[4].strip()
            gtype = parts[5].strip()
            if not sym or (gtype != "protein_coding" and sym not in ALL_TARGETS) or sym in gene_map:
                continue
            vals = np.array([float(x) for x in parts[11:]], dtype=np.float64)
            gene_map[sym] = np.log2(np.maximum(0.0, vals) + 1.0)

    genes = sorted(gene_map.keys())
    X = np.vstack([gene_map[g] for g in genes])
    by_pt: Dict[Tuple[str, str], Dict[str, int]] = collections.defaultdict(dict)
    for ci, col in enumerate(s_cols):
        if col in title_to_meta:
            pt, ct, tp = title_to_meta[col]
            by_pt[(ct, pt)][tp] = ci

    all_pre: List[int] = []
    all_on: List[int] = []
    crc_pre: List[int] = []
    crc_on: List[int] = []
    for (ct, pt) in sorted(by_pt.keys()):
        d = by_pt[(ct, pt)]
        if "Pre-Tx" in d and "Pre-xRT" in d:
            all_pre.append(d["Pre-Tx"])
            all_on.append(d["Pre-xRT"])
            if ct == "MSS CRC":
                crc_pre.append(d["Pre-Tx"])
                crc_on.append(d["Pre-xRT"])

    return {
        "name": "GSE179351_PARIKH_CICB", "genes": genes, "X": X,
        "pair_pre": np.array(all_pre, dtype=np.int64), "pair_on": np.array(all_on, dtype=np.int64),
        "crc_pre": np.array(crc_pre, dtype=np.int64), "crc_on": np.array(crc_on, dtype=np.int64),
    }


def evaluate_all(
    mel: Dict[str, object],
    riaz: Dict[str, object],
    uro: Dict[str, object],
    parikh: Dict[str, object],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
    b_boot: int = B_BOOT,
) -> Dict[str, object]:
    # --- Helper to evaluate pre-treatment response (I1a & I1b) ---
    def eval_pre_resp(genes: List[str], X: np.ndarray, y: np.ndarray, lic_list: List[str]) -> Dict[str, object]:
        g2i = {g: i for i, g in enumerate(genes)}
        Z = zscore_rows(X)
        means = X.mean(axis=1)
        bg = np.array([i for i, g in enumerate(genes) if g not in ALL_TARGETS], dtype=np.int64)
        cyt_i = np.array([g2i[g] for g in CYT_8], dtype=np.int64)
        lic_i = np.array([g2i[g] for g in lic_list], dtype=np.int64)
        str_i = np.array([g2i[g] for g in STROMA_6], dtype=np.int64)
        p_cyt = build_matched_pools(means, g2i, bg, CYT_8)
        p_lic = build_matched_pools(means, g2i, bg, lic_list)
        r_cyt = eval_auroc_dual_null(Z, y, cyt_i, p_cyt, rng, b_perm=b_perm, b_panel=b_panel, b_boot=b_boot)
        r_cyt["pass"] = bool(r_cyt["auroc"] >= 0.62 and r_cyt["p_perm"] < 0.05 and r_cyt["p_panel"] < 0.05)
        r_lic = eval_auroc_dual_null(Z, y, lic_i, p_lic, rng, b_perm=b_perm, b_panel=b_panel, b_boot=b_boot)
        r_lic["pass"] = bool(r_lic["auroc"] >= 0.62 and r_lic["p_perm"] < 0.05 and r_lic["p_panel"] < 0.05)
        # Descriptive combinations
        s_comb = Z[cyt_i].mean(axis=0) + Z[lic_i].mean(axis=0)
        s_ims = Z[cyt_i].mean(axis=0) - Z[str_i].mean(axis=0)
        return {
            "n_resp": int(np.sum(y == 1)), "n_nonresp": int(np.sum(y == 0)),
            "CYT_8": r_cyt, "LICENSE": r_lic,
            "desc_auroc_cyt_plus_lic": safe_auroc(s_comb, y),
            "desc_auroc_cyt_minus_stroma": safe_auroc(s_ims, y),
            "desc_auroc_stroma6": safe_auroc(Z[str_i].mean(axis=0), y),
        }

    # 1. I1a & I1b across 3 independent pre-treatment cohorts
    mel_y = mel["y_resp"]  # type: ignore[assignment]
    mel_ev = mel_y >= 0
    i1_mel = eval_pre_resp(mel["genes"], mel["X"][:, mel_ev], mel_y[mel_ev], LICENSE_4)  # type: ignore[index,arg-type]

    riaz_pre_idx: np.ndarray = riaz["pre_idx"]  # type: ignore[assignment]
    i1_riaz = eval_pre_resp(riaz["genes"], riaz["X"][:, riaz_pre_idx], riaz["pre_y"], LICENSE_4)  # type: ignore[index,arg-type]

    uro_y = uro["y_resp"]  # type: ignore[assignment]
    uro_ev = uro_y >= 0
    i1_uro = eval_pre_resp(uro["genes"], uro["X"][:, uro_ev], uro_y[uro_ev], LICENSE_3)  # type: ignore[index,arg-type]

    # 2. I2a & I2b paired On - Pre surge (GSE91061 n=43 + GSE179351 n=16) + GSE91061 On-treatment response (n=55)
    def eval_paired(genes: List[str], X: np.ndarray, pre_i: np.ndarray, on_i: np.ndarray) -> Dict[str, object]:
        g2i = {g: i for i, g in enumerate(genes)}
        D = X[:, on_i] - X[:, pre_i]
        means = X[:, pre_i].mean(axis=1)
        bg = np.array([i for i, g in enumerate(genes) if g not in ALL_TARGETS], dtype=np.int64)
        cyt_i = np.array([g2i[g] for g in CYT_8], dtype=np.int64)
        lic_i = np.array([g2i[g] for g in LICENSE_4], dtype=np.int64)
        p_cyt = build_matched_pools(means, g2i, bg, CYT_8)
        p_lic = build_matched_pools(means, g2i, bg, LICENSE_4)
        res_c = eval_paired_surge_dual_null(D, cyt_i, CYT_8, p_cyt, rng, b_perm=b_perm, b_panel=b_panel)
        res_c["pass"] = bool(res_c["mean_paired_delta"] >= 0.25 and res_c["p_perm"] < 0.05 and res_c["p_panel"] < 0.05)
        res_l = eval_paired_surge_dual_null(D, lic_i, LICENSE_4, p_lic, rng, b_perm=b_perm, b_panel=b_panel)
        res_l["pass"] = bool(res_l["mean_paired_delta"] >= 0.20 and res_l["p_perm"] < 0.05 and res_l["p_panel"] < 0.05)
        return {"CYT_8_paired": res_c, "LICENSE_4_paired": res_l}

    i2_riaz_pair = eval_paired(riaz["genes"], riaz["X"], riaz["pair_pre"], riaz["pair_on"])  # type: ignore[arg-type]
    i2_parikh_pair = eval_paired(parikh["genes"], parikh["X"], parikh["pair_pre"], parikh["pair_on"])  # type: ignore[arg-type]
    i2_parikh_crc = eval_paired(parikh["genes"], parikh["X"], parikh["crc_pre"], parikh["crc_on"])  # type: ignore[arg-type]

    # GSE91061 On-treatment response sharpening (n=55)
    rg2i = {g: i for i, g in enumerate(riaz["genes"])}  # type: ignore[arg-type]
    X_riaz: np.ndarray = riaz["X"]  # type: ignore[assignment]
    X_on = X_riaz[:, riaz["on_idx"]]  # type: ignore[index]
    y_on: np.ndarray = riaz["on_y"]  # type: ignore[assignment]
    Z_on = zscore_rows(X_on)
    bg_r = np.array([i for i, g in enumerate(riaz["genes"]) if g not in ALL_TARGETS], dtype=np.int64)  # type: ignore[arg-type]
    comb_idx = np.array([rg2i[g] for g in CYT_8 + LICENSE_4], dtype=np.int64)
    p_comb_on = build_matched_pools(X_on.mean(axis=1), rg2i, bg_r, CYT_8 + LICENSE_4)
    riaz_on_comb = eval_auroc_dual_null(Z_on, y_on, comb_idx, p_comb_on, rng, b_perm=b_perm, b_panel=b_panel, b_boot=b_boot)
    riaz_on_cyt = eval_auroc_dual_null(Z_on, y_on, np.array([rg2i[g] for g in CYT_8]), build_matched_pools(X_on.mean(axis=1), rg2i, bg_r, CYT_8), rng, b_perm=b_perm, b_panel=b_panel, b_boot=b_boot)
    riaz_on_lic = eval_auroc_dual_null(Z_on, y_on, np.array([rg2i[g] for g in LICENSE_4]), build_matched_pools(X_on.mean(axis=1), rg2i, bg_r, LICENSE_4), rng, b_perm=b_perm, b_panel=b_panel, b_boot=b_boot)
    i2b_pass = bool(
        i2_riaz_pair["LICENSE_4_paired"]["pass"]  # type: ignore[index]
        and riaz_on_comb["auroc"] >= 0.70
        and riaz_on_comb["p_perm"] < 0.05
        and riaz_on_comb["p_panel"] < 0.05
        and riaz_on_comb["auroc"] > i1_riaz["desc_auroc_cyt_plus_lic"]
    )

    # 3. I3: Direct Human Test of B2M-Low + CD4/CD40 Licensing Under ICB
    # I3a: GSE91061 bottom-third pre-treatment B2M-low paired patients (n=14 of 43)
    pair_pre: np.ndarray = riaz["pair_pre"]  # type: ignore[assignment]
    pair_on: np.ndarray = riaz["pair_on"]  # type: ignore[assignment]
    b2m_pre_vals = X_riaz[rg2i["B2M"], pair_pre]
    n_b2m_low_pair = max(1, int(pair_pre.size // 3))
    low_ord = np.argsort(b2m_pre_vals)[:n_b2m_low_pair]
    i3a_pair = eval_paired(riaz["genes"], X_riaz, pair_pre[low_ord], pair_on[low_ord])  # type: ignore[arg-type]
    i3a_pass = bool(
        i3a_pair["CYT_8_paired"]["pass"]  # type: ignore[index]
        and i3a_pair["LICENSE_4_paired"]["mean_paired_delta"] > 0.0  # type: ignore[index]
        and i3a_pair["LICENSE_4_paired"]["p_perm"] < 0.05  # type: ignore[index]
    )

    # I3b: mel_dfci_2019 bottom-quartile pre-treatment B2M-low patients (n=30 of 119)
    mg2i = {g: i for i, g in enumerate(mel["genes"])}  # type: ignore[arg-type]
    X_mel_ev = mel["X"][:, mel_ev]  # type: ignore[index]
    y_mel_ev = mel_y[mel_ev]
    b2m_mel = X_mel_ev[mg2i["B2M"]]
    n_b2m_low_mel = max(1, int(y_mel_ev.size // 4))
    low_m_idx = np.argsort(b2m_mel)[:n_b2m_low_mel]
    Z_mel_low = zscore_rows(X_mel_ev[:, low_m_idx])
    y_mel_low = y_mel_ev[low_m_idx]
    bg_m = np.array([i for i, g in enumerate(mel["genes"]) if g not in ALL_TARGETS], dtype=np.int64)  # type: ignore[arg-type]
    p_lic_m = build_matched_pools(X_mel_ev[:, low_m_idx].mean(axis=1), mg2i, bg_m, LICENSE_4)
    p_cyt_m = build_matched_pools(X_mel_ev[:, low_m_idx].mean(axis=1), mg2i, bg_m, CYT_8)
    i3b_lic = eval_auroc_dual_null(Z_mel_low, y_mel_low, np.array([mg2i[g] for g in LICENSE_4]), p_lic_m, rng, b_perm=b_perm, b_panel=b_panel, b_boot=b_boot)
    i3b_cyt = eval_auroc_dual_null(Z_mel_low, y_mel_low, np.array([mg2i[g] for g in CYT_8]), p_cyt_m, rng, b_perm=b_perm, b_panel=b_panel, b_boot=b_boot)
    i3b_lic["n_resp"] = int(np.sum(y_mel_low == 1))
    i3b_lic["n_nonresp"] = int(np.sum(y_mel_low == 0))
    i3b_pass = bool(i3b_lic["auroc"] >= 0.65 and i3b_lic["p_perm"] < 0.05 and i3b_lic["p_panel"] < 0.05)

    # 4. I4a & I4b: ICB Overall Survival (mel_dfci_2019 n=121 + GSE176307 n=88)
    def eval_icb_survival(genes: List[str], X: np.ndarray, times: np.ndarray, events: np.ndarray, extra: np.ndarray | None = None) -> Dict[str, object]:
        ok = events >= 0
        X_ok = X[:, ok]
        t_ok = times[ok]
        e_ok = events[ok]
        g2i = {g: i for i, g in enumerate(genes)}
        Z = zscore_rows(X_ok)
        means = X_ok.mean(axis=1)
        bg = np.array([i for i, g in enumerate(genes) if g not in ALL_TARGETS], dtype=np.int64)
        cyt_i = np.array([g2i[g] for g in CYT_8], dtype=np.int64)
        str_i = np.array([g2i[g] for g in STROMA_6], dtype=np.int64)
        z_cyt = zscore_vec(Z[cyt_i].mean(axis=0))
        z_str = zscore_vec(Z[str_i].mean(axis=0))
        p_cyt = build_matched_pools(means, g2i, bg, CYT_8)
        p_str = build_matched_pools(means, g2i, bg, STROMA_6)
        rc_i = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in p_cyt])
        rs_i = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in p_str])
        n = t_ok.size
        rand_cyt = np.column_stack([zscore_vec(Z[rc_i[:, b]].mean(axis=0)) for b in range(b_panel)])
        rand_str = np.column_stack([zscore_vec(Z[rs_i[:, b]].mean(axis=0)) for b in range(b_panel)])

        i4a = eval_cox_dual_null(z_cyt, z_str[:, None], t_ok, e_ok, rand_cyt, "protective", rng, b_perm=b_perm)
        i4a["pass"] = bool(i4a["hr"] <= 0.85 and i4a["p_perm"] < 0.05 and i4a["p_panel"] < 0.05)
        i4b = eval_cox_dual_null(z_str, None, t_ok, e_ok, rand_str, "adverse", rng, b_perm=b_perm)
        i4b["pass"] = bool(i4b["hr"] >= 1.15 and i4b["p_perm"] < 0.05 and i4b["p_panel"] < 0.05)
        desc: Dict[str, object] = {}
        if extra is not None:
            ex_ok = extra[ok]
            valid_ex = np.all(np.isfinite(ex_ok), axis=1)
            if int(valid_ex.sum()) >= 30:
                cov_e = np.column_stack([z_str[valid_ex], np.column_stack([zscore_vec(ex_ok[valid_ex, k]) for k in range(ex_ok.shape[1])])])
                fit_e = fit_cox_breslow(np.column_stack([z_cyt[valid_ex], cov_e]), t_ok[valid_ex], e_ok[valid_ex])
                desc["CYT_8_adj_stroma_tmb_purity_OS"] = {
                    "n": int(valid_ex.sum()), "hr": float(math.exp(fit_e["beta"][0])),  # type: ignore[index]
                    "wald_z": float(fit_e["z"][0]), "p_two_sided": float(2 * norm.sf(abs(float(fit_e["z"][0])))),  # type: ignore[index]
                }
        return {"I4a_CYT8_adj_STROMA6_OS": i4a, "I4b_STROMA6_OS": i4b, "desc": desc}

    mel_extra = np.column_stack([np.log1p(np.maximum(0.0, mel["tmb"])), mel["purity"]])  # type: ignore[arg-type]
    i4_mel_os = eval_icb_survival(mel["genes"], mel["X"], mel["os_t"], mel["os_e"], extra=mel_extra)  # type: ignore[arg-type]
    i4_mel_pfs = eval_icb_survival(mel["genes"], mel["X"], mel["pfs_t"], mel["pfs_e"])  # type: ignore[arg-type]
    i4_uro_os = eval_icb_survival(uro["genes"], uro["X"], uro["os_t"], uro["os_e"])  # type: ignore[arg-type]
    i4_uro_pfs = eval_icb_survival(uro["genes"], uro["X"], uro["pfs_t"], uro["pfs_e"])  # type: ignore[arg-type]

    # Assign pre-registered verdicts
    def v_i1(sub: str) -> str:
        items = [i1_mel[sub], i1_riaz[sub], i1_uro[sub]]
        n_pass = sum(1 for x in items if x["pass"])  # type: ignore[index]
        if n_pass >= 2 and all(x["auroc"] > 0.50 for x in items):  # type: ignore[index]
            return "CONFIRMED"
        if all(x["auroc"] <= 0.50 for x in items):  # type: ignore[index]
            return "REFUTED"
        return "NOT CONFIRMED"

    p_r_c = i2_riaz_pair["CYT_8_paired"]
    p_p_c = i2_parikh_pair["CYT_8_paired"]
    v_i2a = "CONFIRMED" if (p_r_c["pass"] and p_p_c["pass"]) else ("REFUTED" if (p_r_c["mean_paired_delta"] <= 0.0 and p_p_c["mean_paired_delta"] <= 0.0) else "NOT CONFIRMED")  # type: ignore[index]
    v_i2b = "CONFIRMED" if i2b_pass else ("REFUTED" if (i2_riaz_pair["LICENSE_4_paired"]["mean_paired_delta"] <= 0.0 and riaz_on_comb["auroc"] <= 0.50) else "NOT CONFIRMED")  # type: ignore[index]

    if n_b2m_low_pair < 5 or n_b2m_low_mel < 10:
        v_i3 = "INCONCLUSIVE"
    elif i3a_pass and i3b_pass:
        v_i3 = "CONFIRMED"
    elif i3a_pair["CYT_8_paired"]["mean_paired_delta"] <= 0.0 and i3b_lic["auroc"] <= 0.50:  # type: ignore[index]
        v_i3 = "REFUTED"
    else:
        v_i3 = "NOT CONFIRMED"

    a1, a2 = i4_mel_os["I4a_CYT8_adj_STROMA6_OS"], i4_uro_os["I4a_CYT8_adj_STROMA6_OS"]
    v_i4a = "CONFIRMED" if (a1["pass"] and a2["pass"]) else ("REFUTED" if (a1["hr"] >= 1.0 and a2["hr"] >= 1.0) else "NOT CONFIRMED")  # type: ignore[index]
    b1, b2 = i4_mel_os["I4b_STROMA6_OS"], i4_uro_os["I4b_STROMA6_OS"]
    v_i4b = "CONFIRMED" if (b1["pass"] and b2["pass"]) else ("REFUTED" if (b1["hr"] <= 1.0 and b2["hr"] <= 1.0) else "NOT CONFIRMED")  # type: ignore[index]

    return {
        "I1_pre_treatment_response": {"MEL_DFCI_2019": i1_mel, "GSE91061_Pre": i1_riaz, "GSE176307_Urothelial": i1_uro},
        "I2_paired_on_treatment_and_sharpening": {
            "GSE91061_paired_n43": i2_riaz_pair,
            "GSE179351_paired_all_n16": i2_parikh_pair,
            "GSE179351_paired_MSS_CRC_n11_desc": i2_parikh_crc,
            "GSE91061_on_treatment_n55_comb": riaz_on_comb,
            "GSE91061_on_treatment_n55_CYT8": riaz_on_cyt,
            "GSE91061_on_treatment_n55_LICENSE4": riaz_on_lic,
            "I2b_pass": i2b_pass,
        },
        "I3_B2M_low_licensing": {
            "I3a_GSE91061_B2M_low_paired_n14": i3a_pair,
            "I3a_pass": i3a_pass,
            "I3b_MEL_DFCI_B2M_low_n30_LICENSE4": i3b_lic,
            "I3b_MEL_DFCI_B2M_low_n30_CYT8_desc": i3b_cyt,
            "I3b_pass": i3b_pass,
            "mel_dfci_B2M_mutated_desc": mel.get("b2m_mut_info", []),
        },
        "I4_ICB_survival": {
            "MEL_DFCI_OS": i4_mel_os, "MEL_DFCI_PFS_desc": i4_mel_pfs,
            "GSE176307_OS": i4_uro_os, "GSE176307_PFS_desc": i4_uro_pfs,
        },
        "verdicts": {"I1a": v_i1("CYT_8"), "I1b": v_i1("LICENSE"), "I2a": v_i2a, "I2b": v_i2b, "I3": v_i3, "I4a": v_i4a, "I4b": v_i4b},
    }


def run_analysis(icb_dir: str, tcga_rna: str, out_path: str) -> Dict[str, object]:
    t0 = time.time()
    verified: Dict[str, str] = {}
    for fname, exp in EXPECTED_SHA256.items():
        fp = os.path.join(icb_dir, fname)
        act = sha256_file(fp)
        if act != exp:
            raise ValueError(f"SHA-256 mismatch for {fname}: {act} != {exp}")
        verified[fname] = act

    mel = load_mel_dfci(icb_dir)
    # Build complete Entrez->Symbol map from TCGA RNA header + mel_dfci + verified NCBI IDs
    tcga_e2s: Dict[str, str] = {}
    if tcga_rna and os.path.exists(tcga_rna):
        with open(tcga_rna, encoding="utf-8", errors="replace") as f:
            f.readline()
            for line in f:
                p = line.split("\t", 3)
                if len(p) >= 2 and p[0].strip() and p[1].strip():
                    tcga_e2s[p[1].strip()] = p[0].strip()
    e2s = {**tcga_e2s, **mel["entrez_map"], **EXPLICIT_ENTREZ}  # type: ignore[arg-type]

    riaz = load_gse91061(icb_dir, e2s)
    uro = load_gse176307(icb_dir)
    parikh = load_gse179351(icb_dir)

    rng = np.random.default_rng(SEED)
    out = evaluate_all(mel, riaz, uro, parikh, rng)
    out["experiment"] = "icb_treated_b2m_cd40_response_20261216"
    out["preregistration"] = "protocol/ICB-TREATED-B2M-CD40-RESPONSE-PREREG.md"
    out["seed"] = SEED
    out["b_perm"] = B_PERM
    out["b_panel"] = B_PANEL
    out["verified_input_sha256"] = verified
    out["runtime_sec"] = round(time.time() - t0, 2)

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    return out


def run_selftest() -> int:
    checks: List[Tuple[str, bool]] = []

    def chk(name: str, cond: bool) -> None:
        checks.append((name, bool(cond)))
        if not cond:
            print(f"FAIL: {name}")

    # 1. Constant-vector & edge cases
    chk("safe_auroc_constant", safe_auroc(np.ones(10), np.array([0] * 5 + [1] * 5)) == 0.5)
    chk("zscore_constant", np.all(zscore_vec(np.full(10, 3.0)) == 0.0))

    # 2. Build realistic 1,000-gene synthetic 4-cohort generator
    rng = np.random.default_rng(99)
    n_genes = 1000
    t_list = sorted(ALL_TARGETS)
    genes = t_list + [f"BG_{i:04d}" for i in range(n_genes - len(t_list))]
    g2i = {g: i for i, g in enumerate(genes)}

    def synth_bundle(mode: str) -> Tuple[Dict[str, object], Dict[str, object], Dict[str, object], Dict[str, object]]:
        c_i = [g2i[g] for g in CYT_8]
        l_i = [g2i[g] for g in LICENSE_4]
        s_i = [g2i[g] for g in STROMA_6]
        base = rng.uniform(3.0, 10.0, size=(n_genes, 1))

        def mk_resp_surv(name: str, n: int) -> Dict[str, object]:
            y = np.array([1] * (n // 2) + [0] * (n - n // 2), dtype=np.int64)
            X = base + rng.normal(0.0, 0.7, size=(n_genes, n))
            lat_c = rng.normal(0.0, 1.0, size=n)
            lat_l = rng.normal(0.0, 1.0, size=n)
            lat_s = rng.normal(0.0, 1.0, size=n)
            X[c_i] += 0.9 * lat_c
            X[l_i] += 0.9 * lat_l
            X[s_i] += 0.9 * lat_s
            if mode == "planted":
                X[c_i, : n // 2] += 0.9
                X[l_i, : n // 2] += 0.9
                lin = -0.65 * lat_c + 0.65 * lat_s
            elif mode == "refuted":
                X[c_i, : n // 2] -= 0.9
                X[l_i, : n // 2] -= 0.9
                lin = +0.65 * lat_c - 0.65 * lat_s
            else:
                X[c_i, : n // 2] += 0.10
                X[l_i, : n // 2] += 0.10
                lin = -0.05 * lat_c + 0.05 * lat_s
            t_ev = rng.exponential(scale=1.0 / np.exp(lin - 1.0))
            t_c = rng.uniform(1.0, 5.0, size=n)
            return {
                "name": name, "genes": genes, "X": X, "y_resp": y,
                "os_t": np.minimum(t_ev, t_c), "os_e": (t_ev <= t_c).astype(np.int64),
                "pfs_t": np.minimum(t_ev, t_c), "pfs_e": (t_ev <= t_c).astype(np.int64),
                "tmb": rng.uniform(1.0, 20.0, size=n), "purity": rng.uniform(0.3, 0.9, size=n),
                "b2m_mut_info": [],
            }

        mel_s = mk_resp_surv("MEL", 120)
        uro_s = mk_resp_surv("URO", 100)

        # Riaz paired (n=42 pairs)
        n_p = 42
        X_pre = base + rng.normal(0.0, 0.7, size=(n_genes, n_p))
        X_on = X_pre + rng.normal(0.0, 0.4, size=(n_genes, n_p))
        y_p = np.array([1] * 14 + [0] * 28, dtype=np.int64)
        if mode == "planted":
            X_pre[c_i, :14] += 0.6
            X_pre[l_i, :14] += 0.6
            X_on[c_i] += 1.0
            X_on[l_i] += 0.9
            X_on[c_i, :14] += 1.0
            X_on[l_i, :14] += 1.0
        elif mode == "refuted":
            X_pre[c_i, :14] -= 0.7
            X_pre[l_i, :14] -= 0.7
            X_on[c_i] -= 0.8
            X_on[l_i] -= 0.8
            X_on[c_i, :14] -= 0.7
            X_on[l_i, :14] -= 0.7
        else:
            X_pre[c_i, :14] += 0.1
            X_on[c_i] += 0.08
            X_on[l_i] += 0.08
        X_r = np.hstack([X_pre, X_on])
        riaz_s = {
            "name": "RIAZ", "genes": genes, "X": X_r,
            "pre_idx": np.arange(n_p), "pre_y": y_p,
            "on_idx": np.arange(n_p, 2 * n_p), "on_y": y_p,
            "pair_pre": np.arange(n_p), "pair_on": np.arange(n_p, 2 * n_p),
        }

        # Parikh paired (n=16)
        n_k = 16
        Xp = base + rng.normal(0.0, 0.6, size=(n_genes, n_k))
        Xo = Xp + rng.normal(0.0, 0.35, size=(n_genes, n_k))
        if mode == "planted":
            Xo[c_i] += 1.0
            Xo[l_i] += 0.9
        elif mode == "refuted":
            Xo[c_i] -= 0.8
            Xo[l_i] -= 0.8
        else:
            Xo[c_i] += 0.08
        parikh_s = {
            "name": "PARIKH", "genes": genes, "X": np.hstack([Xp, Xo]),
            "pair_pre": np.arange(n_k), "pair_on": np.arange(n_k, 2 * n_k),
            "crc_pre": np.arange(10), "crc_on": np.arange(n_k, n_k + 10),
        }
        return mel_s, riaz_s, uro_s, parikh_s

    # 3. Planted -> ALL 7 verdicts CONFIRMED
    v_pos = evaluate_all(*synth_bundle("planted"), rng, b_perm=120, b_panel=120, b_boot=60)["verdicts"]  # type: ignore[index]
    for k in ("I1a", "I1b", "I2a", "I2b", "I3", "I4a", "I4b"):
        chk(f"planted_{k}_CONFIRMED", v_pos[k] == "CONFIRMED")

    # 4. Refuted -> ALL 7 verdicts REFUTED
    v_ref = evaluate_all(*synth_bundle("refuted"), rng, b_perm=80, b_panel=80, b_boot=40)["verdicts"]  # type: ignore[index]
    for k in ("I1a", "I1b", "I2a", "I2b", "I3", "I4a", "I4b"):
        chk(f"refuted_{k}_REFUTED", v_ref[k] == "REFUTED")

    # 5. Weak/partial -> ALL 7 verdicts NOT CONFIRMED
    v_nc = evaluate_all(*synth_bundle("mixed"), rng, b_perm=80, b_panel=80, b_boot=40)["verdicts"]  # type: ignore[index]
    for k in ("I1a", "I1b", "I2a", "I2b", "I3", "I4a", "I4b"):
        chk(f"partial_{k}_NOT_CONFIRMED", v_nc[k] == "NOT CONFIRMED")

    # 6. Small B2M-low cohort -> INCONCLUSIVE on I3
    m_s, r_s, u_s, p_s = synth_bundle("planted")
    r_s["pair_pre"] = r_s["pair_pre"][:6]  # type: ignore[index]
    r_s["pair_on"] = r_s["pair_on"][:6]  # type: ignore[index]
    v_inc = evaluate_all(m_s, r_s, u_s, p_s, rng, b_perm=60, b_panel=60, b_boot=30)["verdicts"]  # type: ignore[index]
    chk("small_n_I3_INCONCLUSIVE", v_inc["I3"] == "INCONCLUSIVE")

    # 7. All 4 verdict words & all 7 claim IDs verified
    seen = set(v_pos.values()) | set(v_ref.values()) | set(v_nc.values()) | set(v_inc.values())
    chk("all_verdict_words_exercised", set(VERDICT_WORDS).issubset(seen))
    chk("all_seven_claim_ids_present", set(v_pos.keys()) == {"I1a", "I1b", "I2a", "I2b", "I3", "I4a", "I4b"})

    n_pass = sum(1 for _, ok in checks if ok)
    print(f"LOOP 8 ICB TREATED SELFTEST: {n_pass}/{len(checks)} pass")
    return 0 if n_pass == len(checks) else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Loop 8 human ICB-treated response, paired surge, and B2M-low licensing")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--icb-dir", dest="icb_dir")
    ap.add_argument("--tcga-rna", dest="tcga_rna", default="")
    ap.add_argument("--out", dest="out_path")
    args = ap.parse_args()
    if args.selftest:
        return run_selftest()
    if not args.icb_dir or not args.out_path:
        ap.error("Provide --selftest OR --icb-dir and --out")
    out = run_analysis(args.icb_dir, args.tcga_rna, args.out_path)
    print(json.dumps({"verdicts": out["verdicts"], "runtime_sec": out["runtime_sec"]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
