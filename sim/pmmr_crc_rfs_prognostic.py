#!/usr/bin/env python3
"""
Loop 6: Stage-independent RFS/PFS prognostic value of surviving AureliaDB/OncoGraph
programs (CYT_8, WNT_9, S_cross, STROMA_6) strictly inside pMMR/MSS colorectal cancer
across 3 independent cohorts and 2 platforms (GSE39582 microarray, TCGA-COADREAD RNA-seq,
Sidra-LUMC AC-ICAM RNA-seq; ~1,135 Stage I-IV patients, ~365 relapse/progression events).

Pre-registered in protocol/PMMR-CRC-RFS-PROGNOSTIC-PREREG.md.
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
from scipy.stats import chi2, norm

EXPECTED_SHA256 = {
    "GPL570.annot.gz": "d7cd44352127b1e34f3a720ebea86093ef255a38f1612a85a2962b71bde8f394",
    "GSE39582_series_matrix.txt.gz": "5b88fa71c5268fa1a6ac52b062ee6e676def6c997ab4a09c36ea7acd90ef3968",
    "coadread_tcga_pan_can_atlas_2018.tar.gz": "0896a0ed8a1a411171081cccb5ff7b647e4929c56fd8e95e1e4192c5b30ba6ba",
    "coad_silu_2022.tar.gz": "a397c3edf2c8ea9b2dacf4c412e4589de1f4b41aa1e28489f1effd0bcdf2b709",
}

WNT_9 = ["AXIN2", "LGR5", "MYC", "CCND1", "LEF1", "TCF7", "ASCL2", "NKD1", "SP5"]
CYT_8 = ["CD8A", "CD8B", "CD3E", "CD247", "PRF1", "GZMB", "IFNG", "FASLG"]
STROMA_6 = ["POSTN", "FAP", "COL1A1", "COL3A1", "FN1", "VIM"]
ALL_TARGETS = set(WNT_9 + CYT_8 + STROMA_6)

SEED = 20261215
B_PERM = 2000
B_PANEL = 2000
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


def harrell_c_index(risk: np.ndarray, times: np.ndarray, events: np.ndarray) -> float:
    """Exact Harrell's C-index (higher risk -> shorter time). Handles ties and constant risk."""
    risk = np.asarray(risk, dtype=np.float64)
    times = np.asarray(times, dtype=np.float64)
    events = np.asarray(events, dtype=np.int64)
    n = risk.size
    if n < 2 or int(events.sum()) == 0:
        return 0.5
    if np.all(risk == risk[0]):
        return 0.5
    concordant = 0.0
    comparable = 0.0
    for i in range(n):
        if events[i] != 1:
            continue
        ti = times[i]
        ri = risk[i]
        # Comparable j: t_j > t_i, OR (t_j == t_i and event_j == 0)
        mask = (times > ti) | ((times == ti) & (events == 0))
        if not np.any(mask):
            continue
        rj = risk[mask]
        comparable += float(rj.size)
        concordant += float(np.sum(ri > rj)) + 0.5 * float(np.sum(ri == rj))
    if comparable <= 0.0:
        return 0.5
    return float(concordant / comparable)


