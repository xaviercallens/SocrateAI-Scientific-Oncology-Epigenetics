#!/usr/bin/env python3
"""Pre-registered replay (Loop 2) of Lusky et al., Transl Lung Cancer Res 2026 (PMID 43141254, PMC13834787, GSE305086).

Tests baseline immunological blood depression (R1), Table 3 global baseline deregulation asymmetry (R2),
opposing longitudinal 4-cycle shifts in 1LIO vs CHTIO (R3a, R3b, R3c), 2LIO longitudinal upregulation (R4),
and Table 3 global longitudinal quiescence (R5) in 173 human clinical/control Affymetrix blood microarrays,
against paired/unpaired patient permutations AND 2,000 expression-matched random 10-gene panels.

Usage:
    python3 -I -B sim/nsclc_blood_icb_replay.py --selftest
    python3 -I -B sim/nsclc_blood_icb_replay.py --run DATA_DIR --out RESULT.json

Written 2026-12-14 by a language model (Antigravity / Gemini). Not human-checked. Research only.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import pathlib
import sys
from typing import Any

import numpy as np
from scipy import stats

EXPECTED_FILES = {
    "matrix": (
        "GSE305086_Expression_matrix_final.csv.gz",
        "07ebeec615fb782549dcf23b146dc50d76046938ee4ea9d441724219ea8610a2",
    ),
    "series": (
        "GSE305086_series_matrix.txt.gz",
        "e86e2178dd84e8007ab70d23c78fc2dec7816cea8b531c86cbdf5033bb421013",
    ),
    "gpl": (
        "GPL570.annot.gz",
        "d7cd44352127b1e34f3a720ebea86093ef255a38f1612a85a2962b71bde8f394",
    ),
}

SEED = 20261214
N_PERMS = 2000
N_PANELS = 2000
N_GLOBAL_PERMS = 100
MATCH_POOL_SIZE = 200

PANEL_10 = ["FAS", "RORC", "IFNG", "FASLG", "PRF1", "GATA3", "PDCD1", "CD247", "GZMB", "MKI67"]
MISSING_FROM_MATRIX = ["FOXP3", "TBX21"]


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def bh_adjust_vec(pvals: np.ndarray) -> np.ndarray:
    p = np.asarray(pvals, dtype=np.float64)
    n = p.size
    if n == 0:
        return np.array([], dtype=np.float64)
    order = np.argsort(p, kind="mergesort")
    ranked = p[order]
    q_ranked = ranked * n / np.arange(1, n + 1, dtype=np.float64)
    q_ranked = np.minimum.accumulate(q_ranked[::-1])[::-1]
    q_ranked = np.clip(q_ranked, 0.0, 1.0)
    out = np.empty(n, dtype=np.float64)
    out[order] = q_ranked
    return out


def safe_mwu_two_sided(x: np.ndarray, y: np.ndarray) -> float:
    if np.all(x == x[0]) and np.all(y == y[0]) and x[0] == y[0]:
        return 1.0
    _, p = stats.mannwhitneyu(x, y, alternative="two-sided")
    return float(p) if np.isfinite(p) else 1.0


def safe_wilcoxon_paired(d: np.ndarray) -> float:
    nz = d[np.abs(d) > 1e-12]
    if nz.size == 0:
        return 1.0
    _, p = stats.wilcoxon(nz, alternative="two-sided")
    return float(p) if np.isfinite(p) else 1.0


def vec_mwu_pvals(X: np.ndarray, Y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Vectorized two-sided Mann-Whitney U p-values (normal approx with tie correction) and mean diffs (X - Y)."""
    n1, n2 = X.shape[1], Y.shape[1]
    # scipy.stats.mannwhitneyu supports axis=1 vectorized!
    res = stats.mannwhitneyu(X, Y, alternative="two-sided", axis=1)
    p = np.where(np.isfinite(res.pvalue), res.pvalue, 1.0)
    diff = X.mean(axis=1) - Y.mean(axis=1)
    return diff, p


