#!/usr/bin/env python3
"""Pre-registered replay (Loop 3) of Mahmood, Szyf, Rabbani et al., Transl Oncol 2026 (PMID 43125741, PMC13852938, GSE317591).

Tests siMbd2 knockdown (R0), KCC-07 net upregulation asymmetry (R1), KCC-07 7-gene marker composite
against 2,000 expression-matched random panels and exact C(6,3)=20 permutations (R2), siMbd2 opposite
downregulation asymmetry (R3), continuous genome-wide divergence between KCC-07 and siMbd2 (R4a),
and the Fig. 5D 5-gene exact directional pattern (R4b).

Usage:
    python3 -I -B sim/mbd2_kcc07_breast_replay.py --selftest
    python3 -I -B sim/mbd2_kcc07_breast_replay.py --run DATA_DIR --out RESULT.json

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

EXPECTED_FILENAME = "GSE317591_Genes.RawCounts.csv.gz"
EXPECTED_SHA256 = "57f4ca726716c8eca9e2ccdf518b6474e33e16c2c0495bf84af57425576a90e1"
SEED = 20261214
N_PANELS = 2000
MATCH_POOL_SIZE = 200
PRIOR_DF = 4.0

DMSO_COLS = ["C_1_PyMT_RNA", "C_2_PyMT_RNA", "C_4_PyMT_RNA"]
KCC_COLS = ["KCC_1_PyMT_RNA", "KCC_2_PyMT_RNA", "KCC_4_PyMT_RNA"]
SCR_COLS = ["siRNA_C_1_RNA", "siRNA_C_2_RNA", "siRNA_C_3_RNA"]
SIMBD2_COLS = ["siMBD2_1_RNA", "siMBD2_2_RNA", "siMBD2_3_RNA"]

R2_GENES = ["Polk", "Cdk18", "Plk3", "Xdh", "Cnnm2", "Mx2", "Postn"]
R2_SIGNS = np.array([1.0, 1.0, 1.0, 1.0, 1.0, 1.0, -1.0], dtype=np.float64)

FIG5D_SAME_UP = ["Xdh", "Cnnm2", "Mx2"]
FIG5D_OPPOSITE = ["Hook1", "Mest"]
ALL_NAMED = ["Mbd2", "Plau"] + R2_GENES + FIG5D_OPPOSITE


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def bh_adjust(pvals: np.ndarray) -> np.ndarray:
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


def normalize_log2_cpm(counts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    lib = counts.sum(axis=0)
    if np.any(lib <= 0):
        raise ValueError("Zero or negative library size")
    cpm = counts / lib[None, :] * 1e6
    return cpm, np.log2(cpm + 1.0)


def moderated_t_test(Y_case: np.ndarray, Y_ctrl: np.ndarray, prior_df: float = PRIOR_DF) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Empirical-Bayes moderated two-sample t-test (limma-style pooled variance shrinkage)."""
    na, nb = Y_case.shape[1], Y_ctrl.shape[1]
    df = na + nb - 2
    lfc = Y_case.mean(axis=1) - Y_ctrl.mean(axis=1)
    va = Y_case.var(axis=1, ddof=1)
    vb = Y_ctrl.var(axis=1, ddof=1)
    s2 = ((na - 1) * va + (nb - 1) * vb) / df
    pos = s2[s2 > 1e-12]
    s02 = float(np.median(pos)) if pos.size > 0 else 1e-6
    s2_post = (prior_df * s02 + df * s2) / (prior_df + df)
    se = np.sqrt(s2_post * (1.0 / na + 1.0 / nb))
    t_stat = np.where((va == 0.0) & (vb == 0.0) & (lfc == 0.0), 0.0, lfc / np.maximum(se, 1e-12))
    p = 2.0 * stats.t.sf(np.abs(t_stat), df=prior_df + df)
    p = np.where(np.isfinite(p), p, 1.0)
    q = bh_adjust(p)
    return lfc, t_stat, p, q


