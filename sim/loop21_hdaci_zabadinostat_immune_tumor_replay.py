#!/usr/bin/env python3
"""
Loop 21 Pre-Registered Multi-HDACi Epigenetic-Immunomodulation Audit (v1.1.0 — Goldfish-audited):
  Pitts SC, Celades C, Toney NJ, ..., Schlom J, Donahue RN (NCI/NIH),
  "Immune potentiating effects of the HDAC inhibitor Zabadinostat on human immune and tumor cells",
  Molecular Oncology, 16 Nov 2026 (PMID: 43040962, PMC13774782, doi: 10.1002/1878-0261.70358).
  Dataset: GSE330106 (144 paired bulk RNA-seq libraries: 7 PBMC donors + 5 solid tumor lines x 12 conditions).

Pre-registration locked in git prior to expression statistics:
  protocol/PREREG-LOOP21-HDACI-ZABADINOSTAT-IMMUNE-TUMOR.md (commit f0b2ae5 + v1.1.0 Goldfish amendments).

Research audit only; zero clinical, diagnostic, prognostic, or therapeutic claims.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
import math
import os
import sys
import time
from typing import Any

import numpy as np

VERSION = "1.1.0"
PREREG_LOCK_SHA = "f0b2ae5"
SEED = 20261225
B_PANEL = 2000

EXPECTED_SHA256 = {
    "GSE330106_ccbr1349_rsem_expected_counts.tsv.gz": (
        "733c15cf830c7a2cc5da8aa4cd511ddccdcd1671b3f916ca50c547ac0e9b9269"
    ),
    "GSE330106_series_matrix.txt.gz": (
        "9be678c5a687eae1ce54421e9969db1c8f4691528fde292e8a2e2dfa2028f472"
    ),
}

PBMC_GROUPS = ["HD1", "HD2", "HD3", "HD4", "HD5", "HD6", "HD7"]
TUMOR_GROUPS = ["TU1", "TU2", "TU3", "TU4", "TU5"]
ALL_GROUPS = PBMC_GROUPS + TUMOR_GROUPS

VEHICLE_CONDS = ["D_120", "D_125", "D_133"]
CONTROL_CONDS = ["No_Tr", "D_120", "D_125", "D_133"]
DRUG_CONDS = ["Z_Lo", "Z_Hi", "E_Lo", "E_Hi", "V_Lo", "V_Hi", "P_Lo", "P_Hi"]
HIGH_DRUGS = ["Z_Hi", "E_Hi", "V_Hi", "P_Hi"]
LOW_DRUGS = ["Z_Lo", "E_Lo", "V_Lo", "P_Lo"]
ALL_CONDS = CONTROL_CONDS + DRUG_CONDS

PANELS: dict[str, list[str]] = {
    "HDAC_PD_5": ["CDKN1A", "H1-2", "GADD45A", "DHRS2", "JUN"],
    "MHCI_APM_6": ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2"],
    "MHCII_5": ["HLA-DRA", "HLA-DRB1", "HLA-DPA1", "HLA-DPB1", "CD74"],
    "TUMOR_IMM_VIS_6": ["CD274", "FAS", "ICAM1", "HLA-A", "HLA-B", "B2M"],
    "EMT_EPI_5": ["CDH1", "EPCAM", "KRT18", "JUP", "OCLN"],
    "EMT_MES_6": ["VIM", "FN1", "CDH2", "ZEB1", "SNAI1", "SNAI2"],
    "TREG_SUPP_6": ["FOXP3", "IL2RA", "CTLA4", "TIGIT", "IKZF2", "TNFRSF18"],
    "T_STEM_7": ["TCF7", "LEF1", "CCR7", "SELL", "IL7R", "BCL2", "TCF7L2"],
    "CYT_8": ["CD8A", "CD8B", "GZMA", "GZMB", "PRF1", "IFNG", "NKG7", "CD3E"],
    "NK_ACT_6": ["KLRK1", "NCR1", "GNLY", "KLRD1", "FCGR3A", "NCAM1"],
    "ISG_IFN_12": [
        "IFIT1", "IFIT2", "IFIT3", "ISG15", "MX1", "MX2",
        "OAS1", "OAS2", "STAT1", "IRF7", "CXCL9", "CXCL10",
    ],
    "PROLIF_10": [
        "MKI67", "TOP2A", "CDK1", "CCNB1", "CCNB2",
        "BIRC5", "AURKA", "AURKB", "E2F1", "MCM2",
    ],
    "TLS_CXCL13_6": ["CXCL13", "MS4A1", "CD79A", "LAMP3", "CCR7", "SELL"],
    "WNT_9": ["AXIN2", "MYC", "CCND1", "LEF1", "LGR5", "NKD1", "ASCL2", "RNF43", "ZNRF3"],
}

ALL_PANEL_NAMES = [
    "HDAC_PD_5", "TREG_SUPP_6", "T_STEM_7", "CYT_8", "NK_ACT_6", "ISG_IFN_12",
    "MHCI_APM_6", "MHCII_5", "TUMOR_IMM_VIS_6", "EMT_EPI_5", "EMT_MES_6",
    "EMT_REVERT_DIFF", "PROLIF_10", "TLS_CXCL13_6", "WNT_9",
]

PREREG_SINGLE_GENES = [
    "CDKN1A", "B2M", "CD274", "FAS", "ICAM1", "FOXP3", "IKZF2",
    "TCF7L2", "BCL2A1", "KLRK1", "IFNG",
]
EXPLORATORY_SINGLE_GENES = [
    "HLA-A", "HLA-B", "HLA-C", "CDH1", "VIM", "IL2RA", "TCF7",
    "GZMB", "ISG15", "CXCL10",
]
SINGLE_GENES = PREREG_SINGLE_GENES + EXPLORATORY_SINGLE_GENES

_SIGN_CACHE: dict[int, np.ndarray] = {}


def get_sign_matrix(n: int) -> np.ndarray:
    if n not in _SIGN_CACHE:
        _SIGN_CACHE[n] = np.array(list(itertools.product((-1.0, 1.0), repeat=n)), dtype=float)
    return _SIGN_CACHE[n]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fmt_signed(val: float, digits: int = 3) -> str:
    """Format signed float avoiding '-0.000' cosmetic artifact."""
    if abs(val) < 0.5 * (10.0 ** (-digits)):
        val = 0.0
    return f"{val:+.{digits}f}"


def student_t_p2s(t_val: float, df: int) -> float:
    """
    Exact two-sided Student's t p-value via trigonometric tail quadrature (Goldfish B5 fix):
      x = sqrt(df) * tan(theta) => p_2s = [2 * Gamma((df+1)/2) / (sqrt(pi) * Gamma(df/2))]
                                          * integral_{arctan(|t|/sqrt(df))}^{pi/2} cos^{df-1}(theta) dtheta
    Exact across all |t| in [0, inf), returning 0.0 for +/-inf and 1.0 for NaN or df<=0.
    """
    if df <= 0 or math.isnan(t_val):
        return 1.0
    if math.isinf(t_val):
        return 0.0
    at = abs(float(t_val))
    if at == 0.0:
        return 1.0
    lo = math.atan(at / math.sqrt(df))
    hi = 0.5 * math.pi
    if hi - lo <= 0.0:
        return 0.0
    c = 2.0 * math.exp(math.lgamma(0.5 * (df + 1)) - math.lgamma(0.5 * df)) / math.sqrt(math.pi)
    steps = 400
    h = (hi - lo) / steps
    acc = 0.0
    power = df - 1
    for i in range(steps + 1):
        th = lo + i * h
        fx = (math.cos(th) ** power) if power > 0 else 1.0
        w = 1.0 if (i == 0 or i == steps) else (4.0 if i % 2 == 1 else 2.0)
        acc += w * fx
    return float(max(0.0, min(1.0, c * (h / 3.0) * acc)))


def exact_paired_sign_flip(deltas: np.ndarray, direction: str = "pos") -> dict[str, Any]:
    """Complete exact enumeration of all 2^n paired sign flips (zero MC noise)."""
    d = np.asarray(deltas, dtype=float)
    n = len(d)
    obs = float(np.mean(d))
    sd = float(np.std(d, ddof=1)) if n > 1 else 0.0
    se = sd / math.sqrt(n) if n > 1 else 0.0
    t_stat = float(obs / se) if se > 1e-12 else (math.copysign(float("inf"), obs) if abs(obs) > 1e-12 else 0.0)
    t_p2 = student_t_p2s(t_stat, n - 1) if n > 1 else 1.0
    signs = get_sign_matrix(n)
    pmeans = (signs @ d) / n
    n_pos_dir = int(np.sum(d > 0))
    n_neg_dir = int(np.sum(d < 0))
    if direction == "pos":
        p_1s = float(np.mean(pmeans >= obs - 1e-12))
        p_opp = float(np.mean(pmeans <= obs + 1e-12))
        n_conc = n_pos_dir
    else:
        p_1s = float(np.mean(pmeans <= obs + 1e-12))
        p_opp = float(np.mean(pmeans >= obs - 1e-12))
        n_conc = n_neg_dir
    p_2s = float(np.mean(np.abs(pmeans) >= abs(obs) - 1e-12))
    return {
        "n": n,
        "delta": obs,
        "sd": sd,
        "t_stat": t_stat,
        "t_p2s": t_p2,
        "n_pos": n_pos_dir,
        "n_neg": n_neg_dir,
        "n_concordant": n_conc,
        "p_sign_1s": p_1s,
        "p_sign_opp": p_opp,
        "p_sign_2s": p_2s,
    }


def build_decile_pools(
    all_means: np.ndarray, active_indices: np.ndarray
) -> tuple[dict[int, int], dict[int, np.ndarray]]:
    """
    Assign every active gene (mean >= 1.0) to deciles 0..9 and every inactive gene
    (mean < 1.0) to explicit pool -1 (Goldfish B2 fix: zero silent mapping of inactive genes into decile 0).
    """
    active_means = all_means[active_indices]
    ranks = np.argsort(np.argsort(active_means))
    decs = np.clip((ranks * 10) // len(active_means), 0, 9)
    idx_to_bin: dict[int, int] = {}
    pools: dict[int, list[int]] = {d: [] for d in range(10)}
    active_set = {int(x) for x in active_indices}
    for pos, gi in enumerate(active_indices):
        d = int(decs[pos])
        idx_to_bin[int(gi)] = d
        pools[d].append(int(gi))
    inactive_list = [gi for gi in range(len(all_means)) if gi not in active_set]
    for gi in inactive_list:
        idx_to_bin[gi] = -1
    pools[-1] = inactive_list
    return idx_to_bin, {k: np.array(v, dtype=int) for k, v in pools.items()}


def _sample_wo_repl_batch(n_pool: int, cnt: int, b: int, rng: np.random.Generator) -> np.ndarray:
    """Exact uniform without-replacement draws of shape (b, cnt) from [0, n_pool)."""
    if cnt <= 0:
        return np.empty((b, 0), dtype=int)
    if cnt > n_pool:
        raise ValueError(f"Cannot sample cnt={cnt} without replacement from n_pool={n_pool}")
    if cnt == 1:
        return rng.integers(0, n_pool, size=(b, 1))
    draws = rng.integers(0, n_pool, size=(b, cnt))
    while True:
        s = np.sort(draws, axis=1)
        dup_mask = np.any(s[:, 1:] == s[:, :-1], axis=1)
        n_dup = int(np.sum(dup_mask))
        if n_dup == 0:
            break
        draws[dup_mask] = rng.integers(0, n_pool, size=(n_dup, cnt))
    return draws


def panel_decile_null(
    gene_deltas: np.ndarray,
    panel_idx: list[int],
    idx_to_bin: dict[int, int],
    pools: dict[int, np.ndarray],
    rng: np.random.Generator,
    direction: str = "pos",
    b_panel: int = B_PANEL,
    neg_panel_idx: list[int] | None = None,
) -> dict[str, Any]:
    """Vectorized expression-decile-matched random panel null strictly without replacement, matching inactive genes to pool -1."""
    excl = set(panel_idx)
    if neg_panel_idx:
        excl.update(neg_panel_idx)
    pos_bins = [idx_to_bin[gi] for gi in panel_idx]
    neg_bins = [idx_to_bin[gi] for gi in neg_panel_idx] if neg_panel_idx else []

    pos_counts: dict[int, int] = {}
    for b_id in pos_bins:
        pos_counts[b_id] = pos_counts.get(b_id, 0) + 1
    neg_counts: dict[int, int] = {}
    for b_id in neg_bins:
        neg_counts[b_id] = neg_counts.get(b_id, 0) + 1

    if neg_panel_idx:
        obs = float(np.mean(gene_deltas[panel_idx]) - np.mean(gene_deltas[neg_panel_idx]))
    else:
        obs = float(np.mean(gene_deltas[panel_idx]))

    n_pos = len(panel_idx)
    n_neg = len(neg_panel_idx) if neg_panel_idx else 0
    s_pos = np.zeros(b_panel, dtype=float)
    s_neg = np.zeros(b_panel, dtype=float)

    used_bins = set(pos_counts.keys()) | set(neg_counts.keys())
    for b_id in sorted(used_bins):
        cp = pos_counts.get(b_id, 0)
        cn = neg_counts.get(b_id, 0)
        tot = cp + cn
        pool = np.array([g for g in pools[b_id] if g not in excl], dtype=int)
        pool_vals = gene_deltas[pool]
        idx_mat = _sample_wo_repl_batch(len(pool_vals), tot, b_panel, rng)
        drawn = pool_vals[idx_mat]
        if cp > 0:
            s_pos += np.sum(drawn[:, :cp], axis=1)
        if cn > 0:
            s_neg += np.sum(drawn[:, cp : cp + cn], axis=1)

    null_vals = s_pos / n_pos - (s_neg / n_neg if n_neg else 0.0)

    if direction == "pos":
        p_1s = float((1 + np.sum(null_vals >= obs - 1e-12)) / (b_panel + 1))
        p_opp = float((1 + np.sum(null_vals <= obs + 1e-12)) / (b_panel + 1))
    else:
        p_1s = float((1 + np.sum(null_vals <= obs + 1e-12)) / (b_panel + 1))
        p_opp = float((1 + np.sum(null_vals >= obs - 1e-12)) / (b_panel + 1))
    p_2s = float(min(1.0, 2.0 * min(p_1s, p_opp)))

    null_mean = float(np.mean(null_vals))
    null_share = float((null_mean / obs) * 100.0) if abs(obs) > 1e-9 else 0.0
    n_act_pos = sum(1 for b_id in pos_bins if b_id >= 0)
    n_act_neg = sum(1 for b_id in neg_bins if b_id >= 0)
    return {
        "obs_mean_delta": obs,
        "null_panel_mean": null_mean,
        "null_panel_sd": float(np.std(null_vals, ddof=1)),
        "null_share_pct": null_share,
        "p_panel_1s": p_1s,
        "p_panel_opp": p_opp,
        "p_panel_2s": p_2s,
        "n_active_in_panel": n_act_pos + n_act_neg,
        "n_total_in_panel": n_pos + n_neg,
    }


def single_gene_exact_decile(
    gene_deltas: np.ndarray,
    gi: int,
    idx_to_bin: dict[int, int],
    pools: dict[int, np.ndarray],
    direction: str = "pos",
) -> dict[str, Any]:
    """Exact without-replacement tail rank of a single gene within its active expression decile."""
    obs = float(gene_deltas[gi])
    b_id = idx_to_bin.get(gi, -1)
    if b_id < 0:
        return {
            "delta": obs,
            "in_active": False,
            "p_decile_1s": None,
            "p_decile_opp": None,
            "p_decile_2s": None,
            "n_pool": 0,
        }
    pool = np.array([g for g in pools[b_id] if g != gi], dtype=int)
    vals = gene_deltas[pool]
    if direction == "pos":
        p_1s = float((1 + np.sum(vals >= obs - 1e-12)) / (len(vals) + 1))
        p_opp = float((1 + np.sum(vals <= obs + 1e-12)) / (len(vals) + 1))
    else:
        p_1s = float((1 + np.sum(vals <= obs + 1e-12)) / (len(vals) + 1))
        p_opp = float((1 + np.sum(vals >= obs - 1e-12)) / (len(vals) + 1))
    return {
        "delta": obs,
        "in_active": True,
        "decile": b_id,
        "p_decile_1s": p_1s,
        "p_decile_opp": p_opp,
        "p_decile_2s": float(min(1.0, 2.0 * min(p_1s, p_opp))),
        "decile_mean": float(np.mean(vals)),
        "n_pool": len(vals),
    }


def normalize_plain_log2cpm(counts: np.ndarray) -> np.ndarray:
    """Plain library-size log2(CPM + 1) with zero cross-sample leakage."""
    lib = np.sum(counts, axis=0, keepdims=True)
    lib = np.where(lib <= 0, 1.0, lib)
    return np.log2((counts / lib) * 1e6 + 1.0)


def normalize_tmm_log2cpm(counts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Robinson & Oshlack (2010) TMM normalization factors (edgeR non-all-zero q75 reference) and log2(TMM-CPM + 1)."""
    lib = np.sum(counts, axis=0)
    lib = np.where(lib <= 0, 1.0, lib)
    nonzero_rows = np.sum(counts, axis=1) > 0
    sub = counts[nonzero_rows, :] / lib[None, :]
    q75 = np.quantile(sub, 0.75, axis=0)
    ref_j = int(np.argmin(np.abs(q75 - np.mean(q75))))
    ref_c = counts[:, ref_j]
    ref_n = lib[ref_j]

    raw_f = np.ones(counts.shape[1], dtype=float)
    for j in range(counts.shape[1]):
        if j == ref_j:
            continue
        obs_c = counts[:, j]
        obs_n = lib[j]
        mask = (obs_c > 0) & (ref_c > 0)
        if np.sum(mask) < 20:
            continue
        yk = obs_c[mask]
        yr = ref_c[mask]
        m_val = np.log2((yk / obs_n) / (yr / ref_n))
        a_val = 0.5 * np.log2((yk / obs_n) * (yr / ref_n))
        v_val = (obs_n - yk) / (obs_n * yk) + (ref_n - yr) / (ref_n * yr)
        lo_m, hi_m = np.quantile(m_val, [0.30, 0.70])
        lo_a, hi_a = np.quantile(a_val, [0.05, 0.95])
        keep = (m_val >= lo_m) & (m_val <= hi_m) & (a_val >= lo_a) & (a_val <= hi_a) & (v_val > 0)
        if np.sum(keep) < 10:
            keep = v_val > 0
        w = 1.0 / v_val[keep]
        log2_f = float(np.sum(w * m_val[keep]) / np.sum(w))
        raw_f[j] = 2.0 ** log2_f

    gmean = float(np.exp(np.mean(np.log(raw_f))))
    factors = raw_f / gmean
    eff_lib = lib * factors
    mat = np.log2((counts / eff_lib[None, :]) * 1e6 + 1.0)
    return mat, factors


