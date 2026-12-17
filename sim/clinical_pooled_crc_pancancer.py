#!/usr/bin/env python3
"""Loop 10: Full Clinical & Driver-Mutation Adjustment, Pooled Multi-Cohort Statistical
Power in pMMR/MSS Colorectal Cancer (GSE39582, TCGA-COADREAD, Sidra-LUMC AC-ICAM),
and Pan-Cancer Extension Across Lung (TCGA-LUAD), Breast (TCGA-BRCA), and Melanoma
(TCGA-SKCM).

Written 2026-12-16 by a language model (Antigravity / Gemini). Not human-checked.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import math
import os
import re
import time
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np
from scipy import optimize, stats

SEED = 20261216
B_PERM = 2000
B_PANEL = 2000
K_POOL = 200

CYT_8 = ["CD8A", "CD8B", "CD3E", "CD247", "PRF1", "GZMB", "IFNG", "FASLG"]
LICENSE_4 = ["CD4", "CD40", "CD40LG", "HLA-DRA"]
STROMA_6 = ["POSTN", "FAP", "COL1A1", "COL3A1", "FN1", "VIM"]
ALL_TARGETS = sorted(set(CYT_8 + LICENSE_4 + STROMA_6))
TARGET_SET = set(ALL_TARGETS)

SILENT_CLASSES = {
    "Silent",
    "Intron",
    "3'UTR",
    "5'UTR",
    "3'Flank",
    "5'Flank",
    "IGR",
    "RNA",
    "Targeted_Region",
}


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def zscore_vec(v: np.ndarray) -> np.ndarray:
    v = np.asarray(v, dtype=np.float64)
    sd = float(np.std(v, ddof=1)) if v.size > 1 else 0.0
    if sd <= 1e-12:
        return np.zeros_like(v)
    return (v - float(np.mean(v))) / sd


def zscore_cols(M: np.ndarray) -> np.ndarray:
    means = np.mean(M, axis=0, keepdims=True)
    sds = np.std(M, axis=0, ddof=1, keepdims=True)
    sds = np.where(sds <= 1e-12, 1.0, sds)
    return (M - means) / sds


def drop_constant_cols(X: np.ndarray, names: Sequence[str]) -> Tuple[np.ndarray, List[str]]:
    keep = [j for j in range(X.shape[1]) if float(np.std(X[:, j])) > 1e-10]
    if not keep:
        return np.zeros((X.shape[0], 0), dtype=np.float64), []
    return X[:, keep], [names[j] for j in keep]


def parse_roman_stage(s: str) -> int:
    u = s.strip().upper().replace("STAGE", "").strip()
    if not u or u in ("NA", "N/A", "X", "[NOT AVAILABLE]", "NOS", "I/II NOS"):
        return 0
    if u.startswith("IV") or u.startswith("4"):
        return 4
    if u.startswith("III") or u.startswith("3"):
        return 3
    if u.startswith("II") or u.startswith("2"):
        return 2
    if u.startswith("I") or u.startswith("1"):
        return 1
    return 0


def read_cbio_tsv(path: str) -> List[Dict[str, str]]:
    rows: List[Dict[str, str]] = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        hdr: List[str] | None = None
        for line in f:
            if line.startswith("#"):
                continue
            parts = line.rstrip("\r\n").split("\t")
            if hdr is None:
                hdr = parts
                continue
            if len(parts) < len(hdr):
                parts += [""] * (len(hdr) - len(parts))
            rows.append(dict(zip(hdr, parts)))
    return rows


def parse_maf_drivers(
    maf_path: str,
    sample_to_patient: Dict[str, str],
    driver_genes: Sequence[str],
) -> Tuple[set[str], Dict[str, set[str]]]:
    """Return (patients_with_maf_records, {gene: set of patients with non-silent mutation})."""
    drv_set = set(driver_genes)
    maf_patients: set[str] = set()
    mut_by_gene: Dict[str, set[str]] = {g: set() for g in driver_genes}
    if not os.path.exists(maf_path):
        return maf_patients, mut_by_gene
    with open(maf_path, "r", encoding="utf-8", errors="replace") as f:
        hdr: List[str] | None = None
        i_gene = 0
        i_vc = -1
        i_tsb = -1
        for line in f:
            if line.startswith("#"):
                continue
            parts = line.rstrip("\r\n").split("\t")
            if hdr is None:
                hdr = parts
                i_gene = hdr.index("Hugo_Symbol")
                i_vc = hdr.index("Variant_Classification") if "Variant_Classification" in hdr else -1
                i_tsb = hdr.index("Tumor_Sample_Barcode") if "Tumor_Sample_Barcode" in hdr else -1
                continue
            if i_tsb < 0 or len(parts) <= max(i_gene, i_vc, i_tsb):
                continue
            tsb = parts[i_tsb].strip()
            pid = sample_to_patient.get(tsb, tsb[:12])
            maf_patients.add(pid)
            g = parts[i_gene].strip()
            if g in drv_set:
                vc = parts[i_vc].strip() if i_vc >= 0 else ""
                if vc not in SILENT_CLASSES:
                    mut_by_gene[g].add(pid)
    return maf_patients, mut_by_gene


def parse_gpl570(annot_path: str) -> Dict[str, str]:
    probe_to_gene: Dict[str, str] = {}
    with gzip.open(annot_path, "rt", encoding="utf-8", errors="replace") as f:
        in_table = False
        hdr: List[str] | None = None
        i_id = 0
        i_sym = 2
        for line in f:
            if line.startswith("!platform_table_begin"):
                in_table = True
                continue
            if line.startswith("!platform_table_end"):
                break
            if not in_table:
                continue
            parts = line.rstrip("\r\n").split("\t")
            if hdr is None:
                hdr = parts
                i_id = hdr.index("ID")
                i_sym = hdr.index("Gene symbol")
                continue
            if len(parts) <= max(i_id, i_sym):
                continue
            pid = parts[i_id].strip()
            sym_raw = parts[i_sym].strip()
            if not pid or not sym_raw or "///" in sym_raw:
                continue
            probe_to_gene[pid] = sym_raw
    return probe_to_gene


# ---------------- Exact Breslow Cox PH + Stratified Rao Score + Meta-Analysis ---------------- #


def fit_cox_breslow(
    X: np.ndarray, times: np.ndarray, events: np.ndarray, l2: float = 1e-4
) -> Dict[str, Any]:
    """Exact Breslow partial-likelihood Cox PH regression (descending-time risk sets)."""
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
        return {
            "beta": np.zeros(p),
            "se": np.full(p, np.nan),
            "z": np.zeros(p),
            "cov": np.eye(p),
            "order": order,
            "X_s": X_s,
            "w_s": np.ones(n),
            "S0_u": np.array([]),
            "meanX_u": np.zeros((0, p)),
            "u_ends": np.array([], dtype=np.int64),
            "u_d": np.array([]),
            "martingale_s": np.zeros(n),
        }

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

    def neg_ll_and_grad(beta: np.ndarray) -> Tuple[float, np.ndarray]:
        eta = np.clip(X_s @ beta, -30.0, 30.0)
        w = np.exp(eta)
        S0_all = np.cumsum(w)
        S1_all = np.cumsum(X_s * w[:, None], axis=0)
        S0 = S0_all[u_ends]
        S1 = S1_all[u_ends]
        ll = float(np.sum(u_sumX @ beta - u_d * np.log(S0))) - 0.5 * l2 * float(np.dot(beta, beta))
        grad = np.sum(u_sumX - (u_d / S0)[:, None] * S1, axis=0) - l2 * beta
        return -ll, -grad

    if p == 0:
        beta = np.zeros(0, dtype=np.float64)
        w = np.ones(n, dtype=np.float64)
        S0 = np.cumsum(w)[u_ends]
        meanX = np.zeros((len(u_ends), 0), dtype=np.float64)
        cov = np.zeros((0, 0), dtype=np.float64)
        se = np.zeros(0, dtype=np.float64)
        z = np.zeros(0, dtype=np.float64)
    else:
        res = optimize.minimize(neg_ll_and_grad, np.zeros(p, dtype=np.float64), jac=True, method="L-BFGS-B")
        beta = res.x.copy()
        eta = np.clip(X_s @ beta, -30.0, 30.0)
        w = np.exp(eta)
        S0_all = np.cumsum(w)
        S1_all = np.cumsum(X_s * w[:, None], axis=0)
        S0 = S0_all[u_ends]
        S1 = S1_all[u_ends]
        meanX = S1 / S0[:, None]
        XX = (X_s[:, :, None] * X_s[:, None, :]) * w[:, None, None]
        S2 = np.cumsum(XX, axis=0)[u_ends]
        H = np.zeros((p, p), dtype=np.float64)
        for u in range(u_ends.size):
            H += u_d[u] * (S2[u] / S0[u] - np.outer(meanX[u], meanX[u]))
        H += l2 * np.eye(p)
        try:
            cov = np.linalg.inv(H)
        except np.linalg.LinAlgError:
            cov = np.linalg.pinv(H)
        se = np.sqrt(np.maximum(1e-18, np.diag(cov)))
        z = beta / se

    jumps = u_d / S0
    u_first = np.searchsorted(u_ends, np.arange(n), side="left")
    rev_cum = np.concatenate([np.cumsum(jumps[::-1])[::-1], [0.0]])
    Lambda0_s = rev_cum[u_first]
    martingale_s = e_s.astype(np.float64) - Lambda0_s * w

    return {
        "beta": beta,
        "se": se,
        "z": z,
        "cov": cov,
        "order": order,
        "X_s": X_s,
        "w_s": w,
        "S0_u": S0,
        "meanX_u": meanX,
        "u_ends": u_ends,
        "u_d": u_d,
        "martingale_s": martingale_s,
    }


def cox_score_uv_batch(G_mat: np.ndarray, null_fit: Dict[str, Any]) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Exact profile Rao Score (U, var_prof, z) for B candidate columns simultaneously."""
    order = null_fit["order"]
    w_s = null_fit["w_s"]
    S0_u = null_fit["S0_u"]
    meanX_u = null_fit["meanX_u"]
    u_ends = null_fit["u_ends"]
    u_d = null_fit["u_d"]
    X_s = null_fit["X_s"]
    mart_s = null_fit["martingale_s"]
    H_zz_inv = null_fit["cov"]

    B = G_mat.shape[1]
    if u_ends.size == 0:
        z0 = np.zeros(B, dtype=np.float64)
        return z0, z0, z0

    G_s = G_mat[order]
    U = G_s.T @ mart_s
    wG = G_s * w_s[:, None]
    S1_g = np.cumsum(wG, axis=0)[u_ends]
    S2_gg = np.cumsum(wG * G_s, axis=0)[u_ends]
    meanG = S1_g / S0_u[:, None]
    I_gg = np.sum(u_d[:, None] * (S2_gg / S0_u[:, None] - meanG * meanG), axis=0)

    p = X_s.shape[1]
    if p > 0:
        I_gZ = np.zeros((B, p), dtype=np.float64)
        for j in range(p):
            S2_gj = np.cumsum(wG * X_s[:, j : j + 1], axis=0)[u_ends]
            I_gZ[:, j] = np.sum(u_d[:, None] * (S2_gj / S0_u[:, None] - meanG * meanX_u[:, j : j + 1]), axis=0)
        quad = np.sum((I_gZ @ H_zz_inv) * I_gZ, axis=1)
        var_prof = np.maximum(0.0, I_gg - quad)
    else:
        var_prof = np.maximum(0.0, I_gg)

    z = np.zeros(B, dtype=np.float64)
    valid = var_prof > 1e-12
    z[valid] = U[valid] / np.sqrt(var_prof[valid])
    return U, var_prof, z