def exact_perm_3v3(scores: np.ndarray, n_case: int, obs_diff: float, upper: bool = True) -> dict[str, Any]:
    n_tot = len(scores)
    n_ctrl = n_tot - n_case
    tot = float(scores.sum())
    n_comb = math.comb(n_tot, n_case)
    diffs = np.empty(n_comb, dtype=np.float64)
    extreme = 0
    for k, comb in enumerate(itertools.combinations(range(n_tot), n_case)):
        sc = float(scores[list(comb)].sum())
        d = (sc / n_case) - ((tot - sc) / n_ctrl)
        diffs[k] = d
        if upper:
            if d >= obs_diff - 1e-12:
                extreme += 1
        else:
            if d <= obs_diff + 1e-12:
                extreme += 1
    return {
        "n_permutations": int(n_comb),
        "p_floor": float(1.0 / n_comb),
        "extreme_count": int(extreme),
        "p_exact": float(extreme / n_comb),
        "null_mean": float(diffs.mean()),
        "null_sd": float(diffs.std(ddof=1)) if n_comb > 1 else 0.0,
        "null_max": float(diffs.max()),
    }


def matched_random_panel_p(
    lfc_all: np.ndarray,
    ctrl_mean: np.ndarray,
    target_idx: list[int],
    signs: np.ndarray,
    non_target_expr_idx: np.ndarray,
    obs_comp: float,
    rng: np.random.Generator,
    n_panels: int = N_PANELS,
    pool_size: int = MATCH_POOL_SIZE,
) -> dict[str, Any]:
    non_means = ctrl_mean[non_target_expr_idx]
    k_pool = min(pool_size, len(non_target_expr_idx))
    rand_comps = np.zeros(n_panels, dtype=np.float64)
    for k, ti in enumerate(target_idx):
        order = np.argsort(np.abs(non_means - ctrl_mean[ti]), kind="mergesort")[:k_pool]
        pool = non_target_expr_idx[order]
        rand_comps += signs[k] * lfc_all[rng.choice(pool, size=n_panels, replace=True)]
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
    logcpm_ctrl6: np.ndarray,
    ctrl_mean: np.ndarray,
    expr_mask: np.ndarray,
    r2_idx: list[int],
    non_target_expr_idx: np.ndarray,
    seed: int = SEED,
    n_panels_inner: int = 500,
) -> dict[str, Any]:
    """Control-only feasibility (IM-01) and ceiling check (IM-02) across all 18 balanced mixed-control 3v3 splits."""
    rng = np.random.default_rng(seed + 55)
    mixed = [c for c in itertools.combinations(range(6), 3) if c not in ((0, 1, 2), (3, 4, 5))]
    Y_expr = logcpm_ctrl6[expr_mask]
    deg_counts = []
    for comb in mixed:
        other = [i for i in range(6) if i not in comb]
        lfc_n, _, _, q_n = moderated_t_test(Y_expr[:, list(comb)], Y_expr[:, other])
        deg_counts.append(int(np.sum((q_n < 0.05) & (np.abs(lfc_n) > 0.5))))

    non_means = ctrl_mean[non_target_expr_idx]
    k_pool = min(MATCH_POOL_SIZE, len(non_target_expr_idx))
    pools = [
        non_target_expr_idx[np.argsort(np.abs(non_means - ctrl_mean[ti]), kind="mergesort")[:k_pool]]
        for ti in r2_idx
    ]
    panel_cal: dict[str, Any] = {}
    for plant in (0.0, 0.50):
        hits = 0
        vals = []
        for comb in mixed:
            other = [i for i in range(6) if i not in comb]
            lfc_all = logcpm_ctrl6[:, list(comb)].mean(axis=1) - logcpm_ctrl6[:, other].mean(axis=1)
            obs = float(np.mean(R2_SIGNS * (lfc_all[r2_idx] + R2_SIGNS * plant)))
            vals.append(obs)
            rc = np.zeros(n_panels_inner, dtype=np.float64)
            for k, pool in enumerate(pools):
                rc += R2_SIGNS[k] * lfc_all[rng.choice(pool, size=n_panels_inner, replace=True)]
            rc /= len(r2_idx)
            p_pan = (1 + int(np.sum(rc >= obs - 1e-12))) / (n_panels_inner + 1)
            if p_pan < 0.05 and obs >= 0.30:
                hits += 1
        panel_cal[f"plant_{plant:.2f}"] = {
            "mean_composite": float(np.mean(vals)),
            "sd_composite": float(np.std(vals, ddof=1)),
            "full_rule_pass_rate": float(hits / len(mixed)),
        }
    return {
        "n_mixed_splits": len(mixed),
        "null_deg_mean": float(np.mean(deg_counts)),
        "null_deg_max": int(max(deg_counts)),
        "r2_panel_calibration": panel_cal,
    }