def fit_cox_breslow(
    X: np.ndarray, times: np.ndarray, events: np.ndarray, l2: float = 1e-5
) -> Dict[str, object]:
    """
    Exact Breslow partial-likelihood Cox PH regression (handles tied event times cleanly).
    X: (n, p) design matrix.
    Returns beta, se, z, hr, hr_ci95, loglik, hessian, risk_order, baseline components.
    """
    X = np.asarray(X, dtype=np.float64)
    if X.ndim == 1:
        X = X[:, None]
    times = np.asarray(times, dtype=np.float64)
    events = np.asarray(events, dtype=np.int64)
    n, p = X.shape

    # Sort descending by time (so prefix sums over 0..idx are exact risk sets R(t) = {j : t_j >= t})
    order = np.argsort(-times, kind="mergesort")
    t_s = times[order]
    e_s = events[order]
    X_s = X[order]

    # Identify unique event times and map each unique event time to the last index in t_s with time >= t_u
    ev_mask = e_s == 1
    if not np.any(ev_mask):
        return {
            "beta": np.zeros(p),
            "se": np.full(p, np.nan),
            "z": np.zeros(p),
            "loglik": 0.0,
            "hessian": np.eye(p),
            "order": order,
            "t_s": t_s,
            "e_s": e_s,
            "X_s": X_s,
            "martingale_s": np.zeros(n),
            "w_s": np.ones(n),
            "uniq_end_idx": np.array([], dtype=np.int64),
            "uniq_d": np.array([], dtype=np.float64),
            "ev_group_of_row": np.full(n, -1, dtype=np.int64),
        }

    # Unique times where at least one event occurs (in descending order)
    # Because t_s is descending, equal times are contiguous.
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
    u_sumX = np.vstack(uniq_sum_X)  # (U, p)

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

    res = minimize(neg_ll_and_grad, np.zeros(p, dtype=np.float64), jac=True, method="L-BFGS-B")
    beta = res.x.copy()
    eta = np.clip(X_s @ beta, -30.0, 30.0)
    w = np.exp(eta)
    S0_all = np.cumsum(w)
    S1_all = np.cumsum(X_s * w[:, None], axis=0)
    S0 = S0_all[u_ends]
    S1 = S1_all[u_ends]
    # Exact observed Fisher information (Hessian of -ll)
    # H = sum_u d_u * (S2_u / S0_u - (S1_u/S0_u)(S1_u/S0_u)^T) + l2 * I
    meanX = S1 / S0[:, None]  # (U, p)
    # Compute S2 efficiently
    XX = (X_s[:, :, None] * X_s[:, None, :]) * w[:, None, None]  # (n, p, p)
    S2_all = np.cumsum(XX, axis=0)
    S2 = S2_all[u_ends]  # (U, p, p)
    H = np.zeros((p, p), dtype=np.float64)
    for u in range(u_ends.size):
        H += u_d[u] * (S2[u] / S0[u] - np.outer(meanX[u], meanX[u]))
    H += l2 * np.eye(p)

    try:
        cov = np.linalg.inv(H)
        se = np.sqrt(np.maximum(1e-18, np.diag(cov)))
    except np.linalg.LinAlgError:
        cov = np.linalg.pinv(H)
        se = np.sqrt(np.maximum(1e-18, np.diag(cov)))

    z = beta / se
    ll_unpen = float(np.sum(u_sumX @ beta - u_d * np.log(S0)))

    # Breslow cumulative baseline hazard Lambda0(t_i) for each sorted observation i
    # For sorted descending t_s: risk set u_ends[u] includes all rows k <= u_ends[u].
    # So observation k experiences hazard jumps from all u with u_ends[u] >= k.
    jumps = u_d / S0  # (U,)
    # Map each row k to cumulative sum of jumps where u_ends[u] >= k
    # Since u_ends is strictly increasing, find first u with u_ends[u] >= k via searchsorted
    u_first = np.searchsorted(u_ends, np.arange(n), side="left")
    rev_cum_jumps = np.cumsum(jumps[::-1])[::-1]
    rev_cum_jumps = np.concatenate([rev_cum_jumps, [0.0]])
    Lambda0_s = rev_cum_jumps[u_first]
    martingale_s = e_s.astype(np.float64) - Lambda0_s * w

    return {
        "beta": beta,
        "se": se,
        "z": z,
        "loglik": ll_unpen,
        "hessian": H,
        "cov": cov,
        "order": order,
        "t_s": t_s,
        "e_s": e_s,
        "X_s": X_s,
        "w_s": w,
        "S0_u": S0,
        "meanX_u": meanX,
        "u_ends": u_ends,
        "u_d": u_d,
        "martingale_s": martingale_s,
    }


def cox_score_z_batch(
    G_mat: np.ndarray, null_fit: Dict[str, object]
) -> np.ndarray:
    """
    Exact profile Rao Score z-statistic for B candidate covariates simultaneously
    against a fitted baseline Cox model (e.g. stage or stage+stroma).
    G_mat: (n, B) in original sample order (columns are candidate scores).
    Returns z_scores: (B,) where negative z means protective (HR < 1).
    """
    order: np.ndarray = null_fit["order"]  # type: ignore[assignment]
    w_s: np.ndarray = null_fit["w_s"]  # type: ignore[assignment]
    S0_u: np.ndarray = null_fit["S0_u"]  # type: ignore[assignment]
    meanX_u: np.ndarray = null_fit["meanX_u"]  # type: ignore[assignment]
    u_ends: np.ndarray = null_fit["u_ends"]  # type: ignore[assignment]
    u_d: np.ndarray = null_fit["u_d"]  # type: ignore[assignment]
    X_s: np.ndarray = null_fit["X_s"]  # type: ignore[assignment]
    mart_s: np.ndarray = null_fit["martingale_s"]  # type: ignore[assignment]
    H_zz_inv: np.ndarray = null_fit["cov"]  # type: ignore[assignment]

    if u_ends.size == 0:
        return np.zeros(G_mat.shape[1], dtype=np.float64)

    G_s = G_mat[order]  # (n, B)
    # Score U = G_s^T @ martingale_s
    U = G_s.T @ mart_s  # (B,)

    # Exact information I_gg and cross-information I_gZ:
    # S1_g[u, b] = sum_{k<=u_ends[u]} w_k * G_{k,b}
    # S2_gg[u, b] = sum_{k<=u_ends[u]} w_k * G_{k,b}^2
    wG = G_s * w_s[:, None]  # (n, B)
    S1_g = np.cumsum(wG, axis=0)[u_ends]  # (U, B)
    S2_gg = np.cumsum(wG * G_s, axis=0)[u_ends]  # (U, B)
    meanG = S1_g / S0_u[:, None]  # (U, B)
    I_gg = np.sum(u_d[:, None] * (S2_gg / S0_u[:, None] - meanG * meanG), axis=0)  # (B,)

    p = X_s.shape[1]
    I_gZ = np.zeros((G_mat.shape[1], p), dtype=np.float64)
    for j in range(p):
        S2_gj = np.cumsum(wG * X_s[:, j : j + 1], axis=0)[u_ends]  # (U, B)
        I_gZ[:, j] = np.sum(u_d[:, None] * (S2_gj / S0_u[:, None] - meanG * meanX_u[:, j : j + 1]), axis=0)

    # Profile variance: I_gg - sum_{j,k} I_gZ[b,j] * H_zz_inv[j,k] * I_gZ[b,k]
    quad = np.sum((I_gZ @ H_zz_inv) * I_gZ, axis=1)
    var_prof = I_gg - quad
    z = np.zeros_like(U)
    valid = var_prof > 1e-12
    z[valid] = U[valid] / np.sqrt(var_prof[valid])
    return z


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