def meta_analyze_log_hr(betas: Sequence[float], ses: Sequence[float]) -> Dict[str, Any]:
    """Inverse-variance Fixed-Effect & DerSimonian-Laird Random-Effects meta-analysis."""
    b = np.asarray(betas, dtype=np.float64)
    s = np.asarray(ses, dtype=np.float64)
    k = len(b)
    w = 1.0 / np.maximum(s * s, 1e-18)
    sum_w = float(np.sum(w))
    b_fe = float(np.sum(w * b) / sum_w)
    se_fe = math.sqrt(1.0 / sum_w)
    z_fe = b_fe / se_fe
    p_fe = float(2.0 * stats.norm.sf(abs(z_fe)))

    Q = float(np.sum(w * (b - b_fe) ** 2))
    df = max(1, k - 1)
    p_het = float(stats.chi2.sf(Q, df)) if k > 1 else 1.0
    I2 = max(0.0, (Q - df) / Q) * 100.0 if (k > 1 and Q > 0.0) else 0.0
    denom = sum_w - float(np.sum(w * w) / sum_w)
    tau2 = max(0.0, (Q - df) / denom) if (k > 1 and denom > 1e-12) else 0.0

    w_re = 1.0 / (s * s + tau2)
    sum_w_re = float(np.sum(w_re))
    b_re = float(np.sum(w_re * b) / sum_w_re)
    se_re = math.sqrt(1.0 / sum_w_re)
    z_re = b_re / se_re
    p_re = float(2.0 * stats.norm.sf(abs(z_re)))

    return {
        "k": int(k),
        "beta_fe": b_fe,
        "se_fe": se_fe,
        "hr_fe": math.exp(b_fe),
        "ci95_fe": [math.exp(b_fe - 1.959964 * se_fe), math.exp(b_fe + 1.959964 * se_fe)],
        "z_fe": z_fe,
        "p_wald_fe_two_sided": p_fe,
        "beta_re": b_re,
        "se_re": se_re,
        "hr_re": math.exp(b_re),
        "ci95_re": [math.exp(b_re - 1.959964 * se_re), math.exp(b_re + 1.959964 * se_re)],
        "z_re": z_re,
        "p_wald_re_two_sided": p_re,
        "cochran_Q": Q,
        "p_het": p_het,
        "I2_pct": I2,
        "tau2": tau2,
    }


def build_shared_matched_pools(
    cohorts: Sequence[Dict[str, Any]],
    common_genes: Sequence[str],
    panel: Sequence[str],
    k_pool: int = K_POOL,
) -> List[np.ndarray]:
    """Match each target gene to the k_pool nearest non-target common genes by cross-cohort mean rank/z expression."""
    z_means = np.zeros(len(common_genes), dtype=np.float64)
    for c in cohorts:
        g2i = c["gene_to_idx"]
        idx = np.array([g2i[g] for g in common_genes], dtype=np.int64)
        mu = np.mean(c["X"][idx, :], axis=1)
        z_means += zscore_vec(mu)
    z_means /= float(len(cohorts))

    bg_idx = np.array([i for i, g in enumerate(common_genes) if g not in TARGET_SET], dtype=np.int64)
    bg_vals = z_means[bg_idx]
    order = np.argsort(bg_vals)
    bg_sorted_idx = bg_idx[order]
    bg_sorted_val = bg_vals[order]
    n_bg = len(bg_sorted_idx)
    k = min(k_pool, n_bg)
    cg2i = {g: i for i, g in enumerate(common_genes)}

    pools: List[np.ndarray] = []
    for g in panel:
        ti = cg2i[g]
        mu = float(z_means[ti])
        pos = int(np.searchsorted(bg_sorted_val, mu))
        lo = max(0, pos - k)
        hi = min(n_bg, pos + k)
        cand = bg_sorted_idx[lo:hi]
        dists = np.abs(z_means[cand] - mu)
        pools.append(cand[np.argsort(dists)[:k]])
    return pools