def evaluate_verdicts(metrics: dict[str, Any]) -> dict[str, str]:
    """Apply pre-registered decision rules strictly from computed metrics."""
    verdicts: dict[str, str] = {}

    # R0: siMbd2 knockdown of Mbd2 & Plau
    mbd2 = metrics["R0_simbd2_knockdown"]["Mbd2"]
    plau = metrics["R0_simbd2_knockdown"]["Plau"]
    if mbd2["log2fc"] <= -0.50 and mbd2["mod_q"] < 0.05 and plau["log2fc"] <= -0.35 and plau["mod_p"] < 0.05:
        verdicts["R0"] = "CONFIRMED"
    elif mbd2["log2fc"] >= 0.0:
        verdicts["R0"] = "REFUTED"
    else:
        verdicts["R0"] = "NOT CONFIRMED"

    # R1: KCC-07 upregulation asymmetry
    r1 = metrics["R1_kcc07_up_asymmetry"]
    if r1["n_deg"] >= 200 and r1["up_share"] >= 0.55 and r1["binom_p"] < 0.001:
        verdicts["R1"] = "CONFIRMED"
    elif r1["n_deg"] == 0 or r1["n_up"] < r1["n_down"]:
        verdicts["R1"] = "REFUTED"
    else:
        verdicts["R1"] = "NOT CONFIRMED"

    # R2: KCC-07 7-gene marker composite
    r2 = metrics["R2_kcc07_marker_program"]
    pwr = float(metrics["control_only_feasibility"]["r2_panel_calibration"]["plant_0.50"]["full_rule_pass_rate"])
    if r2["composite"] >= 0.30 and r2["matched_panel"]["p_panel"] < 0.05 and r2["exact_perm"]["p_exact"] <= 0.05:
        verdicts["R2"] = "CONFIRMED"
    elif r2["composite"] <= 0.0:
        verdicts["R2"] = "REFUTED" if pwr >= 0.80 else "INCONCLUSIVE"
    else:
        verdicts["R2"] = "NOT CONFIRMED"

    # R3: siMbd2 opposite downregulation asymmetry
    r3 = metrics["R3_simbd2_down_asymmetry"]
    if r3["n_deg"] < 10:
        verdicts["R3"] = "INCONCLUSIVE"
    elif r3["down_share"] >= 0.55:
        verdicts["R3"] = "CONFIRMED"
    elif r3["n_up"] >= r3["n_down"]:
        verdicts["R3"] = "REFUTED"
    else:
        verdicts["R3"] = "NOT CONFIRMED"

    # R4a: continuous transcriptome-wide divergence between KCC-07 and siMbd2
    rho = metrics["R4a_kcc07_vs_simbd2_divergence"]["spearman_rho"]
    if rho < 0.25:
        verdicts["R4a"] = "CONFIRMED"
    elif rho >= 0.40:
        verdicts["R4a"] = "REFUTED"
    else:
        verdicts["R4a"] = "NOT CONFIRMED"

    # R4b: Fig. 5D 5-gene exact directional pattern
    n_match = metrics["R4b_fig5d_five_gene_pattern"]["n_matched"]
    if n_match == 5:
        verdicts["R4b"] = "CONFIRMED"
    elif n_match <= 2:
        verdicts["R4b"] = "REFUTED"
    else:
        verdicts["R4b"] = "NOT CONFIRMED"

    return verdicts


