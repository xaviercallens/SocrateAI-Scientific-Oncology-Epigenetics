#!/usr/bin/env python3
"""Loop 12 — Pre-registered test of the Frustrated-Optimality -> Protein Local-Frustration
bridge across 30 high-resolution X-ray PDB structures (10 classic, 10 human oncology,
10 human epigenetic regulators), with plain burial baselines, partial correlations,
AA-identity adjustment, composition-preserving shuffled-sequence decoys, wrong-object
controls, and co-crystallized binding-site / hotspot contrasts.

Written 2026-12-18 by a language model (Antigravity / Gemini). Not human-checked.
Feedback read: REV-2026-12-14-07.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.

Source memo: "Optimisation frustree et biologie : proteines et capsides de virus"
(SocrateAI Lab, 2026-12-17, v1; model-drafted, not human-checked).
Reference repos:
  - xaviercallens/SocrateAI-Scientific-FrustratedOptimality @ 35144c80fd24c0c54144e9bc867a6af25417830b
  - xaviercallens/SocrateAI-Scientific-FrustratedMatter     @ 1e6c44f3f5fb767f1f0c56145e9d9b9b32526941
Frustration oracle: official Python `frustratometer` 0.3.2 (AWSEM-2015, Bueno & Jaafari,
Wolynes group, Rice University; Parra et al., NAR 2016, doi:10.1093/nar/gkw304).

Frozen script committed alongside protocol/FRUSTRATED-PROTEIN-GEOMETRY-PREREG.md
BEFORE running against the 30 target PDB structures. One run, one analysis.

Usage:
  python3 -I -B sim/frustrated_protein_geometry_replay.py --selftest
  python3 -I -B sim/frustrated_protein_geometry_replay.py --verify-facts JSON_PATH MD_PATH
  python3 -W ignore sim/frustrated_protein_geometry_replay.py \
      --run PDB_DIR \
      --out results/frustrated_protein_geometry_20261218_result.json \
      --facts results/frustrated_protein_geometry_20261218_facts.md
"""

from __future__ import annotations

import argparse
import contextlib
import gc
import hashlib
import io
import json
import math
import os
from pathlib import Path
import sys
import time
from typing import Any
import warnings

import numpy as np
from scipy import special as sp_special
from scipy import stats as sp_stats

SCRIPT_VERSION = "1.0.0"
MEMO_KILL_RHO = 0.30
PARTIAL_KILL_RHO = 0.15
Q6_FCC_EXACT = 13.0 / (16.0 * math.sqrt(2.0))  # sqrt(169/512) = 0.574524259714...
Q6_HCP_REF = 0.484761685226  # exact 12-NN HCP
Q6_ICO_REF = math.sqrt(11.0 / 25.0)  # 0.663324958071...
DUALSCALE_ALPHAS = (0.5, 1.0, 2.0, 4.0)
STD_AA = "ARNDCQEGHILKMFPSTWYV"
VALID_VERDICTS = ("CONFIRMED", "NOT CONFIRMED", "REFUTED", "INCONCLUSIVE")
CLAIM_IDS = (
    "H0a",
    "H0b",
    "H1a",
    "H1b",
    "H1c",
    "H1d",
    "H2a",
    "H2b",
    "H3",
    "H4",
    "H5",
    "H6a",
    "H6b",
)

SEED_PERM = 20261218
SEED_BOOT = 20261219
SEED_SHUF = 20261220
SEED_CFG_BASE = 20261300
N_BOOT = 10_000
N_PERM_STRAT = 1_000
N_SHUF_SR = 50
N_SHUF_MUT = 10
N_SHUF_COORD = 50
N_PERM_SITE = 2_000

# Pre-fixed 30-protein panel (blind metadata & atom-completeness verified before lock).
# Each tuple: (stratum, pdb_id, chain, label, n_expected, res_A, n_gaps, site_spec, sha256)
# site_spec defines programmatic heavy-atom <= 4.0 A binding-site residues for H6a.
PANEL: tuple[tuple[str, str, str, str, int, float, int, dict[str, Any] | None, str], ...] = (
    # Stratum A — CLASSIC (10 canonical single-domain proteins, all 0-gap, <= 2.00 A; 1UBQ excluded as sign-check)
    ("CLASSIC", "1PGB", "A", "Protein_G_B1", 56, 1.92, 0, None,
     "1f7a38180b264722853820aa636f9ff66b458f914061f5a12c1687fd951c2f6d"),
    ("CLASSIC", "1SHG", "A", "SH3_spectrin", 57, 1.80, 0, None,
     "1b64db54178d7ca24b2a9c1e375e143ff4a67c5e3ed9bf17b1c0eaee6032eccb"),
    ("CLASSIC", "2CI2", "I", "CI2", 65, 2.00, 0, None,
     "8a42f06a0a59074eddf9ac6274962057fc965a1256dce268d96b9d903ba4ae4d"),
    ("CLASSIC", "1TEN", "A", "Tenascin_FnIII", 89, 1.80, 0, None,
     "5b2165e4e495d05e230c6438a8585966578fc70006ec228ac0a0d8b65d06c73c"),
    ("CLASSIC", "1A2P", "A", "Barnase", 108, 1.50, 0, None,
     "f666c1dc491d6994a859f647953c7c8bc9546fdaa4a9be6dfb520955ffbbf903"),
    ("CLASSIC", "7RSA", "A", "RNaseA", 124, 1.26, 0, None,
     "d8d8a22d3260fb1c72a805d9f8a6affcc496ec65c8aadcb4d7ea8dccf6c63b5f"),
    ("CLASSIC", "3CHY", "A", "CheY", 128, 1.66, 0, None,
     "5c6c259b201eda2754cad596661b6147ab8de0c9202b48879e97b52c7bc40577"),
    ("CLASSIC", "193L", "A", "HEWL", 129, 1.33, 0, None,
     "700b87f87f765d5c453dfe3972d24dade3fc1bc4c28ac3ad6ccefd7426fb0b0a"),
    ("CLASSIC", "1MBO", "A", "Myoglobin", 153, 1.60, 0, {"kind": "het", "resnames": ["HEM", "OXY"]},
     "d7e07c844714def8303adb88ae4ca90d65950bf5b12aacc9dc4de2e3cee6a70c"),
    ("CLASSIC", "2LZM", "A", "T4_lysozyme", 164, 1.70, 0, None,
     "a305932376e1e45428c956164117bd3ab1bbc59cdab6b2ae38b7974c0e83ce6f"),
    # Stratum B — ONCOLOGY (10 distinct Homo sapiens cancer-driver / immune-checkpoint / TSG domains)
    ("ONCOLOGY", "3LBL", "A", "MDM2", 94, 1.60, 0, {"kind": "het", "resnames": ["MI6"]},
     "6c65b4be39386b8ac232c6f792b6819431cc248bfa01dbd895351f7f41370fc7"),
    ("ONCOLOGY", "2YXF", "A", "B2M", 99, 1.13, 0, None,
     "4db3afd83394bce3ebbb9af6e36e712c1ad8fab129a3dc2c53cfc8c63eb4ccd0"),
    ("ONCOLOGY", "4MAN", "A", "BCL2", 136, 2.07, 1, {"kind": "het_ch", "chain": "A", "resnames": ["1Y1"]},
     "494500b2dc7d402fceafcf93bc2a59e450524bd0106604e62552cab307c09b11"),
    ("ONCOLOGY", "1LM8", "V", "VHL", 150, 1.85, 0, {"kind": "chain", "chains": ["H"]},
     "a5484f183e140ea9b2227874ca24dec24ecb3e99ddeaf052bd11984b87df7039"),
    ("ONCOLOGY", "4OBE", "A", "KRAS", 169, 1.24, 0, {"kind": "het_ch", "chain": "A", "resnames": ["GDP", "MG"]},
     "a294349c51d3d3218b164f4202fb88263247edc08d7d48b68e89bfd9896e21d2"),
    ("ONCOLOGY", "4KSY", "A", "STING1", 181, 1.88, 1, {"kind": "het", "resnames": ["1SY"]},
     "3c298807537bb7dbb2e3302bf6928339215432da5b7ad3e257c0815d10f8f821"),
    ("ONCOLOGY", "2OCJ", "A", "TP53", 194, 2.05, 0, None,
     "77dca9ab340b140cdf1a504d4b29a247ddee49af1a8da6129497e46a2b3cf4af"),
    ("ONCOLOGY", "1YET", "A", "HSP90AA1", 213, 1.90, 0, {"kind": "het", "resnames": ["GDM"]},
     "ff8f8229de9890ba788615e8019d62c6d498deda41db4fdc6f656bcb36779c56"),
    ("ONCOLOGY", "1MQ4", "A", "AURKA", 261, 1.90, 1, {"kind": "het", "resnames": ["ADP", "MG"]},
     "1d1a321f83aa235cd8928f0118287a9c51ede1fc81bf64ae6c2b7f803cdddb4d"),
    ("ONCOLOGY", "5VAM", "A", "BRAF", 269, 2.10, 1, {"kind": "het_ch", "chain": "A", "resnames": ["92J"]},
     "4e6d8c0ac4fd61fdd8647804ae33f2f5760a63b9ee3a8c34fb08fc190bf6afb2"),
    # Stratum C — EPIGENETICS (10 distinct Homo sapiens chromatin readers/writers/eraser, all 0-gap, <= 2.20 A)
    ("EPIGENETICS", "4MN3", "A", "CBX7", 56, 1.54, 0, {"kind": "chain", "chains": ["B"]},
     "3c81635a88f72b748b4085c7d52dc3454e1fe99a96f7341111b0d6b5c6a1c188"),
    ("EPIGENETICS", "6CNP", "A", "MBD2", 68, 2.10, 0, {"kind": "nucleic"},
     "52bc1eca6b3f7d578120d736a3175fa47a1498187955acb5d335553321df3717"),
    ("EPIGENETICS", "5EU1", "A", "BRD9", 113, 1.60, 0, {"kind": "het_ch", "chain": "A", "resnames": ["5SW"]},
     "5e68ec174ad919d17f23f479ab3d9cd824c3ef8c438a398b82f8d1a72a6b7c1c"),
    ("EPIGENETICS", "2GRC", "A", "SMARCA4", 121, 1.50, 0, None,
     "85ee17bfb54f9393a37c78f9a4afc8009e186f186ab0ed06b1b7a22164a60c4e"),
    ("EPIGENETICS", "2OSS", "A", "BRD4", 127, 1.35, 0, None,
     "89ad25feb931da0d1d9678328519d350e7dee94b2b6ad4ce542a4e2e59392200"),
    ("EPIGENETICS", "1ZKK", "A", "KMT5A", 160, 1.45, 0, {"kind": "chain_het", "chains": ["E"], "chain": "A", "resnames": ["SAH"]},
     "20e5dda16f9029230fd38e6e451fd528f3a3b420c909cbb95def9e8ed9368923"),
    ("EPIGENETICS", "1Z4R", "A", "KAT2A", 163, 1.74, 0, {"kind": "het_ch", "chain": "A", "resnames": ["ACO"]},
     "3f708abb214747d2cd1f60cda779387670f36bc108ec2bfbb086e8889c476b70"),
    ("EPIGENETICS", "3CLZ", "A", "UHRF1", 204, 2.20, 0, {"kind": "nucleic"},
     "f6e1af76c5d9fda342c041a4ff4a264f64197f9022d6f6d3f9ae145aaaf36c0f"),
    ("EPIGENETICS", "1O9S", "A", "SETD7", 250, 1.75, 0, {"kind": "chain_het", "chains": ["K"], "chain": "A", "resnames": ["SAH"]},
     "25c3db6dd4e5b2d13cb58ebb9f7e02d69b7fc699710fa2c7d8696f36e656f50e"),
    ("EPIGENETICS", "3GLR", "A", "SIRT3", 274, 1.80, 0, {"kind": "chain", "chains": ["B"]},
     "8583b05d98d2bf17806b4d0f3a86b5832a096b1ab1def52e64b8dd7e86912795"),
)

# Pre-fixed canonical cancer driver hotspots (AA identity verified blind against PDB SEQ before lock)
CANONICAL_HOTSPOTS: dict[str, list[tuple[int, str, str]]] = {
    "4OBE": [
        (12, "G", "oncogene_hotspot"),
        (13, "G", "oncogene_hotspot"),
        (59, "A", "oncogene_hotspot"),
        (61, "Q", "oncogene_hotspot"),
    ],
    "2OCJ": [
        (175, "R", "tsg_hotspot"),
        (245, "G", "tsg_hotspot"),
        (248, "R", "tsg_hotspot"),
        (249, "R", "tsg_hotspot"),
        (273, "R", "tsg_hotspot"),
        (282, "R", "tsg_hotspot"),
    ],
    "5VAM": [
        (600, "V", "oncogene_hotspot"),
    ],
}