def evaluate_pooled_panel(
    cohorts: Sequence[Dict[str, Any]],
    common_genes: Sequence[str],
    panel: Sequence[str],
    direction: str,  # "protective" (HR < 1, z < 0) or "adverse" (HR > 1, z > 0)
    endpoint: str,   # "primary" or "os" or "pfs"
    cov_key: str,    # e.g. "covs_full_plus_stroma" or "covs_full_plus_cyt8" or "covs_stage_only"
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
) -> Dict[str, Any]:
    """Fit exact multivariable Cox PH per cohort, pool via FE/RE meta-analysis, and run exact
    stratified multi-cohort Rao Score dual-nulls (within-stage perms + shared matched panels).
    """
    assert direction in ("protective", "adverse")
    pools = build_shared_matched_pools(cohorts, common_genes, panel, K_POOL)
    # Pre-draw shared B_PANEL random panels (indices into common_genes)
    # shape (b_panel, len(panel))
    shared_draws = np.column_stack([rng.choice(pl, size=b_panel, replace=True) for pl in pools])

    per_cohort: Dict[str, Any] = {}
    betas: List[float] = []
    ses: List[float] = []
    U_obs_tot = 0.0
    V_obs_tot = 0.0
    U_perm_tot = np.zeros(b_perm, dtype=np.float64)
    V_perm_tot = np.zeros(b_perm, dtype=np.float64)
    U_panel_tot = np.zeros(b_panel, dtype=np.float64)
    V_panel_tot = np.zeros(b_panel, dtype=np.float64)

    for c in cohorts:
        times = c[f"{endpoint}_times"]
        events = c[f"{endpoint}_events"]
        valid_mask = (times > 0.0) & ((events == 0) | (events == 1))
        t_v = times[valid_mask]
        e_v = events[valid_mask]
        stages_v = c["stages"][valid_mask]
        cov_raw = c[cov_key][valid_mask]
        cov_names = c[f"{cov_key}_names"]
        cov_v, kept_names = drop_constant_cols(cov_raw, cov_names)

        X_v = c["X"][:, valid_mask]
        g2i = c["gene_to_idx"]
        p_idxs = [g2i[g] for g in panel]
        g_score = zscore_vec(np.mean(X_v[p_idxs, :], axis=0))

        # Fit full Cox PH model [g_score, cov_v]
        design = np.column_stack([g_score, cov_v]) if cov_v.shape[1] > 0 else g_score[:, None]
        full_fit = fit_cox_breslow(design, t_v, e_v)
        beta_k = float(full_fit["beta"][0])
        se_k = float(full_fit["se"][0])
        z_wald_k = float(full_fit["z"][0])
        hr_k = math.exp(beta_k)
        ci_k = [math.exp(beta_k - 1.959964 * se_k), math.exp(beta_k + 1.959964 * se_k)]

        # Null Cox fit on covariates only for exact profile Rao score dual-nulls
        null_fit = fit_cox_breslow(cov_v, t_v, e_v)
        u_obs, v_obs, z_obs = cox_score_uv_batch(g_score[:, None], null_fit)
        u_obs_f = float(u_obs[0])
        v_obs_f = float(v_obs[0])
        z_obs_f = float(z_obs[0])

        # Within-stage permutation null (B_PERM)
        n_v = len(t_v)
        stage_groups = [np.flatnonzero(stages_v == st) for st in sorted(set(stages_v.tolist()))]
        G_perm = np.empty((n_v, b_perm), dtype=np.float64)
        for b in range(b_perm):
            gp = g_score.copy()
            for grp in stage_groups:
                if len(grp) > 1:
                    gp[grp] = rng.permutation(gp[grp])
            G_perm[:, b] = gp
        u_p, v_p, z_p = cox_score_uv_batch(G_perm, null_fit)

        # Shared cross-cohort expression-matched random panels (B_PANEL)
        common_to_local = np.array([g2i[g] for g in common_genes], dtype=np.int64)
        X_common_v = X_v[common_to_local, :]  # (n_common, n_v)
        G_pan = np.empty((n_v, b_panel), dtype=np.float64)
        for b in range(b_panel):
            G_pan[:, b] = zscore_vec(np.mean(X_common_v[shared_draws[b], :], axis=0))
        u_m, v_m, z_m = cox_score_uv_batch(G_pan, null_fit)

        if direction == "protective":
            p_perm_k = float((1 + np.sum(z_p <= z_obs_f)) / (b_perm + 1))
            p_panel_k = float((1 + np.sum(z_m <= z_obs_f)) / (b_panel + 1))
        else:
            p_perm_k = float((1 + np.sum(z_p >= z_obs_f)) / (b_perm + 1))
            p_panel_k = float((1 + np.sum(z_m >= z_obs_f)) / (b_panel + 1))

        per_cohort[c["name"]] = {
            "n": int(n_v),
            "events": int(np.sum(e_v == 1)),
            "n_covariates": len(kept_names),
            "covariates": kept_names,
            "beta": beta_k,
            "se": se_k,
            "hr": hr_k,
            "ci95": ci_k,
            "z_wald": z_wald_k,
            "z_score": z_obs_f,
            "p_perm": p_perm_k,
            "p_panel": p_panel_k,
            "panel_null_z_mean": float(np.mean(z_m)),
            "panel_null_z_sd": float(np.std(z_m, ddof=1)),
        }

        betas.append(beta_k)
        ses.append(se_k)
        U_obs_tot += u_obs_f
        V_obs_tot += v_obs_f
        U_perm_tot += u_p
        V_perm_tot += v_p
        U_panel_tot += u_m
        V_panel_tot += v_m

    meta = meta_analyze_log_hr(betas, ses)
    z_obs_pool = U_obs_tot / math.sqrt(max(1e-12, V_obs_tot))
    z_perm_pool = U_perm_tot / np.sqrt(np.maximum(1e-12, V_perm_tot))
    z_panel_pool = U_panel_tot / np.sqrt(np.maximum(1e-12, V_panel_tot))

    if direction == "protective":
        p_perm_pool = float((1 + np.sum(z_perm_pool <= z_obs_pool)) / (b_perm + 1))
        p_panel_pool = float((1 + np.sum(z_panel_pool <= z_obs_pool)) / (b_panel + 1))
    else:
        p_perm_pool = float((1 + np.sum(z_perm_pool >= z_obs_pool)) / (b_perm + 1))
        p_panel_pool = float((1 + np.sum(z_panel_pool >= z_obs_pool)) / (b_panel + 1))

    return {
        "panel": list(panel),
        "direction": direction,
        "endpoint": endpoint,
        "total_n": int(sum(d["n"] for d in per_cohort.values())),
        "total_events": int(sum(d["events"] for d in per_cohort.values())),
        "meta": meta,
        "stratified_score_z": float(z_obs_pool),
        "pooled_p_perm": p_perm_pool,
        "pooled_p_panel": p_panel_pool,
        "pooled_panel_null_z_mean": float(np.mean(z_panel_pool)),
        "pooled_panel_null_z_sd": float(np.std(z_panel_pool, ddof=1)),
        "per_cohort": per_cohort,
    }


# ---------------- Cohort Loaders ---------------- #


def _attach_panel_covs(cohort: Dict[str, Any]) -> None:
    """Attach z(STROMA_6) and z(CYT_8) augmented covariate matrices cleanly."""
    g2i = cohort["gene_to_idx"]
    X = cohort["X"]
    z_str = zscore_vec(np.mean(X[[g2i[g] for g in STROMA_6], :], axis=0))
    z_cyt = zscore_vec(np.mean(X[[g2i[g] for g in CYT_8], :], axis=0))

    base_full = cohort["covs_full"]
    base_names = list(cohort["covs_full_names"])
    cohort["covs_full_plus_stroma"] = np.column_stack([base_full, z_str])
    cohort["covs_full_plus_stroma_names"] = base_names + ["STROMA_6"]
    cohort["covs_full_plus_cyt8"] = np.column_stack([base_full, z_cyt])
    cohort["covs_full_plus_cyt8_names"] = base_names + ["CYT_8"]

    st_only = cohort["stages"][:, None]
    cohort["covs_stage_only"] = st_only
    cohort["covs_stage_only_names"] = ["Stage"]
    cohort["covs_stage_plus_stroma"] = np.column_stack([st_only, z_str])
    cohort["covs_stage_plus_stroma_names"] = ["Stage", "STROMA_6"]