def run_analysis(
    symbols: list[str],
    sample_cols: list[str],
    counts: np.ndarray,
    *,
    input_sha256: str = "synthetic",
    n_panels: int = N_PANELS,
    seed: int = SEED,
) -> dict[str, Any]:
    c2i = {c: i for i, c in enumerate(sample_cols)}
    dmso_i = [c2i[c] for c in DMSO_COLS]
    kcc_i = [c2i[c] for c in KCC_COLS]
    scr_i = [c2i[c] for c in SCR_COLS]
    simbd2_i = [c2i[c] for c in SIMBD2_COLS]
    ctrl6_i = dmso_i + scr_i

    cpm, logcpm = normalize_log2_cpm(counts)
    ctrl_mean = logcpm[:, ctrl6_i].mean(axis=1)
    expr_mask = cpm[:, ctrl6_i].mean(axis=1) >= 1.0

    # Resolve unique symbol index by highest control mean expression
    sym_to_idx: dict[str, int] = {}
    for i, s in enumerate(symbols):
        if s not in sym_to_idx or ctrl_mean[i] > ctrl_mean[sym_to_idx[s]]:
            sym_to_idx[s] = i
    missing = [g for g in ALL_NAMED if g not in sym_to_idx]
    if missing:
        raise ValueError(f"Missing required genes: {missing}")

    named_idx_set = {sym_to_idx[g] for g in ALL_NAMED}
    expr_idx = np.where(expr_mask)[0]
    non_target_expr_idx = np.array([i for i in expr_idx if i not in named_idx_set], dtype=np.int64)

    # Moderated t-tests across expressed universe (plus all named genes included cleanly)
    test_mask = expr_mask.copy()
    for gi in named_idx_set:
        test_mask[gi] = True
    test_idx = np.where(test_mask)[0]
    row_to_pos = {int(ri): pos for pos, ri in enumerate(test_idx)}

    lfc_kcc_t, t_kcc_t, p_kcc_t, q_kcc_t = moderated_t_test(logcpm[test_idx][:, kcc_i], logcpm[test_idx][:, dmso_i])
    lfc_si_t, t_si_t, p_si_t, q_si_t = moderated_t_test(logcpm[test_idx][:, simbd2_i], logcpm[test_idx][:, scr_i])

    # Expressed-only DEG counts (excluding unexpressed named genes like Mx2 from universe counts)
    expr_in_test = np.array([bool(expr_mask[ri]) for ri in test_idx])
    kcc_up = int(np.sum(expr_in_test & (q_kcc_t < 0.05) & (lfc_kcc_t > 0.50)))
    kcc_dn = int(np.sum(expr_in_test & (q_kcc_t < 0.05) & (lfc_kcc_t < -0.50)))
    kcc_tot = kcc_up + kcc_dn
    kcc_binom_p = float(stats.binomtest(kcc_up, kcc_tot, 0.5).pvalue) if kcc_tot > 0 else 1.0

    si_up = int(np.sum(expr_in_test & (q_si_t < 0.05) & (lfc_si_t > 0.50)))
    si_dn = int(np.sum(expr_in_test & (q_si_t < 0.05) & (lfc_si_t < -0.50)))
    si_tot = si_up + si_dn
    si_binom_p = float(stats.binomtest(si_dn, si_tot, 0.5).pvalue) if si_tot > 0 else 1.0
    si_nom_up = int(np.sum(expr_in_test & (p_si_t < 0.01) & (lfc_si_t > 0.50)))
    si_nom_dn = int(np.sum(expr_in_test & (p_si_t < 0.01) & (lfc_si_t < -0.50)))

    # DEG overlap at FDR < 0.05 & |log2FC| > 0.5
    kcc_deg_mask = expr_in_test & (q_kcc_t < 0.05) & (np.abs(lfc_kcc_t) > 0.50)
    si_deg_mask = expr_in_test & (q_si_t < 0.05) & (np.abs(lfc_si_t) > 0.50)
    both_deg_pos = np.where(kcc_deg_mask & si_deg_mask)[0]
    shared_deg_symbols = sorted(symbols[int(test_idx[pos])] for pos in both_deg_pos)

    # Helper to pull per-gene stats
    def gstats(gene: str, which: str) -> dict[str, float]:
        ri = sym_to_idx[gene]
        pos = row_to_pos[ri]
        if which == "kcc":
            return {
                "log2fc": float(lfc_kcc_t[pos]),
                "mod_t": float(t_kcc_t[pos]),
                "mod_p": float(p_kcc_t[pos]),
                "mod_q": float(q_kcc_t[pos]),
            }
        return {
            "log2fc": float(lfc_si_t[pos]),
            "mod_t": float(t_si_t[pos]),
            "mod_p": float(p_si_t[pos]),
            "mod_q": float(q_si_t[pos]),
        }

    # R0: Mbd2 rank among downregulated genes in siMbd2
    si_down_order = np.argsort(p_si_t)
    mbd2_pos = row_to_pos[sym_to_idx["Mbd2"]]
    mbd2_p_rank = int(np.where(si_down_order == mbd2_pos)[0][0]) + 1
    r0_block = {
        "Mbd2": {**gstats("Mbd2", "si"), "p_rank_genomewide": mbd2_p_rank},
        "Plau": gstats("Plau", "si"),
    }

    # R2: 7-gene KCC-07 marker composite + matched random panels + exact C(6,3)=20 permutation
    r2_idx = [sym_to_idx[g] for g in R2_GENES]
    lfc_kcc_all = logcpm[:, kcc_i].mean(axis=1) - logcpm[:, dmso_i].mean(axis=1)
    r2_comp = float(np.mean(R2_SIGNS * lfc_kcc_all[r2_idx]))
    r2_scores = np.mean(R2_SIGNS[:, None] * logcpm[r2_idx][:, kcc_i + dmso_i], axis=0)
    r2_perm = exact_perm_3v3(r2_scores, len(kcc_i), r2_comp, upper=True)
    rng = np.random.default_rng(seed)
    r2_panel = matched_random_panel_p(
        lfc_kcc_all, ctrl_mean, r2_idx, R2_SIGNS, non_target_expr_idx, r2_comp, rng, n_panels=n_panels
    )
    r2_per_gene = {
        g: {
            **gstats(g, "kcc"),
            "expected_sign": int(s),
            "matches_direction": bool(s * gstats(g, "kcc")["log2fc"] > 0),
        }
        for g, s in zip(R2_GENES, R2_SIGNS)
    }

    # R4a: continuous transcriptome-wide Spearman & Pearson correlation across expressed genes
    rho_sp, p_sp = stats.spearmanr(lfc_kcc_t[expr_in_test], lfc_si_t[expr_in_test])
    r_pe, p_pe = stats.pearsonr(lfc_kcc_t[expr_in_test], lfc_si_t[expr_in_test])
    rho_sp = 0.0 if not np.isfinite(rho_sp) else float(rho_sp)
    r_pe = 0.0 if not np.isfinite(r_pe) else float(r_pe)

    # R4b: Fig. 5D 5-gene directional pattern
    fig5d_genes: dict[str, Any] = {}
    n_5d_match = 0
    for g in FIG5D_SAME_UP:
        gk, gs = gstats(g, "kcc"), gstats(g, "si")
        ok = bool(gk["log2fc"] > 0 and gs["log2fc"] > 0)
        if ok:
            n_5d_match += 1
        fig5d_genes[g] = {"expected": "both_up", "kcc": gk, "simbd2": gs, "matches": ok}
    for g in FIG5D_OPPOSITE:
        gk, gs = gstats(g, "kcc"), gstats(g, "si")
        ok = bool(gk["log2fc"] * gs["log2fc"] < 0)
        if ok:
            n_5d_match += 1
        fig5d_genes[g] = {"expected": "opposite_directions", "kcc": gk, "simbd2": gs, "matches": ok}

    feas = control_only_feasibility(logcpm[:, ctrl6_i], ctrl_mean, expr_mask, r2_idx, non_target_expr_idx, seed=seed)

    metrics: dict[str, Any] = {
        "control_only_feasibility": feas,
        "R0_simbd2_knockdown": r0_block,
        "R1_kcc07_up_asymmetry": {
            "n_deg": kcc_tot,
            "n_up": kcc_up,
            "n_down": kcc_dn,
            "up_share": float(kcc_up / kcc_tot) if kcc_tot > 0 else 0.0,
            "binom_p": kcc_binom_p,
        },
        "R2_kcc07_marker_program": {
            "genes": R2_GENES,
            "signs": [int(s) for s in R2_SIGNS],
            "composite": r2_comp,
            "n_direction_matched": int(sum(1 for g in R2_GENES if r2_per_gene[g]["matches_direction"])),
            "exact_perm": r2_perm,
            "matched_panel": r2_panel,
            "per_gene": r2_per_gene,
        },
        "R3_simbd2_down_asymmetry": {
            "n_deg": si_tot,
            "n_up": si_up,
            "n_down": si_dn,
            "down_share": float(si_dn / si_tot) if si_tot > 0 else 0.0,
            "binom_p": si_binom_p,
            "nominal_p001_up": si_nom_up,
            "nominal_p001_down": si_nom_dn,
        },
        "R4a_kcc07_vs_simbd2_divergence": {
            "n_expressed_genes": int(np.sum(expr_in_test)),
            "spearman_rho": rho_sp,
            "spearman_p": float(p_sp) if np.isfinite(p_sp) else 1.0,
            "pearson_r": r_pe,
            "pearson_p": float(p_pe) if np.isfinite(p_pe) else 1.0,
            "n_shared_degs_fdr005": len(shared_deg_symbols),
            "shared_deg_symbols": shared_deg_symbols[:30],
        },
        "R4b_fig5d_five_gene_pattern": {
            "n_matched": n_5d_match,
            "n_total": 5,
            "genes": fig5d_genes,
        },
    }

    verdicts = evaluate_verdicts(metrics)
    return {
        "study": "Mahmood, Szyf, Rabbani et al., Transl Oncol 2026 (PMID 43125741, PMC13852938, GSE317591)",
        "input_file": EXPECTED_FILENAME,
        "input_sha256": input_sha256,
        "seed": seed,
        "sample_counts": {"DMSO": 3, "KCC07": 3, "Scramble": 3, "siMbd2": 3, "total": len(sample_cols)},
        "gene_counts": {
            "total_rows": len(symbols),
            "ctrl_expressed_cpm_ge_1": int(expr_mask.sum()),
            "matched_panel_universe": int(len(non_target_expr_idx)),
        },
        "verdicts": verdicts,
        "metrics": metrics,
    }


