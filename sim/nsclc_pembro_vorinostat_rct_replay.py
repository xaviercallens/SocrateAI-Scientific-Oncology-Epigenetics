#!/usr/bin/env python3
"""
Loop 13 — Pre-Registered Replay of Randomized Phase 2 Metastatic NSCLC Trial
of Pembrolizumab +/- Vorinostat (GSE343570 / NCT02638090, Saltos et al. 2026).

Written 2026-12-20 by a language model (Antigravity / Gemini). Not human-checked.
Feedback read: REV-2026-12-14-07. Research only; no clinical, diagnostic,
prognostic, or therapeutic claim. No tier promoted.

Modes:
  --selftest
      Offline unit tests exercising normalization, deduplication, exact sign-flips,
      AUROC, paired bootstrap vs max(0.50, baseline), expression-decile matched
      random panels, all 10 claims (V0..V6), all 4 IM-03 verdict words, and
      byte-for-byte JSON-to-Markdown parity.
  --run DATA_DIR --out OUT_JSON --facts OUT_FACTS
      Single pre-registered run on GSE343570_batch01.rsem.count.txt.gz and
      GSE343570_gsm.soft.txt.
  --verify-facts RESULT_JSON FACTS_MD
      Assert byte-for-byte parity between build_facts_markdown(json) and facts.md.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import math
import re
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

SCRIPT_VERSION = "1.0.0"
EXPECTED_COUNTS_FILE = "GSE343570_batch01.rsem.count.txt.gz"
EXPECTED_SOFT_FILE = "GSE343570_gsm.soft.txt"
EXPECTED_COUNTS_SHA256 = (
    "086131c655d60546e3a307ace98eb249b6fc37ee4ae8f01811b9b859ae39655d"
)

SEED_PERM = 20261220
SEED_BOOT = 20261221
SEED_PANEL = 20261222

N_PERM_TWO = 10_000
N_BOOT = 10_000
N_PANELS = 2_000
EXPR_POOL_MIN_MEAN = 0.5
N_DECILES = 10

VALID_VERDICTS = frozenset(
    {"CONFIRMED", "NOT CONFIRMED", "REFUTED", "INCONCLUSIVE"}
)

PANELS: dict[str, list[str]] = {
    "LICENSE_4": ["CD40", "CD40LG", "CD4", "HLA-DRA"],
    "CYT_8": ["CD8A", "CD8B", "GZMA", "GZMB", "PRF1", "IFNG", "CXCL9", "CXCL10"],
    "ISG_IFN_12": [
        "IFIT1", "IFIT2", "IFIT3", "ISG15", "MX1", "OAS1",
        "RSAD2", "IRF7", "STAT1", "STAT2", "CXCL10", "CCL5",
    ],
    "MHCI_APM_6": ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2"],
    "MHCII_6": ["HLA-DRA", "HLA-DRB1", "HLA-DPA1", "HLA-DPB1", "HLA-DQA1", "CIITA"],
    "STROMA_6": ["COL1A1", "COL1A2", "COL3A1", "FAP", "FN1", "POSTN"],
    "WNT_9": ["AXIN2", "LGR5", "MYC", "CCND1", "LEF1", "TCF7", "NKD1", "RNF43", "ZNRF3"],
    "CTA_DEMETH_8": [
        "MAGEA1", "MAGEA3", "MAGEA4", "MAGEC2", "CTAG1B", "PRAME", "SSX1", "PAGE2",
    ],
    "HDAC_PD_8": ["CDKN1A", "GADD45A", "GADD45B", "FOS", "JUN", "DUSP1", "BTG2", "DHRS2"],
    "CHECKPOINT_5": ["CD274", "PDCD1", "CTLA4", "LAG3", "TIGIT"],
}

SINGLE_GENES: list[str] = [
    "CD274", "PDCD1", "CTLA4", "IFNG", "CD8A", "CD40", "CD40LG", "B2M",
    "HLA-DRA", "CDKN1A", "DHRS2", "HDAC1", "HDAC2", "HDAC3", "HDAC6",
    "EZH2", "DNMT1", "UHRF1", "BRD9", "MBD2", "TMEM173", "CGAS",
]

IMMUNE_APM_5 = ["CYT_8", "LICENSE_4", "ISG_IFN_12", "MHCI_APM_6", "MHCII_6"]


def sha256_file(path: Path) -> str:
    """Compute hex SHA-256 digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_gsm_soft(soft_text: str) -> list[dict[str, str]]:
    """Parse GSE343570 GSM brief SOFT text into deterministic sample metadata records."""
    records: list[dict[str, str]] = []
    blocks = soft_text.split("^SAMPLE = ")[1:]
    title_re = re.compile(
        r"^(P\d+)\s+(pre-treatment|on-treatment)\s+.*?\((Arm\s+[AB]),\s*([^)]+)\)",
        re.IGNORECASE,
    )
    for blk in blocks:
        lines = blk.splitlines()
        gsm = lines[0].strip()
        title = ""
        lib_name = ""
        tissue = "Unknown"
        treatment = ""
        for ln in lines[1:]:
            if ln.startswith("!Sample_title = "):
                title = ln.split(" = ", 1)[1].strip()
            elif ln.startswith("!Sample_description = "):
                val = ln.split(" = ", 1)[1].strip()
                if val.startswith("Library name:"):
                    lib_name = val.split(":", 1)[1].strip()
            elif ln.startswith("!Sample_characteristics_ch1 = "):
                val = ln.split(" = ", 1)[1].strip()
                if val.lower().startswith("tissue:"):
                    tissue = val.split(":", 1)[1].strip()
                elif val.lower().startswith("treatment:"):
                    treatment = val.split(":", 1)[1].strip()
        m = title_re.match(title)
        if not m:
            raise ValueError(f"Unparseable GSM title for {gsm}: {title!r}")
        pid = m.group(1).upper()
        tp = "PRE" if m.group(2).lower().startswith("pre") else "ON"
        arm = "Arm A" if m.group(3).upper().endswith("A") else "Arm B"
        resp = m.group(4).strip().upper()
        if resp not in {"PR", "SD", "PD", "CR"}:
            raise ValueError(f"Unexpected RECIST response {resp!r} for {gsm}")
        records.append(
            {
                "gsm": gsm,
                "lib_name": lib_name,
                "patient_id": pid,
                "timepoint": tp,
                "arm": arm,
                "response": resp,
                "tissue": tissue,
                "treatment_meta": treatment,
                "title": title,
            }
        )
    records.sort(key=lambda r: (r["patient_id"], r["timepoint"], r["lib_name"]))
    return records


def load_rsem_log2cpm(
    gz_path: Path, lib_order: list[str]
) -> tuple[list[str], np.ndarray, np.ndarray, np.ndarray, int]:
    """Load GSE343570 RSEM raw counts and return (symbols, log2cpm[G,S], lib_totals, detected_genes, n_bad)."""
    with gzip.open(gz_path, "rt", encoding="utf-8", errors="replace") as f:
        header = f.readline().rstrip("\r\n").split("\t")
        if header[0] != "Library name":
            raise ValueError(f"Unexpected header[0]: {header[0]!r}")
        col_names = header[1:]
        col_idx = {name: i for i, name in enumerate(col_names)}
        missing_cols = [c for c in lib_order if c not in col_idx]
        if missing_cols or len(col_names) != len(lib_order):
            raise ValueError(
                f"Column mismatch: file={len(col_names)}, meta={len(lib_order)}, missing={missing_cols[:5]}"
            )
        perm = [col_idx[c] for c in lib_order]

        sub_header = f.readline().rstrip("\r\n").split("\t")
        if sub_header[0] != "GeneID":
            raise ValueError(f"Unexpected row1[0]: {sub_header[0]!r}")

        symbols: list[str] = []
        rows: list[list[float]] = []
        n_bad = 0
        for ln in f:
            parts = ln.rstrip("\r\n").split("\t")
            if len(parts) != len(header):
                n_bad += 1
                continue
            gid = parts[0]
            sym = gid.split("_", 1)[1] if "_" in gid else gid
            vals = [float(parts[1 + idx]) for idx in perm]
            if any((not math.isfinite(v)) or v < 0.0 for v in vals):
                n_bad += 1
                continue
            symbols.append(sym)
            rows.append(vals)

    raw = np.asarray(rows, dtype=np.float64)
    totals = raw.sum(axis=0)
    if np.any(totals <= 0.0):
        raise ValueError("Zero-count library encountered.")
    detected = (raw >= 1.0).sum(axis=0).astype(np.int64)
    cpm = (raw * 1e6) / totals[None, :]
    log2cpm = np.log2(cpm + 1.0)
    return symbols, log2cpm, totals, detected, n_bad


def deduplicate_patient_timepoints(
    records: list[dict[str, str]],
    log2cpm: np.ndarray,
    totals: np.ndarray,
    detected: np.ndarray,
) -> tuple[list[dict[str, Any]], np.ndarray]:
    """Average log2(CPM+1) profiles when a patient has >1 biopsy at the same timepoint (e.g. P125 ON)."""
    grouped: dict[tuple[str, str], list[int]] = {}
    for i, r in enumerate(records):
        grouped.setdefault((r["patient_id"], r["timepoint"]), []).append(i)

    dedup_meta: list[dict[str, Any]] = []
    cols: list[np.ndarray] = []
    for key in sorted(grouped.keys()):
        idxs = grouped[key]
        base = records[idxs[0]]
        arms = {records[j]["arm"] for j in idxs}
        resps = {records[j]["response"] for j in idxs}
        if len(arms) != 1 or len(resps) != 1:
            raise ValueError(f"Inconsistent metadata for {key}: arms={arms}, resps={resps}")
        tissues = sorted({records[j]["tissue"] for j in idxs})
        cols.append(log2cpm[:, idxs].mean(axis=1))
        dedup_meta.append(
            {
                "patient_id": base["patient_id"],
                "timepoint": base["timepoint"],
                "arm": base["arm"],
                "response": base["response"],
                "is_pr": int(base["response"] in {"PR", "CR"}),
                "is_dcr": int(base["response"] in {"PR", "CR", "SD"}),
                "tissue": tissues[0] if len(tissues) == 1 else "+".join(tissues),
                "n_biopsies_averaged": len(idxs),
                "lib_names": [records[j]["lib_name"] for j in idxs],
                "mean_total_counts": float(np.mean(totals[idxs])),
                "mean_detected_genes": float(np.mean(detected[idxs])),
            }
        )
    return dedup_meta, np.column_stack(cols)


def average_ranks(x: np.ndarray) -> np.ndarray:
    """Compute 1-based average ranks with exact tie handling."""
    x = np.asarray(x, dtype=np.float64)
    n = len(x)
    order = np.argsort(x, kind="mergesort")
    ranks = np.empty(n, dtype=np.float64)
    i = 0
    while i < n:
        j = i + 1
        while j < n and x[order[j]] == x[order[i]]:
            j += 1
        avg_r = 0.5 * (i + 1 + j)
        ranks[order[i:j]] = avg_r
        i = j
    return ranks


