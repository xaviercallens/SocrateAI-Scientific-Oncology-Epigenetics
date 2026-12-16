#!/usr/bin/env python3
"""Loop 9: Single-Cell Compartment Dissection of Surviving AureliaDB/OncoGraph Signals
in Human Colorectal Cancer (GSE132465 SMC, GSE144735 KUL3) and ICB-Treated Melanoma
(GSE120575 Sade-Feldman).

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
import subprocess
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np
from scipy import stats

SEED = 20261216
B_PERM = 2000
B_PANEL = 2000
B_BOOT = 2000
MATCH_POOL = 200
SC3_POOL = 2000

WNT_9 = ["MYC", "AXIN2", "LGR5", "ASCL2", "NKD1", "NOTUM", "APCDD1", "RNF43", "ZNRF3"]
CYT_8 = ["CD8A", "CD8B", "CD3E", "CD247", "PRF1", "GZMB", "IFNG", "FASLG"]
LICENSE_4 = ["CD4", "CD40", "CD40LG", "HLA-DRA"]
STROMA_6 = ["POSTN", "FAP", "COL1A1", "COL3A1", "FN1", "VIM"]
BRD9_AXIS = ["BRD9", "CDK4", "CDKN1B"]
EXTRA_MARKERS = ["B2M", "HLA-A"]

ALL_TARGETS = sorted(set(WNT_9 + CYT_8 + LICENSE_4 + STROMA_6 + BRD9_AXIS + EXTRA_MARKERS))
TARGET_SET = set(ALL_TARGETS)

CD4_SUBTYPES = {
    "CD4+ T cells",
    "T follicular helper cells",
    "T helper 17 cells",
    "Regulatory T cells",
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


def parse_sparse_tsv_line(
    raw: bytes,
    n_expected_vals: int,
    strip_trailing_tab: bool = False,
) -> Tuple[str, np.ndarray, np.ndarray, bool]:
    """Parse one gene row of a sparse tab-delimited single-cell expression file.

    Returns (gene_symbol, nonzero_col_indices, nonzero_float_values, is_valid_row).
    Skips literal b'0' and b'0.00' tokens at byte level without Python per-cell split.
    """
    line = raw.rstrip(b"\r\n")
    if strip_trailing_tab and line.endswith(b"\t"):
        line = line[:-1]
    buf = np.frombuffer(line, dtype=np.uint8)
    tabs = np.flatnonzero(buf == 9)
    if len(tabs) != n_expected_vals:
        gene = line[: int(tabs[0])].decode("utf-8", errors="replace") if len(tabs) > 0 else ""
        return gene, np.empty(0, dtype=np.int64), np.empty(0, dtype=np.float64), False
    gene = line[: int(tabs[0])].decode("utf-8", errors="replace")
    starts = tabs + 1
    ends = np.empty_like(tabs)
    ends[:-1] = tabs[1:]
    ends[-1] = len(line)
    lens = ends - starts
    # Fast skip for "0" (len==1, '0'==48) and "0.00" (len==4, '0','.','0','0')
    is_zero = (lens == 1) & (buf[starts] == 48)
    is_zero4 = lens == 4
    if np.any(is_zero4):
        idx4 = np.flatnonzero(is_zero4)
        s4 = starts[idx4]
        z4 = (
            (buf[s4] == 48)
            & (buf[s4 + 1] == 46)
            & (buf[s4 + 2] == 48)
            & (buf[s4 + 3] == 48)
        )
        is_zero[idx4[z4]] = True
    nz = np.flatnonzero(~is_zero)
    if len(nz) == 0:
        return gene, nz, np.empty(0, dtype=np.float64), True
    try:
        vals = np.fromiter(
            (float(line[int(starts[k]) : int(ends[k])]) for k in nz),
            dtype=np.float64,
            count=len(nz),
        )
    except ValueError:
        return gene, np.empty(0, dtype=np.int64), np.empty(0, dtype=np.float64), False
    if not np.all(np.isfinite(vals)):
        return gene, np.empty(0, dtype=np.int64), np.empty(0, dtype=np.float64), False
    return gene, nz, vals, True


def _map_crc_atomic_comp(cell_type: str, cell_subtype: str) -> str:
    if cell_type == "Epithelial cells":
        return "Epi"
    if cell_subtype == "CD8+ T cells":
        return "CD8"
    if cell_subtype in CD4_SUBTYPES:
        return "CD4"
    if cell_type == "T cells":
        return "OtherT_NK"
    if cell_type == "Myeloids":
        return "Myeloid"
    if cell_type == "B cells":
        return "B"
    if cell_type == "Stromal cells":
        return "Stromal"
    return "Other"


def stream_crc_pseudobulk(
    ann_path: str,
    tpm_path: str,
    min_mean_keep: float = 0.005,
) -> Dict[str, Any]:
    """Stream a Lee et al. CRC scRNA-seq matrix into atomic (Patient, Class, Comp) sums."""
    cell_ids: List[str] = []
    bucket_keys: List[Tuple[str, str, str]] = []
    key_to_id: Dict[Tuple[str, str, str], int] = {}
    cell_bucket_ids: List[int] = []
    with gzip.open(ann_path, "rt", encoding="utf-8") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        assert hdr[:6] == ["Index", "Patient", "Class", "Sample", "Cell_type", "Cell_subtype"], hdr
        for line in f:
            idx, pt, cls, _samp, ct, sub = line.rstrip("\r\n").split("\t")
            comp = _map_crc_atomic_comp(ct, sub)
            key = (pt, cls, comp)
            bid = key_to_id.get(key)
            if bid is None:
                bid = len(bucket_keys)
                key_to_id[key] = bid
                bucket_keys.append(key)
            cell_ids.append(idx)
            cell_bucket_ids.append(bid)

    n_cells = len(cell_ids)
    n_buckets = len(bucket_keys)
    cell_bucket_arr = np.array(cell_bucket_ids, dtype=np.int64)
    bucket_counts = np.bincount(cell_bucket_arr, minlength=n_buckets).astype(np.float64)

    proc = subprocess.Popen(["gzip", "-dc", tpm_path], stdout=subprocess.PIPE, bufsize=4 << 20)
    assert proc.stdout is not None
    hdr_line = proc.stdout.readline().rstrip(b"\r\n").decode("utf-8")
    tpm_cells = hdr_line.split("\t")[1:]
    if len(tpm_cells) != n_cells:
        proc.terminate()
        raise RuntimeError(f"Cell count mismatch: ann={n_cells} vs tpm={len(tpm_cells)}")
    exact_order = tpm_cells == cell_ids
    if not exact_order:
        cell_to_pos = {c: i for i, c in enumerate(cell_ids)}
        perm = np.array([cell_to_pos[c] for c in tpm_cells], dtype=np.int64)
        cell_bucket_arr = cell_bucket_arr[perm]

    kept_genes: List[str] = []
    kept_sums: List[np.ndarray] = []
    seen_genes: set[str] = set()
    total_rows = 0
    bad_rows = 0
    dup_rows = 0

    for raw in proc.stdout:
        total_rows += 1
        gene, nz, vals, ok = parse_sparse_tsv_line(raw, n_cells, strip_trailing_tab=False)
        if not ok:
            bad_rows += 1
            continue
        if gene in seen_genes:
            dup_rows += 1
            continue
        seen_genes.add(gene)
        if len(nz) == 0:
            if gene in TARGET_SET:
                kept_genes.append(gene)
                kept_sums.append(np.zeros(n_buckets, dtype=np.float64))
            continue
        bsums = np.bincount(cell_bucket_arr[nz], weights=vals, minlength=n_buckets)
        # Keep gene if target OR mean expression in any bucket-weighted average >= threshold
        overall_mean = float(bsums.sum() / n_cells)
        max_bucket_mean = float(np.max(bsums / np.maximum(bucket_counts, 1.0)))
        if gene in TARGET_SET or overall_mean >= min_mean_keep or max_bucket_mean >= 0.05:
            kept_genes.append(gene)
            kept_sums.append(bsums)

    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"gzip -dc failed on {os.path.basename(tpm_path)} with code {ret}")

    sums_mat = np.vstack(kept_sums) if kept_sums else np.zeros((0, n_buckets), dtype=np.float64)
    gene_to_idx = {g: i for i, g in enumerate(kept_genes)}
    return {
        "genes": kept_genes,
        "gene_to_idx": gene_to_idx,
        "sums": sums_mat,  # shape (n_kept_genes, n_buckets)
        "bucket_keys": bucket_keys,
        "bucket_counts": bucket_counts,
        "n_cells": n_cells,
        "total_rows": total_rows,
        "bad_rows": bad_rows,
        "dup_rows": dup_rows,
        "exact_order": exact_order,
    }


def build_crc_compartment_matrix(
    pb: Dict[str, Any],
    patients: Sequence[str],
    cls: str,
    include_comps: Sequence[str],
    min_cells: int,
) -> Tuple[List[str], np.ndarray, np.ndarray]:
    """Combine atomic buckets into exact cell-weighted pseudobulk means per patient.

    Returns (valid_patients, expr_matrix [n_genes, n_valid_patients], cell_counts [n_valid_patients]).
    """
    comp_set = set(include_comps)
    pt_to_bidxs: Dict[str, List[int]] = defaultdict(list)
    for bid, (pt, cl, comp) in enumerate(pb["bucket_keys"]):
        if cl == cls and comp in comp_set:
            pt_to_bidxs[pt].append(bid)

    valid_pts: List[str] = []
    cols: List[np.ndarray] = []
    counts: List[int] = []
    sums = pb["sums"]
    bcounts = pb["bucket_counts"]
    for pt in patients:
        bidxs = pt_to_bidxs.get(pt, [])
        if not bidxs:
            continue
        tot_c = float(np.sum(bcounts[bidxs]))
        if tot_c < min_cells:
            continue
        tot_s = np.sum(sums[:, bidxs], axis=1)
        valid_pts.append(pt)
        cols.append(tot_s / tot_c)
        counts.append(int(round(tot_c)))
    if not cols:
        return [], np.zeros((sums.shape[0], 0), dtype=np.float64), np.zeros(0, dtype=np.int64)
    return valid_pts, np.column_stack(cols), np.array(counts, dtype=np.int64)


def stream_gse120575_pseudobulk(
    meta_path: str,
    tpm_path: str,
    min_mean_keep: float = 0.01,
) -> Dict[str, Any]:
    """Two-pass exact streamer for GSE120575 (Sade-Feldman melanoma CD45+ scRNA-seq).

    Pass 1 parses only the 4 lineage gating markers (CD3E, CD8A, CD4, HLA-DRA) to define
    exact per-cell lineage buckets (CD8_gated, CD4_APC_gated, Other_CD45).
    Pass 2 aggregates all expressed genes into atomic (biopsy, gate) sums.
    """
    cell_to_biop: Dict[str, str] = {}
    biop_resp: Dict[str, str] = {}
    biop_tx: Dict[str, str] = {}
    with gzip.open(meta_path, "rt", encoding="utf-8", errors="replace") as f:
        in_samples = False
        for line in f:
            p = line.rstrip("\r\n").split("\t")
            if p and p[0] == "Sample name":
                in_samples = True
                continue
            if in_samples:
                if not p[0].startswith("Sample "):
                    break
                cell, biop, resp, tx = p[1], p[4], p[5], p[6]
                cell_to_biop[cell] = biop
                biop_resp[biop] = resp
                biop_tx[biop] = tx

    # Read header (2 rows) & Pass 1 marker scan
    gate_markers = {"CD3E", "CD8A", "CD4", "HLA-DRA"}
    marker_vecs: Dict[str, np.ndarray] = {}

    proc1 = subprocess.Popen(["gzip", "-dc", tpm_path], stdout=subprocess.PIPE, bufsize=4 << 20)
    assert proc1.stdout is not None
    h0 = proc1.stdout.readline().rstrip(b"\r\n").decode("utf-8").split("\t")
    h1 = proc1.stdout.readline().rstrip(b"\r\n").decode("utf-8").split("\t")
    tpm_cells = h0[1:]
    tpm_row1_biops = h1[1:]
    n_cells = len(tpm_cells)
    missing_meta = sum(1 for c in tpm_cells if c not in cell_to_biop)
    if missing_meta > 0:
        proc1.terminate()
        raise RuntimeError(f"GSE120575 missing {missing_meta} cells in metadata")

    # Track which biopsies had _T_enriched or _myeloid_enriched sorting tags in row 1
    biop_sort_tags: Dict[str, set[str]] = defaultdict(set)
    for c, r1b in zip(tpm_cells, tpm_row1_biops):
        mb = cell_to_biop[c]
        if r1b != mb:
            biop_sort_tags[mb].add(r1b)

    for raw in proc1.stdout:
        tab = raw.find(b"\t")
        if tab <= 0:
            continue
        gname = raw[:tab].decode("utf-8", errors="replace")
        if gname in gate_markers and gname not in marker_vecs:
            _, nz, vals, ok = parse_sparse_tsv_line(raw, n_cells, strip_trailing_tab=True)
            if not ok:
                proc1.terminate()
                raise RuntimeError(f"Failed parsing gating marker {gname}")
            vec = np.zeros(n_cells, dtype=np.float64)
            vec[nz] = vals
            marker_vecs[gname] = vec
            if len(marker_vecs) == len(gate_markers):
                break
    proc1.terminate()
    proc1.wait()
    if len(marker_vecs) != len(gate_markers):
        raise RuntimeError(f"Missing gating markers: {gate_markers - set(marker_vecs)}")

    # Assign each cell an atomic (biopsy, gate) bucket
    cd8_mask = (marker_vecs["CD3E"] > 0.0) & (marker_vecs["CD8A"] > 0.0) & (marker_vecs["CD4"] == 0.0)
    cd4_apc_mask = (~cd8_mask) & ((marker_vecs["CD4"] > 0.0) | ((marker_vecs["HLA-DRA"] > 0.0) & (marker_vecs["CD8A"] == 0.0)))

    bucket_keys: List[Tuple[str, str]] = []
    key_to_id: Dict[Tuple[str, str], int] = {}
    cell_bucket_ids = np.empty(n_cells, dtype=np.int64)
    for i, c in enumerate(tpm_cells):
        biop = cell_to_biop[c]
        if cd8_mask[i]:
            gate = "CD8_gated"
        elif cd4_apc_mask[i]:
            gate = "CD4_APC_gated"
        else:
            gate = "Other_CD45"
        key = (biop, gate)
        bid = key_to_id.get(key)
        if bid is None:
            bid = len(bucket_keys)
            key_to_id[key] = bid
            bucket_keys.append(key)
        cell_bucket_ids[i] = bid

    n_buckets = len(bucket_keys)
    bucket_counts = np.bincount(cell_bucket_ids, minlength=n_buckets).astype(np.float64)

    # Pass 2: full transcriptome aggregation
    proc2 = subprocess.Popen(["gzip", "-dc", tpm_path], stdout=subprocess.PIPE, bufsize=4 << 20)
    assert proc2.stdout is not None
    proc2.stdout.readline()
    proc2.stdout.readline()

    kept_genes: List[str] = []
    kept_sums: List[np.ndarray] = []
    seen_genes: set[str] = set()
    total_rows = 0
    bad_rows = 0
    dup_rows = 0

    for raw in proc2.stdout:
        total_rows += 1
        gene, nz, vals, ok = parse_sparse_tsv_line(raw, n_cells, strip_trailing_tab=True)
        if not ok:
            bad_rows += 1
            continue
        if gene in seen_genes:
            dup_rows += 1
            continue
        seen_genes.add(gene)
        if len(nz) == 0:
            if gene in TARGET_SET:
                kept_genes.append(gene)
                kept_sums.append(np.zeros(n_buckets, dtype=np.float64))
            continue
        bsums = np.bincount(cell_bucket_ids[nz], weights=vals, minlength=n_buckets)
        overall_mean = float(bsums.sum() / n_cells)
        if gene in TARGET_SET or overall_mean >= min_mean_keep:
            kept_genes.append(gene)
            kept_sums.append(bsums)

    ret = proc2.wait()
    if ret != 0:
        raise RuntimeError(f"gzip -dc failed on {os.path.basename(tpm_path)} with code {ret}")

    sums_mat = np.vstack(kept_sums) if kept_sums else np.zeros((0, n_buckets), dtype=np.float64)
    gene_to_idx = {g: i for i, g in enumerate(kept_genes)}
    return {
        "genes": kept_genes,
        "gene_to_idx": gene_to_idx,
        "sums": sums_mat,
        "bucket_keys": bucket_keys,
        "bucket_counts": bucket_counts,
        "biop_resp": biop_resp,
        "biop_tx": biop_tx,
        "biop_sort_tags": {k: sorted(v) for k, v in biop_sort_tags.items()},
        "n_cells": n_cells,
        "total_rows": total_rows,
        "bad_rows": bad_rows,
        "dup_rows": dup_rows,
    }


def build_gse120575_biopsy_matrix(
    pb: Dict[str, Any],
    biopsies: Sequence[str],
    include_gates: Sequence[str],
    min_cells: int,
) -> Tuple[List[str], np.ndarray, np.ndarray]:
    gate_set = set(include_gates)
    b_to_bidxs: Dict[str, List[int]] = defaultdict(list)
    for bid, (biop, gate) in enumerate(pb["bucket_keys"]):
        if gate in gate_set:
            b_to_bidxs[biop].append(bid)
    valid_b: List[str] = []
    cols: List[np.ndarray] = []
    counts: List[int] = []
    sums = pb["sums"]
    bcounts = pb["bucket_counts"]
    for b in biopsies:
        bidxs = b_to_bidxs.get(b, [])
        if not bidxs:
            continue
        tot_c = float(np.sum(bcounts[bidxs]))
        if tot_c < min_cells:
            continue
        tot_s = np.sum(sums[:, bidxs], axis=1)
        valid_b.append(b)
        cols.append(tot_s / tot_c)
        counts.append(int(round(tot_c)))
    if not cols:
        return [], np.zeros((sums.shape[0], 0), dtype=np.float64), np.zeros(0, dtype=np.int64)
    return valid_b, np.column_stack(cols), np.array(counts, dtype=np.int64)


# ---------------- Statistical primitives ---------------- #


def zscore_vec(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=np.float64)
    sd = float(np.std(x, ddof=1)) if len(x) > 1 else 0.0
    if sd <= 1e-12:
        return np.zeros_like(x)
    return (x - float(np.mean(x))) / sd


def zscore_rows(mat: np.ndarray) -> np.ndarray:
    means = np.mean(mat, axis=1, keepdims=True)
    sds = np.std(mat, axis=1, ddof=1, keepdims=True)
    sds = np.where(sds <= 1e-12, 1.0, sds)
    return (mat - means) / sds


def auroc_score(scores: np.ndarray, labels: np.ndarray) -> float:
    y = np.asarray(labels, dtype=np.int64)
    s = np.asarray(scores, dtype=np.float64)
    n1 = int(np.sum(y == 1))
    n0 = int(np.sum(y == 0))
    if n1 == 0 or n0 == 0:
        return float("nan")
    ranks = stats.rankdata(s)
    r1 = float(np.sum(ranks[y == 1]))
    return (r1 - n1 * (n1 + 1) / 2.0) / (n1 * n0)


def spearman_r(x: np.ndarray, y: np.ndarray) -> float:
    if len(x) < 3 or np.std(x) <= 1e-12 or np.std(y) <= 1e-12:
        return 0.0
    r = stats.spearmanr(x, y).statistic
    return 0.0 if not np.isfinite(r) else float(r)


def build_matched_pools(
    gene_means: np.ndarray,
    genes: Sequence[str],
    target_indices: Sequence[int],
    exclude_set: set[str],
    pool_size: int = MATCH_POOL,
) -> List[np.ndarray]:
    """For each target gene index, return indices of the nearest non-target genes by mean expression."""
    bg_indices = np.array(
        [i for i, g in enumerate(genes) if g not in exclude_set and np.isfinite(gene_means[i])],
        dtype=np.int64,
    )
    bg_means = gene_means[bg_indices]
    order = np.argsort(bg_means)
    bg_sorted_idx = bg_indices[order]
    bg_sorted_val = bg_means[order]
    n_bg = len(bg_sorted_idx)
    k = min(pool_size, n_bg)
    pools: List[np.ndarray] = []
    for ti in target_indices:
        mu = float(gene_means[ti])
        pos = int(np.searchsorted(bg_sorted_val, mu))
        lo = max(0, pos - k)
        hi = min(n_bg, pos + k)
        cand = bg_sorted_idx[lo:hi]
        dists = np.abs(gene_means[cand] - mu)
        nearest = cand[np.argsort(dists)[:k]]
        pools.append(nearest)
    return pools


def paired_delta_dual_null(
    mat_a: np.ndarray,
    mat_b: np.ndarray,
    genes: Sequence[str],
    gene_to_idx: Dict[str, int],
    panel: Sequence[str],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
    b_boot: int = B_BOOT,
) -> Dict[str, Any]:
    """Paired within-patient delta mean(panel_A - panel_B) with sign-flip + matched-panel nulls."""
    t_idx = [gene_to_idx[g] for g in panel]
    diff_mat = mat_a - mat_b  # (n_genes, n_pts)
    n_pts = diff_mat.shape[1]
    pt_deltas = np.mean(diff_mat[t_idx, :], axis=0)
    obs = float(np.mean(pt_deltas))

    # Per-gene mean delta & direction count
    per_gene = {g: float(np.mean(diff_mat[gene_to_idx[g], :])) for g in panel}
    n_pos = sum(1 for v in per_gene.values() if v > 0.0)

    # Paired sign-flip permutation
    signs = rng.choice([-1.0, 1.0], size=(b_perm, n_pts))
    null_perm = np.mean(signs * pt_deltas[None, :], axis=1)
    p_perm = float((1 + np.sum(null_perm >= obs)) / (b_perm + 1))

    # Patient bootstrap 95% CI
    boot_idx = rng.integers(0, n_pts, size=(b_boot, n_pts))
    boot_vals = np.mean(pt_deltas[boot_idx], axis=1)
    ci_lo, ci_hi = [float(x) for x in np.percentile(boot_vals, [2.5, 97.5])]

    # Expression-matched random panel null (matched on combined mean expression across A and B)
    comb_means = 0.5 * (np.mean(mat_a, axis=1) + np.mean(mat_b, axis=1))
    pools = build_matched_pools(comb_means, genes, t_idx, TARGET_SET, MATCH_POOL)
    gene_mean_diffs = np.mean(diff_mat, axis=1)
    null_panel = np.zeros(b_panel, dtype=np.float64)
    for pool in pools:
        picks = rng.choice(pool, size=b_panel, replace=True)
        null_panel += gene_mean_diffs[picks]
    null_panel /= float(len(panel))
    p_panel = float((1 + np.sum(null_panel >= obs)) / (b_panel + 1))

    return {
        "n_patients": int(n_pts),
        "n_genes": len(panel),
        "obs_delta": obs,
        "ci95": [ci_lo, ci_hi],
        "n_genes_positive": int(n_pos),
        "p_perm": p_perm,
        "p_panel": p_panel,
        "panel_null_mean": float(np.mean(null_panel)),
        "panel_null_sd": float(np.std(null_panel, ddof=1)),
        "per_gene_delta": per_gene,
    }


def auroc_composite_dual_null(
    mat: np.ndarray,
    labels: np.ndarray,
    genes: Sequence[str],
    gene_to_idx: Dict[str, int],
    panels: Sequence[Sequence[str]],
    rng: np.random.Generator,
    b_perm: int = B_PERM,
    b_panel: int = B_PANEL,
    b_boot: int = B_BOOT,
) -> Dict[str, Any]:
    """AUROC of sum_p z(mean(panel_p)) with label-permutation + matched-panel nulls."""
    y = np.asarray(labels, dtype=np.int64)
    n = len(y)
    panel_idx_lists = [[gene_to_idx[g] for g in p] for p in panels]
    score = np.zeros(n, dtype=np.float64)
    for idxs in panel_idx_lists:
        score += zscore_vec(np.mean(mat[idxs, :], axis=0))
    obs = auroc_score(score, y)

    # Label permutation
    ge_perm = 0
    for _ in range(b_perm):
        yp = rng.permutation(y)
        if auroc_score(score, yp) >= obs:
            ge_perm += 1
    p_perm = float((1 + ge_perm) / (b_perm + 1))

    # Stratified bootstrap 95% CI
    pos_idx = np.flatnonzero(y == 1)
    neg_idx = np.flatnonzero(y == 0)
    boot_aucs = np.empty(b_boot, dtype=np.float64)
    y_boot = np.concatenate([np.ones(len(pos_idx), dtype=np.int64), np.zeros(len(neg_idx), dtype=np.int64)])
    for b in range(b_boot):
        bp = rng.choice(pos_idx, size=len(pos_idx), replace=True)
        bn = rng.choice(neg_idx, size=len(neg_idx), replace=True)
        s_b = np.concatenate([score[bp], score[bn]])
        boot_aucs[b] = auroc_score(s_b, y_boot)
    ci_lo, ci_hi = [float(x) for x in np.percentile(boot_aucs, [2.5, 97.5])]

    # Expression-matched random panel null
    gene_means = np.mean(mat, axis=1)
    panel_pools = [build_matched_pools(gene_means, genes, idxs, TARGET_SET, MATCH_POOL) for idxs in panel_idx_lists]
    null_panel = np.empty(b_panel, dtype=np.float64)
    for b in range(b_panel):
        sc_b = np.zeros(n, dtype=np.float64)
        for pools in panel_pools:
            picked = [int(rng.choice(pl)) for pl in pools]
            sc_b += zscore_vec(np.mean(mat[picked, :], axis=0))
        null_panel[b] = auroc_score(sc_b, y)
    p_panel = float((1 + np.sum(null_panel >= obs)) / (b_panel + 1))

    return {
        "n_total": int(n),
        "n_pos": int(len(pos_idx)),
        "n_neg": int(len(neg_idx)),
        "auroc": float(obs),
        "ci95": [ci_lo, ci_hi],
        "p_perm": p_perm,
        "p_panel": p_panel,
        "panel_null_mean": float(np.mean(null_panel)),
        "panel_null_sd": float(np.std(null_panel, ddof=1)),
    }


def evaluate_sc1_verdict(sc1a_pass: bool, sc1b_pass: bool, all_deltas_le_zero: bool) -> str:
    if sc1a_pass and sc1b_pass:
        return "CONFIRMED"
    if all_deltas_le_zero:
        return "REFUTED"
    return "NOT CONFIRMED"


def evaluate_sc2_verdict(sc2a_pass: bool, sc2b_pass: bool, sc2a_val: float, sc2b_val: float) -> str:
    if sc2a_pass and sc2b_pass:
        return "CONFIRMED"
    if sc2a_val <= 0.0 and sc2b_val <= 0.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def evaluate_sc3_verdict(sc3_pass: bool, rho: float) -> str:
    if sc3_pass:
        return "CONFIRMED"
    if rho <= 0.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def evaluate_sc4_verdict(sc4a_pass: bool, sc4a_auc: float, sc4b_auc: float) -> str:
    if sc4a_pass:
        return "CONFIRMED"
    if sc4a_auc <= 0.50 and sc4b_auc <= 0.50:
        return "REFUTED"
    return "NOT CONFIRMED"


# ---------------- Main analysis ---------------- #


def align_common_genes(pb1: Dict[str, Any], pb2: Dict[str, Any]) -> Tuple[List[str], Dict[str, int], np.ndarray, np.ndarray]:
    """Align two pseudobulk dicts onto their exact shared gene set."""
    common = sorted(set(pb1["genes"]) & set(pb2["genes"]))
    idx1 = np.array([pb1["gene_to_idx"][g] for g in common], dtype=np.int64)
    idx2 = np.array([pb2["gene_to_idx"][g] for g in common], dtype=np.int64)
    return common, {g: i for i, g in enumerate(common)}, idx1, idx2


def run_analysis(sc_dir: str, out_json: str) -> Dict[str, Any]:
    t0 = time.time()
    rng = np.random.default_rng(SEED)

    files = {
        "GSE132465_ann": os.path.join(sc_dir, "GSE132465_ann.txt.gz"),
        "GSE132465_tpm": os.path.join(sc_dir, "GSE132465_tpm.txt.gz"),
        "GSE144735_ann": os.path.join(sc_dir, "GSE144735_ann.txt.gz"),
        "GSE144735_tpm": os.path.join(sc_dir, "GSE144735_tpm.txt.gz"),
        "GSE120575_meta": os.path.join(sc_dir, "GSE120575_meta.txt.gz"),
        "GSE120575_tpm": os.path.join(sc_dir, "GSE120575_tpm.txt.gz"),
    }
    hashes = {k: {"filename": os.path.basename(p), "sha256": sha256_file(p)} for k, p in files.items()}

    print("[1/4] Streaming GSE132465 (SMC Korea CRC, 63,689 cells)...", flush=True)
    pb_smc = stream_crc_pseudobulk(files["GSE132465_ann"], files["GSE132465_tpm"])
    print(
        f"      done in {time.time()-t0:.1f}s: kept {len(pb_smc['genes'])}/{pb_smc['total_rows']} genes, "
        f"bad_rows={pb_smc['bad_rows']}, exact_order={pb_smc['exact_order']}",
        flush=True,
    )

    t1 = time.time()
    print("[2/4] Streaming GSE144735 (KUL3 Belgium CRC, 27,414 cells)...", flush=True)
    pb_kul = stream_crc_pseudobulk(files["GSE144735_ann"], files["GSE144735_tpm"])
    print(
        f"      done in {time.time()-t1:.1f}s: kept {len(pb_kul['genes'])}/{pb_kul['total_rows']} genes, "
        f"bad_rows={pb_kul['bad_rows']}, exact_order={pb_kul['exact_order']}",
        flush=True,
    )

    t2 = time.time()
    print("[3/4] Streaming GSE120575 (Sade-Feldman melanoma CD45+ ICB, 16,291 cells)...", flush=True)
    pb_mel = stream_gse120575_pseudobulk(files["GSE120575_meta"], files["GSE120575_tpm"])
    print(
        f"      done in {time.time()-t2:.1f}s: kept {len(pb_mel['genes'])}/{pb_mel['total_rows']} genes, "
        f"bad_rows={pb_mel['bad_rows']}",
        flush=True,
    )

    print("[4/4] Running pre-registered patient/biopsy-level dual-null tests (SC1-SC4)...", flush=True)

    # Identify patients in SMC & KUL3
    smc_tum_pts = sorted({pt for pt, cl, _ in pb_smc["bucket_keys"] if cl == "Tumor"})
    kul_tum_pts = sorted({pt for pt, cl, _ in pb_kul["bucket_keys"] if cl == "Tumor"})

    all_non_epi = ["CD8", "CD4", "OtherT_NK", "Myeloid", "B", "Stromal", "Other"]
    all_non_cd8 = ["Epi", "CD4", "OtherT_NK", "Myeloid", "B", "Stromal", "Other"]
    all_non_strom = ["Epi", "CD8", "CD4", "OtherT_NK", "Myeloid", "B", "Other"]
    all_comps = ["Epi", "CD8", "CD4", "OtherT_NK", "Myeloid", "B", "Stromal", "Other"]
    lic_niche = ["CD4", "Myeloid", "B"]

    # ---- SC1a: WNT_9 Epithelial specificity (SMC) & Tumor vs Normal Epithelial (SMC + KUL3) ---- #
    pts_smc_epi, mat_smc_epi, cnt_smc_epi = build_crc_compartment_matrix(pb_smc, smc_tum_pts, "Tumor", ["Epi"], 20)
    pts_smc_nepi, mat_smc_nepi, _ = build_crc_compartment_matrix(pb_smc, pts_smc_epi, "Tumor", all_non_epi, 10)
    assert pts_smc_epi == pts_smc_nepi
    sc1a_epi_vs_nonepi = paired_delta_dual_null(
        mat_smc_epi, mat_smc_nepi, pb_smc["genes"], pb_smc["gene_to_idx"], WNT_9, rng
    )

    # Paired Tumor vs Normal Epithelial across SMC + KUL3 on common gene set
    common_crc_genes, common_crc_g2i, idx_smc_c, idx_kul_c = align_common_genes(pb_smc, pb_kul)
    pts_smc_ne, mat_smc_norm_epi, _ = build_crc_compartment_matrix(pb_smc, pts_smc_epi, "Normal", ["Epi"], 20)
    smc_p_idx = [pts_smc_epi.index(p) for p in pts_smc_ne]
    mat_smc_tum_epi_paired = mat_smc_epi[:, smc_p_idx]

    pts_kul_te, mat_kul_tum_epi, cnt_kul_epi = build_crc_compartment_matrix(pb_kul, kul_tum_pts, "Tumor", ["Epi"], 20)
    pts_kul_ne, mat_kul_norm_epi, _ = build_crc_compartment_matrix(pb_kul, pts_kul_te, "Normal", ["Epi"], 20)
    kul_p_idx = [pts_kul_te.index(p) for p in pts_kul_ne]
    mat_kul_tum_epi_paired = mat_kul_tum_epi[:, kul_p_idx]

    mat_pooled_tum_epi_paired = np.hstack([mat_smc_tum_epi_paired[idx_smc_c, :], mat_kul_tum_epi_paired[idx_kul_c, :]])
    mat_pooled_norm_epi_paired = np.hstack([mat_smc_norm_epi[idx_smc_c, :], mat_kul_norm_epi[idx_kul_c, :]])
    sc1a_tum_vs_norm_pooled = paired_delta_dual_null(
        mat_pooled_tum_epi_paired, mat_pooled_norm_epi_paired, common_crc_genes, common_crc_g2i, WNT_9, rng
    )
    sc1a_tum_vs_norm_smc = paired_delta_dual_null(
        mat_smc_tum_epi_paired, mat_smc_norm_epi, pb_smc["genes"], pb_smc["gene_to_idx"], WNT_9, rng
    )
    sc1a_tum_vs_norm_kul = paired_delta_dual_null(
        mat_kul_tum_epi_paired, mat_kul_norm_epi, pb_kul["genes"], pb_kul["gene_to_idx"], WNT_9, rng
    )

    sc1a_pass = (
        sc1a_epi_vs_nonepi["obs_delta"] >= 0.15
        and sc1a_epi_vs_nonepi["p_perm"] < 0.05
        and sc1a_epi_vs_nonepi["p_panel"] < 0.05
        and sc1a_tum_vs_norm_pooled["obs_delta"] >= 0.15
        and sc1a_tum_vs_norm_pooled["p_perm"] < 0.05
        and sc1a_tum_vs_norm_pooled["p_panel"] < 0.05
    )

    # ---- SC1b: CYT_8 in CD8+ T, STROMA_6 in Stromal, LICENSE_4 in CD4+Myeloid+B (SMC Tumor) ---- #
    pts_cd8, mat_cd8, _ = build_crc_compartment_matrix(pb_smc, smc_tum_pts, "Tumor", ["CD8"], 10)
    pts_ncd8, mat_ncd8, _ = build_crc_compartment_matrix(pb_smc, pts_cd8, "Tumor", all_non_cd8, 10)
    assert pts_cd8 == pts_ncd8
    sc1b_cyt8_cd8 = paired_delta_dual_null(
        mat_cd8, mat_ncd8, pb_smc["genes"], pb_smc["gene_to_idx"], CYT_8, rng
    )

    pts_str, mat_str, _ = build_crc_compartment_matrix(pb_smc, smc_tum_pts, "Tumor", ["Stromal"], 10)
    pts_nstr, mat_nstr, _ = build_crc_compartment_matrix(pb_smc, pts_str, "Tumor", all_non_strom, 10)
    assert pts_str == pts_nstr
    sc1b_stroma6_str = paired_delta_dual_null(
        mat_str, mat_nstr, pb_smc["genes"], pb_smc["gene_to_idx"], STROMA_6, rng
    )

    pts_lic, mat_lic, _ = build_crc_compartment_matrix(pb_smc, pts_smc_epi, "Tumor", lic_niche, 10)
    assert pts_lic == pts_smc_epi
    sc1b_lic4_niche = paired_delta_dual_null(
        mat_lic, mat_smc_epi, pb_smc["genes"], pb_smc["gene_to_idx"], LICENSE_4, rng
    )

    # Per-compartment mean expression atlas for all key genes in SMC Tumor (descriptive)
    comp_defs = {
        "Epithelial": (["Epi"], 20),
        "CD8_T": (["CD8"], 10),
        "CD4_T": (["CD4"], 10),
        "Myeloid": (["Myeloid"], 10),
        "B_cell": (["B"], 10),
        "Stromal": (["Stromal"], 10),
    }
    comp_atlas: Dict[str, Dict[str, float]] = {}
    for cname, (clist, mmin) in comp_defs.items():
        cpts, cmat, _ = build_crc_compartment_matrix(pb_smc, smc_tum_pts, "Tumor", clist, mmin)
        comp_atlas[cname] = {
            "n_patients": len(cpts),
            "WNT_9": float(np.mean(cmat[[pb_smc["gene_to_idx"][g] for g in WNT_9], :])),
            "CYT_8": float(np.mean(cmat[[pb_smc["gene_to_idx"][g] for g in CYT_8], :])),
            "STROMA_6": float(np.mean(cmat[[pb_smc["gene_to_idx"][g] for g in STROMA_6], :])),
            "LICENSE_4": float(np.mean(cmat[[pb_smc["gene_to_idx"][g] for g in LICENSE_4], :])),
            "CD4": float(np.mean(cmat[pb_smc["gene_to_idx"]["CD4"], :])),
            "CD40": float(np.mean(cmat[pb_smc["gene_to_idx"]["CD40"], :])),
            "CD40LG": float(np.mean(cmat[pb_smc["gene_to_idx"]["CD40LG"], :])),
            "HLA-DRA": float(np.mean(cmat[pb_smc["gene_to_idx"]["HLA-DRA"], :])),
            "B2M": float(np.mean(cmat[pb_smc["gene_to_idx"]["B2M"], :])),
            "BRD9": float(np.mean(cmat[pb_smc["gene_to_idx"]["BRD9"], :])),
            "CDK4": float(np.mean(cmat[pb_smc["gene_to_idx"]["CDK4"], :])),
            "CDKN1B": float(np.mean(cmat[pb_smc["gene_to_idx"]["CDKN1B"], :])),
        }

    sc1b_pass = (
        sc1b_cyt8_cd8["obs_delta"] >= 0.25
        and sc1b_cyt8_cd8["p_perm"] < 0.05
        and sc1b_cyt8_cd8["p_panel"] < 0.05
        and sc1b_stroma6_str["obs_delta"] >= 0.40
        and sc1b_stroma6_str["p_perm"] < 0.05
        and sc1b_stroma6_str["p_panel"] < 0.05
        and sc1b_lic4_niche["obs_delta"] >= 0.20
        and sc1b_lic4_niche["p_perm"] < 0.05
        and sc1b_lic4_niche["p_panel"] < 0.05
    )
    sc1_all_le0 = all(
        d <= 0.0
        for d in [
            sc1a_epi_vs_nonepi["obs_delta"],
            sc1a_tum_vs_norm_pooled["obs_delta"],
            sc1b_cyt8_cd8["obs_delta"],
            sc1b_stroma6_str["obs_delta"],
            sc1b_lic4_niche["obs_delta"],
        ]
    )
    sc1_verdict = evaluate_sc1_verdict(sc1a_pass, sc1b_pass, sc1_all_le0)

    # ---- SC2: Pure Malignant Epithelial Test of BRD9 -> CDK4 (+) / CDKN1B (-) ---- #
    # Within-cohort z-scored Tumor_Epi pseudobulk across n=28 CRC tumors (22 SMC + 6 KUL3)
    z_smc_epi = zscore_rows(mat_smc_epi[idx_smc_c, :])
    z_kul_epi = zscore_rows(mat_kul_tum_epi[idx_kul_c, :])
    z_pooled_epi = np.hstack([z_smc_epi, z_kul_epi])  # shape (n_common_genes, 28)
    n_smc_e = z_smc_epi.shape[1]
    n_kul_e = z_kul_epi.shape[1]

    # Matched whole-tumor pseudobulk of the EXACT same 28 patients (bulk mixing control!)
    pts_smc_all, mat_smc_all, _ = build_crc_compartment_matrix(pb_smc, pts_smc_epi, "Tumor", all_comps, 20)
    pts_kul_all, mat_kul_all, _ = build_crc_compartment_matrix(pb_kul, pts_kul_te, "Tumor", all_comps, 20)
    assert pts_smc_all == pts_smc_epi and pts_kul_all == pts_kul_te
    z_pooled_bulk = np.hstack([zscore_rows(mat_smc_all[idx_smc_c, :]), zscore_rows(mat_kul_all[idx_kul_c, :])])

    i_brd9 = common_crc_g2i["BRD9"]
    i_cdk4 = common_crc_g2i["CDK4"]
    i_cdkn1b = common_crc_g2i["CDKN1B"]

    def _d_brd9_stats(zmat: np.ndarray, raw_means: np.ndarray, run_nulls: bool = True) -> Dict[str, Any]:
        r_pos = spearman_r(zmat[i_brd9], zmat[i_cdk4])
        r_neg = spearman_r(zmat[i_brd9], zmat[i_cdkn1b])
        d_obs = r_pos - r_neg
        out: Dict[str, Any] = {
            "n_patients": int(zmat.shape[1]),
            "rho_BRD9_CDK4": r_pos,
            "rho_BRD9_CDKN1B": r_neg,
            "D_BRD9": d_obs,
        }
        if not run_nulls:
            return out
        # Within-cohort permutation of BRD9 across patients (preserves SMC/KUL3 stratification)
        b_vec = zmat[i_brd9]
        p_vec = zmat[i_cdk4]
        n_vec = zmat[i_cdkn1b]
        ge_p = 0
        for _ in range(B_PERM):
            bp = np.concatenate([rng.permutation(b_vec[:n_smc_e]), rng.permutation(b_vec[n_smc_e:])])
            if (spearman_r(bp, p_vec) - spearman_r(bp, n_vec)) >= d_obs:
                ge_p += 1
        out["p_perm"] = float((1 + ge_p) / (B_PERM + 1))

        # Stratified bootstrap 95% CI
        boots = np.empty(B_BOOT, dtype=np.float64)
        for b in range(B_BOOT):
            s1 = rng.integers(0, n_smc_e, size=n_smc_e)
            s2 = n_smc_e + rng.integers(0, n_kul_e, size=n_kul_e)
            idx_b = np.concatenate([s1, s2])
            boots[b] = spearman_r(b_vec[idx_b], p_vec[idx_b]) - spearman_r(b_vec[idx_b], n_vec[idx_b])
        out["ci95"] = [float(x) for x in np.percentile(boots, [2.5, 97.5])]

        # 2,000 expression-matched random (g0, g+, g-) triplets
        # Pre-rank all genes once across the 28 patients for ultra-fast Spearman via Pearson on ranks!
        ranks_mat = np.apply_along_axis(stats.rankdata, 1, zmat)
        ranks_z = zscore_rows(ranks_mat)
        n_obs = float(zmat.shape[1] - 1)
        pools = build_matched_pools(raw_means, common_crc_genes, [i_brd9, i_cdk4, i_cdkn1b], TARGET_SET, MATCH_POOL)
        g0s = rng.choice(pools[0], size=B_PANEL, replace=True)
        gps = rng.choice(pools[1], size=B_PANEL, replace=True)
        gns = rng.choice(pools[2], size=B_PANEL, replace=True)
        r_p_null = np.sum(ranks_z[g0s] * ranks_z[gps], axis=1) / n_obs
        r_n_null = np.sum(ranks_z[g0s] * ranks_z[gns], axis=1) / n_obs
        d_null = r_p_null - r_n_null
        out["p_panel"] = float((1 + np.sum(d_null >= d_obs)) / (B_PANEL + 1))
        out["panel_null_mean"] = float(np.mean(d_null))
        out["panel_null_sd"] = float(np.std(d_null, ddof=1))
        return out

    raw_epi_means = np.mean(np.hstack([mat_smc_epi[idx_smc_c, :], mat_kul_tum_epi[idx_kul_c, :]]), axis=1)
    raw_bulk_means = np.mean(np.hstack([mat_smc_all[idx_smc_c, :], mat_kul_all[idx_kul_c, :]]), axis=1)

    sc2a_pure_epi_pooled = _d_brd9_stats(z_pooled_epi, raw_epi_means, run_nulls=True)
    sc2a_pure_epi_smc = _d_brd9_stats(z_smc_epi, raw_epi_means, run_nulls=False)
    sc2a_pure_epi_kul = _d_brd9_stats(z_kul_epi, raw_epi_means, run_nulls=False)
    sc2a_whole_tumor_ctrl = _d_brd9_stats(z_pooled_bulk, raw_bulk_means, run_nulls=True)

    sc2a_pass = (
        sc2a_pure_epi_pooled["D_BRD9"] >= 0.30
        and sc2a_pure_epi_pooled["p_perm"] < 0.05
        and sc2a_pure_epi_pooled["p_panel"] < 0.05
    )

    # SC2b: Paired Tumor vs Normal Pure Epithelial shift D_shift = mean(dBRD9 + dCDK4 - dCDKN1B)/3 (n=14)
    diff_epi_paired = mat_pooled_tum_epi_paired - mat_pooled_norm_epi_paired  # (n_common, 14)
    n_p14 = diff_epi_paired.shape[1]
    pt_dshift = (diff_epi_paired[i_brd9] + diff_epi_paired[i_cdk4] - diff_epi_paired[i_cdkn1b]) / 3.0
    obs_dshift = float(np.mean(pt_dshift))
    signs14 = rng.choice([-1.0, 1.0], size=(B_PERM, n_p14))
    p_perm_2b = float((1 + np.sum(np.mean(signs14 * pt_dshift[None, :], axis=1) >= obs_dshift)) / (B_PERM + 1))
    boot14 = rng.integers(0, n_p14, size=(B_BOOT, n_p14))
    ci_2b = [float(x) for x in np.percentile(np.mean(pt_dshift[boot14], axis=1), [2.5, 97.5])]

    comb_means_14 = 0.5 * (np.mean(mat_pooled_tum_epi_paired, axis=1) + np.mean(mat_pooled_norm_epi_paired, axis=1))
    pools_2b = build_matched_pools(comb_means_14, common_crc_genes, [i_brd9, i_cdk4, i_cdkn1b], TARGET_SET, MATCH_POOL)
    gmeans_14 = np.mean(diff_epi_paired, axis=1)
    null_2b = (
        gmeans_14[rng.choice(pools_2b[0], size=B_PANEL, replace=True)]
        + gmeans_14[rng.choice(pools_2b[1], size=B_PANEL, replace=True)]
        - gmeans_14[rng.choice(pools_2b[2], size=B_PANEL, replace=True)]
    ) / 3.0
    p_panel_2b = float((1 + np.sum(null_2b >= obs_dshift)) / (B_PANEL + 1))

    sc2b_shift = {
        "n_paired_patients": int(n_p14),
        "D_shift": obs_dshift,
        "ci95": ci_2b,
        "p_perm": p_perm_2b,
        "p_panel": p_panel_2b,
        "panel_null_mean": float(np.mean(null_2b)),
        "panel_null_sd": float(np.std(null_2b, ddof=1)),
        "delta_BRD9": float(np.mean(diff_epi_paired[i_brd9])),
        "delta_CDK4": float(np.mean(diff_epi_paired[i_cdk4])),
        "delta_CDKN1B": float(np.mean(diff_epi_paired[i_cdkn1b])),
    }
    sc2b_pass = obs_dshift >= 0.10 and p_perm_2b < 0.05 and p_panel_2b < 0.05
    sc2_verdict = evaluate_sc2_verdict(sc2a_pass, sc2b_pass, sc2a_pure_epi_pooled["D_BRD9"], obs_dshift)

    # ---- SC3: Pure Epithelial B2M vs Pure CD8+ T-cell CYT_8 Crosstalk (SMC n=22) ---- #
    # Align CD8 and All matrices to exact pts_smc_epi (22 tumor patients)
    pts_cd8_22, mat_cd8_22, cnt_cd8_22 = build_crc_compartment_matrix(pb_smc, pts_smc_epi, "Tumor", ["CD8"], 10)
    pts_lic_22, mat_lic_22, _ = build_crc_compartment_matrix(pb_smc, pts_smc_epi, "Tumor", lic_niche, 10)
    pts_all_22, mat_all_22, cnt_all_22 = build_crc_compartment_matrix(pb_smc, pts_smc_epi, "Tumor", all_comps, 20)
    assert pts_cd8_22 == pts_smc_epi and pts_lic_22 == pts_smc_epi and pts_all_22 == pts_smc_epi

    i_b2m_smc = pb_smc["gene_to_idx"]["B2M"]
    cyt8_idx_smc = [pb_smc["gene_to_idx"][g] for g in CYT_8]
    lic4_idx_smc = [pb_smc["gene_to_idx"][g] for g in LICENSE_4]

    epi_b2m = mat_smc_epi[i_b2m_smc, :]
    cd8_cyt8 = np.mean(mat_cd8_22[cyt8_idx_smc, :], axis=0)
    lic_niche_lic4 = np.mean(mat_lic_22[lic4_idx_smc, :], axis=0)
    frac_cd8 = cnt_cd8_22.astype(np.float64) / np.maximum(cnt_all_22.astype(np.float64), 1.0)
    bulk_b2m = mat_all_22[i_b2m_smc, :]
    bulk_cyt8 = np.mean(mat_all_22[cyt8_idx_smc, :], axis=0)

    rho_sc3 = spearman_r(epi_b2m, cd8_cyt8)
    ge_sc3 = 0
    for _ in range(B_PERM):
        if spearman_r(rng.permutation(epi_b2m), cd8_cyt8) >= rho_sc3:
            ge_sc3 += 1
    p_perm_sc3 = float((1 + ge_sc3) / (B_PERM + 1))

    boot_sc3 = np.empty(B_BOOT, dtype=np.float64)
    for b in range(B_BOOT):
        ib = rng.integers(0, len(epi_b2m), size=len(epi_b2m))
        boot_sc3[b] = spearman_r(epi_b2m[ib], cd8_cyt8[ib])
    ci_sc3 = [float(x) for x in np.percentile(boot_sc3, [2.5, 97.5])]

    # Deterministic 2,000-nearest expression-matched epithelial gene null (+ stricter 200-nearest)
    smc_epi_means = np.mean(mat_smc_epi, axis=1)
    pool_sc3_2000 = build_matched_pools(smc_epi_means, pb_smc["genes"], [i_b2m_smc], TARGET_SET, SC3_POOL)[0]
    pool_sc3_200 = pool_sc3_2000[:MATCH_POOL]
    cd8_cyt8_rank_z = zscore_vec(stats.rankdata(cd8_cyt8))
    epi_ranks_z = zscore_rows(np.apply_along_axis(stats.rankdata, 1, mat_smc_epi[pool_sc3_2000, :]))
    null_sc3_2000 = np.sum(epi_ranks_z * cd8_cyt8_rank_z[None, :], axis=1) / float(len(epi_b2m) - 1)
    p_panel_sc3 = float((1 + np.sum(null_sc3_2000 >= rho_sc3)) / (len(null_sc3_2000) + 1))
    p_panel_sc3_200 = float((1 + np.sum(null_sc3_2000[: len(pool_sc3_200)] >= rho_sc3)) / (len(pool_sc3_200) + 1))

    sc3_pass = rho_sc3 >= 0.35 and p_perm_sc3 < 0.05 and p_panel_sc3 < 0.05
    sc3_verdict = evaluate_sc3_verdict(sc3_pass, rho_sc3)

    # Diagnostic correlations for SC3 (deconvolving bulk vs pure cell)
    rho_epi_b2m_vs_frac_cd8 = spearman_r(epi_b2m, frac_cd8)
    p_epi_b2m_vs_frac_cd8 = float(stats.spearmanr(epi_b2m, frac_cd8).pvalue)
    rho_epi_b2m_vs_lic4 = spearman_r(epi_b2m, lic_niche_lic4)
    p_epi_b2m_vs_lic4 = float(stats.spearmanr(epi_b2m, lic_niche_lic4).pvalue)
    rho_bulk_b2m_vs_bulk_cyt8 = spearman_r(bulk_b2m, bulk_cyt8)
    p_bulk_b2m_vs_bulk_cyt8 = float(stats.spearmanr(bulk_b2m, bulk_cyt8).pvalue)

    # ---- SC4: GSE120575 Single-Immune-Cell CD45+ Melanoma ICB Response (48 biopsies) ---- #
    all_biops = sorted(pb_mel["biop_resp"].keys())
    post_biops = [b for b in all_biops if b.startswith("Post_")]
    pre_biops = [b for b in all_biops if b.startswith("Pre_")]
    unsorted_post_biops = [b for b in post_biops if b not in pb_mel["biop_sort_tags"]]

    all_gates = ["CD8_gated", "CD4_APC_gated", "Other_CD45"]

    def _eval_gse120575_slice(biops: Sequence[str], gates: Sequence[str], min_c: int = 10) -> Dict[str, Any]:
        vb, mat, cnts = build_gse120575_biopsy_matrix(pb_mel, biops, gates, min_c)
        y = np.array([1 if pb_mel["biop_resp"][b] == "Responder" else 0 for b in vb], dtype=np.int64)
        res_comb = auroc_composite_dual_null(
            mat, y, pb_mel["genes"], pb_mel["gene_to_idx"], [CYT_8, LICENSE_4], rng
        )
        res_cyt8 = auroc_composite_dual_null(
            mat, y, pb_mel["genes"], pb_mel["gene_to_idx"], [CYT_8], rng
        )
        res_lic4 = auroc_composite_dual_null(
            mat, y, pb_mel["genes"], pb_mel["gene_to_idx"], [LICENSE_4], rng
        )
        return {
            "n_biopsies": len(vb),
            "min_cells": int(np.min(cnts)) if len(cnts) else 0,
            "median_cells": int(np.median(cnts)) if len(cnts) else 0,
            "combined_CYT8_LICENSE4": res_comb,
            "CYT_8": res_cyt8,
            "LICENSE_4": res_lic4,
        }

    sc4a_post = _eval_gse120575_slice(post_biops, all_gates, 10)
    sc4b_pre = _eval_gse120575_slice(pre_biops, all_gates, 10)
    sc4_all48 = _eval_gse120575_slice(all_biops, all_gates, 10)
    sc4_post_unsorted = _eval_gse120575_slice(unsorted_post_biops, all_gates, 10)
    sc4_post_cd8_gated = _eval_gse120575_slice(post_biops, ["CD8_gated"], 10)
    sc4_pre_cd8_gated = _eval_gse120575_slice(pre_biops, ["CD8_gated"], 10)
    sc4_post_cd4apc_gated = _eval_gse120575_slice(post_biops, ["CD4_APC_gated"], 10)
    sc4_pre_cd4apc_gated = _eval_gse120575_slice(pre_biops, ["CD4_APC_gated"], 10)

    # Also compute descriptive CD8+ cell fraction vs response in Pre and Post (total immune composition!)
    _, _, cnt_all_post = build_gse120575_biopsy_matrix(pb_mel, post_biops, all_gates, 1)
    _, _, cnt_cd8_post = build_gse120575_biopsy_matrix(pb_mel, post_biops, ["CD8_gated"], 0)
    y_post = np.array([1 if pb_mel["biop_resp"][b] == "Responder" else 0 for b in post_biops], dtype=np.int64)
    # Exact per-biopsy CD8 fraction
    biop_gate_cnts: Dict[Tuple[str, str], float] = {}
    for bid, (biop, gate) in enumerate(pb_mel["bucket_keys"]):
        biop_gate_cnts[(biop, gate)] = float(pb_mel["bucket_counts"][bid])
    frac_cd8_post = np.array(
        [biop_gate_cnts.get((b, "CD8_gated"), 0.0) / max(1.0, sum(biop_gate_cnts.get((b, g), 0.0) for g in all_gates)) for b in post_biops]
    )
    frac_cd8_pre = np.array(
        [biop_gate_cnts.get((b, "CD8_gated"), 0.0) / max(1.0, sum(biop_gate_cnts.get((b, g), 0.0) for g in all_gates)) for b in pre_biops]
    )
    y_pre = np.array([1 if pb_mel["biop_resp"][b] == "Responder" else 0 for b in pre_biops], dtype=np.int64)

    # Paired 11 Pre -> Post patients in GSE120575 (descriptive)
    pts_120: Dict[str, Dict[str, str]] = defaultdict(dict)
    for b in all_biops:
        tp, pid = b.split("_", 1)
        pts_120[pid][tp] = b
    paired_pids = sorted([pid for pid, d in pts_120.items() if "Pre" in d and "Post" in d])
    _, mat_p_pre, _ = build_gse120575_biopsy_matrix(pb_mel, [pts_120[p]["Pre"] for p in paired_pids], all_gates, 10)
    _, mat_p_post, _ = build_gse120575_biopsy_matrix(pb_mel, [pts_120[p]["Post"] for p in paired_pids], all_gates, 10)
    paired_120_cyt8 = paired_delta_dual_null(mat_p_post, mat_p_pre, pb_mel["genes"], pb_mel["gene_to_idx"], CYT_8, rng)
    paired_120_lic4 = paired_delta_dual_null(mat_p_post, mat_p_pre, pb_mel["genes"], pb_mel["gene_to_idx"], LICENSE_4, rng)

    sc4a_comb = sc4a_post["combined_CYT8_LICENSE4"]
    sc4b_comb = sc4b_pre["combined_CYT8_LICENSE4"]
    sc4a_pass = sc4a_comb["auroc"] >= 0.70 and sc4a_comb["p_perm"] < 0.05 and sc4a_comb["p_panel"] < 0.05
    sc4b_pass = sc4b_comb["auroc"] >= 0.65 and sc4b_comb["p_perm"] < 0.05 and sc4b_comb["p_panel"] < 0.05
    sc4_verdict = evaluate_sc4_verdict(sc4a_pass, sc4a_comb["auroc"], sc4b_comb["auroc"])

    elapsed = time.time() - t0
    result = {
        "schema": "loop9_singlecell_crc_icb_compartments_v1",
        "date": "2026-12-16",
        "seed": SEED,
        "B_perm": B_PERM,
        "B_panel": B_PANEL,
        "B_boot": B_BOOT,
        "elapsed_seconds": round(elapsed, 2),
        "input_files": hashes,
        "dataset_qc": {
            "GSE132465": {
                "n_cells": pb_smc["n_cells"],
                "total_rows": pb_smc["total_rows"],
                "kept_genes": len(pb_smc["genes"]),
                "bad_rows": pb_smc["bad_rows"],
                "dup_rows": pb_smc["dup_rows"],
                "exact_cell_order": pb_smc["exact_order"],
                "n_tumor_epi_pts": len(pts_smc_epi),
                "n_paired_tum_norm_epi_pts": len(pts_smc_ne),
            },
            "GSE144735": {
                "n_cells": pb_kul["n_cells"],
                "total_rows": pb_kul["total_rows"],
                "kept_genes": len(pb_kul["genes"]),
                "bad_rows": pb_kul["bad_rows"],
                "dup_rows": pb_kul["dup_rows"],
                "exact_cell_order": pb_kul["exact_order"],
                "n_tumor_epi_pts": len(pts_kul_te),
                "n_paired_tum_norm_epi_pts": len(pts_kul_ne),
            },
            "GSE120575": {
                "n_cells": pb_mel["n_cells"],
                "total_rows": pb_mel["total_rows"],
                "kept_genes": len(pb_mel["genes"]),
                "bad_rows": pb_mel["bad_rows"],
                "dup_rows": pb_mel["dup_rows"],
                "n_biopsies_total": len(all_biops),
                "n_pre": len(pre_biops),
                "n_post": len(post_biops),
                "n_post_unsorted": len(unsorted_post_biops),
                "n_paired_patients": len(paired_pids),
                "sorted_tag_biopsies": pb_mel["biop_sort_tags"],
            },
            "common_crc_genes": len(common_crc_genes),
        },
        "SC1": {
            "verdict": sc1_verdict,
            "SC1a_pass": bool(sc1a_pass),
            "SC1b_pass": bool(sc1b_pass),
            "SC1a_WNT9_epi_vs_nonepi_SMC": sc1a_epi_vs_nonepi,
            "SC1a_WNT9_tum_vs_norm_epi_pooled14": sc1a_tum_vs_norm_pooled,
            "SC1a_WNT9_tum_vs_norm_epi_SMC8": sc1a_tum_vs_norm_smc,
            "SC1a_WNT9_tum_vs_norm_epi_KUL6": sc1a_tum_vs_norm_kul,
            "SC1b_CYT8_CD8_vs_nonCD8_SMC": sc1b_cyt8_cd8,
            "SC1b_STROMA6_stromal_vs_nonStromal_SMC": sc1b_stroma6_str,
            "SC1b_LICENSE4_CD4MyeloidB_vs_Epi_SMC": sc1b_lic4_niche,
            "SMC_compartment_mean_atlas": comp_atlas,
        },
        "SC2": {
            "verdict": sc2_verdict,
            "SC2a_pass": bool(sc2a_pass),
            "SC2b_pass": bool(sc2b_pass),
            "SC2a_pure_epi_pooled28": sc2a_pure_epi_pooled,
            "SC2a_pure_epi_SMC22": sc2a_pure_epi_smc,
            "SC2a_pure_epi_KUL6": sc2a_pure_epi_kul,
            "SC2a_whole_tumor_pseudobulk_ctrl28": sc2a_whole_tumor_ctrl,
            "SC2b_paired_tum_vs_norm_epi14": sc2b_shift,
        },
        "SC3": {
            "verdict": sc3_verdict,
            "SC3_pass": bool(sc3_pass),
            "n_patients": len(pts_smc_epi),
            "rho_epi_B2M_vs_CD8_CYT8": rho_sc3,
            "ci95": ci_sc3,
            "p_perm": p_perm_sc3,
            "p_panel_2000": p_panel_sc3,
            "p_panel_200": p_panel_sc3_200,
            "panel_null_2000_mean": float(np.mean(null_sc3_2000)),
            "panel_null_2000_sd": float(np.std(null_sc3_2000, ddof=1)),
            "diagnostics": {
                "rho_epi_B2M_vs_frac_CD8": rho_epi_b2m_vs_frac_cd8,
                "p_epi_B2M_vs_frac_CD8": p_epi_b2m_vs_frac_cd8,
                "rho_epi_B2M_vs_niche_LICENSE4": rho_epi_b2m_vs_lic4,
                "p_epi_B2M_vs_niche_LICENSE4": p_epi_b2m_vs_lic4,
                "rho_whole_tumor_pseudobulk_B2M_vs_CYT8": rho_bulk_b2m_vs_bulk_cyt8,
                "p_whole_tumor_pseudobulk_B2M_vs_CYT8": p_bulk_b2m_vs_bulk_cyt8,
            },
        },
        "SC4": {
            "verdict": sc4_verdict,
            "SC4a_pass": bool(sc4a_pass),
            "SC4b_pass": bool(sc4b_pass),
            "SC4a_Post_AllCD45": sc4a_post,
            "SC4b_Pre_AllCD45": sc4b_pre,
            "All48_AllCD45": sc4_all48,
            "Post_Unsorted20_AllCD45": sc4_post_unsorted,
            "Post_CD8_gated": sc4_post_cd8_gated,
            "Pre_CD8_gated": sc4_pre_cd8_gated,
            "Post_CD4_APC_gated": sc4_post_cd4apc_gated,
            "Pre_CD4_APC_gated": sc4_pre_cd4apc_gated,
            "CD8_fraction_AUROC": {
                "Post_29": auroc_score(frac_cd8_post, y_post),
                "Pre_19": auroc_score(frac_cd8_pre, y_pre),
            },
            "Paired11_Post_minus_Pre_AllCD45": {
                "n_patients": len(paired_pids),
                "CYT_8": paired_120_cyt8,
                "LICENSE_4": paired_120_lic4,
            },
        },
    }

    os.makedirs(os.path.dirname(os.path.abspath(out_json)), exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print(f"Saved result JSON to {out_json} in {elapsed:.2f}s", flush=True)
    return result


# ---------------- Comprehensive selftest ---------------- #


def run_selftest() -> None:
    passed = 0

    def chk(cond: bool, msg: str) -> None:
        nonlocal passed
        if not cond:
            raise AssertionError(f"SELFTEST FAILED: {msg}")
        passed += 1

    # 1. Sparse parser: normal, "0", "0.00", trailing tab, bad row
    g, nz, vals, ok = parse_sparse_tsv_line(b"MYC\t0\t1.5\t0\t2.25\n", 4, False)
    chk(ok and g == "MYC" and list(nz) == [1, 3] and np.allclose(vals, [1.5, 2.25]), "sparse basic")

    g, nz, vals, ok = parse_sparse_tsv_line(b"CD8A\t0.00\t3.14\t0.00\t\r\n", 3, True)
    chk(ok and g == "CD8A" and list(nz) == [1] and np.allclose(vals, [3.14]), "sparse 0.00 + trailing tab")

    g, nz, vals, ok = parse_sparse_tsv_line(b"ZERO\t0\t0\t0\n", 3, False)
    chk(ok and g == "ZERO" and len(nz) == 0 and len(vals) == 0, "all zero row")

    _, _, _, ok = parse_sparse_tsv_line(b"BAD\t1.0\t2.0\n", 3, False)
    chk(not ok, "bad column count detected")

    _, _, _, ok = parse_sparse_tsv_line(b"BAD2\t1.0\tNaN\t2.0\n", 3, False)
    chk(not ok, "NaN detected")

    # 2. Atomic compartment mapping
    chk(_map_crc_atomic_comp("Epithelial cells", "CMS2") == "Epi", "map Epi")
    chk(_map_crc_atomic_comp("T cells", "CD8+ T cells") == "CD8", "map CD8")
    chk(_map_crc_atomic_comp("T cells", "T follicular helper cells") == "CD4", "map Tfh->CD4")
    chk(_map_crc_atomic_comp("Stromal cells", "Myofibroblasts") == "Stromal", "map Stromal")
    chk(_map_crc_atomic_comp("Myeloids", "cDC") == "Myeloid", "map Myeloid")
    chk(_map_crc_atomic_comp("B cells", "CD19+CD20+ B") == "B", "map B")

    # 3. Exact cell-weighted union pseudobulk aggregation
    pb_mock = {
        "genes": ["G1", "G2"],
        "gene_to_idx": {"G1": 0, "G2": 1},
        "bucket_keys": [("P1", "Tumor", "CD8"), ("P1", "Tumor", "CD4"), ("P1", "Tumor", "Epi")],
        "bucket_counts": np.array([10.0, 30.0, 20.0]),
        "sums": np.array([[20.0, 120.0, 10.0], [5.0, 15.0, 40.0]]),
    }
    pts, mat, cnts = build_crc_compartment_matrix(pb_mock, ["P1"], "Tumor", ["CD8", "CD4"], 15)
    chk(pts == ["P1"] and cnts[0] == 40 and abs(mat[0, 0] - 3.5) < 1e-9 and abs(mat[1, 0] - 0.5) < 1e-9, "cell-weighted union")
    pts_empty, _, _ = build_crc_compartment_matrix(pb_mock, ["P1"], "Tumor", ["CD8"], 15)
    chk(pts_empty == [], "min_cells filter")

    # 4. Statistical primitives: AUROC, Spearman, zscore
    chk(abs(auroc_score(np.array([0.1, 0.2, 0.9, 1.0]), np.array([0, 0, 1, 1])) - 1.0) < 1e-9, "AUROC=1")
    chk(abs(auroc_score(np.array([1.0, 0.9, 0.2, 0.1]), np.array([0, 0, 1, 1])) - 0.0) < 1e-9, "AUROC=0")
    chk(abs(spearman_r(np.array([1, 2, 3, 4]), np.array([10, 20, 30, 40])) - 1.0) < 1e-9, "Spearman=1")
    z = zscore_vec(np.array([2.0, 4.0, 6.0]))
    chk(abs(np.mean(z)) < 1e-9 and abs(np.std(z, ddof=1) - 1.0) < 1e-9, "zscore")

    # 5. Synthetic positive vs null recovery for paired_delta_dual_null & auroc_composite_dual_null
    rng = np.random.default_rng(42)
    n_g, n_p = 350, 24
    genes = [f"BG_{i}" for i in range(n_g - 6)] + ["MYC", "AXIN2", "LGR5", "CD8A", "PRF1", "GZMB"]
    g2i = {g: i for i, g in enumerate(genes)}
    mat_b = rng.normal(1.0, 0.3, size=(n_g, n_p))
    mat_a = mat_b + rng.normal(0.0, 0.2, size=(n_g, n_p))
    for g in ["MYC", "AXIN2", "LGR5"]:
        mat_a[g2i[g], :] += 1.2
    res_pos = paired_delta_dual_null(mat_a, mat_b, genes, g2i, ["MYC", "AXIN2", "LGR5"], rng, b_perm=200, b_panel=200, b_boot=200)
    chk(res_pos["obs_delta"] > 0.8 and res_pos["p_perm"] < 0.01 and res_pos["p_panel"] < 0.01, "synthetic positive paired delta")
    res_null = paired_delta_dual_null(mat_a, mat_b, genes, g2i, ["CD8A", "PRF1", "GZMB"], rng, b_perm=200, b_panel=200, b_boot=200)
    chk(abs(res_null["obs_delta"]) < 0.3 and res_null["p_panel"] > 0.05, "synthetic null paired delta")

    labels = np.array([1] * 12 + [0] * 12)
    mat_c = rng.normal(2.0, 0.5, size=(n_g, n_p))
    for g in ["CD8A", "PRF1", "GZMB"]:
        mat_c[g2i[g], :12] += 1.5
    res_auc = auroc_composite_dual_null(mat_c, labels, genes, g2i, [["CD8A", "PRF1", "GZMB"]], rng, b_perm=200, b_panel=200, b_boot=200)
    chk(res_auc["auroc"] > 0.90 and res_auc["p_perm"] < 0.01 and res_auc["p_panel"] < 0.01, "synthetic positive AUROC")

    # 6. Decision rules
    chk(evaluate_sc1_verdict(True, True, False) == "CONFIRMED", "SC1 confirmed")
    chk(evaluate_sc1_verdict(True, False, False) == "NOT CONFIRMED", "SC1 not confirmed")
    chk(evaluate_sc1_verdict(False, False, True) == "REFUTED", "SC1 refuted")
    chk(evaluate_sc2_verdict(True, True, 0.4, 0.2) == "CONFIRMED", "SC2 confirmed")
    chk(evaluate_sc2_verdict(False, False, -0.1, -0.05) == "REFUTED", "SC2 refuted")
    chk(evaluate_sc2_verdict(True, False, 0.4, -0.05) == "NOT CONFIRMED", "SC2 partial")
    chk(evaluate_sc3_verdict(True, 0.5) == "CONFIRMED", "SC3 confirmed")
    chk(evaluate_sc3_verdict(False, -0.1) == "REFUTED", "SC3 refuted")
    chk(evaluate_sc4_verdict(True, 0.78, 0.55) == "CONFIRMED", "SC4 confirmed")
    chk(evaluate_sc4_verdict(False, 0.45, 0.42) == "REFUTED", "SC4 refuted")
    chk(evaluate_sc4_verdict(False, 0.62, 0.58) == "NOT CONFIRMED", "SC4 not confirmed")

    print(f"SELFTEST PASS ({passed}/{passed} checks)")


def main() -> None:
    ap = argparse.ArgumentParser(description="Loop 9 Single-Cell Compartment Dissection (CRC & Melanoma ICB)")
    ap.add_argument("--selftest", action="store_true", help="Run internal unit & synthetic recovery tests")
    ap.add_argument("--sc-dir", type=str, default="", help="Directory containing Loop 9 single-cell .gz files")
    ap.add_argument("--out", type=str, default="", help="Output JSON path")
    args = ap.parse_args()
    if args.selftest:
        run_selftest()
        return
    if not args.sc_dir or not args.out:
        ap.error("--sc-dir and --out are required unless --selftest is specified")
    run_analysis(args.sc_dir, args.out)


if __name__ == "__main__":
    main()