def load_real_data(data_dir: pathlib.Path) -> tuple[list[str], list[str], np.ndarray, str]:
    p = data_dir / EXPECTED_FILENAME
    if not p.exists():
        raise FileNotFoundError(f"Missing {EXPECTED_FILENAME}")
    got_sha = sha256_file(p)
    if got_sha != EXPECTED_SHA256:
        raise ValueError(f"SHA-256 mismatch: expected {EXPECTED_SHA256}, got {got_sha}")
    symbols: list[str] = []
    rows: list[list[float]] = []
    with gzip.open(p, "rt", encoding="utf-8") as f:
        r = csv.reader(f)
        hdr = next(r)
        sample_cols = hdr[2:]
        n_num = len(sample_cols)
        for lineno, row in enumerate(r, 2):
            if len(row) != n_num + 2 or any(v.strip() == "" for v in row[2:]):
                raise ValueError(f"IM-07 completeness failure at line {lineno}")
            symbols.append(row[1].strip() or row[0].strip())
            rows.append([float(v) for v in row[2:]])
    return symbols, sample_cols, np.array(rows, dtype=np.float64), got_sha


def _make_synth(
    rng: np.random.Generator,
    *,
    mbd2_shift: float = -2.0,
    plau_shift: float = -1.0,
    r2_shift: float = 1.5,
    n_kcc_up: int = 240,
    n_kcc_dn: int = 60,
    n_si_up: int = 10,
    n_si_dn: int = 30,
    shared_cor: float = 0.0,
    flip_5d: bool = False,
) -> tuple[list[str], list[str], np.ndarray]:
    n_bg = 3000
    symbols = ALL_NAMED + [f"BgGene_{i}" for i in range(n_bg)]
    cols = DMSO_COLS + KCC_COLS + SCR_COLS + SIMBD2_COLS
    s2i = {s: i for i, s in enumerate(symbols)}
    base = rng.uniform(5.0, 8.0, size=len(symbols))
    mat = base[:, None] + rng.normal(0.0, 0.12, size=(len(symbols), len(cols)))

    # KCC-07 background DEGs (cols 3:6)
    bg_start = len(ALL_NAMED)
    mat[bg_start : bg_start + n_kcc_up, 3:6] += 1.2
    mat[bg_start + n_kcc_up : bg_start + n_kcc_up + n_kcc_dn, 3:6] -= 1.2

    # siMbd2 background DEGs (cols 9:12), disjoint unless shared_cor > 0
    si_start = bg_start + n_kcc_up + n_kcc_dn
    if shared_cor > 0:
        sh = rng.normal(0.0, 0.15, size=n_bg)
        mat[bg_start:, 3:6] += shared_cor * sh[:, None]
        mat[bg_start:, 9:12] += shared_cor * sh[:, None]
        mat[si_start : si_start + n_si_up, 9:12] += 0.9
        mat[si_start + n_si_up : si_start + n_si_up + n_si_dn, 9:12] -= 0.9
    else:
        mat[si_start : si_start + n_si_up, 9:12] += 1.2
        mat[si_start + n_si_up : si_start + n_si_up + n_si_dn, 9:12] -= 1.2

    # R0 & R2 & R4b named shifts
    mat[s2i["Mbd2"], 9:12] += mbd2_shift
    mat[s2i["Plau"], 9:12] += plau_shift
    for g, s in zip(R2_GENES, R2_SIGNS):
        mat[s2i[g], 3:6] += s * r2_shift
    if not flip_5d:
        for g in FIG5D_SAME_UP:
            mat[s2i[g], 9:12] += 1.2
        mat[s2i["Hook1"], 3:6] += 1.0
        mat[s2i["Hook1"], 9:12] -= 1.0
        mat[s2i["Mest"], 3:6] -= 1.0
        mat[s2i["Mest"], 9:12] += 1.0
    else:
        for g in FIG5D_SAME_UP:
            mat[s2i[g], 3:6] -= 1.2
            mat[s2i[g], 9:12] -= 1.2
        mat[s2i["Hook1"], 3:6] += 1.0
        mat[s2i["Hook1"], 9:12] += 1.0
        mat[s2i["Mest"], 3:6] += 1.0
        mat[s2i["Mest"], 9:12] += 1.0

    counts = np.maximum(1.0, (np.power(2.0, mat) - 1.0) * 100.0)
    return symbols, cols, counts