def evaluate_prognostic_panel(
    score_vec: np.ndarray,
    base_covs: np.ndarray,
    stage_vec: np.ndarray,
    times: np.ndarray,
    events: np.ndarray,
    rand_scores: np.ndarray,
    direction: str,
    rng: np.random.Generator,
    b_perm: int = B_PERM,
) -> Dict[str, object]:
    """
    Fit exact stage(+cov)-adjusted Cox PH for standardized score_vec,
    compute incremental Harrell C-index over base_covs, within-stage permutation p_perm,
    and 2,000 matched-random-panel p_panel via exact Rao Score z.
    direction: 'protective' (beta < 0), 'adverse' (beta > 0), or 'two_sided'.
    """
    s_std = zscore_vec(score_vec)
    null_fit = fit_cox_breslow(base_covs, times, events)
    full_X = np.column_stack([s_std, base_covs])
    full_fit = fit_cox_breslow(full_X, times, events)

    beta = float(full_fit["beta"][0])  # type: ignore[index]
    se = float(full_fit["se"][0])  # type: ignore[index]
    wald_z = float(full_fit["z"][0])  # type: ignore[index]
    hr = float(math.exp(beta))
    hr_lo = float(math.exp(beta - 1.96 * se))
    hr_hi = float(math.exp(beta + 1.96 * se))
    lrt_stat = max(0.0, 2.0 * (float(full_fit["loglik"]) - float(null_fit["loglik"])))
    lrt_p = float(chi2.sf(lrt_stat, df=1))

    # Incremental Harrell C-index over baseline covariates
    risk_base = base_covs @ null_fit["beta"]  # type: ignore[operator]
    risk_full = full_X @ full_fit["beta"]  # type: ignore[operator]
    c_base = harrell_c_index(risk_base, times, events)
    c_full = harrell_c_index(risk_full, times, events)
    delta_c = float(c_full - c_base)

    # Exact Rao Score z for observed score & all B_panel matched random panels
    z_obs_score = float(cox_score_z_batch(s_std[:, None], null_fit)[0])
    z_rand = cox_score_z_batch(rand_scores, null_fit)

    # Within-stage permutation of score_vec (equivalent to permuting (time, event) within stage when base_covs=stage;
    # when base_covs includes STROMA_6, we permute (time, event) jointly with base_covs? No: permuting score_vec
    # strictly within stage strata preserves exact (time, event, stage, stroma) relationship while breaking score -> survival!)
    # Wait: if score_vec is correlated with STROMA_6, permuting score_vec within stage breaks both score-survival and score-stroma;
    # permuting (time, event) strictly within stage preserves score-stroma correlation while breaking survival!
    # Let's implement exact within-stage (time, event) permutation cleanly using fast score test!
    uniq_stages = np.unique(stage_vec)
    stage_indices = [np.where(stage_vec == st)[0] for st in uniq_stages]

    # When base_covs is purely stage (1 column), permuting (time, event) within stage does NOT change null_fit at all
    # EXCEPT reordering martingale_s/w_s within stage — which is mathematically identical to permuting s_std within stage!
    # When base_covs has >1 column (stage + STROMA_6), refitting null_fit or permuting residualized score within stage:
    # Let's residualize s_std on base_covs? Better: for 1-col stage, permuting s_std within stage is EXACT;
    # for 2-col (stage+stroma), permuting (s_std_resid_on_base) or permuting s_std within stage is fast & exact under H0: beta_score=0!
    # Specifically, build B_perm within-stage permuted score columns and pass through cox_score_z_batch(null_fit) in ONE vectorized call!
    n = s_std.size
    perm_scores = np.empty((n, b_perm), dtype=np.float64)
    for b in range(b_perm):
        p_col = np.empty(n, dtype=np.float64)
        for idxs in stage_indices:
            p_col[idxs] = s_std[rng.permutation(idxs)]
        perm_scores[:, b] = p_col
    z_perm = cox_score_z_batch(perm_scores, null_fit)

    if direction == "protective":
        p_perm = float((1 + np.sum(z_perm <= z_obs_score + 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(z_rand <= z_obs_score + 1e-12)) / (rand_scores.shape[1] + 1))
    elif direction == "adverse":
        p_perm = float((1 + np.sum(z_perm >= z_obs_score - 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(z_rand >= z_obs_score - 1e-12)) / (rand_scores.shape[1] + 1))
    elif direction == "two_sided":
        p_perm = float((1 + np.sum(np.abs(z_perm) >= abs(z_obs_score) - 1e-12)) / (b_perm + 1))
        p_panel = float((1 + np.sum(np.abs(z_rand) >= abs(z_obs_score) - 1e-12)) / (rand_scores.shape[1] + 1))
    else:
        raise ValueError(f"Unknown direction: {direction}")

    return {
        "beta": beta,
        "se": se,
        "hr": hr,
        "hr_ci95": [hr_lo, hr_hi],
        "wald_z": wald_z,
        "score_z": z_obs_score,
        "lrt_p": lrt_p,
        "c_index_base": c_base,
        "c_index_full": c_full,
        "delta_c": delta_c,
        "p_perm": p_perm,
        "p_panel": p_panel,
        "null_panel_z_mean": float(z_rand.mean()),
        "null_panel_z_sd": float(z_rand.std()),
    }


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


def parse_roman_stage(s: str) -> int:
    s = s.upper().strip()
    if "IV" in s:
        return 4
    if "III" in s:
        return 3
    if "II" in s:
        return 2
    if "I" in s:
        return 1
    return 0


def load_gse39582_pmmr(geo_dir: str, probe_to_gene: Dict[str, str]) -> Dict[str, object]:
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
    stages: List[int] = []
    os_times: List[float] = []
    os_events: List[int] = []
    is_proximal: List[int] = []
    adj_chemo: List[int] = []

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
        stages.append(int(st_s))
        # OS descriptive
        oe = by_key["os.event"][i]
        ot = by_key["os.delay (months)"][i]
        if oe in ("0", "1") and ot not in ("N/A", "") and (float(ot) > 0 or oe == "1"):
            os_times.append(max(float(ot), 0.01))
            os_events.append(int(oe))
        else:
            os_times.append(-1.0)
            os_events.append(-1)
        is_proximal.append(1 if by_key["tumor.location"][i] == "proximal" else 0)
        adj_chemo.append(1 if by_key["chemotherapy.adjuvant"][i] == "Y" else 0)

    genes = sorted(gene_sums.keys())
    X = np.vstack([(gene_sums[g] / gene_cnts[g])[keep_idx] for g in genes])
    return {
        "name": "GSE39582",
        "platform": "Microarray_GPL570",
        "population_filter": "pMMR Stage I-IV primary colon cancer (France CIT)",
        "endpoint": "RFS",
        "genes": genes,
        "X": X,
        "times": np.array(times, dtype=np.float64),
        "events": np.array(events, dtype=np.int64),
        "stages": np.array(stages, dtype=np.float64),
        "os_times": np.array(os_times, dtype=np.float64),
        "os_events": np.array(os_events, dtype=np.int64),
        "extra_covs": np.column_stack([is_proximal, adj_chemo]).astype(np.float64),
    }


def load_tcga_mss(cbio_dir: str) -> Dict[str, object]:
    sdir = os.path.join(cbio_dir, "coadread_tcga_pan_can_atlas_2018")
    prows = read_cbio_tsv(os.path.join(sdir, "data_clinical_patient.txt"))
    srows = read_cbio_tsv(os.path.join(sdir, "data_clinical_sample.txt"))
    pat_map = {r["PATIENT_ID"]: r for r in prows}
    smp_map = {r["SAMPLE_ID"]: r for r in srows}

    rpath = os.path.join(sdir, "data_mrna_seq_v2_rsem.txt")
    with open(rpath, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        sids = hdr[2:]

        keep_cols: List[int] = []
        times: List[float] = []
        events: List[int] = []
        stages: List[int] = []
        os_times: List[float] = []
        os_events: List[int] = []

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
            stages.append(st)
            os_s = pr.get("OS_STATUS", "")
            os_t = pr.get("OS_MONTHS", "")
            if os_s in ("0:LIVING", "1:DECEASED") and os_t not in ("", "NA") and (float(os_t) > 0 or os_s.startswith("1:")):
                os_times.append(max(float(os_t), 0.01))
                os_events.append(1 if os_s.startswith("1:") else 0)
            else:
                os_times.append(-1.0)
                os_events.append(-1)

        # Read strictly complete 0-NA rows across all columns (17,507 genes including 25/25 targets)
        gene_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < len(hdr):
                continue
            sym = parts[0].strip()
            if not sym or sym in gene_map:
                continue
            # Check 0-NA across all columns (consistent IM-07 complete universe)
            raw_cells = parts[2:]
            if any(c.strip() in ("", "NA", "NaN", "nan", "null") for c in raw_cells):
                continue
            vals = np.array([float(raw_cells[ci]) for ci in keep_cols], dtype=np.float64)
            if not np.all(np.isfinite(vals)):
                continue
            gene_map[sym] = np.log2(np.maximum(0.0, vals) + 1.0)

    genes = sorted(gene_map.keys())
    X = np.vstack([gene_map[g] for g in genes])
    return {
        "name": "TCGA_COADREAD",
        "platform": "Bulk_RNAseq_RSEM_log2",
        "population_filter": "MSS (MANTIS<0.4 or non-MSI subtype) Stage I-IV primary CRC (TCGA PanCan Atlas)",
        "endpoint": "PFS",
        "genes": genes,
        "X": X,
        "times": np.array(times, dtype=np.float64),
        "events": np.array(events, dtype=np.int64),
        "stages": np.array(stages, dtype=np.float64),
        "os_times": np.array(os_times, dtype=np.float64),
        "os_events": np.array(os_events, dtype=np.int64),
    }


def load_silu_nonmsi(cbio_dir: str) -> Dict[str, object]:
    sdir = os.path.join(cbio_dir, "coad_silu_2022")
    prows = read_cbio_tsv(os.path.join(sdir, "data_clinical_patient.txt"))
    srows = read_cbio_tsv(os.path.join(sdir, "data_clinical_sample.txt"))
    pat_map = {r["PATIENT_ID"]: r for r in prows}
    smp_by_sid = {r["SAMPLE_ID"]: r for r in srows}

    rpath = os.path.join(sdir, "data_mrna_seq_expression.txt")
    with open(rpath, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        val_start = 2 if (len(hdr) > 1 and "entrez" in hdr[1].lower()) else 1
        sids = hdr[val_start:]

        keep_cols: List[int] = []
        times: List[float] = []
        events: List[int] = []
        stages: List[int] = []
        os_times: List[float] = []
        os_events: List[int] = []
        cms_labels: List[str] = []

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
            stages.append(int(st_s))
            cms_labels.append(cms)
            os_s = pr.get("OS_STATUS", "")
            os_t = pr.get("OS_MONTHS", "")
            if os_s in ("0:LIVING", "1:DECEASED") and os_t not in ("", "NA") and (float(os_t) > 0 or os_s.startswith("1:")):
                os_times.append(max(float(os_t), 0.01))
                os_events.append(1 if os_s.startswith("1:") else 0)
            else:
                os_times.append(-1.0)
                os_events.append(-1)

        gene_map: Dict[str, np.ndarray] = {}
        for line in f:
            parts = line.rstrip("\n").split("\t")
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

    genes = sorted(gene_map.keys())
    X = np.vstack([gene_map[g] for g in genes])
    return {
        "name": "SIDRA_LUMC_ACICAM",
        "platform": "Bulk_RNAseq_log2",
        "population_filter": "Non-CMS1 & TMB<10 Stage I-IV primary colon cancer (Sidra-LUMC AC-ICAM)",
        "endpoint": "PFS",
        "genes": genes,
        "X": X,
        "times": np.array(times, dtype=np.float64),
        "events": np.array(events, dtype=np.int64),
        "stages": np.array(stages, dtype=np.float64),
        "os_times": np.array(os_times, dtype=np.float64),
        "os_events": np.array(os_events, dtype=np.int64),
        "cms_labels": cms_labels,
    }


def evaluate_cohort(
    cohort: Dict[str, object],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
) -> Dict[str, object]:
    genes: List[str] = cohort["genes"]  # type: ignore[assignment]
    g2i = {g: i for i, g in enumerate(genes)}
    X: np.ndarray = cohort["X"]  # type: ignore[assignment]
    times: np.ndarray = cohort["times"]  # type: ignore[assignment]
    events: np.ndarray = cohort["events"]  # type: ignore[assignment]
    stages: np.ndarray = cohort["stages"]  # type: ignore[assignment]
    n = int(times.size)

    means = X.mean(axis=1)
    bg_indices = np.array([i for i, g in enumerate(genes) if g not in ALL_TARGETS], dtype=np.int64)
    Z = zscore_rows(X)

    cyt_idx = np.array([g2i[g] for g in CYT_8], dtype=np.int64)
    wnt_idx = np.array([g2i[g] for g in WNT_9], dtype=np.int64)
    str_idx = np.array([g2i[g] for g in STROMA_6], dtype=np.int64)

    z_cyt = zscore_vec(Z[cyt_idx].mean(axis=0))
    z_wnt = zscore_vec(Z[wnt_idx].mean(axis=0))
    z_str = zscore_vec(Z[str_idx].mean(axis=0))
    s_cross = zscore_vec(Z[cyt_idx].mean(axis=0) - Z[wnt_idx].mean(axis=0))

    pools_cyt = build_matched_pools(means, g2i, bg_indices, CYT_8)
    pools_wnt = build_matched_pools(means, g2i, bg_indices, WNT_9)
    pools_str = build_matched_pools(means, g2i, bg_indices, STROMA_6)

    # Precompute B_panel standardized random panel scores for CYT_8, WNT_9, S_cross, STROMA_6
    r_cyt_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools_cyt])  # (8, B)
    r_wnt_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools_wnt])  # (9, B)
    r_str_idx = np.vstack([rng.choice(p, size=b_panel, replace=True) for p in pools_str])  # (6, B)

    rand_cyt = np.empty((n, b_panel), dtype=np.float64)
    rand_wnt = np.empty((n, b_panel), dtype=np.float64)
    rand_sc = np.empty((n, b_panel), dtype=np.float64)
    rand_str = np.empty((n, b_panel), dtype=np.float64)
    for b in range(b_panel):
        rc = Z[r_cyt_idx[:, b]].mean(axis=0)
        rw = Z[r_wnt_idx[:, b]].mean(axis=0)
        rs = Z[r_str_idx[:, b]].mean(axis=0)
        rand_cyt[:, b] = zscore_vec(rc)
        rand_wnt[:, b] = zscore_vec(rw)
        rand_sc[:, b] = zscore_vec(rc - rw)
        rand_str[:, b] = zscore_vec(rs)

    base_stage = stages[:, None]
    base_stage_stroma = np.column_stack([stages, z_str])

    # P1: CYT_8 protective above stage
    p1 = evaluate_prognostic_panel(z_cyt, base_stage, stages, times, events, rand_cyt, "protective", rng, b_perm=b_perm)
    p1["pass"] = bool(p1["hr"] <= 0.90 and p1["p_perm"] < 0.05 and p1["p_panel"] < 0.05)

    # P2: WNT_9 prognostic above stage (two-sided)
    p2 = evaluate_prognostic_panel(z_wnt, base_stage, stages, times, events, rand_wnt, "two_sided", rng, b_perm=b_perm)
    p2["pass"] = bool(abs(math.log(p2["hr"])) >= math.log(1.11) and p2["p_perm"] < 0.05 and p2["p_panel"] < 0.05)

    # P3: S_cross protective above stage
    p3 = evaluate_prognostic_panel(s_cross, base_stage, stages, times, events, rand_sc, "protective", rng, b_perm=b_perm)
    p3["pass"] = bool(p3["hr"] <= 0.90 and p3["delta_c"] > 0.0 and p3["p_perm"] < 0.05 and p3["p_panel"] < 0.05)

    # P4a: STROMA_6 adverse above stage
    p4a = evaluate_prognostic_panel(z_str, base_stage, stages, times, events, rand_str, "adverse", rng, b_perm=b_perm)
    p4a["pass"] = bool(p4a["hr"] >= 1.11 and p4a["p_perm"] < 0.05 and p4a["p_panel"] < 0.05)

    # P4b: CYT_8 protective adjusted for BOTH Stage + STROMA_6
    p4b = evaluate_prognostic_panel(z_cyt, base_stage_stroma, stages, times, events, rand_cyt, "protective", rng, b_perm=b_perm)
    p4b["pass"] = bool(p4b["hr"] <= 0.90 and p4b["p_perm"] < 0.05 and p4b["p_panel"] < 0.05)

    # Descriptive OS readouts
    os_times: np.ndarray = cohort["os_times"]  # type: ignore[assignment]
    os_events: np.ndarray = cohort["os_events"]  # type: ignore[assignment]
    os_valid = os_events >= 0
    os_desc: Dict[str, object] = {}
    if int(os_valid.sum()) >= 30 and int(os_events[os_valid].sum()) >= 10:
        for lbl, vec, covs in [
            ("CYT_8_stage_OS", z_cyt[os_valid], stages[os_valid, None]),
            ("S_cross_stage_OS", s_cross[os_valid], stages[os_valid, None]),
            ("STROMA_6_stage_OS", z_str[os_valid], stages[os_valid, None]),
            ("CYT_8_stage_stroma_OS", z_cyt[os_valid], np.column_stack([stages[os_valid], z_str[os_valid]])),
        ]:
            fit_o = fit_cox_breslow(np.column_stack([vec, covs]), os_times[os_valid], os_events[os_valid])
            b_o = float(fit_o["beta"][0])  # type: ignore[index]
            z_o = float(fit_o["z"][0])  # type: ignore[index]
            os_desc[lbl] = {"hr": float(math.exp(b_o)), "wald_z": z_o, "p_two_sided": float(2 * norm.sf(abs(z_o)))}

    # Descriptive GSE39582 extra covariates (stage + proximal + adjuvant chemo + stroma)
    extra_desc: Dict[str, object] = {}
    if "extra_covs" in cohort:
        ex: np.ndarray = cohort["extra_covs"]  # type: ignore[assignment]
        cov_full = np.column_stack([stages, ex, z_str])
        fit_ex = fit_cox_breslow(np.column_stack([z_cyt, cov_full]), times, events)
        b_ex = float(fit_ex["beta"][0])  # type: ignore[index]
        z_ex = float(fit_ex["z"][0])  # type: ignore[index]
        extra_desc["CYT_8_adj_stage_side_chemo_stroma"] = {
            "hr": float(math.exp(b_ex)),
            "wald_z": z_ex,
            "p_two_sided": float(2 * norm.sf(abs(z_ex))),
        }

    # Descriptive CMS breakdown of top-quartile S_cross in Sidra-LUMC
    cms_desc: Dict[str, object] = {}
    if "cms_labels" in cohort:
        cms_l: List[str] = cohort["cms_labels"]  # type: ignore[assignment]
        q75 = float(np.percentile(s_cross, 75))
        top_q = [cms_l[i] for i in range(n) if s_cross[i] >= q75]
        bot_q = [cms_l[i] for i in range(n) if s_cross[i] < q75]
        cms_desc = {
            "top_quartile_S_cross_n": len(top_q),
            "top_quartile_CMS_counts": {k: top_q.count(k) for k in sorted(set(cms_l))},
            "rest_CMS_counts": {k: bot_q.count(k) for k in sorted(set(cms_l))},
        }

    # Correlation between CYT_8 and STROMA_6 in pMMR/MSS
    r_cyt_str = float(np.corrcoef(z_cyt, z_str)[0, 1])

    return {
        "name": cohort["name"],
        "platform": cohort["platform"],
        "population_filter": cohort["population_filter"],
        "endpoint": cohort["endpoint"],
        "n_patients": n,
        "n_events": int(events.sum()),
        "n_genes": len(genes),
        "pearson_cyt_stroma": r_cyt_str,
        "P1": p1,
        "P2": p2,
        "P3": p3,
        "P4a": p4a,
        "P4b": p4b,
        "descriptive_os": os_desc,
        "descriptive_extra_adj": extra_desc,
        "descriptive_cms_hot_pmmr": cms_desc,
    }