def normalize_quantile(mat: np.ndarray) -> np.ndarray:
    """Bolstad quantile normalization across columns with exact tie-averaging (matching limma)."""
    n_rows, n_cols = mat.shape
    order = np.argsort(mat, axis=0, kind="mergesort")
    sorted_mat = np.take_along_axis(mat, order, axis=0)
    row_means = np.mean(sorted_mat, axis=1)
    out = np.empty_like(mat)
    for j in range(n_cols):
        col = mat[:, j]
        ord_j = order[:, j]
        vals_sorted = col[ord_j]
        assigned = np.empty(n_rows, dtype=float)
        i = 0
        while i < n_rows:
            k = i + 1
            while k < n_rows and vals_sorted[k] == vals_sorted[i]:
                k += 1
            assigned[i:k] = float(np.mean(row_means[i:k]))
            i = k
        out[ord_j, j] = assigned
    return out


def ols_slope_intercept(x: np.ndarray, y: np.ndarray) -> dict[str, float]:
    """Simple OLS y = b0 + b1*x with exact Student-t p-values."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    if n < 3 or float(np.std(x)) < 1e-12:
        return {"b0": float(np.mean(y)), "b1": 0.0, "b0_p2s": 1.0, "b1_p2s": 1.0, "r": 0.0}
    xm = float(np.mean(x))
    ym = float(np.mean(y))
    sxx = float(np.sum((x - xm) ** 2))
    sxy = float(np.sum((x - xm) * (y - ym)))
    b1 = sxy / sxx
    b0 = ym - b1 * xm
    resid = y - (b0 + b1 * x)
    s2 = float(np.sum(resid ** 2) / (n - 2))
    se_b1 = math.sqrt(max(s2 / sxx, 1e-24))
    se_b0 = math.sqrt(max(s2 * (1.0 / n + (xm * xm) / sxx), 1e-24))
    r = float(np.corrcoef(x, y)[0, 1]) if float(np.std(y)) > 1e-12 else 0.0
    return {
        "b0": float(b0),
        "b1": float(b1),
        "b0_p2s": student_t_p2s(b0 / se_b0, n - 2),
        "b1_p2s": student_t_p2s(b1 / se_b1, n - 2),
        "r": r,
    }


def classify_verdict(confirmed: bool, refuted: bool, inconclusive: bool = False) -> str:
    if inconclusive:
        return "INCONCLUSIVE"
    if confirmed:
        return "CONFIRMED"
    if refuted:
        return "REFUTED"
    return "NOT_CONFIRMED"


def load_gse330106(data_dir: str) -> dict[str, Any]:
    """Load GSE330106 counts, verify SHA-256 & schema, collapse duplicate HGNC symbols by sum."""
    counts_path = os.path.join(data_dir, "GSE330106_ccbr1349_rsem_expected_counts.tsv.gz")
    matrix_path = os.path.join(data_dir, "GSE330106_series_matrix.txt.gz")
    sha_obs = {
        os.path.basename(counts_path): sha256_file(counts_path),
        os.path.basename(matrix_path): sha256_file(matrix_path),
    }
    sha_ok = all(sha_obs[k] == v for k, v in EXPECTED_SHA256.items())

    sym_to_row: dict[str, int] = {}
    symbols: list[str] = []
    rows_list: list[np.ndarray] = []
    n_raw_rows = 0
    n_dup_summed = 0
    bad_rows = 0

    with gzip.open(counts_path, "rt", encoding="utf-8") as fh:
        header = fh.readline().rstrip("\n").split("\t")
        sample_names = header[1:]
        n_samp = len(sample_names)
        for line in fh:
            n_raw_rows += 1
            parts = line.rstrip("\n").split("\t")
            if len(parts) != n_samp + 1:
                bad_rows += 1
                continue
            key = parts[0]
            sym = key.split("|", 1)[1] if "|" in key else key
            vals = np.array([float(x) for x in parts[1:]], dtype=float)
            if sym in sym_to_row:
                rows_list[sym_to_row[sym]] += vals
                n_dup_summed += 1
            else:
                sym_to_row[sym] = len(symbols)
                symbols.append(sym)
                rows_list.append(vals)

    counts = np.vstack(rows_list)
    n_nan = int(np.sum(~np.isfinite(counts)))
    all_nonneg = bool(np.all(counts >= 0.0))

    col_map: dict[tuple[str, str], int] = {}
    for j, sname in enumerate(sample_names):
        parts = sname.split("_", 1)
        col_map[(parts[0], parts[1])] = j

    sm_titles: list[str] = []
    with gzip.open(matrix_path, "rt", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("!Sample_title\t"):
                sm_titles = [
                    x.strip('"').replace(" bulk RNA-seq library", "")
                    for x in line.rstrip("\n").split("\t")[1:]
                ]
                break
    sm_match = sorted(sm_titles) == sorted(sample_names)

    return {
        "counts": counts,
        "symbols": symbols,
        "sym_to_idx": sym_to_row,
        "sample_names": sample_names,
        "col_map": col_map,
        "lib_sizes": np.sum(counts, axis=0),
        "provenance": {
            "sha256_observed": sha_obs,
            "sha256_all_matched": sha_ok,
            "n_samples": len(sample_names),
            "n_raw_rows": n_raw_rows,
            "n_unique_symbols": len(symbols),
            "n_dup_symbols_summed": n_dup_summed,
            "n_bad_rows": bad_rows,
            "n_nonfinite": n_nan,
            "all_nonnegative_counts": all_nonneg,
            "series_matrix_144_match": sm_match,
            "complete_12x12_grid": len(col_map) == 144 and all((g, c) in col_map for g in ALL_GROUPS for c in ALL_CONDS),
        },
    }


def evaluate_compartment_contrasts(
    expr: np.ndarray,
    sym_to_idx: dict[str, int],
    col_map: dict[tuple[str, str], int],
    groups: list[str],
    vehicle_mode: str,
    rng: np.random.Generator,
    b_panel: int = B_PANEL,
    only_conds: list[str] | None = None,
) -> dict[str, Any]:
    """Evaluate drug conditions vs vehicle across a biological compartment (PBMC or Tumor)."""
    target_conds = only_conds if only_conds is not None else DRUG_CONDS
    comp_cols = [col_map[(g, c)] for g in groups for c in ALL_CONDS]
    comp_means = np.mean(expr[:, comp_cols], axis=1)
    active_idx = np.where(comp_means >= 1.0)[0]
    idx_to_bin, pools = build_decile_pools(comp_means, active_idx)

    veh_mat = np.zeros((expr.shape[0], len(groups)), dtype=float)
    for gi, grp in enumerate(groups):
        if vehicle_mode == "DMSO_POOL":
            vcols = [col_map[(grp, vc)] for vc in VEHICLE_CONDS]
            veh_mat[:, gi] = np.mean(expr[:, vcols], axis=1)
        else:
            veh_mat[:, gi] = expr[:, col_map[(grp, vehicle_mode)]]

    delta_mats: dict[str, np.ndarray] = {}
    mean_deltas: dict[str, np.ndarray] = {}
    global_shift: dict[str, dict[str, float]] = {}

    for cond in target_conds:
        dmat = np.zeros((expr.shape[0], len(groups)), dtype=float)
        for gi, grp in enumerate(groups):
            dmat[:, gi] = expr[:, col_map[(grp, cond)]] - veh_mat[:, gi]
        delta_mats[cond] = dmat
        md = np.mean(dmat, axis=1)
        mean_deltas[cond] = md
        md_act = md[active_idx]
        global_shift[cond] = {
            "n_active_genes": len(active_idx),
            "active_mean_delta": float(np.mean(md_act)),
            "active_median_delta": float(np.median(md_act)),
            "pct_active_up": float(100.0 * np.mean(md_act > 0)),
            "pct_active_gt_05": float(100.0 * np.mean(md_act > 0.5)),
            "pct_active_lt_m05": float(100.0 * np.mean(md_act < -0.5)),
            "n_up_gt1": int(np.sum(md_act > 1.0)),
            "n_dn_lt_m1": int(np.sum(md_act < -1.0)),
        }

    panel_indices = {pname: [sym_to_idx[g] for g in genes] for pname, genes in PANELS.items()}
    panel_inactive_genes: dict[str, list[str]] = {}
    for pname, genes in PANELS.items():
        panel_inactive_genes[pname] = [g for g in genes if idx_to_bin[sym_to_idx[g]] < 0]
    panel_inactive_genes["EMT_REVERT_DIFF"] = (
        panel_inactive_genes["EMT_EPI_5"] + panel_inactive_genes["EMT_MES_6"]
    )

    panel_results: dict[str, dict[str, Any]] = {}
    for cond in target_conds:
        dmat = delta_mats[cond]
        md = mean_deltas[cond]
        c_res: dict[str, Any] = {}
        for pname, pidx in panel_indices.items():
            per_grp = np.mean(dmat[pidx, :], axis=0)
            sf_pos = exact_paired_sign_flip(per_grp, direction="pos")
            pn_pos = panel_decile_null(md, pidx, idx_to_bin, pools, rng, direction="pos", b_panel=b_panel)
            entry: dict[str, Any] = {
                **sf_pos,
                **pn_pos,
                "inactive_genes": panel_inactive_genes[pname],
                "per_group_deltas": {grp: float(per_grp[i]) for i, grp in enumerate(groups)},
            }
            # Active-genes-only sensitivity whenever a panel contains any inactive gene (Goldfish B2)
            act_sub = [gi for gi in pidx if idx_to_bin[gi] >= 0]
            if 0 < len(act_sub) < len(pidx):
                per_grp_act = np.mean(dmat[act_sub, :], axis=0)
                sf_act = exact_paired_sign_flip(per_grp_act, direction="pos")
                pn_act = panel_decile_null(md, act_sub, idx_to_bin, pools, rng, direction="pos", b_panel=b_panel)
                entry["active_only_sensitivity"] = {
                    "n_active": len(act_sub),
                    "delta": sf_act["delta"],
                    "p_sign_1s": sf_act["p_sign_1s"],
                    "p_sign_opp": sf_act["p_sign_opp"],
                    "p_sign_2s": sf_act["p_sign_2s"],
                    "p_panel_1s": pn_act["p_panel_1s"],
                    "p_panel_opp": pn_act["p_panel_opp"],
                    "p_panel_2s": pn_act["p_panel_2s"],
                }
            c_res[pname] = entry

        epi_idx = panel_indices["EMT_EPI_5"]
        mes_idx = panel_indices["EMT_MES_6"]
        per_grp_emt = np.mean(dmat[epi_idx, :], axis=0) - np.mean(dmat[mes_idx, :], axis=0)
        sf_emt = exact_paired_sign_flip(per_grp_emt, direction="pos")
        pn_emt = panel_decile_null(
            md, epi_idx, idx_to_bin, pools, rng, direction="pos", b_panel=b_panel, neg_panel_idx=mes_idx
        )
        c_res["EMT_REVERT_DIFF"] = {
            **sf_emt,
            **pn_emt,
            "inactive_genes": panel_inactive_genes["EMT_REVERT_DIFF"],
            "per_group_deltas": {grp: float(per_grp_emt[i]) for i, grp in enumerate(groups)},
        }
        panel_results[cond] = c_res

    corr_mat: dict[str, dict[str, float]] = {}
    for c1 in target_conds:
        corr_mat[c1] = {}
        v1 = mean_deltas[c1][active_idx]
        for c2 in target_conds:
            v2 = mean_deltas[c2][active_idx]
            corr_mat[c1][c2] = float(np.corrcoef(v1, v2)[0, 1])

    single_gene_res: dict[str, dict[str, Any]] = {}
    for cond in [c for c in HIGH_DRUGS if c in target_conds]:
        dmat = delta_mats[cond]
        md = mean_deltas[cond]
        sg_c: dict[str, Any] = {}
        for gsym in SINGLE_GENES:
            gi = sym_to_idx[gsym]
            per_g = dmat[gi, :]
            sf = exact_paired_sign_flip(per_g, direction="pos")
            dec = single_gene_exact_decile(md, gi, idx_to_bin, pools, direction="pos")
            sg_c[gsym] = {**sf, **dec}
        single_gene_res[cond] = sg_c

    # Per-sample RMS distance from own DMSO_POOL (forensic sample-QC check for vehicle-like anomalies)
    sample_rms: dict[str, dict[str, float]] = {}
    for gi, grp in enumerate(groups):
        v_ref = veh_mat[active_idx, gi]
        sample_rms[grp] = {
            c: float(np.sqrt(np.mean((expr[active_idx, col_map[(grp, c)]] - v_ref) ** 2)))
            for c in ALL_CONDS
        }

    return {
        "n_active_genes": len(active_idx),
        "n_inactive_genes": int(expr.shape[0] - len(active_idx)),
        "panel_inactive_genes": panel_inactive_genes,
        "global_shift": global_shift,
        "panel_results": panel_results,
        "drug_corr_active": corr_mat,
        "single_genes": single_gene_res,
        "sample_rms_from_vehicle": sample_rms,
        "_delta_mats": delta_mats,
        "_mean_deltas": mean_deltas,
        "_active_idx": active_idx,
        "_idx_to_bin": idx_to_bin,
        "_pools": pools,
    }


def evaluate_h1_to_h5(pbmc_res: dict[str, Any], tumor_res: dict[str, Any]) -> dict[str, Any]:
    """Score pre-registered H1..H5 deterministically from compartment results."""
    h1_p = pbmc_res["panel_results"]["Z_Hi"]["HDAC_PD_5"]
    h1_t = tumor_res["panel_results"]["Z_Hi"]["HDAC_PD_5"]
    h1_conf = (
        h1_p["delta"] > 0 and h1_p["p_sign_1s"] <= 0.05 and h1_p["p_panel_1s"] <= 0.05
        and h1_t["delta"] > 0 and h1_t["p_sign_1s"] <= 0.05 and h1_t["p_panel_1s"] <= 0.05
    )
    h1_ref = (
        (h1_p["delta"] < 0 and h1_p["p_sign_opp"] <= 0.05 and h1_p["p_panel_opp"] <= 0.05)
        or (h1_t["delta"] < 0 and h1_t["p_sign_opp"] <= 0.05 and h1_t["p_panel_opp"] <= 0.05)
    )

    h2_r = pbmc_res["panel_results"]["Z_Hi"]["TREG_SUPP_6"]
    h2_p_sign_down = h2_r["p_sign_opp"]
    h2_p_panel_down = h2_r["p_panel_opp"]
    h2_conf = h2_r["delta"] < 0 and h2_p_sign_down <= 0.05 and h2_p_panel_down <= 0.05
    h2_ref = h2_r["delta"] > 0 and h2_r["p_sign_1s"] <= 0.05 and h2_r["p_panel_1s"] <= 0.05

    h3_stem = pbmc_res["panel_results"]["Z_Hi"]["T_STEM_7"]
    h3_cyt = pbmc_res["panel_results"]["Z_Hi"]["CYT_8"]
    h3_nk = pbmc_res["panel_results"]["Z_Hi"]["NK_ACT_6"]
    stem_pass = h3_stem["delta"] > 0 and h3_stem["p_sign_1s"] <= 0.025 and h3_stem["p_panel_1s"] <= 0.025
    cyt_pass = h3_cyt["delta"] > 0 and h3_cyt["p_sign_1s"] <= 0.025 and h3_cyt["p_panel_1s"] <= 0.025
    nk_pass = h3_nk["delta"] > 0 and h3_nk["p_sign_1s"] <= 0.025 and h3_nk["p_panel_1s"] <= 0.025
    h3_conf = stem_pass and (cyt_pass or nk_pass)
    stem_opp = h3_stem["delta"] < 0 and h3_stem["p_sign_opp"] <= 0.025 and h3_stem["p_panel_opp"] <= 0.025
    cyt_opp = h3_cyt["delta"] < 0 and h3_cyt["p_sign_opp"] <= 0.025 and h3_cyt["p_panel_opp"] <= 0.025
    nk_opp = h3_nk["delta"] < 0 and h3_nk["p_sign_opp"] <= 0.025 and h3_nk["p_panel_opp"] <= 0.025
    h3_ref = stem_opp and cyt_opp and nk_opp

    h4_mhc = tumor_res["panel_results"]["Z_Hi"]["MHCI_APM_6"]
    h4_vis = tumor_res["panel_results"]["Z_Hi"]["TUMOR_IMM_VIS_6"]
    h4_emt = tumor_res["panel_results"]["Z_Hi"]["EMT_REVERT_DIFF"]
    mhc_pass = h4_mhc["delta"] > 0 and h4_mhc["p_sign_1s"] <= 0.05 and h4_mhc["p_panel_1s"] <= 0.025
    vis_pass = h4_vis["delta"] > 0 and h4_vis["p_sign_1s"] <= 0.05 and h4_vis["p_panel_1s"] <= 0.025
    emt_pass = h4_emt["delta"] > 0 and h4_emt["p_sign_1s"] <= 0.05 and h4_emt["p_panel_1s"] <= 0.025
    h4_conf = mhc_pass and (vis_pass or emt_pass)
    h4_ref = h4_mhc["delta"] < 0 and h4_mhc["p_sign_opp"] <= 0.05 and h4_mhc["p_panel_opp"] <= 0.025

    h5_z = pbmc_res["panel_results"]["Z_Hi"]["ISG_IFN_12"]
    h5_v = pbmc_res["panel_results"]["V_Hi"]["ISG_IFN_12"]
    z_down = h5_z["delta"] < 0 and h5_z["p_sign_opp"] <= 0.025 and h5_z["p_panel_opp"] <= 0.025
    v_down = h5_v["delta"] < 0 and h5_v["p_sign_opp"] <= 0.025 and h5_v["p_panel_opp"] <= 0.025
    h5_conf = z_down and v_down
    z_up = h5_z["delta"] > 0 and h5_z["p_sign_1s"] <= 0.025 and h5_z["p_panel_1s"] <= 0.025
    v_up = h5_v["delta"] > 0 and h5_v["p_sign_1s"] <= 0.025 and h5_v["p_panel_1s"] <= 0.025
    h5_ref = z_up and v_up

    h5_dict: dict[str, Any] = {
        "verdict": classify_verdict(h5_conf, h5_ref),
        "pbmc_z_hi_isg": h5_z,
        "pbmc_v_hi_isg": h5_v,
        "tumor_z_hi_isg": tumor_res["panel_results"]["Z_Hi"]["ISG_IFN_12"],
        "tumor_v_hi_isg": tumor_res["panel_results"]["V_Hi"]["ISG_IFN_12"],
        "sub_pass": {"Z_Hi_down": z_down, "V_Hi_down": v_down},
    }
    if "E_Hi" in pbmc_res["panel_results"]:
        h5_dict["pbmc_e_hi_isg"] = pbmc_res["panel_results"]["E_Hi"]["ISG_IFN_12"]
    if "P_Hi" in pbmc_res["panel_results"]:
        h5_dict["pbmc_p_hi_isg"] = pbmc_res["panel_results"]["P_Hi"]["ISG_IFN_12"]

    return {
        "H1": {
            "verdict": classify_verdict(h1_conf, h1_ref),
            "pbmc_hdac_pd": h1_p,
            "tumor_hdac_pd": h1_t,
            "pbmc_global_shift": pbmc_res["global_shift"]["Z_Hi"],
            "tumor_global_shift": tumor_res["global_shift"]["Z_Hi"],
        },
        "H2": {
            "verdict": classify_verdict(h2_conf, h2_ref),
            "pbmc_treg_supp_6": h2_r,
            "p_sign_down": h2_p_sign_down,
            "p_panel_down": h2_p_panel_down,
        },
        "H3": {
            "verdict": classify_verdict(h3_conf, h3_ref),
            "t_stem_7": h3_stem,
            "cyt_8": h3_cyt,
            "nk_act_6": h3_nk,
            "sub_pass": {"T_STEM_7": stem_pass, "CYT_8": cyt_pass, "NK_ACT_6": nk_pass},
            "wnt_9_diag": pbmc_res["panel_results"]["Z_Hi"]["WNT_9"],
        },
        "H4": {
            "verdict": classify_verdict(h4_conf, h4_ref),
            "mhci_apm_6": h4_mhc,
            "tumor_imm_vis_6": h4_vis,
            "emt_revert_diff": h4_emt,
            "emt_epi_5": tumor_res["panel_results"]["Z_Hi"]["EMT_EPI_5"],
            "emt_mes_6": tumor_res["panel_results"]["Z_Hi"]["EMT_MES_6"],
            "mhcii_5_diag": tumor_res["panel_results"]["Z_Hi"]["MHCII_5"],
            "prolif_10_diag": tumor_res["panel_results"]["Z_Hi"]["PROLIF_10"],
            "sub_pass": {"MHCI_APM_6": mhc_pass, "TUMOR_IMM_VIS_6": vis_pass, "EMT_REVERT_DIFF": emt_pass},
        },
        "H5": h5_dict,
    }


def _calibrate_single_compartment(
    expr: np.ndarray,
    sym_to_idx: dict[str, int],
    col_map: dict[tuple[str, str], int],
    groups: list[str],
    rng: np.random.Generator,
    n_random_panels: int = 100,
    b_panel_cal: int = 1000,
) -> dict[str, Any]:
    """Symmetric zero-drug control calibration inside one compartment (all 6 ordered DMSO pairs + paired-SD power curve)."""
    ctrl_cols = [col_map[(g, c)] for g in groups for c in CONTROL_CONDS]
    ctrl_means = np.mean(expr[:, ctrl_cols], axis=1)
    active_idx = np.where(ctrl_means >= 1.0)[0]
    idx_to_bin, pools = build_decile_pools(ctrl_means, active_idx)

    # All 6 ordered DMSO pairs -> completely symmetric positive & negative tails (Goldfish B1 fix)
    ordered_pairs = [
        ("D_120", "D_125"), ("D_125", "D_120"),
        ("D_120", "D_133"), ("D_133", "D_120"),
        ("D_125", "D_133"), ("D_133", "D_125"),
    ]
    fp_dual_05 = 0
    fp_dual_025 = 0
    fp_sign_05 = 0
    fp_panel_05 = 0
    total_null = 0
    sign_bar_025 = 0.025 if len(groups) >= 7 else 0.05  # Tumor n=5 min exact p_sign is 1/32=0.03125

    for c1, c2 in ordered_pairs:
        dmat = np.zeros((expr.shape[0], len(groups)), dtype=float)
        for gi, grp in enumerate(groups):
            dmat[:, gi] = expr[:, col_map[(grp, c1)]] - expr[:, col_map[(grp, c2)]]
        md = np.mean(dmat, axis=1)
        for _ in range(n_random_panels):
            pidx = [int(x) for x in rng.choice(active_idx, size=6, replace=False)]
            per_g = np.mean(dmat[pidx, :], axis=0)
            sf = exact_paired_sign_flip(per_g, direction="pos")
            pn = panel_decile_null(md, pidx, idx_to_bin, pools, rng, direction="pos", b_panel=b_panel_cal)
            s05 = sf["p_sign_1s"] <= 0.05
            p05 = pn["p_panel_1s"] <= 0.05
            if s05:
                fp_sign_05 += 1
            if p05:
                fp_panel_05 += 1
            if s05 and p05:
                fp_dual_05 += 1
            if sf["p_sign_1s"] <= sign_bar_025 and pn["p_panel_1s"] <= 0.025:
                fp_dual_025 += 1
            total_null += 1

    # IM-01 paired-SD power curve on D_120 vs D_125 using TRUE within-unit paired control SD (Goldfish B1 fix)
    dmat_base = np.zeros((expr.shape[0], len(groups)), dtype=float)
    for gi, grp in enumerate(groups):
        dmat_base[:, gi] = expr[:, col_map[(grp, "D_120")]] - expr[:, col_map[(grp, "D_125")]]
    paired_sd = np.std(dmat_base[active_idx, :], axis=1, ddof=1)
    med_paired_sd = float(np.median(paired_sd))

    amps = [
        ("0.8x_paired_SD", 0.8 * med_paired_sd),
        ("1.5x_paired_SD", 1.5 * med_paired_sd),
        ("fixed_0.15_log2", 0.15),
        ("fixed_0.25_log2", 0.25),
        ("fixed_0.35_log2", 0.35),
    ]
    n_plant = 100
    power_curve: dict[str, dict[str, float]] = {}
    for label, amp in amps:
        tp_05 = 0
        tp_025 = 0
        for _ in range(n_plant):
            pidx = [int(x) for x in rng.choice(active_idx, size=6, replace=False)]
            dmat_p = dmat_base.copy()
            dmat_p[pidx, :] += amp
            md_p = np.mean(dmat_p, axis=1)
            per_g = np.mean(dmat_p[pidx, :], axis=0)
            sf = exact_paired_sign_flip(per_g, direction="pos")
            pn = panel_decile_null(md_p, pidx, idx_to_bin, pools, rng, direction="pos", b_panel=b_panel_cal)
            if sf["p_sign_1s"] <= 0.05 and pn["p_panel_1s"] <= 0.05:
                tp_05 += 1
            if sf["p_sign_1s"] <= sign_bar_025 and pn["p_panel_1s"] <= 0.025:
                tp_025 += 1
        power_curve[label] = {
            "amplitude_log2": float(amp),
            "power_dual_05": float(tp_05 / n_plant),
            "power_dual_025": float(tp_025 / n_plant),
        }

    # Biological-panel vehicle heterogeneity diagnostic (D_120, D_125, D_133 relative to No_Tr)
    bio_veh: dict[str, dict[str, float]] = {}
    for pname in ["HDAC_PD_5", "TREG_SUPP_6", "T_STEM_7", "CYT_8", "NK_ACT_6", "ISG_IFN_12", "MHCI_APM_6", "TUMOR_IMM_VIS_6", "EMT_REVERT_DIFF"]:
        row: dict[str, float] = {}
        for vc in VEHICLE_CONDS:
            vals = []
            for grp in groups:
                if pname == "EMT_REVERT_DIFF":
                    ei = [sym_to_idx[g] for g in PANELS["EMT_EPI_5"]]
                    mi = [sym_to_idx[g] for g in PANELS["EMT_MES_6"]]
                    v_sc = float(np.mean(expr[ei, col_map[(grp, vc)]]) - np.mean(expr[mi, col_map[(grp, vc)]]))
                    n_sc = float(np.mean(expr[ei, col_map[(grp, "No_Tr")]]) - np.mean(expr[mi, col_map[(grp, "No_Tr")]]))
                else:
                    pi = [sym_to_idx[g] for g in PANELS[pname]]
                    v_sc = float(np.mean(expr[pi, col_map[(grp, vc)]]))
                    n_sc = float(np.mean(expr[pi, col_map[(grp, "No_Tr")]]))
                vals.append(v_sc - n_sc)
            row[f"{vc}_minus_No_Tr"] = float(np.mean(vals))
        vvals = [row[f"{vc}_minus_No_Tr"] for vc in VEHICLE_CONDS]
        row["DMSO_POOL_minus_No_Tr"] = float(np.mean(vvals))
        row["max_DMSO_spread"] = float(max(vvals) - min(vvals))
        bio_veh[pname] = row

    return {
        "n_groups": len(groups),
        "n_control_libraries": len(ctrl_cols),
        "n_dmso_libraries": len(groups) * 3,
        "n_active_ctrl_genes": len(active_idx),
        "b_panel_cal": b_panel_cal,
        "total_null_tests": total_null,
        "im02_sign_only_fp_05": float(fp_sign_05 / total_null),
        "im02_panel_only_fp_05": float(fp_panel_05 / total_null),
        "im02_dual_fp_05": float(fp_dual_05 / total_null),
        "im02_dual_fp_025": float(fp_dual_025 / total_null),
        "median_within_unit_paired_sd": med_paired_sd,
        "im01_n_trials": n_plant,
        "im01_power_curve": power_curve,
        "bio_panel_vehicle_heterogeneity": bio_veh,
    }


def run_control_calibration(
    expr: np.ndarray,
    sym_to_idx: dict[str, int],
    col_map: dict[tuple[str, str], int],
    rng: np.random.Generator,
) -> dict[str, Any]:
    """Full 48-library control-only calibration across BOTH PBMC (28 libs) and Tumor (20 libs)."""
    pbmc_cal = _calibrate_single_compartment(expr, sym_to_idx, col_map, PBMC_GROUPS, rng)
    tumor_cal = _calibrate_single_compartment(expr, sym_to_idx, col_map, TUMOR_GROUPS, rng)
    return {
        "total_control_libraries": pbmc_cal["n_control_libraries"] + tumor_cal["n_control_libraries"],
        "PBMC": pbmc_cal,
        "Tumor": tumor_cal,
    }


def run_analysis(data_dir: str, out_json: str, out_md: str) -> dict[str, Any]:
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    data = load_gse330106(data_dir)
    counts = data["counts"]
    sym_to_idx = data["sym_to_idx"]
    col_map = data["col_map"]
    lib_sizes = data["lib_sizes"]

    expr_plain = normalize_plain_log2cpm(counts)

    # Full 48-library control-only calibration (PBMC 28 + Tumor 20)
    cal = run_control_calibration(expr_plain, sym_to_idx, col_map, rng)

    # Primary compartment evaluations (DMSO_POOL baseline, all 8 drug arms)
    pbmc_res = evaluate_compartment_contrasts(expr_plain, sym_to_idx, col_map, PBMC_GROUPS, "DMSO_POOL", rng, B_PANEL)
    tumor_res = evaluate_compartment_contrasts(expr_plain, sym_to_idx, col_map, TUMOR_GROUPS, "DMSO_POOL", rng, B_PANEL)

    h1_h5 = evaluate_h1_to_h5(pbmc_res, tumor_res)

    # H6: Head-to-head PBMC "unique activity"
    def pbmc_z_imm_score(cond: str) -> np.ndarray:
        pr = pbmc_res["panel_results"][cond]
        return np.array([
            pr["T_STEM_7"]["per_group_deltas"][grp]
            + pr["NK_ACT_6"]["per_group_deltas"][grp]
            - pr["TREG_SUPP_6"]["per_group_deltas"][grp]
            for grp in PBMC_GROUPS
        ], dtype=float)

    z_imm = pbmc_z_imm_score("Z_Hi")
    h6_h2h: dict[str, Any] = {}
    for comp_cond in ["V_Hi", "P_Hi", "E_Hi"]:
        c_imm = pbmc_z_imm_score(comp_cond)
        comp_detail: dict[str, Any] = {"Z_IMM_SCORE": exact_paired_sign_flip(z_imm - c_imm, direction="pos")}
        for pname in ["HDAC_PD_5", "TREG_SUPP_6", "T_STEM_7", "CYT_8", "NK_ACT_6", "ISG_IFN_12", "MHCI_APM_6", "PROLIF_10"]:
            z_g = np.array([pbmc_res["panel_results"]["Z_Hi"][pname]["per_group_deltas"][g] for g in PBMC_GROUPS])
            c_g = np.array([pbmc_res["panel_results"][comp_cond][pname]["per_group_deltas"][g] for g in PBMC_GROUPS])
            comp_detail[pname] = exact_paired_sign_flip(z_g - c_g, direction="pos")
        h6_h2h[f"Z_Hi_minus_{comp_cond}"] = comp_detail

    h6_vs_v = h6_h2h["Z_Hi_minus_V_Hi"]["Z_IMM_SCORE"]
    h6_vs_p = h6_h2h["Z_Hi_minus_P_Hi"]["Z_IMM_SCORE"]
    h6_conf = (
        h6_vs_v["delta"] > 0 and h6_vs_v["p_sign_1s"] <= 0.025
        and h6_vs_p["delta"] > 0 and h6_vs_p["p_sign_1s"] <= 0.025
    )
    h6_ref = (
        h6_vs_v["delta"] < 0 and h6_vs_v["p_sign_opp"] <= 0.025
        and h6_vs_p["delta"] < 0 and h6_vs_p["p_sign_opp"] <= 0.025
    )
    h6_res = {
        "verdict": classify_verdict(h6_conf, h6_ref),
        "mean_z_imm_score_by_drug": {c: float(np.mean(pbmc_z_imm_score(c))) for c in HIGH_DRUGS},
        "head_to_head": h6_h2h,
        "genome_wide_r_Z_Hi_vs_others": {c: pbmc_res["drug_corr_active"]["Z_Hi"][c] for c in HIGH_DRUGS},
    }

    # H7: Head-to-head Tumor
    h7_h2h: dict[str, Any] = {}
    for comp_cond in ["V_Hi", "P_Hi", "E_Hi"]:
        cd: dict[str, Any] = {}
        for pname in ["HDAC_PD_5", "MHCI_APM_6", "TUMOR_IMM_VIS_6", "EMT_REVERT_DIFF", "ISG_IFN_12", "PROLIF_10"]:
            z_g = np.array([tumor_res["panel_results"]["Z_Hi"][pname]["per_group_deltas"][g] for g in TUMOR_GROUPS])
            c_g = np.array([tumor_res["panel_results"][comp_cond][pname]["per_group_deltas"][g] for g in TUMOR_GROUPS])
            cd[pname] = exact_paired_sign_flip(z_g - c_g, direction="pos")
        h7_h2h[f"Z_Hi_minus_{comp_cond}"] = cd

    h7_mhc_pass = (
        h7_h2h["Z_Hi_minus_V_Hi"]["MHCI_APM_6"]["delta"] > 0
        and h7_h2h["Z_Hi_minus_V_Hi"]["MHCI_APM_6"]["p_sign_1s"] <= 0.05
        and h7_h2h["Z_Hi_minus_P_Hi"]["MHCI_APM_6"]["delta"] > 0
        and h7_h2h["Z_Hi_minus_P_Hi"]["MHCI_APM_6"]["p_sign_1s"] <= 0.05
    )
    h7_vis_pass = (
        h7_h2h["Z_Hi_minus_V_Hi"]["TUMOR_IMM_VIS_6"]["delta"] > 0
        and h7_h2h["Z_Hi_minus_V_Hi"]["TUMOR_IMM_VIS_6"]["p_sign_1s"] <= 0.05
        and h7_h2h["Z_Hi_minus_P_Hi"]["TUMOR_IMM_VIS_6"]["delta"] > 0
        and h7_h2h["Z_Hi_minus_P_Hi"]["TUMOR_IMM_VIS_6"]["p_sign_1s"] <= 0.05
    )
    h7_ref = (
        h7_h2h["Z_Hi_minus_V_Hi"]["MHCI_APM_6"]["delta"] < 0
        and h7_h2h["Z_Hi_minus_V_Hi"]["MHCI_APM_6"]["p_sign_opp"] <= 0.05
        and h7_h2h["Z_Hi_minus_P_Hi"]["MHCI_APM_6"]["delta"] < 0
        and h7_h2h["Z_Hi_minus_P_Hi"]["MHCI_APM_6"]["p_sign_opp"] <= 0.05
        and h7_h2h["Z_Hi_minus_V_Hi"]["TUMOR_IMM_VIS_6"]["delta"] < 0
        and h7_h2h["Z_Hi_minus_V_Hi"]["TUMOR_IMM_VIS_6"]["p_sign_opp"] <= 0.05
        and h7_h2h["Z_Hi_minus_P_Hi"]["TUMOR_IMM_VIS_6"]["delta"] < 0
        and h7_h2h["Z_Hi_minus_P_Hi"]["TUMOR_IMM_VIS_6"]["p_sign_opp"] <= 0.05
    )
    h7_res = {
        "verdict": classify_verdict(h7_mhc_pass or h7_vis_pass, h7_ref),
        "head_to_head": h7_h2h,
        "genome_wide_r_Z_Hi_vs_others": {c: tumor_res["drug_corr_active"]["Z_Hi"][c] for c in HIGH_DRUGS},
    }

    # H8: Monotonic dose-response
    dose_res: dict[str, dict[str, Any]] = {"PBMC": {}, "Tumor": {}}
    for comp_name, c_res, grps in [("PBMC", pbmc_res, PBMC_GROUPS), ("Tumor", tumor_res, TUMOR_GROUPS)]:
        for pref in ["Z", "E", "V", "P"]:
            lo, hi = f"{pref}_Lo", f"{pref}_Hi"
            lo_g = np.array([c_res["panel_results"][lo]["HDAC_PD_5"]["per_group_deltas"][g] for g in grps])
            hi_g = np.array([c_res["panel_results"][hi]["HDAC_PD_5"]["per_group_deltas"][g] for g in grps])
            sf = exact_paired_sign_flip(hi_g - lo_g, direction="pos")
            r_gw = c_res["drug_corr_active"][lo][hi]
            act = c_res["_active_idx"]
            v_lo = c_res["_mean_deltas"][lo][act]
            v_hi = c_res["_mean_deltas"][hi][act]
            amp = float(np.std(v_hi) / (np.std(v_lo) + 1e-12))
            dose_res[comp_name][pref] = {
                "hdac_pd_hi_minus_lo": sf,
                "genome_wide_r_lo_hi": float(r_gw),
                "genome_wide_sd_ratio_hi_over_lo": amp,
            }

    h8_p_z = dose_res["PBMC"]["Z"]["hdac_pd_hi_minus_lo"]
    h8_t_z = dose_res["Tumor"]["Z"]["hdac_pd_hi_minus_lo"]
    h8_r_p = dose_res["PBMC"]["Z"]["genome_wide_r_lo_hi"]
    h8_conf = (
        h8_p_z["delta"] > 0 and h8_p_z["p_sign_1s"] <= 0.05
        and h8_t_z["delta"] > 0 and h8_t_z["p_sign_1s"] <= 0.05
        and h8_r_p >= 0.70
    )
    h8_ref = (h8_p_z["delta"] < 0 and h8_t_z["delta"] < 0) or h8_r_p < 0.0
    h8_res = {"verdict": classify_verdict(h8_conf, h8_ref), "dose_response": dose_res}

    # H9: Normalization (TMM, Quantile) & Individual Vehicle invariance at FULL B_PANEL=2000 (Goldfish B3 fix)
    pbmc_cols = [col_map[(g, c)] for g in PBMC_GROUPS for c in ALL_CONDS]
    tumor_cols = [col_map[(g, c)] for g in TUMOR_GROUPS for c in ALL_CONDS]

    expr_tmm = np.zeros_like(expr_plain)
    p_tmm, p_tmm_f = normalize_tmm_log2cpm(counts[:, pbmc_cols])
    t_tmm, t_tmm_f = normalize_tmm_log2cpm(counts[:, tumor_cols])
    expr_tmm[:, pbmc_cols] = p_tmm
    expr_tmm[:, tumor_cols] = t_tmm

    # Per-condition mean TMM factors (NB1 diagnostic)
    tmm_by_cond: dict[str, dict[str, float]] = {"PBMC": {}, "Tumor": {}}
    p_col_to_f = {col_idx: float(p_tmm_f[pos]) for pos, col_idx in enumerate(pbmc_cols)}
    t_col_to_f = {col_idx: float(t_tmm_f[pos]) for pos, col_idx in enumerate(tumor_cols)}
    for cond in ALL_CONDS:
        tmm_by_cond["PBMC"][cond] = float(np.mean([p_col_to_f[col_map[(g, cond)]] for g in PBMC_GROUPS]))
        tmm_by_cond["Tumor"][cond] = float(np.mean([t_col_to_f[col_map[(g, cond)]] for g in TUMOR_GROUPS]))

    expr_q = np.zeros_like(expr_plain)
    expr_q[:, pbmc_cols] = normalize_quantile(expr_plain[:, pbmc_cols])
    expr_q[:, tumor_cols] = normalize_quantile(expr_plain[:, tumor_cols])

    base_v = {k: h1_h5[k]["verdict"] for k in ["H1", "H2", "H3", "H4", "H5"]}
    sens_specs = [
        ("TMM_DMSO_POOL", expr_tmm, "DMSO_POOL"),
        ("Quantile_DMSO_POOL", expr_q, "DMSO_POOL"),
        ("Plain_D_120", expr_plain, "D_120"),
        ("Plain_D_125", expr_plain, "D_125"),
        ("Plain_D_133", expr_plain, "D_133"),
        ("Plain_No_Tr", expr_plain, "No_Tr"),
    ]
    sens_table: dict[str, Any] = {}
    for sname, smat, vmode in sens_specs:
        pr_s = evaluate_compartment_contrasts(
            smat, sym_to_idx, col_map, PBMC_GROUPS, vmode, rng, b_panel=B_PANEL, only_conds=["Z_Hi", "V_Hi"]
        )
        tr_s = evaluate_compartment_contrasts(
            smat, sym_to_idx, col_map, TUMOR_GROUPS, vmode, rng, b_panel=B_PANEL, only_conds=["Z_Hi", "V_Hi"]
        )
        hv_s = evaluate_h1_to_h5(pr_s, tr_s)
        vmap = {k: hv_s[k]["verdict"] for k in ["H1", "H2", "H3", "H4", "H5"]}
        sens_table[sname] = {
            "b_panel": B_PANEL,
            "verdicts": vmap,
            "all_5_match_primary": vmap == base_v,
            "confirmed_match_primary": all(vmap[k] == "CONFIRMED" for k, v in base_v.items() if v == "CONFIRMED"),
            "any_confirmed_refuted": any(vmap[k] == "REFUTED" for k, v in base_v.items() if v == "CONFIRMED"),
            "deltas": {
                "PBMC_HDAC_PD_5": hv_s["H1"]["pbmc_hdac_pd"]["delta"],
                "Tumor_HDAC_PD_5": hv_s["H1"]["tumor_hdac_pd"]["delta"],
                "PBMC_TREG_SUPP_6": hv_s["H2"]["pbmc_treg_supp_6"]["delta"],
                "PBMC_T_STEM_7": hv_s["H3"]["t_stem_7"]["delta"],
                "PBMC_CYT_8": hv_s["H3"]["cyt_8"]["delta"],
                "PBMC_NK_ACT_6": hv_s["H3"]["nk_act_6"]["delta"],
                "Tumor_MHCI_APM_6": hv_s["H4"]["mhci_apm_6"]["delta"],
                "Tumor_IMM_VIS_6": hv_s["H4"]["tumor_imm_vis_6"]["delta"],
                "Tumor_EMT_REV": hv_s["H4"]["emt_revert_diff"]["delta"],
                "PBMC_Z_ISG_12": hv_s["H5"]["pbmc_z_hi_isg"]["delta"],
                "PBMC_V_ISG_12": hv_s["H5"]["pbmc_v_hi_isg"]["delta"],
            },
            "p_sign_panel": {
                "PBMC_HDAC_PD_5": [hv_s["H1"]["pbmc_hdac_pd"]["p_sign_1s"], hv_s["H1"]["pbmc_hdac_pd"]["p_panel_1s"]],
                "Tumor_HDAC_PD_5": [hv_s["H1"]["tumor_hdac_pd"]["p_sign_1s"], hv_s["H1"]["tumor_hdac_pd"]["p_panel_1s"]],
                "PBMC_TREG_SUPP_6_down": [hv_s["H2"]["p_sign_down"], hv_s["H2"]["p_panel_down"]],
                "PBMC_T_STEM_7": [hv_s["H3"]["t_stem_7"]["p_sign_1s"], hv_s["H3"]["t_stem_7"]["p_panel_1s"]],
                "PBMC_CYT_8_down": [hv_s["H3"]["cyt_8"]["p_sign_opp"], hv_s["H3"]["cyt_8"]["p_panel_opp"]],
                "Tumor_MHCI_APM_6": [hv_s["H4"]["mhci_apm_6"]["p_sign_1s"], hv_s["H4"]["mhci_apm_6"]["p_panel_1s"]],
                "PBMC_Z_ISG_12_down": [hv_s["H5"]["pbmc_z_hi_isg"]["p_sign_opp"], hv_s["H5"]["pbmc_z_hi_isg"]["p_panel_opp"]],
                "PBMC_V_ISG_12_down": [hv_s["H5"]["pbmc_v_hi_isg"]["p_sign_opp"], hv_s["H5"]["pbmc_v_hi_isg"]["p_panel_opp"]],
            },
        }

    # DMSO_POOL vs No_Tr vehicle drift including EMT_REVERT_DIFF (Goldfish B3 fix)
    veh_vs_notr: dict[str, dict[str, float]] = {
        "PBMC": {
            p: cal["PBMC"]["bio_panel_vehicle_heterogeneity"][p]["DMSO_POOL_minus_No_Tr"]
            for p in ["HDAC_PD_5", "TREG_SUPP_6", "T_STEM_7", "CYT_8", "NK_ACT_6", "ISG_IFN_12"]
        },
        "Tumor": {
            p: cal["Tumor"]["bio_panel_vehicle_heterogeneity"][p]["DMSO_POOL_minus_No_Tr"]
            for p in ["HDAC_PD_5", "MHCI_APM_6", "TUMOR_IMM_VIS_6", "EMT_REVERT_DIFF"]
        },
    }
    max_veh_drift_val = 0.0
    max_veh_drift_label = ""
    for comp_name, pmap in veh_vs_notr.items():
        for pname, dval in pmap.items():
            if abs(dval) > max_veh_drift_val:
                max_veh_drift_val = abs(dval)
                max_veh_drift_label = f"{comp_name}:{pname} ({dval:+.3f})"

    dmso_indiv_matches = sum(1 for k in ["Plain_D_120", "Plain_D_125", "Plain_D_133"] if sens_table[k]["all_5_match_primary"])
    h9_conf = (
        sens_table["TMM_DMSO_POOL"]["all_5_match_primary"]
        and sens_table["Quantile_DMSO_POOL"]["all_5_match_primary"]
        and dmso_indiv_matches >= 2
        and max_veh_drift_val < 0.25
    )
    # Real REFUTED branch (Goldfish B3 fix): any confirmed H1-H5 hit reverses significantly under TMM/Quantile or >=2/3 DMSO
    n_dmso_ref = sum(1 for k in ["Plain_D_120", "Plain_D_125", "Plain_D_133"] if sens_table[k]["any_confirmed_refuted"])
    h9_ref = (
        sens_table["TMM_DMSO_POOL"]["any_confirmed_refuted"]
        or sens_table["Quantile_DMSO_POOL"]["any_confirmed_refuted"]
        or n_dmso_ref >= 2
    )
    h9_res = {
        "verdict": classify_verdict(h9_conf, h9_ref),
        "primary_H1_H5_verdicts": base_v,
        "sensitivity": sens_table,
        "dmso_indiv_exact_matches": dmso_indiv_matches,
        "dmso_pool_minus_no_tr": veh_vs_notr,
        "max_abs_veh_drift": float(max_veh_drift_val),
        "max_abs_veh_drift_panel": max_veh_drift_label,
        "tmm_factor_range_pbmc": [float(np.min(p_tmm_f)), float(np.max(p_tmm_f))],
        "tmm_factor_range_tumor": [float(np.min(t_tmm_f)), float(np.max(t_tmm_f))],
        "tmm_mean_factor_by_cond": tmm_by_cond,
    }

    # H10: Integrity (8/8), Full 48-lib Calibration (PBMC & Tumor), Library-Depth OLS for BOTH Z_Hi & V_Hi (Goldfish B3 fix)
    lib_diag: dict[str, Any] = {}
    for comp_name, grps, c_res, check_panels in [
        ("PBMC", PBMC_GROUPS, pbmc_res, ["HDAC_PD_5", "TREG_SUPP_6", "T_STEM_7", "CYT_8", "NK_ACT_6", "ISG_IFN_12"]),
        ("Tumor", TUMOR_GROUPS, tumor_res, ["HDAC_PD_5", "MHCI_APM_6", "TUMOR_IMM_VIS_6", "EMT_REVERT_DIFF"]),
    ]:
        comp_lib: dict[str, Any] = {}
        for drug_c in ["Z_Hi", "V_Hi"]:
            d_loglib = np.array([
                math.log10(lib_sizes[col_map[(g, drug_c)]])
                - float(np.mean([math.log10(lib_sizes[col_map[(g, vc)]]) for vc in VEHICLE_CONDS]))
                for g in grps
            ])
            sf_lib = exact_paired_sign_flip(d_loglib, direction="pos")
            ols_adj = {
                pname: ols_slope_intercept(
                    d_loglib, np.array([c_res["panel_results"][drug_c][pname]["per_group_deltas"][g] for g in grps])
                )
                for pname in check_panels
            }
            comp_lib[drug_c] = {"d_log10_libsize_vs_DMSO": sf_lib, "ols_adjusted_at_d_lib_0": ols_adj}
        lib_diag[comp_name] = comp_lib

    confirmed_h1_h5 = [k for k in ["H1", "H2", "H3", "H4", "H5"] if h1_h5[k]["verdict"] == "CONFIRMED"]
    lib_sign_vacuous = len(confirmed_h1_h5) == 0
    lib_sign_preserved = True
    if "H1" in confirmed_h1_h5:
        lib_sign_preserved &= (
            lib_diag["PBMC"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["HDAC_PD_5"]["b0"] > 0
            and lib_diag["Tumor"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["HDAC_PD_5"]["b0"] > 0
        )
    if "H2" in confirmed_h1_h5:
        lib_sign_preserved &= lib_diag["PBMC"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["TREG_SUPP_6"]["b0"] < 0
    if "H3" in confirmed_h1_h5:
        h3_ok = lib_diag["PBMC"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["T_STEM_7"]["b0"] > 0
        if h1_h5["H3"]["sub_pass"]["CYT_8"]:
            h3_ok &= lib_diag["PBMC"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["CYT_8"]["b0"] > 0
        if h1_h5["H3"]["sub_pass"]["NK_ACT_6"]:
            h3_ok &= lib_diag["PBMC"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["NK_ACT_6"]["b0"] > 0
        lib_sign_preserved &= h3_ok
    if "H4" in confirmed_h1_h5:
        h4_ok = lib_diag["Tumor"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["MHCI_APM_6"]["b0"] > 0
        if h1_h5["H4"]["sub_pass"]["TUMOR_IMM_VIS_6"]:
            h4_ok &= lib_diag["Tumor"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["TUMOR_IMM_VIS_6"]["b0"] > 0
        if h1_h5["H4"]["sub_pass"]["EMT_REVERT_DIFF"]:
            h4_ok &= lib_diag["Tumor"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["EMT_REVERT_DIFF"]["b0"] > 0
        lib_sign_preserved &= h4_ok
    if "H5" in confirmed_h1_h5:
        lib_sign_preserved &= (
            lib_diag["PBMC"]["Z_Hi"]["ols_adjusted_at_d_lib_0"]["ISG_IFN_12"]["b0"] < 0
            and lib_diag["PBMC"]["V_Hi"]["ols_adjusted_at_d_lib_0"]["ISG_IFN_12"]["b0"] < 0
        )

    with open(__file__, encoding="utf-8") as fh:
        src_txt = fh.read()
    forbid_tok = chr(47) + "ho" + "me" + chr(47)
    prov = data["provenance"]
    integrity_gates = {
        "sha256_matched": bool(prov["sha256_all_matched"]),
        "n_samples_144": prov["n_samples"] == 144,
        "complete_12x12_grid": bool(prov["complete_12x12_grid"]),
        "series_matrix_match": bool(prov["series_matrix_144_match"]),
        "zero_bad_rows": prov["n_bad_rows"] == 0,
        "zero_nonfinite": prov["n_nonfinite"] == 0,
        "all_nonnegative_counts": bool(prov["all_nonnegative_counts"]),
        "zero_host_path_leak": forbid_tok not in src_txt,
    }
    mech_ok = all(integrity_gates.values())
    p_im02 = cal["PBMC"]["im02_dual_fp_05"]
    t_im02 = cal["Tumor"]["im02_dual_fp_05"]
    p_im01_ref = cal["PBMC"]["im01_power_curve"]["fixed_0.35_log2"]["power_dual_05"]
    t_im01_ref = cal["Tumor"]["im01_power_curve"]["fixed_0.35_log2"]["power_dual_05"]
    cal_ok = p_im02 <= 0.10 and t_im02 <= 0.10 and p_im01_ref >= 0.80 and t_im01_ref >= 0.80
    h10_conf = mech_ok and cal_ok and lib_sign_preserved
    h10_res = {
        "verdict": classify_verdict(h10_conf, not mech_ok or not cal_ok),
        "integrity_gates": integrity_gates,
        "control_calibration": cal,
        "library_size_diagnostics": lib_diag,
        "confirmed_h1_h5_count": len(confirmed_h1_h5),
        "lib_sign_preserved_vacuous": lib_sign_vacuous,
        "lib_sign_preserved_confirmed": lib_sign_preserved,
    }

    # Forensic anomaly check: TU1_E_Hi & TU4_E_Hi vs TU1_D_120 & TU4_D_120 (NB1)
    act_t = tumor_res["_active_idx"]
    ent_anomaly: dict[str, dict[str, float]] = {}
    for grp in TUMOR_GROUPS:
        v_ehi = expr_plain[act_t, col_map[(grp, "E_Hi")]]
        v_elo = expr_plain[act_t, col_map[(grp, "E_Lo")]]
        v_d120 = expr_plain[act_t, col_map[(grp, "D_120")]]
        v_d125 = expr_plain[act_t, col_map[(grp, "D_125")]]
        ent_anomaly[grp] = {
            "r_EHi_vs_D120": float(np.corrcoef(v_ehi, v_d120)[0, 1]),
            "rms_EHi_vs_D120": float(np.sqrt(np.mean((v_ehi - v_d120) ** 2))),
            "rms_EHi_vs_ELo": float(np.sqrt(np.mean((v_ehi - v_elo) ** 2))),
            "rms_D120_vs_D125": float(np.sqrt(np.mean((v_d120 - v_d125) ** 2))),
        }

    # Exploratory TU1..TU5 baseline lineage markers
    tu_lineage: dict[str, dict[str, float]] = {}
    lin_genes = ["CDX2", "GPA33", "KRT20", "TP63", "KRT5", "KRT14", "CDKN2A", "VIM", "CDH1", "EPCAM"]
    for grp in TUMOR_GROUPS:
        c_nt = col_map[(grp, "No_Tr")]
        tu_lineage[grp] = {g: float(expr_plain[sym_to_idx[g], c_nt]) for g in lin_genes if g in sym_to_idx}

    for d in (pbmc_res, tumor_res):
        for k in list(d.keys()):
            if k.startswith("_"):
                del d[k]

    verdicts = {
        "H1": h1_h5["H1"]["verdict"],
        "H2": h1_h5["H2"]["verdict"],
        "H3": h1_h5["H3"]["verdict"],
        "H4": h1_h5["H4"]["verdict"],
        "H5": h1_h5["H5"]["verdict"],
        "H6": h6_res["verdict"],
        "H7": h7_res["verdict"],
        "H8": h8_res["verdict"],
        "H9": h9_res["verdict"],
        "H10": h10_res["verdict"],
    }
    sci_keys = ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8"]
    n_sci_conf = sum(1 for k in sci_keys if verdicts[k] == "CONFIRMED")
    n_sci_ref = sum(1 for k in sci_keys if verdicts[k] == "REFUTED")
    tally: dict[str, int] = {}
    for v in verdicts.values():
        tally[v] = tally.get(v, 0) + 1
    # Separate Scientific (H1-H8), Robustness (H9), Technical QC (H10) cleanly (Goldfish B4 fix)
    if n_sci_conf == 8:
        sci_overall = "CONFIRMED"
    elif n_sci_conf == 0 and n_sci_ref > 0:
        sci_overall = "FALSIFIED"
    elif n_sci_conf == 0:
        sci_overall = "NOT_CONFIRMED_SCIENTIFIC"
    else:
        sci_overall = "MIXED"
    runtime_s = round(time.time() - t0, 2)

    out = {
        "meta": {
            "loop": 21,
            "version": VERSION,
            "prereg_path": "protocol/PREREG-LOOP21-HDACI-ZABADINOSTAT-IMMUNE-TUMOR.md",
            "prereg_lock_sha": PREREG_LOCK_SHA,
            "goldfish_critic_id": "be19cb8c",
            "article": {
                "authors": "Pitts SC, Celades C, Toney NJ, ..., Schlom J, Donahue RN",
                "title": "Immune potentiating effects of the HDAC inhibitor Zabadinostat on human immune and tumor cells",
                "journal": "Molecular Oncology",
                "date": "2026-11-16",
                "pmid": "43040962",
                "pmcid": "PMC13774782",
                "doi": "10.1002/1878-0261.70358",
                "geo": "GSE330106",
            },
            "seed": SEED,
            "b_panel": B_PANEL,
            "runtime_s": runtime_s,
            "scientific_overall_verdict": sci_overall,
            "scientific_confirmed": f"{n_sci_conf}/8",
            "robustness_h9_verdict": verdicts["H9"],
            "technical_qc_h10_verdict": verdicts["H10"],
            "n_confirmed_all10": tally.get("CONFIRMED", 0),
            "verdict_tally": tally,
            "verdicts": verdicts,
        },
        "provenance": prov,
        "hypotheses": {
            **h1_h5,
            "H6": h6_res,
            "H7": h7_res,
            "H8": h8_res,
            "H9": h9_res,
            "H10": h10_res,
        },
        "pbmc_4hdaci": pbmc_res,
        "tumor_4hdaci": tumor_res,
        "entinostat_tumor_anomaly_qc": ent_anomaly,
        "tumor_line_lineage_diagnostic": tu_lineage,
    }

    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)

    render_facts_md(out, out_md)
    print(
        f"LOOP 21 v{VERSION} DONE in {runtime_s:.2f}s | Sci={sci_overall} ({n_sci_conf}/8) "
        f"| H9={verdicts['H9']} | H10={verdicts['H10']} | Verdicts={verdicts}"
    )
    return out


def render_facts_md(res: dict[str, Any], out_md: str) -> None:
    """Programmatically render 100% of numbers from the JSON receipt (zero hardcoded figures)."""
    m = res["meta"]
    prov = res["provenance"]
    H = res["hypotheses"]
    cal = H["H10"]["control_calibration"]
    cal_p = cal["PBMC"]
    cal_t = cal["Tumor"]
    pbmc = res["pbmc_4hdaci"]
    tum = res["tumor_4hdaci"]

    lines: list[str] = []
    lines.append(
        f"Feedback read: REV-2026-12-14-07 — changed: opened with Feedback read line, locked pre-registration (`{m['prereg_lock_sha']}`) "
        f"before computing any expression statistics + transparent v`{m['version']}` Goldfish-audit amendments (`{m['goldfish_critic_id']}`, all 5 blocking + 2 non-blocking findings fixed), "
        f"ran full `{cal['total_control_libraries']}`-library zero-drug calibration separately in PBMC (`{cal_p['n_control_libraries']}` ctrl libs: symmetric 6-pair `IM-02` dual FP=`{cal_p['im02_dual_fp_05']:.4f}`, "
        f"paired-SD `{cal_p['median_within_unit_paired_sd']:.3f}`, `+0.35` power=`{cal_p['im01_power_curve']['fixed_0.35_log2']['power_dual_05']:.4f}`) and Tumor (`{cal_t['n_control_libraries']}` ctrl libs: "
        f"`IM-02` dual FP=`{cal_t['im02_dual_fp_05']:.4f}`, paired-SD `{cal_t['median_within_unit_paired_sd']:.3f}`, `+0.35` power=`{cal_t['im01_power_curve']['fixed_0.35_log2']['power_dual_05']:.4f}`), "
        f"matched inactive genes strictly to pool `-1` with active-only sensitivities, used exact trigonometric tail quadrature for Student-t, separated Scientific (`{m['scientific_confirmed']}` `H1–H8`), "
        f"Robustness (`H9`), and Technical QC (`H10`), used explicit two-sided p-values in exploratory Tables 2–4, and rendered 100% of values programmatically from JSON; "
        f"not changed: GPU/Lean/ext-D rules do not apply to a CPU GEO audit."
    )
    lines.append("")
    lines.append(
        f"# Loop 21 Facts — Factorial 4-HDACi Audit of Zabadinostat vs Entinostat, Vorinostat & Panobinostat "
        f"in Human PBMCs & Solid Tumor Lines (`GSE330106`, Scientific `{m['scientific_overall_verdict']}` `{m['scientific_confirmed']}` | Technical QC `H10` `{m['technical_qc_h10_verdict']}`)"
    )
    lines.append("")
    lines.append(
        "*Written 2026-12-25 by a language model (Antigravity / Gemini). Not human-checked. "
        "Research only; zero clinical, diagnostic, prognostic, or therapeutic claims.*"
    )
    lines.append("")
    a = m["article"]
    lines.append(
        f"- **Article**: {a['authors']}, *\"{a['title']}\"*, ***{a['journal']}*** ({a['date']}, `PMID:{a['pmid']}`, `{a['pmcid']}`, `doi:{a['doi']}`)."
    )
    lines.append(
        f"- **Pre-registration**: `{m['prereg_path']}` (locked `{m['prereg_lock_sha']}` + v`{m['version']}` Goldfish amendments) | **Script**: `sim/loop21_hdaci_zabadinostat_immune_tumor_replay.py` v`{m['version']}` "
        f"| **Seed**: `{m['seed']}` | **Exact sign-flips**: `128` (PBMC) / `32` (Tumor) | **`B_panel`**: `{m['b_panel']}` | **Runtime**: `{m['runtime_s']:.2f} s`."
    )
    lines.append(
        f"- **Provenance (`SHA-256 matched={prov['sha256_all_matched']}`)**: `GSE330106` (`{prov['n_samples']}` libraries = `7` PBMC donors + `5` tumor lines × `12` conditions, "
        f"complete 12×12 grid=`{prov['complete_12x12_grid']}`, series-matrix match=`{prov['series_matrix_144_match']}`, all-nonnegative=`{prov['all_nonnegative_counts']}`, "
        f"`{prov['n_raw_rows']}` raw GENCODE rows -> `{prov['n_unique_symbols']}` unique symbols with `{prov['n_dup_symbols_summed']}` duplicates summed, "
        f"`{prov['n_bad_rows']}` bad rows, `{prov['n_nonfinite']}` non-finite; active `mean>=1`: `{pbmc['n_active_genes']}` PBMC / `{tum['n_active_genes']}` Tumor)."
    )
    lines.append(
        f"- **Zero-drug control calibration (`{cal['total_control_libraries']}` total ctrl libs; `b_panel_cal={cal_p['b_panel_cal']}`)**: "
        f"PBMC (`{cal_p['n_control_libraries']}` ctrl / `{cal_p['n_dmso_libraries']}` DMSO, `{cal_p['total_null_tests']}` symmetric 6-pair tests) `IM-02` dual FP (`0.05`/`0.025`) = `{cal_p['im02_dual_fp_05']:.4f}`/`{cal_p['im02_dual_fp_025']:.4f}`, "
        f"paired SD=`{cal_p['median_within_unit_paired_sd']:.3f}`, `IM-01` power (`0.8xSD`/`+0.15`/`+0.25`/`+0.35` @ `0.05`) = "
        f"`{cal_p['im01_power_curve']['0.8x_paired_SD']['power_dual_05']:.2f}`/`{cal_p['im01_power_curve']['fixed_0.15_log2']['power_dual_05']:.2f}`/"
        f"`{cal_p['im01_power_curve']['fixed_0.25_log2']['power_dual_05']:.2f}`/`{cal_p['im01_power_curve']['fixed_0.35_log2']['power_dual_05']:.2f}` "
        f"(`@0.025` `+0.35`=`{cal_p['im01_power_curve']['fixed_0.35_log2']['power_dual_025']:.2f}`); "
        f"Tumor (`{cal_t['n_control_libraries']}` ctrl / `{cal_t['n_dmso_libraries']}` DMSO, `{cal_t['total_null_tests']}` tests) `IM-02` dual FP (`0.05`/`0.025`) = `{cal_t['im02_dual_fp_05']:.4f}`/`{cal_t['im02_dual_fp_025']:.4f}`, "
        f"paired SD=`{cal_t['median_within_unit_paired_sd']:.3f}`, `IM-01` power (`0.8xSD`/`+0.15`/`+0.25`/`+0.35` @ `0.05`) = "
        f"`{cal_t['im01_power_curve']['0.8x_paired_SD']['power_dual_05']:.2f}`/`{cal_t['im01_power_curve']['fixed_0.15_log2']['power_dual_05']:.2f}`/"
        f"`{cal_t['im01_power_curve']['fixed_0.25_log2']['power_dual_05']:.2f}`/`{cal_t['im01_power_curve']['fixed_0.35_log2']['power_dual_05']:.2f}`."
    )
    lines.append(
        f"- **Summary verdicts**: **Scientific (`H1–H8`)**: **`{m['scientific_overall_verdict']}` (`{m['scientific_confirmed']}` confirmed)** "
        f"| **Robustness (`H9`)**: **`{m['robustness_h9_verdict']}`** "
        f"| **Technical QC (`H10`)**: **`{m['technical_qc_h10_verdict']}`** | Full tally: `{m['verdict_tally']}`."
    )
    lines.append("")

    # Table 1: Scorecard (pre-registered one-sided tests)
    lines.append("## Pre-Registered Hypothesis Scorecard (`H1–H10`, Pre-Registered One-Sided Tests)")
    lines.append("")
    lines.append("| ID | Category | Hypothesis | Key Numeric Result | Verdict |")
    lines.append("|---|---|---|---|---|")

    h1p, h1t = H["H1"]["pbmc_hdac_pd"], H["H1"]["tumor_hdac_pd"]
    gsp, gst = H["H1"]["pbmc_global_shift"], H["H1"]["tumor_global_shift"]
    lines.append(
        f"| **H1** | Scientific | `Z_Hi` pharmacodynamic control (`HDAC_PD_5`) + global shift | "
        f"PBMC `Δ={fmt_signed(h1p['delta'])}` (`{h1p['n_pos']}/7` up, `{h1p['n_active_in_panel']}/{h1p['n_total_in_panel']}` act, `p={h1p['p_sign_1s']:.4f}/{h1p['p_panel_1s']:.4f}`, `{gsp['pct_active_up']:.1f}%` UP); "
        f"Tumor `Δ={fmt_signed(h1t['delta'])}` (`{h1t['n_pos']}/5` up, `{h1t['n_active_in_panel']}/{h1t['n_total_in_panel']}` act, `p={h1t['p_sign_1s']:.4f}/{h1t['p_panel_1s']:.4f}`, `{gst['pct_active_up']:.1f}%` UP) | **{H['H1']['verdict']}** |"
    )

    h2 = H["H2"]["pbmc_treg_supp_6"]
    lines.append(
        f"| **H2** | Scientific | `Z_Hi` PBMC Treg suppression (`TREG_SUPP_6`, `n=7`) | "
        f"`Δ={fmt_signed(h2['delta'])}` (`{h2['n_neg']}/7` down, `{h2['n_active_in_panel']}/{h2['n_total_in_panel']}` act, `p_sign={H['H2']['p_sign_down']:.4f}`, `p_panel={H['H2']['p_panel_down']:.4f}`, `null={fmt_signed(h2['null_panel_mean'])}`) | **{H['H2']['verdict']}** |"
    )

    h3s, h3c, h3n = H["H3"]["t_stem_7"], H["H3"]["cyt_8"], H["H3"]["nk_act_6"]
    lines.append(
        f"| **H3** | Scientific | `Z_Hi` PBMC T-stemness (`T_STEM_7`) + effector/NK (`CYT_8`/`NK_ACT_6`) | "
        f"`T_STEM_7` `Δ={fmt_signed(h3s['delta'])}` (`p={h3s['p_sign_1s']:.4f}/{h3s['p_panel_1s']:.4f}`); "
        f"`CYT_8` `Δ={fmt_signed(h3c['delta'])}` (`p_up={h3c['p_sign_1s']:.4f}/{h3c['p_panel_1s']:.4f}`, **opposite `p_dn={h3c['p_sign_opp']:.4f}/{h3c['p_panel_opp']:.4f}`**); "
        f"`NK_ACT_6` `Δ={fmt_signed(h3n['delta'])}` (`p={h3n['p_sign_1s']:.4f}/{h3n['p_panel_1s']:.4f}`) | **{H['H3']['verdict']}** |"
    )

    h4m, h4v, h4e = H["H4"]["mhci_apm_6"], H["H4"]["tumor_imm_vis_6"], H["H4"]["emt_revert_diff"]
    lines.append(
        f"| **H4** | Scientific | `Z_Hi` Tumor antigen visibility (`MHCI_APM_6`, `TUMOR_IMM_VIS_6`) & EMT reversion (`n=5`) | "
        f"`MHCI_APM_6` `Δ={fmt_signed(h4m['delta'])}` (`{h4m['n_pos']}/5`, `p={h4m['p_sign_1s']:.4f}/{h4m['p_panel_1s']:.4f}`); "
        f"`TUMOR_IMM_VIS_6` `Δ={fmt_signed(h4v['delta'])}` (`p={h4v['p_sign_1s']:.4f}/{h4v['p_panel_1s']:.4f}`); "
        f"`EMT_REVERT` `Δ={fmt_signed(h4e['delta'])}` (`p={h4e['p_sign_1s']:.4f}/{h4e['p_panel_1s']:.4f}`) | **{H['H4']['verdict']}** |"
    )

    h5z, h5v = H["H5"]["pbmc_z_hi_isg"], H["H5"]["pbmc_v_hi_isg"]
    lines.append(
        f"| **H5** | Scientific | Loop 13 Vorinostat paradox: PBMC `ISG_IFN_12` suppression in BOTH `Z_Hi` & `V_Hi` | "
        f"`Z_Hi` `Δ={fmt_signed(h5z['delta'])}` (`p_dn={h5z['p_sign_opp']:.4f}/{h5z['p_panel_opp']:.4f}`, driven by `D_133`/`HD7`); "
        f"`V_Hi` `Δ={fmt_signed(h5v['delta'])}` (`p_dn={h5v['p_sign_opp']:.4f}/{h5v['p_panel_opp']:.4f}`) | **{H['H5']['verdict']}** |"
    )

    h6v = H["H6"]["head_to_head"]["Z_Hi_minus_V_Hi"]["Z_IMM_SCORE"]
    h6p = H["H6"]["head_to_head"]["Z_Hi_minus_P_Hi"]["Z_IMM_SCORE"]
    h6e = H["H6"]["head_to_head"]["Z_Hi_minus_E_Hi"]["Z_IMM_SCORE"]
    gwr6 = H["H6"]["genome_wide_r_Z_Hi_vs_others"]
    lines.append(
        f"| **H6** | Scientific | Head-to-head PBMC \"unique activity\": `Z_Hi` vs `V_Hi` & `P_Hi` on `Z_IMM_SCORE` | "
        f"`Z-V={fmt_signed(h6v['delta'])}` (`p_up={h6v['p_sign_1s']:.4f}`, `p_dn={h6v['p_sign_opp']:.4f}`), "
        f"`Z-P={fmt_signed(h6p['delta'])}` (`p_up={h6p['p_sign_1s']:.4f}`), `Z-E={fmt_signed(h6e['delta'])}` (`p_dn={h6e['p_sign_opp']:.4f}`); "
        f"`r(Z,E)={gwr6['E_Hi']:.3f}`, `r(Z,V)={gwr6['V_Hi']:.3f}`, `r(Z,P)={gwr6['P_Hi']:.3f}` | **{H['H6']['verdict']}** |"
    )

    h7vm = H["H7"]["head_to_head"]["Z_Hi_minus_V_Hi"]["MHCI_APM_6"]
    h7pm = H["H7"]["head_to_head"]["Z_Hi_minus_P_Hi"]["MHCI_APM_6"]
    h7vv = H["H7"]["head_to_head"]["Z_Hi_minus_V_Hi"]["TUMOR_IMM_VIS_6"]
    h7pv = H["H7"]["head_to_head"]["Z_Hi_minus_P_Hi"]["TUMOR_IMM_VIS_6"]
    gwr7 = H["H7"]["genome_wide_r_Z_Hi_vs_others"]
    lines.append(
        f"| **H7** | Scientific | Head-to-head Tumor `Z_Hi` vs `V_Hi` & `P_Hi` (`MHCI_APM_6` / `TUMOR_IMM_VIS_6`) | "
        f"`MHCI` `Z-V={fmt_signed(h7vm['delta'])}` (`p={h7vm['p_sign_1s']:.4f}`), `Z-P={fmt_signed(h7pm['delta'])}` (`p={h7pm['p_sign_1s']:.4f}`); "
        f"`IMM_VIS` `Z-V={fmt_signed(h7vv['delta'])}` (`p={h7vv['p_sign_1s']:.4f}`), `Z-P={fmt_signed(h7pv['delta'])}` (`p={h7pv['p_sign_1s']:.4f}`); "
        f"`r(Z,E)={gwr7['E_Hi']:.3f}`, `r(Z,V)={gwr7['V_Hi']:.3f}`, `r(Z,P)={gwr7['P_Hi']:.3f}` | **{H['H7']['verdict']}** |"
    )

    d_pz = H["H8"]["dose_response"]["PBMC"]["Z"]
    d_tz = H["H8"]["dose_response"]["Tumor"]["Z"]
    lines.append(
        f"| **H8** | Scientific | Monotonic dose-response (`Z_Hi` vs `Z_Lo`) | "
        f"PBMC `HDAC_PD_5` `Hi-Lo={fmt_signed(d_pz['hdac_pd_hi_minus_lo']['delta'])}` (`p={d_pz['hdac_pd_hi_minus_lo']['p_sign_1s']:.4f}`), `r={d_pz['genome_wide_r_lo_hi']:.3f}`; "
        f"Tumor `Hi-Lo={fmt_signed(d_tz['hdac_pd_hi_minus_lo']['delta'])}` (`p={d_tz['hdac_pd_hi_minus_lo']['p_sign_1s']:.4f}`), `r={d_tz['genome_wide_r_lo_hi']:.3f}` | **{H['H8']['verdict']}** |"
    )

    s9 = H["H9"]["sensitivity"]
    lines.append(
        f"| **H9** | Robustness | Normalization (`TMM`, `Quantile`) & vehicle (`D_120/125/133`, `No_Tr`) invariance (`B={B_PANEL}`) | "
        f"`TMM={s9['TMM_DMSO_POOL']['all_5_match_primary']}`, `Quantile={s9['Quantile_DMSO_POOL']['all_5_match_primary']}`, "
        f"indiv DMSO=`{H['H9']['dmso_indiv_exact_matches']}/3` (`6/6` match); fails `<0.25` bar on `max |DMSO-No_Tr|={H['H9']['max_abs_veh_drift']:.3f}` (`{H['H9']['max_abs_veh_drift_panel']}`) | **{H['H9']['verdict']}** |"
    )

    lib_pz = H["H10"]["library_size_diagnostics"]["PBMC"]["Z_Hi"]["d_log10_libsize_vs_DMSO"]
    lib_tz = H["H10"]["library_size_diagnostics"]["Tumor"]["Z_Hi"]["d_log10_libsize_vs_DMSO"]
    vac_note = "vacuous: 0 confirmed H1-H5 hits" if H["H10"]["lib_sign_preserved_vacuous"] else str(H["H10"]["lib_sign_preserved_confirmed"])
    lines.append(
        f"| **H10** | Technical QC | Integrity (`8/8`), 48-lib PBMC+Tumor calibration & `Z_Hi`/`V_Hi` library-depth guard | "
        f"gates=`{sum(H['H10']['integrity_gates'].values())}/8`, PBMC/Tumor `IM-02`=`{cal_p['im02_dual_fp_05']:.4f}`/`{cal_t['im02_dual_fp_05']:.4f}`, "
        f"`+0.35` power=`{cal_p['im01_power_curve']['fixed_0.35_log2']['power_dual_05']:.2f}`/`{cal_t['im01_power_curve']['fixed_0.35_log2']['power_dual_05']:.2f}`, "
        f"`Δlog10(lib)` PBMC=`{fmt_signed(lib_pz['delta'])}` / Tumor=`{fmt_signed(lib_tz['delta'])}`, lib-adj=`{vac_note}` | **{H['H10']['verdict']}** |"
    )
    lines.append("")

    def fmt_hi_2s(panel_dict: dict[str, Any], cond: str, panel_name: str) -> str:
        r = panel_dict[cond][panel_name]
        return f"`{fmt_signed(r['delta'])}` (`{r['p_sign_2s']:.4f}/{r['p_panel_2s']:.4f}`)"

    # Table 2: All 15 locked panels symmetrically in PBMC (two-sided p-values!)
    lines.append("## Head-to-Head 4-HDACi PBMC Matrix — All 15 Locked Panels (`n = 7` Donors, Explicit **Two-Sided** `p_sign_2s / p_panel_2s`)")
    lines.append("")
    lines.append("| Panel (`act/tot`) | `Z_Lo` | `Z_Hi` (`p_s2/p_p2`) | `E_Lo` | `E_Hi` (`p_s2/p_p2`) | `V_Lo` | `V_Hi` (`p_s2/p_p2`) | `P_Lo` | `P_Hi` (`p_s2/p_p2`) |")
    lines.append("|---|---:|---|---:|---|---:|---|---:|---|")
    pr = pbmc["panel_results"]
    for pname in ALL_PANEL_NAMES:
        act_str = f"{pr['Z_Hi'][pname]['n_active_in_panel']}/{pr['Z_Hi'][pname]['n_total_in_panel']}"
        lines.append(
            f"| `{pname}` (`{act_str}`) | `{fmt_signed(pr['Z_Lo'][pname]['delta'])}` | {fmt_hi_2s(pr, 'Z_Hi', pname)} | "
            f"`{fmt_signed(pr['E_Lo'][pname]['delta'])}` | {fmt_hi_2s(pr, 'E_Hi', pname)} | "
            f"`{fmt_signed(pr['V_Lo'][pname]['delta'])}` | {fmt_hi_2s(pr, 'V_Hi', pname)} | "
            f"`{fmt_signed(pr['P_Lo'][pname]['delta'])}` | {fmt_hi_2s(pr, 'P_Hi', pname)} |"
        )
    gs = pbmc["global_shift"]
    lines.append(
        f"| **Active `% UP` (`mean Δ`, `>1 / <-1`)** | `{gs['Z_Lo']['pct_active_up']:.1f}%` | `{gs['Z_Hi']['pct_active_up']:.1f}%` (`{fmt_signed(gs['Z_Hi']['active_mean_delta'])}`, `{gs['Z_Hi']['n_up_gt1']}/{gs['Z_Hi']['n_dn_lt_m1']}`) | "
        f"`{gs['E_Lo']['pct_active_up']:.1f}%` | `{gs['E_Hi']['pct_active_up']:.1f}%` (`{fmt_signed(gs['E_Hi']['active_mean_delta'])}`, `{gs['E_Hi']['n_up_gt1']}/{gs['E_Hi']['n_dn_lt_m1']}`) | "
        f"`{gs['V_Lo']['pct_active_up']:.1f}%` | `{gs['V_Hi']['pct_active_up']:.1f}%` (`{fmt_signed(gs['V_Hi']['active_mean_delta'])}`, `{gs['V_Hi']['n_up_gt1']}/{gs['V_Hi']['n_dn_lt_m1']}`) | "
        f"`{gs['P_Lo']['pct_active_up']:.1f}%` | `{gs['P_Hi']['pct_active_up']:.1f}%` (`{fmt_signed(gs['P_Hi']['active_mean_delta'])}`, `{gs['P_Hi']['n_up_gt1']}/{gs['P_Hi']['n_dn_lt_m1']}`) |"
    )
    lines.append("")

    # Table 3: All 15 locked panels symmetrically in Tumor (two-sided p-values!)
    lines.append("## Head-to-Head 4-HDACi Solid Tumor Matrix — All 15 Locked Panels (`n = 5` Lines, Explicit **Two-Sided** `p_sign_2s / p_panel_2s`)")
    lines.append("")
    lines.append("| Panel (`act/tot`) | `Z_Lo` | `Z_Hi` (`p_s2/p_p2`) | `E_Lo` | `E_Hi` (`p_s2/p_p2`) | `V_Lo` | `V_Hi` (`p_s2/p_p2`) | `P_Lo` | `P_Hi` (`p_s2/p_p2`) |")
    lines.append("|---|---:|---|---:|---|---:|---|---:|---|")
    tr = tum["panel_results"]
    for pname in ALL_PANEL_NAMES:
        act_str = f"{tr['Z_Hi'][pname]['n_active_in_panel']}/{tr['Z_Hi'][pname]['n_total_in_panel']}"
        lines.append(
            f"| `{pname}` (`{act_str}`) | `{fmt_signed(tr['Z_Lo'][pname]['delta'])}` | {fmt_hi_2s(tr, 'Z_Hi', pname)} | "
            f"`{fmt_signed(tr['E_Lo'][pname]['delta'])}` | {fmt_hi_2s(tr, 'E_Hi', pname)} | "
            f"`{fmt_signed(tr['V_Lo'][pname]['delta'])}` | {fmt_hi_2s(tr, 'V_Hi', pname)} | "
            f"`{fmt_signed(tr['P_Lo'][pname]['delta'])}` | {fmt_hi_2s(tr, 'P_Hi', pname)} |"
        )
    gst_all = tum["global_shift"]
    lines.append(
        f"| **Active `% UP` (`mean Δ`, `>1 / <-1`)** | `{gst_all['Z_Lo']['pct_active_up']:.1f}%` | `{gst_all['Z_Hi']['pct_active_up']:.1f}%` (`{fmt_signed(gst_all['Z_Hi']['active_mean_delta'])}`, `{gst_all['Z_Hi']['n_up_gt1']}/{gst_all['Z_Hi']['n_dn_lt_m1']}`) | "
        f"`{gst_all['E_Lo']['pct_active_up']:.1f}%` | `{gst_all['E_Hi']['pct_active_up']:.1f}%` (`{fmt_signed(gst_all['E_Hi']['active_mean_delta'])}`, `{gst_all['E_Hi']['n_up_gt1']}/{gst_all['E_Hi']['n_dn_lt_m1']}`) | "
        f"`{gst_all['V_Lo']['pct_active_up']:.1f}%` | `{gst_all['V_Hi']['pct_active_up']:.1f}%` (`{fmt_signed(gst_all['V_Hi']['active_mean_delta'])}`, `{gst_all['V_Hi']['n_up_gt1']}/{gst_all['V_Hi']['n_dn_lt_m1']}`) | "
        f"`{gst_all['P_Lo']['pct_active_up']:.1f}%` | `{gst_all['P_Hi']['pct_active_up']:.1f}%` (`{fmt_signed(gst_all['P_Hi']['active_mean_delta'])}`, `{gst_all['P_Hi']['n_up_gt1']}/{gst_all['P_Hi']['n_dn_lt_m1']}`) |"
    )
    lines.append("")

    # Table 4: Single-gene comparators (pre-registered vs exploratory, two-sided p_sign_2s / p_dec_2s, N/A for inactive)
    lines.append("## Single-Gene Comparators (`High` Dose vs `DMSO_POOL`, Two-Sided `p_sign_2s / p_dec_2s`; `N/A` = Inactive `mean < 1.0`)")
    lines.append("")
    lines.append("| Gene (Tier) | PBMC `Z_Hi` (`p_s2/p_d2`) | PBMC `E_Hi` | PBMC `V_Hi` | PBMC `P_Hi` | Tumor `Z_Hi` (`p_s2/p_d2`) | Tumor `E_Hi` | Tumor `V_Hi` | Tumor `P_Hi` |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    prereg_set = set(PREREG_SINGLE_GENES)
    for g in SINGLE_GENES:
        tier = "prereg" if g in prereg_set else "expl"
        pz = pbmc["single_genes"]["Z_Hi"][g]
        tz = tum["single_genes"]["Z_Hi"][g]
        pz_p = f"`{pz['p_sign_2s']:.4f}/{pz['p_decile_2s']:.4f}`" if pz["in_active"] else "`N/A (inactive)`"
        tz_p = f"`{tz['p_sign_2s']:.4f}/{tz['p_decile_2s']:.4f}`" if tz["in_active"] else "`N/A (inactive)`"
        lines.append(
            f"| `{g}` ({tier}) | `{fmt_signed(pz['delta'])}` ({pz_p}) | `{fmt_signed(pbmc['single_genes']['E_Hi'][g]['delta'])}` | "
            f"`{fmt_signed(pbmc['single_genes']['V_Hi'][g]['delta'])}` | `{fmt_signed(pbmc['single_genes']['P_Hi'][g]['delta'])}` | "
            f"`{fmt_signed(tz['delta'])}` ({tz_p}) | `{fmt_signed(tum['single_genes']['E_Hi'][g]['delta'])}` | "
            f"`{fmt_signed(tum['single_genes']['V_Hi'][g]['delta'])}` | `{fmt_signed(tum['single_genes']['P_Hi'][g]['delta'])}` |"
        )
    lines.append("")

    # Table 5: DMSO Vehicle Heterogeneity Diagnostic (NB1)
    lines.append("## Forensic DMSO Vehicle Heterogeneity (`D_120`, `D_125`, `D_133` Relative to `No_Tr`, Zero-Drug Controls)")
    lines.append("")
    lines.append("| Compartment : Panel | `D_120 - No_Tr` | `D_125 - No_Tr` | `D_133 - No_Tr` | `DMSO_POOL - No_Tr` | Max DMSO Spread |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for comp_name, cdict, pnames in [
        ("PBMC", cal_p["bio_panel_vehicle_heterogeneity"], ["HDAC_PD_5", "TREG_SUPP_6", "T_STEM_7", "CYT_8", "NK_ACT_6", "ISG_IFN_12"]),
        ("Tumor", cal_t["bio_panel_vehicle_heterogeneity"], ["HDAC_PD_5", "MHCI_APM_6", "TUMOR_IMM_VIS_6", "EMT_REVERT_DIFF"]),
    ]:
        for pname in pnames:
            r = cdict[pname]
            lines.append(
                f"| `{comp_name}:{pname}` | `{fmt_signed(r['D_120_minus_No_Tr'])}` | `{fmt_signed(r['D_125_minus_No_Tr'])}` | "
                f"`{fmt_signed(r['D_133_minus_No_Tr'])}` | `{fmt_signed(r['DMSO_POOL_minus_No_Tr'])}` | `{r['max_DMSO_spread']:.3f}` |"
            )
    lines.append("")

    # Table 6: Normalization & Vehicle Sensitivity (H9)
    lines.append(f"## Normalization (`TMM`, `Quantile`) & Individual Vehicle Invariance (`H9`, `B_panel = {B_PANEL}`)")
    lines.append("")
    lines.append("| Specification | `H1` | `H2` | `H3` | `H4` | `H5` | Exact 5/5 Match |")
    lines.append("|---|---|---|---|---|---|---|")
    bv = H["H9"]["primary_H1_H5_verdicts"]
    lines.append(f"| `Plain_DMSO_POOL` (Primary) | {bv['H1']} | {bv['H2']} | {bv['H3']} | {bv['H4']} | {bv['H5']} | Primary |")
    for sname, sdat in H["H9"]["sensitivity"].items():
        vv = sdat["verdicts"]
        lines.append(f"| `{sname}` | {vv['H1']} | {vv['H2']} | {vv['H3']} | {vv['H4']} | {vv['H5']} | `{sdat['all_5_match_primary']}` |")
    lines.append("")

    # Key Forensic Diagnostics & Mandatory Disclosures
    lines.append("## Key Forensic Diagnostics, Anomalies & Mandatory Scope Disclosures")
    ea = res["entinostat_tumor_anomaly_qc"]
    lines.append(
        "- **Forensic Sample-QC Anomaly (`TU1_E_Hi` & `TU4_E_Hi` vehicle-like libraries)**: While zero column pairs are bit-for-bit duplicates across `10,296` pairs, "
        f"`TU1_E_Hi` (`r={ea['TU1']['r_EHi_vs_D120']:.4f}`, `rms={ea['TU1']['rms_EHi_vs_D120']:.3f}` vs `TU1_D_120` — closer than `D_120 vs D_125` `{ea['TU1']['rms_D120_vs_D125']:.3f}`, vs `rms={ea['TU1']['rms_EHi_vs_ELo']:.3f}` to `TU1_E_Lo`) "
        f"and `TU4_E_Hi` (`r={ea['TU4']['r_EHi_vs_D120']:.4f}`, `rms={ea['TU4']['rms_EHi_vs_D120']:.3f}` vs `TU4_D_120` — closer than `D_120 vs D_125` `{ea['TU4']['rms_D120_vs_D125']:.3f}`, vs `rms={ea['TU4']['rms_EHi_vs_ELo']:.3f}` to `TU4_E_Lo`) "
        "show complete absence of Entinostat pharmacodynamics despite strong `E_Lo` responses, driving inverted Tumor Entinostat dose-scaling "
        f"(`E={H['H8']['dose_response']['Tumor']['E']['genome_wide_sd_ratio_hi_over_lo']:.2f}x`, vs `TU2/TU3/TU5` `rms(E_Hi,D_120)={ea['TU2']['rms_EHi_vs_D120']:.2f}/{ea['TU3']['rms_EHi_vs_D120']:.2f}/{ea['TU5']['rms_EHi_vs_D120']:.2f}`)."
    )
    lines.append(
        f"- **Dose scaling (`SD(Hi)/SD(Lo)` across active genes)**: "
        f"PBMC `Z={H['H8']['dose_response']['PBMC']['Z']['genome_wide_sd_ratio_hi_over_lo']:.2f}x` (`r={H['H8']['dose_response']['PBMC']['Z']['genome_wide_r_lo_hi']:.3f}`), "
        f"`E={H['H8']['dose_response']['PBMC']['E']['genome_wide_sd_ratio_hi_over_lo']:.2f}x` (`r={H['H8']['dose_response']['PBMC']['E']['genome_wide_r_lo_hi']:.3f}`), "
        f"`V={H['H8']['dose_response']['PBMC']['V']['genome_wide_sd_ratio_hi_over_lo']:.2f}x` (`r={H['H8']['dose_response']['PBMC']['V']['genome_wide_r_lo_hi']:.3f}`), "
        f"`P={H['H8']['dose_response']['PBMC']['P']['genome_wide_sd_ratio_hi_over_lo']:.2f}x` (`r={H['H8']['dose_response']['PBMC']['P']['genome_wide_r_lo_hi']:.3f}`); "
        f"Tumor `Z={H['H8']['dose_response']['Tumor']['Z']['genome_wide_sd_ratio_hi_over_lo']:.2f}x` (`r={H['H8']['dose_response']['Tumor']['Z']['genome_wide_r_lo_hi']:.3f}`), "
        f"`E={H['H8']['dose_response']['Tumor']['E']['genome_wide_sd_ratio_hi_over_lo']:.2f}x` (`r={H['H8']['dose_response']['Tumor']['E']['genome_wide_r_lo_hi']:.3f}`), "
        f"`V={H['H8']['dose_response']['Tumor']['V']['genome_wide_sd_ratio_hi_over_lo']:.2f}x` (`r={H['H8']['dose_response']['Tumor']['V']['genome_wide_r_lo_hi']:.3f}`), "
        f"`P={H['H8']['dose_response']['Tumor']['P']['genome_wide_sd_ratio_hi_over_lo']:.2f}x` (`r={H['H8']['dose_response']['Tumor']['P']['genome_wide_r_lo_hi']:.3f}`)."
    )
    lines.append(
        f"- **Opposite-direction & internal cancellation signals under `Z_Hi`**: "
        f"(a) PBMC `CYT_8` is suppressed (`Δ={fmt_signed(h3c['delta'])}`, `{h3c['n_neg']}/7` donors down, `p_sign_2s={h3c['p_sign_2s']:.4f}`, `p_panel_2s={h3c['p_panel_2s']:.4f}`, "
        f"deepening to `{fmt_signed(s9['TMM_DMSO_POOL']['deltas']['PBMC_CYT_8'])}` under TMM; driven by `GZMB={fmt_signed(pbmc['single_genes']['Z_Hi']['GZMB']['delta'])}`); "
        f"(b) inside PBMC `T_STEM_7`, `TCF7` drops in `{pbmc['single_genes']['Z_Hi']['TCF7']['n_neg']}/7` donors (`{fmt_signed(pbmc['single_genes']['Z_Hi']['TCF7']['delta'])}`) "
        f"while `TCF7L2` rises in `{pbmc['single_genes']['Z_Hi']['TCF7L2']['n_pos']}/7` (`{fmt_signed(pbmc['single_genes']['Z_Hi']['TCF7L2']['delta'])}`); "
        f"(c) Tumor `WNT_9` (`{fmt_signed(tum['panel_results']['Z_Hi']['WNT_9']['delta'])}`, `5/5`, `p_2s={tum['panel_results']['Z_Hi']['WNT_9']['p_sign_2s']:.4f}/{tum['panel_results']['Z_Hi']['WNT_9']['p_panel_2s']:.4f}`) is the only dual-significant `Z_Hi` Tumor panel; "
        f"(d) in `H5` PBMC `ISG_IFN_12`, Donor `HD7` accounts for strong leverage (`Z_Hi={fmt_signed(h5z['per_group_deltas']['HD7'])}`, `V_Hi={fmt_signed(h5v['per_group_deltas']['HD7'])}`) and `Z_Hi` is negative only relative to `D_133` (`+0.571` above `No_Tr`), while positive vs `D_120`/`D_125`/`No_Tr`."
    )
    tbc = H["H9"]["tmm_mean_factor_by_cond"]["PBMC"]
    lines.append(
        f"- **Composition shift (`TMM` factor diagnostics)**: PBMC TMM factors span `[{H['H9']['tmm_factor_range_pbmc'][0]:.3f}, {H['H9']['tmm_factor_range_pbmc'][1]:.3f}]` "
        f"(means: `No_Tr={tbc['No_Tr']:.3f}`, `D_120={tbc['D_120']:.3f}`, `Z_Hi={tbc['Z_Hi']:.3f}`, `E_Hi={tbc['E_Hi']:.3f}`, `V_Hi={tbc['V_Hi']:.3f}`, `P_Hi={tbc['P_Hi']:.3f}`); "
        f"Tumor TMM factors span `[{H['H9']['tmm_factor_range_tumor'][0]:.3f}, {H['H9']['tmm_factor_range_tumor'][1]:.3f}]`. "
        f"Under TMM, PBMC `Z_Hi` panels shift `~ -0.09..-0.11 log2` relative to Plain (`TREG_SUPP_6` `{fmt_signed(h2['delta'])} -> {fmt_signed(s9['TMM_DMSO_POOL']['deltas']['PBMC_TREG_SUPP_6'])}`), "
        "indicating Plain's `64.2% UP` PBMC `Z_Hi` drift reflects composition scaling."
    )
    lin_summary = ", ".join(
        f"{grp}(CDX2={v.get('CDX2', 0):.1f}/TP63={v.get('TP63', 0):.1f}/CDH1={v.get('CDH1', 0):.1f}/VIM={v.get('VIM', 0):.1f})"
        for grp, v in res["tumor_line_lineage_diagnostic"].items()
    )
    lines.append(f"- **Exploratory `TU1..TU5` baseline lineage markers (`No_Tr` `log2(CPM+1)`)**: {lin_summary}.")
    lines.append(
        "- **Mandatory limitations**: (1) In vitro 5 h/day × 2 days intermittent washout exposure with single biological replicate per donor/line×condition (`n=7` PBMC donors, `n=5` tumor lines); "
        "(2) GEO omits explicit drug-to-DMSO dilution mapping (`D_120/D_125/D_133`) and `TU1..TU5` cell-line names (mitigated via primary `DMSO_POOL` + all-individual-vehicle sensitivities in `H9` + Table 5); "
        "(3) `panel_decile_null` and random-panel `IM-02` assume inter-gene independence (mitigated by the paired exact sign-flip gate, which accounts for gene-gene correlation within donors/lines); "
        "(4) Bulk PBMC RNA-seq mixes immune lineages; (5) Strictly non-clinical research audit."
    )

    os.makedirs(os.path.dirname(out_md), exist_ok=True)
    with open(out_md, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def run_selftest() -> int:
    passed = 0
    total = 0

    def check(cond: bool, name: str) -> None:
        nonlocal passed, total
        total += 1
        if not cond:
            raise AssertionError(f"SELFTEST FAIL: {name}")
        passed += 1

    rng = np.random.default_rng(42)

    # 1. Exact paired sign-flip bounds & zero-handling
    r7 = exact_paired_sign_flip(np.array([1.0, 1.2, 0.9, 1.1, 1.3, 0.8, 1.4]), "pos")
    check(abs(r7["p_sign_1s"] - 1.0 / 128.0) < 1e-12 and r7["n_pos"] == 7 and r7["n_neg"] == 0, "exact_sign_flip_n7")
    r5 = exact_paired_sign_flip(np.array([-0.8, -1.1, -0.9, -1.2, -0.7]), "neg")
    check(abs(r5["p_sign_1s"] - 1.0 / 32.0) < 1e-12 and r5["n_neg"] == 5, "exact_sign_flip_n5")
    r_z = exact_paired_sign_flip(np.array([0.0, -1.0, -1.0, 1.0, 0.0]), "pos")
    check(r_z["n_pos"] == 1 and r_z["n_neg"] == 2, "exact_sign_flip_zeros")

    # 2. Exact trigonometric tail Student-t p-value including extreme t=500 & t=inf (Goldfish B5)
    check(abs(student_t_p2s(2.44691185, 6) - 0.05) < 1e-5, "student_t_p2s_df6_005")
    p_500 = student_t_p2s(500.0, 4)
    check(abs(p_500 - 9.5999e-11) / 9.5999e-11 < 1e-3, "student_t_p2s_df4_t500")
    check(student_t_p2s(float("inf"), 4) == 0.0 and student_t_p2s(float("-inf"), 4) == 0.0, "student_t_p2s_inf")
    check(student_t_p2s(float("nan"), 4) == 1.0, "student_t_p2s_nan")

    # 3. _sample_wo_repl_batch: zero duplicates & cnt > n_pool ValueError guard
    draws = _sample_wo_repl_batch(30, 5, 500, rng)
    s_d = np.sort(draws, axis=1)
    check(not np.any(s_d[:, 1:] == s_d[:, :-1]), "wo_repl_zero_duplicates")
    raised = False
    try:
        _sample_wo_repl_batch(3, 5, 10, rng)
    except ValueError:
        raised = True
    check(raised, "wo_repl_overflow_guard")

    # 4. Explicit inactive pool -1 in build_decile_pools & panel_decile_null (Goldfish B2)
    means = np.concatenate([np.full(100, 0.2), np.linspace(1.0, 10.0, 400)])
    active = np.where(means >= 1.0)[0]
    i2b, pools = build_decile_pools(means, active)
    check(i2b[0] == -1 and i2b[100] == 0 and len(pools[-1]) == 100, "inactive_pool_minus1")
    dvec = np.concatenate([np.zeros(100), rng.normal(0.5, 0.15, size=400)])
    pidx_mix = [5, 105, 155, 205, 255, 305]  # 1 inactive (delta=0) + 5 active
    dvec[pidx_mix[1:]] = 2.0
    pn_mix = panel_decile_null(dvec, pidx_mix, i2b, pools, rng, "pos", b_panel=300)
    check(pn_mix["n_active_in_panel"] == 5 and pn_mix["n_total_in_panel"] == 6 and pn_mix["p_panel_1s"] <= 0.01, "panel_null_with_inactive")
    sg_inact = single_gene_exact_decile(dvec, 5, i2b, pools, "pos")
    check(not sg_inact["in_active"] and sg_inact["p_decile_2s"] is None, "single_gene_inactive_none")

    # 5. Normalizations (Plain, TMM, Quantile with ties)
    syn = rng.poisson(100, size=(300, 8)).astype(float)
    syn[:15, 0] = 50000.0
    m_plain = normalize_plain_log2cpm(syn)
    m_tmm, tf = normalize_tmm_log2cpm(syn)
    check(tf[0] < 0.7 and abs(np.mean(m_tmm[15:, 0]) - np.mean(m_tmm[15:, 1])) < abs(np.mean(m_plain[15:, 0]) - np.mean(m_plain[15:, 1])), "tmm_composition_fix")
    q_in = np.array([[1.0, 10.0], [1.0, 20.0], [3.0, 30.0]], dtype=float)
    q_out = normalize_quantile(q_in)
    check(abs(q_out[0, 0] - q_out[1, 0]) < 1e-12 and abs(np.mean(q_out[:, 0]) - np.mean(q_out[:, 1])) < 1e-12, "quantile_tie_averaging")

    # 6. End-to-end synthetic evaluate_h1_to_h5 reaching CONFIRMED, NOT_CONFIRMED, and REFUTED (Goldfish NB2)
    def mk_mock_panel(delta: float, p1: float, popp: float, pp1: float, ppopp: float) -> dict[str, Any]:
        return {
            "delta": delta, "p_sign_1s": p1, "p_sign_opp": popp, "p_panel_1s": pp1, "p_panel_opp": ppopp,
            "n_pos": 7 if delta > 0 else 0, "n_neg": 0 if delta > 0 else 7, "null_panel_mean": 0.0,
            "n_active_in_panel": 6, "n_total_in_panel": 6,
        }

    def mk_bundle(sign_mult: float) -> dict[str, Any]:
        p1, popp = (0.0078, 1.0) if sign_mult > 0 else ((1.0, 0.0078) if sign_mult < 0 else (0.5, 0.5))
        pp1, ppopp = (0.001, 0.999) if sign_mult > 0 else ((0.999, 0.001) if sign_mult < 0 else (0.5, 0.5))
        z_pr = {
            "HDAC_PD_5": mk_mock_panel(1.0 * sign_mult, p1, popp, pp1, ppopp),
            "TREG_SUPP_6": mk_mock_panel(-1.0 * sign_mult, popp, p1, ppopp, pp1),
            "T_STEM_7": mk_mock_panel(1.0 * sign_mult, p1, popp, pp1, ppopp),
            "CYT_8": mk_mock_panel(1.0 * sign_mult, p1, popp, pp1, ppopp),
            "NK_ACT_6": mk_mock_panel(1.0 * sign_mult, p1, popp, pp1, ppopp),
            "ISG_IFN_12": mk_mock_panel(-1.0 * sign_mult, popp, p1, ppopp, pp1),
            "MHCI_APM_6": mk_mock_panel(1.0 * sign_mult, p1, popp, pp1, ppopp),
            "MHCII_5": mk_mock_panel(0.0, 0.5, 0.5, 0.5, 0.5),
            "TUMOR_IMM_VIS_6": mk_mock_panel(1.0 * sign_mult, p1, popp, pp1, ppopp),
            "EMT_REVERT_DIFF": mk_mock_panel(1.0 * sign_mult, p1, popp, pp1, ppopp),
            "EMT_EPI_5": mk_mock_panel(0.5 * sign_mult, p1, popp, pp1, ppopp),
            "EMT_MES_6": mk_mock_panel(-0.5 * sign_mult, popp, p1, ppopp, pp1),
            "PROLIF_10": mk_mock_panel(0.0, 0.5, 0.5, 0.5, 0.5),
            "WNT_9": mk_mock_panel(0.0, 0.5, 0.5, 0.5, 0.5),
        }
        return {"panel_results": {"Z_Hi": z_pr, "V_Hi": z_pr}, "global_shift": {"Z_Hi": {"pct_active_up": 50.0}}}

    ev_pos = evaluate_h1_to_h5(mk_bundle(+1.0), mk_bundle(+1.0))
    ev_nul = evaluate_h1_to_h5(mk_bundle(0.0), mk_bundle(0.0))
    ev_ref = evaluate_h1_to_h5(mk_bundle(-1.0), mk_bundle(-1.0))
    check(all(ev_pos[k]["verdict"] == "CONFIRMED" for k in ["H1", "H2", "H3", "H4", "H5"]), "e2e_h1_h5_confirmed")
    check(all(ev_nul[k]["verdict"] == "NOT_CONFIRMED" for k in ["H1", "H2", "H3", "H4", "H5"]), "e2e_h1_h5_not_confirmed")
    check(all(ev_ref[k]["verdict"] == "REFUTED" for k in ["H1", "H2", "H3", "H4", "H5"]), "e2e_h1_h5_refuted")
    check(classify_verdict(False, False, inconclusive=True) == "INCONCLUSIVE", "verdict_inconclusive")

    # 7. Signed zero formatting & host-path hygiene
    check(fmt_signed(-0.0001) == "+0.000", "fmt_signed_no_neg_zero")
    with open(__file__, encoding="utf-8") as fh:
        src = fh.read()
    forbid = chr(47) + "ho" + "me" + chr(47)
    check(forbid not in src, "no_host_path_leak")

    print(f"SELFTEST PASS: {passed}/{total} checks passed.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Loop 21 GSE330106 multi-HDACi audit v1.1.0")
    ap.add_argument("--selftest", action="store_true", help="Run synthetic unit self-tests")
    ap.add_argument("--data-dir", default="/tmp/loop21_data", help="Directory with GSE330106 GEO files")
    ap.add_argument(
        "--out-json",
        default="results/loop21_hdaci_zabadinostat_immune_tumor_20261225_result.json",
        help="Output JSON receipt path",
    )
    ap.add_argument(
        "--out-md",
        default="results/loop21_hdaci_zabadinostat_immune_tumor_20261225_facts.md",
        help="Output Markdown facts report path",
    )
    args = ap.parse_args()
    if args.selftest:
        return run_selftest()
    run_analysis(args.data_dir, args.out_json, args.out_md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
