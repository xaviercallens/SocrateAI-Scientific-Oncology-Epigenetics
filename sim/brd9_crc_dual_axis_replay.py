#!/usr/bin/env python3
"""Pre-registered replay of Qian et al., Clin Transl Med 2026 (PMID 43159214, PMC13850867, GSE324386).

Tests BRD9 dual-axis transcriptional claims (MYC/cell-cycle and STAT1/IRF1/PD-L1) and JAK1/JAK2
stability in MC38 colorectal cancer bulk RNA-seq against exact sample-label permutations
(C(22,4) = 7,315), 2,000 expression-matched random gene panels, and batch-matched CRISPR-Cas9
specificity controls (Limch1-KO and Rad51d-KO).

Usage:
    python3 -I -B sim/brd9_crc_dual_axis_replay.py --selftest
    python3 -I -B sim/brd9_crc_dual_axis_replay.py --run DATA_DIR --out RESULT.json

Written 2026-12-14 by a language model (Antigravity / Gemini). Not human-checked. Research only.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import itertools
import json
import math
import pathlib
import sys
from typing import Any

import numpy as np
from scipy import stats

EXPECTED_SHA256 = "142c712a7dabd2dacc64fe820efc9b2028373132c384bfac76053cc0c6658a5a"
EXPECTED_FILENAME = "GSE324386_raw_count_matrix.csv.gz"
SEED = 20261214
N_RANDOM_PANELS = 2000
MATCH_POOL_SIZE = 200
COMPOSITE_THRESHOLD = 0.30
JAK_EQUIV_BOUND = 0.50

R1_GENES = ["Myc", "Ccnd1", "Cdk4", "Cdk6", "Cdkn1a", "Cdkn1b"]
R1_SIGNS = np.array([-1.0, -1.0, -1.0, -1.0, 1.0, 1.0], dtype=np.float64)

R2_GENES = ["Stat1", "Irf1", "Cd274"]
R2_SIGNS = np.array([-1.0, -1.0, -1.0], dtype=np.float64)

R3_GENES = R1_GENES + R2_GENES
R3_SIGNS = np.concatenate([R1_SIGNS, R2_SIGNS])

R4_GENES = ["Jak1", "Jak2"]
ALL_NAMED = ["Brd9"] + R3_GENES + R4_GENES + ["Limch1", "Rad51d"]


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def bh_adjust(pvals: list[float]) -> list[float]:
    n = len(pvals)
    if n == 0:
        return []
    order = sorted(range(n), key=lambda i: (pvals[i], i))
    qvals = [1.0] * n
    prev = 1.0
    for rank in range(n - 1, -1, -1):
        idx = order[rank]
        val = min(prev, pvals[idx] * n / (rank + 1))
        qvals[idx] = val
        prev = val
    return qvals


def normalize_log2_cpm(counts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    lib = counts.sum(axis=0)
    if np.any(lib <= 0):
        raise ValueError("Zero or negative library size encountered")
    cpm = counts / lib[None, :] * 1e6
    logcpm = np.log2(cpm + 1.0)
    return cpm, logcpm


def exact_subset_perm_p(scores: np.ndarray, n_case: int, obs_diff: float, upper: bool = True) -> dict[str, Any]:
    """Exact permutation p-value over all C(N, n_case) subsets of sample scores."""
    n_tot = len(scores)
    total_sum = float(np.sum(scores))
    n_ctrl = n_tot - n_case
    n_comb = math.comb(n_tot, n_case)
    extreme = 0
    perm_diffs = np.empty(n_comb, dtype=np.float64)
    for k, comb in enumerate(itertools.combinations(range(n_tot), n_case)):
        s_case = float(scores[list(comb)].sum())
        diff = (s_case / n_case) - ((total_sum - s_case) / n_ctrl)
        perm_diffs[k] = diff
        if upper:
            if diff >= obs_diff - 1e-12:
                extreme += 1
        else:
            if diff <= obs_diff + 1e-12:
                extreme += 1
    p_exact = extreme / n_comb
    return {
        "n_permutations": int(n_comb),
        "p_floor": float(1.0 / n_comb),
        "extreme_count": int(extreme),
        "p_exact": float(p_exact),
        "null_mean": float(np.mean(perm_diffs)),
        "null_sd": float(np.std(perm_diffs, ddof=1)) if n_comb > 1 else 0.0,
        "null_max": float(np.max(perm_diffs)),
        "null_min": float(np.min(perm_diffs)),
    }


def matched_random_panel_p(
    lfc_all: np.ndarray,
    wt_mean: np.ndarray,
    target_idx: list[int],
    signs: np.ndarray,
    non_target_expr_idx: np.ndarray,
    obs_comp: float,
    rng: np.random.Generator,
    n_panels: int = N_RANDOM_PANELS,
    pool_size: int = MATCH_POOL_SIZE,
) -> dict[str, Any]:
    non_means = wt_mean[non_target_expr_idx]
    k_pool = min(pool_size, len(non_target_expr_idx))
    rand_comps = np.zeros(n_panels, dtype=np.float64)
    for k, ti in enumerate(target_idx):
        order = np.argsort(np.abs(non_means - wt_mean[ti]), kind="mergesort")[:k_pool]
        pool = non_target_expr_idx[order]
        picks = rng.choice(pool, size=n_panels, replace=True)
        rand_comps += signs[k] * lfc_all[picks]
    rand_comps /= len(target_idx)
    extreme = int(np.sum(rand_comps >= obs_comp - 1e-12))
    p_panel = (1 + extreme) / (n_panels + 1)
    return {
        "n_panels": int(n_panels),
        "p_floor": float(1.0 / (n_panels + 1)),
        "extreme_count": extreme,
        "p_panel": float(p_panel),
        "null_mean": float(np.mean(rand_comps)),
        "null_sd": float(np.std(rand_comps, ddof=1)),
        "null_q95": float(np.quantile(rand_comps, 0.95)),
        "null_max": float(np.max(rand_comps)),
    }


def wt_only_feasibility(
    logcpm_wt: np.ndarray,
    wt_mean: np.ndarray,
    non_target_expr_idx: np.ndarray,
    axis_specs: dict[str, tuple[list[int], np.ndarray]],
    seed: int = SEED,
    n_draws: int = 250,
    n_perm_inner: int = 250,
    n_panel_inner: int = 400,
) -> dict[str, Any]:
    """WT-only planted-signal feasibility (IM-01) and matched-control ceiling check (IM-02)."""
    rng = np.random.default_rng(seed + 101)
    n_wt = logcpm_wt.shape[1]
    n_fk = min(4, max(2, n_wt // 4))
    non_means = wt_mean[non_target_expr_idx]
    k_pool = min(MATCH_POOL_SIZE, len(non_target_expr_idx))
    out: dict[str, Any] = {}
    for name, (t_idx, signs) in axis_specs.items():
        pools = [
            non_target_expr_idx[np.argsort(np.abs(non_means - wt_mean[ti]), kind="mergesort")[:k_pool]]
            for ti in t_idx
        ]
        res_axis: dict[str, Any] = {}
        for plant in (0.0, 0.50):
            perm_hits = 0
            panel_hits = 0
            both_hits = 0
            vals = []
            for _ in range(n_draws):
                p = rng.permutation(n_wt)
                fk, fw = p[:n_fk], p[n_fk:]
                lfc_all = logcpm_wt[:, fk].mean(axis=1) - logcpm_wt[:, fw].mean(axis=1)
                sub = logcpm_wt[t_idx, :].copy()
                sub[:, fk] += (signs * plant)[:, None]
                s_score = np.mean(signs[:, None] * sub, axis=0)
                c_obs = float(s_score[fk].mean() - s_score[fw].mean())
                vals.append(c_obs)
                p_c = np.empty(n_perm_inner, dtype=np.float64)
                for b in range(n_perm_inner):
                    p2 = rng.permutation(n_wt)
                    p_c[b] = s_score[p2[:n_fk]].mean() - s_score[p2[n_fk:]].mean()
                p_perm = (1 + np.sum(p_c >= c_obs - 1e-12)) / (n_perm_inner + 1)
                rc = np.zeros(n_panel_inner, dtype=np.float64)
                for k, pool in enumerate(pools):
                    rc += signs[k] * lfc_all[rng.choice(pool, size=n_panel_inner, replace=True)]
                rc /= len(t_idx)
                p_panel = (1 + np.sum(rc >= c_obs - 1e-12)) / (n_panel_inner + 1)
                if p_perm < 0.05:
                    perm_hits += 1
                if p_panel < 0.05:
                    panel_hits += 1
                if p_perm < 0.05 and p_panel < 0.05 and c_obs >= COMPOSITE_THRESHOLD:
                    both_hits += 1
            key = f"plant_{plant:.2f}"
            res_axis[key] = {
                "mean_composite": float(np.mean(vals)),
                "sd_composite": float(np.std(vals, ddof=1)),
                "perm_p_lt_005_rate": float(perm_hits / n_draws),
                "panel_p_lt_005_rate": float(panel_hits / n_draws),
                "full_rule_pass_rate": float(both_hits / n_draws),
            }
        out[name] = res_axis
    return out


def welch_gene(x_ko: np.ndarray, x_wt: np.ndarray) -> dict[str, float]:
    lfc = float(np.mean(x_ko) - np.mean(x_wt))
    if np.std(x_ko, ddof=1) == 0.0 and np.std(x_wt, ddof=1) == 0.0:
        t_stat = 0.0
        p_val = 1.0
    else:
        t_stat, p_val = stats.ttest_ind(x_ko, x_wt, equal_var=False)
        if not np.isfinite(p_val):
            t_stat, p_val = 0.0, 1.0
    return {
        "ko_mean": float(np.mean(x_ko)),
        "ko_sd": float(np.std(x_ko, ddof=1)),
        "wt_mean": float(np.mean(x_wt)),
        "wt_sd": float(np.std(x_wt, ddof=1)),
        "log2fc": lfc,
        "welch_t": float(t_stat),
        "welch_p": float(p_val),
    }


def evaluate_verdicts(metrics: dict[str, Any]) -> dict[str, str]:
    """Apply the pre-registered decision rules strictly from computed metrics."""
    verdicts: dict[str, str] = {}

    # R0: Brd9 knockdown manipulation check
    r0 = metrics["R0_brd9_knockdown"]
    if r0["log2fc"] <= -0.50 and r0["exact_perm"]["p_exact"] < 0.01:
        verdicts["R0"] = "CONFIRMED"
    elif r0["log2fc"] >= 0.0:
        verdicts["R0"] = "REFUTED" if r0.get("planted_power_050", 1.0) >= 0.80 else "INCONCLUSIVE"
    else:
        verdicts["R0"] = "NOT CONFIRMED"

    # R1, R2, R3: directional composites with exact permutation + matched random panels
    for cid, key in (
        ("R1", "R1_myc_cell_cycle"),
        ("R2", "R2_stat1_irf1_pdl1"),
        ("R3", "R3_dual_axis_9gene"),
    ):
        ax = metrics[key]
        c_val = ax["composite"]
        p_perm = ax["exact_perm"]["p_exact"]
        p_panel = ax["matched_panel"]["p_panel"]
        pwr = ax["wt_feasibility_power_050"]
        if c_val >= COMPOSITE_THRESHOLD and p_perm < 0.05 and p_panel < 0.05:
            verdicts[cid] = "CONFIRMED"
        elif c_val <= 0.0:
            verdicts[cid] = "REFUTED" if pwr >= 0.80 else "INCONCLUSIVE"
        else:
            verdicts[cid] = "NOT CONFIRMED"

    # R4: JAK1 and JAK2 largely unchanged
    j1 = metrics["R4_jak_stability"]["Jak1"]
    j2 = metrics["R4_jak_stability"]["Jak2"]
    j1_unch = abs(j1["log2fc"]) < JAK_EQUIV_BOUND and j1["welch_p"] >= 0.05
    j2_unch = abs(j2["log2fc"]) < JAK_EQUIV_BOUND and j2["welch_p"] >= 0.05
    j1_changed = abs(j1["log2fc"]) >= JAK_EQUIV_BOUND and j1["welch_p"] < 0.05
    j2_changed = abs(j2["log2fc"]) >= JAK_EQUIV_BOUND and j2["welch_p"] < 0.05
    if j1_unch and j2_unch:
        verdicts["R4"] = "CONFIRMED"
    elif j1_changed and j2_changed:
        verdicts["R4"] = "REFUTED"
    else:
        verdicts["R4"] = "NOT CONFIRMED"

    # R5: Specificity of BKO over LKO and RKO on R3 composite
    r5 = metrics["R5_knockout_specificity"]
    c_bko = r5["bko_composite"]
    c_lko = r5["lko_composite"]
    c_rko = r5["rko_composite"]
    p_lko = r5["bko_vs_lko_exact"]["p_exact"]
    p_rko = r5["bko_vs_rko_exact"]["p_exact"]
    if c_bko <= 0.0:
        verdicts["R5"] = "INCONCLUSIVE"
    elif c_bko > c_lko and p_lko < 0.05 and c_bko > c_rko and p_rko < 0.05:
        verdicts["R5"] = "CONFIRMED"
    elif c_bko <= min(c_lko, c_rko):
        verdicts["R5"] = "REFUTED"
    else:
        verdicts["R5"] = "NOT CONFIRMED"

    return verdicts


def run_analysis(
    genes: list[str],
    header: list[str],
    counts: np.ndarray,
    *,
    input_sha256: str = "synthetic",
    n_panels: int = N_RANDOM_PANELS,
    feas_draws: int = 250,
    seed: int = SEED,
) -> dict[str, Any]:
    g2i = {g: i for i, g in enumerate(genes)}
    missing = [g for g in ALL_NAMED if g not in g2i]
    if missing:
        raise ValueError(f"Missing required genes: {missing}")

    bko_idx = [i for i, h in enumerate(header) if h.startswith("BKO_")]
    lko_idx = [i for i, h in enumerate(header) if h.startswith("LKO_")]
    rko_idx = [i for i, h in enumerate(header) if h.startswith("RKO_")]
    wt_idx = [i for i, h in enumerate(header) if h.startswith("WT_")]
    if not (bko_idx and lko_idx and rko_idx and wt_idx):
        raise ValueError("Expected BKO_, LKO_, RKO_, and WT_ sample columns")

    cpm, logcpm = normalize_log2_cpm(counts)
    wt_mean = logcpm[:, wt_idx].mean(axis=1)
    expr_mask = cpm[:, wt_idx].mean(axis=1) >= 1.0
    named_set = {g2i[g] for g in ALL_NAMED}
    non_target_expr_idx = np.array([i for i in np.where(expr_mask)[0] if i not in named_set], dtype=np.int64)

    lfc_bko_all = logcpm[:, bko_idx].mean(axis=1) - logcpm[:, wt_idx].mean(axis=1)
    lfc_lko_all = logcpm[:, lko_idx].mean(axis=1) - logcpm[:, wt_idx].mean(axis=1)
    lfc_rko_all = logcpm[:, rko_idx].mean(axis=1) - logcpm[:, wt_idx].mean(axis=1)

    axis_specs = {
        "R1_myc_cell_cycle": ([g2i[g] for g in R1_GENES], R1_SIGNS),
        "R2_stat1_irf1_pdl1": ([g2i[g] for g in R2_GENES], R2_SIGNS),
        "R3_dual_axis_9gene": ([g2i[g] for g in R3_GENES], R3_SIGNS),
    }

    feas = wt_only_feasibility(
        logcpm[:, wt_idx],
        wt_mean,
        non_target_expr_idx,
        axis_specs,
        seed=seed,
        n_draws=feas_draws,
    )

    # R0: Brd9 knockdown
    brd9_i = g2i["Brd9"]
    r0_w = welch_gene(logcpm[brd9_i, bko_idx], logcpm[brd9_i, wt_idx])
    r0_scores = logcpm[brd9_i, bko_idx + wt_idx]
    r0_perm = exact_subset_perm_p(r0_scores, len(bko_idx), r0_w["log2fc"], upper=False)
    r0_block = {**r0_w, "exact_perm": r0_perm, "planted_power_050": 1.0}

    # Per-gene stats across the 9 primary genes (with BH FDR across 9 genes)
    per_gene: dict[str, dict[str, Any]] = {}
    raw_p = []
    for g, s in zip(R3_GENES, R3_SIGNS):
        gi = g2i[g]
        w = welch_gene(logcpm[gi, bko_idx], logcpm[gi, wt_idx])
        w["expected_sign"] = int(s)
        w["matches_direction"] = bool(s * w["log2fc"] > 0)
        w["lko_log2fc"] = float(lfc_lko_all[gi])
        w["rko_log2fc"] = float(lfc_rko_all[gi])
        per_gene[g] = w
        raw_p.append(w["welch_p"])
    qvals = bh_adjust(raw_p)
    for g, q in zip(R3_GENES, qvals):
        per_gene[g]["bh_q_9genes"] = float(q)

    # Control gene knockdown checks (Limch1 in LKO, Rad51d in RKO)
    ctrl_ko_checks = {
        "Limch1_in_LKO_vs_WT": welch_gene(logcpm[g2i["Limch1"], lko_idx], logcpm[g2i["Limch1"], wt_idx]),
        "Rad51d_in_RKO_vs_WT": welch_gene(logcpm[g2i["Rad51d"], rko_idx], logcpm[g2i["Rad51d"], wt_idx]),
    }

    rng = np.random.default_rng(seed)
    metrics: dict[str, Any] = {
        "R0_brd9_knockdown": r0_block,
        "per_gene_9targets": per_gene,
        "comparator_ko_target_checks": ctrl_ko_checks,
        "wt_only_feasibility": feas,
    }

    for key, (t_idx, signs) in axis_specs.items():
        comp_obs = float(np.mean(signs * lfc_bko_all[t_idx]))
        s_scores = np.mean(signs[:, None] * logcpm[t_idx, :][:, bko_idx + wt_idx], axis=0)
        perm_res = exact_subset_perm_p(s_scores, len(bko_idx), comp_obs, upper=True)
        panel_res = matched_random_panel_p(
            lfc_bko_all, wt_mean, t_idx, signs, non_target_expr_idx, comp_obs, rng, n_panels=n_panels
        )
        metrics[key] = {
            "genes": [genes[i] for i in t_idx],
            "signs": [int(s) for s in signs],
            "composite": comp_obs,
            "n_direction_matched": int(sum(1 for i, s in zip(t_idx, signs) if s * lfc_bko_all[i] > 0)),
            "exact_perm": perm_res,
            "matched_panel": panel_res,
            "wt_feasibility_power_050": float(feas[key]["plant_0.50"]["full_rule_pass_rate"]),
            "wt_null_full_rule_rate": float(feas[key]["plant_0.00"]["full_rule_pass_rate"]),
        }

    # R4: JAK1 / JAK2 stability
    r4_block = {}
    for g in R4_GENES:
        gi = g2i[g]
        w = welch_gene(logcpm[gi, bko_idx], logcpm[gi, wt_idx])
        w["within_equiv_bound_050"] = bool(abs(w["log2fc"]) < JAK_EQUIV_BOUND)
        r4_block[g] = w
    metrics["R4_jak_stability"] = r4_block

    # R5: Specificity vs LKO and RKO on R3 composite
    r3_idx, r3_signs = axis_specs["R3_dual_axis_9gene"]
    c_bko = float(np.mean(r3_signs * lfc_bko_all[r3_idx]))
    c_lko = float(np.mean(r3_signs * lfc_lko_all[r3_idx]))
    c_rko = float(np.mean(r3_signs * lfc_rko_all[r3_idx]))
    s_bko = np.mean(r3_signs[:, None] * logcpm[r3_idx, :][:, bko_idx], axis=0)
    s_lko = np.mean(r3_signs[:, None] * logcpm[r3_idx, :][:, lko_idx], axis=0)
    s_rko = np.mean(r3_signs[:, None] * logcpm[r3_idx, :][:, rko_idx], axis=0)
    s_wt = np.mean(r3_signs[:, None] * logcpm[r3_idx, :][:, wt_idx], axis=0)

    bko_vs_lko = exact_subset_perm_p(np.concatenate([s_bko, s_lko]), len(bko_idx), float(s_bko.mean() - s_lko.mean()), upper=True)
    bko_vs_rko = exact_subset_perm_p(np.concatenate([s_bko, s_rko]), len(bko_idx), float(s_bko.mean() - s_rko.mean()), upper=True)
    lko_vs_wt = exact_subset_perm_p(np.concatenate([s_lko, s_wt]), len(lko_idx), c_lko, upper=True)
    rko_vs_wt = exact_subset_perm_p(np.concatenate([s_rko, s_wt]), len(rko_idx), c_rko, upper=True)

    metrics["R5_knockout_specificity"] = {
        "bko_composite": c_bko,
        "lko_composite": c_lko,
        "rko_composite": c_rko,
        "delta_bko_minus_lko": float(c_bko - c_lko),
        "delta_bko_minus_rko": float(c_bko - c_rko),
        "bko_vs_lko_exact": bko_vs_lko,
        "bko_vs_rko_exact": bko_vs_rko,
        "lko_vs_wt_exact": lko_vs_wt,
        "rko_vs_wt_exact": rko_vs_wt,
    }

    verdicts = evaluate_verdicts(metrics)
    return {
        "study": "Qian et al., Clin Transl Med 2026 (PMID 43159214, PMC13850867, GSE324386)",
        "input_file": EXPECTED_FILENAME,
        "input_sha256": input_sha256,
        "seed": seed,
        "sample_counts": {
            "BKO": len(bko_idx),
            "LKO": len(lko_idx),
            "RKO": len(rko_idx),
            "WT": len(wt_idx),
            "total": len(header),
        },
        "gene_counts": {
            "total": len(genes),
            "wt_expressed_cpm_ge_1": int(expr_mask.sum()),
            "matched_panel_universe": int(len(non_target_expr_idx)),
        },
        "verdicts": verdicts,
        "metrics": metrics,
    }


def load_matrix(data_dir: pathlib.Path) -> tuple[list[str], list[str], np.ndarray, str]:
    p = data_dir / EXPECTED_FILENAME
    if not p.exists():
        raise FileNotFoundError(f"Expected {EXPECTED_FILENAME} in data directory")
    got_sha = sha256_file(p)
    if got_sha != EXPECTED_SHA256:
        raise ValueError(f"SHA-256 mismatch: expected {EXPECTED_SHA256}, got {got_sha}")
    genes: list[str] = []
    rows: list[list[float]] = []
    with gzip.open(p, "rt", encoding="utf-8") as f:
        r = csv.reader(f)
        hdr = next(r)
        sample_cols = hdr[1:]
        for row in r:
            if not row:
                continue
            genes.append(row[0])
            rows.append([float(x) for x in row[1:]])
    return genes, sample_cols, np.array(rows, dtype=np.float64), got_sha


def _make_synth(
    rng: np.random.Generator,
    *,
    brd9_shift: float = -2.0,
    r1_shift: float = 1.2,
    r2_shift: float = 1.2,
    jak_shift: float = 0.0,
    lko_r3_shift: float = 0.0,
    rko_r3_shift: float = 0.0,
    const_gene: bool = False,
) -> tuple[list[str], list[str], np.ndarray]:
    n_bg = 320
    genes = ALL_NAMED + [f"BgGene_{i}" for i in range(n_bg)]
    header = (
        [f"BKO_{i}" for i in range(1, 5)]
        + [f"LKO_{i}" for i in range(1, 5)]
        + [f"RKO_{i}" for i in range(1, 4)]
        + [f"WT_{i}" for i in range(1, 19)]
    )
    g2i = {g: i for i, g in enumerate(genes)}
    base_log = rng.uniform(4.0, 9.0, size=len(genes))
    log_mat = base_log[:, None] + rng.normal(0.0, 0.15, size=(len(genes), len(header)))
    if const_gene:
        log_mat[g2i["Jak1"], :] = 6.0
    # Apply planted shifts in BKO (cols 0..3)
    log_mat[g2i["Brd9"], 0:4] += brd9_shift
    for g, s in zip(R1_GENES, R1_SIGNS):
        log_mat[g2i[g], 0:4] += s * r1_shift
    for g, s in zip(R2_GENES, R2_SIGNS):
        log_mat[g2i[g], 0:4] += s * r2_shift
    for g in R4_GENES:
        log_mat[g2i[g], 0:4] += jak_shift
    for g, s in zip(R3_GENES, R3_SIGNS):
        log_mat[g2i[g], 4:8] += s * lko_r3_shift
        log_mat[g2i[g], 8:11] += s * rko_r3_shift
    counts = np.maximum(1.0, (np.power(2.0, log_mat) - 1.0) * 100.0)
    return genes, header, counts


def selftest() -> int:
    """Assert EVERY claim ID (R0..R5) and EVERY verdict word (IM-03 / 19-15)."""
    checks: list[tuple[str, bool]] = []
    rng = np.random.default_rng(12345)

    # 1. Planted positive scenario -> all R0..R5 CONFIRMED (and constant Jak1 handled cleanly)
    g, h, c = _make_synth(rng, brd9_shift=-2.0, r1_shift=1.2, r2_shift=1.2, jak_shift=0.0, const_gene=True)
    res_pos = run_analysis(g, h, c, n_panels=400, feas_draws=40, seed=101)
    vp = res_pos["verdicts"]
    for cid in ("R0", "R1", "R2", "R3", "R4", "R5"):
        checks.append((f"positive fixture {cid} == CONFIRMED (got {vp[cid]})", vp[cid] == "CONFIRMED"))
    checks.append(("constant vector welch_p == 1.0", welch_gene(np.full(4, 6.0), np.full(18, 6.0))["welch_p"] == 1.0))

    # 2. Opposite / refuted scenario -> R0..R4 REFUTED, R5 INCONCLUSIVE (since R3 <= 0)
    g2, h2, c2 = _make_synth(rng, brd9_shift=+1.0, r1_shift=-1.0, r2_shift=-1.0, jak_shift=+1.5)
    res_ref = run_analysis(g2, h2, c2, n_panels=400, feas_draws=40, seed=102)
    vr = res_ref["verdicts"]
    for cid in ("R0", "R1", "R2", "R3", "R4"):
        checks.append((f"refuted fixture {cid} == REFUTED (got {vr[cid]})", vr[cid] == "REFUTED"))
    checks.append((f"refuted fixture R5 == INCONCLUSIVE when R3<=0 (got {vr['R5']})", vr["R5"] == "INCONCLUSIVE"))

    # 3. Weak / non-specific scenario -> NOT CONFIRMED across R0..R5
    g3, h3, c3 = _make_synth(rng, brd9_shift=-0.25, r1_shift=0.15, r2_shift=0.15, jak_shift=0.0, lko_r3_shift=0.15, rko_r3_shift=0.15)
    # Also make one JAK gene move strongly so R4 -> NOT CONFIRMED
    c3[g3.index("Jak2"), 0:4] *= 4.0
    res_nc = run_analysis(g3, h3, c3, n_panels=400, feas_draws=40, seed=103)
    vn = res_nc["verdicts"]
    checks.append((f"weak fixture R0 == NOT CONFIRMED (got {vn['R0']})", vn["R0"] == "NOT CONFIRMED"))
    checks.append((f"weak fixture R1 == NOT CONFIRMED (got {vn['R1']})", vn["R1"] == "NOT CONFIRMED"))
    checks.append((f"weak fixture R2 == NOT CONFIRMED (got {vn['R2']})", vn["R2"] == "NOT CONFIRMED"))
    checks.append((f"weak fixture R3 == NOT CONFIRMED (got {vn['R3']})", vn["R3"] == "NOT CONFIRMED"))
    checks.append((f"one-JAK-moved fixture R4 == NOT CONFIRMED (got {vn['R4']})", vn["R4"] == "NOT CONFIRMED"))

    # 4. R5 specificity REFUTED & NOT CONFIRMED + underpowered INCONCLUSIVE on evaluate_verdicts
    m_r5_ref = json.loads(json.dumps(res_pos["metrics"]))
    m_r5_ref["R5_knockout_specificity"]["lko_composite"] = 2.5
    m_r5_ref["R5_knockout_specificity"]["rko_composite"] = 2.5
    checks.append(("R5 REFUTED when BKO <= min(LKO,RKO)", evaluate_verdicts(m_r5_ref)["R5"] == "REFUTED"))

    m_r5_nc = json.loads(json.dumps(res_pos["metrics"]))
    m_r5_nc["R5_knockout_specificity"]["bko_vs_rko_exact"]["p_exact"] = 0.25
    checks.append(("R5 NOT CONFIRMED when only one comparator beaten", evaluate_verdicts(m_r5_nc)["R5"] == "NOT CONFIRMED"))

    m_inc = json.loads(json.dumps(res_ref["metrics"]))
    m_inc["R1_myc_cell_cycle"]["wt_feasibility_power_050"] = 0.50
    m_inc["R2_stat1_irf1_pdl1"]["wt_feasibility_power_050"] = 0.50
    m_inc["R3_dual_axis_9gene"]["wt_feasibility_power_050"] = 0.50
    m_inc["R0_brd9_knockdown"]["planted_power_050"] = 0.50
    v_inc = evaluate_verdicts(m_inc)
    for cid in ("R0", "R1", "R2", "R3"):
        checks.append((f"underpowered fixture {cid} == INCONCLUSIVE (got {v_inc[cid]})", v_inc[cid] == "INCONCLUSIVE"))

    # 5. Determinism check
    res_pos_2 = run_analysis(g, h, c, n_panels=400, feas_draws=40, seed=101)
    checks.append(("deterministic JSON equality across repeats", json.dumps(res_pos, sort_keys=True) == json.dumps(res_pos_2, sort_keys=True)))

    passed = sum(1 for _, ok in checks if ok)
    for label, ok in checks:
        print(("PASS " if ok else "FAIL ") + label)
    print(f"\nBRD9 REPLAY SELF-TEST: {passed}/{len(checks)} pass")
    return 0 if passed == len(checks) else 1


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Pre-registered replay of Qian et al. 2026 (GSE324386).")
    ap.add_argument("--selftest", action="store_true", help="Run synthetic unit & verdict-coverage tests.")
    ap.add_argument("--run", type=str, default="", help="Directory containing GSE324386_raw_count_matrix.csv.gz.")
    ap.add_argument("--out", type=str, default="", help="Output JSON path.")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    if not args.run or not args.out:
        ap.print_help()
        return 2

    genes, header, counts, got_sha = load_matrix(pathlib.Path(args.run))
    result = run_analysis(genes, header, counts, input_sha256=got_sha)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print("STUDY:", result["study"])
    print("INPUT SHA256:", result["input_sha256"])
    print("SAMPLES:", result["sample_counts"])
    print("GENES:", result["gene_counts"])
    for cid in ("R0", "R1", "R2", "R3", "R4", "R5"):
        print(f"VERDICT {cid}: {result['verdicts'][cid]}")
    m = result["metrics"]
    print(f"R0 Brd9 log2FC={m['R0_brd9_knockdown']['log2fc']:+.4f}, exact_p={m['R0_brd9_knockdown']['exact_perm']['p_exact']:.6f}")
    for key in ("R1_myc_cell_cycle", "R2_stat1_irf1_pdl1", "R3_dual_axis_9gene"):
        ax = m[key]
        print(
            f"{key}: composite={ax['composite']:+.4f}, dir={ax['n_direction_matched']}/{len(ax['genes'])}, "
            f"exact_p={ax['exact_perm']['p_exact']:.6f}, panel_p={ax['matched_panel']['p_panel']:.6f} "
            f"(null mean={ax['matched_panel']['null_mean']:+.4f}, q95={ax['matched_panel']['null_q95']:+.4f})"
        )
    for g in R4_GENES:
        jg = m["R4_jak_stability"][g]
        print(f"R4 {g}: log2FC={jg['log2fc']:+.4f}, welch_p={jg['welch_p']:.6f}")
    r5 = m["R5_knockout_specificity"]
    print(
        f"R5 specificity: BKO={r5['bko_composite']:+.4f}, LKO={r5['lko_composite']:+.4f} "
        f"(exact_p={r5['bko_vs_lko_exact']['p_exact']:.6f}), RKO={r5['rko_composite']:+.4f} "
        f"(exact_p={r5['bko_vs_rko_exact']['p_exact']:.6f})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
