#!/usr/bin/env python3
"""Replay of Di Giulio et al., EMBO Rep 2026 (PMID:43143519, GSE316865):
ADRN/MES cell-state plasticity, DNMT1 inhibition (GSK-3484862), and
cGAS-STING (diABZI) competence in human neuroblastoma (Loop 11).

Written 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked.
Feedback read: REV-2026-12-14-07.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.

Frozen script committed alongside protocol/NB-STING-PLASTICITY-REPLAY-PREREG.md
BEFORE running against GSE316865 target contrasts. One run, one analysis.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import sys
from typing import Any

import numpy as np
from scipy import stats

SEED = 20261217
B_PANELS = 2000
B_BOOT = 2000
K_NEIGHBORS = 200
EB_D0 = 4.0

EXPECTED_SHA256 = {
    "GSE316865_raw_counts.txt.gz": (
        "cc715017eba72fecb1e0d730b19f2b53b32b93a1654b29cf100c09a50dad8939"
    ),
    "GSE316865_series_matrix.txt.gz": (
        "a10b62e8df438ba5e52e5b5e0f65da4d93599155caeb684afba6f34043c6defc"
    ),
    "hgnc_complete_set.txt": (
        "40c6b8be5076a51627fad2ce94a7d3b454d02eeae29a235548b1d73834bca4ea"
    ),
}

# Verified HGNC-approved GRCh38 protein-coding Ensembl gene IDs (pinned pre-run).
SYMBOL_TO_ENSG: dict[str, str] = {
    "CGAS": "ENSG00000164430",
    "STING1": "ENSG00000184584",
    "PHOX2A": "ENSG00000165462",
    "PHOX2B": "ENSG00000109132",
    "HAND2": "ENSG00000164107",
    "GATA3": "ENSG00000107485",
    "ISL1": "ENSG00000016082",
    "TBX2": "ENSG00000121068",
    "ASCL1": "ENSG00000139352",
    "DBH": "ENSG00000123454",
    "TH": "ENSG00000180176",
    "DLK1": "ENSG00000185559",
    "PRRX1": "ENSG00000116132",
    "YAP1": "ENSG00000137693",
    "WWTR1": "ENSG00000018408",
    "SNAI2": "ENSG00000019549",
    "FOSL1": "ENSG00000175592",
    "FOSL2": "ENSG00000075426",
    "NOTCH2": "ENSG00000134250",
    "NOTCH3": "ENSG00000074181",
    "SMAD3": "ENSG00000166949",
    "CD44": "ENSG00000026508",
    "IFNB1": "ENSG00000171855",
    "CCL5": "ENSG00000271503",
    "CXCL10": "ENSG00000169245",
    "ISG15": "ENSG00000187608",
    "IFIT1": "ENSG00000185745",
    "IFIT2": "ENSG00000119922",
    "IFIT3": "ENSG00000119917",
    "MX1": "ENSG00000157601",
    "MX2": "ENSG00000183486",
    "OAS1": "ENSG00000089127",
    "OAS2": "ENSG00000111335",
    "RSAD2": "ENSG00000134321",
    "B2M": "ENSG00000166710",
    "HLA-A": "ENSG00000206503",
    "HLA-B": "ENSG00000234745",
    "HLA-C": "ENSG00000204525",
    "TAP1": "ENSG00000168394",
    "PSMB9": "ENSG00000240065",
    "POSTN": "ENSG00000133110",
    "FAP": "ENSG00000078098",
    "COL1A1": "ENSG00000108821",
    "COL3A1": "ENSG00000168542",
    "FN1": "ENSG00000115414",
    "VIM": "ENSG00000026025",
    "DAZL": "ENSG00000092345",
    "DDX4": "ENSG00000152670",
    "MAEL": "ENSG00000143194",
    "SYCP1": "ENSG00000198765",
    "MAGEA1": "ENSG00000198681",
    "MAGEA3": "ENSG00000221867",
    "MAGEA4": "ENSG00000147381",
    "CTAG1B": "ENSG00000184033",
    "CHMP2A": "ENSG00000130724",
    "EMC7": "ENSG00000134153",
    "GPI": "ENSG00000105220",
    "PSMB2": "ENSG00000126067",
    "PSMB4": "ENSG00000159377",
    "RAB7A": "ENSG00000075785",
    "REEP5": "ENSG00000129625",
    "SNRPD3": "ENSG00000100028",
    "VCP": "ENSG00000165280",
    "VPS29": "ENSG00000111237",
    "HBB": "ENSG00000244734",
    "HBA1": "ENSG00000206172",
    "INS": "ENSG00000254647",
    "ALB": "ENSG00000163631",
    "MYH7": "ENSG00000092054",
    "TNNT2": "ENSG00000118194",
    "RHO": "ENSG00000163914",
    "AQP2": "ENSG00000167580",
    "SFTPC": "ENSG00000168484",
    "KLK3": "ENSG00000142515",
    "MYCN": "ENSG00000134323",
    "TBK1": "ENSG00000183735",
    "IRF3": "ENSG00000126456",
    "TREX1": "ENSG00000213689",
    "ENPP1": "ENSG00000197594",
    "NT5E": "ENSG00000135318",
    "DNMT1": "ENSG00000130816",
    "UHRF1": "ENSG00000276043",
    "DNMT3A": "ENSG00000119772",
    "DNMT3B": "ENSG00000088305",
    "STAT1": "ENSG00000115415",
    "STAT2": "ENSG00000170581",
    "IRF7": "ENSG00000185507",
    "IFNL1": "ENSG00000182393",
    "NFKBIA": "ENSG00000100906",
    "IL6": "ENSG00000136244",
    "CXCL8": "ENSG00000169429",
    "CD274": "ENSG00000120217",
    "CD40": "ENSG00000101017",
    "HLA-DRA": "ENSG00000204287",
    "TAP2": "ENSG00000204267",
    "PSMB8": "ENSG00000204264",
}

PANELS: dict[str, tuple[list[str], list[str]]] = {
    # panel_name: (positive_genes, negative_genes)
    "PROXIMAL_STING_2": (["CGAS", "STING1"], []),
    "ADRN_CORE_10": (
        ["PHOX2A", "PHOX2B", "HAND2", "GATA3", "ISL1", "TBX2", "ASCL1", "DBH", "TH", "DLK1"],
        [],
    ),
    "MES_CORE_10": (
        ["PRRX1", "YAP1", "WWTR1", "SNAI2", "FOSL1", "FOSL2", "NOTCH2", "NOTCH3", "SMAD3", "CD44"],
        [],
    ),
    "MES_MINUS_ADRN_20": (
        ["PRRX1", "YAP1", "WWTR1", "SNAI2", "FOSL1", "FOSL2", "NOTCH2", "NOTCH3", "SMAD3", "CD44"],
        ["PHOX2A", "PHOX2B", "HAND2", "GATA3", "ISL1", "TBX2", "ASCL1", "DBH", "TH", "DLK1"],
    ),
    "STING_IFN_CORE_4": (["IFNB1", "CCL5", "CXCL10", "ISG15"], []),
    "ISG_IFN_12": (
        [
            "IFNB1", "CCL5", "CXCL10", "ISG15",
            "IFIT1", "IFIT2", "IFIT3", "MX1",
            "MX2", "OAS1", "OAS2", "RSAD2",
        ],
        [],
    ),
    "MHCI_APM_6": (["B2M", "HLA-A", "HLA-B", "HLA-C", "TAP1", "PSMB9"], []),
    "STROMA_6": (["POSTN", "FAP", "COL1A1", "COL3A1", "FN1", "VIM"], []),
    "CTA_DEMETH_8": (
        ["DAZL", "DDX4", "MAEL", "SYCP1", "MAGEA1", "MAGEA3", "MAGEA4", "CTAG1B"],
        [],
    ),
    "CTA_DEMETH_7": (
        ["DAZL", "DDX4", "MAEL", "MAGEA1", "MAGEA3", "MAGEA4", "CTAG1B"],
        [],
    ),
    "HK_NEG_10": (
        ["CHMP2A", "EMC7", "GPI", "PSMB2", "PSMB4", "RAB7A", "REEP5", "SNRPD3", "VCP", "VPS29"],
        [],
    ),
    "WRONG_OBJECT_10": (
        ["HBB", "HBA1", "INS", "ALB", "MYH7", "TNNT2", "RHO", "AQP2", "SFTPC", "KLK3"],
        [],
    ),
    "DNMT1_MACHINERY_4": (["DNMT1", "UHRF1", "DNMT3A", "DNMT3B"], []),
}

ARM_DEFS: dict[str, tuple[str, str]] = {
    "S1": ("LAN-1", "DMSO"),
    "S2": ("LAN-1", "diABZI"),
    "S3": ("LAN-1", "STING1 transfected + DMSO"),
    "S4": ("LAN-1", "STING1 transfected + diABZI"),
    "S5": ("SK-N-SH", "DMSO"),
    "S6": ("SK-N-SH", "diABZI"),
    "S7": ("SK-N-MYC", "DMSO"),
    "S8": ("SK-N-MYC", "diABZI"),
    "S9": ("SK-N-MYC", "GSK348 treated + DMSO"),
    "S10": ("SK-N-MYC", "GSK348 treated + diABZI"),
}

ARM_LABELS: dict[str, str] = {
    "S1": "LAN-1 STING- DMSO",
    "S2": "LAN-1 STING- diABZI",
    "S3": "LAN-1 STING+ DMSO",
    "S4": "LAN-1 STING+ diABZI",
    "S5": "SK-N-SH DMSO",
    "S6": "SK-N-SH diABZI",
    "S7": "SK-N-MYC DMSO",
    "S8": "SK-N-MYC diABZI",
    "S9": "SK-N-MYC GSK348 DMSO",
    "S10": "SK-N-MYC GSK348 diABZI",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def bh_fdr(pvals: np.ndarray) -> np.ndarray:
    m = len(pvals)
    order = np.argsort(pvals, kind="mergesort")
    ranked = pvals[order]
    ranks = np.arange(1, m + 1, dtype=np.float64)
    q_ranked = np.minimum.accumulate((ranked * m / ranks)[::-1])[::-1]
    q_ranked = np.clip(q_ranked, 0.0, 1.0)
    out = np.empty(m, dtype=np.float64)
    out[order] = q_ranked
    return out


def parse_series_matrix(path: Path) -> dict[str, list[dict[str, str]]]:
    cols: dict[str, Any] = {}
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            s = line.rstrip("\r\n")
            if s.startswith("!Sample_geo_accession"):
                cols["gsm"] = [x.strip('"') for x in s.split("\t")[1:]]
            elif s.startswith("!Sample_title"):
                cols["title"] = [x.strip('"') for x in s.split("\t")[1:]]
            elif s.startswith("!Sample_description"):
                cols["desc"] = [x.strip('"') for x in s.split("\t")[1:]]
            elif s.startswith("!Sample_characteristics_ch1"):
                cols.setdefault("char", []).append([x.strip('"') for x in s.split("\t")[1:]])
            elif s.startswith("!series_matrix_table_begin"):
                break
    n = len(cols.get("gsm", []))
    if n != 40:
        raise ValueError(f"Expected 40 GSM samples in series matrix, got {n}")
    key_to_arm = {v: k for k, v in ARM_DEFS.items()}
    arms: dict[str, list[dict[str, str]]] = {k: [] for k in ARM_DEFS}
    for i in range(n):
        chars = [c[i] for c in cols["char"]]
        cell_lines = [c.split(": ", 1)[1].strip() for c in chars if c.startswith("cell line: ")]
        treatments = [c.split(": ", 1)[1].strip() for c in chars if c.startswith("treatment: ")]
        if len(cell_lines) != 1 or len(treatments) != 1:
            raise ValueError(f"Ambiguous characteristics for sample index {i}: {chars}")
        arm = key_to_arm.get((cell_lines[0], treatments[0]))
        if arm is None:
            raise ValueError(f"Unexpected arm ({cell_lines[0]!r}, {treatments[0]!r})")
        desc = cols["desc"][i]
        if not desc.startswith("Library name: "):
            raise ValueError(f"Unexpected description: {desc!r}")
        lib = desc.replace("Library name: ", "", 1).strip()
        arms[arm].append(
            {
                "gsm": cols["gsm"][i],
                "lib": lib,
                "title": cols["title"][i],
                "cell_line": cell_lines[0],
                "treatment": treatments[0],
            }
        )
    for arm, items in arms.items():
        if len(items) != 4:
            raise ValueError(f"Arm {arm} expected 4 replicates, got {len(items)}")
    return arms


def load_hgnc_protein_coding(path: Path) -> set[str]:
    eg_pc: set[str] = set()
    sym_check: dict[str, str] = {}
    with path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row.get("status") != "Approved":
                continue
            eg = (row.get("ensembl_gene_id") or "").strip()
            if eg and row.get("locus_group") == "protein-coding gene":
                eg_pc.add(eg)
                sym_check[row["symbol"]] = eg
    for sym, eg in SYMBOL_TO_ENSG.items():
        if sym_check.get(sym) != eg:
            raise ValueError(
                f"HGNC mismatch for {sym}: pinned {eg}, file has {sym_check.get(sym)!r}"
            )
    return eg_pc


def load_counts(
    path: Path, eg_pc: set[str]
) -> tuple[list[str], list[str], np.ndarray, np.ndarray, dict[str, Any]]:
    """Full-file IM-07 validated load of R-style raw counts (40 header + rowname col)."""
    n_rows = 0
    bad_rows = 0
    ensgs_pc: list[str] = []
    rows_pc: list[np.ndarray] = []
    seen: set[str] = set()
    dup_rows = 0
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
        header_line = f.readline()
        if not header_line:
            raise ValueError("Empty raw counts file")
        header = [h.strip('"') for h in header_line.rstrip("\r\n").split("\t")]
        n_hdr = len(header)
        if n_hdr != 40:
            raise ValueError(f"Expected 40 header columns, got {n_hdr}")
        lib_sizes = np.zeros(n_hdr, dtype=np.float64)
        for line in f:
            s = line.rstrip("\r\n")
            if not s:
                continue
            n_rows += 1
            parts = s.split("\t")
            if len(parts) != n_hdr + 1:
                bad_rows += 1
                continue
            eg = parts[0].strip('"')
            if eg in seen:
                dup_rows += 1
            seen.add(eg)
            vals = np.empty(n_hdr, dtype=np.float64)
            ok = True
            for j, tok in enumerate(parts[1:]):
                try:
                    fv = float(tok)
                    if not math.isfinite(fv) or fv < 0.0:
                        ok = False
                        break
                    vals[j] = fv
                except ValueError:
                    ok = False
                    break
            if not ok:
                bad_rows += 1
                continue
            lib_sizes += vals
            if eg in eg_pc:
                ensgs_pc.append(eg)
                rows_pc.append(vals)
    if bad_rows != 0 or dup_rows != 0:
        raise ValueError(f"IM-07 failed: bad_rows={bad_rows}, dup_rows={dup_rows}")
    if n_rows == 0 or np.any(lib_sizes <= 0.0):
        raise ValueError("Empty counts or zero library size")
    x_pc = np.vstack(rows_pc)
    qc = {
        "n_rows_total": n_rows,
        "n_cols": n_hdr,
        "bad_rows": bad_rows,
        "dup_rows": dup_rows,
        "n_pc_genes": len(ensgs_pc),
        "lib_size_min": float(lib_sizes.min()),
        "lib_size_median": float(np.median(lib_sizes)),
        "lib_size_max": float(lib_sizes.max()),
        "pc_fraction_min": float((x_pc.sum(axis=0) / lib_sizes).min()),
        "pc_fraction_median": float(np.median(x_pc.sum(axis=0) / lib_sizes)),
        "pc_fraction_max": float((x_pc.sum(axis=0) / lib_sizes).max()),
    }
    return header, ensgs_pc, x_pc, lib_sizes, qc


def moderated_t_4v4(
    y: np.ndarray,
    idx_a: list[int],
    idx_b: list[int],
    cpm1_mask: np.ndarray,
    nonzero_mask: np.ndarray,
) -> dict[str, Any]:
    """Empirical-Bayes moderated two-sample t-test (A - B).
    Prior s0^2 is estimated from genes with pooled mean CPM >= 1.0 (sp2 > 0)
    so sparse near-zero genes cannot collapse the prior variance.
    BH FDR is reported over all nonzero PC genes (for target genes) and over
    the CPM >= 1.0 universe (for transcriptome-wide DEG counts).
    """
    na, nb = len(idx_a), len(idx_b)
    df_resid = na + nb - 2
    ma = y[:, idx_a].mean(axis=1)
    mb = y[:, idx_b].mean(axis=1)
    va = y[:, idx_a].var(axis=1, ddof=1)
    vb = y[:, idx_b].var(axis=1, ddof=1)
    sp2 = ((na - 1) * va + (nb - 1) * vb) / df_resid
    prior_pool = sp2[cpm1_mask & (sp2 > 0.0)]
    if len(prior_pool) == 0:
        raise ValueError("No positive pooled variances in CPM>=1 universe")
    s02 = float(np.median(prior_pool))
    s_post2 = (EB_D0 * s02 + df_resid * sp2) / (EB_D0 + df_resid)
    diff = ma - mb
    t_stat = diff / np.sqrt(s_post2 * (1.0 / na + 1.0 / nb))
    p_two = 2.0 * stats.t.sf(np.abs(t_stat), df=EB_D0 + df_resid)

    q_nz = np.ones_like(p_two)
    q_nz[nonzero_mask] = bh_fdr(p_two[nonzero_mask])

    q_cpm1 = np.ones_like(p_two)
    q_cpm1[cpm1_mask] = bh_fdr(p_two[cpm1_mask])
    deg1_up = int((cpm1_mask & (q_cpm1 < 0.05) & (diff > 1.0)).sum())
    deg1_dn = int((cpm1_mask & (q_cpm1 < 0.05) & (diff < -1.0)).sum())
    deg05_up = int((cpm1_mask & (q_cpm1 < 0.05) & (diff > 0.5)).sum())
    deg05_dn = int((cpm1_mask & (q_cpm1 < 0.05) & (diff < -0.5)).sum())

    return {
        "diff": diff,
        "t": t_stat,
        "p_two": p_two,
        "q_nz": q_nz,
        "q_cpm1": q_cpm1,
        "s02": s02,
        "deg_summary": {
            "n_cpm1_tested": int(cpm1_mask.sum()),
            "n_nz_tested": int(nonzero_mask.sum()),
            "deg_lfc1_q05_up": deg1_up,
            "deg_lfc1_q05_down": deg1_dn,
            "deg_lfc1_q05_total": deg1_up + deg1_dn,
            "deg_lfc05_q05_up": deg05_up,
            "deg_lfc05_q05_down": deg05_dn,
            "deg_lfc05_q05_total": deg05_up + deg05_dn,
        },
    }


def _exact_perm_matrix_4v4(na: int, nb: int) -> np.ndarray:
    """All C(na+nb, na) signed weight vectors for mean(A) - mean(B)."""
    n = na + nb
    rows = []
    for comb in itertools.combinations(range(n), na):
        w = np.full(n, -1.0 / nb, dtype=np.float64)
        w[list(comb)] = 1.0 / na
        rows.append(w)
    return np.vstack(rows)


def exact_perm_diff(vals_a: np.ndarray, vals_b: np.ndarray, w_mat: np.ndarray) -> dict[str, Any]:
    obs = float(vals_a.mean() - vals_b.mean())
    vec = np.concatenate([vals_a, vals_b])
    null = w_mat @ vec
    n_perm = len(null)
    tol = 1e-12
    p_ge = float(np.sum(null >= obs - tol) / n_perm)
    p_le = float(np.sum(null <= obs + tol) / n_perm)
    p_two = float(np.sum(np.abs(null) >= abs(obs) - tol) / n_perm)
    return {
        "obs": obs,
        "n_perm": n_perm,
        "p_exact_ge": p_ge,
        "p_exact_le": p_le,
        "p_exact_two": p_two,
        "p_exact_floor": 1.0 / n_perm,
    }


def exact_perm_interaction(
    a1: np.ndarray,
    a0: np.ndarray,
    b1: np.ndarray,
    b0: np.ndarray,
    w_a: np.ndarray,
    w_b: np.ndarray,
) -> dict[str, Any]:
    """Exact within-stratum permutation for (a1 - a0) - (b1 - b0)."""
    obs = float((a1.mean() - a0.mean()) - (b1.mean() - b0.mean()))
    da = w_a @ np.concatenate([a1, a0])
    db = w_b @ np.concatenate([b1, b0])
    null = (da[:, None] - db[None, :]).ravel()
    n_perm = len(null)
    tol = 1e-12
    p_ge = float(np.sum(null >= obs - tol) / n_perm)
    p_le = float(np.sum(null <= obs + tol) / n_perm)
    p_two = float(np.sum(np.abs(null) >= abs(obs) - tol) / n_perm)
    return {
        "obs": obs,
        "n_perm": n_perm,
        "p_exact_ge": p_ge,
        "p_exact_le": p_le,
        "p_exact_two": p_two,
        "p_exact_floor": 1.0 / n_perm,
    }


def boot_ci_diff(
    a: np.ndarray, b: np.ndarray, rng: np.random.Generator, b_draws: int = B_BOOT
) -> list[float]:
    ia = rng.integers(0, len(a), size=(b_draws, len(a)))
    ib = rng.integers(0, len(b), size=(b_draws, len(b)))
    vals = a[ia].mean(axis=1) - b[ib].mean(axis=1)
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return [float(lo), float(hi)]


def boot_ci_interaction(
    a1: np.ndarray,
    a0: np.ndarray,
    b1: np.ndarray,
    b0: np.ndarray,
    rng: np.random.Generator,
    b_draws: int = B_BOOT,
) -> list[float]:
    i_a1 = rng.integers(0, len(a1), size=(b_draws, len(a1)))
    i_a0 = rng.integers(0, len(a0), size=(b_draws, len(a0)))
    i_b1 = rng.integers(0, len(b1), size=(b_draws, len(b1)))
    i_b0 = rng.integers(0, len(b0), size=(b_draws, len(b0)))
    vals = (a1[i_a1].mean(axis=1) - a0[i_a0].mean(axis=1)) - (
        b1[i_b1].mean(axis=1) - b0[i_b0].mean(axis=1)
    )
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return [float(lo), float(hi)]


def build_matched_random_panels(
    mean_y_all: np.ndarray,
    pos_ids: list[int],
    neg_ids: list[int],
    b_panels: int,
    k_neighbors: int,
    rng: np.random.Generator,
) -> np.ndarray:
    """Draw b_panels expression-matched random panels of distinct non-target genes.
    Matched strictly on pooled mean log2(CPM+1) across all samples (label-blind).
    """
    all_tids = pos_ids + neg_ids
    tset = set(all_tids)
    n_univ = len(mean_y_all)
    k_eff = min(k_neighbors, n_univ - len(tset))
    if k_eff < len(all_tids):
        raise ValueError("Universe too small for matched panel sampling")
    pools: list[np.ndarray] = []
    for tid in all_tids:
        dists = np.abs(mean_y_all - mean_y_all[tid])
        # deterministic tie-break by index
        order = np.argsort(dists, kind="mergesort")
        picked = [int(i) for i in order if int(i) not in tset][:k_eff]
        pools.append(np.array(picked, dtype=np.int64))
    out = np.empty((b_panels, len(all_tids)), dtype=np.int64)
    for b in range(b_panels):
        used: set[int] = set()
        for j, pl in enumerate(pools):
            for _ in range(1000):
                c = int(pl[int(rng.integers(0, len(pl)))])
                if c not in used:
                    used.add(c)
                    out[b, j] = c
                    break
            else:
                raise RuntimeError("Failed to draw distinct matched panel gene")
    return out


def eval_panel_null(
    diff_all: np.ndarray,
    pos_ids: list[int],
    neg_ids: list[int],
    rand_mat: np.ndarray,
) -> dict[str, Any]:
    n_pos = len(pos_ids)
    if neg_ids:
        obs = float(diff_all[pos_ids].mean() - diff_all[neg_ids].mean())
        null = diff_all[rand_mat[:, :n_pos]].mean(axis=1) - diff_all[rand_mat[:, n_pos:]].mean(
            axis=1
        )
    else:
        obs = float(diff_all[pos_ids].mean())
        null = diff_all[rand_mat].mean(axis=1)
    b = len(null)
    tol = 1e-12
    p_ge = float((1 + np.sum(null >= obs - tol)) / (b + 1))
    p_le = float((1 + np.sum(null <= obs + tol)) / (b + 1))
    null_mean = float(null.mean())
    null_sd = float(null.std(ddof=1)) if b > 1 else 0.0
    random_share = float(null_mean / obs) if abs(obs) > 1e-9 else None
    return {
        "obs": obs,
        "b_panels": b,
        "null_mean": null_mean,
        "null_sd": null_sd,
        "random_share": random_share,
        "p_panel_ge": p_ge,
        "p_panel_le": p_le,
        "p_panel_floor": 1.0 / (b + 1),
    }


def sample_panel_scores(y: np.ndarray, pos_ids: list[int], neg_ids: list[int]) -> np.ndarray:
    if neg_ids:
        return y[pos_ids].mean(axis=0) - y[neg_ids].mean(axis=0)
    return y[pos_ids].mean(axis=0)


# --- Pure, deterministic verdict rules (frozen pre-run; tested in --selftest) ---


def judge_r0a(sting_s3s1: dict[str, Any], mycn_s7s5: dict[str, Any]) -> str:
    s_ok = (
        sting_s3s1["log2fc"] >= 2.0
        and sting_s3s1["mod_q"] < 0.05
        and sting_s3s1["p_exact_ge"] < 0.05
    )
    m_ok = (
        mycn_s7s5["log2fc"] >= 1.5
        and mycn_s7s5["mod_q"] < 0.05
        and mycn_s7s5["p_exact_ge"] < 0.05
    )
    if s_ok and m_ok:
        return "CONFIRMED"
    if sting_s3s1["log2fc"] <= 0.0 or mycn_s7s5["log2fc"] <= 0.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def judge_r0b(s5s1: dict[str, Any], s5s7: dict[str, Any]) -> str:
    a_ok = s5s1["delta"] >= 0.50 and s5s1["p_exact_ge"] < 0.05 and s5s1["p_panel_ge"] < 0.05
    b_ok = s5s7["delta"] >= 0.50 and s5s7["p_exact_ge"] < 0.05 and s5s7["p_panel_ge"] < 0.05
    if a_ok and b_ok:
        return "CONFIRMED"
    if s5s1["delta"] <= 0.0 or s5s7["delta"] <= 0.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def judge_r0c(cta_s9s7: dict[str, Any]) -> str:
    if (
        cta_s9s7["delta"] >= 0.50
        and cta_s9s7["p_exact_ge"] < 0.05
        and cta_s9s7["p_panel_ge"] < 0.05
    ):
        return "CONFIRMED"
    if cta_s9s7["delta"] <= 0.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def judge_r1(
    sting_s5s1: dict[str, Any],
    sting_s5s7: dict[str, Any],
    prox_s5s1: dict[str, Any],
    prox_s5s7: dict[str, Any],
) -> str:
    ok_a = (
        sting_s5s1["log2fc"] >= 1.0
        and sting_s5s1["mod_q"] < 0.05
        and sting_s5s1["p_exact_ge"] < 0.05
        and prox_s5s1["delta"] >= 0.50
        and prox_s5s1["p_exact_ge"] < 0.05
    )
    ok_b = (
        sting_s5s7["log2fc"] >= 1.0
        and sting_s5s7["mod_q"] < 0.05
        and sting_s5s7["p_exact_ge"] < 0.05
        and prox_s5s7["delta"] >= 0.50
        and prox_s5s7["p_exact_ge"] < 0.05
    )
    if ok_a and ok_b:
        return "CONFIRMED"
    if sting_s5s1["log2fc"] <= 0.0 or sting_s5s7["log2fc"] <= 0.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def judge_r2(
    isg_s6s5: dict[str, Any],
    int_sh_lan1: dict[str, Any],
    int_sh_myc: dict[str, Any],
    hk_s6s5_delta: float,
    wrong_s6s5_delta: float,
) -> str:
    main_ok = (
        isg_s6s5["delta"] >= 1.00
        and isg_s6s5["p_exact_ge"] < 0.05
        and isg_s6s5["p_panel_ge"] < 0.05
    )
    i1_ok = (
        int_sh_lan1["delta"] >= 0.75
        and int_sh_lan1["p_exact_ge"] < 0.05
        and int_sh_lan1["p_panel_ge"] < 0.05
    )
    i2_ok = (
        int_sh_myc["delta"] >= 0.75
        and int_sh_myc["p_exact_ge"] < 0.05
        and int_sh_myc["p_panel_ge"] < 0.05
    )
    neg_ok = (
        isg_s6s5["delta"] - abs(hk_s6s5_delta) >= 0.75
        and isg_s6s5["delta"] - abs(wrong_s6s5_delta) >= 0.75
    )
    if main_ok and i1_ok and i2_ok and neg_ok:
        return "CONFIRMED"
    if isg_s6s5["delta"] <= 0.0 or int_sh_lan1["delta"] <= 0.0 or int_sh_myc["delta"] <= 0.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def judge_r3(
    r0a_sting_ok: bool,
    isg_s6s5_delta: float,
    isg_s4s3: dict[str, Any],
    diff_sh_vs_lan1sting: dict[str, Any],
) -> str:
    if not r0a_sting_ok or isg_s6s5_delta <= 0.0:
        return "INCONCLUSIVE"
    if (
        isg_s4s3["delta"] < 0.50
        and diff_sh_vs_lan1sting["delta"] >= 0.75
        and diff_sh_vs_lan1sting["p_exact_ge"] < 0.05
        and diff_sh_vs_lan1sting["p_panel_ge"] < 0.05
    ):
        return "CONFIRMED"
    ratio = isg_s4s3["delta"] / isg_s6s5_delta
    if (
        isg_s4s3["delta"] >= 1.00
        and isg_s4s3["p_exact_ge"] < 0.05
        and isg_s4s3["p_panel_ge"] < 0.05
        and ratio >= 0.50
    ):
        return "REFUTED"
    return "NOT CONFIRMED"


def judge_r4a(sting_s9s7: dict[str, Any], r0c_verdict: str) -> str:
    if (
        sting_s9s7["log2fc"] >= 1.00
        and sting_s9s7["mod_q"] < 0.05
        and sting_s9s7["p_exact_ge"] < 0.05
    ):
        return "CONFIRMED"
    if sting_s9s7["log2fc"] <= 0.0:
        return "REFUTED" if r0c_verdict == "CONFIRMED" else "INCONCLUSIVE"
    return "NOT CONFIRMED"


def judge_r4b(
    int_gsk: dict[str, Any], isg_s10s9_delta: float, r0c_verdict: str
) -> str:
    if (
        int_gsk["delta"] >= 0.50
        and int_gsk["p_exact_ge"] < 0.05
        and int_gsk["p_panel_ge"] < 0.05
        and isg_s10s9_delta >= 0.50
    ):
        return "CONFIRMED"
    if int_gsk["delta"] <= 0.0:
        return "REFUTED" if r0c_verdict == "CONFIRMED" else "INCONCLUSIVE"
    return "NOT CONFIRMED"


def judge_r5(
    mhci_s6s5: dict[str, Any],
    int_sh_lan1: dict[str, Any],
    int_sh_myc: dict[str, Any],
) -> str:
    main_ok = (
        mhci_s6s5["delta"] >= 0.50
        and mhci_s6s5["p_exact_ge"] < 0.05
        and mhci_s6s5["p_panel_ge"] < 0.05
    )
    i1_ok = (
        int_sh_lan1["delta"] > 0.0
        and int_sh_lan1["p_exact_ge"] < 0.05
        and int_sh_lan1["p_panel_ge"] < 0.05
    )
    i2_ok = (
        int_sh_myc["delta"] > 0.0
        and int_sh_myc["p_exact_ge"] < 0.05
        and int_sh_myc["p_panel_ge"] < 0.05
    )
    if main_ok and i1_ok and i2_ok:
        return "CONFIRMED"
    if mhci_s6s5["delta"] <= 0.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def judge_r6(stroma_s5s1: dict[str, Any], stroma_s5s7: dict[str, Any]) -> str:
    a_ok = (
        stroma_s5s1["delta"] >= 0.50
        and stroma_s5s1["p_exact_ge"] < 0.05
        and stroma_s5s1["p_panel_ge"] < 0.05
    )
    b_ok = (
        stroma_s5s7["delta"] >= 0.50
        and stroma_s5s7["p_exact_ge"] < 0.05
        and stroma_s5s7["p_panel_ge"] < 0.05
    )
    if a_ok and b_ok:
        return "CONFIRMED"
    if stroma_s5s1["delta"] <= 0.0 or stroma_s5s7["delta"] <= 0.0:
        return "REFUTED"
    return "NOT CONFIRMED"


def run_analysis(data_dir: Path, out_path: Path | None) -> dict[str, Any]:
    raw_path = data_dir / "GSE316865_raw_counts.txt.gz"
    mat_path = data_dir / "GSE316865_series_matrix.txt.gz"
    hgnc_path = data_dir / "hgnc_complete_set.txt"

    file_hashes: dict[str, str] = {}
    for p in (raw_path, mat_path, hgnc_path):
        if not p.is_file():
            raise FileNotFoundError(f"Missing required input file: {p.name}")
        digest = sha256_file(p)
        file_hashes[p.name] = digest
        if digest != EXPECTED_SHA256[p.name]:
            raise ValueError(
                f"SHA-256 mismatch for {p.name}: expected {EXPECTED_SHA256[p.name]}, got {digest}"
            )

    arms_meta = parse_series_matrix(mat_path)
    eg_pc = load_hgnc_protein_coding(hgnc_path)
    header, ensgs_pc, x_pc, lib_sizes, qc = load_counts(raw_path, eg_pc)

    col_to_idx = {h: i for i, h in enumerate(header)}
    arm_idx: dict[str, list[int]] = {}
    for arm, items in arms_meta.items():
        idxs = []
        for it in items:
            if it["lib"] not in col_to_idx:
                raise ValueError(f"Library {it['lib']} missing from raw counts header")
            idxs.append(col_to_idx[it["lib"]])
        arm_idx[arm] = idxs
    all_assigned = sorted(i for idxs in arm_idx.values() for i in idxs)
    if all_assigned != list(range(40)):
        raise ValueError("Arm-to-column mapping is not a 1:1 bijection onto 40 samples")

    cpm = x_pc / (lib_sizes[None, :] / 1e6)
    y = np.log2(cpm + 1.0)
    mean_cpm_all = cpm.mean(axis=1)
    mean_y_all = y.mean(axis=1)
    cpm1_mask = mean_cpm_all >= 1.0
    nonzero_mask = x_pc.sum(axis=1) > 0.0
    qc["n_pc_mean_cpm_ge_1"] = int(cpm1_mask.sum())
    qc["n_pc_nonzero"] = int(nonzero_mask.sum())

    eg2idx = {e: i for i, e in enumerate(ensgs_pc)}
    sym2idx = {s: eg2idx[eg] for s, eg in SYMBOL_TO_ENSG.items()}
    zero_targets = [s for s in SYMBOL_TO_ENSG if x_pc[sym2idx[s]].sum() == 0.0]
    qc["zero_count_target_genes"] = zero_targets

    rng = np.random.default_rng(SEED)
    w_4v4 = _exact_perm_matrix_4v4(4, 4)

    # Pre-draw deterministic expression-matched random panels once per panel (label-blind).
    panel_ids: dict[str, tuple[list[int], list[int]]] = {}
    panel_rand: dict[str, np.ndarray] = {}
    panel_scores: dict[str, np.ndarray] = {}
    for pname in sorted(PANELS.keys()):
        pos_s, neg_s = PANELS[pname]
        pids = [sym2idx[s] for s in pos_s]
        nids = [sym2idx[s] for s in neg_s]
        panel_ids[pname] = (pids, nids)
        panel_rand[pname] = build_matched_random_panels(
            mean_y_all, pids, nids, B_PANELS, K_NEIGHBORS, rng
        )
        panel_scores[pname] = sample_panel_scores(y, pids, nids)

    # Helper closures
    pair_cache: dict[tuple[str, str], dict[str, Any]] = {}

    def get_pair_de(a: str, b: str) -> dict[str, Any]:
        key = (a, b)
        if key not in pair_cache:
            pair_cache[key] = moderated_t_4v4(y, arm_idx[a], arm_idx[b], cpm1_mask, nonzero_mask)
        return pair_cache[key]

    def gene_stat(sym: str, a: str, b: str) -> dict[str, Any]:
        gi = sym2idx[sym]
        de = get_pair_de(a, b)
        ep = exact_perm_diff(y[gi, arm_idx[a]], y[gi, arm_idx[b]], w_4v4)
        return {
            "symbol": sym,
            "ensg": SYMBOL_TO_ENSG[sym],
            "contrast": f"{a}_minus_{b}",
            "mean_a": float(y[gi, arm_idx[a]].mean()),
            "mean_b": float(y[gi, arm_idx[b]].mean()),
            "log2fc": float(de["diff"][gi]),
            "mod_t": float(de["t"][gi]),
            "mod_p": float(de["p_two"][gi]),
            "mod_q": float(de["q_nz"][gi]),
            "p_exact_ge": ep["p_exact_ge"],
            "p_exact_le": ep["p_exact_le"],
            "p_exact_two": ep["p_exact_two"],
        }

    def panel_pair_stat(pname: str, a: str, b: str) -> dict[str, Any]:
        pids, nids = panel_ids[pname]
        de = get_pair_de(a, b)
        diff_all = de["diff"]
        pn = eval_panel_null(diff_all, pids, nids, panel_rand[pname])
        sc = panel_scores[pname]
        va, vb = sc[arm_idx[a]], sc[arm_idx[b]]
        ep = exact_perm_diff(va, vb, w_4v4)
        ci = boot_ci_diff(va, vb, rng)
        return {
            "panel": pname,
            "contrast": f"{a}_minus_{b}",
            "mean_a": float(va.mean()),
            "mean_b": float(vb.mean()),
            "delta": ep["obs"],
            "boot_ci95": ci,
            "p_exact_ge": ep["p_exact_ge"],
            "p_exact_le": ep["p_exact_le"],
            "p_exact_two": ep["p_exact_two"],
            "n_perm": ep["n_perm"],
            "null_mean": pn["null_mean"],
            "null_sd": pn["null_sd"],
            "random_share": pn["random_share"],
            "p_panel_ge": pn["p_panel_ge"],
            "p_panel_le": pn["p_panel_le"],
            "genome_mean_pc": float(diff_all[cpm1_mask].mean()),
            "genome_median_pc": float(np.median(diff_all[cpm1_mask])),
        }

    def panel_int_stat(pname: str, a1: str, a0: str, b1: str, b0: str) -> dict[str, Any]:
        pids, nids = panel_ids[pname]
        diff_all = (y[:, arm_idx[a1]].mean(axis=1) - y[:, arm_idx[a0]].mean(axis=1)) - (
            y[:, arm_idx[b1]].mean(axis=1) - y[:, arm_idx[b0]].mean(axis=1)
        )
        pn = eval_panel_null(diff_all, pids, nids, panel_rand[pname])
        sc = panel_scores[pname]
        va1, va0 = sc[arm_idx[a1]], sc[arm_idx[a0]]
        vb1, vb0 = sc[arm_idx[b1]], sc[arm_idx[b0]]
        ep = exact_perm_interaction(va1, va0, vb1, vb0, w_4v4, w_4v4)
        ci = boot_ci_interaction(va1, va0, vb1, vb0, rng)
        return {
            "panel": pname,
            "contrast": f"({a1}-{a0})-({b1}-{b0})",
            "delta_a": float(va1.mean() - va0.mean()),
            "delta_b": float(vb1.mean() - vb0.mean()),
            "delta": ep["obs"],
            "boot_ci95": ci,
            "p_exact_ge": ep["p_exact_ge"],
            "p_exact_le": ep["p_exact_le"],
            "p_exact_two": ep["p_exact_two"],
            "n_perm": ep["n_perm"],
            "null_mean": pn["null_mean"],
            "null_sd": pn["null_sd"],
            "random_share": pn["random_share"],
            "p_panel_ge": pn["p_panel_ge"],
            "p_panel_le": pn["p_panel_le"],
            "genome_mean_pc": float(diff_all[cpm1_mask].mean()),
        }

    # --- Compute primary & secondary hypotheses ---
    # R0a
    r0a_sting = gene_stat("STING1", "S3", "S1")
    r0a_mycn = gene_stat("MYCN", "S7", "S5")
    r0a_mycn_lan1 = gene_stat("MYCN", "S1", "S5")
    r0a_sting_ok = (
        r0a_sting["log2fc"] >= 2.0
        and r0a_sting["mod_q"] < 0.05
        and r0a_sting["p_exact_ge"] < 0.05
    )
    v_r0a = judge_r0a(r0a_sting, r0a_mycn)

    # R0b
    r0b_s5s1 = panel_pair_stat("MES_MINUS_ADRN_20", "S5", "S1")
    r0b_s5s7 = panel_pair_stat("MES_MINUS_ADRN_20", "S5", "S7")
    v_r0b = judge_r0b(r0b_s5s1, r0b_s5s7)

    # R0c
    r0c_cta8 = panel_pair_stat("CTA_DEMETH_8", "S9", "S7")
    r0c_cta7 = panel_pair_stat("CTA_DEMETH_7", "S9", "S7")
    v_r0c = judge_r0c(r0c_cta8)

    # R1
    r1_sting_s5s1 = gene_stat("STING1", "S5", "S1")
    r1_sting_s5s7 = gene_stat("STING1", "S5", "S7")
    r1_cgas_s5s1 = gene_stat("CGAS", "S5", "S1")
    r1_cgas_s5s7 = gene_stat("CGAS", "S5", "S7")
    r1_prox_s5s1 = panel_pair_stat("PROXIMAL_STING_2", "S5", "S1")
    r1_prox_s5s7 = panel_pair_stat("PROXIMAL_STING_2", "S5", "S7")
    v_r1 = judge_r1(r1_sting_s5s1, r1_sting_s5s7, r1_prox_s5s1, r1_prox_s5s7)

    # R2
    r2_isg_s6s5 = panel_pair_stat("ISG_IFN_12", "S6", "S5")
    r2_isg_s2s1 = panel_pair_stat("ISG_IFN_12", "S2", "S1")
    r2_isg_s8s7 = panel_pair_stat("ISG_IFN_12", "S8", "S7")
    r2_int_lan1 = panel_int_stat("ISG_IFN_12", "S6", "S5", "S2", "S1")
    r2_int_myc = panel_int_stat("ISG_IFN_12", "S6", "S5", "S8", "S7")
    r2_hk_s6s5 = panel_pair_stat("HK_NEG_10", "S6", "S5")
    r2_wrong_s6s5 = panel_pair_stat("WRONG_OBJECT_10", "S6", "S5")
    v_r2 = judge_r2(
        r2_isg_s6s5, r2_int_lan1, r2_int_myc, r2_hk_s6s5["delta"], r2_wrong_s6s5["delta"]
    )

    # R3
    r3_isg_s4s3 = panel_pair_stat("ISG_IFN_12", "S4", "S3")
    r3_isg_s3s1_tonic = panel_pair_stat("ISG_IFN_12", "S3", "S1")
    r3_isg_s4s1_total = panel_pair_stat("ISG_IFN_12", "S4", "S1")
    r3_int_oe = panel_int_stat("ISG_IFN_12", "S4", "S3", "S2", "S1")
    r3_diff_sh_vs_lan1sting = panel_int_stat("ISG_IFN_12", "S6", "S5", "S4", "S3")
    r3_ratio_vs_sh = (
        float(r3_isg_s4s3["delta"] / r2_isg_s6s5["delta"])
        if r2_isg_s6s5["delta"] > 0.0
        else None
    )
    v_r3 = judge_r3(r0a_sting_ok, r2_isg_s6s5["delta"], r3_isg_s4s3, r3_diff_sh_vs_lan1sting)

    # R4a
    r4a_sting = gene_stat("STING1", "S9", "S7")
    r4a_cgas = gene_stat("CGAS", "S9", "S7")
    r4a_prox = panel_pair_stat("PROXIMAL_STING_2", "S9", "S7")
    r4a_mes_adrn = panel_pair_stat("MES_MINUS_ADRN_20", "S9", "S7")
    r4a_isg_basal = panel_pair_stat("ISG_IFN_12", "S9", "S7")
    v_r4a = judge_r4a(r4a_sting, v_r0c)

    # R4b
    r4b_isg_s10s9 = panel_pair_stat("ISG_IFN_12", "S10", "S9")
    r4b_isg_s10s7_total = panel_pair_stat("ISG_IFN_12", "S10", "S7")
    r4b_int_gsk = panel_int_stat("ISG_IFN_12", "S10", "S9", "S8", "S7")
    r4b_diff_sh_vs_gsk = panel_int_stat("ISG_IFN_12", "S6", "S5", "S10", "S9")
    r4b_ratio_vs_sh = (
        float(r4b_isg_s10s9["delta"] / r2_isg_s6s5["delta"])
        if r2_isg_s6s5["delta"] > 0.0
        else None
    )
    v_r4b = judge_r4b(r4b_int_gsk, r4b_isg_s10s9["delta"], v_r0c)

    # R5
    r5_mhci_s6s5 = panel_pair_stat("MHCI_APM_6", "S6", "S5")
    r5_mhci_s2s1 = panel_pair_stat("MHCI_APM_6", "S2", "S1")
    r5_mhci_s8s7 = panel_pair_stat("MHCI_APM_6", "S8", "S7")
    r5_mhci_s4s3 = panel_pair_stat("MHCI_APM_6", "S4", "S3")
    r5_mhci_s9s7 = panel_pair_stat("MHCI_APM_6", "S9", "S7")
    r5_mhci_s10s9 = panel_pair_stat("MHCI_APM_6", "S10", "S9")
    r5_int_lan1 = panel_int_stat("MHCI_APM_6", "S6", "S5", "S2", "S1")
    r5_int_myc = panel_int_stat("MHCI_APM_6", "S6", "S5", "S8", "S7")
    v_r5 = judge_r5(r5_mhci_s6s5, r5_int_lan1, r5_int_myc)

    # R6
    r6_stroma_s5s1 = panel_pair_stat("STROMA_6", "S5", "S1")
    r6_stroma_s5s7 = panel_pair_stat("STROMA_6", "S5", "S7")
    r6_stroma_s9s7 = panel_pair_stat("STROMA_6", "S9", "S7")
    v_r6 = judge_r6(r6_stroma_s5s1, r6_stroma_s5s7)

    # Secondary locked concordance panels & descriptive summaries
    secondary = {
        "STING_IFN_CORE_4": {
            "S6_S5": panel_pair_stat("STING_IFN_CORE_4", "S6", "S5"),
            "S2_S1": panel_pair_stat("STING_IFN_CORE_4", "S2", "S1"),
            "S8_S7": panel_pair_stat("STING_IFN_CORE_4", "S8", "S7"),
            "S4_S3": panel_pair_stat("STING_IFN_CORE_4", "S4", "S3"),
            "S3_S1": panel_pair_stat("STING_IFN_CORE_4", "S3", "S1"),
            "S9_S7": panel_pair_stat("STING_IFN_CORE_4", "S9", "S7"),
            "S10_S9": panel_pair_stat("STING_IFN_CORE_4", "S10", "S9"),
            "S10_S7": panel_pair_stat("STING_IFN_CORE_4", "S10", "S7"),
            "int_GSK": panel_int_stat("STING_IFN_CORE_4", "S10", "S9", "S8", "S7"),
            "int_STING_oe": panel_int_stat("STING_IFN_CORE_4", "S4", "S3", "S2", "S1"),
        },
        "MES_CORE_10": {
            "S5_S1": panel_pair_stat("MES_CORE_10", "S5", "S1"),
            "S5_S7": panel_pair_stat("MES_CORE_10", "S5", "S7"),
            "S9_S7": panel_pair_stat("MES_CORE_10", "S9", "S7"),
            "S3_S1": panel_pair_stat("MES_CORE_10", "S3", "S1"),
        },
        "ADRN_CORE_10": {
            "S5_S1": panel_pair_stat("ADRN_CORE_10", "S5", "S1"),
            "S5_S7": panel_pair_stat("ADRN_CORE_10", "S5", "S7"),
            "S9_S7": panel_pair_stat("ADRN_CORE_10", "S9", "S7"),
            "S3_S1": panel_pair_stat("ADRN_CORE_10", "S3", "S1"),
        },
        "negative_controls": {
            "HK_NEG_10": {
                k: panel_pair_stat("HK_NEG_10", a, b)
                for k, (a, b) in [
                    ("S5_S1", ("S5", "S1")),
                    ("S5_S7", ("S5", "S7")),
                    ("S6_S5", ("S6", "S5")),
                    ("S2_S1", ("S2", "S1")),
                    ("S4_S3", ("S4", "S3")),
                    ("S8_S7", ("S8", "S7")),
                    ("S9_S7", ("S9", "S7")),
                    ("S10_S9", ("S10", "S9")),
                ]
            },
            "WRONG_OBJECT_10": {
                k: panel_pair_stat("WRONG_OBJECT_10", a, b)
                for k, (a, b) in [
                    ("S5_S1", ("S5", "S1")),
                    ("S5_S7", ("S5", "S7")),
                    ("S6_S5", ("S6", "S5")),
                    ("S2_S1", ("S2", "S1")),
                    ("S4_S3", ("S4", "S3")),
                    ("S8_S7", ("S8", "S7")),
                    ("S9_S7", ("S9", "S7")),
                    ("S10_S9", ("S10", "S9")),
                ]
            },
        },
        "deg_summaries": {
            f"{a}_minus_{b}": get_pair_de(a, b)["deg_summary"]
            for a, b in [
                ("S5", "S1"),
                ("S5", "S7"),
                ("S3", "S1"),
                ("S2", "S1"),
                ("S4", "S3"),
                ("S6", "S5"),
                ("S8", "S7"),
                ("S9", "S7"),
                ("S10", "S9"),
                ("S10", "S7"),
            ]
        },
        "key_single_genes": {
            f"{a}_minus_{b}": {
                sym: gene_stat(sym, a, b)
                for sym in [
                    "CGAS", "STING1", "MYCN", "TBK1", "IRF3", "TREX1", "ENPP1", "NT5E",
                    "DNMT1", "UHRF1", "DNMT3A", "DNMT3B",
                    "IFNB1", "IFNL1", "CCL5", "CXCL10", "ISG15", "IFIT1", "MX1", "OAS1", "RSAD2",
                    "STAT1", "STAT2", "IRF7", "NFKBIA", "IL6", "CXCL8", "CD274",
                    "B2M", "HLA-A", "HLA-B", "HLA-C", "TAP1", "TAP2", "PSMB8", "PSMB9",
                    "CD40", "HLA-DRA",
                    "POSTN", "FAP", "COL1A1", "COL3A1", "FN1", "VIM",
                    "DAZL", "DDX4", "MAEL", "MAGEA1", "MAGEA3", "MAGEA4", "CTAG1B",
                ]
            }
            for a, b in [
                ("S5", "S1"),
                ("S5", "S7"),
                ("S3", "S1"),
                ("S6", "S5"),
                ("S2", "S1"),
                ("S4", "S3"),
                ("S8", "S7"),
                ("S9", "S7"),
                ("S10", "S9"),
            ]
        },
    }

    verdicts = {
        "R0a": v_r0a,
        "R0b": v_r0b,
        "R0c": v_r0c,
        "R1": v_r1,
        "R2": v_r2,
        "R3": v_r3,
        "R4a": v_r4a,
        "R4b": v_r4b,
        "R5": v_r5,
        "R6": v_r6,
    }

    result = {
        "meta": {
            "loop": "Loop 11",
            "paper": "Di Giulio et al., EMBO Rep 2026 Dec 5",
            "pmid": "43143519",
            "doi": "10.1038/s44319-026-01001-1",
            "geo": "GSE316865",
            "status": "Not human-checked. Research only; no clinical, diagnostic, or therapeutic claim.",
            "feedback_read": "REV-2026-12-14-07",
            "seed": SEED,
            "b_panels": B_PANELS,
            "b_boot": B_BOOT,
            "k_neighbors": K_NEIGHBORS,
            "eb_d0": EB_D0,
            "script_name": Path(__file__).name,
            "script_sha256": sha256_file(Path(__file__).resolve()),
            "input_sha256": file_hashes,
        },
        "qc": qc,
        "arms": {
            arm: {"label": ARM_LABELS[arm], "n": len(items), "libs": [x["lib"] for x in items]}
            for arm, items in arms_meta.items()
        },
        "verdicts": verdicts,
        "claims": {
            "R0a": {
                "verdict": v_r0a,
                "sting_s3s1_ok": r0a_sting_ok,
                "STING1_S3_S1": r0a_sting,
                "MYCN_S7_S5": r0a_mycn,
                "MYCN_S1_S5": r0a_mycn_lan1,
            },
            "R0b": {
                "verdict": v_r0b,
                "MES_MINUS_ADRN_20_S5_S1": r0b_s5s1,
                "MES_MINUS_ADRN_20_S5_S7": r0b_s5s7,
            },
            "R0c": {
                "verdict": v_r0c,
                "CTA_DEMETH_8_S9_S7": r0c_cta8,
                "CTA_DEMETH_7_S9_S7_secondary": r0c_cta7,
            },
            "R1": {
                "verdict": v_r1,
                "STING1_S5_S1": r1_sting_s5s1,
                "STING1_S5_S7": r1_sting_s5s7,
                "CGAS_S5_S1": r1_cgas_s5s1,
                "CGAS_S5_S7": r1_cgas_s5s7,
                "PROXIMAL_STING_2_S5_S1": r1_prox_s5s1,
                "PROXIMAL_STING_2_S5_S7": r1_prox_s5s7,
            },
            "R2": {
                "verdict": v_r2,
                "ISG_IFN_12_S6_S5": r2_isg_s6s5,
                "ISG_IFN_12_S2_S1": r2_isg_s2s1,
                "ISG_IFN_12_S8_S7": r2_isg_s8s7,
                "int_SH_minus_LAN1": r2_int_lan1,
                "int_SH_minus_MYC": r2_int_myc,
                "margin_vs_HK": float(r2_isg_s6s5["delta"] - abs(r2_hk_s6s5["delta"])),
                "margin_vs_WRONG": float(r2_isg_s6s5["delta"] - abs(r2_wrong_s6s5["delta"])),
            },
            "R3": {
                "verdict": v_r3,
                "ISG_IFN_12_S4_S3": r3_isg_s4s3,
                "ISG_IFN_12_S3_S1_tonic": r3_isg_s3s1_tonic,
                "ISG_IFN_12_S4_S1_total": r3_isg_s4s1_total,
                "int_STING_oe": r3_int_oe,
                "diff_SH_vs_LAN1STING": r3_diff_sh_vs_lan1sting,
                "ratio_S4S3_vs_SH": r3_ratio_vs_sh,
            },
            "R4a": {
                "verdict": v_r4a,
                "STING1_S9_S7": r4a_sting,
                "CGAS_S9_S7": r4a_cgas,
                "PROXIMAL_STING_2_S9_S7": r4a_prox,
                "MES_MINUS_ADRN_20_S9_S7": r4a_mes_adrn,
                "ISG_IFN_12_S9_S7_basal": r4a_isg_basal,
            },
            "R4b": {
                "verdict": v_r4b,
                "ISG_IFN_12_S10_S9": r4b_isg_s10s9,
                "ISG_IFN_12_S10_S7_total": r4b_isg_s10s7_total,
                "int_GSK": r4b_int_gsk,
                "diff_SH_vs_GSK": r4b_diff_sh_vs_gsk,
                "ratio_S10S9_vs_SH": r4b_ratio_vs_sh,
            },
            "R5": {
                "verdict": v_r5,
                "MHCI_APM_6_S6_S5": r5_mhci_s6s5,
                "MHCI_APM_6_S2_S1": r5_mhci_s2s1,
                "MHCI_APM_6_S8_S7": r5_mhci_s8s7,
                "MHCI_APM_6_S4_S3": r5_mhci_s4s3,
                "MHCI_APM_6_S9_S7": r5_mhci_s9s7,
                "MHCI_APM_6_S10_S9": r5_mhci_s10s9,
                "int_SH_minus_LAN1": r5_int_lan1,
                "int_SH_minus_MYC": r5_int_myc,
            },
            "R6": {
                "verdict": v_r6,
                "STROMA_6_S5_S1": r6_stroma_s5s1,
                "STROMA_6_S5_S7": r6_stroma_s5s7,
                "STROMA_6_S9_S7": r6_stroma_s9s7,
            },
        },
        "secondary": secondary,
    }

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    # Compact console summary (no host paths!)
    print(f"GSE316865 Loop 11 replay | script_sha256={result['meta']['script_sha256']}")
    print(
        f"IM-07: rows={qc['n_rows_total']} cols={qc['n_cols']} bad={qc['bad_rows']} "
        f"dup={qc['dup_rows']} pc={qc['n_pc_genes']} cpm>=1={qc['n_pc_mean_cpm_ge_1']} "
        f"nonzero={qc['n_pc_nonzero']} zero_targets={qc['zero_count_target_genes']}"
    )
    print(
        f"LibSize: min={qc['lib_size_min']:.0f} med={qc['lib_size_median']:.0f} "
        f"max={qc['lib_size_max']:.0f} | PC frac med={qc['pc_fraction_median']:.4f}"
    )
    print("\n--- VERDICTS (10 pre-registered tests) ---")
    for cid, v in verdicts.items():
        print(f"  {cid:4s}: {v}")
    print("\n--- KEY NUMBERS ---")
    print(
        f"  R0a STING1(S3-S1)={r0a_sting['log2fc']:+.3f} q={r0a_sting['mod_q']:.3e} "
        f"p_ex={r0a_sting['p_exact_ge']:.4f} | MYCN(S7-S5)={r0a_mycn['log2fc']:+.3f} "
        f"q={r0a_mycn['mod_q']:.3e} p_ex={r0a_mycn['p_exact_ge']:.4f} | "
        f"MYCN(S1-S5)={r0a_mycn_lan1['log2fc']:+.3f}"
    )
    print(
        f"  R0b MES-ADRN(S5-S1)={r0b_s5s1['delta']:+.3f} p_ex={r0b_s5s1['p_exact_ge']:.4f} "
        f"p_pan={r0b_s5s1['p_panel_ge']:.4f} | (S5-S7)={r0b_s5s7['delta']:+.3f} "
        f"p_ex={r0b_s5s7['p_exact_ge']:.4f} p_pan={r0b_s5s7['p_panel_ge']:.4f}"
    )
    print(
        f"  R0c CTA8(S9-S7)={r0c_cta8['delta']:+.3f} p_ex={r0c_cta8['p_exact_ge']:.4f} "
        f"p_pan={r0c_cta8['p_panel_ge']:.4f} | CTA7={r0c_cta7['delta']:+.3f}"
    )
    print(
        f"  R1  STING1(S5-S1)={r1_sting_s5s1['log2fc']:+.3f} q={r1_sting_s5s1['mod_q']:.3e} | "
        f"STING1(S5-S7)={r1_sting_s5s7['log2fc']:+.3f} q={r1_sting_s5s7['mod_q']:.3e} | "
        f"CGAS(S5-S1)={r1_cgas_s5s1['log2fc']:+.3f} | CGAS(S5-S7)={r1_cgas_s5s7['log2fc']:+.3f}"
    )
    print(
        f"  R2  ISG12(S6-S5)={r2_isg_s6s5['delta']:+.3f} (S2-S1)={r2_isg_s2s1['delta']:+.3f} "
        f"(S8-S7)={r2_isg_s8s7['delta']:+.3f} | int_LAN1={r2_int_lan1['delta']:+.3f} "
        f"p_ex={r2_int_lan1['p_exact_ge']:.5f} p_pan={r2_int_lan1['p_panel_ge']:.4f} | "
        f"int_MYC={r2_int_myc['delta']:+.3f} p_ex={r2_int_myc['p_exact_ge']:.5f} "
        f"p_pan={r2_int_myc['p_panel_ge']:.4f} | HK={r2_hk_s6s5['delta']:+.3f} "
        f"WRONG={r2_wrong_s6s5['delta']:+.3f}"
    )
    print(
        f"  R3  ISG12(S4-S3)={r3_isg_s4s3['delta']:+.3f} p_ex={r3_isg_s4s3['p_exact_ge']:.4f} "
        f"p_pan={r3_isg_s4s3['p_panel_ge']:.4f} | tonic(S3-S1)={r3_isg_s3s1_tonic['delta']:+.3f} | "
        f"total(S4-S1)={r3_isg_s4s1_total['delta']:+.3f} | int_OE={r3_int_oe['delta']:+.3f} "
        f"p_ex={r3_int_oe['p_exact_ge']:.5f} | SH-LAN1STING={r3_diff_sh_vs_lan1sting['delta']:+.3f} "
        f"p_ex={r3_diff_sh_vs_lan1sting['p_exact_ge']:.5f} p_pan={r3_diff_sh_vs_lan1sting['p_panel_ge']:.4f} | "
        f"ratio={r3_ratio_vs_sh}"
    )
    print(
        f"  R4a STING1(S9-S7)={r4a_sting['log2fc']:+.3f} q={r4a_sting['mod_q']:.3e} "
        f"p_ex={r4a_sting['p_exact_ge']:.4f} | CGAS(S9-S7)={r4a_cgas['log2fc']:+.3f} | "
        f"MES-ADRN(S9-S7)={r4a_mes_adrn['delta']:+.3f} | ISG12_basal(S9-S7)={r4a_isg_basal['delta']:+.3f}"
    )
    print(
        f"  R4b ISG12(S10-S9)={r4b_isg_s10s9['delta']:+.3f} p_ex={r4b_isg_s10s9['p_exact_ge']:.4f} "
        f"p_pan={r4b_isg_s10s9['p_panel_ge']:.4f} | total(S10-S7)={r4b_isg_s10s7_total['delta']:+.3f} | "
        f"int_GSK={r4b_int_gsk['delta']:+.3f} p_ex={r4b_int_gsk['p_exact_ge']:.5f} "
        f"p_pan={r4b_int_gsk['p_panel_ge']:.4f} | ratio={r4b_ratio_vs_sh}"
    )
    print(
        f"  R5  MHCI6(S6-S5)={r5_mhci_s6s5['delta']:+.3f} p_ex={r5_mhci_s6s5['p_exact_ge']:.4f} "
        f"p_pan={r5_mhci_s6s5['p_panel_ge']:.4f} | int_LAN1={r5_int_lan1['delta']:+.3f} "
        f"int_MYC={r5_int_myc['delta']:+.3f} | (S9-S7)={r5_mhci_s9s7['delta']:+.3f} "
        f"(S10-S9)={r5_mhci_s10s9['delta']:+.3f}"
    )
    print(
        f"  R6  STROMA6(S5-S1)={r6_stroma_s5s1['delta']:+.3f} p_ex={r6_stroma_s5s1['p_exact_ge']:.4f} "
        f"p_pan={r6_stroma_s5s1['p_panel_ge']:.4f} | (S5-S7)={r6_stroma_s5s7['delta']:+.3f} "
        f"p_ex={r6_stroma_s5s7['p_exact_ge']:.4f} p_pan={r6_stroma_s5s7['p_panel_ge']:.4f} | "
        f"(S9-S7)={r6_stroma_s9s7['delta']:+.3f}"
    )
    return result


def selftest() -> int:
    """IM-03 selftest: verify every claim ID, every verdict word, and numeric primitives."""
    checks = 0
    seen_verdicts: set[str] = set()
    seen_claims: set[str] = set()

    def _chk(cond: bool, msg: str) -> None:
        nonlocal checks
        if not cond:
            raise AssertionError(f"SELFTEST FAIL: {msg}")
        checks += 1

    # 1. Panel membership & integrity
    for pname, (pos, neg) in PANELS.items():
        for s in pos + neg:
            _chk(s in SYMBOL_TO_ENSG, f"{pname}: missing {s}")
        _chk(len(set(pos) & set(neg)) == 0, f"{pname}: pos/neg overlap")
        _chk(len(pos) + len(neg) == len(set(pos + neg)), f"{pname}: duplicate gene")

    # 2. Exact permutation 4v4 and interaction 4x4
    w = _exact_perm_matrix_4v4(4, 4)
    _chk(w.shape == (70, 8), "C(8,4)=70")
    ep_hi = exact_perm_diff(np.array([10, 11, 12, 13.0]), np.array([0, 1, 2, 3.0]), w)
    _chk(abs(ep_hi["p_exact_ge"] - 1.0 / 70.0) < 1e-12, "exact p floor 1/70")
    ep_eq = exact_perm_diff(np.ones(4), np.ones(4), w)
    _chk(abs(ep_eq["p_exact_ge"] - 1.0) < 1e-12, "exact p tie = 1.0")
    ei = exact_perm_interaction(
        np.array([10, 10, 10, 10.0]),
        np.array([0, 0, 0, 0.0]),
        np.array([0, 0, 0, 0.0]),
        np.array([10, 10, 10, 10.0]),
        w,
        w,
    )
    _chk(ei["n_perm"] == 4900 and abs(ei["p_exact_ge"] - 1.0 / 4900.0) < 1e-12, "4900 int floor")

    # 3. BH FDR monotonicity & bounds
    pv = np.array([0.001, 0.01, 0.04, 0.5, 0.9])
    qv = bh_fdr(pv)
    _chk(np.all(np.diff(qv) >= -1e-15) and np.all((qv >= 0) & (qv <= 1)), "BH FDR monotone")

    # 4. Matched random panels: distinct, exclude targets, deterministic
    rng1 = np.random.default_rng(123)
    rng2 = np.random.default_rng(123)
    my = np.linspace(0.0, 10.0, 500)
    m1 = build_matched_random_panels(my, [10, 200, 400], [50], 50, 40, rng1)
    m2 = build_matched_random_panels(my, [10, 200, 400], [50], 50, 40, rng2)
    _chk(np.array_equal(m1, m2), "matched panels deterministic")
    _chk(not np.isin(m1, [10, 50, 200, 400]).any(), "matched panels exclude targets")
    _chk(all(len(set(row.tolist())) == 4 for row in m1), "matched panels distinct per draw")

    # 5. Moderated-t planted signal vs null
    rng_s = np.random.default_rng(7)
    ys = rng_s.normal(5.0, 0.2, size=(200, 8))
    ys[0, :4] += 3.0
    de = moderated_t_4v4(ys, [0, 1, 2, 3], [4, 5, 6, 7], np.ones(200, bool), np.ones(200, bool))
    _chk(de["q_nz"][0] < 0.01 and abs(de["diff"][0] - 3.0) < 0.6, "moderated-t catches planted gene")

    # 6. Helper constructors for verdict testing
    def g(lfc: float, q: float = 0.001, pe: float = 0.0143) -> dict[str, Any]:
        return {"log2fc": lfc, "mod_q": q, "p_exact_ge": pe}

    def p(d: float, pe: float = 0.0143, pp: float = 0.001) -> dict[str, Any]:
        return {"delta": d, "p_exact_ge": pe, "p_panel_ge": pp}

    def rec(cid: str, got: str, exp: str) -> None:
        seen_claims.add(cid)
        seen_verdicts.add(got)
        _chk(got == exp, f"{cid}: expected {exp}, got {got}")

    # R0a
    rec("R0a", judge_r0a(g(4.0), g(3.0)), "CONFIRMED")
    rec("R0a", judge_r0a(g(-0.1), g(3.0)), "REFUTED")
    rec("R0a", judge_r0a(g(4.0), g(1.0)), "NOT CONFIRMED")
    # R0b
    rec("R0b", judge_r0b(p(1.2), p(0.8)), "CONFIRMED")
    rec("R0b", judge_r0b(p(-0.2), p(0.8)), "REFUTED")
    rec("R0b", judge_r0b(p(1.2), p(0.3)), "NOT CONFIRMED")
    # R0c
    rec("R0c", judge_r0c(p(1.1)), "CONFIRMED")
    rec("R0c", judge_r0c(p(-0.1)), "REFUTED")
    rec("R0c", judge_r0c(p(0.8, pp=0.2)), "NOT CONFIRMED")
    # R1
    rec("R1", judge_r1(g(2.0), g(1.5), p(1.2), p(0.9)), "CONFIRMED")
    rec("R1", judge_r1(g(-0.5), g(1.5), p(1.2), p(0.9)), "REFUTED")
    rec("R1", judge_r1(g(2.0), g(1.5), p(1.2), p(0.2)), "NOT CONFIRMED")
    # R2
    rec("R2", judge_r2(p(3.0), p(2.5), p(2.2), 0.1, -0.05), "CONFIRMED")
    rec("R2", judge_r2(p(3.0), p(-0.2), p(2.2), 0.0, 0.0), "REFUTED")
    rec("R2", judge_r2(p(1.1), p(0.9), p(0.8), 0.5, 0.0), "NOT CONFIRMED")  # margin < 0.75
    # R3
    rec("R3", judge_r3(False, 3.0, p(0.1), p(2.9)), "INCONCLUSIVE")
    rec("R3", judge_r3(True, -0.1, p(0.1), p(2.9)), "INCONCLUSIVE")
    rec("R3", judge_r3(True, 3.0, p(0.2), p(2.8)), "CONFIRMED")
    rec("R3", judge_r3(True, 3.0, p(2.0), p(1.0)), "REFUTED")  # >= 1.0 & ratio >= 0.5
    rec("R3", judge_r3(True, 3.0, p(0.8), p(2.2)), "NOT CONFIRMED")  # partial rescue
    # R4a
    rec("R4a", judge_r4a(g(1.5), "CONFIRMED"), "CONFIRMED")
    rec("R4a", judge_r4a(g(-0.1), "CONFIRMED"), "REFUTED")
    rec("R4a", judge_r4a(g(-0.1), "NOT CONFIRMED"), "INCONCLUSIVE")
    rec("R4a", judge_r4a(g(0.6), "CONFIRMED"), "NOT CONFIRMED")
    # R4b
    rec("R4b", judge_r4b(p(1.2), 1.5, "CONFIRMED"), "CONFIRMED")
    rec("R4b", judge_r4b(p(-0.1), 0.2, "CONFIRMED"), "REFUTED")
    rec("R4b", judge_r4b(p(-0.1), 0.2, "NOT CONFIRMED"), "INCONCLUSIVE")
    rec("R4b", judge_r4b(p(0.8), 0.3, "CONFIRMED"), "NOT CONFIRMED")
    # R5
    rec("R5", judge_r5(p(1.0), p(0.8), p(0.7)), "CONFIRMED")
    rec("R5", judge_r5(p(-0.1), p(0.8), p(0.7)), "REFUTED")
    rec("R5", judge_r5(p(1.0), p(0.8), p(0.7, pp=0.3)), "NOT CONFIRMED")
    # R6
    rec("R6", judge_r6(p(1.5), p(1.1)), "CONFIRMED")
    rec("R6", judge_r6(p(1.5), p(-0.2)), "REFUTED")
    rec("R6", judge_r6(p(1.5), p(0.3)), "NOT CONFIRMED")

    expected_claims = {"R0a", "R0b", "R0c", "R1", "R2", "R3", "R4a", "R4b", "R5", "R6"}
    expected_verdicts = {"CONFIRMED", "NOT CONFIRMED", "REFUTED", "INCONCLUSIVE"}
    _chk(seen_claims == expected_claims, f"claims mismatch: {seen_claims}")
    _chk(seen_verdicts == expected_verdicts, f"verdicts mismatch: {seen_verdicts}")

    print(
        f"NB_STING_PLASTICITY_REPLAY_SELFTEST: PASS ({checks}/{checks} checks, "
        f"{len(seen_claims)}/10 claims, {len(seen_verdicts)}/4 verdict words)"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Loop 11 GSE316865 neuroblastoma STING replay.")
    ap.add_argument("--selftest", action="store_true", help="Run IM-03 deterministic selftest.")
    ap.add_argument("--run", type=Path, help="Directory with GSE316865 & HGNC pinned files.")
    ap.add_argument("--out", type=Path, help="Output JSON path.")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.run is None:
        ap.error("Specify --selftest or --run DATA_DIR")
    run_analysis(args.run, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