GEOM_KEYS_PRIMARY = ("G_Zraw_neg", "G_dZeta12_ns", "G_Q6def_ns", "G_dualscale_ns")
GEOM_KEYS_ALL = (
    "G_Zraw_neg",
    "G_dZeta12_ns",
    "G_Q6def_ns",
    "G_dualscale_ns",
    "G_Q6_abs_fcc_ns",
    "G_Q4_ns",
    "G_CVr12_ns",
    "G_dZeta12_all",
    "G_Q6def_all",
    "G_dZeta12_ns4",
    "G_Q6def_ns4",
    "G_dZeta12_cb_ns",
    "G_Q6def_cb_ns",
)
BASE_KEYS = ("B_negZ10", "B_negZ8", "B_rmean12", "B_negRho", "B_dist_cent", "B_HSE_asym")
OUTCOME_KEYS = (
    "L_sr_elec",
    "L_sr_noelec",
    "L_mut_noelec",
    "L_mut_hf_frac",
    "L_mut_elec",
    "L_cfg_noelec",
    "L_cfg_hf_frac",
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def steinhardt_q_batch(vecs: np.ndarray, ell: int) -> np.ndarray:
    """Compute Steinhardt bond-orientational order parameter Q_ell for shape (N, k, 3)."""
    r = np.linalg.norm(vecs, axis=-1, keepdims=True)
    if np.any(r <= 1e-12):
        raise ValueError("Zero-length neighbor vector in steinhardt_q_batch")
    u = vecs / r
    theta = np.arccos(np.clip(u[..., 2], -1.0, 1.0))
    phi = np.arctan2(u[..., 1], u[..., 0])
    acc = np.zeros(vecs.shape[0], dtype=np.float64)
    for m in range(-ell, ell + 1):
        # scipy >= 1.15: sph_harm_y(n=ell, m=m, theta=polar, phi=azimuthal)
        if hasattr(sp_special, "sph_harm_y"):
            y = sp_special.sph_harm_y(ell, m, theta, phi)
        else:
            y = sp_special.sph_harm(m, ell, phi, theta)
        qlm = np.mean(y, axis=-1)
        acc += np.abs(qlm) ** 2
    return np.sqrt((4.0 * math.pi / (2 * ell + 1)) * acc)


def compute_shell_features(
    coords: np.ndarray,
    resnums: np.ndarray,
    min_sep: int,
    k: int = 12,
) -> dict[str, np.ndarray]:
    """Compute scale-normalized k-NN geometric frustration indices for a 3D point cloud."""
    n = coords.shape[0]
    if n <= k + 2 * min_sep:
        raise ValueError(f"Chain length {n} too small for k={k}, min_sep={min_sep}")
    diff = coords[None, :, :] - coords[:, None, :]  # (N, N, 3) vector i -> j
    dist = np.linalg.norm(diff, axis=-1)  # (N, N)
    sep = np.abs(resnums[None, :] - resnums[:, None])
    valid = sep >= min_sep
    np.fill_diagonal(valid, False)
    if np.any(valid.sum(axis=1) < k):
        raise ValueError(f"Fewer than k={k} valid neighbors for some residue at min_sep={min_sep}")

    masked_dist = np.where(valid, dist, np.inf)
    # Deterministic tie-break via mergesort on masked_dist (columns ordered by residue index)
    order = np.argsort(masked_dist, axis=1, kind="mergesort")[:, :k]
    rows = np.arange(n)[:, None]
    r_k = dist[rows, order]  # (N, k)
    v_k = diff[rows, order, :]  # (N, k, 3)
    if np.any(r_k <= 1e-8):
        raise ValueError("Coincident C-alpha/C-beta coordinates encountered")

    r_mean = np.mean(r_k, axis=1)  # (N,)
    r_std = np.std(r_k, axis=1, ddof=0)
    u = r_k / r_mean[:, None]  # scale-invariant normalized radii, mean 1.0

    # Local finite Epstein/Riesz zeta excess vs equidistant k-shell (FCC/HCP/ICO = 0)
    dzeta = np.sum(u ** (-4.0), axis=1) - float(k)
    cv_r = r_std / r_mean

    # Steinhardt Q6 and Q4 (scale- and rotation-invariant)
    q6 = steinhardt_q_batch(v_k, 6)
    q4 = steinhardt_q_batch(v_k, 4)

    # FO two-Gaussian minimax excess over normalized k-shell vs FCC k-shell (all u=1)
    log_ratios = []
    for alpha in DUALSCALE_ALPHAS:
        th_i = 1.0 + np.sum(np.exp(-math.pi * alpha * (u ** 2)), axis=1)
        th_fcc = 1.0 + float(k) * math.exp(-math.pi * alpha)
        log_ratios.append(np.log(th_i) - math.log(th_fcc))
    dualscale = np.max(np.vstack(log_ratios), axis=0)

    # Half-sphere exposure asymmetry ||(1/k) sum u_hat_ij||
    u_hat = v_k / r_k[..., None]
    hse_asym = np.linalg.norm(np.mean(u_hat, axis=1), axis=1)

    return {
        "r_mean": r_mean,
        "dzeta": dzeta,
        "cv_r": cv_r,
        "q6": q6,
        "q4": q4,
        "dualscale": dualscale,
        "hse_asym": hse_asym,
    }


def compute_all_geometry(
    ca: np.ndarray,
    cb: np.ndarray,
    resnums: np.ndarray,
    rho_r: np.ndarray,
) -> dict[str, np.ndarray]:
    """Compute all geometric indices and plain burial baselines for one chain."""
    sh_ns2 = compute_shell_features(ca, resnums, min_sep=2, k=12)
    sh_all = compute_shell_features(ca, resnums, min_sep=1, k=12)
    sh_ns4 = compute_shell_features(ca, resnums, min_sep=4, k=12)
    sh_cb2 = compute_shell_features(cb, resnums, min_sep=2, k=12)

    diff = ca[None, :, :] - ca[:, None, :]
    dist = np.linalg.norm(diff, axis=-1)
    sep = np.abs(resnums[None, :] - resnums[:, None])
    valid2 = sep >= 2
    np.fill_diagonal(valid2, False)

    safe_d = np.where(valid2, dist, np.inf)
    z_raw = np.sum(np.where(valid2, safe_d ** (-4.0), 0.0), axis=1)
    z10 = np.sum(safe_d <= 10.0, axis=1).astype(np.float64)
    z8 = np.sum(safe_d <= 8.0, axis=1).astype(np.float64)

    cent = np.mean(ca, axis=0)
    dc = np.linalg.norm(ca - cent[None, :], axis=1)
    rg = math.sqrt(float(np.mean(dc ** 2)))
    dist_cent = dc / max(rg, 1e-12)

    return {
        "G_Zraw_neg": -z_raw,
        "G_dZeta12_ns": sh_ns2["dzeta"],
        "G_Q6def_ns": 1.0 - sh_ns2["q6"],
        "G_dualscale_ns": sh_ns2["dualscale"],
        "G_Q6_abs_fcc_ns": np.abs(sh_ns2["q6"] - Q6_FCC_EXACT),
        "G_Q4_ns": sh_ns2["q4"],
        "G_CVr12_ns": sh_ns2["cv_r"],
        "G_dZeta12_all": sh_all["dzeta"],
        "G_Q6def_all": 1.0 - sh_all["q6"],
        "G_dZeta12_ns4": sh_ns4["dzeta"],
        "G_Q6def_ns4": 1.0 - sh_ns4["q6"],
        "G_dZeta12_cb_ns": sh_cb2["dzeta"],
        "G_Q6def_cb_ns": 1.0 - sh_cb2["q6"],
        "B_negZ10": -z10,
        "B_negZ8": -z8,
        "B_rmean12": sh_ns2["r_mean"],
        "B_negRho": -rho_r.astype(np.float64),
        "B_dist_cent": dist_cent,
        "B_HSE_asym": sh_ns2["hse_asym"],
        "_Z10": z10,
        "_Q6_ns": sh_ns2["q6"],
    }


def safe_spearman(x: np.ndarray, y: np.ndarray) -> float:
    mask = np.isfinite(x) & np.isfinite(y)
    if int(mask.sum()) < 5:
        return float("nan")
    xm, ym = x[mask], y[mask]
    if np.std(xm) <= 1e-15 or np.std(ym) <= 1e-15:
        return float("nan")
    return float(sp_stats.spearmanr(xm, ym).statistic)


def partial_spearman(x: np.ndarray, y: np.ndarray, covs: np.ndarray) -> float:
    """Partial Spearman correlation via SVD-safe OLS residualization of rank(x), rank(y)
    on ranked covariates (plus intercept) and optional dummy columns in `covs`."""
    mask = np.isfinite(x) & np.isfinite(y) & np.all(np.isfinite(covs), axis=1)
    if int(mask.sum()) < covs.shape[1] + 5:
        return float("nan")
    rx = sp_stats.rankdata(x[mask])
    ry = sp_stats.rankdata(y[mask])
    cm = covs[mask]
    # Design matrix with intercept
    design = np.column_stack([np.ones(cm.shape[0], dtype=np.float64), cm])
    bx, *_ = np.linalg.lstsq(design, rx, rcond=1e-10)
    by, *_ = np.linalg.lstsq(design, ry, rcond=1e-10)
    ex = rx - design @ bx
    ey = ry - design @ by
    sx, sy = float(np.std(ex)), float(np.std(ey))
    if sx <= 1e-12 or sy <= 1e-12:
        return float("nan")
    return float(np.corrcoef(ex, ey)[0, 1])


def stratified_perm_spearman(
    x: np.ndarray,
    y: np.ndarray,
    strata: np.ndarray,
    n_perm: int,
    rng: np.random.Generator,
) -> tuple[float, float, float]:
    """Within-stratum permutation test of Spearman rho (one-sided upper and two-sided)."""
    mask = np.isfinite(x) & np.isfinite(y)
    xm, ym, sm = x[mask], y[mask], strata[mask]
    obs = safe_spearman(xm, ym)
    if not math.isfinite(obs):
        return float("nan"), float("nan"), float("nan")
    rx = sp_stats.rankdata(xm)
    ry = sp_stats.rankdata(ym)
    rx = (rx - rx.mean()) / max(float(rx.std()), 1e-12)
    ry = (ry - ry.mean()) / max(float(ry.std()), 1e-12)
    n = float(len(rx))
    groups = [np.where(sm == u)[0] for u in np.unique(sm)]
    nulls = np.empty(n_perm, dtype=np.float64)
    perm_y = ry.copy()
    for b in range(n_perm):
        for idx in groups:
            if len(idx) > 1:
                perm_y[idx] = ry[rng.permutation(idx)]
        nulls[b] = float(np.dot(rx, perm_y) / n)
    p_upper = float((1 + np.sum(nulls >= obs - 1e-15)) / (n_perm + 1))
    p_two = float((1 + np.sum(np.abs(nulls) >= abs(obs) - 1e-15)) / (n_perm + 1))
    return obs, p_upper, p_two


def quartile_bins(z: np.ndarray, n_bins: int = 4) -> np.ndarray:
    ranks = sp_stats.rankdata(z, method="ordinal") - 1
    return np.floor(ranks * n_bins / len(z)).astype(np.int64)


def bootstrap_summary(vals: np.ndarray, rng: np.random.Generator, n_boot: int = N_BOOT) -> dict[str, Any]:
    v = np.asarray(vals, dtype=np.float64)
    v = v[np.isfinite(v)]
    n = len(v)
    if n == 0:
        return {"n": 0, "median": None, "mean": None, "ci95_median": [None, None], "ci95_mean": [None, None], "p_boot_two": None}
    med = float(np.median(v))
    mean = float(np.mean(v))
    idx = rng.integers(0, n, size=(n_boot, n))
    samp = v[idx]
    b_med = np.median(samp, axis=1)
    b_mean = np.mean(samp, axis=1)
    p_pos = float((1 + np.sum(b_med <= 0.0)) / (n_boot + 1))
    p_neg = float((1 + np.sum(b_med >= 0.0)) / (n_boot + 1))
    p_two = min(1.0, 2.0 * min(p_pos, p_neg))
    try:
        wilc_p = float(sp_stats.wilcoxon(v, zero_method="wilcox", alternative="two-sided").pvalue) if np.any(v != 0) else 1.0
    except Exception:
        wilc_p = float("nan")
    return {
        "n": int(n),
        "median": round(med, 6),
        "mean": round(mean, 6),
        "iqr": [round(float(np.percentile(v, 25)), 6), round(float(np.percentile(v, 75)), 6)],
        "min": round(float(np.min(v)), 6),
        "max": round(float(np.max(v)), 6),
        "ci95_median": [round(float(np.percentile(b_med, 2.5)), 6), round(float(np.percentile(b_med, 97.5)), 6)],
        "ci95_mean": [round(float(np.percentile(b_mean, 2.5)), 6), round(float(np.percentile(b_mean, 97.5)), 6)],
        "p_boot_two": round(p_two, 6),
        "p_wilcoxon_two": round(wilc_p, 6) if math.isfinite(wilc_p) else None,
        "n_gt_0": int(np.sum(v > 0.0)),
        "n_ge_030": int(np.sum(v >= MEMO_KILL_RHO)),
        "n_abs_ge_030": int(np.sum(np.abs(v) >= MEMO_KILL_RHO)),
    }


def paired_abs_compare(
    a_vals: np.ndarray,
    b_vals: np.ndarray,
    ids: list[str],
    rng: np.random.Generator,
) -> dict[str, Any]:
    """Compare |a_i| - |b_i| across paired proteins via 10,000-draw paired bootstrap."""
    diff = np.abs(a_vals) - np.abs(b_vals)
    s = bootstrap_summary(diff, rng)
    worst_i = int(np.argmin(diff))
    best_i = int(np.argmax(diff))
    wins = int(np.sum(diff > 0.0))
    return {
        **s,
        "wins": wins,
        "complement_losses_or_ties": int(len(diff) - wins),
        "worst_protein": ids[worst_i],
        "worst_delta": round(float(diff[worst_i]), 6),
        "best_protein": ids[best_i],
        "best_delta": round(float(diff[best_i]), 6),
    }


def z_matched_site_contrast(
    values: np.ndarray,
    is_site: np.ndarray,
    z10: np.ndarray,
    n_perm: int,
    rng: np.random.Generator,
    tol: int = 2,
) -> dict[str, Any]:
    """Contrast site vs non-site residues raw AND within Z_10-matched control pools (|dZ| <= tol)."""
    site_idx = np.where(is_site & np.isfinite(values))[0]
    bg_idx = np.where((~is_site) & np.isfinite(values))[0]
    if len(site_idx) == 0 or len(bg_idx) == 0:
        return {"n_site": 0, "n_bg": int(len(bg_idx)), "raw_delta": None, "matched_delta": None, "p_matched_two": None}
    site_mean = float(np.mean(values[site_idx]))
    raw_delta = site_mean - float(np.mean(values[bg_idx]))
    pools = []
    for si in site_idx:
        zi = z10[si]
        cand = bg_idx[np.abs(z10[bg_idx] - zi) <= tol]
        if len(cand) == 0:
            # Expand strictly to closest Z_10 non-site residues (at least 3 if available)
            d = np.abs(z10[bg_idx] - zi)
            ord_c = np.argsort(d, kind="mergesort")
            cand = bg_idx[ord_c[: min(3, len(ord_c))]]
        pools.append(cand)
    null_means = np.empty(n_perm, dtype=np.float64)
    for b in range(n_perm):
        drawn = [values[p[rng.integers(0, len(p))]] for p in pools]
        null_means[b] = float(np.mean(drawn))
    matched_bg_mean = float(np.mean(null_means))
    matched_delta = site_mean - matched_bg_mean
    centered = null_means - matched_bg_mean
    p_upper = float((1 + np.sum(centered >= matched_delta - 1e-15)) / (n_perm + 1))
    p_two = float((1 + np.sum(np.abs(centered) >= abs(matched_delta) - 1e-15)) / (n_perm + 1))
    return {
        "n_site": int(len(site_idx)),
        "n_bg": int(len(bg_idx)),
        "site_mean": round(site_mean, 6),
        "raw_delta": round(raw_delta, 6),
        "matched_bg_mean": round(matched_bg_mean, 6),
        "matched_delta": round(matched_delta, 6),
        "p_matched_upper": round(p_upper, 6),
        "p_matched_two": round(p_two, 6),
    }


def aa_onehot(seq: str) -> np.ndarray:
    mat = np.zeros((len(seq), len(STD_AA) - 1), dtype=np.float64)
    idx_map = {a: k for k, a in enumerate(STD_AA[:-1])}
    for i, ch in enumerate(seq):
        if ch in idx_map:
            mat[i, idx_map[ch]] = 1.0
    return mat


def rank_cols(cols: list[np.ndarray]) -> np.ndarray:
    return np.column_stack([sp_stats.rankdata(c) for c in cols])


def aggregate_contact_frustration(
    mat: np.ndarray,
    dist_cb: np.ndarray,
    min_sep: int = 2,
    r_cut: float = 9.5,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Per-residue mean frustration load (-FI), HF contact fraction (FI < -1.0), and contact count."""
    n = mat.shape[0]
    idx = np.arange(n)
    sep = np.abs(idx[None, :] - idx[:, None])
    mask = (sep >= min_sep) & (dist_cb <= r_cut) & np.isfinite(mat)
    np.fill_diagonal(mask, False)
    load = np.full(n, np.nan, dtype=np.float64)
    hf_frac = np.full(n, np.nan, dtype=np.float64)
    counts = np.zeros(n, dtype=np.int64)
    for i in range(n):
        js = np.where(mask[i])[0]
        counts[i] = len(js)
        if len(js) > 0:
            vals = mat[i, js]
            load[i] = -float(np.mean(vals))
            hf_frac[i] = float(np.mean(vals < -1.0))
    return load, hf_frac, counts


def evaluate_claim_verdicts(summary: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Pure, deterministic verdict engine mapping numeric summaries to registered verdicts."""
    verdicts: dict[str, dict[str, Any]] = {}

    # H0a: input SHA-256 & completeness
    h0a_ok = bool(summary["preflight"]["all_30_sha_ok"] and summary["preflight"]["all_30_complete_ok"] and summary["preflight"]["total_residues"] == 4375)
    verdicts["H0a"] = {
        "verdict": "CONFIRMED" if h0a_ok else "REFUTED",
        "rationale": f"30/30 SHA-256={summary['preflight']['all_30_sha_ok']}, complete={summary['preflight']['all_30_complete_ok']}, N={summary['preflight']['total_residues']}.",
    }

    # H0b: AWSEM native energy strictly lower than all 50 shuffled decoys & canonical FI shares
    h0b_d = summary["h0_oracle"]
    h0b_ok = bool(
        h0b_d["n_native_lower_than_all_shuf"] == 30
        and 0.05 <= h0b_d["median_sr_hf_frac"] <= 0.25
        and 0.20 <= h0b_d["median_sr_mf_frac"] <= 0.60
    )
    verdicts["H0b"] = {
        "verdict": "CONFIRMED" if h0b_ok else "NOT CONFIRMED",
        "rationale": (
            f"native<all_50_shuf={h0b_d['n_native_lower_than_all_shuf']}/30, "
            f"median_sr_hf={h0b_d['median_sr_hf_frac']:.4f}, median_sr_mf={h0b_d['median_sr_mf_frac']:.4f}."
        ),
    }

    # H1a..H1d: memo's literal kill criterion (median raw Spearman rho >= +0.30 vs L_sr_elec)
    def judge_h1(stats_obj: dict[str, Any], label: str) -> dict[str, Any]:
        med = stats_obj["median"]
        lo, hi = stats_obj["ci95_median"]
        pw = stats_obj["p_wilcoxon_two"]
        if med is None or lo is None or hi is None or pw is None:
            return {"verdict": "INCONCLUSIVE", "rationale": f"{label}: missing statistic."}
        if med >= MEMO_KILL_RHO and lo > 0.0 and pw < 0.01:
            return {
                "verdict": "CONFIRMED",
                "rationale": f"{label}: median rho={med:+.4f} >= +{MEMO_KILL_RHO:.2f}, 95% CI [{lo:+.4f}, {hi:+.4f}], Wilcoxon p={pw:.6g}.",
            }
        if med <= -MEMO_KILL_RHO and hi < 0.0 and pw < 0.01:
            return {
                "verdict": "REFUTED",
                "rationale": f"{label}: opposite sign median rho={med:+.4f} <= -{MEMO_KILL_RHO:.2f}, 95% CI [{lo:+.4f}, {hi:+.4f}].",
            }
        return {
            "verdict": "NOT CONFIRMED",
            "rationale": f"{label}: memo kill criterion (< +{MEMO_KILL_RHO:.2f}) fired; median rho={med:+.4f}, 95% CI [{lo:+.4f}, {hi:+.4f}], Wilcoxon p={pw:.6g}.",
        }

    raw_sr = summary["raw_spearman"]["L_sr_elec"]
    verdicts["H1a"] = judge_h1(raw_sr["G_Zraw_neg"], "G_Zraw_neg (unscaled) vs L_sr_elec")
    verdicts["H1b"] = judge_h1(raw_sr["G_dZeta12_ns"], "G_dZeta12_ns (primary) vs L_sr_elec")
    verdicts["H1c"] = judge_h1(raw_sr["G_Q6def_ns"], "G_Q6def_ns (primary) vs L_sr_elec")
    verdicts["H1d"] = judge_h1(raw_sr["G_dualscale_ns"], "G_dualscale_ns vs L_sr_elec")

    # H2a: Does either primary scale-normalized index beat best plain C-alpha burial baseline?
    cmp_best = summary["h2_vs_baseline"]["vs_best_ca_baseline_L_sr_elec"]
    best_name = summary["h2_vs_baseline"]["best_ca_baseline_L_sr_elec"]
    beats = []
    for gk in ("G_dZeta12_ns", "G_Q6def_ns"):
        c = cmp_best[gk]
        if c["median"] is not None and c["median"] > 0.0 and c["ci95_median"][0] > 0.0:
            beats.append(gk)
    dz_c = cmp_best["G_dZeta12_ns"]
    q6_c = cmp_best["G_Q6def_ns"]
    if beats:
        h2a_v = "CONFIRMED"
    elif (dz_c["ci95_median"][1] < 0.0) and (q6_c["ci95_median"][1] < 0.0):
        h2a_v = "REFUTED"
    else:
        h2a_v = "NOT CONFIRMED"
    verdicts["H2a"] = {
        "verdict": h2a_v,
        "rationale": (
            f"Best plain CA baseline={best_name}; "
            f"dZeta12_ns delta |rho|={dz_c['median']:+.4f} CI [{dz_c['ci95_median'][0]:+.4f},{dz_c['ci95_median'][1]:+.4f}] ({dz_c['wins']}/30 wins); "
            f"Q6def_ns delta |rho|={q6_c['median']:+.4f} CI [{q6_c['ci95_median'][0]:+.4f},{q6_c['ci95_median'][1]:+.4f}] ({q6_c['wins']}/30 wins)."
        ),
    }

    # H2b: Burial-residualized partial Spearman (full 5 covariates) >= +0.15 for either primary index
    p_full = summary["partial_spearman_full"]["L_sr_elec"]
    dz_p = p_full["G_dZeta12_ns"]
    q6_p = p_full["G_Q6def_ns"]
    if (dz_p["median"] >= PARTIAL_KILL_RHO and dz_p["ci95_median"][0] > 0.0) or (
        q6_p["median"] >= PARTIAL_KILL_RHO and q6_p["ci95_median"][0] > 0.0
    ):
        h2b_v = "CONFIRMED"
    elif (dz_p["median"] <= -PARTIAL_KILL_RHO and dz_p["ci95_median"][1] < 0.0) or (
        q6_p["median"] <= -PARTIAL_KILL_RHO and q6_p["ci95_median"][1] < 0.0
    ):
        h2b_v = "REFUTED"
    else:
        h2b_v = "NOT CONFIRMED"
    verdicts["H2b"] = {
        "verdict": h2b_v,
        "rationale": (
            f"Partial rho | 5 burial covariates (gate >= +{PARTIAL_KILL_RHO:.2f}): "
            f"dZeta12_ns={dz_p['median']:+.4f} CI [{dz_p['ci95_median'][0]:+.4f},{dz_p['ci95_median'][1]:+.4f}]; "
            f"Q6def_ns={q6_p['median']:+.4f} CI [{q6_p['ci95_median'][0]:+.4f},{q6_p['ci95_median'][1]:+.4f}]."
        ),
    }

    # H3: Evolutionary specificity — native |rho| strictly exceeds 50-shuffle decoy |rho|
    h3d = summary["h3_shuffle"]["L_sr_elec"]
    dz_s = h3d["G_dZeta12_ns"]["delta_native_minus_shuf"]
    q6_s = h3d["G_Q6def_ns"]["delta_native_minus_shuf"]
    zr_s = h3d["G_Zraw_neg"]["delta_native_minus_shuf"]
    if (dz_s["median"] > 0.05 and dz_s["ci95_median"][0] > 0.0) or (
        q6_s["median"] > 0.05 and q6_s["ci95_median"][0] > 0.0
    ):
        h3_v = "CONFIRMED"
    elif (dz_s["ci95_median"][1] < 0.0) and (q6_s["ci95_median"][1] < 0.0):
        h3_v = "REFUTED"
    else:
        h3_v = "NOT CONFIRMED"
    verdicts["H3"] = {
        "verdict": h3_v,
        "rationale": (
            f"Native minus 50-shuffle rho (L_sr_elec): dZeta12_ns={dz_s['median']:+.4f} "
            f"CI [{dz_s['ci95_median'][0]:+.4f},{dz_s['ci95_median'][1]:+.4f}]; "
            f"Q6def_ns={q6_s['median']:+.4f} CI [{q6_s['ci95_median'][0]:+.4f},{q6_s['ci95_median'][1]:+.4f}]; "
            f"Zraw_neg={zr_s['median']:+.4f}."
        ),
    }

    # H4: Flavor sensitivity — does configurational frustration exceed single-residue & mutational for primary indices?
    h4d = summary["h4_flavors"]
    cfg_dz = h4d["cfg_minus_sr_abs"]["G_dZeta12_ns"]
    cfg_q6 = h4d["cfg_minus_sr_abs"]["G_Q6def_ns"]
    if (cfg_dz["median"] > 0.05 and cfg_dz["ci95_median"][0] > 0.0) or (
        cfg_q6["median"] > 0.05 and cfg_q6["ci95_median"][0] > 0.0
    ):
        h4_v = "CONFIRMED"
    elif (cfg_dz["ci95_median"][1] < -0.05) and (cfg_q6["ci95_median"][1] < -0.05):
        h4_v = "REFUTED"
    else:
        h4_v = "NOT CONFIRMED"
    verdicts["H4"] = {
        "verdict": h4_v,
        "rationale": (
            f"|rho(cfg)| - |rho(sr_elec)|: dZeta12_ns={cfg_dz['median']:+.4f} "
            f"CI [{cfg_dz['ci95_median'][0]:+.4f},{cfg_dz['ci95_median'][1]:+.4f}]; "
            f"Q6def_ns={cfg_q6['median']:+.4f} CI [{cfg_q6['ci95_median'][0]:+.4f},{cfg_q6['ci95_median'][1]:+.4f}]."
        ),
    }

    # H5: Stratum difference (CLASSIC vs ONCOLOGY vs EPIGENETICS, Kruskal-Wallis on primary rhos & L_sr_elec)
    h5d = summary["h5_strata"]
    min_kw_p = min(
        h5d["kw_tests"]["rho_G_dZeta12_ns_L_sr_elec"]["p"],
        h5d["kw_tests"]["rho_G_Q6def_ns_L_sr_elec"]["p"],
        h5d["kw_tests"]["mean_L_sr_elec"]["p"],
        h5d["kw_tests"]["mean_hf_mut_frac"]["p"],
    )
    if min_kw_p < 0.01:
        h5_v = "CONFIRMED"
    else:
        h5_v = "NOT CONFIRMED"
    verdicts["H5"] = {
        "verdict": h5_v,
        "rationale": (
            f"Kruskal-Wallis p (n=10/10/10, gate p<0.01): "
            f"rho_dZeta={h5d['kw_tests']['rho_G_dZeta12_ns_L_sr_elec']['p']:.4g}, "
            f"rho_Q6={h5d['kw_tests']['rho_G_Q6def_ns_L_sr_elec']['p']:.4g}, "
            f"mean_L_sr={h5d['kw_tests']['mean_L_sr_elec']['p']:.4g}, "
            f"hf_mut={h5d['kw_tests']['mean_hf_mut_frac']['p']:.4g}."
        ),
    }

    # H6a: Co-crystallized binding sites (17 complexes) vs Z_10-matched controls
    h6a_d = summary["h6_sites"]["h6a_complex_summary"]
    h6a_sr = h6a_d["L_sr_elec"]["matched_delta_boot"]
    h6a_dz = h6a_d["G_dZeta12_ns"]["matched_delta_boot"]
    h6a_q6 = h6a_d["G_Q6def_ns"]["matched_delta_boot"]
    geom_pass = (h6a_dz["median"] > 0.0 and h6a_dz["ci95_median"][0] > 0.0) or (
        h6a_q6["median"] > 0.0 and h6a_q6["ci95_median"][0] > 0.0
    )
    geom_neg = (h6a_dz["ci95_median"][1] < 0.0) and (h6a_q6["ci95_median"][1] < 0.0)
    if geom_pass and h6a_sr["median"] > 0.0 and h6a_sr["ci95_median"][0] > 0.0:
        h6a_v = "CONFIRMED"
    elif geom_neg:
        h6a_v = "REFUTED"
    else:
        h6a_v = "NOT CONFIRMED"
    verdicts["H6a"] = {
        "verdict": h6a_v,
        "rationale": (
            f"17 complexes (Z10-matched delta, site - bg): "
            f"L_sr_elec={h6a_sr['median']:+.4f} CI [{h6a_sr['ci95_median'][0]:+.4f},{h6a_sr['ci95_median'][1]:+.4f}]; "
            f"dZeta12_ns={h6a_dz['median']:+.4f} CI [{h6a_dz['ci95_median'][0]:+.4f},{h6a_dz['ci95_median'][1]:+.4f}]; "
            f"Q6def_ns={h6a_q6['median']:+.4f} CI [{h6a_q6['ci95_median'][0]:+.4f},{h6a_q6['ci95_median'][1]:+.4f}]."
        ),
    }

    # H6b: Canonical driver hotspots (11 sites across KRAS, TP53, BRAF; small-n secondary)
    h6b_d = summary["h6_sites"]["h6b_pooled_z_matched"]
    n_hot = h6b_d["n_hotspots_total"]
    if n_hot < 10:
        h6b_v = "INCONCLUSIVE"
    else:
        sr_m = h6b_d["L_sr_elec"]
        dz_m = h6b_d["G_dZeta12_ns"]
        q6_m = h6b_d["G_Q6def_ns"]
        if (dz_m["delta"] > 0.0 and dz_m["p_two"] < 0.01) or (q6_m["delta"] > 0.0 and q6_m["p_two"] < 0.01):
            h6b_v = "CONFIRMED"
        elif (dz_m["delta"] < 0.0 and dz_m["p_two"] < 0.01) and (q6_m["delta"] < 0.0 and q6_m["p_two"] < 0.01):
            h6b_v = "REFUTED"
        else:
            h6b_v = "NOT CONFIRMED"
    verdicts["H6b"] = {
        "verdict": h6b_v,
        "rationale": (
            f"n={n_hot} canonical hotspots (KRAS/TP53/BRAF, within-chain z-scored, Z10-matched): "
            f"L_sr_elec={h6b_d['L_sr_elec']['delta']:+.4f} (p={h6b_d['L_sr_elec']['p_two']:.4g}), "
            f"dZeta12_ns={h6b_d['G_dZeta12_ns']['delta']:+.4f} (p={h6b_d['G_dZeta12_ns']['p_two']:.4g}), "
            f"Q6def_ns={h6b_d['G_Q6def_ns']['delta']:+.4f} (p={h6b_d['G_Q6def_ns']['p_two']:.4g})."
        ),
    }

    for cid in CLAIM_IDS:
        assert cid in verdicts, f"Missing claim {cid}"
        assert verdicts[cid]["verdict"] in VALID_VERDICTS, f"Invalid verdict {verdicts[cid]}"
    return verdicts


def _fmt(v: float | None, nd: int = 4, signed: bool = True) -> str:
    if v is None or (isinstance(v, float) and not math.isfinite(v)):
        return "NA"
    return f"{v:+.{nd}f}" if signed else f"{v:.{nd}f}"


def _fmt_p(v: float | None) -> str:
    if v is None or (isinstance(v, float) and not math.isfinite(v)):
        return "NA"
    if v < 1e-3:
        return f"{v:.2e}"
    return f"{v:.4f}"


def build_facts_markdown(res: dict[str, Any]) -> str:
    """Deterministically build the complete facts Markdown strictly from the saved JSON."""
    meta = res["meta"]
    pre = res["preflight"]
    h0 = res["h0_oracle"]
    verdicts = res["verdicts"]
    counts_v = {k: sum(1 for cid in CLAIM_IDS if verdicts[cid]["verdict"] == k) for k in VALID_VERDICTS}

    dz_raw = res["raw_spearman"]["L_sr_elec"]["G_dZeta12_ns"]
    q6_raw = res["raw_spearman"]["L_sr_elec"]["G_Q6def_ns"]
    zr_raw = res["raw_spearman"]["L_sr_elec"]["G_Zraw_neg"]
    ds_raw = res["raw_spearman"]["L_sr_elec"]["G_dualscale_ns"]
    best_ca = res["h2_vs_baseline"]["best_ca_baseline_L_sr_elec"]
    best_ca_stat = res["raw_spearman"]["L_sr_elec"][best_ca]
    dz_pf = res["partial_spearman_full"]["L_sr_elec"]["G_dZeta12_ns"]
    q6_pf = res["partial_spearman_full"]["L_sr_elec"]["G_Q6def_ns"]
    dz_aa = res["partial_spearman_full_aa"]["L_sr_elec"]["G_dZeta12_ns"]
    q6_aa = res["partial_spearman_full_aa"]["L_sr_elec"]["G_Q6def_ns"]

    lines: list[str] = [
        "# Loop 12 Facts — Testing the Frustrated-Optimality to Protein Local-Frustration Bridge (30 PDB Structures)",
        "",
        "not human-checked",
        f"Writer: Antigravity (Gemini) | Date: {meta['date']} | Script version: `{meta['script_version']}`",
        "Research only; no clinical, diagnostic, prognostic, or therapeutic claim.",
        "> **Feedback read:** REV-2026-12-14-07 — changed: 100% programmatic JSON-to-Markdown generation with byte-for-byte parity check, plain burial baselines as null (`H2a`), burial + AA-identity partial correlations (`H2b`), 50-draw shuffled-sequence evolutionary control (`H3`), and objective co-crystallized `<= 4.0 A` binding-site `Z_10`-matched permutation (`H6a`); not changed: memo kill criterion `rho >= 0.30` and single-run zero-peeking lock.",
        "",
        f"Across `{pre['n_proteins']}` high-resolution X-ray PDB chains (`{pre['total_residues']}` residues; `10` classic, `10` human oncology, `10` human epigenetic), the memo's `rho >= 0.30` gate gives `{verdicts['H1b']['verdict']}` for scale-normalized finite zeta `G_dZeta12_ns` (median `{_fmt(dz_raw['median'])}`, 95% CI `[{_fmt(dz_raw['ci95_median'][0])}, {_fmt(dz_raw['ci95_median'][1])}]`) and `{verdicts['H1c']['verdict']}` for Steinhardt `G_Q6def_ns` (median `{_fmt(q6_raw['median'])}`, 95% CI `[{_fmt(q6_raw['ci95_median'][0])}, {_fmt(q6_raw['ci95_median'][1])}]`) against default AWSEM-2015 `L_sr_elec` (`-FI_sr`). Plain C-alpha burial baseline `{best_ca}` achieves median `{_fmt(best_ca_stat['median'])}`; after adjusting for 5 burial covariates, partial `rho` is `{_fmt(dz_pf['median'])}` (`G_dZeta12_ns`) and `{_fmt(q6_pf['median'])}` (`G_Q6def_ns`), and after adding 19 AA-identity dummies, `{_fmt(dz_aa['median'])}` and `{_fmt(q6_aa['median'])}`.",
        "",
        "## Provenance & Epistemic Notice",
        f"- **Frozen script:** `sim/frustrated_protein_geometry_replay.py` (SHA-256 `{meta['script_sha256']}`).",
        f"- **Oracle:** `frustratometer` `{meta['frustratometer_version']}` (AWSEM-2015, Parra et al., *NAR* 2016, `doi:10.1093/nar/gkw304`), `burial_in_context=False` (isolated single chain), `numpy` `{meta['numpy_version']}`, `scipy` `{meta['scipy_version']}`.",
        "- **Sign convention:** `L = -FI` so **higher = more energetically frustrated** (AWSEM native convention: `FI < -1.0` highly frustrated, `FI >= +0.55` [sr] or `> +0.78` [mut/cfg] minimally frustrated). Geometric indices are oriented so **higher = more non-compact / distorted**.",
        "- **Cross-repo provenance (Tier C/X finite-cloud adaptations, not lattice theorems):** `SocrateAI-Scientific-FrustratedOptimality@35144c80fd24` (`epstein.rs`, `frustration.rs`, `F18_beyond_lattices`) and `SocrateAI-Scientific-FrustratedMatter@1e6c44f3f5fb` (`docs/DICTIONARY.md`). Neither repository contained a 3D finite C-alpha point-cloud index prior to this script; `G_dZeta12_ns`, `G_Q6def_ns`, `G_dualscale_ns`, and `G_Zraw_neg` are explicit finite-cloud adaptations.",
        "- **Prior art (no novelty claimed on cancer/nucleosome frustration):** Bryngelson & Wolynes (*PNAS* 1987, `10.1073/pnas.84.21.7524`); Ferreiro et al. (*PNAS* 2007, `10.1073/pnas.0709915104`; *Q. Rev. Biophys.* 2014, `10.1017/s0033583514000092`); Parra et al. (*NAR* 2016, `10.1093/nar/gkw304`, Fig. 1 nucleosome `4Z66`); Kumar, Clarke & Gerstein (*NAR* 2016, PMID `27915290`, `10.1093/nar/gkw927`, pan-cancer TSG core vs oncogene surface frustration); Steinhardt et al. (*PRB* 1983, `10.1103/physrevb.28.784`); prior internal `AureliaDB` null `D154` (planar $A_2$/Riesz `s=4` on 8 HER2+ breast cancer donors, `0/24` cells `q_BH < 0.05`, `delta R^2 = -0.00230`).",
        f"- **Calibration exclusions:** `4ZKQ` (800-residue dense-meshgrid RAM check) and `1UBQ` (sign-convention sanity check) were excluded from the 30-protein target panel.",
        f"- **Verdict tally (`13` claims):** `{counts_v['CONFIRMED']}` CONFIRMED, `{counts_v['NOT CONFIRMED']}` NOT CONFIRMED, `{counts_v['REFUTED']}` REFUTED, `{counts_v['INCONCLUSIVE']}` INCONCLUSIVE.",
        f"- **Runtime:** `{meta['runtime_seconds']:.1f} s` on CPU; `0` parse/SHA-256 errors; seeds: perm `{SEED_PERM}`, boot `{SEED_BOOT}`, shuf `{SEED_SHUF}`, cfg `{SEED_CFG_BASE}`.",
        "",
        "## Pre-Registered Verdicts (`H0a`–`H6b`)",
        "",
        "| Claim | Verdict | Summary Rationale |",
        "| :--- | :--- | :--- |",
    ]
    for cid in CLAIM_IDS:
        lines.append(f"| `{cid}` | **{verdicts[cid]['verdict']}** | {verdicts[cid]['rationale']} |")

    lines.extend([
        "",
        "## H0 — Preflight & AWSEM Oracle Calibration",
        f"- `30/30` pinned SHA-256 matches: `{pre['all_30_sha_ok']}`; `30/30` exact `N_seq == N_CA == N_CB` standard-20-AA completeness: `{pre['all_30_complete_ok']}`; total residues: `{pre['total_residues']}` (range `{pre['min_n']}–{pre['max_n']}`, median `{pre['median_n']:.1f}`).",
        f"- Native AWSEM energy strictly lower than all `{N_SHUF_SR}` composition-preserving shuffled-sequence decoys: **`{h0['n_native_lower_than_all_shuf']}/30`** (median native energy `{h0['median_native_energy']:.1f}` vs shuffled median `{h0['median_shuf_energy']:.1f}`; median folding Z-score `{h0['median_energy_z']:.2f}`).",
        f"- Canonical single-residue (`k_elec=17.3636`) class fractions across 30 chains: median highly frustrated (`FI < -1.0`) **`{h0['median_sr_hf_frac']*100:.2f}%`**, median minimally frustrated (`FI >= 0.55`) **`{h0['median_sr_mf_frac']*100:.2f}%`**.",
        f"- Canonical mutational (`k_elec=0`, `|i-j|>=2`, `r<=9.5 A`) class fractions: median highly frustrated (`FI < -1.0`) **`{h0['median_mut_hf_frac']*100:.2f}%`**, median minimally frustrated (`FI > 0.78`) **`{h0['median_mut_mf_frac']*100:.2f}%`**.",
        f"- Wrong-object coordinate-shuffle control (`{N_SHUF_COORD}` draws/protein, `G_dZeta12_ns` & `G_Zraw_neg` vs `L_sr_elec`): median mean-null `rho` = `{_fmt(res['h3_shuffle']['wrong_object_median']['G_dZeta12_ns'])}` (`G_dZeta12_ns`), `{_fmt(res['h3_shuffle']['wrong_object_median']['G_Q6def_ns'])}` (`G_Q6def_ns`), `{_fmt(res['h3_shuffle']['wrong_object_median']['G_Zraw_neg'])}` (`G_Zraw_neg`).",
        "",
        "## H1 — Raw Within-Protein Spearman Correlation vs `L_sr_elec` (n = 30 Proteins)",
        "",
        "| Feature | Role | Median rho | 95% Boot CI | IQR | `>= +0.30` | `> 0` | Wilcoxon p |",
        "| :--- | :--- | ---: | :--- | :--- | ---: | ---: | ---: |",
    ])
    role_map = {
        "G_Zraw_neg": "Unscaled zeta (density-entangled)",
        "G_dZeta12_ns": "Primary FO finite zeta (`|d|>=2`)",
        "G_Q6def_ns": "Primary Steinhardt `1-Q6` (`|d|>=2`)",
        "G_dualscale_ns": "Secondary FO dual-scale (`|d|>=2`)",
        "G_Q6_abs_fcc_ns": "Sensitivity `|Q6 - Q6_FCC|`",
        "G_Q4_ns": "Sensitivity Steinhardt `Q4`",
        "G_CVr12_ns": "Sensitivity `CV(r_12)`",
        "G_dZeta12_all": "Sensitivity finite zeta (`|d|>=1`)",
        "G_Q6def_all": "Sensitivity `1-Q6` (`|d|>=1`)",
        "G_dZeta12_ns4": "Sensitivity tertiary zeta (`|d|>=4`)",
        "G_Q6def_ns4": "Sensitivity tertiary `1-Q6` (`|d|>=4`)",
        "G_dZeta12_cb_ns": "Sensitivity C-beta zeta (`|d|>=2`)",
        "G_Q6def_cb_ns": "Sensitivity C-beta `1-Q6` (`|d|>=2`)",
        "B_negZ10": "Baseline `-Z_10` (CA coord 10 A)",
        "B_negZ8": "Baseline `-Z_8` (CA coord 8 A)",
        "B_rmean12": "Baseline `r_mean_12`",
        "B_negRho": "Baseline `-AWSEM rho_r`",
        "B_dist_cent": "Baseline `dist_centroid / Rg`",
        "B_HSE_asym": "Baseline half-sphere asymmetry",
    }
    for feat in GEOM_KEYS_ALL + BASE_KEYS:
        st = res["raw_spearman"]["L_sr_elec"][feat]
        lines.append(
            f"| `{feat}` | {role_map[feat]} | `{_fmt(st['median'])}` | `[{_fmt(st['ci95_median'][0])}, {_fmt(st['ci95_median'][1])}]` | "
            f"`[{_fmt(st['iqr'][0])}, {_fmt(st['iqr'][1])}]` | `{st['n_ge_030']}/30` | `{st['n_gt_0']}/30` | `{_fmt_p(st['p_wilcoxon_two'])}` |"
        )

    lines.extend([
        "",
        "## H2 — Plain Burial Baseline Comparison & Partial Correlations",
        f"- **H2a best plain C-alpha baseline (`L_sr_elec`):** `{best_ca}` (median `{_fmt(best_ca_stat['median'])}`; best including AWSEM `rho_r`: `{res['h2_vs_baseline']['best_all_baseline_L_sr_elec']}`).",
        "",
        "| Geometry Index | `|rho_G| - |rho_bestCA|` Median | 95% Boot CI | Wins / 30 (Complement) | Worst Protein (Delta) | `|rho_G| - |rho_negRho|` Median |",
        "| :--- | ---: | :--- | :--- | :--- | ---: |",
    ])
    for gk in GEOM_KEYS_PRIMARY:
        c = res["h2_vs_baseline"]["vs_best_ca_baseline_L_sr_elec"][gk]
        cr = res["h2_vs_baseline"]["vs_negRho_L_sr_elec"][gk]
        lines.append(
            f"| `{gk}` | `{_fmt(c['median'])}` | `[{_fmt(c['ci95_median'][0])}, {_fmt(c['ci95_median'][1])}]` | "
            f"`{c['wins']}/30` (`{c['complement_losses_or_ties']}/30`) | `{c['worst_protein']}` (`{_fmt(c['worst_delta'])}`) | `{_fmt(cr['median'])}` |"
        )

    lines.extend([
        "",
        "### H2b — Partial Spearman `rho` (`L_sr_elec`, `L_mut_noelec`, `L_cfg_noelec`)",
        "",
        "| Outcome | Index | Raw Median | Partial (4 CA burial) | Partial (5 burial + `rho_r`) | 95% CI (5 cov) | Partial (5 burial + 19 AA) | `Z10`-quart perm `p<0.05` (two-sided) |",
        "| :--- | :--- | ---: | ---: | ---: | :--- | ---: | ---: |",
    ])
    for outk in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec", "L_cfg_noelec"):
        for gk in GEOM_KEYS_PRIMARY:
            sr_r = res["raw_spearman"][outk][gk]["median"]
            p4 = res["partial_spearman_ca4"][outk][gk]["median"]
            p5 = res["partial_spearman_full"][outk][gk]
            paa = res["partial_spearman_full_aa"][outk][gk]["median"]
            n_sig = res["stratified_perm"].get(outk, {}).get(gk, {}).get("n_p_two_lt_005", None)
            sig_s = f"`{n_sig}/30`" if n_sig is not None else "—"
            lines.append(
                f"| `{outk}` | `{gk}` | `{_fmt(sr_r)}` | `{_fmt(p4)}` | `{_fmt(p5['median'])}` | "
                f"`[{_fmt(p5['ci95_median'][0])}, {_fmt(p5['ci95_median'][1])}]` | `{_fmt(paa)}` | {sig_s} |"
            )

    lines.extend([
        "",
        "## H3 — Evolutionary Specificity (Shuffled-Sequence Decoys on Identical 3D Fold)",
        "",
        "| Outcome | Feature | Native Median `rho` | Shuffled Mean Median `rho` | Native − Shuffled (95% Boot CI) | Native > Shuffled |",
        "| :--- | :--- | ---: | ---: | :--- | ---: |",
    ])
    for outk in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec"):
        for fk in ("G_Zraw_neg", "G_dZeta12_ns", "G_Q6def_ns", "G_dualscale_ns", "B_negZ10", "B_negRho"):
            d = res["h3_shuffle"][outk][fk]
            dl = d["delta_native_minus_shuf"]
            lines.append(
                f"| `{outk}` | `{fk}` | `{_fmt(d['native_median'])}` | `{_fmt(d['shuf_median'])}` | "
                f"`{_fmt(dl['median'])}` (`[{_fmt(dl['ci95_median'][0])}, {_fmt(dl['ci95_median'][1])}]`) | `{dl['n_gt_0']}/30` |"
            )

    lines.extend([
        "",
        "## H4 — Frustratometer Flavor & Electrostatics Matrix (Median Raw Spearman `rho`)",
        "",
        "| Feature | `L_sr_elec` | `L_sr_noelec` | `L_mut_noelec` | `L_mut_hf_frac` | `L_mut_elec` | `L_cfg_noelec` | `L_cfg_hf_frac` |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ])
    for fk in ("G_Zraw_neg", "G_dZeta12_ns", "G_Q6def_ns", "G_dualscale_ns", "G_dZeta12_all", "G_Q6def_all", "G_dZeta12_ns4", "G_Q6def_ns4", "B_negZ10", "B_negRho", "B_HSE_asym"):
        vals_s = " | ".join(f"`{_fmt(res['raw_spearman'][ok][fk]['median'])}`" for ok in OUTCOME_KEYS)
        lines.append(f"| `{fk}` | {vals_s} |")

    lines.extend([
        "",
        "## H5 — Stratum Comparison (`CLASSIC` vs `ONCOLOGY` vs `EPIGENETICS`, `n = 10` each)",
        "",
        "| Metric | `CLASSIC` median | `ONCOLOGY` median | `EPIGENETICS` median | Kruskal-Wallis H | KW p |",
        "| :--- | ---: | ---: | ---: | ---: | ---: |",
    ])
    for mk, label in (
        ("rho_G_dZeta12_ns_L_sr_elec", "`rho(G_dZeta12_ns, L_sr_elec)`"),
        ("rho_G_Q6def_ns_L_sr_elec", "`rho(G_Q6def_ns, L_sr_elec)`"),
        ("rho_G_Zraw_neg_L_sr_elec", "`rho(G_Zraw_neg, L_sr_elec)`"),
        ("rho_G_dZeta12_ns_L_cfg_noelec", "`rho(G_dZeta12_ns, L_cfg_noelec)`"),
        ("rho_G_Q6def_ns_L_cfg_noelec", "`rho(G_Q6def_ns, L_cfg_noelec)`"),
        ("rho_B_negZ10_L_sr_elec", "`rho(B_negZ10, L_sr_elec)`"),
        ("mean_L_sr_elec", "Mean `L_sr_elec`"),
        ("mean_sr_hf_frac", "SR highly frustrated frac (`FI<-1`)"),
        ("mean_hf_mut_frac", "Mut highly frustrated frac (`FI<-1`)"),
        ("mean_hf_cfg_frac", "Cfg highly frustrated frac (`FI<-1`)"),
    ):
        st = res["h5_strata"]["per_stratum"][mk]
        kw = res["h5_strata"]["kw_tests"][mk]
        lines.append(
            f"| {label} | `{_fmt(st['CLASSIC'])}` | `{_fmt(st['ONCOLOGY'])}` | `{_fmt(st['EPIGENETICS'])}` | `{kw['H']:.4f}` | `{_fmt_p(kw['p'])}` |"
        )

    lines.extend([
        "",
        "## H6 — Binding Sites (`H6a`, 17 Complexes) & Canonical Hotspots (`H6b`, 11 Sites)",
        "",
        "### H6a — Programmatic Co-Crystallized Binding Sites (`<= 4.0 A` heavy atom, `17` complexes, `Z_10`-matched)",
        "",
        "| Metric | Raw Median Delta (site − bg) | `Z_10`-Matched Median Delta | 95% Boot CI (matched) | Complexes `> 0` / 17 |",
        "| :--- | ---: | ---: | :--- | ---: |",
    ])
    for mk in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec", "L_cfg_noelec", "G_dZeta12_ns", "G_Q6def_ns", "G_dualscale_ns", "G_Zraw_neg", "B_negZ10"):
        d = res["h6_sites"]["h6a_complex_summary"][mk]
        rb = d["raw_delta_boot"]
        mb = d["matched_delta_boot"]
        lines.append(
            f"| `{mk}` | `{_fmt(rb['median'])}` | `{_fmt(mb['median'])}` | "
            f"`[{_fmt(mb['ci95_median'][0])}, {_fmt(mb['ci95_median'][1])}]` | `{mb['n_gt_0']}/17` |"
        )

    lines.extend([
        "",
        "### H6b — Canonical Cancer Driver Hotspots (`11` sites: `KRAS` 4, `TP53` 6, `BRAF` 1; within-chain z-scored, secondary/small-n)",
        "",
        "| Metric | Raw Mean z (11 sites) | `Z_10`-Matched Delta | Perm `p` (two-sided) | Oncogene (5: KRAS+BRAF) mean z | TSG (6: TP53) mean z |",
        "| :--- | ---: | ---: | ---: | ---: | ---: |",
    ])
    h6b = res["h6_sites"]["h6b_pooled_z_matched"]
    for mk in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec", "L_cfg_noelec", "G_dZeta12_ns", "G_Q6def_ns", "G_Zraw_neg", "B_negZ10"):
        d = h6b[mk]
        lines.append(
            f"| `{mk}` | `{_fmt(d['site_mean_z'])}` | `{_fmt(d['delta'])}` | `{_fmt_p(d['p_two'])}` | "
            f"`{_fmt(d['onco_mean_z'])}` | `{_fmt(d['tsg_mean_z'])}` |"
        )

    lines.extend([
        "",
        "## Per-Protein Summary Table (`30` PDB Chains)",
        "",
        "| Stratum | PDB | Label | N | Res (A) | Gaps | `rho(Zraw)` | `rho(dZeta12)` | `rho(Q6def)` | `rho(-Z10)` | `prho5(dZeta12)` | `prho5(Q6def)` | `rho(dZeta,cfg)` | `rho(Q6,cfg)` | SR HF% | Mut HF% |",
        "| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ])
    for row in res["per_protein"]:
        r_sr = row["raw_rho"]["L_sr_elec"]
        p_sr = row["partial_rho_full"]["L_sr_elec"]
        r_cf = row["raw_rho"]["L_cfg_noelec"]
        lines.append(
            f"| `{row['stratum'][:4]}` | `{row['pdb_id']}_{row['chain']}` | {row['label']} | {row['n']} | {row['res_A']:.2f} | {row['n_gaps']} | "
            f"`{_fmt(r_sr['G_Zraw_neg'], 3)}` | `{_fmt(r_sr['G_dZeta12_ns'], 3)}` | `{_fmt(r_sr['G_Q6def_ns'], 3)}` | "
            f"`{_fmt(r_sr['B_negZ10'], 3)}` | `{_fmt(p_sr['G_dZeta12_ns'], 3)}` | `{_fmt(p_sr['G_Q6def_ns'], 3)}` | "
            f"`{_fmt(r_cf['G_dZeta12_ns'], 3)}` | `{_fmt(r_cf['G_Q6def_ns'], 3)}` | "
            f"{row['oracle']['sr_hf_frac']*100:.1f} | {row['oracle']['mut_hf_frac']*100:.1f} |"
        )

    lines.extend([
        "",
        "## Opposite Findings, Limitations & Scope",
    ])
    for item in res["opposite_findings"]:
        lines.append(f"- {item}")
    lines.extend([
        "- **Isolated-chain evaluation (`burial_in_context=False`):** chains crystallized with partner subunits/peptides/DNA (`1LM8_V`, `4MN3_A`, `6CNP_A`, `1ZKK_A`, `3CLZ_A`, `1O9S_A`, `3GLR_A`) were scored as isolated monomers, matching standard Frustratometer unbound-interface protocol; bound-complex frustration will differ at interfaces.",
        "- **DNA/RNA/ligand absence in AWSEM:** AWSEM-2015 does not include nucleic-acid or small-molecule atoms in `rho_r` or couplings (e.g., `6CNP` MBD2 and `3CLZ` UHRF1 5mC-DNA interfaces show elevated unscreened electrostatic frustration, as in Parra et al. 2016 Fig. 1).",
        "- **One-gap oncology chains (4/30):** `4MAN_A` (BCL-2 loop deletion `27->88`), `4KSY_A` (`317->322`), `1MQ4_A` (`285->288`), and `5VAM_A` (`605->610`) each contain 1 internal missing segment. `26/30` chains (all `10/10` classic and `10/10` epigenetic) have `0` internal gaps.",
        "- **Chain-length cap (`N <= 274`):** enforced because `frustratometer 0.3.2` allocates dense `np.meshgrid(N, N, 20, 20)` tensors (`~2 GB` peak at `N = 274`). Full multi-domain enzymes (`DNMT1`, `EZH2`, `PARP1`, full nucleosome `1KX5`) were excluded and remain for a sparse/server pass.",
        "- **Finite-cloud adaptation & static X-ray snapshots:** `G_dZeta12_ns`, `G_Q6def_ns`, and `G_dualscale_ns` measure static C-alpha packing around a single crystal conformation, not dynamic conformational ensembles or allosteric two-state minimax switching (`FD-PB3`).",
        "- **Small stratum & hotspot counts:** `n = 10` per stratum (`H5`) and `n = 11` canonical hotspots across 3 chains (`H6b`) are underpowered for modest effects.",
        "",
    ])
    return "\n".join(lines)


def _extract_site_mask(ag_full: Any, chain: str, resnums: np.ndarray, spec: dict[str, Any] | None) -> np.ndarray:
    n = len(resnums)
    mask = np.zeros(n, dtype=bool)
    if spec is None:
        return mask
    parts = []
    kind = spec["kind"]
    if kind == "het":
        for rn in spec["resnames"]:
            sel = ag_full.select(f"resname {rn} and not element H")
            if sel is not None:
                parts.append(sel.getCoords())
    elif kind == "het_ch":
        for rn in spec["resnames"]:
            sel = ag_full.select(f"chain {spec['chain']} and resname {rn} and not element H")
            if sel is not None:
                parts.append(sel.getCoords())
    elif kind == "chain":
        for pc in spec["chains"]:
            sel = ag_full.select(f"chain {pc} and not water and not element H")
            if sel is not None:
                parts.append(sel.getCoords())
    elif kind == "chain_het":
        for pc in spec["chains"]:
            sel = ag_full.select(f"chain {pc} and not water and not element H")
            if sel is not None:
                parts.append(sel.getCoords())
        for rn in spec["resnames"]:
            sel = ag_full.select(f"chain {spec['chain']} and resname {rn} and not element H")
            if sel is not None:
                parts.append(sel.getCoords())
    elif kind == "nucleic":
        sel = ag_full.select("(nucleic or resname 5CM) and not element H")
        if sel is not None:
            parts.append(sel.getCoords())
    else:
        raise ValueError(f"Unknown site_spec kind: {kind}")
    if not parts:
        return mask
    p_coords = np.vstack(parts)
    hv = ag_full.select(f"protein and chain {chain} and not element H").getHierView()[chain]
    rlist = list(hv.iterResidues())
    assert len(rlist) == n
    for i, r in enumerate(rlist):
        rc = r.getCoords()
        d2 = np.sum((rc[:, None, :] - p_coords[None, :, :]) ** 2, axis=-1)
        if float(d2.min()) <= 16.0:
            mask[i] = True
    return mask


def run_analysis(data_dir: Path, out_json: Path, out_facts: Path) -> int:
    t_start = time.time()
    warnings.filterwarnings("ignore")
    import scipy as sp_mod
    import prody
    import frustratometer
    prody.confProDy(verbosity="none")

    script_sha = sha256_file(Path(__file__).resolve())
    rng_perm = np.random.default_rng(SEED_PERM)
    rng_boot = np.random.default_rng(SEED_BOOT)
    rng_shuf = np.random.default_rng(SEED_SHUF)

    # Preflight SHA-256 verification
    all_sha_ok = True
    for _, pid, _, _, _, _, _, _, exp_sha in PANEL:
        p = data_dir / f"{pid}.pdb"
        if not p.is_file():
            raise FileNotFoundError(f"Missing required PDB file: {p}")
        got = sha256_file(p)
        if got != exp_sha:
            all_sha_ok = False
            raise ValueError(f"SHA-256 mismatch for {pid}.pdb: got {got}, expected {exp_sha}")

    per_protein: list[dict[str, Any]] = []
    # Collect protein-level matrices for summaries
    raw_mat: dict[str, dict[str, list[float]]] = {ok: {fk: [] for fk in GEOM_KEYS_ALL + BASE_KEYS} for ok in OUTCOME_KEYS}
    pca4_mat: dict[str, dict[str, list[float]]] = {ok: {gk: [] for gk in GEOM_KEYS_PRIMARY} for ok in OUTCOME_KEYS}
    pfull_mat: dict[str, dict[str, list[float]]] = {ok: {gk: [] for gk in GEOM_KEYS_PRIMARY} for ok in OUTCOME_KEYS}
    paa_mat: dict[str, dict[str, list[float]]] = {ok: {gk: [] for gk in GEOM_KEYS_PRIMARY} for ok in OUTCOME_KEYS}
    sperm_sig: dict[str, dict[str, int]] = {ok: {gk: 0 for gk in GEOM_KEYS_PRIMARY} for ok in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec", "L_cfg_noelec")}
    shuf_nat: dict[str, dict[str, list[float]]] = {ok: {fk: [] for fk in GEOM_KEYS_PRIMARY + ("B_negZ10", "B_negRho")} for ok in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec")}
    shuf_dec: dict[str, dict[str, list[float]]] = {ok: {fk: [] for fk in GEOM_KEYS_PRIMARY + ("B_negZ10", "B_negRho")} for ok in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec")}
    wrong_obj: dict[str, list[float]] = {gk: [] for gk in GEOM_KEYS_PRIMARY}
    h6a_rows: list[dict[str, Any]] = []
    hotspot_records: list[dict[str, Any]] = []
    hotspot_pools: list[tuple[dict[str, np.ndarray], list[int], list[str]]] = []

    all_complete_ok = True
    lengths: list[int] = []

    for prot_idx, (stratum, pid, ch, label, n_exp, res_a, n_gaps_exp, site_spec, exp_sha) in enumerate(PANEL):
        tp0 = time.time()
        pdb_path = data_dir / f"{pid}.pdb"
        with contextlib.redirect_stdout(io.StringIO()):
            ag_full = prody.parsePDB(str(pdb_path))
            s = frustratometer.Structure(pdb_file=pdb_path, chain=ch, repair_pdb=False)
        seq = s.sequence
        hv_ch = s.structure.getHierView()[ch]
        resnums = np.array([int(r.getResnum()) for r in hv_ch.iterResidues()], dtype=np.int64)
        ca_sel = s.structure.select("name CA")
        cb_sel = s.structure.select("name CB or (resname GLY IGL and name CA)")
        ca = ca_sel.getCoords().astype(np.float64)
        cb = cb_sel.getCoords().astype(np.float64)
        n = len(seq)
        if not (n == n_exp == len(ca) == len(cb) == len(resnums) and set(seq).issubset(set(STD_AA))):
            all_complete_ok = False
            raise ValueError(f"Completeness failure on {pid}_{ch}: n={n}, exp={n_exp}, ca={len(ca)}, cb={len(cb)}")
        gaps_obs = int(np.sum(np.diff(resnums) > 1))
        assert gaps_obs == n_gaps_exp, f"{pid}_{ch}: gaps {gaps_obs} != {n_gaps_exp}"
        lengths.append(n)

        # Pre-generate identical composition-preserving shuffled sequences for H0b / H3
        seq_list = list(seq)
        sh_seqs = ["".join(rng_shuf.permutation(seq_list)) for _ in range(N_SHUF_SR)]
        shuf_keys = GEOM_KEYS_PRIMARY + ("B_negZ10", "B_negRho")
        shuf_e_list: list[float] = []
        shuf_sr_e_rhos: dict[str, list[float]] = {fk: [] for fk in shuf_keys}
        shuf_sr_0_rhos: dict[str, list[float]] = {fk: [] for fk in shuf_keys}
        shuf_mut_0_rhos: dict[str, list[float]] = {fk: [] for fk in shuf_keys}
        idx_arr = np.arange(n)

        # Build and release one AWSEM model at a time (avoids holding multiple N*N*20*20 tensors in RAM)
        with contextlib.redirect_stdout(io.StringIO()):
            m_sr_e = frustratometer.AWSEM(s, min_sequence_separation_contact=2, burial_in_context=False)
            fi_sr_e = np.asarray(m_sr_e.frustration(kind="singleresidue"), dtype=np.float64)
            nat_e = float(m_sr_e.native_energy())
            rho_r = np.asarray(m_sr_e.rho_r, dtype=np.float64)
            dist_cb = np.asarray(m_sr_e.distance_matrix, dtype=np.float64)
        geom = compute_all_geometry(ca, cb, resnums, rho_r)
        for sh_seq in sh_seqs:
            with contextlib.redirect_stdout(io.StringIO()):
                shuf_e_list.append(float(m_sr_e.native_energy(sequence=sh_seq)))
                sh_l_e = -np.asarray(m_sr_e.frustration(sequence=sh_seq, kind="singleresidue"), dtype=np.float64)
            for fk in shuf_keys:
                shuf_sr_e_rhos[fk].append(safe_spearman(geom[fk], sh_l_e))
        del m_sr_e
        gc.collect()

        with contextlib.redirect_stdout(io.StringIO()):
            m_sr_0 = frustratometer.AWSEM(s, min_sequence_separation_contact=2, k_electrostatics=0, burial_in_context=False)
            fi_sr_0 = np.asarray(m_sr_0.frustration(kind="singleresidue"), dtype=np.float64)
        for sh_seq in sh_seqs:
            with contextlib.redirect_stdout(io.StringIO()):
                sh_l_0 = -np.asarray(m_sr_0.frustration(sequence=sh_seq, kind="singleresidue"), dtype=np.float64)
            for fk in shuf_keys:
                shuf_sr_0_rhos[fk].append(safe_spearman(geom[fk], sh_l_0))
        del m_sr_0
        gc.collect()

        with contextlib.redirect_stdout(io.StringIO()):
            m_mut_0 = frustratometer.AWSEM(s, k_electrostatics=0, burial_in_context=False)
            fi_mut_0 = np.asarray(m_mut_0.frustration(kind="mutational"), dtype=np.float64)
            np.random.seed(SEED_CFG_BASE + prot_idx)
            fi_cfg_0 = np.asarray(m_mut_0.frustration(kind="configurational"), dtype=np.float64)
        for sh_seq in sh_seqs[:N_SHUF_MUT]:
            with contextlib.redirect_stdout(io.StringIO()):
                sh_m_0 = np.asarray(m_mut_0.frustration(sequence=sh_seq, kind="mutational"), dtype=np.float64)
            sh_lm_0, _, _ = aggregate_contact_frustration(sh_m_0, dist_cb, min_sep=2, r_cut=9.5)
            for fk in shuf_keys:
                shuf_mut_0_rhos[fk].append(safe_spearman(geom[fk], sh_lm_0))
        del m_mut_0
        gc.collect()

        with contextlib.redirect_stdout(io.StringIO()):
            # Mutational with full unmasked Debye-Huckel electrostatics (then aggregated on |i-j| >= 2, r <= 9.5 A)
            m_mut_e = frustratometer.AWSEM(s, burial_in_context=False)
            fi_mut_e = np.asarray(m_mut_e.frustration(kind="mutational"), dtype=np.float64)
        del m_mut_e
        gc.collect()

        l_mut_0, hf_mut_0, cnt_mut_0 = aggregate_contact_frustration(fi_mut_0, dist_cb, min_sep=2, r_cut=9.5)
        l_mut_e, _, _ = aggregate_contact_frustration(fi_mut_e, dist_cb, min_sep=2, r_cut=9.5)
        l_cfg_0, hf_cfg_0, _ = aggregate_contact_frustration(fi_cfg_0, dist_cb, min_sep=2, r_cut=9.5)

        outcomes = {
            "L_sr_elec": -fi_sr_e,
            "L_sr_noelec": -fi_sr_0,
            "L_mut_noelec": l_mut_0,
            "L_mut_hf_frac": hf_mut_0,
            "L_mut_elec": l_mut_e,
            "L_cfg_noelec": l_cfg_0,
            "L_cfg_hf_frac": hf_cfg_0,
        }

        cov_ca4 = rank_cols([geom["B_negZ10"], geom["B_rmean12"], geom["B_dist_cent"], geom["B_HSE_asym"]])
        cov_full = rank_cols([geom["B_negZ10"], geom["B_rmean12"], geom["B_dist_cent"], geom["B_HSE_asym"], geom["B_negRho"]])
        cov_full_aa = np.column_stack([cov_full, aa_onehot(seq)])
        qbins = quartile_bins(geom["_Z10"], n_bins=4)

        row_raw: dict[str, dict[str, float | None]] = {}
        row_pfull: dict[str, dict[str, float | None]] = {}
        for ok in OUTCOME_KEYS:
            y = outcomes[ok]
            row_raw[ok] = {}
            for fk in GEOM_KEYS_ALL + BASE_KEYS:
                r = safe_spearman(geom[fk], y)
                raw_mat[ok][fk].append(r)
                if fk in GEOM_KEYS_PRIMARY or fk in BASE_KEYS:
                    row_raw[ok][fk] = round(r, 6) if math.isfinite(r) else None
            row_pfull[ok] = {}
            for gk in GEOM_KEYS_PRIMARY:
                r4 = partial_spearman(geom[gk], y, cov_ca4)
                r5 = partial_spearman(geom[gk], y, cov_full)
                raa = partial_spearman(geom[gk], y, cov_full_aa)
                pca4_mat[ok][gk].append(r4)
                pfull_mat[ok][gk].append(r5)
                paa_mat[ok][gk].append(raa)
                row_pfull[ok][gk] = round(r5, 6) if math.isfinite(r5) else None
                if ok in sperm_sig:
                    _, _, pt = stratified_perm_spearman(geom[gk], y, qbins, N_PERM_STRAT, rng_perm)
                    if math.isfinite(pt) and pt < 0.05:
                        sperm_sig[ok][gk] += 1

        for fk in shuf_keys:
            shuf_nat["L_sr_elec"][fk].append(safe_spearman(geom[fk], outcomes["L_sr_elec"]))
            shuf_dec["L_sr_elec"][fk].append(float(np.nanmean(shuf_sr_e_rhos[fk])))
            shuf_nat["L_sr_noelec"][fk].append(safe_spearman(geom[fk], outcomes["L_sr_noelec"]))
            shuf_dec["L_sr_noelec"][fk].append(float(np.nanmean(shuf_sr_0_rhos[fk])))
            shuf_nat["L_mut_noelec"][fk].append(safe_spearman(geom[fk], outcomes["L_mut_noelec"]))
            shuf_dec["L_mut_noelec"][fk].append(float(np.nanmean(shuf_mut_0_rhos[fk])))

        # Wrong-object control: permute residue coordinate assignments
        for gk in GEOM_KEYS_PRIMARY:
            wo = [safe_spearman(geom[gk][rng_perm.permutation(n)], outcomes["L_sr_elec"]) for _ in range(N_SHUF_COORD)]
            wrong_obj[gk].append(float(np.nanmean(wo)))

        shuf_e_arr = np.asarray(shuf_e_list, dtype=np.float64)
        e_z = float((np.mean(shuf_e_arr) - nat_e) / max(float(np.std(shuf_e_arr)), 1e-12))

        # Contact-level canonical fractions (upper triangle, |i-j| >= 2, r <= 9.5 A)
        tri = np.triu((np.abs(idx_arr[None, :] - idx_arr[:, None]) >= 2) & (dist_cb <= 9.5) & np.isfinite(fi_mut_0), k=2)
        mut_vals = fi_mut_0[tri]
        cfg_vals = fi_cfg_0[tri & np.isfinite(fi_cfg_0)]

        # H6a: co-crystallized binding site contrast
        if site_spec is not None:
            smask = _extract_site_mask(ag_full, ch, resnums, site_spec)
            assert int(smask.sum()) >= 5, f"{pid}_{ch}: unexpectedly few binding-site residues ({int(smask.sum())})"
            rec = {"pdb_id": pid, "chain": ch, "stratum": stratum, "label": label, "n_site": int(smask.sum()), "n": n, "metrics": {}}
            for mk in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec", "L_cfg_noelec", "G_dZeta12_ns", "G_Q6def_ns", "G_dualscale_ns", "G_Zraw_neg", "B_negZ10"):
                arr = outcomes[mk] if mk in outcomes else geom[mk]
                # Standardize within chain to z-score so raw/matched deltas are unit-comparable across proteins
                mu, sd = float(np.nanmean(arr)), max(float(np.nanstd(arr)), 1e-12)
                az = (arr - mu) / sd
                rec["metrics"][mk] = z_matched_site_contrast(az, smask, geom["_Z10"], N_PERM_SITE, rng_perm, tol=2)
            h6a_rows.append(rec)

        # H6b: canonical hotspots (within-chain z-scores)
        if pid in CANONICAL_HOTSPOTS:
            rnum_to_idx = {int(rn): i for i, rn in enumerate(resnums)}
            h_idxs, h_roles = [], []
            for pos, exp_aa, role in CANONICAL_HOTSPOTS[pid]:
                assert pos in rnum_to_idx, f"{pid}: missing hotspot {pos}"
                ii = rnum_to_idx[pos]
                assert seq[ii] == exp_aa, f"{pid}: hotspot {pos} expected {exp_aa}, got {seq[ii]}"
                h_idxs.append(ii)
                h_roles.append(role)
            z_dict = {}
            for mk in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec", "L_cfg_noelec", "G_dZeta12_ns", "G_Q6def_ns", "G_Zraw_neg", "B_negZ10"):
                arr = outcomes[mk] if mk in outcomes else geom[mk]
                mu, sd = float(np.nanmean(arr)), max(float(np.nanstd(arr)), 1e-12)
                z_dict[mk] = (arr - mu) / sd
            z_dict["_Z10"] = geom["_Z10"]
            hotspot_pools.append((z_dict, h_idxs, h_roles))
            for ii, role, (pos, exp_aa, _) in zip(h_idxs, h_roles, CANONICAL_HOTSPOTS[pid]):
                hotspot_records.append({
                    "pdb_id": pid, "label": label, "site": f"{exp_aa}{pos}", "role": role,
                    "z10": int(geom["_Z10"][ii]),
                    **{mk: round(float(z_dict[mk][ii]), 4) for mk in ("L_sr_elec", "L_mut_noelec", "L_cfg_noelec", "G_dZeta12_ns", "G_Q6def_ns", "B_negZ10")},
                })

        per_protein.append({
            "stratum": stratum,
            "pdb_id": pid,
            "chain": ch,
            "label": label,
            "n": n,
            "res_A": res_a,
            "n_gaps": gaps_obs,
            "sha256": exp_sha,
            "n_contacts_mut": int(len(mut_vals)),
            "min_residue_contacts": int(np.min(cnt_mut_0)),
            "oracle": {
                "native_energy": round(nat_e, 4),
                "shuf_energy_mean": round(float(np.mean(shuf_e_arr)), 4),
                "shuf_energy_min": round(float(np.min(shuf_e_arr)), 4),
                "energy_z": round(e_z, 4),
                "native_lt_all_shuf": bool(nat_e < float(np.min(shuf_e_arr))),
                "mean_L_sr_elec": round(float(np.mean(outcomes["L_sr_elec"])), 6),
                "sr_hf_frac": round(float(np.mean(fi_sr_e < -1.0)), 6),
                "sr_mf_frac": round(float(np.mean(fi_sr_e >= 0.55)), 6),
                "mut_hf_frac": round(float(np.mean(mut_vals < -1.0)), 6),
                "mut_mf_frac": round(float(np.mean(mut_vals > 0.78)), 6),
                "cfg_hf_frac": round(float(np.mean(cfg_vals < -1.0)), 6),
                "cfg_mf_frac": round(float(np.mean(cfg_vals > 0.78)), 6),
                "mean_Q6_ns": round(float(np.mean(geom["_Q6_ns"])), 6),
                "mean_dZeta12_ns": round(float(np.mean(geom["G_dZeta12_ns"])), 6),
            },
            "raw_rho": row_raw,
            "partial_rho_full": row_pfull,
            "runtime_s": round(time.time() - tp0, 2),
        })
        print(f"[{prot_idx+1:02d}/30] {pid}_{ch} ({label}, N={n}) done in {time.time()-tp0:.1f}s", flush=True)

        del s, ag_full
        gc.collect()

    ids = [f"{r['pdb_id']}_{r['chain']}" for r in per_protein]

    # Summaries
    raw_summary = {ok: {fk: bootstrap_summary(np.array(raw_mat[ok][fk]), rng_boot) for fk in GEOM_KEYS_ALL + BASE_KEYS} for ok in OUTCOME_KEYS}
    pca4_summary = {ok: {gk: bootstrap_summary(np.array(pca4_mat[ok][gk]), rng_boot) for gk in GEOM_KEYS_PRIMARY} for ok in OUTCOME_KEYS}
    pfull_summary = {ok: {gk: bootstrap_summary(np.array(pfull_mat[ok][gk]), rng_boot) for gk in GEOM_KEYS_PRIMARY} for ok in OUTCOME_KEYS}
    paa_summary = {ok: {gk: bootstrap_summary(np.array(paa_mat[ok][gk]), rng_boot) for gk in GEOM_KEYS_PRIMARY} for ok in OUTCOME_KEYS}
    strat_summary = {ok: {gk: {"n_p_two_lt_005": int(sperm_sig[ok][gk])} for gk in GEOM_KEYS_PRIMARY} for ok in sperm_sig}

    ca_bases = ("B_negZ10", "B_negZ8", "B_rmean12", "B_dist_cent", "B_HSE_asym")
    best_ca_base = max(ca_bases, key=lambda b: abs(raw_summary["L_sr_elec"][b]["median"]))
    best_all_base = max(BASE_KEYS, key=lambda b: abs(raw_summary["L_sr_elec"][b]["median"]))
    vs_best_ca = {
        gk: paired_abs_compare(np.array(raw_mat["L_sr_elec"][gk]), np.array(raw_mat["L_sr_elec"][best_ca_base]), ids, rng_boot)
        for gk in GEOM_KEYS_PRIMARY
    }
    vs_neg_rho = {
        gk: paired_abs_compare(np.array(raw_mat["L_sr_elec"][gk]), np.array(raw_mat["L_sr_elec"]["B_negRho"]), ids, rng_boot)
        for gk in GEOM_KEYS_PRIMARY
    }

    h3_summary: dict[str, Any] = {}
    for ok in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec"):
        h3_summary[ok] = {}
        for fk in GEOM_KEYS_PRIMARY + ("B_negZ10", "B_negRho"):
            nv = np.array(shuf_nat[ok][fk])
            dv = np.array(shuf_dec[ok][fk])
            h3_summary[ok][fk] = {
                "native_median": round(float(np.median(nv)), 6),
                "shuf_median": round(float(np.median(dv)), 6),
                "delta_native_minus_shuf": bootstrap_summary(nv - dv, rng_boot),
            }
    h3_summary["wrong_object_median"] = {gk: round(float(np.median(wrong_obj[gk])), 6) for gk in GEOM_KEYS_PRIMARY}

    h4_summary = {
        "cfg_minus_sr_abs": {
            gk: paired_abs_compare(np.array(raw_mat["L_cfg_noelec"][gk]), np.array(raw_mat["L_sr_elec"][gk]), ids, rng_boot)
            for gk in GEOM_KEYS_PRIMARY
        },
        "mut_minus_sr_abs": {
            gk: paired_abs_compare(np.array(raw_mat["L_mut_noelec"][gk]), np.array(raw_mat["L_sr_elec"][gk]), ids, rng_boot)
            for gk in GEOM_KEYS_PRIMARY
        },
        "elec_minus_noelec_sr": {
            gk: bootstrap_summary(np.array(raw_mat["L_sr_elec"][gk]) - np.array(raw_mat["L_sr_noelec"][gk]), rng_boot)
            for gk in GEOM_KEYS_PRIMARY
        },
    }

    # H5 strata
    h5_extractors = {
        "rho_G_dZeta12_ns_L_sr_elec": lambda r: r["raw_rho"]["L_sr_elec"]["G_dZeta12_ns"],
        "rho_G_Q6def_ns_L_sr_elec": lambda r: r["raw_rho"]["L_sr_elec"]["G_Q6def_ns"],
        "rho_G_Zraw_neg_L_sr_elec": lambda r: r["raw_rho"]["L_sr_elec"]["G_Zraw_neg"],
        "rho_G_dZeta12_ns_L_cfg_noelec": lambda r: r["raw_rho"]["L_cfg_noelec"]["G_dZeta12_ns"],
        "rho_G_Q6def_ns_L_cfg_noelec": lambda r: r["raw_rho"]["L_cfg_noelec"]["G_Q6def_ns"],
        "rho_B_negZ10_L_sr_elec": lambda r: r["raw_rho"]["L_sr_elec"]["B_negZ10"],
        "mean_L_sr_elec": lambda r: r["oracle"]["mean_L_sr_elec"],
        "mean_sr_hf_frac": lambda r: r["oracle"]["sr_hf_frac"],
        "mean_hf_mut_frac": lambda r: r["oracle"]["mut_hf_frac"],
        "mean_hf_cfg_frac": lambda r: r["oracle"]["cfg_hf_frac"],
    }
    h5_per, h5_kw = {}, {}
    for mk, fn in h5_extractors.items():
        grp_vals = {st: np.array([fn(r) for r in per_protein if r["stratum"] == st], dtype=float) for st in ("CLASSIC", "ONCOLOGY", "EPIGENETICS")}
        h5_per[mk] = {st: round(float(np.median(grp_vals[st])), 6) for st in grp_vals}
        kw = sp_stats.kruskal(grp_vals["CLASSIC"], grp_vals["ONCOLOGY"], grp_vals["EPIGENETICS"])
        h5_kw[mk] = {"H": round(float(kw.statistic), 6), "p": round(float(kw.pvalue), 6)}

    # H6a pooled across 17 complexes
    h6a_summary = {}
    for mk in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec", "L_cfg_noelec", "G_dZeta12_ns", "G_Q6def_ns", "G_dualscale_ns", "G_Zraw_neg", "B_negZ10"):
        rd = np.array([r["metrics"][mk]["raw_delta"] for r in h6a_rows], dtype=float)
        md = np.array([r["metrics"][mk]["matched_delta"] for r in h6a_rows], dtype=float)
        h6a_summary[mk] = {
            "raw_delta_boot": bootstrap_summary(rd, rng_boot),
            "matched_delta_boot": bootstrap_summary(md, rng_boot),
        }

    # H6b pooled 11 hotspots with within-chain Z_10-matched draws
    h6b_pooled: dict[str, Any] = {"n_hotspots_total": len(hotspot_records)}
    for mk in ("L_sr_elec", "L_sr_noelec", "L_mut_noelec", "L_cfg_noelec", "G_dZeta12_ns", "G_Q6def_ns", "G_Zraw_neg", "B_negZ10"):
        obs_list, onco_list, tsg_list, pools = [], [], [], []
        for zd, h_idxs, h_roles in hotspot_pools:
            arr = zd[mk]
            z10 = zd["_Z10"]
            h_set = set(h_idxs)
            bg = np.array([i for i in range(len(arr)) if i not in h_set and math.isfinite(arr[i])], dtype=int)
            for ii, role in zip(h_idxs, h_roles):
                if not math.isfinite(arr[ii]):
                    continue
                obs_list.append(float(arr[ii]))
                (onco_list if role == "oncogene_hotspot" else tsg_list).append(float(arr[ii]))
                cand = bg[np.abs(z10[bg] - z10[ii]) <= 2]
                if len(cand) == 0:
                    ord_c = np.argsort(np.abs(z10[bg] - z10[ii]), kind="mergesort")
                    cand = bg[ord_c[: min(3, len(ord_c))]]
                pools.append(arr[cand])
        obs_mean = float(np.mean(obs_list))
        nulls = np.array([float(np.mean([p[rng_perm.integers(0, len(p))] for p in pools])) for _ in range(N_PERM_SITE)])
        bg_mean = float(np.mean(nulls))
        delta = obs_mean - bg_mean
        p_two = float((1 + np.sum(np.abs(nulls - bg_mean) >= abs(delta) - 1e-15)) / (N_PERM_SITE + 1))
        h6b_pooled[mk] = {
            "site_mean_z": round(obs_mean, 6),
            "matched_bg_z": round(bg_mean, 6),
            "delta": round(delta, 6),
            "p_two": round(p_two, 6),
            "onco_mean_z": round(float(np.mean(onco_list)), 6),
            "tsg_mean_z": round(float(np.mean(tsg_list)), 6),
        }

    h0_oracle = {
        "n_native_lower_than_all_shuf": int(sum(1 for r in per_protein if r["oracle"]["native_lt_all_shuf"])),
        "median_native_energy": round(float(np.median([r["oracle"]["native_energy"] for r in per_protein])), 4),
        "median_shuf_energy": round(float(np.median([r["oracle"]["shuf_energy_mean"] for r in per_protein])), 4),
        "median_energy_z": round(float(np.median([r["oracle"]["energy_z"] for r in per_protein])), 4),
        "median_sr_hf_frac": round(float(np.median([r["oracle"]["sr_hf_frac"] for r in per_protein])), 6),
        "median_sr_mf_frac": round(float(np.median([r["oracle"]["sr_mf_frac"] for r in per_protein])), 6),
        "median_mut_hf_frac": round(float(np.median([r["oracle"]["mut_hf_frac"] for r in per_protein])), 6),
        "median_mut_mf_frac": round(float(np.median([r["oracle"]["mut_mf_frac"] for r in per_protein])), 6),
        "median_cfg_hf_frac": round(float(np.median([r["oracle"]["cfg_hf_frac"] for r in per_protein])), 6),
        "median_cfg_mf_frac": round(float(np.median([r["oracle"]["cfg_mf_frac"] for r in per_protein])), 6),
    }

    result: dict[str, Any] = {
        "meta": {
            "date": "2026-12-18",
            "script": "sim/frustrated_protein_geometry_replay.py",
            "script_version": SCRIPT_VERSION,
            "script_sha256": script_sha,
            "frustratometer_version": getattr(frustratometer, "__version__", "unknown"),
            "numpy_version": np.__version__,
            "scipy_version": sp_mod.__version__,
            "runtime_seconds": round(time.time() - t_start, 2),
        },
        "preflight": {
            "n_proteins": len(PANEL),
            "all_30_sha_ok": all_sha_ok,
            "all_30_complete_ok": all_complete_ok,
            "total_residues": int(sum(lengths)),
            "min_n": int(min(lengths)),
            "max_n": int(max(lengths)),
            "median_n": float(np.median(lengths)),
            "n_complexes_h6a": len(h6a_rows),
            "total_site_residues_h6a": int(sum(r["n_site"] for r in h6a_rows)),
        },
        "h0_oracle": h0_oracle,
        "raw_spearman": raw_summary,
        "partial_spearman_ca4": pca4_summary,
        "partial_spearman_full": pfull_summary,
        "partial_spearman_full_aa": paa_summary,
        "stratified_perm": strat_summary,
        "h2_vs_baseline": {
            "best_ca_baseline_L_sr_elec": best_ca_base,
            "best_all_baseline_L_sr_elec": best_all_base,
            "vs_best_ca_baseline_L_sr_elec": vs_best_ca,
            "vs_negRho_L_sr_elec": vs_neg_rho,
        },
        "h3_shuffle": h3_summary,
        "h4_flavors": h4_summary,
        "h5_strata": {"per_stratum": h5_per, "kw_tests": h5_kw},
        "h6_sites": {
            "h6a_complex_summary": h6a_summary,
            "h6a_per_complex": h6a_rows,
            "h6b_pooled_z_matched": h6b_pooled,
            "h6b_per_site": hotspot_records,
        },
        "per_protein": per_protein,
    }

    # Build opposite-findings list strictly programmatically from JSON diagnostics
    verdicts = evaluate_claim_verdicts(result)
    result["verdicts"] = verdicts
    opp: list[str] = []
    for cid in CLAIM_IDS:
        if verdicts[cid]["verdict"] in ("NOT CONFIRMED", "REFUTED", "INCONCLUSIVE"):
            opp.append(f"`{cid}` **{verdicts[cid]['verdict']}** — {verdicts[cid]['rationale']}")
    # Highlight worst per-protein sign for primary indices
    for gk in ("G_dZeta12_ns", "G_Q6def_ns", "G_Zraw_neg"):
        vals = [(r["pdb_id"], r["raw_rho"]["L_sr_elec"][gk]) for r in per_protein]
        lo_p = min(vals, key=lambda t: t[1])
        hi_p = max(vals, key=lambda t: t[1])
        opp.append(f"`{gk}` vs `L_sr_elec` spans `{lo_p[1]:+.4f}` (`{lo_p[0]}`) to `{hi_p[1]:+.4f}` (`{hi_p[0]}`) across the 30 chains.")
    if not opp:
        opp.append("No non-confirmed claim diagnostics triggered.")
    result["opposite_findings"] = opp

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(result, indent=2, sort_keys=False, allow_nan=False) + "\n", encoding="utf-8")
    loaded = json.loads(out_json.read_text(encoding="utf-8"))
    md = build_facts_markdown(loaded)
    out_facts.parent.mkdir(parents=True, exist_ok=True)
    out_facts.write_text(md, encoding="utf-8")
    assert out_facts.read_text(encoding="utf-8") == build_facts_markdown(json.loads(out_json.read_text(encoding="utf-8")))
    print(f"RUN COMPLETE: wrote {out_json} and {out_facts} (byte-for-byte parity verified).", flush=True)
    for cid in CLAIM_IDS:
        print(f"  {cid}: {verdicts[cid]['verdict']} | {verdicts[cid]['rationale']}", flush=True)
    return 0


def run_selftest() -> int:
    checks = 0

    def ok(cond: bool, msg: str) -> None:
        nonlocal checks
        assert cond, f"FAIL: {msg}"
        checks += 1

    # 1. Panel integrity
    ok(len(PANEL) == 30, "30 proteins in panel")
    ok(len({p[1] for p in PANEL}) == 30, "30 unique PDB IDs")
    ok(len({p[3] for p in PANEL}) == 30, "30 unique labels")
    for st in ("CLASSIC", "ONCOLOGY", "EPIGENETICS"):
        ok(sum(1 for p in PANEL if p[0] == st) == 10, f"10 proteins in {st}")
    ok(sum(p[4] for p in PANEL) == 4375, "total expected residues == 4375")
    ok("1UBQ" not in {p[1] for p in PANEL} and "4ZKQ" not in {p[1] for p in PANEL}, "calibration proteins excluded")
    ok(sum(1 for p in PANEL if p[7] is not None) == 17, "17 H6a complexes")
    for _, pid, _, _, _, _, _, _, sha in PANEL:
        ok(len(sha) == 64 and all(c in "0123456789abcdef" for c in sha), f"valid sha {pid}")

    # 2. Exact lattice Steinhardt Q6, Q4, dZeta, dualscale + rotation & scale invariance
    fcc = np.array(
        [[s1 if d == i else (s2 if d == j else 0) for d in range(3)]
         for i in range(3) for j in range(i + 1, 3) for s1 in (-1, 1) for s2 in (-1, 1)],
        dtype=float,
    )
    g = (1.0 + math.sqrt(5.0)) / 2.0
    ico = np.array(
        [[0, s1, s2 * g] for s1 in (-1, 1) for s2 in (-1, 1)]
        + [[s1, s2 * g, 0] for s1 in (-1, 1) for s2 in (-1, 1)]
        + [[s1 * g, 0, s2] for s1 in (-1, 1) for s2 in (-1, 1)],
        dtype=float,
    )
    gmcc = 2.0 ** 0.25
    mcc = np.array(
        [[s1 / 2, s2 / 2, s3 * gmcc / 2] for s1 in (-1, 1) for s2 in (-1, 1) for s3 in (-1, 1)]
        + [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0]],
        dtype=float,
    )
    q6_fcc = float(steinhardt_q_batch(fcc[None, :, :], 6)[0])
    q6_ico = float(steinhardt_q_batch(ico[None, :, :], 6)[0])
    q4_ico = float(steinhardt_q_batch(ico[None, :, :], 4)[0])
    q6_mcc = float(steinhardt_q_batch(mcc[None, :, :], 6)[0])
    ok(abs(q6_fcc - Q6_FCC_EXACT) < 1e-12, f"Q6_FCC={q6_fcc}")
    ok(abs(q6_ico - Q6_ICO_REF) < 1e-12, f"Q6_ICO={q6_ico}")
    ok(abs(q4_ico) < 1e-12, f"Q4_ICO={q4_ico}")
    ok(abs(q6_mcc - 0.573022) < 1e-5, f"Q6_MCC={q6_mcc}")

    # Build a synthetic 30-point cloud, verify rotation & uniform scaling invariance
    rng = np.random.default_rng(7)
    pts = rng.normal(size=(40, 3)) * 8.0
    rnums = np.arange(1, 41, dtype=np.int64)
    rho = rng.uniform(0.0, 5.0, size=40)
    Q_rot, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    g1 = compute_all_geometry(pts, pts + 0.1, rnums, rho)
    g2 = compute_all_geometry((pts @ Q_rot) * 2.5 + np.array([10.0, -3.0, 4.0]), ((pts + 0.1) @ Q_rot) * 2.5 + np.array([10.0, -3.0, 4.0]), rnums, rho)
    for k in ("G_dZeta12_ns", "G_Q6def_ns", "G_dualscale_ns", "G_Q4_ns", "G_CVr12_ns", "G_dZeta12_all", "G_Q6def_all", "G_dZeta12_ns4", "G_Q6def_ns4", "B_HSE_asym", "B_dist_cent"):
        ok(float(np.max(np.abs(g1[k] - g2[k]))) < 1e-10, f"rigid+scale invariance {k}")
    ok(np.all(g1["G_dZeta12_ns"] >= -1e-12), "Jensen dZeta12 >= 0")

    # 3. Synthetic confounded partial Spearman (X and Y driven solely by Z)
    z = rng.normal(size=300)
    x = 0.85 * z + 0.5 * rng.normal(size=300)
    y = 0.85 * z + 0.5 * rng.normal(size=300)
    raw_xy = safe_spearman(x, y)
    part_xy = partial_spearman(x, y, sp_stats.rankdata(z)[:, None])
    ok(raw_xy > 0.65, f"confounded raw rho={raw_xy}")
    ok(abs(part_xy) < 0.15, f"confounded partial rho={part_xy}")

    # 4. Z-matched site contrast: pure burial confounding eliminated, genuine site signal detected
    z10_syn = np.concatenate([np.full(50, 4.0), np.full(50, 14.0)])
    site_syn = np.zeros(100, dtype=bool); site_syn[:20] = True  # all sites at Z=4
    val_conf = -0.3 * z10_syn + 0.1 * rng.normal(size=100)
    c_conf = z_matched_site_contrast(val_conf, site_syn, z10_syn, 500, rng, tol=1)
    ok(c_conf["raw_delta"] > 1.0, "confounded raw site delta > 1")
    ok(abs(c_conf["matched_delta"]) < 0.15, "confounded matched site delta ~ 0")
    val_true = val_conf.copy(); val_true[site_syn] += 1.5
    c_true = z_matched_site_contrast(val_true, site_syn, z10_syn, 500, rng, tol=1)
    ok(c_true["matched_delta"] > 1.2 and c_true["p_matched_two"] < 0.01, "true site delta detected")

    # 5. Verdict engine coverage: every CLAIM_ID and all 4 VALID_VERDICTS (IM-03)
    def make_bs(med: float | None, lo: float | None, hi: float | None, pw: float | None = 0.001, wins: int = 15) -> dict[str, Any]:
        return {"n": 30, "median": med, "mean": med, "iqr": [lo, hi], "min": lo, "max": hi,
                "ci95_median": [lo, hi], "ci95_mean": [lo, hi], "p_boot_two": pw, "p_wilcoxon_two": pw,
                "n_gt_0": wins, "n_ge_030": 30 if (med is not None and med >= 0.3) else 0, "n_abs_ge_030": 0,
                "wins": wins, "complement_losses_or_ties": 30 - wins, "worst_protein": "X", "worst_delta": lo, "best_protein": "Y", "best_delta": hi}

    def make_mock(med_sr: float, lo_sr: float, hi_sr: float, med_part: float, med_cmp: float, med_sh: float, med_cfg: float, kw_p: float, h6a_m: float, h6b_n: int, h6b_d: float, h6b_p: float, sha_ok: bool = True, n_lt: int = 30) -> dict[str, Any]:
        return {
            "preflight": {"all_30_sha_ok": sha_ok, "all_30_complete_ok": True, "total_residues": 4375},
            "h0_oracle": {"n_native_lower_than_all_shuf": n_lt, "median_sr_hf_frac": 0.12, "median_sr_mf_frac": 0.38},
            "raw_spearman": {"L_sr_elec": {k: make_bs(med_sr, lo_sr, hi_sr) for k in GEOM_KEYS_PRIMARY}},
            "h2_vs_baseline": {
                "best_ca_baseline_L_sr_elec": "B_negZ10",
                "vs_best_ca_baseline_L_sr_elec": {k: make_bs(med_cmp, med_cmp - 0.05, med_cmp + 0.05) for k in GEOM_KEYS_PRIMARY},
            },
            "partial_spearman_full": {"L_sr_elec": {k: make_bs(med_part, med_part - 0.05, med_part + 0.05) for k in GEOM_KEYS_PRIMARY}},
            "h3_shuffle": {"L_sr_elec": {k: {"delta_native_minus_shuf": make_bs(med_sh, med_sh - 0.02, med_sh + 0.02)} for k in GEOM_KEYS_PRIMARY}},
            "h4_flavors": {"cfg_minus_sr_abs": {k: make_bs(med_cfg, med_cfg - 0.02, med_cfg + 0.02) for k in GEOM_KEYS_PRIMARY}},
            "h5_strata": {"kw_tests": {k: {"p": kw_p} for k in ("rho_G_dZeta12_ns_L_sr_elec", "rho_G_Q6def_ns_L_sr_elec", "mean_L_sr_elec", "mean_hf_mut_frac")}},
            "h6_sites": {
                "h6a_complex_summary": {k: {"matched_delta_boot": make_bs(h6a_m, h6a_m - 0.05, h6a_m + 0.05)} for k in ("L_sr_elec", "G_dZeta12_ns", "G_Q6def_ns")},
                "h6b_pooled_z_matched": {"n_hotspots_total": h6b_n, **{k: {"delta": h6b_d, "p_two": h6b_p} for k in ("L_sr_elec", "G_dZeta12_ns", "G_Q6def_ns")}},
            },
        }

    seen_v: set[str] = set()
    v_pos = evaluate_claim_verdicts(make_mock(0.45, 0.35, 0.55, 0.25, 0.15, 0.10, 0.10, 0.002, 0.30, 11, 0.8, 0.002))
    v_null = evaluate_claim_verdicts(make_mock(0.10, -0.05, 0.20, 0.02, -0.02, 0.01, 0.00, 0.50, 0.01, 11, 0.05, 0.80, n_lt=25))
    v_ref = evaluate_claim_verdicts(make_mock(-0.45, -0.55, -0.35, -0.25, -0.20, -0.10, -0.12, 0.80, -0.30, 11, -0.8, 0.002, sha_ok=False))
    m_inc = make_mock(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 0.0, 5, 0.0, 1.0)
    m_inc["raw_spearman"]["L_sr_elec"]["G_dZeta12_ns"] = make_bs(None, None, None, None)
    v_inc = evaluate_claim_verdicts(m_inc)

    for cid in CLAIM_IDS:
        ok(cid in v_pos and cid in v_null and cid in v_ref and cid in v_inc, f"claim {cid} in all mocks")
        seen_v.update([v_pos[cid]["verdict"], v_null[cid]["verdict"], v_ref[cid]["verdict"], v_inc[cid]["verdict"]])
    ok(seen_v == set(VALID_VERDICTS), f"all 4 verdicts reachable: {seen_v}")
    ok(v_pos["H1b"]["verdict"] == "CONFIRMED", "H1b positive -> CONFIRMED")
    ok(v_null["H1b"]["verdict"] == "NOT CONFIRMED", "H1b null -> NOT CONFIRMED")
    ok(v_ref["H1b"]["verdict"] == "REFUTED", "H1b opposite -> REFUTED")
    ok(v_inc["H1b"]["verdict"] == "INCONCLUSIVE", "H1b missing -> INCONCLUSIVE")
    ok(v_ref["H0a"]["verdict"] == "REFUTED", "H0a bad sha -> REFUTED")
    ok(v_null["H0b"]["verdict"] == "NOT CONFIRMED", "H0b bad shuf -> NOT CONFIRMED")
    ok(v_inc["H6b"]["verdict"] == "INCONCLUSIVE", "H6b n<10 -> INCONCLUSIVE")

    print(f"FRUSTRATED_PROTEIN_GEOMETRY_SELFTEST: PASS ({checks}/{checks} checks, {len(CLAIM_IDS)}/{len(CLAIM_IDS)} claims, {len(seen_v)}/{len(VALID_VERDICTS)} verdicts)")
    return 0


def verify_facts(json_path: Path, md_path: Path) -> int:
    data = json.loads(json_path.read_text(encoding="utf-8"))
    rebuilt = build_facts_markdown(data)
    saved = md_path.read_text(encoding="utf-8")
    if rebuilt != saved:
        print("VERIFY_FACTS: FAIL (markdown mismatch vs JSON)", file=sys.stderr)
        return 1
    print("VERIFY_FACTS: PASS (byte-for-byte parity between JSON and facts Markdown)")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Loop 12: Frustrated-Optimality -> Protein Local-Frustration Bridge")
    ap.add_argument("--selftest", action="store_true", help="Run offline mathematical and verdict-engine self-test")
    ap.add_argument("--verify-facts", nargs=2, metavar=("JSON", "MD"), help="Verify byte-for-byte JSON->MD parity")
    ap.add_argument("--run", metavar="DATA_DIR", help="Directory containing the 30 pinned PDB files")
    ap.add_argument("--out", metavar="JSON_OUT", help="Output JSON path")
    ap.add_argument("--facts", metavar="MD_OUT", help="Output facts Markdown path")
    args = ap.parse_args(argv)

    if args.selftest:
        return run_selftest()
    if args.verify_facts:
        return verify_facts(Path(args.verify_facts[0]), Path(args.verify_facts[1]))
    if args.run:
        if not args.out or not args.facts:
            ap.error("--run requires both --out and --facts")
        return run_analysis(Path(args.run), Path(args.out), Path(args.facts))
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