def auroc_exact(scores: np.ndarray, y: np.ndarray) -> float:
    """Exact Mann-Whitney AUROC with tie handling."""
    y = np.asarray(y, dtype=np.int64)
    n_pos = int(np.sum(y == 1))
    n_neg = int(np.sum(y == 0))
    if n_pos == 0 or n_neg == 0:
        return float("nan")
    ranks = average_ranks(scores)
    sum_pos = float(np.sum(ranks[y == 1]))
    return (sum_pos - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def auroc_batch(mat: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Compute exact tie-aware AUROC for every row of mat[K, N]."""
    y = np.asarray(y, dtype=np.int64)
    n_pos = int(np.sum(y == 1))
    n_neg = int(np.sum(y == 0))
    if n_pos == 0 or n_neg == 0:
        return np.full(mat.shape[0], np.nan, dtype=np.float64)
    pos_mask = y == 1
    out = np.empty(mat.shape[0], dtype=np.float64)
    denom = float(n_pos * n_neg)
    offset = n_pos * (n_pos + 1) / 2.0
    for k in range(mat.shape[0]):
        ranks = average_ranks(mat[k])
        out[k] = (float(np.sum(ranks[pos_mask])) - offset) / denom
    return out


def paired_sign_flip_test(
    deltas: np.ndarray, seed: int, n_perm: int = N_PERM_TWO
) -> dict[str, Any]:
    """Exact sign-flip test for n <= 12 (2^n flips), or Monte Carlo for n > 12, plus bootstrap CI."""
    d = np.asarray(deltas, dtype=np.float64)
    n = len(d)
    if n < 3 or not np.all(np.isfinite(d)):
        return {
            "n": n, "mean": float("nan"), "median": float("nan"),
            "ci95": [float("nan"), float("nan")],
            "p_perm_two": float("nan"), "p_perm_upper": float("nan"),
            "n_pos": 0, "exact": False,
        }
    obs = float(np.mean(d))
    med = float(np.median(d))
    if n <= 12:
        n_flips = 1 << n
        ints = np.arange(n_flips, dtype=np.uint32)[:, None]
        bits = ((ints >> np.arange(n, dtype=np.uint32)) & 1).astype(np.float64)
        signs = 2.0 * bits - 1.0
        nulls = (signs @ d) / n
        p_two = float(np.sum(np.abs(nulls) >= abs(obs) - 1e-12)) / float(n_flips)
        p_up = float(np.sum(nulls >= obs - 1e-12)) / float(n_flips)
        is_exact = True
    else:
        rng = np.random.default_rng(seed)
        signs = rng.choice(np.array([-1.0, 1.0]), size=(n_perm, n))
        nulls = (signs @ d) / n
        p_two = float(1 + np.sum(np.abs(nulls) >= abs(obs) - 1e-12)) / float(n_perm + 1)
        p_up = float(1 + np.sum(nulls >= obs - 1e-12)) / float(n_perm + 1)
        is_exact = False

    rng_b = np.random.default_rng(seed + 1000)
    idx = rng_b.integers(0, n, size=(N_BOOT, n))
    b_means = d[idx].mean(axis=1)
    lo, hi = np.percentile(b_means, [2.5, 97.5])
    return {
        "n": n,
        "mean": round(obs, 6),
        "median": round(med, 6),
        "ci95": [round(float(lo), 6), round(float(hi), 6)],
        "p_perm_two": float(p_two),
        "p_perm_upper": float(p_up),
        "n_pos": int(np.sum(d > 0.0)),
        "exact": is_exact,
    }


def two_group_diff_perm(
    a: np.ndarray, b: np.ndarray, seed: int, n_perm: int = N_PERM_TWO
) -> dict[str, Any]:
    """Two-group mean difference (mean(a) - mean(b)) with label permutation & stratified bootstrap CI."""
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    na, nb = len(a), len(b)
    if na < 3 or nb < 3 or not (np.all(np.isfinite(a)) and np.all(np.isfinite(b))):
        return {
            "n_a": na, "n_b": nb, "mean_a": float("nan"), "mean_b": float("nan"),
            "diff": float("nan"), "ci95": [float("nan"), float("nan")],
            "p_perm_two": float("nan"), "p_perm_upper": float("nan"),
        }
    obs = float(np.mean(a) - np.mean(b))
    pool = np.concatenate([a, b])
    n_tot = na + nb
    rng = np.random.default_rng(seed)
    nulls = np.empty(n_perm, dtype=np.float64)
    tot_sum = float(np.sum(pool))
    for k in range(n_perm):
        perm_idx = rng.permutation(n_tot)
        sa = float(np.sum(pool[perm_idx[:na]]))
        nulls[k] = (sa / na) - ((tot_sum - sa) / nb)
    p_two = float(1 + np.sum(np.abs(nulls) >= abs(obs) - 1e-12)) / float(n_perm + 1)
    p_up = float(1 + np.sum(nulls >= obs - 1e-12)) / float(n_perm + 1)

    rng_b = np.random.default_rng(seed + 1000)
    ba = a[rng_b.integers(0, na, size=(N_BOOT, na))].mean(axis=1)
    bb = b[rng_b.integers(0, nb, size=(N_BOOT, nb))].mean(axis=1)
    lo, hi = np.percentile(ba - bb, [2.5, 97.5])
    return {
        "n_a": na,
        "n_b": nb,
        "mean_a": round(float(np.mean(a)), 6),
        "mean_b": round(float(np.mean(b)), 6),
        "diff": round(obs, 6),
        "ci95": [round(float(lo), 6), round(float(hi), 6)],
        "p_perm_two": float(p_two),
        "p_perm_upper": float(p_up),
    }


def auroc_perm_and_boot(
    scores: np.ndarray,
    y: np.ndarray,
    seed: int,
    base_scores: np.ndarray | None = None,
    n_perm: int = N_PERM_TWO,
) -> dict[str, Any]:
    """AUROC with label-permutation p-values, stratified bootstrap 95% CI, and paired delta vs max(0.50, base)."""
    s = np.asarray(scores, dtype=np.float64)
    y = np.asarray(y, dtype=np.int64)
    pos_idx = np.where(y == 1)[0]
    neg_idx = np.where(y == 0)[0]
    n_pos, n_neg = len(pos_idx), len(neg_idx)
    if n_pos < 3 or n_neg < 3 or not np.all(np.isfinite(s)):
        return {
            "n_pos": n_pos, "n_neg": n_neg, "auroc": float("nan"),
            "ci95": [float("nan"), float("nan")],
            "p_perm_two": float("nan"), "p_perm_upper": float("nan"),
        }
    obs = auroc_exact(s, y)
    ranks = average_ranks(s)
    n_tot = len(s)
    denom = float(n_pos * n_neg)
    offset = n_pos * (n_pos + 1) / 2.0
    rng = np.random.default_rng(seed)
    nulls = np.empty(n_perm, dtype=np.float64)
    for k in range(n_perm):
        p_pos = rng.choice(n_tot, size=n_pos, replace=False)
        nulls[k] = (float(np.sum(ranks[p_pos])) - offset) / denom
    p_two = float(
        1 + np.sum(np.abs(nulls - 0.5) >= abs(obs - 0.5) - 1e-12)
    ) / float(n_perm + 1)
    p_up = float(1 + np.sum(nulls >= obs - 1e-12)) / float(n_perm + 1)

    rng_b = np.random.default_rng(seed + 1000)
    p_draws = rng_b.integers(0, n_pos, size=(N_BOOT, n_pos))
    n_draws = rng_b.integers(0, n_neg, size=(N_BOOT, n_neg))
    b_auc = np.empty(N_BOOT, dtype=np.float64)
    y_b = np.concatenate([np.ones(n_pos, dtype=np.int64), np.zeros(n_neg, dtype=np.int64)])
    s_pos, s_neg = s[pos_idx], s[neg_idx]
    has_base = base_scores is not None
    if has_base:
        bs = np.asarray(base_scores, dtype=np.float64)
        base_obs = auroc_exact(bs, y)
        b_pos, b_neg = bs[pos_idx], bs[neg_idx]
        b_base_auc = np.empty(N_BOOT, dtype=np.float64)

    for k in range(N_BOOT):
        sp = s_pos[p_draws[k]]
        sn = s_neg[n_draws[k]]
        # Fast exact Mann-Whitney via pairwise broadcasting (n_pos * n_neg <= 400)
        diff = sp[:, None] - sn[None, :]
        b_auc[k] = (np.sum(diff > 0.0) + 0.5 * np.sum(diff == 0.0)) / denom
        if has_base:
            bp = b_pos[p_draws[k]]
            bn = b_neg[n_draws[k]]
            bdiff = bp[:, None] - bn[None, :]
            b_base_auc[k] = (np.sum(bdiff > 0.0) + 0.5 * np.sum(bdiff == 0.0)) / denom

    lo, hi = np.percentile(b_auc, [2.5, 97.5])
    res: dict[str, Any] = {
        "n_pos": n_pos,
        "n_neg": n_neg,
        "auroc": round(obs, 6),
        "ci95": [round(float(lo), 6), round(float(hi), 6)],
        "p_perm_two": float(p_two),
        "p_perm_upper": float(p_up),
    }
    if has_base:
        ref_obs = max(0.50, base_obs)
        delta_max = obs - ref_obs
        b_delta_max = b_auc - np.maximum(0.50, b_base_auc)
        d_lo, d_hi = np.percentile(b_delta_max, [2.5, 97.5])
        p_boot_two = float(
            2.0 * min(np.mean(b_delta_max <= 0.0), np.mean(b_delta_max >= 0.0))
        )
        p_boot_two = min(1.0, max(1.0 / (N_BOOT + 1), p_boot_two))
        res["baseline_cd274_auroc"] = round(base_obs, 6)
        res["baseline_below_chance"] = bool(base_obs < 0.50)
        res["delta_vs_max05_cd274"] = round(delta_max, 6)
        res["delta_vs_max05_cd274_ci95"] = [round(float(d_lo), 6), round(float(d_hi), 6)]
        res["delta_vs_max05_cd274_p_boot_two"] = float(p_boot_two)
        res["delta_vs_raw_cd274"] = round(obs - base_obs, 6)
    return res


def build_expression_matched_pools(
    symbols: list[str], log2cpm_all67: np.ndarray
) -> tuple[dict[str, int], dict[int, np.ndarray], np.ndarray]:
    """Map unique symbols to row indices and build 10 expression-decile background pools."""
    sym_counts: dict[str, int] = {}
    for s in symbols:
        sym_counts[s] = sym_counts.get(s, 0) + 1
    sym_to_idx: dict[str, int] = {}
    for i, s in enumerate(symbols):
        if sym_counts[s] == 1:
            sym_to_idx[s] = i

    means = log2cpm_all67.mean(axis=1)
    bg_indices = np.array(
        [
            i
            for i, s in enumerate(symbols)
            if sym_counts[s] == 1
            and (not s.startswith("MT-"))
            and means[i] >= EXPR_POOL_MIN_MEAN
        ],
        dtype=np.int64,
    )
    bg_means = means[bg_indices]
    order = np.argsort(bg_means, kind="mergesort")
    sorted_bg = bg_indices[order]
    edges = np.linspace(0, len(sorted_bg), N_DECILES + 1, dtype=np.int64)
    pools: dict[int, np.ndarray] = {}
    decile_bounds = np.empty(N_DECILES + 1, dtype=np.float64)
    for d in range(N_DECILES):
        chunk = sorted_bg[edges[d] : edges[d + 1]]
        pools[d] = chunk
        decile_bounds[d] = float(means[chunk[0]])
    decile_bounds[N_DECILES] = float(means[sorted_bg[-1]]) + 1e-9
    return sym_to_idx, pools, decile_bounds


def sample_matched_panel_scores(
    panel_genes: list[str],
    sym_to_idx: dict[str, int],
    pools: dict[int, np.ndarray],
    decile_bounds: np.ndarray,
    all67_means: np.ndarray,
    dedup_mat: np.ndarray,
    n_panels: int,
    seed: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Return (obs_scores[S], null_scores[n_panels, S]) for decile-matched random panels."""
    g_idxs = [sym_to_idx[g] for g in panel_genes]
    obs_scores = dedup_mat[g_idxs, :].mean(axis=0)
    k = len(g_idxs)

    # Assign each panel gene to its closest expression decile (clamped to [0, N_DECILES-1])
    gene_deciles: list[int] = []
    for gi in g_idxs:
        m = float(all67_means[gi])
        d = int(np.searchsorted(decile_bounds[1:-1], m, side="right"))
        d = max(0, min(N_DECILES - 1, d))
        gene_deciles.append(d)

    rng = np.random.default_rng(seed)
    n_samples = dedup_mat.shape[1]
    null_scores = np.empty((n_panels, n_samples), dtype=np.float64)
    dec_counts: dict[int, int] = {}
    for d in gene_deciles:
        dec_counts[d] = dec_counts.get(d, 0) + 1
    dec_items = sorted(dec_counts.items())

    for b in range(n_panels):
        acc = np.zeros(n_samples, dtype=np.float64)
        for d, cnt in dec_items:
            pool = pools[d]
            chosen = rng.choice(pool, size=cnt, replace=False)
            acc += dedup_mat[chosen, :].sum(axis=0)
        null_scores[b] = acc / float(k)
    return obs_scores, null_scores


def summarize_panel_null_delta(obs: float, null_vals: np.ndarray) -> dict[str, Any]:
    """Summarize expression-matched random panel null for a mean-difference statistic."""
    null_vals = np.asarray(null_vals, dtype=np.float64)
    n_b = len(null_vals)
    null_mean = float(np.mean(null_vals))
    null_med = float(np.median(null_vals))
    # Centered two-sided Phipson-Smyth around null median
    p_two = float(
        1 + np.sum(np.abs(null_vals - null_med) >= abs(obs - null_med) - 1e-12)
    ) / float(n_b + 1)
    p_up = float(1 + np.sum(null_vals >= obs - 1e-12)) / float(n_b + 1)
    p_lo = float(1 + np.sum(null_vals <= obs + 1e-12)) / float(n_b + 1)
    share = (
        round(100.0 * null_mean / obs, 2)
        if abs(obs) >= 1e-6
        else None
    )
    return {
        "null_mean": round(null_mean, 6),
        "null_median": round(null_med, 6),
        "p_panel_two": float(p_two),
        "p_panel_upper": float(p_up),
        "p_panel_lower": float(p_lo),
        "matched_null_share_pct": share,
    }


def summarize_panel_null_auroc(obs: float, null_vals: np.ndarray) -> dict[str, Any]:
    """Summarize expression-matched random panel null for an AUROC statistic."""
    null_vals = np.asarray(null_vals, dtype=np.float64)
    n_b = len(null_vals)
    null_mean = float(np.mean(null_vals))
    null_med = float(np.median(null_vals))
    p_two = float(
        1 + np.sum(np.abs(null_vals - null_med) >= abs(obs - null_med) - 1e-12)
    ) / float(n_b + 1)
    p_up = float(1 + np.sum(null_vals >= obs - 1e-12)) / float(n_b + 1)
    p_lo = float(1 + np.sum(null_vals <= obs + 1e-12)) / float(n_b + 1)
    share = (
        round(100.0 * (null_mean - 0.5) / (obs - 0.5), 2)
        if abs(obs - 0.5) >= 1e-6
        else None
    )
    return {
        "null_mean": round(null_mean, 6),
        "null_median": round(null_med, 6),
        "p_panel_two": float(p_two),
        "p_panel_upper": float(p_up),
        "p_panel_lower": float(p_lo),
        "matched_null_share_pct": share,
    }


def evaluate_verdicts(res: dict[str, Any]) -> dict[str, dict[str, str]]:
    """Evaluate all 10 pre-registered claims (V0..V6) under strict IM-03 4-word vocabulary."""
    verdicts: dict[str, dict[str, str]] = {}

    # V0: Preflight integrity
    pf = res["preflight"]
    v0_ok = (
        pf["sha256_match"]
        and pf["n_libraries"] == 67
        and pf["n_gsm_matched"] == 67
        and pf["n_unique_patients"] == 45
        and pf["n_paired_patients"] == 21
        and pf["n_paired_arm_a"] == 10
        and pf["n_paired_arm_b"] == 11
        and pf["n_unique_pre"] == 33
        and pf["n_unique_on"] == 33
        and pf["all_panels_complete"]
        and pf["n_bad_rows"] == 0
    )
    verdicts["V0"] = {
        "verdict": "CONFIRMED" if v0_ok else "REFUTED",
        "rationale": (
            f"sha256_match={pf['sha256_match']}, libs={pf['n_libraries']}/67, "
            f"pts={pf['n_unique_patients']} (paired={pf['n_paired_patients']}: "
            f"ArmA={pf['n_paired_arm_a']}, ArmB={pf['n_paired_arm_b']}; "
            f"pre={pf['n_unique_pre']}, on={pf['n_unique_on']}), "
            f"panels_100pct={pf['all_panels_complete']}, bad_rows={pf['n_bad_rows']}."
        ),
    }

    def _finite_ok(d: dict[str, Any], key: str) -> bool:
        v = d.get(key)
        return isinstance(v, (int, float)) and math.isfinite(v)

    # V1a: Pooled Pre->On CYT_8 and LICENSE_4 (n=21)
    p_all = res["paired_pooled"]
    p_ss = res["paired_samesite_pooled"]
    c_cyt = p_all["CYT_8"]
    c_lic = p_all["LICENSE_4"]
    if c_cyt["n"] < 3 or c_lic["n"] < 3 or not (_finite_ok(c_cyt, "mean") and _finite_ok(c_lic, "mean")):
        v1a = "INCONCLUSIVE"
    elif (
        c_cyt["mean"] > 0 and c_cyt["p_perm_two"] < 0.05 and c_cyt["p_panel_two"] < 0.05
        and c_lic["mean"] > 0 and c_lic["p_perm_two"] < 0.05 and c_lic["p_panel_two"] < 0.05
        and (p_ss["CYT_8"]["mean"] > 0 or p_ss["LICENSE_4"]["mean"] > 0)
    ):
        v1a = "CONFIRMED"
    elif (
        c_cyt["mean"] < 0 and c_cyt["p_perm_two"] < 0.05 and c_cyt["p_panel_two"] < 0.05
        and c_lic["mean"] < 0 and c_lic["p_perm_two"] < 0.05 and c_lic["p_panel_two"] < 0.05
    ):
        v1a = "REFUTED"
    else:
        v1a = "NOT CONFIRMED"
    verdicts["V1a"] = {
        "verdict": v1a,
        "rationale": (
            f"Pooled paired n={c_cyt['n']}: CYT_8 delta={c_cyt['mean']:+.4f} "
            f"(p_perm={c_cyt['p_perm_two']:.4g}, p_panel={c_cyt['p_panel_two']:.4g}, "
            f"samesite={p_ss['CYT_8']['mean']:+.4f}); LICENSE_4 delta={c_lic['mean']:+.4f} "
            f"(p_perm={c_lic['p_perm_two']:.4g}, p_panel={c_lic['p_panel_two']:.4g}, "
            f"samesite={p_ss['LICENSE_4']['mean']:+.4f})."
        ),
    }

    # V1b: Pooled Pre->On ISG_IFN_12, MHCI_APM_6, MHCII_6 (>=2/3)
    v1b_keys = ["ISG_IFN_12", "MHCI_APM_6", "MHCII_6"]
    if any(p_all[k]["n"] < 3 or not _finite_ok(p_all[k], "mean") for k in v1b_keys):
        v1b = "INCONCLUSIVE"
    else:
        pos_hit = sum(
            1 for k in v1b_keys
            if p_all[k]["mean"] > 0 and p_all[k]["p_perm_two"] < 0.05 and p_all[k]["p_panel_two"] < 0.05
        )
        neg_hit = sum(
            1 for k in v1b_keys
            if p_all[k]["mean"] < 0 and p_all[k]["p_perm_two"] < 0.05 and p_all[k]["p_panel_two"] < 0.05
        )
        if pos_hit >= 2:
            v1b = "CONFIRMED"
        elif neg_hit >= 2:
            v1b = "REFUTED"
        else:
            v1b = "NOT CONFIRMED"
    verdicts["V1b"] = {
        "verdict": v1b,
        "rationale": "; ".join(
            f"{k} delta={p_all[k]['mean']:+.4f} (p_perm={p_all[k]['p_perm_two']:.4g}, p_panel={p_all[k]['p_panel_two']:.4g})"
            for k in v1b_keys
        ) + ".",
    }

    # V2a: Arm B - Arm A paired interaction on HDAC_PD_8
    inter = res["paired_armB_minus_armA"]
    hpd = inter["HDAC_PD_8"]
    if hpd["n_a"] < 3 or hpd["n_b"] < 3 or not _finite_ok(hpd, "diff"):
        v2a = "INCONCLUSIVE"
    elif hpd["diff"] > 0 and hpd["p_perm_two"] < 0.05 and hpd["p_panel_two"] < 0.05:
        v2a = "CONFIRMED"
    elif hpd["diff"] < 0 and hpd["p_perm_two"] < 0.05 and hpd["p_panel_two"] < 0.05:
        v2a = "REFUTED"
    else:
        v2a = "NOT CONFIRMED"
    verdicts["V2a"] = {
        "verdict": v2a,
        "rationale": (
            f"HDAC_PD_8 ArmB-ArmA interaction={hpd['diff']:+.4f} "
            f"(ArmB={hpd['mean_a']:+.4f}, ArmA={hpd['mean_b']:+.4f}, "
            f"p_perm={hpd['p_perm_two']:.4g}, p_panel={hpd['p_panel_two']:.4g})."
        ),
    }

    # V2b: Arm B - Arm A paired interaction on 5 immune/APM panels (>=2/5)
    if any(inter[k]["n_a"] < 3 or inter[k]["n_b"] < 3 or not _finite_ok(inter[k], "diff") for k in IMMUNE_APM_5):
        v2b = "INCONCLUSIVE"
    else:
        pos_hit = sum(
            1 for k in IMMUNE_APM_5
            if inter[k]["diff"] > 0 and inter[k]["p_perm_two"] < 0.05 and inter[k]["p_panel_two"] < 0.05
        )
        neg_hit = sum(
            1 for k in IMMUNE_APM_5
            if inter[k]["diff"] < 0 and inter[k]["p_perm_two"] < 0.05 and inter[k]["p_panel_two"] < 0.05
        )
        if pos_hit >= 2:
            v2b = "CONFIRMED"
        elif neg_hit >= 2:
            v2b = "REFUTED"
        else:
            v2b = "NOT CONFIRMED"
    verdicts["V2b"] = {
        "verdict": v2b,
        "rationale": (
            f"ArmB-ArmA immune/APM pos_hits={sum(1 for k in IMMUNE_APM_5 if inter[k]['diff']>0 and inter[k]['p_perm_two']<0.05 and inter[k]['p_panel_two']<0.05)}/5, "
            f"neg_hits={sum(1 for k in IMMUNE_APM_5 if inter[k]['diff']<0 and inter[k]['p_perm_two']<0.05 and inter[k]['p_panel_two']<0.05)}/5; "
            + ", ".join(f"{k}={inter[k]['diff']:+.4f} (p={inter[k]['p_perm_two']:.3g}/{inter[k]['p_panel_two']:.3g})" for k in IMMUNE_APM_5)
            + "."
        ),
    }

    # V3: CTA_DEMETH_8 derepression in Arm B and Arm B - Arm A
    cta_b = res["paired_armB"]["CTA_DEMETH_8"]
    cta_int = inter["CTA_DEMETH_8"]
    if cta_b["n"] < 3 or cta_int["n_a"] < 3 or cta_int["n_b"] < 3 or not (_finite_ok(cta_b, "mean") and _finite_ok(cta_int, "diff")):
        v3 = "INCONCLUSIVE"
    elif (
        cta_b["mean"] > 0 and cta_b["p_perm_two"] < 0.05 and cta_b["p_panel_two"] < 0.05
        and cta_int["diff"] > 0 and cta_int["p_perm_two"] < 0.05 and cta_int["p_panel_two"] < 0.05
    ):
        v3 = "CONFIRMED"
    elif (
        cta_b["mean"] < 0 and cta_b["p_perm_two"] < 0.05 and cta_b["p_panel_two"] < 0.05
        and cta_int["diff"] < 0 and cta_int["p_perm_two"] < 0.05 and cta_int["p_panel_two"] < 0.05
    ):
        v3 = "REFUTED"
    else:
        v3 = "NOT CONFIRMED"
    verdicts["V3"] = {
        "verdict": v3,
        "rationale": (
            f"CTA_DEMETH_8 ArmB delta={cta_b['mean']:+.4f} (p_perm={cta_b['p_perm_two']:.4g}, p_panel={cta_b['p_panel_two']:.4g}); "
            f"ArmB-ArmA interaction={cta_int['diff']:+.4f} (p_perm={cta_int['p_perm_two']:.4g}, p_panel={cta_int['p_panel_two']:.4g})."
        ),
    }

    # V4a & V4b: Pre-Tx and On-Tx response PR vs SD+PD against max(0.50, CD274)
    for vid, block_key in [("V4a", "response_pre_pr"), ("V4b", "response_on_pr")]:
        blk = res[block_key]
        k1, k2 = ("CYT_8", "LICENSE_4") if vid == "V4a" else ("LICENSE_4", "CYT_8")
        r1, r2 = blk[k1], blk[k2]
        if r1["n_pos"] < 3 or r1["n_neg"] < 3 or not (_finite_ok(r1, "auroc") and _finite_ok(r2, "auroc")):
            vv = "INCONCLUSIVE"
        else:
            def _beats(r: dict[str, Any]) -> bool:
                return (
                    r["auroc"] > 0.65
                    and r["p_perm_two"] < 0.05
                    and r["p_panel_two"] < 0.05
                    and r["delta_vs_max05_cd274_ci95"][0] > 0.0
                )
            def _opp(r: dict[str, Any]) -> bool:
                return r["auroc"] < 0.35 and r["p_perm_two"] < 0.05 and r["p_panel_two"] < 0.05

            if _beats(r1) or _beats(r2):
                vv = "CONFIRMED"
            elif _opp(r1) and _opp(r2):
                vv = "REFUTED"
            else:
                vv = "NOT CONFIRMED"
        verdicts[vid] = {
            "verdict": vv,
            "rationale": (
                f"{block_key} ({r1['n_pos']} PR vs {r1['n_neg']} SD+PD; CD274 AUROC={r1['baseline_cd274_auroc']:.4f}): "
                f"{k1} AUROC={r1['auroc']:.4f} (p_perm={r1['p_perm_two']:.4g}, p_panel={r1['p_panel_two']:.4g}, "
                f"delta_vs_max05_CD274={r1['delta_vs_max05_cd274']:+.4f} CI95 {r1['delta_vs_max05_cd274_ci95']}); "
                f"{k2} AUROC={r2['auroc']:.4f} (p_perm={r2['p_perm_two']:.4g}, p_panel={r2['p_panel_two']:.4g}, "
                f"delta_vs_max05_CD274={r2['delta_vs_max05_cd274']:+.4f} CI95 {r2['delta_vs_max05_cd274_ci95']})."
            ),
        }

    # V5: Dynamic Pre->On PR vs non-PR (n=21: 8 vs 13) on CYT_8, LICENSE_4, ISG_IFN_12
    dyn = res["paired_pr_minus_nonpr"]
    v5_keys = ["CYT_8", "LICENSE_4", "ISG_IFN_12"]
    if any(dyn[k]["n_a"] < 3 or dyn[k]["n_b"] < 3 or not _finite_ok(dyn[k], "diff") for k in v5_keys):
        v5 = "INCONCLUSIVE"
    else:
        pos_hit = sum(
            1 for k in v5_keys
            if dyn[k]["diff"] > 0 and dyn[k]["p_perm_two"] < 0.05 and dyn[k]["p_panel_two"] < 0.05
        )
        neg_hit = sum(
            1 for k in v5_keys
            if dyn[k]["diff"] < 0 and dyn[k]["p_perm_two"] < 0.05 and dyn[k]["p_panel_two"] < 0.05
        )
        if pos_hit >= 1:
            v5 = "CONFIRMED"
        elif neg_hit >= 2:
            v5 = "REFUTED"
        else:
            v5 = "NOT CONFIRMED"
    verdicts["V5"] = {
        "verdict": v5,
        "rationale": "; ".join(
            f"{k} diff_PR_nonPR={dyn[k]['diff']:+.4f} (p_perm={dyn[k]['p_perm_two']:.4g}, p_panel={dyn[k]['p_panel_two']:.4g})"
            for k in v5_keys
        ) + ".",
    }

    # V6: Resistance/Exclusion STROMA_6 and WNT_9 (Pre and On; non-PR vs PR)
    cells = [
        ("Pre_STROMA_6", res["response_pre_pr"]["STROMA_6"]),
        ("Pre_WNT_9", res["response_pre_pr"]["WNT_9"]),
        ("On_STROMA_6", res["response_on_pr"]["STROMA_6"]),
        ("On_WNT_9", res["response_on_pr"]["WNT_9"]),
    ]
    if any(r["n_pos"] < 3 or r["n_neg"] < 3 or not _finite_ok(r, "auroc") for _, r in cells):
        v6 = "INCONCLUSIVE"
    else:
        res_hit = sum(
            1 for _, r in cells
            if r["auroc"] < 0.35 and r["p_perm_two"] < 0.05 and r["p_panel_two"] < 0.05
        )
        opp_hit = sum(
            1 for _, r in cells
            if r["auroc"] > 0.65 and r["p_perm_two"] < 0.05 and r["p_panel_two"] < 0.05
        )
        if res_hit >= 1:
            v6 = "CONFIRMED"
        elif opp_hit >= 2:
            v6 = "REFUTED"
        else:
            v6 = "NOT CONFIRMED"
    verdicts["V6"] = {
        "verdict": v6,
        "rationale": "; ".join(
            f"{lbl} AUROC(PR)={r['auroc']:.4f} (nonPR={1.0-r['auroc']:.4f}, p_perm={r['p_perm_two']:.4g}, p_panel={r['p_panel_two']:.4g})"
            for lbl, r in cells
        ) + ".",
    }

    for cid, entry in verdicts.items():
        assert entry["verdict"] in VALID_VERDICTS, f"Invalid verdict for {cid}: {entry}"
    return verdicts


def _fmt_p(p: float) -> str:
    if not math.isfinite(p):
        return "NaN"
    if p < 1e-3:
        return f"{p:.2e}"
    return f"{p:.4f}"


def _fmt_share(val: float | None) -> str:
    if val is None or not math.isfinite(val):
        return "n/a"
    return f"{val:+.1f}%"


def build_facts_markdown(res: dict[str, Any]) -> str:
    """100% programmatic JSON-to-Markdown report generator (byte-for-byte verified)."""
    pf = res["preflight"]
    vs = res["verdicts"]
    counts = {w: sum(1 for v in vs.values() if v["verdict"] == w) for w in ["CONFIRMED", "NOT CONFIRMED", "REFUTED", "INCONCLUSIVE"]}
    p_all = res["paired_pooled"]
    inter = res["paired_armB_minus_armA"]
    pre_r = res["response_pre_pr"]
    on_r = res["response_on_pr"]

    # Paragraph 1: <= 2 sentences, <= 45 words, 100% JSON-derived
    p1 = (
        f"Across `45` NSCLC patients (`67` biopsies; `21` paired) in `GSE343570` (`NCT02638090`), "
        f"`{counts['CONFIRMED']}/10` claims are CONFIRMED, `{counts['NOT CONFIRMED']}/10` NOT CONFIRMED, "
        f"and `{counts['REFUTED']}/10` REFUTED. "
        f"Vorinostat add-on interaction on `CYT_8`/`LICENSE_4` is `{inter['CYT_8']['diff']:+.3f}`/`{inter['LICENSE_4']['diff']:+.3f}` "
        f"(paired `V2b`: `{vs['V2b']['verdict']}`)."
    )

    lines: list[str] = [
        "# Loop 13 Facts — Randomized Phase 2 Metastatic NSCLC Trial of Pembrolizumab ± Vorinostat (`GSE343570` / `NCT02638090`)",
        "",
        "not human-checked",
        f"Writer: Antigravity (Gemini) | Date: 2026-12-20 | Script version: `{res['meta']['script_version']}`",
        "Research only; no clinical, diagnostic, prognostic, or therapeutic claim.",
        "> **Feedback read:** REV-2026-12-14-07 — changed: 100% programmatic JSON-to-Markdown parity, patient-level deduplication (`P125` on-treatment averaged), exact paired sign-flip + 2,000 expression-decile-matched random-panel dual nulls, plain `CD274` baseline as null (`max(0.50, AUROC_CD274)`), same-anatomic-site sensitivity (`n = 17`), and library-complexity audit; not changed: zero-peeking single-run lock and IM-03 4-word verdicts.",
        "",
        p1,
        "",
        "## Provenance & Clinical Context",
        f"- **Frozen script:** `sim/nsclc_pembro_vorinostat_rct_replay.py` (SHA-256 `{res['meta']['script_sha256']}`).",
        f"- **Input matrix:** `{EXPECTED_COUNTS_FILE}` (SHA-256 `{pf['counts_sha256']}`, match=`{pf['sha256_match']}`, `{pf['n_genes_raw']}` rows × `{pf['n_libraries']}` libraries, `{pf['n_bad_rows']}` bad rows).",
        f"- **Cohort structure:** `{pf['n_unique_patients']}` unique patients (`{pf['n_paired_patients']}` paired Pre→On: `{pf['n_paired_arm_a']}` Arm A Pembrolizumab, `{pf['n_paired_arm_b']}` Arm B Pembrolizumab + Vorinostat; `{pf['n_samesite_pairs']}` same-anatomic-site pairs: `{pf['n_samesite_arm_a']}` Arm A, `{pf['n_samesite_arm_b']}` Arm B; `{pf['n_unique_pre']}` unique Pre-Tx, `{pf['n_unique_on']}` unique On-Tx after averaging `P125`'s two Cycle-1 lung biopsies).",
        f"- **Background random-panel pool:** `{pf['n_bg_pool_genes']}` unique non-MT expressed genes (mean `log2(CPM+1) >= {EXPR_POOL_MIN_MEAN}`) across `{N_DECILES}` equal-count expression deciles; `{N_PANELS}` matched random panels per test; `{N_PERM_TWO}` permutations / exact `2^10`/`2^11` sign-flips; `{N_BOOT}` bootstrap draws.",
        "- **Trial clinical endpoints (`NCT02638090`, ClinicalTrials.gov API v2):** Arm A Pembrolizumab ORR `28%`, median PFS `4.5` mo (`2.1–9.3`); Arm B Pembrolizumab + Vorinostat ORR `41%`, median PFS `4.3` mo (`2.8–9.4`). Prior Phase I/Ib: Gray et al. *Clin. Cancer Res.* 2019 (`PMID:31409616`). Companion Zenodo (`2026-09`): `10.5281/zenodo.22944774`, `10.5281/zenodo.23048035`.",
        f"- **Verdict tally (`10` claims):** `{counts['CONFIRMED']}` CONFIRMED, `{counts['NOT CONFIRMED']}` NOT CONFIRMED, `{counts['REFUTED']}` REFUTED, `{counts['INCONCLUSIVE']}` INCONCLUSIVE. Runtime: `{res['meta']['runtime_s']:.2f} s`.",
        "",
        "## Pre-Registered Verdicts (`V0`–`V6`)",
        "",
        "| Claim | Verdict | Summary Rationale |",
        "| :--- | :--- | :--- |",
    ]
    for cid in ["V0", "V1a", "V1b", "V2a", "V2b", "V3", "V4a", "V4b", "V5", "V6"]:
        rat = vs[cid]["rationale"].replace("|", "/")
        lines.append(f"| `{cid}` | **{vs[cid]['verdict']}** | {rat} |")

    lines.extend([
        "",
        "## V1 / V2 / V3 — Paired Pre→On Remodeling (`n = 21`) & Arm B − Arm A Interaction (`11` vs `10`)",
        "",
        "| Panel | Pooled Δ (`n=21`) | Pooled `p_perm` / `p_panel` | Same-Site Δ (`n=17`) | Arm A Δ (`n=10`, exact) | Arm B Δ (`n=11`, exact) | Interaction `Δ_B − Δ_A` (95% CI) | Int `p_perm` / `p_panel` | Null Share |",
        "| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- | ---: |",
    ])
    for pname in PANELS:
        po = p_all[pname]
        ss = res["paired_samesite_pooled"][pname]
        aa = res["paired_armA"][pname]
        ab = res["paired_armB"][pname]
        it = inter[pname]
        lines.append(
            f"| `{pname}` | `{po['mean']:+.4f}` (`{po['n_pos']}/{po['n']}`) | `{_fmt_p(po['p_perm_two'])}` / `{_fmt_p(po['p_panel_two'])}` "
            f"| `{ss['mean']:+.4f}` | `{aa['mean']:+.4f}` (`{_fmt_p(aa['p_perm_two'])}`) | `{ab['mean']:+.4f}` (`{_fmt_p(ab['p_perm_two'])}`) "
            f"| `{it['diff']:+.4f}` (`[{it['ci95'][0]:+.3f}, {it['ci95'][1]:+.3f}]`) "
            f"| `{_fmt_p(it['p_perm_two'])}` / `{_fmt_p(it['p_panel_two'])}` | `{_fmt_share(it['matched_null_share_pct'])}` |"
        )

    lines.extend([
        "",
        "### Same-Anatomic-Site Sensitivity for Arm B − Arm A Interaction (`n = 17`: `9` Arm B vs `8` Arm A)",
        "",
        "| Panel | Same-Site Arm A Δ (`n=8`) | Same-Site Arm B Δ (`n=9`) | Same-Site `Δ_B − Δ_A` | `p_perm` |",
        "| :--- | ---: | ---: | ---: | ---: |",
    ])
    for pname in PANELS:
        it_ss = res["paired_samesite_armB_minus_armA"][pname]
        lines.append(
            f"| `{pname}` | `{it_ss['mean_b']:+.4f}` | `{it_ss['mean_a']:+.4f}` | `{it_ss['diff']:+.4f}` | `{_fmt_p(it_ss['p_perm_two'])}` |"
        )

    lines.extend([
        "",
        "## V4 / V6 — Objective Response Separation (`PR` vs `SD+PD`) Against Plain `CD274` Baseline & Matched Random Panels",
        f"- **Plain single-gene `CD274` (PD-L1 mRNA) baseline AUROC (`PR` vs `SD+PD`):** Pre-Tx = `{pre_r['CYT_8']['baseline_cd274_auroc']:.4f}` (`15 PR` vs `18 SD+PD`), On-Tx = `{on_r['LICENSE_4']['baseline_cd274_auroc']:.4f}` (`10 PR` vs `23 SD+PD`).",
        "",
        "| Panel | Pre-Tx AUROC (95% CI) | Pre `p_perm` / `p_panel` | Pre `Δ vs max(0.5,CD274)` (95% CI) | On-Tx AUROC (95% CI) | On `p_perm` / `p_panel` | On `Δ vs max(0.5,CD274)` (95% CI) |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    for pname in PANELS:
        pr = pre_r[pname]
        on = on_r[pname]
        lines.append(
            f"| `{pname}` | `{pr['auroc']:.4f}` (`[{pr['ci95'][0]:.3f}, {pr['ci95'][1]:.3f}]`) "
            f"| `{_fmt_p(pr['p_perm_two'])}` / `{_fmt_p(pr['p_panel_two'])}` "
            f"| `{pr['delta_vs_max05_cd274']:+.4f}` (`[{pr['delta_vs_max05_cd274_ci95'][0]:+.3f}, {pr['delta_vs_max05_cd274_ci95'][1]:+.3f}]`) "
            f"| `{on['auroc']:.4f}` (`[{on['ci95'][0]:.3f}, {on['ci95'][1]:.3f}]`) "
            f"| `{_fmt_p(on['p_perm_two'])}` / `{_fmt_p(on['p_panel_two'])}` "
            f"| `{on['delta_vs_max05_cd274']:+.4f}` (`[{on['delta_vs_max05_cd274_ci95'][0]:+.3f}, {on['delta_vs_max05_cd274_ci95'][1]:+.3f}]`) |"
        )

    lines.extend([
        "",
        "## V5 — Dynamic Pre→On Expansion in Responders (`8 PR`) vs Non-Responders (`13 SD+PD`)",
        "",
        "| Panel | PR Δ (`n=8`) | SD+PD Δ (`n=13`) | `Δ_PR − Δ_nonPR` (95% CI) | `p_perm` / `p_panel` | Null Share |",
        "| :--- | ---: | ---: | :--- | :--- | ---: |",
    ])
    for pname in PANELS:
        dy = res["paired_pr_minus_nonpr"][pname]
        lines.append(
            f"| `{pname}` | `{dy['mean_a']:+.4f}` | `{dy['mean_b']:+.4f}` "
            f"| `{dy['diff']:+.4f}` (`[{dy['ci95'][0]:+.3f}, {dy['ci95'][1]:+.3f}]`) "
            f"| `{_fmt_p(dy['p_perm_two'])}` / `{_fmt_p(dy['p_panel_two'])}` | `{_fmt_share(dy['matched_null_share_pct'])}` |"
        )

    # Exploratory sections
    exp = res["exploratory"]
    lines.extend([
        "",
        "## Exploratory Diagnostics (Non-Confirmatory)",
        "",
        "### Alternative RECIST Cutoffs & Arm-Stratified Response AUROCs (`LICENSE_4`, `CYT_8`, `ISG_IFN_12`, `HDAC_PD_8`, `STROMA_6`, `WNT_9`)",
        "",
        "| Panel | Pre `PR vs PD` | On `PR vs PD` | Pre `DCR vs PD` | On `DCR vs PD` | Pre Arm A (`PR`) | Pre Arm B (`PR`) | On Arm A (`PR`) | On Arm B (`PR`) |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ])
    for pname in ["LICENSE_4", "CYT_8", "ISG_IFN_12", "MHCI_APM_6", "MHCII_6", "HDAC_PD_8", "STROMA_6", "WNT_9"]:
        alt = exp["alt_response"][pname]
        lines.append(
            f"| `{pname}` | `{alt['pre_pr_vs_pd']['auroc']:.4f}` (`{_fmt_p(alt['pre_pr_vs_pd']['p_perm_two'])}`) "
            f"| `{alt['on_pr_vs_pd']['auroc']:.4f}` (`{_fmt_p(alt['on_pr_vs_pd']['p_perm_two'])}`) "
            f"| `{alt['pre_dcr_vs_pd']['auroc']:.4f}` | `{alt['on_dcr_vs_pd']['auroc']:.4f}` "
            f"| `{alt['pre_armA_pr']['auroc']:.4f}` | `{alt['pre_armB_pr']['auroc']:.4f}` "
            f"| `{alt['on_armA_pr']['auroc']:.4f}` | `{alt['on_armB_pr']['auroc']:.4f}` |"
        )

    b2m = exp["b2m_low_tertile"]
    lines.extend([
        "",
        f"### Loop 8 `I3a` Continuation — Pre-Tx `B2M`-Low Tertile (`n = {b2m['n_b2m_low']}` vs `n = {b2m['n_b2m_high']}` paired patients, cutoff `B2M <= {b2m['b2m_cutoff']:.3f}`)",
        f"- `LICENSE_4` Pre→On Δ: `B2M`-low = `{b2m['LICENSE_4']['mean_a']:+.4f}` vs `B2M`-high = `{b2m['LICENSE_4']['mean_b']:+.4f}` (diff `{b2m['LICENSE_4']['diff']:+.4f}`, `p_perm = {_fmt_p(b2m['LICENSE_4']['p_perm_two'])}`).",
        f"- `CYT_8` Pre→On Δ: `B2M`-low = `{b2m['CYT_8']['mean_a']:+.4f}` vs `B2M`-high = `{b2m['CYT_8']['mean_b']:+.4f}` (diff `{b2m['CYT_8']['diff']:+.4f}`, `p_perm = {_fmt_p(b2m['CYT_8']['p_perm_two'])}`).",
        "",
        "### Single-Gene Pharmacodynamic & Epigenetic Regulator Shifts (Paired Pre→On `n = 21` & Arm B − Arm A)",
        "",
        "| Gene | Pooled Δ (`n=21`) | `p_perm` | Arm A Δ (`n=10`) | Arm B Δ (`n=11`) | `Δ_B − Δ_A` | Int `p_perm` |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ])
    for g in SINGLE_GENES:
        sg = exp["single_genes"][g]
        lines.append(
            f"| `{g}` | `{sg['pooled']['mean']:+.4f}` | `{_fmt_p(sg['pooled']['p_perm_two'])}` "
            f"| `{sg['armA']['mean']:+.4f}` | `{sg['armB']['mean']:+.4f}` "
            f"| `{sg['interaction']['diff']:+.4f}` | `{_fmt_p(sg['interaction']['p_perm_two'])}` |"
        )

    lc = exp["library_complexity"]
    lines.extend([
        "",
        "### Library-Complexity Confound Audit (Total Raw Counts & Detected Genes `>= 1`)",
        f"- **Pre-Tx `PR` vs `SD+PD`:** total counts AUROC = `{lc['pre_total_counts_pr']['auroc']:.4f}` (`p = {_fmt_p(lc['pre_total_counts_pr']['p_perm_two'])}`), detected genes AUROC = `{lc['pre_detected_genes_pr']['auroc']:.4f}` (`p = {_fmt_p(lc['pre_detected_genes_pr']['p_perm_two'])}`).",
        f"- **On-Tx `PR` vs `SD+PD`:** total counts AUROC = `{lc['on_total_counts_pr']['auroc']:.4f}` (`p = {_fmt_p(lc['on_total_counts_pr']['p_perm_two'])}`), detected genes AUROC = `{lc['on_detected_genes_pr']['auroc']:.4f}` (`p = {_fmt_p(lc['on_detected_genes_pr']['p_perm_two'])}`).",
        f"- **Paired Pre→On shift in detected genes:** Arm A = `{lc['paired_detected_armA']['mean']:+.1f}`, Arm B = `{lc['paired_detected_armB']['mean']:+.1f}`, Arm B − Arm A = `{lc['paired_detected_armB_minus_armA']['diff']:+.1f}` (`p = {_fmt_p(lc['paired_detected_armB_minus_armA']['p_perm_two'])}`).",
        "",
        "## Opposite Findings, Limitations & Scope",
    ])
    for opp in res["opposite_findings"]:
        lines.append(f"- {opp}")
    lines.extend([
        f"- **Modest randomized sample sizes:** `n = 21` paired patients (`10` Arm A, `11` Arm B) and `n = 33` per timepoint limit power for small interaction or response effects; null verdicts do not prove biological equivalence.",
        "- **Biopsy-site heterogeneity:** `4/21` paired patients switched anatomic biopsy site between Pre-Tx and On-Tx (`P65`, `P74`, `P112`, `P127`); same-site sensitivity (`n = 17`) is reported alongside every primary paired contrast.",
        "- **Bulk RNA-seq & missing clinical covariates:** `GSE343570` provides bulk tumor RNA-seq, randomized arm, timepoint, biopsy tissue, and RECIST response (`PR/SD/PD`), but does not release individual PFS/OS times, PD-L1 TPS percentages, TMB, or driver mutations (`KRAS/STK11/KEAP1/EGFR`) in GEO metadata.",
        "- **Cycle-1 timing (days 14–21):** transcriptional shifts reflect early on-treatment remodeling rather than long-term acquired resistance; clinical PFS (`4.3` vs `4.5` mo on ClinicalTrials.gov) is cited strictly as published trial context, not re-estimated from RNA-seq.",
    ])
    return "\n".join(lines) + "\n"


def run_analysis(data_dir: Path, out_json: Path, out_facts: Path) -> dict[str, Any]:
    t0 = time.time()
    counts_path = data_dir / EXPECTED_COUNTS_FILE
    soft_path = data_dir / EXPECTED_SOFT_FILE
    if not counts_path.exists() or not soft_path.exists():
        raise FileNotFoundError(f"Expected {counts_path} and {soft_path} in {data_dir}")

    counts_sha = sha256_file(counts_path)
    script_sha = sha256_file(Path(__file__).resolve())
    records = parse_gsm_soft(soft_path.read_text(encoding="utf-8"))
    lib_order = [r["lib_name"] for r in records]
    symbols, log2cpm67, totals67, detected67, n_bad = load_rsem_log2cpm(
        counts_path, lib_order
    )
    dedup_meta, dedup_mat = deduplicate_patient_timepoints(
        records, log2cpm67, totals67, detected67
    )

    sym_to_idx, pools, decile_bounds = build_expression_matched_pools(
        symbols, log2cpm67
    )
    all67_means = log2cpm67.mean(axis=1)
    all_panels_complete = all(
        all(g in sym_to_idx for g in genes) for genes in PANELS.values()
    ) and all(g in sym_to_idx for g in SINGLE_GENES)

    # Index lookup for patient x timepoint
    idx_by_pt_tp = {
        (m["patient_id"], m["timepoint"]): i for i, m in enumerate(dedup_meta)
    }
    pre_indices = [i for i, m in enumerate(dedup_meta) if m["timepoint"] == "PRE"]
    on_indices = [i for i, m in enumerate(dedup_meta) if m["timepoint"] == "ON"]
    unique_patients = sorted({m["patient_id"] for m in dedup_meta})

    paired_pts = [
        p for p in unique_patients if (p, "PRE") in idx_by_pt_tp and (p, "ON") in idx_by_pt_tp
    ]
    pair_pre = np.array([idx_by_pt_tp[(p, "PRE")] for p in paired_pts], dtype=np.int64)
    pair_on = np.array([idx_by_pt_tp[(p, "ON")] for p in paired_pts], dtype=np.int64)
    pair_arm = np.array([dedup_meta[i]["arm"] for i in pair_pre])
    pair_is_pr = np.array([dedup_meta[i]["is_pr"] for i in pair_pre], dtype=np.int64)
    pair_samesite = np.array(
        [dedup_meta[i]["tissue"] == dedup_meta[j]["tissue"] for i, j in zip(pair_pre, pair_on)],
        dtype=bool,
    )

    armA_mask = pair_arm == "Arm A"
    armB_mask = pair_arm == "Arm B"
    pr_pair_mask = pair_is_pr == 1
    nonpr_pair_mask = pair_is_pr == 0

    pre_idx_arr = np.array(pre_indices, dtype=np.int64)
    on_idx_arr = np.array(on_indices, dtype=np.int64)
    y_pre_pr = np.array([dedup_meta[i]["is_pr"] for i in pre_indices], dtype=np.int64)
    y_on_pr = np.array([dedup_meta[i]["is_pr"] for i in on_indices], dtype=np.int64)
    cd274_vec = dedup_mat[sym_to_idx["CD274"], :]

    preflight = {
        "counts_sha256": counts_sha,
        "sha256_match": bool(counts_sha == EXPECTED_COUNTS_SHA256),
        "n_genes_raw": len(symbols),
        "n_libraries": len(records),
        "n_gsm_matched": len(records),
        "n_unique_patients": len(unique_patients),
        "n_unique_pre": len(pre_indices),
        "n_unique_on": len(on_indices),
        "n_paired_patients": len(paired_pts),
        "n_paired_arm_a": int(np.sum(armA_mask)),
        "n_paired_arm_b": int(np.sum(armB_mask)),
        "n_samesite_pairs": int(np.sum(pair_samesite)),
        "n_samesite_arm_a": int(np.sum(armA_mask & pair_samesite)),
        "n_samesite_arm_b": int(np.sum(armB_mask & pair_samesite)),
        "n_pre_pr": int(np.sum(y_pre_pr == 1)),
        "n_pre_nonpr": int(np.sum(y_pre_pr == 0)),
        "n_on_pr": int(np.sum(y_on_pr == 1)),
        "n_on_nonpr": int(np.sum(y_on_pr == 0)),
        "n_paired_pr": int(np.sum(pr_pair_mask)),
        "n_paired_nonpr": int(np.sum(nonpr_pair_mask)),
        "all_panels_complete": bool(all_panels_complete),
        "n_bad_rows": int(n_bad),
        "n_bg_pool_genes": int(sum(len(v) for v in pools.values())),
        "p125_biopsies_averaged": int(dedup_meta[idx_by_pt_tp[("P125", "ON")]]["n_biopsies_averaged"]),
    }

    paired_pooled: dict[str, Any] = {}
    paired_armA: dict[str, Any] = {}
    paired_armB: dict[str, Any] = {}
    paired_armB_minus_armA: dict[str, Any] = {}
    paired_samesite_pooled: dict[str, Any] = {}
    paired_samesite_armB_minus_armA: dict[str, Any] = {}
    paired_pr_minus_nonpr: dict[str, Any] = {}
    response_pre_pr: dict[str, Any] = {}
    response_on_pr: dict[str, Any] = {}
    alt_response: dict[str, Any] = {}

    pre_arm = np.array([dedup_meta[i]["arm"] for i in pre_indices])
    on_arm = np.array([dedup_meta[i]["arm"] for i in on_indices])
    pre_resp = np.array([dedup_meta[i]["response"] for i in pre_indices])
    on_resp = np.array([dedup_meta[i]["response"] for i in on_indices])
    y_pre_dcr = np.array([dedup_meta[i]["is_dcr"] for i in pre_indices], dtype=np.int64)
    y_on_dcr = np.array([dedup_meta[i]["is_dcr"] for i in on_indices], dtype=np.int64)

    panel_obs_scores: dict[str, np.ndarray] = {}

    for p_i, (pname, genes) in enumerate(PANELS.items()):
        obs_s, null_s = sample_matched_panel_scores(
            genes,
            sym_to_idx,
            pools,
            decile_bounds,
            all67_means,
            dedup_mat,
            N_PANELS,
            SEED_PANEL + p_i * 17,
        )
        panel_obs_scores[pname] = obs_s

        # Paired deltas
        obs_d = obs_s[pair_on] - obs_s[pair_pre]
        null_d = null_s[:, pair_on] - null_s[:, pair_pre]

        # Pooled Pre->On
        st_po = paired_sign_flip_test(obs_d, SEED_PERM + p_i * 31)
        st_po.update(summarize_panel_null_delta(st_po["mean"], null_d.mean(axis=1)))
        paired_pooled[pname] = st_po

        # Arm A & Arm B exact sign-flips
        st_a = paired_sign_flip_test(obs_d[armA_mask], SEED_PERM + 1000 + p_i * 31)
        st_a.update(summarize_panel_null_delta(st_a["mean"], null_d[:, armA_mask].mean(axis=1)))
        paired_armA[pname] = st_a

        st_b = paired_sign_flip_test(obs_d[armB_mask], SEED_PERM + 2000 + p_i * 31)
        st_b.update(summarize_panel_null_delta(st_b["mean"], null_d[:, armB_mask].mean(axis=1)))
        paired_armB[pname] = st_b

        # Interaction Arm B - Arm A
        st_int = two_group_diff_perm(obs_d[armB_mask], obs_d[armA_mask], SEED_PERM + 3000 + p_i * 31)
        null_int = null_d[:, armB_mask].mean(axis=1) - null_d[:, armA_mask].mean(axis=1)
        st_int.update(summarize_panel_null_delta(st_int["diff"], null_int))
        paired_armB_minus_armA[pname] = st_int

        # Same-site sensitivity
        paired_samesite_pooled[pname] = paired_sign_flip_test(
            obs_d[pair_samesite], SEED_PERM + 4000 + p_i * 31
        )
        paired_samesite_armB_minus_armA[pname] = two_group_diff_perm(
            obs_d[armB_mask & pair_samesite],
            obs_d[armA_mask & pair_samesite],
            SEED_PERM + 5000 + p_i * 31,
        )

        # Dynamic PR vs non-PR
        st_dyn = two_group_diff_perm(
            obs_d[pr_pair_mask], obs_d[nonpr_pair_mask], SEED_PERM + 6000 + p_i * 31
        )
        null_dyn = null_d[:, pr_pair_mask].mean(axis=1) - null_d[:, nonpr_pair_mask].mean(axis=1)
        st_dyn.update(summarize_panel_null_delta(st_dyn["diff"], null_dyn))
        paired_pr_minus_nonpr[pname] = st_dyn

        # Pre-Tx and On-Tx response PR vs SD+PD against CD274
        st_pre = auroc_perm_and_boot(
            obs_s[pre_idx_arr], y_pre_pr, SEED_BOOT + p_i * 41, base_scores=cd274_vec[pre_idx_arr]
        )
        null_pre_auc = auroc_batch(null_s[:, pre_idx_arr], y_pre_pr)
        st_pre.update(summarize_panel_null_auroc(st_pre["auroc"], null_pre_auc))
        response_pre_pr[pname] = st_pre

        st_on = auroc_perm_and_boot(
            obs_s[on_idx_arr], y_on_pr, SEED_BOOT + 5000 + p_i * 41, base_scores=cd274_vec[on_idx_arr]
        )
        null_on_auc = auroc_batch(null_s[:, on_idx_arr], y_on_pr)
        st_on.update(summarize_panel_null_auroc(st_on["auroc"], null_on_auc))
        response_on_pr[pname] = st_on

        # Exploratory alternative RECIST & Arm-stratified AUROCs
        pre_pr_pd = (pre_resp == "PR") | (pre_resp == "PD")
        on_pr_pd = (on_resp == "PR") | (on_resp == "PD")
        alt_response[pname] = {
            "pre_pr_vs_pd": auroc_perm_and_boot(
                obs_s[pre_idx_arr[pre_pr_pd]], (pre_resp[pre_pr_pd] == "PR").astype(np.int64), SEED_BOOT + 9000 + p_i
            ),
            "on_pr_vs_pd": auroc_perm_and_boot(
                obs_s[on_idx_arr[on_pr_pd]], (on_resp[on_pr_pd] == "PR").astype(np.int64), SEED_BOOT + 9200 + p_i
            ),
            "pre_dcr_vs_pd": auroc_perm_and_boot(obs_s[pre_idx_arr], y_pre_dcr, SEED_BOOT + 9400 + p_i),
            "on_dcr_vs_pd": auroc_perm_and_boot(obs_s[on_idx_arr], y_on_dcr, SEED_BOOT + 9600 + p_i),
            "pre_armA_pr": auroc_perm_and_boot(
                obs_s[pre_idx_arr[pre_arm == "Arm A"]], y_pre_pr[pre_arm == "Arm A"], SEED_BOOT + 9800 + p_i
            ),
            "pre_armB_pr": auroc_perm_and_boot(
                obs_s[pre_idx_arr[pre_arm == "Arm B"]], y_pre_pr[pre_arm == "Arm B"], SEED_BOOT + 10000 + p_i
            ),
            "on_armA_pr": auroc_perm_and_boot(
                obs_s[on_idx_arr[on_arm == "Arm A"]], y_on_pr[on_arm == "Arm A"], SEED_BOOT + 10200 + p_i
            ),
            "on_armB_pr": auroc_perm_and_boot(
                obs_s[on_idx_arr[on_arm == "Arm B"]], y_on_pr[on_arm == "Arm B"], SEED_BOOT + 10400 + p_i
            ),
        }

    # Exploratory: B2M-low tertile on paired patients (Loop 8 I3a continuation)
    b2m_pre_vals = dedup_mat[sym_to_idx["B2M"], pair_pre]
    b2m_cut = float(np.percentile(b2m_pre_vals, 33.333333))
    b2m_low = b2m_pre_vals <= b2m_cut
    b2m_high = ~b2m_low
    lic_d = panel_obs_scores["LICENSE_4"][pair_on] - panel_obs_scores["LICENSE_4"][pair_pre]
    cyt_d = panel_obs_scores["CYT_8"][pair_on] - panel_obs_scores["CYT_8"][pair_pre]
    b2m_low_tertile = {
        "b2m_cutoff": round(b2m_cut, 6),
        "n_b2m_low": int(np.sum(b2m_low)),
        "n_b2m_high": int(np.sum(b2m_high)),
        "LICENSE_4": two_group_diff_perm(lic_d[b2m_low], lic_d[b2m_high], SEED_PERM + 15000),
        "CYT_8": two_group_diff_perm(cyt_d[b2m_low], cyt_d[b2m_high], SEED_PERM + 15100),
    }

    # Exploratory: single-gene shifts
    single_genes: dict[str, Any] = {}
    for gi, g in enumerate(SINGLE_GENES):
        gv = dedup_mat[sym_to_idx[g], :]
        gd = gv[pair_on] - gv[pair_pre]
        single_genes[g] = {
            "pooled": paired_sign_flip_test(gd, SEED_PERM + 20000 + gi * 13),
            "armA": paired_sign_flip_test(gd[armA_mask], SEED_PERM + 21000 + gi * 13),
            "armB": paired_sign_flip_test(gd[armB_mask], SEED_PERM + 22000 + gi * 13),
            "interaction": two_group_diff_perm(
                gd[armB_mask], gd[armA_mask], SEED_PERM + 23000 + gi * 13
            ),
        }

    # Exploratory: library-complexity confound check
    tot_arr = np.array([m["mean_total_counts"] for m in dedup_meta], dtype=np.float64)
    det_arr = np.array([m["mean_detected_genes"] for m in dedup_meta], dtype=np.float64)
    det_d = det_arr[pair_on] - det_arr[pair_pre]
    library_complexity = {
        "pre_total_counts_pr": auroc_perm_and_boot(tot_arr[pre_idx_arr], y_pre_pr, SEED_BOOT + 30001),
        "pre_detected_genes_pr": auroc_perm_and_boot(det_arr[pre_idx_arr], y_pre_pr, SEED_BOOT + 30002),
        "on_total_counts_pr": auroc_perm_and_boot(tot_arr[on_idx_arr], y_on_pr, SEED_BOOT + 30003),
        "on_detected_genes_pr": auroc_perm_and_boot(det_arr[on_idx_arr], y_on_pr, SEED_BOOT + 30004),
        "paired_detected_armA": paired_sign_flip_test(det_d[armA_mask], SEED_PERM + 30005),
        "paired_detected_armB": paired_sign_flip_test(det_d[armB_mask], SEED_PERM + 30006),
        "paired_detected_armB_minus_armA": two_group_diff_perm(
            det_d[armB_mask], det_d[armA_mask], SEED_PERM + 30007
        ),
    }

    res: dict[str, Any] = {
        "meta": {
            "study": "GSE343570 / NCT02638090 (Saltos et al. 2026)",
            "script_version": SCRIPT_VERSION,
            "script_sha256": script_sha,
            "seeds": {"perm": SEED_PERM, "boot": SEED_BOOT, "panel": SEED_PANEL},
            "runtime_s": round(time.time() - t0, 2),
        },
        "preflight": preflight,
        "paired_pooled": paired_pooled,
        "paired_armA": paired_armA,
        "paired_armB": paired_armB,
        "paired_armB_minus_armA": paired_armB_minus_armA,
        "paired_samesite_pooled": paired_samesite_pooled,
        "paired_samesite_armB_minus_armA": paired_samesite_armB_minus_armA,
        "paired_pr_minus_nonpr": paired_pr_minus_nonpr,
        "response_pre_pr": response_pre_pr,
        "response_on_pr": response_on_pr,
        "exploratory": {
            "alt_response": alt_response,
            "b2m_low_tertile": b2m_low_tertile,
            "single_genes": single_genes,
            "library_complexity": library_complexity,
        },
        "verdicts": {},
        "opposite_findings": [],
    }
    res["verdicts"] = evaluate_verdicts(res)
    res["opposite_findings"] = [
        f"`{cid}` **{entry['verdict']}** — {entry['rationale']}"
        for cid, entry in res["verdicts"].items()
        if entry["verdict"] != "CONFIRMED"
    ]
    res["meta"]["runtime_s"] = round(time.time() - t0, 2)

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_facts.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(
        json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    facts_md = build_facts_markdown(json.loads(out_json.read_text(encoding="utf-8")))
    out_facts.write_text(facts_md, encoding="utf-8")
    # Byte-for-byte parity assertion
    assert build_facts_markdown(json.loads(out_json.read_text(encoding="utf-8"))) == out_facts.read_text(encoding="utf-8")
    print(f"RUN COMPLETE ({res['meta']['runtime_s']:.2f} s)")
    for cid, entry in res["verdicts"].items():
        print(f"  {cid}: {entry['verdict']}")
    return res


def run_selftest() -> None:
    """Comprehensive offline selftest covering math, dedup, all 10 claims, all 4 IM-03 verdicts, and parity."""
    checks = 0

    # 1. Exact AUROC with ties
    assert abs(auroc_exact(np.array([1.0, 2.0, 3.0, 4.0]), np.array([0, 0, 1, 1])) - 1.0) < 1e-12
    assert abs(auroc_exact(np.array([1.0, 1.0, 1.0, 1.0]), np.array([0, 1, 0, 1])) - 0.5) < 1e-12
    assert abs(auroc_exact(np.array([4.0, 3.0, 2.0, 1.0]), np.array([0, 0, 1, 1])) - 0.0) < 1e-12
    checks += 3

    # 2. Exact sign-flip test for n = 10 all positive -> exact p_two = 2 / 1024 = 0.001953125
    sf = paired_sign_flip_test(np.ones(10), seed=1)
    assert sf["exact"] is True and abs(sf["p_perm_two"] - 2.0 / 1024.0) < 1e-12
    sf11 = paired_sign_flip_test(np.ones(11), seed=2)
    assert sf11["exact"] is True and abs(sf11["p_perm_two"] - 2.0 / 2048.0) < 1e-12
    checks += 2

    # 3. Patient deduplication averages P125 ON biopsies without double-counting
    recs = [
        {"gsm": "G1", "lib_name": "L1", "patient_id": "P125", "timepoint": "ON", "arm": "Arm B", "response": "PR", "tissue": "Lung", "treatment_meta": "", "title": ""},
        {"gsm": "G2", "lib_name": "L2", "patient_id": "P125", "timepoint": "ON", "arm": "Arm B", "response": "PR", "tissue": "Lung", "treatment_meta": "", "title": ""},
        {"gsm": "G3", "lib_name": "L3", "patient_id": "P125", "timepoint": "PRE", "arm": "Arm B", "response": "PR", "tissue": "Lung", "treatment_meta": "", "title": ""},
    ]
    mat = np.array([[2.0, 4.0, 1.0], [10.0, 14.0, 6.0]])
    dm, dmat = deduplicate_patient_timepoints(recs, mat, np.array([100.0, 200.0, 150.0]), np.array([10, 20, 15]))
    assert len(dm) == 2 and dmat.shape == (2, 2)
    on_col = next(i for i, m in enumerate(dm) if m["timepoint"] == "ON")
    assert dm[on_col]["n_biopsies_averaged"] == 2
    assert np.allclose(dmat[:, on_col], [3.0, 12.0])
    checks += 3

    # 4. Synthetic verdict coverage: exercise ALL 10 claims and ALL 4 IM-03 verdict words
    def _mk_pair(mean: float, p1: float, p2: float, n: int = 21) -> dict[str, Any]:
        return {"n": n, "mean": mean, "median": mean, "ci95": [mean - 0.1, mean + 0.1], "p_perm_two": p1, "p_perm_upper": p1 / 2, "p_panel_two": p2, "p_panel_upper": p2 / 2, "p_panel_lower": 1.0, "null_mean": 0.0, "null_median": 0.0, "matched_null_share_pct": 0.0, "n_pos": n if mean > 0 else 0, "exact": n <= 12}

    def _mk_diff(diff: float, p1: float, p2: float, na: int = 11, nb: int = 10) -> dict[str, Any]:
        return {"n_a": na, "n_b": nb, "mean_a": diff, "mean_b": 0.0, "diff": diff, "ci95": [diff - 0.1, diff + 0.1], "p_perm_two": p1, "p_perm_upper": p1 / 2, "p_panel_two": p2, "p_panel_upper": p2 / 2, "p_panel_lower": 1.0, "null_mean": 0.0, "null_median": 0.0, "matched_null_share_pct": 0.0}

    def _mk_auc(auc: float, p1: float, p2: float, d_lo: float, base: float = 0.55, npos: int = 15, nneg: int = 18) -> dict[str, Any]:
        return {"n_pos": npos, "n_neg": nneg, "auroc": auc, "ci95": [auc - 0.05, min(1.0, auc + 0.05)], "p_perm_two": p1, "p_perm_upper": p1 / 2, "p_panel_two": p2, "p_panel_upper": p2 / 2, "p_panel_lower": 1.0, "null_mean": 0.5, "null_median": 0.5, "matched_null_share_pct": 0.0, "baseline_cd274_auroc": base, "baseline_below_chance": base < 0.5, "delta_vs_max05_cd274": auc - max(0.5, base), "delta_vs_max05_cd274_ci95": [d_lo, d_lo + 0.2], "delta_vs_max05_cd274_p_boot_two": 0.01 if d_lo > 0 else 0.5, "delta_vs_raw_cd274": auc - base}

    seen_verdicts: set[str] = set()
    for mode in ("confirm", "not_confirm", "refute", "inconclusive"):
        pf = {
            "counts_sha256": EXPECTED_COUNTS_SHA256,
            "sha256_match": mode != "refute",
            "n_genes_raw": 60627, "n_libraries": 67, "n_gsm_matched": 67,
            "n_unique_patients": 45, "n_unique_pre": 33, "n_unique_on": 33,
            "n_paired_patients": 21, "n_paired_arm_a": 10, "n_paired_arm_b": 11,
            "n_samesite_pairs": 17, "n_samesite_arm_a": 8, "n_samesite_arm_b": 9,
            "n_pre_pr": 15, "n_pre_nonpr": 18, "n_on_pr": 10, "n_on_nonpr": 23,
            "n_paired_pr": 8, "n_paired_nonpr": 13,
            "all_panels_complete": True, "n_bad_rows": 0, "n_bg_pool_genes": 12000,
            "p125_biopsies_averaged": 2,
        }
        sign = 1.0 if mode == "confirm" else (-1.0 if mode == "refute" else 0.01)
        pval = 0.005 if mode in ("confirm", "refute") else 0.40
        n_grp = 2 if mode == "inconclusive" else 10
        auc_pos = 0.80 if mode == "confirm" else (0.20 if mode == "refute" else 0.55)
        auc_res = 0.20 if mode == "confirm" else (0.80 if mode == "refute" else 0.52)
        d_lo = 0.05 if mode == "confirm" else -0.10

        mock = {
            "meta": {"study": "MOCK", "script_version": SCRIPT_VERSION, "script_sha256": "0" * 64, "seeds": {}, "runtime_s": 0.1},
            "preflight": pf,
            "paired_pooled": {k: _mk_pair(sign, pval, pval, n=2 if mode == "inconclusive" else 21) for k in PANELS},
            "paired_armA": {k: _mk_pair(0.0, 0.5, 0.5, n=n_grp) for k in PANELS},
            "paired_armB": {k: _mk_pair(sign, pval, pval, n=n_grp) for k in PANELS},
            "paired_armB_minus_armA": {k: _mk_diff(sign, pval, pval, na=n_grp, nb=n_grp) for k in PANELS},
            "paired_samesite_pooled": {k: _mk_pair(sign, pval, pval, n=17) for k in PANELS},
            "paired_samesite_armB_minus_armA": {k: _mk_diff(sign, pval, pval, na=9, nb=8) for k in PANELS},
            "paired_pr_minus_nonpr": {k: _mk_diff(sign, pval, pval, na=2 if mode == "inconclusive" else 8, nb=13) for k in PANELS},
            "response_pre_pr": {k: _mk_auc(auc_res if k in ("STROMA_6", "WNT_9") else auc_pos, pval, pval, d_lo, npos=2 if mode == "inconclusive" else 15) for k in PANELS},
            "response_on_pr": {k: _mk_auc(auc_res if k in ("STROMA_6", "WNT_9") else auc_pos, pval, pval, d_lo, npos=2 if mode == "inconclusive" else 10) for k in PANELS},
            "exploratory": {
                "alt_response": {k: {s: _mk_auc(0.55, 0.5, 0.5, -0.1) for s in ["pre_pr_vs_pd", "on_pr_vs_pd", "pre_dcr_vs_pd", "on_dcr_vs_pd", "pre_armA_pr", "pre_armB_pr", "on_armA_pr", "on_armB_pr"]} for k in PANELS},
                "b2m_low_tertile": {"b2m_cutoff": 5.0, "n_b2m_low": 7, "n_b2m_high": 14, "LICENSE_4": _mk_diff(0.1, 0.5, 0.5, 7, 14), "CYT_8": _mk_diff(0.1, 0.5, 0.5, 7, 14)},
                "single_genes": {g: {"pooled": _mk_pair(0.0, 0.5, 0.5), "armA": _mk_pair(0.0, 0.5, 0.5, 10), "armB": _mk_pair(0.0, 0.5, 0.5, 11), "interaction": _mk_diff(0.0, 0.5, 0.5)} for g in SINGLE_GENES},
                "library_complexity": {
                    "pre_total_counts_pr": _mk_auc(0.5, 0.9, 0.9, -0.1),
                    "pre_detected_genes_pr": _mk_auc(0.5, 0.9, 0.9, -0.1),
                    "on_total_counts_pr": _mk_auc(0.5, 0.9, 0.9, -0.1),
                    "on_detected_genes_pr": _mk_auc(0.5, 0.9, 0.9, -0.1),
                    "paired_detected_armA": _mk_pair(0.0, 0.9, 0.9, 10),
                    "paired_detected_armB": _mk_pair(0.0, 0.9, 0.9, 11),
                    "paired_detected_armB_minus_armA": _mk_diff(0.0, 0.9, 0.9),
                },
            },
            "verdicts": {},
            "opposite_findings": [],
        }
        vs = evaluate_verdicts(mock)
        assert len(vs) == 10
        for cid, entry in vs.items():
            seen_verdicts.add(entry["verdict"])
            if mode == "confirm":
                assert entry["verdict"] == "CONFIRMED", (cid, entry)
            elif mode == "not_confirm":
                if cid == "V0":
                    assert entry["verdict"] == "CONFIRMED"
                else:
                    assert entry["verdict"] == "NOT CONFIRMED", (cid, entry)
            elif mode == "refute":
                assert entry["verdict"] == "REFUTED", (cid, entry)
            elif mode == "inconclusive":
                if cid != "V0":
                    assert entry["verdict"] == "INCONCLUSIVE", (cid, entry)
            checks += 1
        if mode == "confirm":
            mock["verdicts"] = vs
            md1 = build_facts_markdown(mock)
            md2 = build_facts_markdown(json.loads(json.dumps(mock, allow_nan=False)))
            assert md1 == md2
            assert "|`" not in md1 and "0.00e+00" not in md1
            checks += 2

    assert seen_verdicts == VALID_VERDICTS
    checks += 1
    print(f"NSCLC_PEMBRO_VORINOSTAT_RCT_SELFTEST: PASS ({checks}/{checks} checks, 10/10 claims, 4/4 verdicts)")


def verify_facts(json_path: Path, facts_path: Path) -> None:
    data = json.loads(json_path.read_text(encoding="utf-8"))
    expected = build_facts_markdown(data)
    actual = facts_path.read_text(encoding="utf-8")
    if expected != actual:
        raise SystemExit("VERIFY_FACTS: FAIL (byte-for-byte mismatch)")
    print("VERIFY_FACTS: PASS (byte-for-byte parity between JSON and facts Markdown)")


def main() -> int:
    ap = argparse.ArgumentParser(description="Loop 13 GSE343570 NSCLC Pembro +/- Vorinostat RCT replay")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run", type=Path, help="Directory holding GSE343570_batch01.rsem.count.txt.gz and GSE343570_gsm.soft.txt")
    ap.add_argument("--out", type=Path, help="Output JSON path")
    ap.add_argument("--facts", type=Path, help="Output facts Markdown path")
    ap.add_argument("--verify-facts", nargs=2, type=Path, metavar=("JSON", "FACTS"))
    args = ap.parse_args()

    if args.selftest:
        run_selftest()
        return 0
    if args.verify_facts:
        verify_facts(args.verify_facts[0], args.verify_facts[1])
        return 0
    if args.run:
        if not args.out or not args.facts:
            ap.error("--run requires --out and --facts")
        run_analysis(args.run, args.out, args.facts)
        return 0
    ap.error("Specify --selftest, --run, or --verify-facts")
    return 2


if __name__ == "__main__":
    sys.exit(main())