def selftest() -> int:
    """Assert EVERY claim ID (R0, R1, R2, R3, R4a, R4b) and EVERY verdict word (IM-03 / 19-15)."""
    checks: list[tuple[str, bool]] = []
    rng = np.random.default_rng(20261214)

    # 1. All CONFIRMED fixture
    s1, c1, x1 = _make_synth(rng)
    res_pos = run_analysis(s1, c1, x1, n_panels=300, seed=101)
    vp = res_pos["verdicts"]
    for cid in ("R0", "R1", "R2", "R3", "R4a", "R4b"):
        checks.append((f"positive fixture {cid} == CONFIRMED (got {vp[cid]})", vp[cid] == "CONFIRMED"))

    # 2. All REFUTED fixture
    s2, c2, x2 = _make_synth(
        rng, mbd2_shift=+0.8, plau_shift=+0.5, r2_shift=-1.2,
        n_kcc_up=40, n_kcc_dn=220, n_si_up=180, n_si_dn=5, shared_cor=1.2, flip_5d=True
    )
    res_ref = run_analysis(s2, c2, x2, n_panels=300, seed=102)
    vr = res_ref["verdicts"]
    for cid in ("R0", "R1", "R2", "R3", "R4a", "R4b"):
        checks.append((f"refuted fixture {cid} == REFUTED (got {vr[cid]})", vr[cid] == "REFUTED"))

    # 3. NOT CONFIRMED and INCONCLUSIVE coverage via evaluate_verdicts
    m_nc = json.loads(json.dumps(res_pos["metrics"]))
    m_nc["R0_simbd2_knockdown"]["Plau"]["log2fc"] = -0.10
    m_nc["R1_kcc07_up_asymmetry"].update({"n_deg": 100, "n_up": 52, "n_down": 48, "up_share": 0.52, "binom_p": 0.7})
    m_nc["R2_kcc07_marker_program"]["composite"] = 0.15
    m_nc["R3_simbd2_down_asymmetry"].update({"n_deg": 20, "n_up": 9, "n_down": 11, "down_share": 0.55 - 0.02})
    m_nc["R4a_kcc07_vs_simbd2_divergence"]["spearman_rho"] = 0.32
    m_nc["R4b_fig5d_five_gene_pattern"]["n_matched"] = 4
    vn = evaluate_verdicts(m_nc)
    for cid in ("R0", "R1", "R2", "R3", "R4a", "R4b"):
        checks.append((f"weak fixture {cid} == NOT CONFIRMED (got {vn[cid]})", vn[cid] == "NOT CONFIRMED"))

    m_inc = json.loads(json.dumps(res_ref["metrics"]))
    m_inc["control_only_feasibility"]["r2_panel_calibration"]["plant_0.50"]["full_rule_pass_rate"] = 0.50
    m_inc["R3_simbd2_down_asymmetry"]["n_deg"] = 4
    vi = evaluate_verdicts(m_inc)
    checks.append((f"underpowered R2 == INCONCLUSIVE (got {vi['R2']})", vi["R2"] == "INCONCLUSIVE"))
    checks.append((f"few-DEG R3 == INCONCLUSIVE (got {vi['R3']})", vi["R3"] == "INCONCLUSIVE"))

    # 4. Constant-gene edge case (11-2) and determinism
    _, _, p_const, _ = moderated_t_test(np.ones((5, 3)), np.ones((5, 3)))
    checks.append(("constant gene moderated_t p == 1.0", bool(np.all(p_const == 1.0))))
    res_pos_2 = run_analysis(s1, c1, x1, n_panels=300, seed=101)
    checks.append(("deterministic JSON equality across repeats", json.dumps(res_pos, sort_keys=True) == json.dumps(res_pos_2, sort_keys=True)))

    passed = sum(1 for _, ok in checks if ok)
    for label, ok in checks:
        print(("PASS " if ok else "FAIL ") + label)
    print(f"\nMBD2 KCC-07 REPLAY SELF-TEST: {passed}/{len(checks)} pass")
    return 0 if passed == len(checks) else 1


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Pre-registered replay (Loop 3) of Mahmood et al. 2026 (GSE317591).")
    ap.add_argument("--selftest", action="store_true", help="Run synthetic unit & verdict-coverage tests.")
    ap.add_argument("--run", type=str, default="", help="Directory containing GSE317591_Genes.RawCounts.csv.gz.")
    ap.add_argument("--out", type=str, default="", help="Output JSON path.")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    if not args.run or not args.out:
        ap.print_help()
        return 2

    syms, cols, counts, got_sha = load_real_data(pathlib.Path(args.run))
    result = run_analysis(syms, cols, counts, input_sha256=got_sha)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print("STUDY:", result["study"])
    print("INPUT SHA256:", result["input_sha256"])
    print("SAMPLES:", result["sample_counts"])
    print("GENES:", result["gene_counts"])
    for cid in ("R0", "R1", "R2", "R3", "R4a", "R4b"):
        print(f"VERDICT {cid}: {result['verdicts'][cid]}")
    m = result["metrics"]
    r0 = m["R0_simbd2_knockdown"]
    print(f"R0 Mbd2: log2FC={r0['Mbd2']['log2fc']:+.4f}, mod_q={r0['Mbd2']['mod_q']:.2e}, rank={r0['Mbd2']['p_rank_genomewide']}; Plau: log2FC={r0['Plau']['log2fc']:+.4f}, mod_p={r0['Plau']['mod_p']:.4f}")
    r1 = m["R1_kcc07_up_asymmetry"]
    print(f"R1 KCC-07 DEGs: total={r1['n_deg']} (up={r1['n_up']}, down={r1['n_down']}, up_share={r1['up_share']:.4f}, binom_p={r1['binom_p']:.2e})")
    r2 = m["R2_kcc07_marker_program"]
    print(f"R2 7-gene marker composite={r2['composite']:+.4f}, dir={r2['n_direction_matched']}/7, exact_p={r2['exact_perm']['p_exact']:.4f}, panel_p={r2['matched_panel']['p_panel']:.6f} (null mean={r2['matched_panel']['null_mean']:+.4f}, q95={r2['matched_panel']['null_q95']:+.4f})")
    r3 = m["R3_simbd2_down_asymmetry"]
    print(f"R3 siMbd2 DEGs: total={r3['n_deg']} (up={r3['n_up']}, down={r3['n_down']}, down_share={r3['down_share']:.4f}); nominal p<0.01: up={r3['nominal_p001_up']}, down={r3['nominal_p001_down']}")
    r4a = m["R4a_kcc07_vs_simbd2_divergence"]
    print(f"R4a genome-wide KCC-07 vs siMbd2: Spearman rho={r4a['spearman_rho']:+.4f}, Pearson r={r4a['pearson_r']:+.4f}, shared DEGs={r4a['n_shared_degs_fdr005']} ({r4a['shared_deg_symbols']})")
    r4b = m["R4b_fig5d_five_gene_pattern"]
    print(f"R4b Fig. 5D 5-gene pattern: {r4b['n_matched']}/5 matched")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