def load_gse39582_pmmr_full(geo_dir: str, probe_to_gene: Dict[str, str]) -> Dict[str, Any]:
    mpath = os.path.join(geo_dir, "GSE39582_series_matrix.txt.gz")
    char_rows: List[List[str]] = []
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
                    if g is None:
                        continue
                    vals = np.array([float(x.strip().strip('"')) for x in parts[1:]], dtype=np.float64)
                    if g not in gene_sums:
                        gene_sums[g] = vals
                        gene_cnts[g] = 1
                    else:
                        gene_sums[g] += vals
                        gene_cnts[g] += 1
                break

    by_key: Dict[str, List[str]] = {}
    for row in char_rows:
        for v in row:
            if ":" in v:
                k = v.split(":", 1)[0].strip()
                by_key[k] = [x.split(":", 1)[1].strip() if ":" in x else "" for x in row]
                break

    keep_idx: List[int] = []
    times: List[float] = []
    events: List[int] = []
    os_times: List[float] = []
    os_events: List[int] = []
    stages: List[float] = []
    ages_raw: List[float] = []
    age_na: List[float] = []
    sex_male: List[float] = []
    proximal: List[float] = []
    chemo_y: List[float] = []
    chemo_na: List[float] = []
    kras_m: List[float] = []
    kras_na: List[float] = []
    braf_m: List[float] = []
    braf_na: List[float] = []
    tp53_m: List[float] = []
    tp53_na: List[float] = []

    for i in range(n_cols):
        if by_key["dataset"][i] == "Non Tumoral":
            continue
        if by_key["mmr.status"][i] != "pMMR":
            continue
        st_s = by_key["tnm.stage"][i]
        if st_s not in ("1", "2", "3", "4"):
            continue
        ev_s = by_key["rfs.event"][i]
        tm_s = by_key["rfs.delay"][i]
        if ev_s not in ("0", "1") or tm_s in ("N/A", ""):
            continue
        tval = float(tm_s)
        if tval <= 0.0 and ev_s == "0":
            continue
        keep_idx.append(i)
        times.append(max(tval, 0.01))
        events.append(int(ev_s))
        stages.append(float(st_s))

        oe = by_key["os.event"][i]
        ot = by_key["os.delay (months)"][i]
        if oe in ("0", "1") and ot not in ("N/A", "") and (float(ot) > 0 or oe == "1"):
            os_times.append(max(float(ot), 0.01))
            os_events.append(int(oe))
        else:
            os_times.append(-1.0)
            os_events.append(-1)

        ag = by_key["age.at.diagnosis (year)"][i]
        if ag not in ("", "N/A", "NA"):
            ages_raw.append(float(ag))
            age_na.append(0.0)
        else:
            ages_raw.append(float("nan"))
            age_na.append(1.0)
        sex_male.append(1.0 if by_key["Sex"][i].lower().startswith("m") else 0.0)
        proximal.append(1.0 if by_key["tumor.location"][i] == "proximal" else 0.0)
        ch = by_key["chemotherapy.adjuvant"][i]
        chemo_y.append(1.0 if ch == "Y" else 0.0)
        chemo_na.append(1.0 if ch not in ("Y", "N") else 0.0)
        for key_name, m_list, na_list in [
            ("kras.mutation", kras_m, kras_na),
            ("braf.mutation", braf_m, braf_na),
            ("tp53.mutation", tp53_m, tp53_na),
        ]:
            mv = by_key[key_name][i]
            m_list.append(1.0 if mv == "M" else 0.0)
            na_list.append(1.0 if mv not in ("M", "WT") else 0.0)

    ages_arr = np.array(ages_raw, dtype=np.float64)
    med_age = float(np.nanmedian(ages_arr))
    ages_arr = np.where(np.isfinite(ages_arr), ages_arr, med_age)
    age_z = zscore_vec(ages_arr)

    covs_full = np.column_stack([
        stages, age_z, age_na, sex_male, proximal, chemo_y, chemo_na,
        kras_m, kras_na, braf_m, braf_na, tp53_m, tp53_na,
    ]).astype(np.float64)
    cov_names = [
        "Stage", "Age_z", "Age_NA", "Sex_Male", "Proximal", "AdjChemo_Y", "AdjChemo_NA",
        "KRAS_mut", "KRAS_NA", "BRAF_mut", "BRAF_NA", "TP53_mut", "TP53_NA",
    ]
    genes = sorted(gene_sums.keys())
    X = np.vstack([(gene_sums[g] / gene_cnts[g])[keep_idx] for g in genes])
    cohort: Dict[str, Any] = {
        "name": "GSE39582",
        "genes": genes,
        "gene_to_idx": {g: i for i, g in enumerate(genes)},
        "X": X,
        "primary_times": np.array(times, dtype=np.float64),
        "primary_events": np.array(events, dtype=np.int64),
        "os_times": np.array(os_times, dtype=np.float64),
        "os_events": np.array(os_events, dtype=np.int64),
        "stages": np.array(stages, dtype=np.float64),
        "covs_full": covs_full,
        "covs_full_names": cov_names,
        "has_core_mut": (np.array(kras_na) == 0.0) & (np.array(braf_na) == 0.0),
    }
    _attach_panel_covs(cohort)
    return cohort