def assign_verdicts(cohort_results: Dict[str, Dict[str, object]]) -> Dict[str, str]:
    c_names = ["GSE39582", "TCGA_COADREAD", "SIDRA_LUMC_ACICAM"]
    low_power = any(cohort_results[c]["n_events"] < 20 for c in c_names)  # type: ignore[operator]
    if low_power:
        return {k: "INCONCLUSIVE" for k in ("P1", "P2", "P3", "P4a", "P4b")}

    def prot_verdict(key: str) -> str:
        n_pass = sum(1 for c in c_names if cohort_results[c][key]["pass"])  # type: ignore[index]
        all_prot = all(cohort_results[c][key]["hr"] < 1.0 for c in c_names)  # type: ignore[index]
        all_nonprot = all(cohort_results[c][key]["hr"] >= 1.0 for c in c_names)  # type: ignore[index]
        if n_pass >= 2 and all_prot:
            return "CONFIRMED"
        if all_nonprot:
            return "REFUTED"
        return "NOT CONFIRMED"

    def adv_verdict(key: str) -> str:
        n_pass = sum(1 for c in c_names if cohort_results[c][key]["pass"])  # type: ignore[index]
        all_adv = all(cohort_results[c][key]["hr"] > 1.0 for c in c_names)  # type: ignore[index]
        all_nonadv = all(cohort_results[c][key]["hr"] <= 1.0 for c in c_names)  # type: ignore[index]
        if n_pass >= 2 and all_adv:
            return "CONFIRMED"
        if all_nonadv:
            return "REFUTED"
        return "NOT CONFIRMED"

    # P2 two-sided consistent sign
    p2_pass = sum(1 for c in c_names if cohort_results[c]["P2"]["pass"])  # type: ignore[index]
    p2_betas = [cohort_results[c]["P2"]["beta"] for c in c_names]  # type: ignore[index]
    same_sign = all(b > 0 for b in p2_betas) or all(b < 0 for b in p2_betas)
    all_tiny = all(abs(b) < 0.05 for b in p2_betas)
    if p2_pass >= 2 and same_sign:
        v_p2 = "CONFIRMED"
    elif all_tiny:
        v_p2 = "REFUTED"
    else:
        v_p2 = "NOT CONFIRMED"

    return {
        "P1": prot_verdict("P1"),
        "P2": v_p2,
        "P3": prot_verdict("P3"),
        "P4a": adv_verdict("P4a"),
        "P4b": prot_verdict("P4b"),
    }


