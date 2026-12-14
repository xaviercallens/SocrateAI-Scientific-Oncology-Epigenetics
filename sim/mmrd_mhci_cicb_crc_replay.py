#!/usr/bin/env python3
"""Pre-registered replay (Loop 4) of Requesens et al., EMBO Mol Med 2026 (PMID 42934339, PMC13845092, GSE330748).

Tests Mlh1 deletion (R0), MHC-I antigen-presentation downregulation in MMRd (R1a) and MMRp (R1b)
intestinal lesions, selective Wnt upregulation in MMRp vs MMRd (R2a, R2b mouse-paired), and
anti-PD1 + anti-CTLA4 cICB cytotoxic CD8+ surge > CD4+ (R3a) with unchanged gamma-delta TCR (R3b)
in CT26 Mlh1-KO B2m-KO (MHC-IKO) tumours, against exact permutations and 2,000 matched random panels.

Usage:
    python3 -I -B sim/mmrd_mhci_cicb_crc_replay.py --selftest
    python3 -I -B sim/mmrd_mhci_cicb_crc_replay.py --run DATA_DIR --out RESULT.json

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

EXPECTED_FILES = {
    "counts": (
        "GSE330748_gene_counts.tsv.gz",
        "fd593cbb52deefad4cc64d593120e1f13c08a23487e56c027b4e0f9af447c878",
    ),
    "series": (
        "GSE330748_series_matrix.txt.gz",
        "809299b2c1fbe25bc23eb4e53d1629e687b37e140b04fc366864dc77f84af26e",
    ),
}

SEED = 20261214
N_PANELS = 2000
MATCH_POOL_SIZE = 200

MMRD_NORM = ["MGWX171d_N", "BTFM121a_N", "BTFM124c_NI", "MGWW123a_N", "MGWX113a_N"]
MMRD_LESION = ["MGWX171d_P", "MGWX171d2_P", "BTFM121a_P", "BTFM124c_P", "MGWW123a_P", "MGWX113a_P", "MGWX113a2_P"]
MMRD_MICE = [
    ("MGWX171d", "MGWX171d_N", ["MGWX171d_P", "MGWX171d2_P"]),
    ("BTFM121a", "BTFM121a_N", ["BTFM121a_P"]),
    ("BTFM124c", "BTFM124c_NI", ["BTFM124c_P"]),
    ("MGWW123a", "MGWW123a_N", ["MGWW123a_P"]),
    ("MGWX113a", "MGWX113a_N", ["MGWX113a_P", "MGWX113a2_P"]),
]

MMRP_NORM = ["MGWX181f_N", "MGWW102b_N", "MGWW105g_N", "MGWX111g_N"]
MMRP_LESION = ["MGWX181f_P", "MGWW102b_P", "MGWW105g_P", "MGWX111g_P"]
MMRP_MICE = [
    ("MGWX181f", "MGWX181f_N", ["MGWX181f_P"]),
    ("MGWW102b", "MGWW102b_N", ["MGWW102b_P"]),
    ("MGWW105g", "MGWW105g_N", ["MGWW105g_P"]),
    ("MGWX111g", "MGWX111g_N", ["MGWX111g_P"]),
]

CICB_COLS = ["Tumor_146", "Tumor_147", "Tumor_152", "Tumor_154"]
ISO_COLS = ["Tumor_148", "tumor_155", "Tumor_156", "Tumor_157"]

MHC1_GENES = ["B2m", "H2-K1", "H2-D1", "Tap1", "Tap2", "Psmb8", "Psmb9", "Nlrc5"]
WNT_GENES = ["Axin2", "Lgr5", "Myc", "Ccnd1", "Lef1", "Tcf7", "Ascl2", "Nkd1", "Sp5"]
CD8_GENES = ["Cd8a", "Cd8b1", "Gzmb", "Prf1", "Ifng", "Cd3e"]
GD_GENES = ["Trdc", "Trgc1", "Trgc2", "Trgc4"]
ALL_NAMED = ["Mlh1", "Cd4"] + MHC1_GENES + WNT_GENES + CD8_GENES + GD_GENES


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def normalize_log2_cpm(counts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    lib = counts.sum(axis=0)
    if np.any(lib <= 0):
        raise ValueError("Zero or negative library size")
    cpm = counts / lib[None, :] * 1e6
    return cpm, np.log2(cpm + 1.0)


def welch_gene(xa: np.ndarray, xb: np.ndarray) -> dict[str, float]:
    lfc = float(xa.mean() - xb.mean())
    if xa.std(ddof=1) == 0.0 and xb.std(ddof=1) == 0.0:
        t_s, p_v = 0.0, 1.0
    else:
        t_s, p_v = stats.ttest_ind(xa, xb, equal_var=False)
        if not np.isfinite(p_v):
            t_s, p_v = 0.0, 1.0
    return {
        "a_mean": float(xa.mean()),
        "b_mean": float(xb.mean()),
        "log2fc": lfc,
        "welch_t": float(t_s),
        "welch_p": float(p_v),
    }


def exact_subset_perm(scores: np.ndarray, n_a: int, obs_diff: float, mode: str = "upper") -> dict[str, Any]:
    """Exact permutation over all C(N, n_a) partitions. mode in {'upper', 'lower', 'two_sided'}."""
    n_tot = len(scores)
    n_b = n_tot - n_a
    tot = float(scores.sum())
    n_comb = math.comb(n_tot, n_a)
    diffs = np.empty(n_comb, dtype=np.float64)
    extreme = 0
    for k, comb in enumerate(itertools.combinations(range(n_tot), n_a)):
        sa = float(scores[list(comb)].sum())
        d = (sa / n_a) - ((tot - sa) / n_b)
        diffs[k] = d
        if mode == "upper":
            if d >= obs_diff - 1e-12:
                extreme += 1
        elif mode == "lower":
            if d <= obs_diff + 1e-12:
                extreme += 1
        else:
            if abs(d) >= abs(obs_diff) - 1e-12:
                extreme += 1
    return {
        "n_permutations": int(n_comb),
        "p_floor": float(1.0 / n_comb),
        "extreme_count": int(extreme),
        "p_exact": float(extreme / n_comb),
        "null_mean": float(diffs.mean()),
        "null_sd": float(diffs.std(ddof=1)) if n_comb > 1 else 0.0,
        "null_max": float(diffs.max()),
        "null_min": float(diffs.min()),
    }


def matched_random_panel(
    gene_diffs: np.ndarray,
    ref_mean: np.ndarray,
    target_idx: list[int],
    non_target_idx: np.ndarray,
    obs_comp: float,
    rng: np.random.Generator,
    n_panels: int = N_PANELS,
    pool_size: int = MATCH_POOL_SIZE,
) -> dict[str, Any]:
    non_means = ref_mean[non_target_idx]
    k_pool = min(pool_size, len(non_target_idx))
    rand_comps = np.zeros(n_panels, dtype=np.float64)
    for ti in target_idx:
        order = np.argsort(np.abs(non_means - ref_mean[ti]), kind="mergesort")[:k_pool]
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


def normal_only_feasibility(
    logcpm_norm: np.ndarray,
    norm_mean: np.ndarray,
    non_target_idx: np.ndarray,
    panel_specs: dict[str, list[int]],
    seed: int = SEED,
    n_panels_inner: int = 300,
) -> dict[str, Any]:
    """Normal-intestine-only feasibility (IM-01) and ceiling check (IM-02) across C(9,4)-1 balanced splits."""
    rng = np.random.default_rng(seed + 88)
    n_norm = logcpm_norm.shape[1]
    splits = [c for c in itertools.combinations(range(n_norm), 4) if c != (5, 6, 7, 8)]
    non_means = norm_mean[non_target_idx]
    k_pool = min(MATCH_POOL_SIZE, len(non_target_idx))
    out: dict[str, Any] = {}
    for name, t_idx in panel_specs.items():
        pools = [
            non_target_idx[np.argsort(np.abs(non_means - norm_mean[ti]), kind="mergesort")[:k_pool]]
            for ti in t_idx
        ]
        res_p: dict[str, Any] = {}
        for plant in (0.0, 1.00):
            perm_hits, panel_hits, both_hits = 0, 0, 0
            vals = []
            for comb in splits:
                other = [i for i in range(n_norm) if i not in comb]
                lfc_all = logcpm_norm[:, list(comb)].mean(axis=1) - logcpm_norm[:, other].mean(axis=1)
                sub = logcpm_norm[t_idx, :].copy()
                sub[:, list(comb)] += plant
                sc = sub.mean(axis=0)
                obs = float(sc[list(comb)].mean() - sc[other].mean())
                vals.append(obs)
                tot = float(sc.sum())
                ex = sum(
                    1
                    for c2 in itertools.combinations(range(n_norm), 4)
                    if (sc[list(c2)].sum() / 4.0 - (tot - sc[list(c2)].sum()) / (n_norm - 4)) >= obs - 1e-12
                )
                p_perm = ex / math.comb(n_norm, 4)
                rc = np.zeros(n_panels_inner, dtype=np.float64)
                for pool in pools:
                    rc += lfc_all[rng.choice(pool, size=n_panels_inner, replace=True)]
                rc /= len(t_idx)
                p_pan = (1 + int(np.sum(rc >= obs - 1e-12))) / (n_panels_inner + 1)
                if p_perm < 0.05:
                    perm_hits += 1
                if p_pan < 0.05:
                    panel_hits += 1
                if p_perm < 0.05 and p_pan < 0.05 and obs >= 0.50:
                    both_hits += 1
            res_p[f"plant_{plant:.2f}"] = {
                "mean_composite": float(np.mean(vals)),
                "sd_composite": float(np.std(vals, ddof=1)),
                "perm_p_lt_005_rate": float(perm_hits / len(splits)),
                "panel_p_lt_005_rate": float(panel_hits / len(splits)),
                "full_rule_pass_rate": float(both_hits / len(splits)),
            }
        out[name] = res_p
    return out


def evaluate_verdicts(metrics: dict[str, Any]) -> dict[str, str]:
    """Apply pre-registered decision rules strictly from computed metrics."""
    verdicts: dict[str, str] = {}

    # R0: Mlh1 deletion in normal intestine
    r0 = metrics["R0_mlh1_deletion"]
    if r0["log2fc"] <= -0.50 and r0["exact_perm"]["p_exact"] < 0.05:
        verdicts["R0"] = "CONFIRMED"
    elif r0["log2fc"] >= 0.0:
        verdicts["R0"] = "REFUTED"
    else:
        verdicts["R0"] = "NOT CONFIRMED"

    feas = metrics["normal_only_feasibility"]
    pwr_mhc = float(feas["MHC1"]["plant_1.00"]["full_rule_pass_rate"])
    pwr_wnt = float(feas["WNT"]["plant_1.00"]["full_rule_pass_rate"])

    def eval_gemm(block: dict[str, Any], pwr: float) -> str:
        c = block["composite"]
        if c >= 0.50 and block["exact_perm"]["p_exact"] < 0.05 and block["matched_panel"]["p_panel"] < 0.05:
            return "CONFIRMED"
        if c <= 0.0:
            return "REFUTED" if pwr >= 0.80 else "INCONCLUSIVE"
        return "NOT CONFIRMED"

    verdicts["R1a"] = eval_gemm(metrics["R1a_mmrd_mhc1_down"], pwr_mhc)
    verdicts["R1b"] = eval_gemm(metrics["R1b_mmrp_mhc1_down"], pwr_mhc)
    verdicts["R2a"] = eval_gemm(metrics["R2a_mmrp_wnt_up"], pwr_wnt)
    verdicts["R2b"] = eval_gemm(metrics["R2b_wnt_mmrp_minus_mmrd"], pwr_wnt)

    # R3a: cICB CD8 surge & Cd8 > Cd4 hierarchy
    r3a = metrics["R3a_cicb_cd8_surge"]
    cd8a = r3a["per_gene"]["Cd8a"]["log2fc"]
    cd8b = r3a["per_gene"]["Cd8b1"]["log2fc"]
    cd4 = r3a["cd4"]["log2fc"]
    if (
        r3a["composite"] >= 1.50
        and r3a["exact_perm"]["p_exact"] < 0.05
        and r3a["matched_panel"]["p_panel"] < 0.05
        and min(cd8a, cd8b) > cd4 > 0.50
    ):
        verdicts["R3a"] = "CONFIRMED"
    elif r3a["composite"] <= 0.0:
        verdicts["R3a"] = "REFUTED"
    else:
        verdicts["R3a"] = "NOT CONFIRMED"

    # R3b: gamma-delta TCR unchanged between cICB and Isotype
    r3b = metrics["R3b_cicb_gd_tcr_unchanged"]
    gd_abs = abs(r3b["composite"])
    if gd_abs < 1.00 and r3b["exact_perm_two_sided"]["p_exact"] >= 0.05 and gd_abs < max(0.0, cd4):
        verdicts["R3b"] = "CONFIRMED"
    elif gd_abs >= 1.50 and r3b["exact_perm_two_sided"]["p_exact"] < 0.05:
        verdicts["R3b"] = "REFUTED"
    else:
        verdicts["R3b"] = "NOT CONFIRMED"

    return verdicts


def run_analysis(
    gene_names: list[str],
    sample_cols: list[str],
    counts: np.ndarray,
    *,
    input_hashes: dict[str, str],
    n_panels: int = N_PANELS,
    seed: int = SEED,
) -> dict[str, Any]:
    c2i = {c: i for i, c in enumerate(sample_cols)}
    mmrd_n = [c2i[c] for c in MMRD_NORM]
    mmrd_p = [c2i[c] for c in MMRD_LESION]
    mmrp_n = [c2i[c] for c in MMRP_NORM]
    mmrp_p = [c2i[c] for c in MMRP_LESION]
    norm_all = mmrd_n + mmrp_n
    cicb_i = [c2i[c] for c in CICB_COLS]
    iso_i = [c2i[c] for c in ISO_COLS]
    ct26_all = cicb_i + iso_i

    cpm, logcpm = normalize_log2_cpm(counts)
    norm_mean = logcpm[:, norm_all].mean(axis=1)
    ct26_mean = logcpm[:, ct26_all].mean(axis=1)
    norm_expr = cpm[:, norm_all].mean(axis=1) >= 1.0
    ct26_expr = cpm[:, ct26_all].mean(axis=1) >= 1.0

    # Unique symbol index by highest overall mean expression
    overall_mean = logcpm.mean(axis=1)
    sym2i: dict[str, int] = {}
    for i, s in enumerate(gene_names):
        if s not in sym2i or overall_mean[i] > overall_mean[sym2i[s]]:
            sym2i[s] = i
    missing = [g for g in ALL_NAMED if g not in sym2i]
    if missing:
        raise ValueError(f"Missing required genes: {missing}")

    named_set = {sym2i[g] for g in ALL_NAMED}
    norm_non_t = np.array([i for i in np.where(norm_expr)[0] if i not in named_set], dtype=np.int64)
    ct26_non_t = np.array([i for i in np.where(ct26_expr)[0] if i not in named_set], dtype=np.int64)

    mhc_idx = [sym2i[g] for g in MHC1_GENES]
    wnt_idx = [sym2i[g] for g in WNT_GENES]
    cd8_idx = [sym2i[g] for g in CD8_GENES]
    gd_idx = [sym2i[g] for g in GD_GENES]

    feas = normal_only_feasibility(
        logcpm[:, norm_all], norm_mean, norm_non_t, {"MHC1": mhc_idx, "WNT": wnt_idx}, seed=seed
    )
    rng = np.random.default_rng(seed)

    # R0: Mlh1 in MMRd vs MMRp normal intestine
    mlh1_i = sym2i["Mlh1"]
    r0_w = welch_gene(logcpm[mlh1_i, mmrd_n], logcpm[mlh1_i, mmrp_n])
    r0_perm = exact_subset_perm(logcpm[mlh1_i, mmrd_n + mmrp_n], len(mmrd_n), r0_w["log2fc"], mode="lower")
    r0_block = {**r0_w, "exact_perm": r0_perm}

    def run_unpaired_panel(
        idx_a: list[int],
        idx_b: list[int],
        panel_genes: list[str],
        panel_idx: list[int],
        ref_mean: np.ndarray,
        non_t_idx: np.ndarray,
        sign_a_minus_b: float,
    ) -> dict[str, Any]:
        # positive composite = sign_a_minus_b * (mean_a - mean_b)
        lfc_all = sign_a_minus_b * (logcpm[:, idx_a].mean(axis=1) - logcpm[:, idx_b].mean(axis=1))
        comp = float(lfc_all[panel_idx].mean())
        scores = sign_a_minus_b * logcpm[panel_idx][:, idx_a + idx_b].mean(axis=0)
        perm = exact_subset_perm(scores, len(idx_a), comp, mode="upper")
        panel = matched_random_panel(lfc_all, ref_mean, panel_idx, non_t_idx, comp, rng, n_panels=n_panels)
        pg = {}
        for g, gi in zip(panel_genes, panel_idx):
            w = welch_gene(logcpm[gi, idx_a], logcpm[gi, idx_b])
            w["matches_direction"] = bool(sign_a_minus_b * w["log2fc"] > 0)
            pg[g] = w
        return {
            "n_a": len(idx_a),
            "n_b": len(idx_b),
            "composite": comp,
            "n_direction_matched": int(sum(1 for g in panel_genes if pg[g]["matches_direction"])),
            "exact_perm": perm,
            "matched_panel": panel,
            "per_gene": pg,
        }

    # R1a & R1b: MHC-I downregulated in lesion vs normal (so sign = -1 on lesion - normal => normal - lesion > 0)
    r1a = run_unpaired_panel(mmrd_p, mmrd_n, MHC1_GENES, mhc_idx, norm_mean, norm_non_t, -1.0)
    r1b = run_unpaired_panel(mmrp_p, mmrp_n, MHC1_GENES, mhc_idx, norm_mean, norm_non_t, -1.0)

    # R2a: Wnt upregulated in MMRp polyps vs normals (+1 on polyp - normal)
    r2a = run_unpaired_panel(mmrp_p, mmrp_n, WNT_GENES, wnt_idx, norm_mean, norm_non_t, +1.0)
    r2a_mmrd_ref = run_unpaired_panel(mmrd_p, mmrd_n, WNT_GENES, wnt_idx, norm_mean, norm_non_t, +1.0)

    # R2b: Mouse-paired Wnt differential activation (MMRp mouse deltas minus MMRd mouse deltas)
    def mouse_deltas(mice: list[tuple[str, str, list[str]]]) -> np.ndarray:
        cols_d = []
        for _, n_col, p_cols in mice:
            p_mean = logcpm[:, [c2i[c] for c in p_cols]].mean(axis=1)
            cols_d.append(p_mean - logcpm[:, c2i[n_col]])
        return np.stack(cols_d, axis=1)  # (G, n_mice)

    d_mmrp = mouse_deltas(MMRP_MICE)  # (G, 4)
    d_mmrd = mouse_deltas(MMRD_MICE)  # (G, 5)
    diff_wnt_all = d_mmrp.mean(axis=1) - d_mmrd.mean(axis=1)
    r2b_comp = float(diff_wnt_all[wnt_idx].mean())
    r2b_mouse_scores = np.concatenate([d_mmrp[wnt_idx].mean(axis=0), d_mmrd[wnt_idx].mean(axis=0)])
    r2b_perm = exact_subset_perm(r2b_mouse_scores, d_mmrp.shape[1], r2b_comp, mode="upper")
    r2b_panel = matched_random_panel(diff_wnt_all, norm_mean, wnt_idx, norm_non_t, r2b_comp, rng, n_panels=n_panels)
    r2b = {
        "n_mmrp_mice": int(d_mmrp.shape[1]),
        "n_mmrd_mice": int(d_mmrd.shape[1]),
        "mmrp_paired_wnt_mean": float(d_mmrp[wnt_idx].mean()),
        "mmrd_paired_wnt_mean": float(d_mmrd[wnt_idx].mean()),
        "composite": r2b_comp,
        "exact_perm": r2b_perm,
        "matched_panel": r2b_panel,
        "mmrd_unpaired_wnt_reference": {
            "composite": r2a_mmrd_ref["composite"],
            "p_exact": r2a_mmrd_ref["exact_perm"]["p_exact"],
            "p_panel": r2a_mmrd_ref["matched_panel"]["p_panel"],
        },
    }

    # R3a: cICB vs Isotype CD8 surge + Cd4 hierarchy
    r3a = run_unpaired_panel(cicb_i, iso_i, CD8_GENES, cd8_idx, ct26_mean, ct26_non_t, +1.0)
    cd4_w = welch_gene(logcpm[sym2i["Cd4"], cicb_i], logcpm[sym2i["Cd4"], iso_i])
    cd4_perm = exact_subset_perm(logcpm[sym2i["Cd4"], cicb_i + iso_i], len(cicb_i), cd4_w["log2fc"], mode="upper")
    r3a["cd4"] = {**cd4_w, "exact_perm": cd4_perm}
    r3a["b2m_ko_check_ct26_mean_log2cpm"] = float(logcpm[sym2i["B2m"], ct26_all].mean())
    r3a["mlh1_ko_check_ct26_mean_log2cpm"] = float(logcpm[sym2i["Mlh1"], ct26_all].mean())

    # R3b: gamma-delta TCR unchanged between cICB and Isotype
    lfc_ct26_all = logcpm[:, cicb_i].mean(axis=1) - logcpm[:, iso_i].mean(axis=1)
    gd_comp = float(lfc_ct26_all[gd_idx].mean())
    gd_scores = logcpm[gd_idx][:, cicb_i + iso_i].mean(axis=0)
    gd_perm2 = exact_subset_perm(gd_scores, len(cicb_i), gd_comp, mode="two_sided")
    gd_pg = {g: welch_gene(logcpm[sym2i[g], cicb_i], logcpm[sym2i[g], iso_i]) for g in GD_GENES}
    r3b = {
        "genes": GD_GENES,
        "composite": gd_comp,
        "exact_perm_two_sided": gd_perm2,
        "per_gene": gd_pg,
    }

    metrics: dict[str, Any] = {
        "normal_only_feasibility": feas,
        "R0_mlh1_deletion": r0_block,
        "R1a_mmrd_mhc1_down": r1a,
        "R1b_mmrp_mhc1_down": r1b,
        "R2a_mmrp_wnt_up": r2a,
        "R2b_wnt_mmrp_minus_mmrd": r2b,
        "R3a_cicb_cd8_surge": r3a,
        "R3b_cicb_gd_tcr_unchanged": r3b,
    }
    verdicts = evaluate_verdicts(metrics)
    return {
        "study": "Requesens et al., EMBO Mol Med 2026 (PMID 42934339, PMC13845092, GSE330748)",
        "input_hashes": input_hashes,
        "seed": seed,
        "sample_counts": {
            "MMRd_normal": len(mmrd_n),
            "MMRd_lesion": len(mmrd_p),
            "MMRp_normal": len(mmrp_n),
            "MMRp_lesion": len(mmrp_p),
            "CT26_cICB": len(cicb_i),
            "CT26_Isotype": len(iso_i),
            "total": len(sample_cols),
        },
        "gene_counts": {
            "total_rows": len(gene_names),
            "normal_expressed_cpm_ge_1": int(norm_expr.sum()),
            "ct26_expressed_cpm_ge_1": int(ct26_expr.sum()),
        },
        "verdicts": verdicts,
        "metrics": metrics,
    }


def load_real_data(data_dir: pathlib.Path) -> tuple[list[str], list[str], np.ndarray, dict[str, str]]:
    hashes: dict[str, str] = {}
    paths: dict[str, pathlib.Path] = {}
    for key, (fname, exp_sha) in EXPECTED_FILES.items():
        p = data_dir / fname
        if not p.exists():
            raise FileNotFoundError(f"Missing {fname}")
        got = sha256_file(p)
        if got != exp_sha:
            raise ValueError(f"SHA-256 mismatch for {fname}: expected {exp_sha}, got {got}")
        hashes[fname] = got
        paths[key] = p

    gene_names: list[str] = []
    rows: list[list[float]] = []
    with gzip.open(paths["counts"], "rt", encoding="utf-8") as f:
        r = csv.reader(f, delimiter="\t")
        hdr = next(r)
        sample_cols = hdr[4:]
        n_num = len(sample_cols)
        for lineno, row in enumerate(r, 2):
            if len(row) != n_num + 4 or any(v.strip() == "" for v in row[4:]):
                raise ValueError(f"IM-07 completeness failure at line {lineno}")
            gene_names.append(row[1].strip() or row[0].strip())
            rows.append([float(v) for v in row[4:]])
    return gene_names, sample_cols, np.array(rows, dtype=np.float64), hashes


def _make_synth(
    rng: np.random.Generator,
    *,
    mlh1_shift: float = -2.0,
    mhc_mmrd_shift: float = -2.0,
    mhc_mmrp_shift: float = -2.0,
    wnt_mmrp_shift: float = +2.2,
    wnt_mmrd_shift: float = 0.0,
    cd8_shift: float = +4.0,
    cd4_shift: float = +2.0,
    gd_shift: float = 0.0,
) -> tuple[list[str], list[str], np.ndarray]:
    n_bg = 3000
    gene_names = ALL_NAMED + [f"BgGene_{i}" for i in range(n_bg)]
    cols = MMRD_NORM + MMRD_LESION + MMRP_NORM + MMRP_LESION + CICB_COLS + ISO_COLS
    g2i = {g: i for i, g in enumerate(gene_names)}
    c2i = {c: i for i, c in enumerate(cols)}

    base = rng.uniform(4.5, 8.0, size=len(gene_names))
    mat = base[:, None] + rng.normal(0.0, 0.15, size=(len(gene_names), len(cols)))

    # Apply shifts
    for c in MMRD_NORM:
        mat[g2i["Mlh1"], c2i[c]] += mlh1_shift
    for g in MHC1_GENES:
        for c in MMRD_LESION:
            mat[g2i[g], c2i[c]] += mhc_mmrd_shift
        for c in MMRP_LESION:
            mat[g2i[g], c2i[c]] += mhc_mmrp_shift
    for g in WNT_GENES:
        for c in MMRP_LESION:
            mat[g2i[g], c2i[c]] += wnt_mmrp_shift
        for c in MMRD_LESION:
            mat[g2i[g], c2i[c]] += wnt_mmrd_shift
    for g in CD8_GENES:
        for c in CICB_COLS:
            mat[g2i[g], c2i[c]] += cd8_shift
    for c in CICB_COLS:
        mat[g2i["Cd4"], c2i[c]] += cd4_shift
    for g in GD_GENES:
        for c in CICB_COLS:
            mat[g2i[g], c2i[c]] += gd_shift

    counts = np.maximum(1.0, (np.power(2.0, mat) - 1.0) * 100.0)
    return gene_names, cols, counts


def selftest() -> int:
    """Assert EVERY claim ID (R0, R1a, R1b, R2a, R2b, R3a, R3b) and EVERY verdict word (IM-03 / 19-15)."""
    checks: list[tuple[str, bool]] = []
    rng = np.random.default_rng(20261214)

    # 1. All CONFIRMED fixture
    g1, c1, x1 = _make_synth(rng)
    res_pos = run_analysis(g1, c1, x1, input_hashes={"synth": "0"}, n_panels=300, seed=101)
    vp = res_pos["verdicts"]
    for cid in ("R0", "R1a", "R1b", "R2a", "R2b", "R3a", "R3b"):
        checks.append((f"positive fixture {cid} == CONFIRMED (got {vp[cid]})", vp[cid] == "CONFIRMED"))

    # 2. All REFUTED fixture
    g2, c2, x2 = _make_synth(
        rng, mlh1_shift=+1.0, mhc_mmrd_shift=+1.5, mhc_mmrp_shift=+1.5,
        wnt_mmrp_shift=-1.5, wnt_mmrd_shift=+1.5, cd8_shift=-2.0, cd4_shift=-1.0, gd_shift=+2.5
    )
    res_ref = run_analysis(g2, c2, x2, input_hashes={"synth": "0"}, n_panels=300, seed=102)
    vr = res_ref["verdicts"]
    for cid in ("R0", "R1a", "R1b", "R2a", "R2b", "R3a", "R3b"):
        checks.append((f"refuted fixture {cid} == REFUTED (got {vr[cid]})", vr[cid] == "REFUTED"))

    # 3. NOT CONFIRMED and INCONCLUSIVE via evaluate_verdicts
    m_nc = json.loads(json.dumps(res_pos["metrics"]))
    m_nc["R0_mlh1_deletion"]["log2fc"] = -0.20
    m_nc["R1a_mmrd_mhc1_down"]["composite"] = 0.25
    m_nc["R1b_mmrp_mhc1_down"]["composite"] = 0.25
    m_nc["R2a_mmrp_wnt_up"]["composite"] = 0.25
    m_nc["R2b_wnt_mmrp_minus_mmrd"]["composite"] = 0.25
    m_nc["R3a_cicb_cd8_surge"]["composite"] = 0.80
    m_nc["R3b_cicb_gd_tcr_unchanged"]["composite"] = 1.20
    vn = evaluate_verdicts(m_nc)
    for cid in ("R0", "R1a", "R1b", "R2a", "R2b", "R3a", "R3b"):
        checks.append((f"weak fixture {cid} == NOT CONFIRMED (got {vn[cid]})", vn[cid] == "NOT CONFIRMED"))

    m_inc = json.loads(json.dumps(res_ref["metrics"]))
    m_inc["normal_only_feasibility"]["MHC1"]["plant_1.00"]["full_rule_pass_rate"] = 0.40
    m_inc["normal_only_feasibility"]["WNT"]["plant_1.00"]["full_rule_pass_rate"] = 0.30
    vi = evaluate_verdicts(m_inc)
    for cid in ("R1a", "R1b", "R2a", "R2b"):
        checks.append((f"underpowered fixture {cid} == INCONCLUSIVE (got {vi[cid]})", vi[cid] == "INCONCLUSIVE"))

    # 4. Constant-gene edge case (11-2) and determinism
    checks.append(("constant welch_gene p == 1.0", welch_gene(np.ones(4), np.ones(4))["welch_p"] == 1.0))
    res_pos_2 = run_analysis(g1, c1, x1, input_hashes={"synth": "0"}, n_panels=300, seed=101)
    checks.append(("deterministic JSON equality across repeats", json.dumps(res_pos, sort_keys=True) == json.dumps(res_pos_2, sort_keys=True)))

    passed = sum(1 for _, ok in checks if ok)
    for label, ok in checks:
        print(("PASS " if ok else "FAIL ") + label)
    print(f"\nMMRD MHCI CICB REPLAY SELF-TEST: {passed}/{len(checks)} pass")
    return 0 if passed == len(checks) else 1


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Pre-registered replay (Loop 4) of Requesens et al. 2026 (GSE330748).")
    ap.add_argument("--selftest", action="store_true", help="Run synthetic unit & verdict-coverage tests.")
    ap.add_argument("--run", type=str, default="", help="Directory containing GSE330748 input files.")
    ap.add_argument("--out", type=str, default="", help="Output JSON path.")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    if not args.run or not args.out:
        ap.print_help()
        return 2

    names, cols, counts, hashes = load_real_data(pathlib.Path(args.run))
    result = run_analysis(names, cols, counts, input_hashes=hashes)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print("STUDY:", result["study"])
    print("SAMPLES:", result["sample_counts"])
    print("GENES:", result["gene_counts"])
    for cid in ("R0", "R1a", "R1b", "R2a", "R2b", "R3a", "R3b"):
        print(f"VERDICT {cid}: {result['verdicts'][cid]}")
    m = result["metrics"]
    print(f"R0 Mlh1: log2FC={m['R0_mlh1_deletion']['log2fc']:+.4f}, exact_p={m['R0_mlh1_deletion']['exact_perm']['p_exact']:.5f}")
    for cid, key in (
        ("R1a", "R1a_mmrd_mhc1_down"),
        ("R1b", "R1b_mmrp_mhc1_down"),
        ("R2a", "R2a_mmrp_wnt_up"),
        ("R2b", "R2b_wnt_mmrp_minus_mmrd"),
        ("R3a", "R3a_cicb_cd8_surge"),
    ):
        b = m[key]
        print(
            f"{cid}: composite={b['composite']:+.4f}, exact_p={b['exact_perm']['p_exact']:.5f}, "
            f"panel_p={b['matched_panel']['p_panel']:.5f} (null mean={b['matched_panel']['null_mean']:+.4f}, q95={b['matched_panel']['null_q95']:+.4f})"
        )
    r3a = m["R3a_cicb_cd8_surge"]
    print(
        f"R3a genes: Cd8a={r3a['per_gene']['Cd8a']['log2fc']:+.4f}, Cd8b1={r3a['per_gene']['Cd8b1']['log2fc']:+.4f}, "
        f"Cd4={r3a['cd4']['log2fc']:+.4f} (exact_p={r3a['cd4']['exact_perm']['p_exact']:.5f})"
    )
    r3b = m["R3b_cicb_gd_tcr_unchanged"]
    print(f"R3b gd-TCR: composite={r3b['composite']:+.4f}, two_sided_exact_p={r3b['exact_perm_two_sided']['p_exact']:.5f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