def load_tcga_coadread_mss_full(cbio_dir: str) -> Dict[str, Any]:
    sdir = os.path.join(cbio_dir, "coadread_tcga_pan_can_atlas_2018")
    prows = read_cbio_tsv(os.path.join(sdir, "data_clinical_patient.txt"))
    srows = read_cbio_tsv(os.path.join(sdir, "data_clinical_sample.txt"))
    pat_map = {r["PATIENT_ID"]: r for r in prows}
    smp_map = {r["SAMPLE_ID"]: r for r in srows}
    s2p = {r["SAMPLE_ID"]: r["PATIENT_ID"] for r in srows}
    maf_pts, muts = parse_maf_drivers(os.path.join(sdir, "data_mutations.txt"), s2p, ["KRAS", "BRAF", "TP53"])

    rpath = os.path.join(sdir, "data_mrna_seq_v2_rsem.txt")
    with open(rpath, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        sids = hdr[2:]
        keep_cols: List[int] = []
        times: List[float] = []
        events: List[int] = []
        os_times: List[float] = []
        os_events: List[int] = []
        stages: List[float] = []
        ages_raw: List[float] = []
        age_na: List[float] = []
        sex_male: List[float] = []
        is_rectal: List[float] = []
        kras_m: List[float] = []
        braf_m: List[float] = []
        tp53_m: List[float] = []
        maf_na: List[float] = []

        for ci, sid in enumerate(sids):
            sr = smp_map.get(sid, {})
            pid = sr.get("PATIENT_ID", sid[:12])
            pr = pat_map.get(pid, {})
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
            if is_msi is not False:
                continue
            st = parse_roman_stage(pr.get("AJCC_PATHOLOGIC_TUMOR_STAGE", ""))
            if st not in (1, 2, 3, 4):
                continue
            pfs_s = pr.get("PFS_STATUS", "")
            pfs_t = pr.get("PFS_MONTHS", "")
            if pfs_s not in ("0:CENSORED", "1:PROGRESSION") or pfs_t in ("", "NA"):
                continue
            tval = float(pfs_t)
            ev = 1 if pfs_s.startswith("1:") else 0
            if tval <= 0.0 and ev == 0:
                continue
            keep_cols.append(ci)
            times.append(max(tval, 0.01))
            events.append(ev)
            stages.append(float(st))

            os_s = pr.get("OS_STATUS", "")
            os_t = pr.get("OS_MONTHS", "")
            if os_s in ("0:LIVING", "1:DECEASED") and os_t not in ("", "NA") and (float(os_t) > 0 or os_s.startswith("1:")):
                os_times.append(max(float(os_t), 0.01))
                os_events.append(1 if os_s.startswith("1:") else 0)
            else:
                os_times.append(-1.0)
                os_events.append(-1)

            ag = pr.get("AGE", "")
            if ag not in ("", "NA"):
                ages_raw.append(float(ag))
                age_na.append(0.0)
            else:
                ages_raw.append(float("nan"))
                age_na.append(1.0)
            sex_male.append(1.0 if pr.get("SEX", "").lower().startswith("m") else 0.0)
            is_rectal.append(1.0 if pr.get("CANCER_TYPE_ACRONYM", "") == "READ" else 0.0)
            kras_m.append(1.0 if pid in muts["KRAS"] else 0.0)
            braf_m.append(1.0 if pid in muts["BRAF"] else 0.0)
            tp53_m.append(1.0 if pid in muts["TP53"] else 0.0)
            maf_na.append(0.0 if pid in maf_pts else 1.0)

        gene_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = line.rstrip("\r\n").split("\t")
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

    ages_arr = np.array(ages_raw, dtype=np.float64)
    ages_arr = np.where(np.isfinite(ages_arr), ages_arr, float(np.nanmedian(ages_arr)))
    covs_full = np.column_stack([
        stages, zscore_vec(ages_arr), age_na, sex_male, is_rectal, kras_m, braf_m, tp53_m, maf_na,
    ]).astype(np.float64)
    cov_names = ["Stage", "Age_z", "Age_NA", "Sex_Male", "Is_Rectal", "KRAS_mut", "BRAF_mut", "TP53_mut", "MAF_NA"]

    genes = sorted(gene_map.keys())
    X = np.vstack([gene_map[g] for g in genes])
    cohort: Dict[str, Any] = {
        "name": "TCGA_COADREAD",
        "genes": genes,
        "gene_to_idx": {g: i for i, g in enumerate(genes)},
        "X": X,
        "primary_times": np.array(times, dtype=np.float64),
        "primary_events": np.array(events, dtype=np.int64),
        "os_times": np.array(os_times, dtype=np.float64),
        "os_events": np.array(os_events, dtype=np.int64),
        "stages": np.array(stages, dtype=np.float64),
        "covs_full": covs_full,
        "covs_full_names": cov_names,
        "has_core_mut": np.array(maf_na) == 0.0,
    }
    _attach_panel_covs(cohort)
    return cohort


def load_silu_nonmsi_full(cbio_dir: str) -> Dict[str, Any]:
    sdir = os.path.join(cbio_dir, "coad_silu_2022")
    prows = read_cbio_tsv(os.path.join(sdir, "data_clinical_patient.txt"))
    srows = read_cbio_tsv(os.path.join(sdir, "data_clinical_sample.txt"))
    pat_map = {r["PATIENT_ID"]: r for r in prows}
    smp_by_sid = {r["SAMPLE_ID"]: r for r in srows}
    s2p = {r["SAMPLE_ID"]: r["PATIENT_ID"] for r in srows}
    maf_pts, muts = parse_maf_drivers(os.path.join(sdir, "data_mutations.txt"), s2p, ["KRAS", "BRAF", "TP53"])

    prox_tokens = ("ceceum", "cecum", "ascendens", "hepatica", "transversum")
    rpath = os.path.join(sdir, "data_mrna_seq_expression.txt")
    with open(rpath, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        val_start = 2 if (len(hdr) > 1 and "entrez" in hdr[1].lower()) else 1
        sids = hdr[val_start:]

        keep_cols: List[int] = []
        times: List[float] = []
        events: List[int] = []
        os_times: List[float] = []
        os_events: List[int] = []
        stages: List[float] = []
        ages_raw: List[float] = []
        sex_male: List[float] = []
        proximal: List[float] = []
        adj_chemo: List[float] = []
        kras_m: List[float] = []
        braf_m: List[float] = []
        tp53_m: List[float] = []
        maf_na: List[float] = []

        for ci, sid in enumerate(sids):
            sr = smp_by_sid.get(sid, {})
            pid = sr.get("PATIENT_ID", sid)
            pr = pat_map.get(pid, {})
            cms = pr.get("CMS", "")
            tmb_raw = sr.get("TMB_NONSYNONYMOUS", "NA")
            is_hyper = False
            if tmb_raw not in ("", "NA"):
                try:
                    is_hyper = float(tmb_raw) >= 10.0
                except ValueError:
                    pass
            if cms == "CMS1" or is_hyper:
                continue
            st_s = pr.get("AJCC_PATH_STAGE", "")
            if st_s not in ("1", "2", "3", "4"):
                continue
            pfs_s = pr.get("PFS_STATUS", "")
            pfs_t = pr.get("PFS_MONTHS", "")
            if pfs_s not in ("0:DiseaseFree", "1:Recurred") or pfs_t in ("", "NA"):
                continue
            tval = float(pfs_t)
            ev = 1 if pfs_s.startswith("1:") else 0
            if tval <= 0.0 and ev == 0:
                continue
            keep_cols.append(ci)
            times.append(max(tval, 0.01))
            events.append(ev)
            stages.append(float(st_s))

            os_s = pr.get("OS_STATUS", "")
            os_t = pr.get("OS_MONTHS", "")
            if os_s in ("0:LIVING", "1:DECEASED") and os_t not in ("", "NA") and (float(os_t) > 0 or os_s.startswith("1:")):
                os_times.append(max(float(os_t), 0.01))
                os_events.append(1 if os_s.startswith("1:") else 0)
            else:
                os_times.append(-1.0)
                os_events.append(-1)

            ages_raw.append(float(pr.get("AGE_AT_DX", "nan")))
            sex_male.append(1.0 if pr.get("SEX", "").lower().startswith("m") else 0.0)
            loc = pr.get("TUMOR_ANATOMIC_LOCATION", "").lower()
            proximal.append(1.0 if any(tok in loc for tok in prox_tokens) else 0.0)
            atx = pr.get("ADJUVANT_TREATMENT", "").strip().lower()
            adj_chemo.append(0.0 if atx in ("", "no", "na", "none") else 1.0)
            kras_m.append(1.0 if pid in muts["KRAS"] else 0.0)
            braf_m.append(1.0 if pid in muts["BRAF"] else 0.0)
            tp53_m.append(1.0 if pid in muts["TP53"] else 0.0)
            maf_na.append(0.0 if pid in maf_pts else 1.0)

        gene_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) < len(hdr):
                continue
            sym = parts[0].strip()
            if not sym or sym in gene_map:
                continue
            raw_cells = parts[val_start:]
            vals = np.array([float(raw_cells[ci]) for ci in keep_cols], dtype=np.float64)
            if not np.all(np.isfinite(vals)):
                continue
            gene_map[sym] = vals

    ages_arr = np.array(ages_raw, dtype=np.float64)
    ages_arr = np.where(np.isfinite(ages_arr), ages_arr, float(np.nanmedian(ages_arr)))
    covs_full = np.column_stack([
        stages, zscore_vec(ages_arr), sex_male, proximal, adj_chemo, kras_m, braf_m, tp53_m, maf_na,
    ]).astype(np.float64)
    cov_names = ["Stage", "Age_z", "Sex_Male", "Proximal", "AdjChemo_Y", "KRAS_mut", "BRAF_mut", "TP53_mut", "MAF_NA"]

    genes = sorted(gene_map.keys())
    X = np.vstack([gene_map[g] for g in genes])
    cohort: Dict[str, Any] = {
        "name": "SIDRA_LUMC_ACICAM",
        "genes": genes,
        "gene_to_idx": {g: i for i, g in enumerate(genes)},
        "X": X,
        "primary_times": np.array(times, dtype=np.float64),
        "primary_events": np.array(events, dtype=np.int64),
        "os_times": np.array(os_times, dtype=np.float64),
        "os_events": np.array(os_events, dtype=np.int64),
        "stages": np.array(stages, dtype=np.float64),
        "covs_full": covs_full,
        "covs_full_names": cov_names,
        "has_core_mut": np.array(maf_na) == 0.0,
    }
    _attach_panel_covs(cohort)
    return cohort


def load_tcga_pancancer_cohort(pancan_dir: str, study_id: str, name: str) -> Dict[str, Any]:
    sdir = os.path.join(pancan_dir, study_id)
    prows = read_cbio_tsv(os.path.join(sdir, "data_clinical_patient.txt"))
    srows = read_cbio_tsv(os.path.join(sdir, "data_clinical_sample.txt"))
    pat_map = {r["PATIENT_ID"]: r for r in prows}
    smp_map = {r["SAMPLE_ID"]: r for r in srows}
    s2p = {r["SAMPLE_ID"]: r["PATIENT_ID"] for r in srows}

    if name == "TCGA_LUAD":
        drv_list = ["KRAS", "EGFR", "TP53"]
    elif name == "TCGA_BRCA":
        drv_list = ["TP53"]
    else:
        drv_list = ["BRAF", "TP53"]
    maf_pts, muts = parse_maf_drivers(os.path.join(sdir, "data_mutations.txt"), s2p, drv_list)

    rpath = os.path.join(sdir, "data_mrna_seq_v2_rsem.txt")
    with open(rpath, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        sids = hdr[2:]

        # Deduplicate patients (preferring -01 primary over -06 metastatic)
        best_col_for_pat: Dict[str, Tuple[int, int]] = {}
        for ci, sid in enumerate(sids):
            pid = smp_map.get(sid, {}).get("PATIENT_ID", sid[:12])
            prio = 0 if sid.endswith("-01") else 1
            if pid not in best_col_for_pat or prio < best_col_for_pat[pid][0]:
                best_col_for_pat[pid] = (prio, ci)
        dedup_cols = sorted(ci for _, ci in best_col_for_pat.values())

        keep_cols: List[int] = []
        os_times: List[float] = []
        os_events: List[int] = []
        pfs_times: List[float] = []
        pfs_events: List[int] = []
        stages: List[float] = []
        ages_raw: List[float] = []
        age_na: List[float] = []
        sex_male: List[float] = []
        subtypes: List[str] = []
        drv_cols: Dict[str, List[float]] = {g: [] for g in drv_list}
        maf_na: List[float] = []

        for ci in dedup_cols:
            sid = sids[ci]
            pid = smp_map.get(sid, {}).get("PATIENT_ID", sid[:12])
            pr = pat_map.get(pid, {})
            st = parse_roman_stage(pr.get("AJCC_PATHOLOGIC_TUMOR_STAGE", ""))
            if st not in (1, 2, 3, 4):
                continue
            os_s = pr.get("OS_STATUS", "")
            os_t = pr.get("OS_MONTHS", "")
            if os_s not in ("0:LIVING", "1:DECEASED") or os_t in ("", "NA"):
                continue
            t_os = float(os_t)
            e_os = 1 if os_s.startswith("1:") else 0
            if t_os <= 0.0 and e_os == 0:
                continue

            keep_cols.append(ci)
            os_times.append(max(t_os, 0.01))
            os_events.append(e_os)
            stages.append(float(st))

            pfs_s = pr.get("PFS_STATUS", "")
            pfs_t = pr.get("PFS_MONTHS", "")
            if pfs_s in ("0:CENSORED", "1:PROGRESSION") and pfs_t not in ("", "NA") and (float(pfs_t) > 0 or pfs_s.startswith("1:")):
                pfs_times.append(max(float(pfs_t), 0.01))
                pfs_events.append(1 if pfs_s.startswith("1:") else 0)
            else:
                pfs_times.append(-1.0)
                pfs_events.append(-1)

            ag = pr.get("AGE", "")
            if ag not in ("", "NA"):
                ages_raw.append(float(ag))
                age_na.append(0.0)
            else:
                ages_raw.append(float("nan"))
                age_na.append(1.0)
            sex_male.append(1.0 if pr.get("SEX", "").lower().startswith("m") else 0.0)
            subtypes.append(pr.get("SUBTYPE", "").strip())
            for g in drv_list:
                drv_cols[g].append(1.0 if pid in muts[g] else 0.0)
            maf_na.append(0.0 if pid in maf_pts else 1.0)

        gene_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = line.rstrip("\r\n").split("\t")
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

    ages_arr = np.array(ages_raw, dtype=np.float64)
    ages_arr = np.where(np.isfinite(ages_arr), ages_arr, float(np.nanmedian(ages_arr)))
    age_z = zscore_vec(ages_arr)

    cov_list: List[np.ndarray] = [np.array(stages), age_z, np.array(age_na)]
    cov_names: List[str] = ["Stage", "Age_z", "Age_NA"]
    if name == "TCGA_BRCA":
        for sub_lbl in ("BRCA_Basal", "BRCA_Her2", "BRCA_LumB", "BRCA_Normal"):
            cov_list.append(np.array([1.0 if s == sub_lbl else 0.0 for s in subtypes]))
            cov_names.append(sub_lbl)
        cov_list.append(np.array([1.0 if s not in ("BRCA_LumA", "BRCA_Basal", "BRCA_Her2", "BRCA_LumB", "BRCA_Normal") else 0.0 for s in subtypes]))
        cov_names.append("PAM50_NA")
    else:
        cov_list.append(np.array(sex_male))
        cov_names.append("Sex_Male")
    for g in drv_list:
        cov_list.append(np.array(drv_cols[g]))
        cov_names.append(f"{g}_mut")
    cov_list.append(np.array(maf_na))
    cov_names.append("MAF_NA")

    covs_full = np.column_stack(cov_list).astype(np.float64)
    genes = sorted(gene_map.keys())
    X = np.vstack([gene_map[g] for g in genes])
    cohort: Dict[str, Any] = {
        "name": name,
        "genes": genes,
        "gene_to_idx": {g: i for i, g in enumerate(genes)},
        "X": X,
        "primary_times": np.array(os_times, dtype=np.float64),
        "primary_events": np.array(os_events, dtype=np.int64),
        "pfs_times": np.array(pfs_times, dtype=np.float64),
        "pfs_events": np.array(pfs_events, dtype=np.int64),
        "stages": np.array(stages, dtype=np.float64),
        "subtypes": subtypes,
        "covs_full": covs_full,
        "covs_full_names": cov_names,
    }
    _attach_panel_covs(cohort)
    return cohort


# ---------------- Verdict Functions ---------------- #


def verdict_crc_pooled_prot(res: Dict[str, Any]) -> str:
    m = res["meta"]
    all_lt1 = all(d["hr"] < 1.0 for d in res["per_cohort"].values())
    if m["hr_fe"] <= 0.90 and m["hr_re"] <= 0.92 and res["pooled_p_perm"] < 0.05 and res["pooled_p_panel"] < 0.05 and all_lt1:
        return "CONFIRMED"
    if m["hr_fe"] >= 1.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def verdict_crc_pooled_adv(res: Dict[str, Any]) -> str:
    m = res["meta"]
    all_gt1 = all(d["hr"] > 1.0 for d in res["per_cohort"].values())
    if m["hr_fe"] >= 1.10 and m["hr_re"] >= 1.08 and res["pooled_p_perm"] < 0.05 and res["pooled_p_panel"] < 0.05 and all_gt1:
        return "CONFIRMED"
    if m["hr_fe"] <= 1.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def verdict_pancan_prot(res: Dict[str, Any]) -> str:
    m = res["meta"]
    n_pass = sum(
        1 for d in res["per_cohort"].values()
        if d["hr"] <= 0.90 and d["p_perm"] < 0.05 and d["p_panel"] < 0.05
    )
    all_lt1 = all(d["hr"] < 1.0 for d in res["per_cohort"].values())
    if m["hr_fe"] <= 0.90 and res["pooled_p_perm"] < 0.05 and res["pooled_p_panel"] < 0.05 and n_pass >= 2 and all_lt1:
        return "CONFIRMED"
    if m["hr_fe"] >= 1.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def verdict_pancan_adv(res: Dict[str, Any]) -> str:
    m = res["meta"]
    n_pass = sum(
        1 for d in res["per_cohort"].values()
        if d["hr"] >= 1.10 and d["p_perm"] < 0.05 and d["p_panel"] < 0.05
    )
    if m["hr_fe"] >= 1.10 and res["pooled_p_perm"] < 0.05 and res["pooled_p_panel"] < 0.05 and n_pass >= 2:
        return "CONFIRMED"
    if m["hr_fe"] <= 1.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def subset_cohort(c: Dict[str, Any], mask: np.ndarray, new_name: str | None = None) -> Dict[str, Any]:
    out = dict(c)
    if new_name:
        out["name"] = new_name
    out["X"] = c["X"][:, mask]
    for k in ("primary_times", "primary_events", "stages", "covs_full", "covs_full_plus_stroma", "covs_full_plus_cyt8", "covs_stage_only", "covs_stage_plus_stroma"):
        if k in c:
            out[k] = c[k][mask]
    for k in ("os_times", "os_events", "pfs_times", "pfs_events"):
        if k in c:
            out[k] = c[k][mask]
    return out


# ---------------- Main Pipeline ---------------- #


def run_analysis(geo_dir: str, crc_dir: str, pancan_dir: str, out_json: str) -> Dict[str, Any]:
    t0 = time.time()
    rng = np.random.default_rng(SEED)

    pin_files = {
        "GPL570.annot.gz": os.path.join(geo_dir, "GPL570.annot.gz"),
        "GSE39582_series_matrix.txt.gz": os.path.join(geo_dir, "GSE39582_series_matrix.txt.gz"),
        "coadread_tcga_pan_can_atlas_2018.tar.gz": os.path.join(crc_dir, "coadread_tcga_pan_can_atlas_2018.tar.gz"),
        "coad_silu_2022.tar.gz": os.path.join(crc_dir, "coad_silu_2022.tar.gz"),
        "luad_tcga_pan_can_atlas_2018.tar.gz": os.path.join(pancan_dir, "luad_tcga_pan_can_atlas_2018.tar.gz"),
        "brca_tcga_pan_can_atlas_2018.tar.gz": os.path.join(pancan_dir, "brca_tcga_pan_can_atlas_2018.tar.gz"),
        "skcm_tcga_pan_can_atlas_2018.tar.gz": os.path.join(pancan_dir, "skcm_tcga_pan_can_atlas_2018.tar.gz"),
    }
    hashes = {k: sha256_file(p) for k, p in pin_files.items() if os.path.exists(p)}

    print("[1/4] Loading Part A pMMR/MSS CRC cohorts with full clinical & mutation covariates...", flush=True)
    probe_map = parse_gpl570(os.path.join(geo_dir, "GPL570.annot.gz"))
    c_gse = load_gse39582_pmmr_full(geo_dir, probe_map)
    c_tcga = load_tcga_coadread_mss_full(crc_dir)
    c_silu = load_silu_nonmsi_full(crc_dir)
    crc_cohorts = [c_gse, c_tcga, c_silu]
    common_crc = sorted(set(c_gse["genes"]) & set(c_tcga["genes"]) & set(c_silu["genes"]))
    print(
        f"      CRC loaded: GSE39582={len(c_gse['stages'])}, TCGA={len(c_tcga['stages'])}, "
        f"Sidra={len(c_silu['stages'])}; common genes={len(common_crc)}",
        flush=True,
    )

    print("[2/4] Loading Part B Pan-Cancer cohorts (LUAD, BRCA, SKCM)...", flush=True)
    c_luad = load_tcga_pancancer_cohort(pancan_dir, "luad_tcga_pan_can_atlas_2018", "TCGA_LUAD")
    c_brca = load_tcga_pancancer_cohort(pancan_dir, "brca_tcga_pan_can_atlas_2018", "TCGA_BRCA")
    c_skcm = load_tcga_pancancer_cohort(pancan_dir, "skcm_tcga_pan_can_atlas_2018", "TCGA_SKCM")
    pancan_cohorts = [c_luad, c_brca, c_skcm]
    common_pancan = sorted(set(c_luad["genes"]) & set(c_brca["genes"]) & set(c_skcm["genes"]))
    print(
        f"      Pan-Cancer loaded: LUAD={len(c_luad['stages'])}, BRCA={len(c_brca['stages'])}, "
        f"SKCM={len(c_skcm['stages'])}; common genes={len(common_pancan)}",
        flush=True,
    )

    print("[3/4] Running Part A pooled pMMR/MSS CRC meta-analyses (C1, C2a, C2b + sensitivities)...", flush=True)
    c1_res = evaluate_pooled_panel(crc_cohorts, common_crc, CYT_8, "protective", "primary", "covs_full_plus_stroma", rng)
    c1_verdict = verdict_crc_pooled_prot(c1_res)
    c1_stage_only = evaluate_pooled_panel(crc_cohorts, common_crc, CYT_8, "protective", "primary", "covs_stage_only", rng)
    c1_stage_stroma = evaluate_pooled_panel(crc_cohorts, common_crc, CYT_8, "protective", "primary", "covs_stage_plus_stroma", rng)
    c1_os = evaluate_pooled_panel(crc_cohorts, common_crc, CYT_8, "protective", "os", "covs_full_plus_stroma", rng)
    crc_mut_cc = [subset_cohort(c, c["has_core_mut"]) for c in crc_cohorts]
    c1_mut_complete = evaluate_pooled_panel(crc_mut_cc, common_crc, CYT_8, "protective", "primary", "covs_full_plus_stroma", rng)

    c2a_res = evaluate_pooled_panel(crc_cohorts, common_crc, LICENSE_4, "protective", "primary", "covs_full_plus_stroma", rng)
    c2a_verdict = verdict_crc_pooled_prot(c2a_res)
    c2a_os = evaluate_pooled_panel(crc_cohorts, common_crc, LICENSE_4, "protective", "os", "covs_full_plus_stroma", rng)

    c2b_res = evaluate_pooled_panel(crc_cohorts, common_crc, STROMA_6, "adverse", "primary", "covs_full_plus_cyt8", rng)
    c2b_verdict = verdict_crc_pooled_adv(c2b_res)
    c2b_os = evaluate_pooled_panel(crc_cohorts, common_crc, STROMA_6, "adverse", "os", "covs_full_plus_cyt8", rng)

    print("[4/4] Running Part B Pan-Cancer survival analyses (C3a, C3b, C4 + PFS + BRCA PAM50)...", flush=True)
    c3a_res = evaluate_pooled_panel(pancan_cohorts, common_pancan, CYT_8, "protective", "primary", "covs_full_plus_stroma", rng)
    c3a_verdict = verdict_pancan_prot(c3a_res)
    c3a_pfs = evaluate_pooled_panel(pancan_cohorts, common_pancan, CYT_8, "protective", "pfs", "covs_full_plus_stroma", rng)

    c3b_res = evaluate_pooled_panel(pancan_cohorts, common_pancan, LICENSE_4, "protective", "primary", "covs_full_plus_stroma", rng)
    c3b_verdict = verdict_pancan_prot(c3b_res)
    c3b_pfs = evaluate_pooled_panel(pancan_cohorts, common_pancan, LICENSE_4, "protective", "pfs", "covs_full_plus_stroma", rng)

    c4_res = evaluate_pooled_panel(pancan_cohorts, common_pancan, STROMA_6, "adverse", "primary", "covs_full_plus_cyt8", rng)
    c4_verdict = verdict_pancan_adv(c4_res)
    c4_pfs = evaluate_pooled_panel(pancan_cohorts, common_pancan, STROMA_6, "adverse", "pfs", "covs_full_plus_cyt8", rng)

    # Descriptive BRCA PAM50 subtype breakdown for CYT_8 and LICENSE_4 OS
    brca_sub_desc: Dict[str, Any] = {}
    subs_arr = np.array(c_brca["subtypes"])
    for sub_lbl in ("BRCA_Basal", "BRCA_Her2", "BRCA_LumA", "BRCA_LumB"):
        m = subs_arr == sub_lbl
        if int(np.sum(m)) >= 50 and int(np.sum(c_brca["primary_events"][m])) >= 10:
            sub_c = subset_cohort(c_brca, m, f"TCGA_BRCA_{sub_lbl}")
            brca_sub_desc[sub_lbl] = {
                "CYT_8_OS": evaluate_pooled_panel([sub_c], common_pancan, CYT_8, "protective", "primary", "covs_stage_plus_stroma", rng)["per_cohort"][f"TCGA_BRCA_{sub_lbl}"],
                "LICENSE_4_OS": evaluate_pooled_panel([sub_c], common_pancan, LICENSE_4, "protective", "primary", "covs_stage_plus_stroma", rng)["per_cohort"][f"TCGA_BRCA_{sub_lbl}"],
            }

    # Grand 4-cancer (CRC + LUAD + BRCA + SKCM) descriptive OS summary for CYT_8 & LICENSE_4
    grand_cyt8_os_betas = [c1_os["per_cohort"][k]["beta"] for k in c1_os["per_cohort"]] + [c3a_res["per_cohort"][k]["beta"] for k in c3a_res["per_cohort"]]
    grand_cyt8_os_ses = [c1_os["per_cohort"][k]["se"] for k in c1_os["per_cohort"]] + [c3a_res["per_cohort"][k]["se"] for k in c3a_res["per_cohort"]]
    grand_lic4_os_betas = [c2a_os["per_cohort"][k]["beta"] for k in c2a_os["per_cohort"]] + [c3b_res["per_cohort"][k]["beta"] for k in c3b_res["per_cohort"]]
    grand_lic4_os_ses = [c2a_os["per_cohort"][k]["se"] for k in c2a_os["per_cohort"]] + [c3b_res["per_cohort"][k]["se"] for k in c3b_res["per_cohort"]]

    elapsed = time.time() - t0
    result = {
        "schema": "loop10_clinical_pooled_crc_pancancer_v1",
        "date": "2026-12-16",
        "seed": SEED,
        "B_perm": B_PERM,
        "B_panel": B_PANEL,
        "elapsed_seconds": round(elapsed, 2),
        "input_sha256": hashes,
        "common_crc_genes": len(common_crc),
        "common_pancan_genes": len(common_pancan),
        "verdicts": {
            "C1_CRC_pooled_CYT8_RFS_PFS": c1_verdict,
            "C2a_CRC_pooled_LICENSE4_RFS_PFS": c2a_verdict,
            "C2b_CRC_pooled_STROMA6_RFS_PFS": c2b_verdict,
            "C3a_PanCan_CYT8_OS": c3a_verdict,
            "C3b_PanCan_LICENSE4_OS": c3b_verdict,
            "C4_PanCan_STROMA6_OS": c4_verdict,
        },
        "C1": {
            "verdict": c1_verdict,
            "primary_full_clinical_mut_stroma": c1_res,
            "sensitivity_stage_only": c1_stage_only,
            "sensitivity_stage_plus_stroma": c1_stage_stroma,
            "sensitivity_complete_case_mutations": c1_mut_complete,
            "descriptive_pooled_OS": c1_os,
        },
        "C2a": {
            "verdict": c2a_verdict,
            "primary_full_clinical_mut_stroma": c2a_res,
            "descriptive_pooled_OS": c2a_os,
        },
        "C2b": {
            "verdict": c2b_verdict,
            "primary_full_clinical_mut_cyt8": c2b_res,
            "descriptive_pooled_OS": c2b_os,
        },
        "C3a": {
            "verdict": c3a_verdict,
            "primary_OS_full_clinical_mut_stroma": c3a_res,
            "descriptive_PFS": c3a_pfs,
        },
        "C3b": {
            "verdict": c3b_verdict,
            "primary_OS_full_clinical_mut_stroma": c3b_res,
            "descriptive_PFS": c3b_pfs,
        },
        "C4": {
            "verdict": c4_verdict,
            "primary_OS_full_clinical_mut_cyt8": c4_res,
            "descriptive_PFS": c4_pfs,
        },
        "descriptive_BRCA_PAM50": brca_sub_desc,
        "descriptive_6cohort_4cancer_OS_meta": {
            "CYT_8": meta_analyze_log_hr(grand_cyt8_os_betas, grand_cyt8_os_ses),
            "LICENSE_4": meta_analyze_log_hr(grand_lic4_os_betas, grand_lic4_os_ses),
        },
    }

    os.makedirs(os.path.dirname(os.path.abspath(out_json)), exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print(f"Saved result JSON to {out_json} in {elapsed:.2f}s", flush=True)
    return result


# ---------------- Selftest ---------------- #


def run_selftest() -> None:
    passed = 0

    def chk(cond: bool, msg: str) -> None:
        nonlocal passed
        if not cond:
            raise AssertionError(f"SELFTEST FAILED: {msg}")
        passed += 1

    # 1. Roman stage parser
    chk(parse_roman_stage("STAGE IA") == 1, "stage IA")
    chk(parse_roman_stage("STAGE IIC") == 2, "stage IIC")
    chk(parse_roman_stage("STAGE IIIB") == 3, "stage IIIB")
    chk(parse_roman_stage("STAGE IVA") == 4, "stage IVA")
    chk(parse_roman_stage("[Not Available]") == 0, "stage NA")

    # 2. Inverse-variance FE & DL random-effects meta-analysis
    m_hom = meta_analyze_log_hr([-0.2, -0.2, -0.2], [0.1, 0.1, 0.1])
    chk(abs(m_hom["beta_fe"] - (-0.2)) < 1e-9 and abs(m_hom["se_fe"] - 0.1 / math.sqrt(3)) < 1e-9, "meta FE homogeneous")
    chk(abs(m_hom["I2_pct"]) < 1e-9 and abs(m_hom["tau2"]) < 1e-9, "meta I2=0 homogeneous")
    m_het = meta_analyze_log_hr([-0.5, 0.0, 0.5], [0.1, 0.1, 0.1])
    chk(m_het["I2_pct"] > 80.0 and m_het["se_re"] > m_het["se_fe"], "meta DL heterogeneous")

    # 3. Synthetic multi-cohort Cox PH + pooled dual-null recovery
    rng = np.random.default_rng(123)
    genes = [f"BG_{i}" for i in range(280)] + ALL_TARGETS
    g2i = {g: i for i, g in enumerate(genes)}

    def make_synth_cohort(name: str, n: int, beta_cyt: float, beta_str: float) -> Dict[str, Any]:
        X = rng.normal(5.0, 1.0, size=(len(genes), n))
        sig_cyt = rng.normal(0.0, 1.0, size=n)
        sig_str = rng.normal(0.0, 1.0, size=n)
        for g in CYT_8:
            X[g2i[g], :] = 5.0 + 1.5 * sig_cyt + rng.normal(0.0, 0.3, size=n)
        for g in STROMA_6:
            X[g2i[g], :] = 5.0 + 1.5 * sig_str + rng.normal(0.0, 0.3, size=n)
        stages = rng.integers(1, 5, size=n).astype(np.float64)
        age_z = rng.normal(0.0, 1.0, size=n)
        kras = rng.binomial(1, 0.35, size=n).astype(np.float64)
        lin = 0.5 * stages + 0.2 * age_z + 0.1 * kras + beta_cyt * sig_cyt + beta_str * sig_str
        times = rng.exponential(scale=np.exp(-lin) * 20.0)
        cens = rng.exponential(scale=30.0, size=n)
        obs_t = np.minimum(times, cens) + 0.01
        obs_e = (times <= cens).astype(np.int64)
        c = {
            "name": name,
            "genes": genes,
            "gene_to_idx": g2i,
            "X": X,
            "primary_times": obs_t,
            "primary_events": obs_e,
            "stages": stages,
            "covs_full": np.column_stack([stages, age_z, kras]),
            "covs_full_names": ["Stage", "Age_z", "KRAS_mut"],
        }
        _attach_panel_covs(c)
        return c

    cohs_pos = [make_synth_cohort(f"C{k}", 250, beta_cyt=-0.45, beta_str=0.40) for k in range(3)]
    res_cyt = evaluate_pooled_panel(cohs_pos, genes, CYT_8, "protective", "primary", "covs_full_plus_stroma", rng, b_perm=150, b_panel=150)
    chk(verdict_crc_pooled_prot(res_cyt) == "CONFIRMED", "synthetic C1 CONFIRMED")
    chk(verdict_pancan_prot(res_cyt) == "CONFIRMED", "synthetic C3a CONFIRMED")

    res_str = evaluate_pooled_panel(cohs_pos, genes, STROMA_6, "adverse", "primary", "covs_full_plus_cyt8", rng, b_perm=150, b_panel=150)
    chk(verdict_crc_pooled_adv(res_str) == "CONFIRMED", "synthetic C2b CONFIRMED")
    chk(verdict_pancan_adv(res_str) == "CONFIRMED", "synthetic C4 CONFIRMED")

    res_null = evaluate_pooled_panel(cohs_pos, genes, LICENSE_4, "protective", "primary", "covs_full_plus_stroma", rng, b_perm=150, b_panel=150)
    chk(verdict_crc_pooled_prot(res_null) in ("NOT CONFIRMED", "REFUTED"), "synthetic null LICENSE_4 not confirmed")

    # 4. Verdict edge cases (REFUTED vs NOT CONFIRMED)
    fake_ref_p = {"meta": {"hr_fe": 1.05, "hr_re": 1.05}, "pooled_p_perm": 0.8, "pooled_p_panel": 0.8, "per_cohort": {"A": {"hr": 1.05, "p_perm": 0.8, "p_panel": 0.8}}}
    chk(verdict_crc_pooled_prot(fake_ref_p) == "REFUTED", "C1 REFUTED")
    chk(verdict_pancan_prot(fake_ref_p) == "REFUTED", "C3 REFUTED")
    fake_ref_a = {"meta": {"hr_fe": 0.92, "hr_re": 0.92}, "pooled_p_perm": 0.9, "pooled_p_panel": 0.9, "per_cohort": {"A": {"hr": 0.92, "p_perm": 0.9, "p_panel": 0.9}}}
    chk(verdict_crc_pooled_adv(fake_ref_a) == "REFUTED", "C2b REFUTED")
    chk(verdict_pancan_adv(fake_ref_a) == "REFUTED", "C4 REFUTED")

    # 5. Constant column handling
    X_c = np.column_stack([np.ones(10), np.arange(10, dtype=float)])
    X_clean, n_clean = drop_constant_cols(X_c, ["const", "var"])
    chk(X_clean.shape == (10, 1) and n_clean == ["var"], "drop constant column")

    print(f"SELFTEST PASS ({passed}/{passed} checks)")


def main() -> None:
    ap = argparse.ArgumentParser(description="Loop 10 Pooled Clinical/Mutation CRC & Pan-Cancer Survival Audit")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--geo-dir", type=str, default="")
    ap.add_argument("--crc-dir", type=str, default="")
    ap.add_argument("--pancan-dir", type=str, default="")
    ap.add_argument("--out", type=str, default="")
    args = ap.parse_args()
    if args.selftest:
        run_selftest()
        return
    if not (args.geo_dir and args.crc_dir and args.pancan_dir and args.out):
        ap.error("--geo-dir, --crc-dir, --pancan-dir, and --out are required unless --selftest is specified")
    run_analysis(args.geo_dir, args.crc_dir, args.pancan_dir, args.out)


if __name__ == "__main__":
    main()