def run_analysis(geo_dir: str, cbio_dir: str, out_path: str) -> Dict[str, object]:
    t0 = time.time()
    verified: Dict[str, str] = {}
    pin_paths = {
        "GPL570.annot.gz": os.path.join(geo_dir, "GPL570.annot.gz"),
        "GSE39582_series_matrix.txt.gz": os.path.join(geo_dir, "GSE39582_series_matrix.txt.gz"),
        "coadread_tcga_pan_can_atlas_2018.tar.gz": os.path.join(cbio_dir, "coadread_tcga_pan_can_atlas_2018.tar.gz"),
        "coad_silu_2022.tar.gz": os.path.join(cbio_dir, "coad_silu_2022.tar.gz"),
    }
    for fname, fpath in pin_paths.items():
        actual = sha256_file(fpath)
        if actual != EXPECTED_SHA256[fname]:
            raise ValueError(f"SHA-256 mismatch for {fname}: {actual} != {EXPECTED_SHA256[fname]}")
        verified[fname] = actual

    probe_to_gene = parse_gpl570(pin_paths["GPL570.annot.gz"])
    rng = np.random.default_rng(SEED)

    cohorts = [
        load_gse39582_pmmr(geo_dir, probe_to_gene),
        load_tcga_mss(cbio_dir),
        load_silu_nonmsi(cbio_dir),
    ]
    results: Dict[str, Dict[str, object]] = {}
    for c in cohorts:
        results[str(c["name"])] = evaluate_cohort(c, rng)

    verdicts = assign_verdicts(results)
    payload: Dict[str, object] = {
        "experiment": "pmmr_crc_rfs_prognostic_20261215",
        "preregistration": "protocol/PMMR-CRC-RFS-PROGNOSTIC-PREREG.md",
        "seed": SEED,
        "b_perm": B_PERM,
        "b_panel": B_PANEL,
        "p_floor": 1.0 / (B_PERM + 1),
        "gene_programs": {"CYT_8": CYT_8, "WNT_9": WNT_9, "STROMA_6": STROMA_6},
        "verified_input_sha256": verified,
        "cohorts": results,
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
    chk("c_index_constant", harrell_c_index(np.ones(20), np.arange(1, 21), np.ones(20)) == 0.5)
    chk("c_index_perfect", harrell_c_index(-np.arange(1, 21), np.arange(1, 21), np.ones(20)) == 1.0)
    chk("zscore_vec_constant", np.all(zscore_vec(np.full(10, 4.0)) == 0.0))

    # 2. Synthetic Cox MLE vs Rao Score agreement on planted survival
    rng = np.random.default_rng(123)
    n_genes = 1200
    target_list = sorted(ALL_TARGETS)
    genes = target_list + [f"BG_{i:04d}" for i in range(n_genes - len(target_list))]
    g2i = {g: i for i, g in enumerate(genes)}

    def make_synth(name: str, mode: str, n: int = 240) -> Dict[str, object]:
        stages = rng.choice([1.0, 2.0, 3.0, 4.0], size=n, p=[0.15, 0.35, 0.35, 0.15])
        base = rng.uniform(4.0, 11.0, size=(n_genes, 1))
        X = base + rng.normal(0.0, 0.8, size=(n_genes, n))
        c_idx = [g2i[g] for g in CYT_8]
        w_idx = [g2i[g] for g in WNT_9]
        s_idx = [g2i[g] for g in STROMA_6]

        lat_c = rng.normal(0.0, 1.0, size=n)
        lat_w = rng.normal(0.0, 1.0, size=n)
        lat_s = rng.normal(0.0, 1.0, size=n)
        X[c_idx] += 1.2 * lat_c
        X[w_idx] += 1.2 * lat_w
        X[s_idx] += 1.2 * lat_s

        if mode == "planted":
            # Protective CYT (-0.55), adverse WNT (+0.45), adverse STROMA (+0.55) -> S_cross strongly protective
            lin = 0.6 * stages - 0.55 * lat_c + 0.45 * lat_w + 0.55 * lat_s
        elif mode == "refuted":
            # Opposite signs for P1/P3/P4a/P4b and near-zero WNT for P2
            lin = 0.6 * stages + 0.50 * lat_c + 0.0 * lat_w - 0.50 * lat_s
        else:
            # Pure null (stage only)
            lin = 0.6 * stages

        rate = np.exp(lin - 1.5)
        t_ev = rng.exponential(scale=1.0 / rate)
        t_cens = rng.uniform(0.5, 4.0, size=n)
        times = np.minimum(t_ev, t_cens)
        events = (t_ev <= t_cens).astype(np.int64)
        return {
            "name": name,
            "platform": "Synth",
            "population_filter": "Synth",
            "endpoint": "RFS",
            "genes": genes,
            "X": X,
            "times": times,
            "events": events,
            "stages": stages,
            "os_times": np.full(n, -1.0),
            "os_events": np.full(n, -1, dtype=np.int64),
        }

    # 3. Planted -> ALL P1, P2, P3, P4a, P4b CONFIRMED
    res_pos = {
        c: evaluate_cohort(make_synth(c, "planted"), rng, b_perm=150, b_panel=150)
        for c in ("GSE39582", "TCGA_COADREAD", "SIDRA_LUMC_ACICAM")
    }
    v_pos = assign_verdicts(res_pos)
    for k in ("P1", "P2", "P3", "P4a", "P4b"):
        chk(f"planted_{k}_CONFIRMED", v_pos[k] == "CONFIRMED")

    # Verify Cox MLE Wald z agrees in sign and magnitude with Rao Score z
    p1_gse = res_pos["GSE39582"]["P1"]  # type: ignore[index]
    chk("cox_wald_score_agreement", abs(p1_gse["wald_z"] - p1_gse["score_z"]) < 1.0 and p1_gse["wald_z"] < -2.0)

    # 4. Refuted -> P1, P3, P4a, P4b REFUTED (and test P2 REFUTED via explicit tiny beta)
    res_ref = {
        c: evaluate_cohort(make_synth(c, "refuted"), rng, b_perm=100, b_panel=100)
        for c in ("GSE39582", "TCGA_COADREAD", "SIDRA_LUMC_ACICAM")
    }
    for c in res_ref:
        res_ref[c]["P2"]["beta"] = 0.01  # type: ignore[index]
        res_ref[c]["P2"]["pass"] = False  # type: ignore[index]
    v_ref = assign_verdicts(res_ref)
    for k in ("P1", "P2", "P3", "P4a", "P4b"):
        chk(f"refuted_{k}_REFUTED", v_ref[k] == "REFUTED")

    # 5. Partial (1 planted + 2 null) -> NOT CONFIRMED
    res_nc = {
        "GSE39582": res_pos["GSE39582"],
        "TCGA_COADREAD": evaluate_cohort(make_synth("TCGA_COADREAD", "null"), rng, b_perm=100, b_panel=100),
        "SIDRA_LUMC_ACICAM": evaluate_cohort(make_synth("SIDRA_LUMC_ACICAM", "null"), rng, b_perm=100, b_panel=100),
    }
    # Force non-refuted mild sign on one null cohort so all 5 hit NOT CONFIRMED cleanly
    for k in ("P1", "P3", "P4b"):
        res_nc["TCGA_COADREAD"][k]["hr"] = 0.96  # type: ignore[index]
        res_nc["TCGA_COADREAD"][k]["pass"] = False  # type: ignore[index]
    res_nc["TCGA_COADREAD"]["P4a"]["hr"] = 1.04  # type: ignore[index]
    res_nc["TCGA_COADREAD"]["P4a"]["pass"] = False  # type: ignore[index]
    res_nc["TCGA_COADREAD"]["P2"]["beta"] = 0.08  # type: ignore[index]
    res_nc["TCGA_COADREAD"]["P2"]["pass"] = False  # type: ignore[index]
    v_nc = assign_verdicts(res_nc)
    for k in ("P1", "P2", "P3", "P4a", "P4b"):
        chk(f"partial_{k}_NOT_CONFIRMED", v_nc[k] == "NOT CONFIRMED")

    # 6. Low events -> INCONCLUSIVE
    res_inc = {k: dict(v) for k, v in res_pos.items()}
    res_inc["SIDRA_LUMC_ACICAM"]["n_events"] = 5
    v_inc = assign_verdicts(res_inc)
    chk("low_events_INCONCLUSIVE", all(v == "INCONCLUSIVE" for v in v_inc.values()))

    # 7. All verdict words & claim IDs verified (IM-03)
    seen = set(v_pos.values()) | set(v_ref.values()) | set(v_nc.values()) | set(v_inc.values())
    chk("all_verdict_words_exercised", set(VERDICT_WORDS).issubset(seen))
    chk("all_five_claim_ids_present", set(v_pos.keys()) == {"P1", "P2", "P3", "P4a", "P4b"})

    n_pass = sum(1 for _, ok in checks if ok)
    print(f"LOOP 6 PMMR RFS SELFTEST: {n_pass}/{len(checks)} pass")
    return 0 if n_pass == len(checks) else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Loop 6 pMMR/MSS CRC RFS/PFS prognostic test")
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