def vec_paired_wilcoxon_pvals(D: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Paired two-sided Wilcoxon signed-rank across all rows of D (n_features x n_pairs)."""
    n_feat = D.shape[0]
    p = np.ones(n_feat, dtype=np.float64)
    diff = D.mean(axis=1)
    for i in range(n_feat):
        row = D[i]
        nz = row[np.abs(row) > 1e-12]
        if nz.size >= 1:
            p[i] = float(stats.wilcoxon(nz, alternative="two-sided").pvalue)
    p = np.where(np.isfinite(p), p, 1.0)
    return diff, p


def unpaired_perm_test(scores_a: np.ndarray, scores_b: np.ndarray, rng: np.random.Generator, n_perms: int = N_PERMS) -> dict[str, Any]:
    """One-sided permutation test for mean(a) - mean(b) > 0."""
    obs = float(scores_a.mean() - scores_b.mean())
    both = np.concatenate([scores_a, scores_b])
    na = len(scores_a)
    nb = len(scores_b)
    tot = float(both.sum())
    perm_diffs = np.empty(n_perms, dtype=np.float64)
    for b in range(n_perms):
        idx = rng.choice(na + nb, size=na, replace=False)
        sa = float(both[idx].sum())
        perm_diffs[b] = (sa / na) - ((tot - sa) / nb)
    extreme = int(np.sum(perm_diffs >= obs - 1e-12))
    return {
        "n_perms": int(n_perms),
        "p_floor": float(1.0 / (n_perms + 1)),
        "extreme_count": extreme,
        "p_perm": float((1 + extreme) / (n_perms + 1)),
        "null_mean": float(perm_diffs.mean()),
        "null_sd": float(perm_diffs.std(ddof=1)),
        "null_q95": float(np.quantile(perm_diffs, 0.95)),
    }


def paired_signflip_perm_test(patient_deltas: np.ndarray, rng: np.random.Generator, n_perms: int = N_PERMS) -> dict[str, Any]:
    """One-sided paired patient sign-flip permutation test for mean(patient_deltas) > 0."""
    obs = float(patient_deltas.mean())
    n = len(patient_deltas)
    signs = rng.choice(np.array([-1.0, 1.0]), size=(n_perms, n))
    perm_means = (signs @ patient_deltas) / n
    extreme = int(np.sum(perm_means >= obs - 1e-12))
    return {
        "n_perms": int(n_perms),
        "p_floor": float(1.0 / (n_perms + 1)),
        "extreme_count": extreme,
        "p_perm": float((1 + extreme) / (n_perms + 1)),
        "null_mean": float(perm_means.mean()),
        "null_sd": float(perm_means.std(ddof=1)),
        "null_q95": float(np.quantile(perm_means, 0.95)),
    }


def matched_panel_test(
    gene_diffs: np.ndarray,
    ctrl_mean: np.ndarray,
    target_idx: list[int],
    non_target_idx: np.ndarray,
    obs_comp: float,
    rng: np.random.Generator,
    n_panels: int = N_PANELS,
    pool_size: int = MATCH_POOL_SIZE,
) -> dict[str, Any]:
    non_means = ctrl_mean[non_target_idx]
    k_pool = min(pool_size, len(non_target_idx))
    rand_comps = np.zeros(n_panels, dtype=np.float64)
    for ti in target_idx:
        order = np.argsort(np.abs(non_means - ctrl_mean[ti]), kind="mergesort")[:k_pool]
        pool = non_target_idx[order]
        rand_comps += gene_diffs[rng.choice(pool, size=n_panels, replace=True)]
    rand_comps /= len(target_idx)
    extreme = int(np.sum(rand_comps >= obs_comp - 1e-12))
    return {
        "n_panels": int(n_panels),
        "p_floor": float(1.0 / (n_panels + 1)),
        "extreme_count": extreme,
        "p_panel": float((1 + extreme) / (n_panels + 1)),
        "null_mean": float(rand_comps.mean()),
        "null_sd": float(rand_comps.std(ddof=1)),
        "null_q95": float(np.quantile(rand_comps, 0.95)),
        "null_max": float(rand_comps.max()),
    }


def control_only_feasibility(
    X_ctrl: np.ndarray,
    ctrl_mean: np.ndarray,
    target_idx: list[int],
    non_target_idx: np.ndarray,
    seed: int = SEED,
    n_draws: int = 200,
    n_perm_inner: int = 200,
    n_panel_inner: int = 400,
) -> dict[str, Any]:
    """Control-only feasibility (IM-01) and matched-panel ceiling check (IM-02)."""
    rng = np.random.default_rng(seed + 77)
    n_ctrl = X_ctrl.shape[1]
    n_a = n_ctrl // 2
    non_means = ctrl_mean[non_target_idx]
    k_pool = min(MATCH_POOL_SIZE, len(non_target_idx))
    pools = [
        non_target_idx[np.argsort(np.abs(non_means - ctrl_mean[ti]), kind="mergesort")[:k_pool]]
        for ti in target_idx
    ]
    out: dict[str, Any] = {}
    for plant in (0.0, 0.40):
        perm_hits, panel_hits, full_hits = 0, 0, 0
        vals = []
        for _ in range(n_draws):
            p = rng.permutation(n_ctrl)
            ga, gb = p[:n_a], p[n_a:]
            diff_all = X_ctrl[:, ga].mean(axis=1) - X_ctrl[:, gb].mean(axis=1)
            sub = X_ctrl[target_idx, :].copy()
            sub[:, ga] += plant
            s_score = sub.mean(axis=0)
            c_obs = float(s_score[ga].mean() - s_score[gb].mean())
            vals.append(c_obs)
            tot = float(s_score.sum())
            pc = np.empty(n_perm_inner, dtype=np.float64)
            for b in range(n_perm_inner):
                idx = rng.choice(n_ctrl, size=n_a, replace=False)
                sa = float(s_score[idx].sum())
                pc[b] = (sa / n_a) - ((tot - sa) / (n_ctrl - n_a))
            p_perm = (1 + np.sum(pc >= c_obs - 1e-12)) / (n_perm_inner + 1)
            rc = np.zeros(n_panel_inner, dtype=np.float64)
            for pool in pools:
                rc += diff_all[rng.choice(pool, size=n_panel_inner, replace=True)]
            rc /= len(target_idx)
            p_panel = (1 + np.sum(rc >= c_obs - 1e-12)) / (n_panel_inner + 1)
            if p_perm < 0.05:
                perm_hits += 1
            if p_panel < 0.05:
                panel_hits += 1
            if p_perm < 0.05 and p_panel < 0.05 and c_obs >= 0.15:
                full_hits += 1
        out[f"plant_{plant:.2f}"] = {
            "mean_composite": float(np.mean(vals)),
            "sd_composite": float(np.std(vals, ddof=1)),
            "perm_p_lt_005_rate": float(perm_hits / n_draws),
            "panel_p_lt_005_rate": float(panel_hits / n_draws),
            "full_rule_pass_rate": float(full_hits / n_draws),
        }
    return out


def evaluate_verdicts(metrics: dict[str, Any]) -> dict[str, str]:
    """Apply pre-registered decision rules strictly from computed metrics."""
    verdicts: dict[str, str] = {}
    pwr_040 = float(metrics["control_only_feasibility"]["plant_0.40"]["full_rule_pass_rate"])

    def eval_panel(block: dict[str, Any], thresh: float) -> str:
        c_val = block["composite"]
        p_perm = block["perm"]["p_perm"]
        p_panel = block["matched_panel"]["p_panel"]
        if c_val >= thresh and p_perm < 0.05 and p_panel < 0.05:
            return "CONFIRMED"
        if c_val <= 0.0:
            return "REFUTED" if pwr_040 >= 0.80 else "INCONCLUSIVE"
        return "NOT CONFIRMED"

    verdicts["R1"] = eval_panel(metrics["R1_baseline_immune_depression"], 0.15)
    verdicts["R3a"] = eval_panel(metrics["R3a_1lio_longitudinal_up"], 0.10)
    verdicts["R3b"] = eval_panel(metrics["R3b_chtio_longitudinal_down"], 0.10)
    verdicts["R3c"] = eval_panel(metrics["R3c_1lio_vs_chtio_divergence"], 0.15)
    verdicts["R4"] = eval_panel(metrics["R4_2lio_longitudinal_up"], 0.10)

    # R2: Table 3 global baseline deregulation asymmetry
    r2 = metrics["R2_global_baseline_asymmetry"]
    n_sig = r2["fdr_010_total"]
    n_up = r2["fdr_010_up"]
    n_dn = r2["fdr_010_down"]
    p_r2 = r2["perm_p"]
    if n_sig >= 5000 and n_up > n_dn and p_r2 < 0.05:
        verdicts["R2"] = "CONFIRMED"
    elif n_sig == 0 or n_up < n_dn:
        verdicts["R2"] = "REFUTED"
    else:
        verdicts["R2"] = "NOT CONFIRMED"

    # R5: Table 3 longitudinal quiescence
    r5 = metrics["R5_longitudinal_quiescence"]
    arm_counts = [r5[a]["fdr_010_total"] for a in ("1LIO", "CHTIO", "2LIO")]
    max_arm = max(arm_counts)
    tot_long = sum(arm_counts)
    if max_arm <= 50 and tot_long < 0.01 * max(1, n_sig):
        verdicts["R5"] = "CONFIRMED"
    elif max_arm > 1000:
        verdicts["R5"] = "REFUTED"
    else:
        verdicts["R5"] = "NOT CONFIRMED"

    return verdicts


def run_analysis(
    probe_ids: list[str],
    probe_to_sym: dict[str, str],
    col_names: list[str],
    meta: dict[str, tuple[str, str]],
    probe_mat: np.ndarray,
    *,
    input_hashes: dict[str, str],
    dropped_incomplete_probes: list[str] | None = None,
    n_perms: int = N_PERMS,
    n_panels: int = N_PANELS,
    n_global_perms: int = N_GLOBAL_PERMS,
    feas_draws: int = 200,
    seed: int = SEED,
) -> dict[str, Any]:
    col2i = {c: i for i, c in enumerate(col_names)}

    # Organize indices by group & sample type, and build paired patient lists
    ctrl_cols = sorted(c for c, (grp, st) in meta.items() if st == "control group")
    ctrl_idx = [col2i[c] for c in ctrl_cols]

    pairs: dict[str, list[tuple[str, int, int]]] = {}
    bl_by_grp: dict[str, list[int]] = {}
    for grp in ("1LIO", "CHTIO", "2LIO"):
        bl_map = {c: col2i[c] for c, (g, st) in meta.items() if g == grp and st == "baseline"}
        fu_map = {c.replace("+4", ""): col2i[c] for c, (g, st) in meta.items() if g == grp and st == "follow-up"}
        common = sorted(set(bl_map) & set(fu_map))
        pairs[grp] = [(pid, bl_map[pid], fu_map[pid]) for pid in common]
        bl_by_grp[grp] = [bl_map[pid] for pid in sorted(bl_map)]

    bl_1l_idx = bl_by_grp["1LIO"] + bl_by_grp["CHTIO"]

    # Collapse single-symbol probes to unique gene matrix (mean across mapped probes)
    sym_to_rows: dict[str, list[int]] = {}
    for r_i, pid in enumerate(probe_ids):
        sym = probe_to_sym.get(pid)
        if sym:
            sym_to_rows.setdefault(sym, []).append(r_i)
    genes = sorted(sym_to_rows.keys())
    g2i = {g: i for i, g in enumerate(genes)}
    missing = [g for g in PANEL_10 if g not in g2i]
    if missing:
        raise ValueError(f"Missing required panel genes: {missing}")

    G_mat = np.empty((len(genes), probe_mat.shape[1]), dtype=np.float64)
    for i, g in enumerate(genes):
        rows = sym_to_rows[g]
        G_mat[i] = probe_mat[rows].mean(axis=0) if len(rows) > 1 else probe_mat[rows[0]]

    target_idx = [g2i[g] for g in PANEL_10]
    t_set = set(target_idx)
    non_target_idx = np.array([i for i in range(len(genes)) if i not in t_set], dtype=np.int64)
    ctrl_mean = G_mat[:, ctrl_idx].mean(axis=1)

    feas = control_only_feasibility(
        G_mat[:, ctrl_idx], ctrl_mean, target_idx, non_target_idx, seed=seed, n_draws=feas_draws
    )
    rng = np.random.default_rng(seed)

    # R1: Baseline 1L NSCLC vs controls (ctrl - BL_1L > 0)
    r1_gene_diffs = G_mat[:, ctrl_idx].mean(axis=1) - G_mat[:, bl_1l_idx].mean(axis=1)
    r1_scores_ctrl = G_mat[target_idx][:, ctrl_idx].mean(axis=0)
    r1_scores_bl1l = G_mat[target_idx][:, bl_1l_idx].mean(axis=0)
    r1_comp = float(r1_scores_ctrl.mean() - r1_scores_bl1l.mean())
    r1_perm = unpaired_perm_test(r1_scores_ctrl, r1_scores_bl1l, rng, n_perms=n_perms)
    r1_panel = matched_panel_test(r1_gene_diffs, ctrl_mean, target_idx, non_target_idx, r1_comp, rng, n_panels=n_panels)
    r1_per_gene = {}
    r1_raw_p = []
    for g in PANEL_10:
        gi = g2i[g]
        d = float(G_mat[gi, bl_1l_idx].mean() - G_mat[gi, ctrl_idx].mean())
        pv = safe_mwu_two_sided(G_mat[gi, bl_1l_idx], G_mat[gi, ctrl_idx])
        r1_per_gene[g] = {"bl1l_minus_ctrl": d, "mwu_p": pv, "lower_in_nsclc": bool(d < 0)}
        r1_raw_p.append(pv)
    for g, q in zip(PANEL_10, bh_adjust_vec(np.array(r1_raw_p))):
        r1_per_gene[g]["bh_q_10genes"] = float(q)

    # Paired delta matrices (4C - BL) per arm
    arm_deltas: dict[str, np.ndarray] = {}
    probe_deltas: dict[str, np.ndarray] = {}
    for grp in ("1LIO", "CHTIO", "2LIO"):
        bl_i = [x[1] for x in pairs[grp]]
        fu_i = [x[2] for x in pairs[grp]]
        arm_deltas[grp] = G_mat[:, fu_i] - G_mat[:, bl_i]
        probe_deltas[grp] = probe_mat[:, fu_i] - probe_mat[:, bl_i]

    def build_paired_claim(grp: str, sign: float) -> dict[str, Any]:
        D = sign * arm_deltas[grp]  # positive = matches claimed direction
        gene_diffs = D.mean(axis=1)
        pat_scores = D[target_idx, :].mean(axis=0)
        comp = float(pat_scores.mean())
        perm = paired_signflip_perm_test(pat_scores, rng, n_perms=n_perms)
        panel = matched_panel_test(gene_diffs, ctrl_mean, target_idx, non_target_idx, comp, rng, n_panels=n_panels)
        pg = {}
        raw_p = []
        for g in PANEL_10:
            gi = g2i[g]
            raw_d = arm_deltas[grp][gi]
            pv = safe_wilcoxon_paired(raw_d)
            pg[g] = {
                "mean_4c_minus_bl": float(raw_d.mean()),
                "median_4c_minus_bl": float(np.median(raw_d)),
                "wilcoxon_p": pv,
                "matches_direction": bool(sign * raw_d.mean() > 0),
            }
            raw_p.append(pv)
        for g, q in zip(PANEL_10, bh_adjust_vec(np.array(raw_p))):
            pg[g]["bh_q_10genes"] = float(q)
        return {
            "arm": grp,
            "n_pairs": int(D.shape[1]),
            "composite": comp,
            "n_direction_matched": int(sum(1 for g in PANEL_10 if pg[g]["matches_direction"])),
            "perm": perm,
            "matched_panel": panel,
            "per_gene": pg,
        }

    r3a = build_paired_claim("1LIO", +1.0)
    r3b = build_paired_claim("CHTIO", -1.0)
    r4 = build_paired_claim("2LIO", +1.0)

    # R3c: 1LIO vs CHTIO interaction (delta_1LIO - delta_CHTIO > 0)
    d1_pat = arm_deltas["1LIO"][target_idx, :].mean(axis=0)
    dc_pat = arm_deltas["CHTIO"][target_idx, :].mean(axis=0)
    r3c_comp = float(d1_pat.mean() - dc_pat.mean())
    r3c_gene_diffs = arm_deltas["1LIO"].mean(axis=1) - arm_deltas["CHTIO"].mean(axis=1)
    r3c_perm = unpaired_perm_test(d1_pat, dc_pat, rng, n_perms=n_perms)
    r3c_panel = matched_panel_test(r3c_gene_diffs, ctrl_mean, target_idx, non_target_idx, r3c_comp, rng, n_panels=n_panels)
    r3c_per_gene = {}
    for g in PANEL_10:
        gi = g2i[g]
        diff_g = float(arm_deltas["1LIO"][gi].mean() - arm_deltas["CHTIO"][gi].mean())
        pv = safe_mwu_two_sided(arm_deltas["1LIO"][gi], arm_deltas["CHTIO"][gi])
        r3c_per_gene[g] = {"delta_1lio_minus_chtio": diff_g, "mwu_p": pv, "positive_interaction": bool(diff_g > 0)}

    # R2: Global baseline deregulation asymmetry across all probes (BL_1L vs ctrl)
    diff_r2, p_r2 = vec_mwu_pvals(probe_mat[:, bl_1l_idx], probe_mat[:, ctrl_idx])
    q_r2 = bh_adjust_vec(p_r2)
    fdr010_up = int(np.sum((q_r2 < 0.10) & (diff_r2 > 0)))
    fdr010_dn = int(np.sum((q_r2 < 0.10) & (diff_r2 < 0)))
    fdr005_up = int(np.sum((q_r2 < 0.05) & (diff_r2 > 0)))
    fdr005_dn = int(np.sum((q_r2 < 0.05) & (diff_r2 < 0)))
    fdr001_up = int(np.sum((q_r2 < 0.01) & (diff_r2 > 0)))
    fdr001_dn = int(np.sum((q_r2 < 0.01) & (diff_r2 < 0)))
    obs_tot_r2 = fdr010_up + fdr010_dn

    # Global label permutation ceiling for R2
    pool_r2 = probe_mat[:, bl_1l_idx + ctrl_idx]
    n_bl1l = len(bl_1l_idx)
    n_r2_tot = pool_r2.shape[1]
    null_r2_counts = np.empty(n_global_perms, dtype=np.int64)
    for b in range(n_global_perms):
        perm_idx = rng.permutation(n_r2_tot)
        _, pp = vec_mwu_pvals(pool_r2[:, perm_idx[:n_bl1l]], pool_r2[:, perm_idx[n_bl1l:]])
        qp = bh_adjust_vec(pp)
        null_r2_counts[b] = int(np.sum(qp < 0.10))
    r2_perm_p = float((1 + int(np.sum(null_r2_counts >= obs_tot_r2))) / (n_global_perms + 1))

    # R5: Longitudinal quiescence across all probes per arm
    r5_block: dict[str, Any] = {}
    for grp in ("1LIO", "CHTIO", "2LIO"):
        d_arm, p_arm = vec_paired_wilcoxon_pvals(probe_deltas[grp])
        q_arm = bh_adjust_vec(p_arm)
        r5_block[grp] = {
            "n_pairs": int(probe_deltas[grp].shape[1]),
            "fdr_010_up": int(np.sum((q_arm < 0.10) & (d_arm > 0))),
            "fdr_010_down": int(np.sum((q_arm < 0.10) & (d_arm < 0))),
            "fdr_010_total": int(np.sum(q_arm < 0.10)),
            "fdr_005_total": int(np.sum(q_arm < 0.05)),
            "fdr_001_total": int(np.sum(q_arm < 0.01)),
            "nominal_p005_total": int(np.sum(p_arm < 0.05)),
        }

    metrics: dict[str, Any] = {
        "control_only_feasibility": feas,
        "R1_baseline_immune_depression": {
            "n_bl1l": len(bl_1l_idx),
            "n_ctrl": len(ctrl_idx),
            "composite": r1_comp,
            "n_direction_matched": int(sum(1 for g in PANEL_10 if r1_per_gene[g]["lower_in_nsclc"])),
            "perm": r1_perm,
            "matched_panel": r1_panel,
            "per_gene": r1_per_gene,
        },
        "R2_global_baseline_asymmetry": {
            "n_probes": int(probe_mat.shape[0]),
            "n_bl1l": len(bl_1l_idx),
            "n_ctrl": len(ctrl_idx),
            "fdr_010_up": fdr010_up,
            "fdr_010_down": fdr010_dn,
            "fdr_010_total": obs_tot_r2,
            "fdr_005_up": fdr005_up,
            "fdr_005_down": fdr005_dn,
            "fdr_001_up": fdr001_up,
            "fdr_001_down": fdr001_dn,
            "up_share": float(fdr010_up / obs_tot_r2) if obs_tot_r2 > 0 else 0.0,
            "n_global_perms": int(n_global_perms),
            "perm_p": r2_perm_p,
            "perm_p_floor": float(1.0 / (n_global_perms + 1)),
            "perm_null_mean_sig": float(null_r2_counts.mean()),
            "perm_null_max_sig": int(null_r2_counts.max()),
        },
        "R3a_1lio_longitudinal_up": r3a,
        "R3b_chtio_longitudinal_down": r3b,
        "R3c_1lio_vs_chtio_divergence": {
            "n_1lio": len(pairs["1LIO"]),
            "n_chtio": len(pairs["CHTIO"]),
            "composite": r3c_comp,
            "n_direction_matched": int(sum(1 for g in PANEL_10 if r3c_per_gene[g]["positive_interaction"])),
            "perm": r3c_perm,
            "matched_panel": r3c_panel,
            "per_gene": r3c_per_gene,
        },
        "R4_2lio_longitudinal_up": r4,
        "R5_longitudinal_quiescence": r5_block,
    }

    verdicts = evaluate_verdicts(metrics)
    return {
        "study": "Lusky et al., Transl Lung Cancer Res 2026 (PMID 43141254, PMC13834787, GSE305086)",
        "input_hashes": input_hashes,
        "seed": seed,
        "panel_mapped_genes": PANEL_10,
        "panel_absent_genes": MISSING_FROM_MATRIX,
        "sample_counts": {
            "1LIO_pairs": len(pairs["1LIO"]),
            "CHTIO_pairs": len(pairs["CHTIO"]),
            "2LIO_pairs": len(pairs["2LIO"]),
            "controls": len(ctrl_idx),
            "total_samples": len(col_names),
        },
        "feature_counts": {
            "probes_total": int(probe_mat.shape[0]),
            "dropped_incomplete_probes": list(dropped_incomplete_probes or []),
            "unique_single_symbol_genes": len(genes),
            "matched_panel_universe": int(len(non_target_idx)),
        },
        "verdicts": verdicts,
        "metrics": metrics,
    }


def load_real_data(data_dir: pathlib.Path) -> tuple[list[str], dict[str, str], list[str], dict[str, tuple[str, str]], np.ndarray, dict[str, str], list[str]]:
    hashes: dict[str, str] = {}
    paths: dict[str, pathlib.Path] = {}
    for key, (fname, exp_sha) in EXPECTED_FILES.items():
        p = data_dir / fname
        if not p.exists():
            raise FileNotFoundError(f"Missing expected input file: {fname}")
        got = sha256_file(p)
        if got != exp_sha:
            raise ValueError(f"SHA-256 mismatch for {fname}: expected {exp_sha}, got {got}")
        hashes[fname] = got
        paths[key] = p

    # Series matrix metadata
    titles, stypes, groups = [], [], []
    with gzip.open(paths["series"], "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            if line.startswith("!Sample_title"):
                titles = [x.strip('"').split()[0] for x in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith("!Sample_characteristics_ch1"):
                vals = [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
                if vals and vals[0].startswith("sample type:"):
                    stypes = [v.split(":", 1)[1].strip() for v in vals]
                elif vals and vals[0].startswith("group:"):
                    groups = [v.split(":", 1)[1].strip() for v in vals]
            elif line.startswith("!series_matrix_table_begin"):
                break
    meta = {c: (g, st) for c, g, st in zip(titles, groups, stypes)}

    # GPL570 single-symbol mapping
    probe_to_sym: dict[str, str] = {}
    with gzip.open(paths["gpl"], "rt", encoding="utf-8", errors="replace") as f:
        in_tbl = False
        id_i, sym_i = 0, 0
        for line in f:
            if line.startswith("!platform_table_begin"):
                in_tbl = True
                hdr_g = next(f).rstrip("\n").split("\t")
                id_i, sym_i = hdr_g.index("ID"), hdr_g.index("Gene symbol")
                continue
            if line.startswith("!platform_table_end"):
                break
            if in_tbl:
                parts = line.rstrip("\n").split("\t")
                if len(parts) > max(id_i, sym_i):
                    s = parts[sym_i].strip()
                    if s and "///" not in s:
                        probe_to_sym[parts[id_i]] = s

    # Expression matrix (drop any truncated/incomplete rows with empty numeric fields)
    probe_ids: list[str] = []
    rows: list[list[float]] = []
    dropped: list[str] = []
    with gzip.open(paths["matrix"], "rt", encoding="utf-8", errors="replace") as f:
        r = csv.reader(f, delimiter=";")
        col_names = next(r)[1:]
        n_cols = len(col_names)
        for row in r:
            if not row:
                continue
            if len(row) != n_cols + 1 or any(x.strip() == "" for x in row[1:]):
                dropped.append(row[0])
                continue
            probe_ids.append(row[0])
            rows.append([float(x) for x in row[1:]])
    return probe_ids, probe_to_sym, col_names, meta, np.array(rows, dtype=np.float64), hashes, dropped


def _make_synth(
    rng: np.random.Generator,
    *,
    r1_shift: float = -0.8,
    r3a_shift: float = +0.5,
    r3b_shift: float = -0.5,
    r4_shift: float = +0.5,
    n_bg: int = 240,
) -> tuple[list[str], dict[str, str], list[str], dict[str, tuple[str, str]], np.ndarray]:
    genes = PANEL_10 + [f"BgGene_{i}" for i in range(n_bg)]
    probe_ids = [f"P_{g}" for g in genes]
    probe_to_sym = {f"P_{g}": g for g in genes}
    col_names: list[str] = []
    meta: dict[str, tuple[str, str]] = {}
    specs = [("1LIO", 12), ("CHTIO", 12), ("2LIO", 12)]
    for grp, n_p in specs:
        for i in range(1, n_p + 1):
            c_bl = f"{grp}_P{i}"
            c_fu = f"{grp}_P{i}+4"
            col_names.extend([c_bl, c_fu])
            meta[c_bl] = (grp, "baseline")
            meta[c_fu] = (grp, "follow-up")
    for i in range(1, 17):
        c = f"R{i}"
        col_names.append(c)
        meta[c] = ("control group", "control group")

    base = rng.uniform(5.0, 10.0, size=len(genes))
    mat = base[:, None] + rng.normal(0.0, 0.15, size=(len(genes), len(col_names)))
    c2i = {c: i for i, c in enumerate(col_names)}

    # Apply shifts to panel genes (indices 0..9)
    for grp, n_p in specs:
        for i in range(1, n_p + 1):
            bi = c2i[f"{grp}_P{i}"]
            fi = c2i[f"{grp}_P{i}+4"]
            # Shared patient random effect
            pat_eff = rng.normal(0.0, 0.10, size=len(genes))
            mat[:, bi] += pat_eff
            mat[:, fi] += pat_eff
            if grp in ("1LIO", "CHTIO"):
                mat[:10, bi] += r1_shift
            if grp == "1LIO":
                mat[:10, fi] = mat[:10, bi] + r3a_shift + rng.normal(0.0, 0.12, size=10)
            elif grp == "CHTIO":
                mat[:10, fi] = mat[:10, bi] + r3b_shift + rng.normal(0.0, 0.12, size=10)
            elif grp == "2LIO":
                mat[:10, fi] = mat[:10, bi] + r4_shift + rng.normal(0.0, 0.12, size=10)

    return probe_ids, probe_to_sym, col_names, meta, mat


def selftest() -> int:
    """Assert EVERY claim ID (R1, R2, R3a, R3b, R3c, R4, R5) and EVERY verdict word (IM-03 / 19-15)."""
    checks: list[tuple[str, bool]] = []
    rng = np.random.default_rng(20261214)

    # 1. Positive scenario for panel claims + R5 quiescence
    p_ids, p2s, cols, meta, mat = _make_synth(rng, r1_shift=-0.8, r3a_shift=+0.5, r3b_shift=-0.5, r4_shift=+0.5)
    res_pos = run_analysis(p_ids, p2s, cols, meta, mat, input_hashes={"synth": "0"}, n_perms=300, n_panels=300, n_global_perms=20, feas_draws=40, seed=101)
    vp = res_pos["verdicts"]
    for cid in ("R1", "R3a", "R3b", "R3c", "R4"):
        checks.append((f"positive fixture {cid} == CONFIRMED (got {vp[cid]})", vp[cid] == "CONFIRMED"))

    # 2. Opposite / refuted scenario
    p2, p2s2, c2, m2, mat2 = _make_synth(rng, r1_shift=+0.8, r3a_shift=-0.5, r3b_shift=+0.5, r4_shift=-0.5)
    res_ref = run_analysis(p2, p2s2, c2, m2, mat2, input_hashes={"synth": "0"}, n_perms=300, n_panels=300, n_global_perms=20, feas_draws=40, seed=102)
    vr = res_ref["verdicts"]
    for cid in ("R1", "R3a", "R3b", "R3c", "R4"):
        checks.append((f"refuted fixture {cid} == REFUTED (got {vr[cid]})", vr[cid] == "REFUTED"))

    # 3. Direct evaluate_verdicts coverage of R2, R5, NOT CONFIRMED, and INCONCLUSIVE
    m_all = json.loads(json.dumps(res_pos["metrics"]))
    m_all["R2_global_baseline_asymmetry"].update({"fdr_010_total": 12000, "fdr_010_up": 8000, "fdr_010_down": 4000, "perm_p": 0.01})
    m_all["R5_longitudinal_quiescence"]["1LIO"]["fdr_010_total"] = 0
    m_all["R5_longitudinal_quiescence"]["CHTIO"]["fdr_010_total"] = 1
    m_all["R5_longitudinal_quiescence"]["2LIO"]["fdr_010_total"] = 1
    v_full = evaluate_verdicts(m_all)
    checks.append((f"R2 CONFIRMED on >=5000 & up>down (got {v_full['R2']})", v_full["R2"] == "CONFIRMED"))
    checks.append((f"R5 CONFIRMED on quiescence (got {v_full['R5']})", v_full["R5"] == "CONFIRMED"))

    m_nc = json.loads(json.dumps(m_all))
    m_nc["R1_baseline_immune_depression"]["composite"] = 0.05
    m_nc["R3a_1lio_longitudinal_up"]["composite"] = 0.05
    m_nc["R3b_chtio_longitudinal_down"]["composite"] = 0.05
    m_nc["R3c_1lio_vs_chtio_divergence"]["composite"] = 0.05
    m_nc["R4_2lio_longitudinal_up"]["composite"] = 0.05
    m_nc["R2_global_baseline_asymmetry"].update({"fdr_010_total": 2000, "fdr_010_up": 1500, "fdr_010_down": 500})
    m_nc["R5_longitudinal_quiescence"]["1LIO"]["fdr_010_total"] = 200
    v_nc = evaluate_verdicts(m_nc)
    for cid in ("R1", "R2", "R3a", "R3b", "R3c", "R4", "R5"):
        checks.append((f"weak fixture {cid} == NOT CONFIRMED (got {v_nc[cid]})", v_nc[cid] == "NOT CONFIRMED"))

    m_ref25 = json.loads(json.dumps(m_all))
    m_ref25["R2_global_baseline_asymmetry"].update({"fdr_010_total": 10000, "fdr_010_up": 3000, "fdr_010_down": 7000})
    m_ref25["R5_longitudinal_quiescence"]["1LIO"]["fdr_010_total"] = 1500
    v_ref25 = evaluate_verdicts(m_ref25)
    checks.append((f"R2 REFUTED when down>up (got {v_ref25['R2']})", v_ref25["R2"] == "REFUTED"))
    checks.append((f"R5 REFUTED when >1000 longitudinal probes (got {v_ref25['R5']})", v_ref25["R5"] == "REFUTED"))

    m_inc = json.loads(json.dumps(res_ref["metrics"]))
    m_inc["control_only_feasibility"]["plant_0.40"]["full_rule_pass_rate"] = 0.50
    v_inc = evaluate_verdicts(m_inc)
    for cid in ("R1", "R3a", "R3b", "R3c", "R4"):
        checks.append((f"underpowered fixture {cid} == INCONCLUSIVE (got {v_inc[cid]})", v_inc[cid] == "INCONCLUSIVE"))

    # 4. Constant vector handling (11-2) and determinism
    checks.append(("constant MWU p == 1.0", safe_mwu_two_sided(np.ones(10), np.ones(10)) == 1.0))
    checks.append(("zero-delta Wilcoxon p == 1.0", safe_wilcoxon_paired(np.zeros(10)) == 1.0))
    res_pos_2 = run_analysis(p_ids, p2s, cols, meta, mat, input_hashes={"synth": "0"}, n_perms=300, n_panels=300, n_global_perms=20, feas_draws=40, seed=101)
    checks.append(("deterministic JSON equality across repeats", json.dumps(res_pos, sort_keys=True) == json.dumps(res_pos_2, sort_keys=True)))

    passed = sum(1 for _, ok in checks if ok)
    for label, ok in checks:
        print(("PASS " if ok else "FAIL ") + label)
    print(f"\nNSCLC BLOOD ICB REPLAY SELF-TEST: {passed}/{len(checks)} pass")
    return 0 if passed == len(checks) else 1


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Pre-registered replay (Loop 2) of Lusky et al. 2026 (GSE305086).")
    ap.add_argument("--selftest", action="store_true", help="Run synthetic unit & verdict-coverage tests.")
    ap.add_argument("--run", type=str, default="", help="Directory containing GSE305086 input files.")
    ap.add_argument("--out", type=str, default="", help="Output JSON path.")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    if not args.run or not args.out:
        ap.print_help()
        return 2

    p_ids, p2s, cols, meta, mat, hashes, dropped = load_real_data(pathlib.Path(args.run))
    result = run_analysis(p_ids, p2s, cols, meta, mat, input_hashes=hashes, dropped_incomplete_probes=dropped)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print("STUDY:", result["study"])
    print("SAMPLES:", result["sample_counts"])
    print("FEATURES:", result["feature_counts"])
    for cid in ("R1", "R2", "R3a", "R3b", "R3c", "R4", "R5"):
        print(f"VERDICT {cid}: {result['verdicts'][cid]}")
    m = result["metrics"]
    for cid, key in (
        ("R1", "R1_baseline_immune_depression"),
        ("R3a", "R3a_1lio_longitudinal_up"),
        ("R3b", "R3b_chtio_longitudinal_down"),
        ("R3c", "R3c_1lio_vs_chtio_divergence"),
        ("R4", "R4_2lio_longitudinal_up"),
    ):
        b = m[key]
        print(
            f"{cid}: composite={b['composite']:+.4f}, dir={b['n_direction_matched']}/10, "
            f"perm_p={b['perm']['p_perm']:.6f}, panel_p={b['matched_panel']['p_panel']:.6f} "
            f"(null mean={b['matched_panel']['null_mean']:+.4f}, q95={b['matched_panel']['null_q95']:+.4f})"
        )
    r2 = m["R2_global_baseline_asymmetry"]
    print(
        f"R2 global BL vs ctrl (FDR<0.10): total={r2['fdr_010_total']} "
        f"(up={r2['fdr_010_up']}, down={r2['fdr_010_down']}, up_share={r2['up_share']:.4f}), "
        f"perm_p={r2['perm_p']:.6f} (null mean={r2['perm_null_mean_sig']:.1f}, max={r2['perm_null_max_sig']})"
    )
    r5 = m["R5_longitudinal_quiescence"]
    for grp in ("1LIO", "CHTIO", "2LIO"):
        g = r5[grp]
        print(f"R5 {grp} (4C vs BL, n={g['n_pairs']} pairs): FDR<0.10 total={g['fdr_010_total']} (up={g['fdr_010_up']}, down={g['fdr_010_down']}), nominal p<0.05={g['nominal_p005_total']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
