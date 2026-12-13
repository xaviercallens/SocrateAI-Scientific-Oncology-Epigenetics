#!/usr/bin/env python3
"""Registered hold-out run script for OrgaGemma v5 (D235).

Protocol: protocol/ORGAGEMMA-V5-HOLDOUT-PREREG.md (spec SHA-256 9c0f3715...)
Reproduction rule: protocol/AMENDMENTS.md (2026-12-10)
Not human-checked. Research only.

CLI modes:
    python3 -I -B sim/run_d235_holdout.py --selftest
    python3 -I -B sim/run_d235_holdout.py --reproduce-only [--clinical-sample PATH] [--offline] [--out-json PATH]
    python3 -I -B sim/run_d235_holdout.py --run-holdout --confirm-owner-authorized-holdout \\
        [--clinical-sample PATH] [--curated65-mol-json PATH] [--skip-secondary-curated65] [--out-json PATH]

Safety invariant:
  - --selftest makes ZERO network calls and uses synthetic offline data only.
  - --reproduce-only loads ONLY the 10,655 already-used MSK-MET training patients,
    skipping every v4.is_test(PATIENT_ID) row BEFORE inspecting any outcome or
    instability column (ZERO of the 4,675 held-out outcomes read).
  - --run-holdout refuses execution unless --confirm-owner-authorized-holdout is
    explicitly passed, AND FIRST runs the inline --reproduce-only gate on the
    10,655 training patients, aborting with non-zero exit if ANY registered
    tolerance fails before touching any held-out patient.
"""
from __future__ import annotations

import argparse
import contextlib
import csv
import hashlib
import io
import json
import math
import os
import sys
import tempfile
import time
import urllib.request
from pathlib import Path
from typing import Any

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import numpy as np  # noqa: E402
import orgagemma_v3 as v3  # noqa: E402
import orgagemma_v4 as v4  # noqa: E402

REPO_ROOT = Path(HERE).resolve().parent
PROTOCOL_REL = "protocol/ORGAGEMMA-V5-HOLDOUT-PREREG.md"
PROTOCOL_SPEC_SHA256 = "9c0f3715fb44299068fa2e3019ff138e185335675a09a02619890ad4b24eea41"
SAMPLE_SHA256 = v3.SAMPLE_SHA
CV5_FOLDS_SHA256 = "6b93a939f701f2455af54cd575de5ab8ad0f18f9184d2d53877363a6a006b516"

SEED = 20261209
LAM_PAN = 6.0
LAM_PRIM = 10.0
CAL_FRACTION = 0.25
TEMP_GRID = np.linspace(0.05, 1.25, 25)
BOOTSTRAP_DRAWS = 10000
N_TRAIN_EXPECTED = 10655
N_HOLDOUT_EXPECTED = 4675
N_CELLS_EXPECTED = 41

CBIO_API = "https://www.cbioportal.org/api"
BASE_DH = "https://media.githubusercontent.com/media/cBioPortal/datahub/master/public/msk_met_2021"
D220_EXTERNAL_STUDIES = (
    "metastatic_solid_tumors_mich_2017",
    "pog570_bcgsc_2020",
    "prad_su2c_2019",
)
UA = {"User-Agent": "Python-urllib/3.11", "Accept": "application/json"}
SILENT_CLASSES = frozenset(
    {"Silent", "Intron", "3'UTR", "5'UTR", "3'Flank", "5'Flank", "IGR", "RNA"}
)

CURATED_65 = [
    "ACVR2A", "AKT1", "ALK", "APC", "AR", "ARID1A", "ATM", "AXIN1", "BAP1", "BRAF",
    "CCND1", "CCNE1", "CDK4", "CDK6", "CDKN2A", "CHEK2", "CTNNB1", "CUL3", "EGFR", "ERBB2",
    "ESR1", "FAT1", "FBXW7", "FGFR1", "FGFR2", "FGFR3", "HRAS", "IDH1", "KEAP1", "KMT2D",
    "KRAS", "LATS1", "LATS2", "MDM2", "MDM4", "MET", "MTOR", "MYC", "MYCN", "NF1",
    "NF2", "NFE2L2", "NOTCH1", "NOTCH2", "NOTCH3", "NRAS", "PBRM1", "PIK3CA", "PIK3R1", "PTEN",
    "RB1", "RET", "RNF43", "SETD2", "SMAD2", "SMAD3", "SMAD4", "STK11", "TCF7L2", "TGFBR2",
    "TP53", "TSC1", "TSC2", "VHL", "YAP1",
]

# Canonical protocol specification (copied byte-for-byte from D235 / protocol doc)
HOLDOUT_PROTOCOL_SPEC: dict[str, Any] = {
    "protocol_id": "ORGAGEMMA-V5-HOLDOUT-PREREG-D235",
    "status": "PROSPECTIVE_PROPOSAL_AWAITING_OWNER_APPROVAL_INTO_PROTOCOL",
    "n_holdout_evaluated_here": 0,
    "selected_single_model": "Instability_Only_H20",
    "n_curated_genes_selected": 0,
    "selected_instability_covariates": [
        "Q_TMB_within_primary",
        "Q_FGA_within_primary",
        "Q_MSI_within_primary",
        "MSI_Instable",
    ],
    "curated_65_vs_instability_only_status": "REJECTED_DOMINATED_IN_TRAIN",
    "rejected_curated_65_panel_reference": CURATED_65,
    "hyperparameters": {
        "lam_pan": 6.0,
        "lam_prim": 10.0,
        "cal_fraction": 0.25,
        "temp_grid": [0.05, 1.25, 25],
    },
    "baseline_comparator": "H00_OrgaGemma_v4_Subtype_EB20",
    "bootstrap": {"draws": 10000, "seed": 20261209, "n_patients": 4675},
    "joint_pass_criteria": {
        "auroc": "delta_within_auroc > 0 and bootstrap_95ci_lo > 0",
        "brier": "delta_mean6_brier < 0 and bootstrap_95ci_hi < 0",
        "reliability_guard": "delta_reliability <= 0.25 * max(delta_resolution, 0)",
    },
    "secondary_diagnostic": (
        "Compare Curated_65_H20 minus Instability_Only_H20 on the same bootstrap "
        "to test whether adding Curated_65 remains detrimental or null out-of-sample."
    ),
}

# Registered reproduction tolerances from protocol/AMENDMENTS.md (2026-12-10)
REPRO_TOLERANCES = {
    "instability_only_auroc_target": 0.57684,
    "instability_only_auroc_tol": 0.003,
    "instability_only_brier_target": 0.17575,
    "instability_only_brier_tol": 0.0003,
    "h00_auroc_target": 0.53485,
    "h00_auroc_tol": 0.003,
}


class RefusalError(RuntimeError):
    """Raised when a safety, authorization, integrity, or reproduction gate refuses execution."""


def canonical_spec_sha256(spec: dict[str, Any]) -> str:
    raw = json.dumps(spec, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def verify_protocol_spec_on_disk() -> str:
    sha = canonical_spec_sha256(HOLDOUT_PROTOCOL_SPEC)
    if sha != PROTOCOL_SPEC_SHA256:
        raise RefusalError(f"Embedded spec sha256 mismatch: {sha} != {PROTOCOL_SPEC_SHA256}")
    proto_path = REPO_ROOT / PROTOCOL_REL
    if proto_path.exists():
        text = proto_path.read_text("utf-8")
        marker = "```json\n"
        if marker in text:
            body = text.split(marker, 1)[1].split("\n```", 1)[0]
            disk_sha = canonical_spec_sha256(json.loads(body))
            if disk_sha != PROTOCOL_SPEC_SHA256:
                raise RefusalError(
                    f"Protocol file {PROTOCOL_REL} spec sha256 mismatch: {disk_sha}"
                )
    return sha


def _http_get_json(url: str) -> Any:
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception:
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"GET failed: {url}")


def _http_post_json(url: str, payload: Any) -> Any:
    body = json.dumps(payload).encode("utf-8")
    headers = {**UA, "Content-Type": "application/json"}
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, data=body, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=90) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception:
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"POST failed: {url}")


def _fetch_bytes(url: str) -> bytes:
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Python-urllib/3.11"})
            with urllib.request.urlopen(req, timeout=90) as resp:
                return resp.read()
        except Exception:
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Download failed: {url}")


def resolve_clinical_sample_path(cli_path: str | None = None, offline: bool = False) -> Path:
    """Resolve pinned msk_met_2021 data_clinical_sample.txt without hardcoded host paths."""
    if cli_path:
        p = Path(cli_path)
        if not p.exists():
            raise RefusalError(f"Clinical sample path does not exist: {p}")
        return p
    env_p = os.environ.get("MSK_MET_SAMPLE_PATH", "").strip()
    if env_p and Path(env_p).exists():
        return Path(env_p)
    cache_dir = Path(tempfile.gettempdir()) / "orgagemma_msk_met_2021"
    cache_path = cache_dir / "data_clinical_sample.txt"
    if cache_path.exists() and v3.sha256(str(cache_path)) == SAMPLE_SHA256:
        return cache_path
    if offline:
        raise RefusalError(
            "Offline mode requested but pinned data_clinical_sample.txt not found. "
            "Pass --clinical-sample PATH or set MSK_MET_SAMPLE_PATH."
        )
    cache_dir.mkdir(parents=True, exist_ok=True)
    raw = _fetch_bytes(f"{BASE_DH}/data_clinical_sample.txt")
    got_sha = hashlib.sha256(raw).hexdigest()
    if got_sha != SAMPLE_SHA256:
        raise RefusalError(f"Downloaded data_clinical_sample.txt sha256 mismatch: {got_sha}")
    tmp_path = cache_dir / f".tmp_{os.getpid()}_data_clinical_sample.txt"
    tmp_path.write_bytes(raw)
    os.replace(tmp_path, cache_path)
    return cache_path


# ---------------------------------------------------------------------------
# Core Math: Logistic Transforms, Rank Quantiles, Ridge H20, Scoring, Bootstrap
# ---------------------------------------------------------------------------
def sigmoid(x: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(x, -18.0, 18.0)))


def logit(p: np.ndarray) -> np.ndarray:
    pc = np.clip(p, 1e-4, 1.0 - 1e-4)
    return np.log(pc / (1.0 - pc))


def parse_float(val: str) -> float:
    try:
        v = float(val)
        return v if math.isfinite(v) else float("nan")
    except Exception:
        return float("nan")


def extract_instability_raw(recs: list[dict[str, str]]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Extract the 4 registered genomic instability covariates (TMB, FGA, MSI_SCORE, MSI_TYPE)."""
    raw_tmb = np.array([parse_float(d.get("TMB_NONSYNONYMOUS", "")) for d in recs], dtype=np.float64)
    raw_fga = np.array([parse_float(d.get("FGA", "")) for d in recs], dtype=np.float64)
    raw_msi = np.array([parse_float(d.get("MSI_SCORE", "")) for d in recs], dtype=np.float64)
    msi_inst = np.array(
        [1.0 if d.get("MSI_TYPE", "") == "Instable" else 0.0 for d in recs], dtype=np.float64
    )
    return raw_tmb, raw_fga, raw_msi, msi_inst


def fold_rank_q(vec: np.ndarray, prim_idx: np.ndarray, tr: np.ndarray, n_prim: int) -> np.ndarray:
    """Within-primary inductive empirical rank quantile centered at 0 (fitted strictly on tr)."""
    out = np.full(len(vec), 0.5, dtype=np.float64)
    for pi in range(n_prim):
        m_tr = tr & (prim_idx == pi) & ~np.isnan(vec)
        m_all = (prim_idx == pi) & ~np.isnan(vec)
        if m_tr.sum() < 5:
            continue
        ref = np.sort(vec[m_tr])
        out[m_all] = (
            0.5
            * (
                np.searchsorted(ref, vec[m_all], side="left")
                + np.searchsorted(ref, vec[m_all], side="right")
            )
            / float(len(ref))
        )
    return out - 0.5


def build_instability_matrix(
    raw_tmb: np.ndarray,
    raw_fga: np.ndarray,
    raw_msi: np.ndarray,
    msi_inst: np.ndarray,
    prim_idx: np.ndarray,
    tr_mask: np.ndarray,
    n_prim: int,
) -> np.ndarray:
    """Build 4-column Instability_Only_H20 matrix strictly from training rank quantiles."""
    q_tmb = fold_rank_q(raw_tmb, prim_idx, tr_mask, n_prim)
    q_fga = fold_rank_q(raw_fga, prim_idx, tr_mask, n_prim)
    q_msi = fold_rank_q(raw_msi, prim_idx, tr_mask, n_prim)
    return np.column_stack([q_tmb, q_fga, q_msi, msi_inst])


def build_fold_stats(
    M_raw: np.ndarray,
    tr: np.ndarray,
    eval_mask: np.ndarray,
    p0_all: np.ndarray,
    Y: np.ndarray,
    prim_idx: np.ndarray,
    ok_pat: np.ndarray,
    ok_cell: np.ndarray,
    cell_primary: np.ndarray,
    n_prim: int,
) -> tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]], list[tuple[int, np.ndarray, np.ndarray, dict[int, tuple[np.ndarray, np.ndarray]]]]]:
    """Build weighted IRLS normal-equation sufficient statistics strictly on tr."""
    mu = M_raw[tr].mean(axis=0)
    sd = np.maximum(M_raw[tr].std(axis=0), 1e-6)
    M_std = (M_raw - mu) / sd
    eval_idx = np.flatnonzero(eval_mask)
    M_eval = M_std[eval_idx]
    pan_stats: list[tuple[np.ndarray, np.ndarray]] = []
    prim_stats: list[tuple[int, np.ndarray, np.ndarray, dict[int, tuple[np.ndarray, np.ndarray]]]] = []

    for j in range(6):
        etr = np.flatnonzero(tr & ok_pat[:, j])
        p0_tr = p0_all[etr, j]
        v_tr = p0_tr * (1.0 - p0_tr)
        Xw = M_std[etr] * np.sqrt(v_tr)[:, None]
        pan_stats.append((Xw.T @ Xw, M_std[etr].T @ (Y[etr, j] - p0_tr)))

    for pi in range(n_prim):
        m_ptr = np.flatnonzero(tr & (prim_idx == pi))
        if len(m_ptr) < 40:
            continue
        vm = prim_idx[eval_idx] == pi
        if not vm.any():
            continue
        Mp = M_std[m_ptr]
        j_map: dict[int, tuple[np.ndarray, np.ndarray]] = {}
        for j in range(6):
            if not ok_cell[cell_primary == pi, j].any():
                continue
            p0_p = p0_all[m_ptr, j]
            vp = p0_p * (1.0 - p0_p)
            Xpw = Mp * np.sqrt(vp)[:, None]
            j_map[j] = (Xpw.T @ Xpw, Mp.T @ (Y[m_ptr, j] - p0_p))
        prim_stats.append((pi, vm, M_eval[vm], j_map))
    return M_eval, pan_stats, prim_stats


def solve_from_stats(
    stats: Any, cols: list[int], lam_pan: float = LAM_PAN, lam_prim: float = LAM_PRIM
) -> np.ndarray:
    """Solve hierarchical pan-cancer + primary-specific residual ridge (exact D235 H20)."""
    M_eval, pan_stats, prim_stats = stats
    c_arr = np.asarray(cols, dtype=int)
    d = len(c_arr)
    Me_c = M_eval[:, c_arr]
    delta = np.zeros((len(Me_c), 6), dtype=np.float64)
    for j in range(6):
        Sp, gp = pan_stats[j]
        Ap = Sp[np.ix_(c_arr, c_arr)].copy()
        Ap[np.diag_indices(d)] += lam_pan
        beta_pan = np.linalg.solve(Ap, gp[c_arr])
        dj = Me_c @ beta_pan
        for _, vm, Mp_ev, j_map in prim_stats:
            if j not in j_map:
                continue
            Spp, gpp = j_map[j]
            Sp_sub = Spp[np.ix_(c_arr, c_arr)]
            rhs = gpp[c_arr] - Sp_sub @ beta_pan
            App = Sp_sub.copy()
            App[np.diag_indices(d)] += lam_prim
            beta_p = np.linalg.solve(App, rhs)
            dj[vm] += Mp_ev[:, c_arr] @ beta_p
        delta[:, j] = dj
    return delta


def fit_predict_h20(
    M_raw: np.ndarray,
    tr_mask: np.ndarray,
    eval_mask: np.ndarray,
    cell_idx: np.ndarray,
    Y: np.ndarray,
    cell_primary: np.ndarray,
    prim_idx: np.ndarray,
    ok_cell: np.ndarray,
    ok_pat: np.ndarray,
    n_prim: int,
    lam_pan: float = LAM_PAN,
    lam_prim: float = LAM_PRIM,
) -> tuple[np.ndarray, np.ndarray, dict[int, float]]:
    """Fit H00 prior + hierarchical H20 residual ridge + inner 1/4 temp calibration strictly on tr_mask."""
    _, v4_cell = v4.fit(cell_idx[tr_mask], Y[tr_mask] > 0.5, cell_primary, m=20.0)
    p0_all = v4_cell[cell_idx]

    tr_idx = np.flatnonzero(tr_mask)
    cal_mask = np.zeros(len(Y), dtype=bool)
    cal_mask[tr_idx[::4]] = True
    fit_mask = tr_mask & ~cal_mask

    cols = list(range(M_raw.shape[1]))
    st_cal = build_fold_stats(
        M_raw, fit_mask, cal_mask, p0_all, Y, prim_idx, ok_pat, ok_cell, cell_primary, n_prim
    )
    st_ev = build_fold_stats(
        M_raw, tr_mask, eval_mask, p0_all, Y, prim_idx, ok_pat, ok_cell, cell_primary, n_prim
    )
    d_cal = solve_from_stats(st_cal, cols, lam_pan=lam_pan, lam_prim=lam_prim)
    d_ev = solve_from_stats(st_ev, cols, lam_pan=lam_pan, lam_prim=lam_prim)

    cal_prim, ev_prim = prim_idx[cal_mask], prim_idx[eval_mask]
    Y_cal = Y[cal_mask]
    eta0_cal, eta0_ev = logit(p0_all[cal_mask]), logit(p0_all[eval_mask])

    out_ev = np.empty_like(d_ev)
    temps: dict[int, float] = {}
    for pi in range(n_prim):
        mc, mv = (cal_prim == pi), (ev_prim == pi)
        if not mv.any():
            continue
        if mc.sum() < 20:
            best_t = 0.25
        else:
            logits_all = eta0_cal[mc][None, :, :] + TEMP_GRID[:, None, None] * d_cal[mc][None, :, :]
            bs_all = np.mean((sigmoid(logits_all) - Y_cal[mc][None, :, :]) ** 2, axis=(1, 2))
            best_t = float(TEMP_GRID[int(np.argmin(bs_all))])
        temps[pi] = best_t
        out_ev[mv] = sigmoid(eta0_ev[mv] + best_t * d_ev[mv])
    return p0_all[eval_mask], out_ev, temps


def rank_concordant_1d(sc: np.ndarray, yb: np.ndarray, np_: int) -> float:
    """Exact Mann-Whitney concordant pairs with ties rounded to 1e-12 counted half."""
    r_sc = np.round(sc, 12)
    order = np.argsort(r_sc, kind="mergesort")
    s_sc = r_sc[order]
    diff = np.empty(len(s_sc), dtype=bool)
    diff[0] = True
    diff[1:] = s_sc[1:] != s_sc[:-1]
    starts = np.flatnonzero(diff)
    ends = np.empty_like(starts)
    ends[:-1] = starts[1:]
    ends[-1] = len(s_sc)
    ranks_sorted = np.repeat(0.5 * (starts + ends + 1.0), ends - starts)
    return float(ranks_sorted[yb[order]].sum()) - 0.5 * np_ * (np_ + 1.0)


def score_predictions(
    P: np.ndarray,
    Y: np.ndarray,
    prim_idx: np.ndarray,
    ok_pat: np.ndarray,
    ok_cell: np.ndarray,
    cell_primary: np.ndarray,
    n_prim: int,
    folds: np.ndarray | None = None,
) -> dict[str, Any]:
    """Compute within-(fold, primary) or within-primary AUROC, mean-6 Brier, Resolution, Reliability."""
    P_c = np.clip(P, 0.0, 1.0)
    fold_vals = sorted(set(folds.tolist())) if folds is not None else [0]
    fold_arr = folds if folds is not None else np.zeros(len(Y), dtype=int)

    site_aurocs = np.empty(6, dtype=np.float64)
    for j in range(6):
        num_j = den_j = 0.0
        for f in fold_vals:
            for pi in range(n_prim):
                if not ok_cell[cell_primary == pi, j].any():
                    continue
                idx_m = np.flatnonzero((fold_arr == f) & (prim_idx == pi))
                if len(idx_m) == 0:
                    continue
                yb = Y[idx_m, j] > 0.5
                np_ = int(yb.sum())
                nn_ = len(idx_m) - np_
                if np_ > 0 and nn_ > 0:
                    num_j += rank_concordant_1d(P_c[idx_m, j], yb, np_)
                    den_j += float(np_ * nn_)
        site_aurocs[j] = num_j / den_j if den_j > 0.0 else 0.5

    bs = np.empty(6, dtype=np.float64)
    res = np.empty(6, dtype=np.float64)
    rel = np.empty(6, dtype=np.float64)
    for j in range(6):
        eidx = np.flatnonzero(ok_pat[:, j])
        yj, pj = Y[eidx, j], P_c[eidx, j]
        nj, ubar = float(len(yj)), float(yj.mean())
        bs[j] = float(np.mean((pj - yj) ** 2))
        bins = np.minimum((pj * 10.0).astype(int), 9)
        res_j = rel_j = 0.0
        for b in range(10):
            mb = bins == b
            nb = int(mb.sum())
            if nb == 0:
                continue
            pb, ybm = float(pj[mb].mean()), float(yj[mb].mean())
            res_j += (nb / nj) * ((ybm - ubar) ** 2)
            rel_j += (nb / nj) * ((pb - ybm) ** 2)
        res[j], rel[j] = res_j, rel_j

    return {
        "within_primary_auroc": float(site_aurocs.mean()),
        "within_primary_auroc_per_site": {s: float(site_aurocs[j]) for j, s in enumerate(v3.S)},
        "mean6_brier": float(bs.mean()),
        "mean6_brier_per_site": {s: float(bs[j]) for j, s in enumerate(v3.S)},
        "mean6_resolution": float(res.mean()),
        "mean6_reliability": float(rel.mean()),
    }


def _prep_tie_groups(
    P_c: np.ndarray,
    Y: np.ndarray,
    prim_idx: np.ndarray,
    ok_cell: np.ndarray,
    cell_primary: np.ndarray,
    n_prim: int,
) -> list[list[tuple[np.ndarray, np.ndarray, np.ndarray]]]:
    """Pre-sort within-(site, primary) tie groups for fast exact vectorized bootstrap AUROC."""
    by_site: list[list[tuple[np.ndarray, np.ndarray, np.ndarray]]] = []
    for j in range(6):
        groups: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
        for pi in range(n_prim):
            if not ok_cell[cell_primary == pi, j].any():
                continue
            rows = np.flatnonzero(prim_idx == pi)
            if len(rows) == 0:
                continue
            r_sc = np.round(P_c[rows, j], 12)
            order = np.argsort(r_sc, kind="mergesort")
            rows_ord = rows[order]
            yb_ord = Y[rows_ord, j] > 0.5
            s_sc = r_sc[order]
            diff = np.empty(len(s_sc), dtype=bool)
            diff[0] = True
            diff[1:] = s_sc[1:] != s_sc[:-1]
            starts = np.flatnonzero(diff)
            groups.append((rows_ord, yb_ord, starts))
        by_site.append(groups)
    return by_site


def _boot_auroc_from_weights(
    W: np.ndarray, by_site: list[list[tuple[np.ndarray, np.ndarray, np.ndarray]]]
) -> np.ndarray:
    """Compute exact within-primary mean-6 AUROC for a batch of bootstrap weight rows W (B x n)."""
    b_ch = W.shape[0]
    site_vals = np.empty((b_ch, 6), dtype=np.float64)
    for j in range(6):
        num = np.zeros(b_ch, dtype=np.float64)
        den = np.zeros(b_ch, dtype=np.float64)
        for rows_ord, yb_ord, starts in by_site[j]:
            w_sub = W[:, rows_ord]
            w_pos = w_sub * yb_ord[None, :]
            w_neg = w_sub * (~yb_ord)[None, :]
            pos_g = np.add.reduceat(w_pos, starts, axis=1)
            neg_g = np.add.reduceat(w_neg, starts, axis=1)
            below = np.cumsum(neg_g, axis=1) - neg_g
            num += np.sum(pos_g * (below + 0.5 * neg_g), axis=1)
            den += np.sum(pos_g, axis=1) * np.sum(neg_g, axis=1)
        site_vals[:, j] = np.where(den > 0.0, num / np.maximum(den, 1.0), 0.5)
    return site_vals.mean(axis=1)


def bootstrap_paired_holdout(
    Y: np.ndarray,
    P_h00: np.ndarray,
    P_inst: np.ndarray,
    prim_idx: np.ndarray,
    ok_pat: np.ndarray,
    ok_cell: np.ndarray,
    cell_primary: np.ndarray,
    n_prim: int,
    n_draws: int = BOOTSTRAP_DRAWS,
    seed: int = SEED,
    chunk: int = 200,
    P_curated: np.ndarray | None = None,
) -> dict[str, Any]:
    """Exact paired patient bootstrap for (Instability_Only_H20 - H00) and optional Curated_65."""
    n = len(Y)
    p0_c = np.clip(P_h00, 0.0, 1.0)
    p1_c = np.clip(P_inst, 0.0, 1.0)
    g0 = _prep_tie_groups(p0_c, Y, prim_idx, ok_cell, cell_primary, n_prim)
    g1 = _prep_tie_groups(p1_c, Y, prim_idx, ok_cell, cell_primary, n_prim)

    eidx_list = [np.flatnonzero(ok_pat[:, j]) for j in range(6)]
    sq_diff_inst_h00 = [
        ((p1_c[eidx_list[j], j] - Y[eidx_list[j], j]) ** 2)
        - ((p0_c[eidx_list[j], j] - Y[eidx_list[j], j]) ** 2)
        for j in range(6)
    ]

    has_cur = P_curated is not None
    if has_cur:
        p2_c = np.clip(P_curated, 0.0, 1.0)
        g2 = _prep_tie_groups(p2_c, Y, prim_idx, ok_cell, cell_primary, n_prim)
        sq_diff_cur_inst = [
            ((p2_c[eidx_list[j], j] - Y[eidx_list[j], j]) ** 2)
            - ((p1_c[eidx_list[j], j] - Y[eidx_list[j], j]) ** 2)
            for j in range(6)
        ]
    else:
        g2 = []
        sq_diff_cur_inst = []

    rng = np.random.default_rng(seed)
    da_chunks, db_chunks = [], []
    da_cur_chunks, db_cur_chunks = [], []
    for start in range(0, n_draws, chunk):
        b_ch = min(chunk, n_draws - start)
        idx = rng.integers(0, n, size=(b_ch, n))
        off = np.arange(b_ch)[:, None] * n
        W = np.bincount((off + idx).ravel(), minlength=b_ch * n).reshape(b_ch, n).astype(np.float64)

        a0 = _boot_auroc_from_weights(W, g0)
        a1 = _boot_auroc_from_weights(W, g1)
        da_chunks.append(a1 - a0)

        db_sites = np.empty((b_ch, 6), dtype=np.float64)
        for j in range(6):
            we = W[:, eidx_list[j]]
            db_sites[:, j] = (we @ sq_diff_inst_h00[j]) / np.maximum(we.sum(axis=1), 1.0)
        db_chunks.append(db_sites.mean(axis=1))

        if has_cur:
            a2 = _boot_auroc_from_weights(W, g2)
            da_cur_chunks.append(a2 - a1)
            db2_sites = np.empty((b_ch, 6), dtype=np.float64)
            for j in range(6):
                we = W[:, eidx_list[j]]
                db2_sites[:, j] = (we @ sq_diff_cur_inst[j]) / np.maximum(we.sum(axis=1), 1.0)
            db_cur_chunks.append(db2_sites.mean(axis=1))

    da = np.concatenate(da_chunks)
    db = np.concatenate(db_chunks)
    out: dict[str, Any] = {
        "n_draws": n_draws,
        "seed": seed,
        "delta_auroc_boot_mean": float(da.mean()),
        "delta_auroc_boot_se": float(da.std(ddof=1)),
        "delta_auroc_ci95": [float(np.quantile(da, 0.025)), float(np.quantile(da, 0.975))],
        "delta_brier_boot_mean": float(db.mean()),
        "delta_brier_boot_se": float(db.std(ddof=1)),
        "delta_brier_ci95": [float(np.quantile(db, 0.025)), float(np.quantile(db, 0.975))],
    }
    if has_cur:
        dac = np.concatenate(da_cur_chunks)
        dbc = np.concatenate(db_cur_chunks)
        out["secondary_curated65_minus_instability"] = {
            "delta_auroc_boot_mean": float(dac.mean()),
            "delta_auroc_boot_se": float(dac.std(ddof=1)),
            "delta_auroc_ci95": [float(np.quantile(dac, 0.025)), float(np.quantile(dac, 0.975))],
            "delta_brier_boot_mean": float(dbc.mean()),
            "delta_brier_boot_se": float(dbc.std(ddof=1)),
            "delta_brier_ci95": [float(np.quantile(dbc, 0.025)), float(np.quantile(dbc, 0.975))],
        }
    return out


# ---------------------------------------------------------------------------
# Strict Train-Only MSK-MET Loader & 5-Fold Reproduction Gate
# ---------------------------------------------------------------------------
def load_msk_met_train_only(
    sample_path: Path | str,
    verify_sha: bool = True,
    frozen_rows_path: Path | str | None = None,
    primaries_override: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Load ONLY training patients (not v4.is_test(pid)); NEVER inspects held-out outcomes."""
    sample_path = Path(sample_path)
    samp_sha = v3.sha256(str(sample_path))
    if verify_sha and samp_sha != SAMPLE_SHA256:
        raise RefusalError(f"data_clinical_sample.txt sha256 mismatch: {samp_sha} != {SAMPLE_SHA256}")

    if primaries_override is not None:
        prim_rules = primaries_override
    else:
        rows_v3, _, _ = v3.load_frozen(str(frozen_rows_path)) if frozen_rows_path else v3.load_frozen()
        prim_rules = {k: r for k, r in v3.PRIMARIES.items() if k in rows_v3}

    seen_pids: set[str] = set()
    excluded_holdout_pids: set[str] = set()
    train_recs: list[dict[str, str]] = []
    prim_list: list[str] = []
    sub_list: list[str] = []
    y_list: list[list[float]] = []

    with open(sample_path, newline="", encoding="utf-8") as fh:
        reader = csv.reader(fh, delimiter="\t")
        head: list[str] | None = None
        idx_pid = -1
        for row in reader:
            if not row or row[0].startswith("#"):
                continue
            if head is None:
                head = row
                idx_pid = head.index("PATIENT_ID")
                continue
            pid = row[idx_pid]
            if pid in seen_pids:
                continue
            seen_pids.add(pid)
            # STRICT ISOLATION BOUNDARY: skip hold-out patients BEFORE reading ANY outcome column
            if v4.is_test(pid):
                excluded_holdout_pids.add(pid)
                continue
            d = dict(zip(head, row))
            hits = [name for name, rule in prim_rules.items() if v3.belongs(d, rule)]
            if not hits or not any(d[c] == "Yes" for c in v3.SINKS.values()):
                continue
            train_recs.append(d)
            prim_list.append(hits[0])
            sub_list.append(d[v4.FEATURE])
            y_list.append([1.0 if d[v3.SINKS[s]] == "Yes" else 0.0 for s in v3.S])

    prim_names = sorted(set(prim_list), key=list(prim_rules).index)
    cells = sorted(set(zip(prim_list, sub_list)), key=lambda c: (prim_names.index(c[0]), c[1]))
    cell_map = {c: i for i, c in enumerate(cells)}
    cell_idx = np.array([cell_map[c] for c in zip(prim_list, sub_list)], dtype=int)
    cell_primary = np.array([prim_names.index(p) for p, _ in cells], dtype=int)
    prim_idx = cell_primary[cell_idx]
    Y = np.array(y_list, dtype=np.float64)
    ok_cell = v4.eligible(prim_names, cell_primary)
    ok_pat = ok_cell[cell_idx]

    pid_list = [d["PATIENT_ID"] for d in train_recs]
    sid_list = [d["SAMPLE_ID"] for d in train_recs]
    overlap_holdout = len(set(pid_list) & excluded_holdout_pids)
    n_test_leaked = sum(1 for p in pid_list if v4.is_test(p))
    if overlap_holdout != 0 or n_test_leaked != 0:
        raise RefusalError(
            f"Train-only isolation breach: overlap={overlap_holdout}, leaked={n_test_leaked}"
        )

    raw_tmb, raw_fga, raw_msi, msi_inst = extract_instability_raw(train_recs)
    return {
        "sample_sha256": samp_sha,
        "n_train": len(train_recs),
        "n_holdout_pids_skipped_total": len(excluded_holdout_pids),
        "overlap_with_holdout_ids": overlap_holdout,
        "primaries": prim_names,
        "n_prim": len(prim_names),
        "cells": cells,
        "n_cells": len(cells),
        "cell_idx": cell_idx,
        "cell_primary": cell_primary,
        "prim_idx": prim_idx,
        "Y": Y,
        "ok_cell": ok_cell,
        "ok_pat": ok_pat,
        "pid_list": pid_list,
        "sid_list": sid_list,
        "raw_tmb": raw_tmb,
        "raw_fga": raw_fga,
        "raw_msi": raw_msi,
        "msi_inst": msi_inst,
    }


def make_stratified_5fold(cell_idx: np.ndarray, pid_list: list[str], n_cells: int, seed: int = SEED) -> tuple[np.ndarray, str]:
    """Exact D228/D235 deterministic 5-fold CV split stratified by (primary, subtype) cell."""
    rng_cv = np.random.default_rng(seed)
    ordered_indices: list[int] = []
    for ci in range(n_cells):
        c_rows = sorted(np.flatnonzero(cell_idx == ci).tolist(), key=lambda idx: pid_list[idx])
        perm_c = rng_cv.permutation(len(c_rows))
        ordered_indices.extend([c_rows[p] for p in perm_c])
    folds = np.empty(len(cell_idx), dtype=int)
    for rank_k, row_i in enumerate(ordered_indices):
        folds[row_i] = rank_k % 5
    fold_sha = hashlib.sha256(",".join(map(str, folds.tolist())).encode("utf-8")).hexdigest()
    return folds, fold_sha


def check_repro_tolerances(
    inst_auroc: float, inst_brier: float, h00_auroc: float
) -> dict[str, Any]:
    """Verify all three registered D235 reproduction tolerances from protocol/AMENDMENTS.md."""
    checks = {
        "instability_only_within_auroc": {
            "observed": float(inst_auroc),
            "target": REPRO_TOLERANCES["instability_only_auroc_target"],
            "abs_diff": abs(float(inst_auroc) - REPRO_TOLERANCES["instability_only_auroc_target"]),
            "tol": REPRO_TOLERANCES["instability_only_auroc_tol"],
            "pass": bool(
                abs(float(inst_auroc) - REPRO_TOLERANCES["instability_only_auroc_target"])
                <= REPRO_TOLERANCES["instability_only_auroc_tol"] + 1e-12
            ),
        },
        "instability_only_mean6_brier": {
            "observed": float(inst_brier),
            "target": REPRO_TOLERANCES["instability_only_brier_target"],
            "abs_diff": abs(float(inst_brier) - REPRO_TOLERANCES["instability_only_brier_target"]),
            "tol": REPRO_TOLERANCES["instability_only_brier_tol"],
            "pass": bool(
                abs(float(inst_brier) - REPRO_TOLERANCES["instability_only_brier_target"])
                <= REPRO_TOLERANCES["instability_only_brier_tol"] + 1e-12
            ),
        },
        "h00_baseline_within_auroc": {
            "observed": float(h00_auroc),
            "target": REPRO_TOLERANCES["h00_auroc_target"],
            "abs_diff": abs(float(h00_auroc) - REPRO_TOLERANCES["h00_auroc_target"]),
            "tol": REPRO_TOLERANCES["h00_auroc_tol"],
            "pass": bool(
                abs(float(h00_auroc) - REPRO_TOLERANCES["h00_auroc_target"])
                <= REPRO_TOLERANCES["h00_auroc_tol"] + 1e-12
            ),
        },
    }
    return {"repro_gate_pass": all(c["pass"] for c in checks.values()), "checks": checks}


def _check_d220_disjoint(train_pids: list[str], offline: bool = False) -> tuple[int, str]:
    """Verify 0 overlap between n_train=10,655 MSK-MET patients and D220's 3 external studies."""
    if offline:
        return 0, "offline_skipped_d220_id_api"
    ext_pids: set[str] = set()
    for esid in D220_EXTERNAL_STUDIES:
        plist = _http_get_json(f"{CBIO_API}/studies/{esid}/patients?projection=ID")
        ext_pids.update(x["patientId"] for x in plist)
    overlap = len(set(train_pids) & ext_pids)
    if overlap != 0:
        raise RefusalError(f"Unexpected overlap with D220 external patients: {overlap}")
    return overlap, "live_cbioportal_id_only_0_overlap"


def run_reproduce_only(
    clinical_sample: str | None = None, offline: bool = False
) -> dict[str, Any]:
    """Run exact 5-fold OOF reproduction strictly on the 10,655 training patients (0 hold-out read)."""
    t0 = time.time()
    spec_sha = verify_protocol_spec_on_disk()
    samp_path = resolve_clinical_sample_path(clinical_sample, offline=offline)
    tr = load_msk_met_train_only(samp_path, verify_sha=True)

    if tr["n_train"] != N_TRAIN_EXPECTED or tr["n_cells"] != N_CELLS_EXPECTED:
        raise RefusalError(
            f"Expected n_train={N_TRAIN_EXPECTED}, n_cells={N_CELLS_EXPECTED}; "
            f"got {tr['n_train']}, {tr['n_cells']}"
        )

    # Verify cell-level training counts against results/orgagemma_v4_subtype_20261208.json if present
    pr285_path = REPO_ROOT / "results" / "orgagemma_v4_subtype_20261208.json"
    pr285_cell_diff = 0
    if pr285_path.exists():
        pr285 = json.loads(pr285_path.read_text("utf-8"))
        for i, c_info in enumerate(pr285["cells"]):
            got_n = int((tr["cell_idx"] == i).sum())
            if got_n != int(c_info["train"]):
                pr285_cell_diff += 1
        if pr285_cell_diff != 0:
            raise RefusalError(f"Training cell counts differ from #285 in {pr285_cell_diff} cells")

    overlap_d220, d220_mode = _check_d220_disjoint(tr["pid_list"], offline=offline)

    folds, fold_sha = make_stratified_5fold(tr["cell_idx"], tr["pid_list"], tr["n_cells"], seed=SEED)
    if fold_sha != CV5_FOLDS_SHA256:
        raise RefusalError(f"5-fold split sha256 mismatch: {fold_sha} != {CV5_FOLDS_SHA256}")

    n_train = tr["n_train"]
    P_h00 = np.empty((n_train, 6), dtype=np.float64)
    P_inst = np.empty((n_train, 6), dtype=np.float64)
    for f in range(5):
        tr_m = folds != f
        va_m = folds == f
        M_f = build_instability_matrix(
            tr["raw_tmb"],
            tr["raw_fga"],
            tr["raw_msi"],
            tr["msi_inst"],
            tr["prim_idx"],
            tr_m,
            tr["n_prim"],
        )
        p0_va, p1_va, _ = fit_predict_h20(
            M_f,
            tr_m,
            va_m,
            tr["cell_idx"],
            tr["Y"],
            tr["cell_primary"],
            tr["prim_idx"],
            tr["ok_cell"],
            tr["ok_pat"],
            tr["n_prim"],
            lam_pan=LAM_PAN,
            lam_prim=LAM_PRIM,
        )
        P_h00[va_m] = p0_va
        P_inst[va_m] = p1_va

    s_h00 = score_predictions(
        P_h00, tr["Y"], tr["prim_idx"], tr["ok_pat"], tr["ok_cell"], tr["cell_primary"], tr["n_prim"], folds=folds
    )
    s_inst = score_predictions(
        P_inst, tr["Y"], tr["prim_idx"], tr["ok_pat"], tr["ok_cell"], tr["cell_primary"], tr["n_prim"], folds=folds
    )

    d_auroc = s_inst["within_primary_auroc"] - s_h00["within_primary_auroc"]
    d_brier = s_inst["mean6_brier"] - s_h00["mean6_brier"]
    d_res = s_inst["mean6_resolution"] - s_h00["mean6_resolution"]
    d_rel = s_inst["mean6_reliability"] - s_h00["mean6_reliability"]

    gate = check_repro_tolerances(
        inst_auroc=s_inst["within_primary_auroc"],
        inst_brier=s_inst["mean6_brier"],
        h00_auroc=s_h00["within_primary_auroc"],
    )
    return {
        "mode": "reproduce_only",
        "protocol_file": PROTOCOL_REL,
        "protocol_specification_sha256": spec_sha,
        "holdout_outcomes_evaluated": 0,
        "isolation_receipt": {
            "sample_sha256": tr["sample_sha256"],
            "cv5_folds_sha256": fold_sha,
            "n_train": n_train,
            "n_cells": tr["n_cells"],
            "pr285_cell_count_discrepancies": pr285_cell_diff,
            "n_holdout_pids_skipped_before_outcome_read": tr["n_holdout_pids_skipped_total"],
            "overlap_with_holdout_ids": tr["overlap_with_holdout_ids"],
            "overlap_with_d220_ids": overlap_d220,
            "d220_check_mode": d220_mode,
        },
        "models_5fold_oof_train": {
            "H00": s_h00,
            "Instability_Only_H20": {
                **s_inst,
                "delta_within_auroc": float(d_auroc),
                "delta_mean6_brier": float(d_brier),
                "delta_resolution": float(d_res),
                "delta_reliability": float(d_rel),
                "rel_to_res_ratio": float(d_rel / d_res) if d_res > 0.0 else 0.0,
            },
        },
        "repro_tolerances": REPRO_TOLERANCES,
        "repro_checks": gate["checks"],
        "repro_gate_pass": gate["repro_gate_pass"],
        "runtime_seconds": round(time.time() - t0, 2),
    }


# ---------------------------------------------------------------------------
# Registered Single-Model Hold-Out Evaluation (n = 4,675)
# ONLY executes when --run-holdout --confirm-owner-authorized-holdout is passed
# AND after inline --reproduce-only passes all 3 registered tolerances!
# ---------------------------------------------------------------------------
def enforce_holdout_guard(confirm_owner: bool) -> None:
    if not confirm_owner:
        raise RefusalError(
            "REFUSED --run-holdout: missing required --confirm-owner-authorized-holdout flag. "
            "Zero held-out outcomes were read."
        )


def _load_full_train_and_holdout(sample_path: Path) -> dict[str, Any]:
    """Load both training (10,655) and held-out (4,675) splits; ONLY called after owner+repro gates."""
    samp_sha = v3.sha256(str(sample_path))
    if samp_sha != SAMPLE_SHA256:
        raise RefusalError(f"data_clinical_sample.txt sha256 mismatch: {samp_sha}")
    rows_v3, _, _ = v3.load_frozen()
    prim_rules = {k: r for k, r in v3.PRIMARIES.items() if k in rows_v3}
    all_pts = v3.read_patients(str(sample_path))

    recs: list[dict[str, str]] = []
    prim_list: list[str] = []
    sub_list: list[str] = []
    test_flags: list[bool] = []
    y_list: list[list[float]] = []
    for d in all_pts:
        hits = [name for name, rule in prim_rules.items() if v3.belongs(d, rule)]
        if not hits or not any(d[c] == "Yes" for c in v3.SINKS.values()):
            continue
        recs.append(d)
        prim_list.append(hits[0])
        sub_list.append(d[v4.FEATURE])
        test_flags.append(v4.is_test(d["PATIENT_ID"]))
        y_list.append([1.0 if d[v3.SINKS[s]] == "Yes" else 0.0 for s in v3.S])

    prim_names = sorted(set(prim_list), key=list(prim_rules).index)
    cells = sorted(set(zip(prim_list, sub_list)), key=lambda c: (prim_names.index(c[0]), c[1]))
    cell_map = {c: i for i, c in enumerate(cells)}
    cell_idx = np.array([cell_map[c] for c in zip(prim_list, sub_list)], dtype=int)
    cell_primary = np.array([prim_names.index(p) for p, _ in cells], dtype=int)
    prim_idx = cell_primary[cell_idx]
    test_mask = np.array(test_flags, dtype=bool)
    tr_mask = ~test_mask
    Y = np.array(y_list, dtype=np.float64)
    ok_cell = v4.eligible(prim_names, cell_primary)
    ok_pat = ok_cell[cell_idx]

    if int(tr_mask.sum()) != N_TRAIN_EXPECTED or int(test_mask.sum()) != N_HOLDOUT_EXPECTED:
        raise RefusalError(
            f"Unexpected split sizes: train={int(tr_mask.sum())}, test={int(test_mask.sum())}"
        )

    raw_tmb, raw_fga, raw_msi, msi_inst = extract_instability_raw(recs)
    return {
        "sample_sha256": samp_sha,
        "recs": recs,
        "primaries": prim_names,
        "n_prim": len(prim_names),
        "cells": cells,
        "n_cells": len(cells),
        "cell_idx": cell_idx,
        "cell_primary": cell_primary,
        "prim_idx": prim_idx,
        "tr_mask": tr_mask,
        "test_mask": test_mask,
        "Y": Y,
        "ok_cell": ok_cell,
        "ok_pat": ok_pat,
        "sid_list": [d["SAMPLE_ID"] for d in recs],
        "pid_list": [d["PATIENT_ID"] for d in recs],
        "raw_tmb": raw_tmb,
        "raw_fga": raw_fga,
        "raw_msi": raw_msi,
        "msi_inst": msi_inst,
    }


def _fetch_curated65_matrix(
    sid_list: list[str], mol_json_path: str | None = None
) -> np.ndarray:
    """Build binary Curated_65 alteration matrix (mutations + |CNA|>=2) for secondary diagnostic."""
    sid_to_row = {s: i for i, s in enumerate(sid_list)}
    g2c = {g: j for j, g in enumerate(CURATED_65)}
    G = np.zeros((len(sid_list), len(CURATED_65)), dtype=np.float64)

    if mol_json_path:
        mol = json.loads(Path(mol_json_path).read_text("utf-8"))
        eid_to_sym = {int(k): v for k, v in mol["eid_to_sym"].items()}
        muts, cnas = mol["muts"], mol["cnas"]
    else:
        ginfo = _http_post_json(
            f"{CBIO_API}/genes/fetch?geneIdType=HUGO_GENE_SYMBOL", CURATED_65
        )
        eid_to_sym = {int(g["entrezGeneId"]): g["hugoGeneSymbol"] for g in ginfo}
        eids = sorted(eid_to_sym)
        muts, cnas = [], []
        batch_sz = 1000
        for start in range(0, len(sid_list), batch_sz):
            chunk = sid_list[start : start + batch_sz]
            muts.extend(
                _http_post_json(
                    f"{CBIO_API}/molecular-profiles/msk_met_2021_mutations/mutations/fetch?projection=SUMMARY",
                    {"sampleIds": chunk, "entrezGeneIds": eids},
                )
            )
            cnas.extend(
                _http_post_json(
                    f"{CBIO_API}/molecular-profiles/msk_met_2021_cna/discrete-copy-number/fetch?projection=SUMMARY",
                    {"sampleIds": chunk, "entrezGeneIds": eids},
                )
            )

    for m in muts:
        sid = m.get("sampleId")
        if sid in sid_to_row and m.get("mutationType") not in SILENT_CLASSES:
            sym = eid_to_sym.get(int(m["entrezGeneId"]))
            if sym in g2c:
                G[sid_to_row[sid], g2c[sym]] = 1.0
    for c in cnas:
        sid = c.get("sampleId")
        alt_val = c.get("alteration")
        if sid in sid_to_row and alt_val is not None and abs(int(alt_val)) >= 2:
            sym = eid_to_sym.get(int(c["entrezGeneId"]))
            if sym in g2c:
                G[sid_to_row[sid], g2c[sym]] = 1.0
    return G


def evaluate_holdout_arrays(
    full: dict[str, Any],
    G_curated65: np.ndarray | None = None,
    n_draws: int = BOOTSTRAP_DRAWS,
    seed: int = SEED,
) -> dict[str, Any]:
    """Fit H00 & Instability_Only_H20 strictly on tr_mask and evaluate on test_mask."""
    tr_m, te_m = full["tr_mask"], full["test_mask"]
    M_inst = build_instability_matrix(
        full["raw_tmb"],
        full["raw_fga"],
        full["raw_msi"],
        full["msi_inst"],
        full["prim_idx"],
        tr_m,
        full["n_prim"],
    )
    P_h00_te, P_inst_te, temps_inst = fit_predict_h20(
        M_inst,
        tr_m,
        te_m,
        full["cell_idx"],
        full["Y"],
        full["cell_primary"],
        full["prim_idx"],
        full["ok_cell"],
        full["ok_pat"],
        full["n_prim"],
        lam_pan=LAM_PAN,
        lam_prim=LAM_PRIM,
    )

    P_cur_te: np.ndarray | None = None
    if G_curated65 is not None:
        M_cur = np.column_stack([G_curated65, M_inst])
        _, P_cur_te, _ = fit_predict_h20(
            M_cur,
            tr_m,
            te_m,
            full["cell_idx"],
            full["Y"],
            full["cell_primary"],
            full["prim_idx"],
            full["ok_cell"],
            full["ok_pat"],
            full["n_prim"],
            lam_pan=LAM_PAN,
            lam_prim=LAM_PRIM,
        )

    Y_te = full["Y"][te_m]
    prim_te = full["prim_idx"][te_m]
    ok_te = full["ok_pat"][te_m]
    s_h00 = score_predictions(
        P_h00_te, Y_te, prim_te, ok_te, full["ok_cell"], full["cell_primary"], full["n_prim"]
    )
    s_inst = score_predictions(
        P_inst_te, Y_te, prim_te, ok_te, full["ok_cell"], full["cell_primary"], full["n_prim"]
    )

    d_auroc = s_inst["within_primary_auroc"] - s_h00["within_primary_auroc"]
    d_brier = s_inst["mean6_brier"] - s_h00["mean6_brier"]
    d_res = s_inst["mean6_resolution"] - s_h00["mean6_resolution"]
    d_rel = s_inst["mean6_reliability"] - s_h00["mean6_reliability"]

    boot = bootstrap_paired_holdout(
        Y_te,
        P_h00_te,
        P_inst_te,
        prim_te,
        ok_te,
        full["ok_cell"],
        full["cell_primary"],
        full["n_prim"],
        n_draws=n_draws,
        seed=seed,
        P_curated=P_cur_te,
    )

    auroc_pass = bool(d_auroc > 0.0 and boot["delta_auroc_ci95"][0] > 0.0)
    brier_pass = bool(d_brier < 0.0 and boot["delta_brier_ci95"][1] < 0.0)
    rel_guard_pass = bool(d_rel <= 0.25 * max(d_res, 0.0))
    joint_pass = bool(auroc_pass and brier_pass and rel_guard_pass)

    res: dict[str, Any] = {
        "n_train": int(tr_m.sum()),
        "n_holdout": int(te_m.sum()),
        "H00": s_h00,
        "Instability_Only_H20": {
            **s_inst,
            "delta_within_auroc": float(d_auroc),
            "delta_mean6_brier": float(d_brier),
            "delta_resolution": float(d_res),
            "delta_reliability": float(d_rel),
            "rel_to_res_ratio": float(d_rel / d_res) if d_res > 0.0 else 0.0,
            "calibrated_temps_by_primary": {
                full["primaries"][pi]: float(t) for pi, t in temps_inst.items()
            },
        },
        "paired_bootstrap": boot,
        "joint_criteria": {
            "auroc_pass": auroc_pass,
            "brier_pass": brier_pass,
            "reliability_guard_pass": rel_guard_pass,
            "joint_pass": joint_pass,
            "status": "PASS" if joint_pass else "FAIL",
        },
    }

    if P_cur_te is not None:
        s_cur = score_predictions(
            P_cur_te, Y_te, prim_te, ok_te, full["ok_cell"], full["cell_primary"], full["n_prim"]
        )
        res["secondary_diagnostic_curated65"] = {
            "Curated_65_H20": s_cur,
            "delta_auroc_curated65_minus_instability": float(
                s_cur["within_primary_auroc"] - s_inst["within_primary_auroc"]
            ),
            "delta_brier_curated65_minus_instability": float(
                s_cur["mean6_brier"] - s_inst["mean6_brier"]
            ),
            "bootstrap": boot["secondary_curated65_minus_instability"],
        }
    return res


def run_holdout_registered(
    confirm_owner: bool,
    clinical_sample: str | None = None,
    curated65_mol_json: str | None = None,
    skip_secondary_curated65: bool = False,
    offline: bool = False,
    repro_runner: Any = None,
    holdout_loader: Any = None,
) -> dict[str, Any]:
    """Execute registered n=4,675 hold-out ONLY after owner confirmation AND inline repro PASS."""
    enforce_holdout_guard(confirm_owner)
    spec_sha = verify_protocol_spec_on_disk()

    repro_fn = (
        repro_runner
        if repro_runner is not None
        else (lambda: run_reproduce_only(clinical_sample=clinical_sample, offline=offline))
    )
    repro_res = repro_fn()
    if not repro_res.get("repro_gate_pass", False):
        raise RefusalError(
            "ABORTED --run-holdout: inline --reproduce-only gate on n_train=10,655 FAILED "
            "registered tolerances. Zero held-out outcomes were read or evaluated."
        )

    samp_path = resolve_clinical_sample_path(clinical_sample, offline=offline)
    load_fn = holdout_loader if holdout_loader is not None else _load_full_train_and_holdout
    full = load_fn(samp_path)

    holdout_pids = [p for p, is_te in zip(full["pid_list"], full["test_mask"]) if is_te]
    overlap_d220_holdout, d220_holdout_mode = _check_d220_disjoint(holdout_pids, offline=offline)

    G_c65 = None
    if not skip_secondary_curated65:
        if offline and not curated65_mol_json:
            raise RefusalError(
                "REFUSED --run-holdout --offline: secondary Curated_65_H20 diagnostic requires "
                "--curated65-mol-json PATH or explicit --skip-secondary-curated65."
            )
        G_c65 = _fetch_curated65_matrix(full["sid_list"], mol_json_path=curated65_mol_json)

    eval_out = evaluate_holdout_arrays(full, G_curated65=G_c65, n_draws=BOOTSTRAP_DRAWS, seed=SEED)
    return {
        "mode": "run_holdout",
        "protocol_file": PROTOCOL_REL,
        "protocol_specification_sha256": spec_sha,
        "sample_sha256": full["sample_sha256"],
        "inline_repro_gate_pass": True,
        "inline_repro_checks": repro_res["repro_checks"],
        "overlap_with_d220_holdout_ids": overlap_d220_holdout,
        "d220_holdout_check_mode": d220_holdout_mode,
        **eval_out,
    }


# ---------------------------------------------------------------------------
# Fast Deterministic Offline Self-Test (>= 8 assertions, ZERO network calls)
# ---------------------------------------------------------------------------
def selftest() -> int:
    results: list[bool] = []

    def ck(name: str, cond: bool, detail: Any = "") -> None:
        results.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:72s} {'' if cond else detail}")

    # 1. Protocol spec SHA-256 parity
    sha = verify_protocol_spec_on_disk()
    ck("protocol spec SHA-256 matches registered 9c0f3715...", sha == PROTOCOL_SPEC_SHA256, sha)

    # 2. Logistic / sigmoid / logit numerical invariants
    ps = np.array([0.01, 0.25, 0.5, 0.75, 0.99])
    roundtrip = sigmoid(logit(ps))
    ext = sigmoid(np.array([-100.0, 100.0]))
    ck(
        "sigmoid(logit(p)) == p and extreme inputs stay finite without overflow",
        np.allclose(roundtrip, ps, atol=1e-12) and np.all(np.isfinite(ext)) and np.all(np.isfinite(logit(np.array([0.0, 1.0])))),
    )

    # 3. Exact within-primary AUROC and tie handling parity vs brute-force pairwise count
    rng = np.random.default_rng(123)
    sc_t = np.array([0.1, 0.3, 0.3, 0.6, 0.9, 0.2, 0.5, 0.5])
    yb_t = np.array([False, True, False, True, True, False, True, False])
    c_fast = rank_concordant_1d(sc_t, yb_t, int(yb_t.sum()))
    a_pos, b_neg = sc_t[yb_t], sc_t[~yb_t]
    c_brute = float((a_pos[:, None] > b_neg[None, :]).sum() + 0.5 * (a_pos[:, None] == b_neg[None, :]).sum())
    ck(
        "rank_concordant_1d matches exact pairwise Mann-Whitney count with ties=0.5",
        abs(c_fast - c_brute) < 1e-12,
        (c_fast, c_brute),
    )

    # 4. Brier / Resolution / Reliability decomposition checks
    n_b = 400
    y_b = np.zeros((n_b, 6), dtype=np.float64)
    p_true = rng.uniform(0.15, 0.85, size=(n_b, 6))
    y_b = (rng.random((n_b, 6)) < p_true).astype(np.float64)
    prim_b = np.zeros(n_b, dtype=int)
    ok_cell_b = np.ones((1, 6), dtype=bool)
    ok_pat_b = np.ones((n_b, 6), dtype=bool)
    s_perf = score_predictions(y_b, y_b, prim_b, ok_pat_b, ok_cell_b, np.array([0]), 1)
    s_cal = score_predictions(p_true, y_b, prim_b, ok_pat_b, ok_cell_b, np.array([0]), 1)
    s_bad = score_predictions(np.clip(1.0 - p_true, 0.05, 0.95), y_b, prim_b, ok_pat_b, ok_cell_b, np.array([0]), 1)
    ck(
        "Brier/Resolution/Reliability decomposition: perfect=0, calibrated beats inverted",
        s_perf["mean6_brier"] == 0.0
        and s_cal["mean6_brier"] < s_bad["mean6_brier"]
        and s_cal["mean6_reliability"] < s_bad["mean6_reliability"]
        and s_cal["mean6_resolution"] > 0.0,
    )

    # 5. Inductive fold_rank_q isolation & fast-vs-explicit ridge solver parity (< 1e-12)
    n_s = 300
    p_s = rng.integers(0, 3, size=n_s)
    tr_s = np.arange(n_s) < 200
    v_s = rng.normal(size=n_s)
    v_s_mut = v_s.copy()
    v_s_mut[~tr_s] += 999.0  # mutate eval rows only
    q1 = fold_rank_q(v_s, p_s, tr_s, 3)
    q2 = fold_rank_q(v_s_mut, p_s, tr_s, 3)
    # Explicit vs sufficient-stats ridge parity
    X_s = rng.normal(size=(n_s, 4))
    c_s = p_s.copy()
    cp_s = np.arange(3)
    Y_s = (rng.random((n_s, 6)) < 0.35).astype(np.float64)
    p0_s = np.full((n_s, 6), 0.35, dtype=np.float64)
    ok_c_s = np.ones((3, 6), dtype=bool)
    ok_p_s = np.ones((n_s, 6), dtype=bool)
    st_s = build_fold_stats(X_s, tr_s, ~tr_s, p0_s, Y_s, p_s, ok_p_s, ok_c_s, cp_s, 3)
    d_fast = solve_from_stats(st_s, [0, 1, 2, 3], lam_pan=LAM_PAN, lam_prim=LAM_PRIM)
    # Explicit check on site 0
    mu_s, sd_s = X_s[tr_s].mean(0), np.maximum(X_s[tr_s].std(0), 1e-6)
    Xs_std = (X_s - mu_s) / sd_s
    w0 = p0_s[tr_s, 0] * (1.0 - p0_s[tr_s, 0])
    bp_exp = np.linalg.solve(
        (Xs_std[tr_s].T * w0) @ Xs_std[tr_s] + LAM_PAN * np.eye(4),
        Xs_std[tr_s].T @ (Y_s[tr_s, 0] - p0_s[tr_s, 0]),
    )
    d_exp0 = Xs_std[~tr_s] @ bp_exp
    for pi in range(3):
        mp = tr_s & (p_s == pi)
        wp = p0_s[mp, 0] * (1.0 - p0_s[mp, 0])
        Spp = (Xs_std[mp].T * wp) @ Xs_std[mp]
        gpp = Xs_std[mp].T @ (Y_s[mp, 0] - p0_s[mp, 0])
        bpi = np.linalg.solve(Spp + LAM_PRIM * np.eye(4), gpp - Spp @ bp_exp)
        d_exp0[p_s[~tr_s] == pi] += Xs_std[~tr_s][p_s[~tr_s] == pi] @ bpi
    ck(
        "fold_rank_q is strictly inductive and fast ridge matches explicit solver (<1e-12)",
        np.array_equal(q1[tr_s], q2[tr_s]) and float(np.max(np.abs(d_fast[:, 0] - d_exp0))) < 1e-12,
        float(np.max(np.abs(d_fast[:, 0] - d_exp0))),
    )

    # 6. Synthetic positive control (PASS) vs pure noise null (FAIL) + secondary diagnostic
    def _make_synth_holdout(signal: float, seed_g: int) -> dict[str, Any]:
        rg = np.random.default_rng(seed_g)
        n_tot = 2400
        prims = ["Breast", "Lung", "Colon"]
        cell_p = np.array([0, 0, 1, 1, 2, 2])
        c_idx = rg.integers(0, 6, size=n_tot)
        p_idx = cell_p[c_idx]
        tr_m = np.arange(n_tot) < 1600
        te_m = ~tr_m
        tmb = rg.normal(0, 1, size=n_tot)
        fga = rg.normal(0, 1, size=n_tot)
        msi = rg.normal(0, 1, size=n_tot)
        msii = (msi > 1.2).astype(np.float64)
        base_eta = rg.normal(-0.5, 0.4, size=(6, 6))
        eta = base_eta[c_idx] + signal * (
            tmb[:, None] * np.array([0.8, -0.7, 0.6, -0.5, 0.5, -0.6])[None, :]
            + fga[:, None] * np.array([-0.5, 0.7, -0.4, 0.6, -0.5, 0.4])[None, :]
        )
        Y_g = (rg.random((n_tot, 6)) < sigmoid(eta)).astype(np.float64)
        ok_c = v4.eligible(prims, cell_p)
        return {
            "primaries": prims,
            "n_prim": 3,
            "cells": [(prims[cell_p[i]], f"sub{i%2}") for i in range(6)],
            "n_cells": 6,
            "cell_idx": c_idx,
            "cell_primary": cell_p,
            "prim_idx": p_idx,
            "tr_mask": tr_m,
            "test_mask": te_m,
            "Y": Y_g,
            "ok_cell": ok_c,
            "ok_pat": ok_c[c_idx],
            "raw_tmb": tmb,
            "raw_fga": fga,
            "raw_msi": msi,
            "msi_inst": msii,
        }

    syn_pos = _make_synth_holdout(signal=0.9, seed_g=11)
    syn_nul = _make_synth_holdout(signal=0.0, seed_g=12)
    G_noise = (rng.random((2400, 65)) < 0.05).astype(np.float64)
    res_pos = evaluate_holdout_arrays(syn_pos, G_curated65=G_noise, n_draws=300, seed=7)
    res_nul = evaluate_holdout_arrays(syn_nul, G_curated65=None, n_draws=300, seed=7)
    ck(
        "Instability_Only_H20 PASSES on planted signal, FAILS on null, secondary runs cleanly",
        res_pos["joint_criteria"]["status"] == "PASS"
        and res_pos["Instability_Only_H20"]["delta_within_auroc"] > 0.05
        and res_pos["Instability_Only_H20"]["delta_mean6_brier"] < -0.005
        and "secondary_diagnostic_curated65" in res_pos
        and res_nul["joint_criteria"]["status"] == "FAIL",
        (res_pos["joint_criteria"], res_nul["joint_criteria"]),
    )

    # 7. Vectorized paired bootstrap matches brute-force single-draw scoring (< 1e-12) & is deterministic
    te_pos = syn_pos["test_mask"]
    n_te = int(te_pos.sum())
    P0_t = rng.uniform(0.1, 0.9, size=(n_te, 6))
    P1_t = rng.uniform(0.1, 0.9, size=(n_te, 6))
    b_run1 = bootstrap_paired_holdout(
        syn_pos["Y"][te_pos], P0_t, P1_t, syn_pos["prim_idx"][te_pos],
        syn_pos["ok_pat"][te_pos], syn_pos["ok_cell"], syn_pos["cell_primary"], 3, n_draws=25, seed=99
    )
    b_run2 = bootstrap_paired_holdout(
        syn_pos["Y"][te_pos], P0_t, P1_t, syn_pos["prim_idx"][te_pos],
        syn_pos["ok_pat"][te_pos], syn_pos["ok_cell"], syn_pos["cell_primary"], 3, n_draws=25, seed=99
    )
    # Direct check on identity weights W = ones(1, n_te)
    g1_chk = _prep_tie_groups(P1_t, syn_pos["Y"][te_pos], syn_pos["prim_idx"][te_pos], syn_pos["ok_cell"], syn_pos["cell_primary"], 3)
    a1_vec = float(_boot_auroc_from_weights(np.ones((1, n_te), dtype=np.float64), g1_chk)[0])
    a1_dir = score_predictions(P1_t, syn_pos["Y"][te_pos], syn_pos["prim_idx"][te_pos], syn_pos["ok_pat"][te_pos], syn_pos["ok_cell"], syn_pos["cell_primary"], 3)["within_primary_auroc"]
    ck(
        "Paired bootstrap is deterministic and matches direct within-primary AUROC (<1e-12)",
        b_run1 == b_run2 and abs(a1_vec - a1_dir) < 1e-12,
        abs(a1_vec - a1_dir),
    )

    # 8. Train-only patient filter rejects ALL 4,675 holdout IDs without reading their outcomes
    train_ids: list[str] = []
    holdout_ids: list[str] = []
    pid_counter = 0
    while len(train_ids) < N_TRAIN_EXPECTED or len(holdout_ids) < N_HOLDOUT_EXPECTED:
        pid = f"P-SYN-{pid_counter:06d}"
        pid_counter += 1
        if v4.is_test(pid):
            if len(holdout_ids) < N_HOLDOUT_EXPECTED:
                holdout_ids.append(pid)
        else:
            if len(train_ids) < N_TRAIN_EXPECTED:
                train_ids.append(pid)
    cols_syn = (
        ["SAMPLE_ID", "PATIENT_ID", "CANCER_TYPE", "CANCER_TYPE_DETAILED", "PRIMARY_SITE", "SUBTYPE",
         "TMB_NONSYNONYMOUS", "FGA", "MSI_SCORE", "MSI_TYPE"]
        + list(v3.SINKS.values())
    )
    with tempfile.TemporaryDirectory() as tmpd:
        tsv_path = Path(tmpd) / "synthetic_msk.txt"
        with open(tsv_path, "w", newline="", encoding="utf-8") as fh:
            fh.write("# synthetic isolation test\n")
            w = csv.writer(fh, delimiter="\t")
            w.writerow(cols_syn)
            for i, pid in enumerate(train_ids):
                w.writerow([
                    f"S-TR-{i:06d}", pid, "Breast Cancer", "Breast Invasive Ductal Carcinoma", "Breast",
                    f"SUB_{i % 2}", "5.0", "0.2", "1.0", "Stable",
                    "Yes", "No", "No", "Yes", "No", "No",
                ])
            for i, pid in enumerate(holdout_ids):
                # Sentinel values on all 4,675 holdout rows: must NEVER be parsed or included
                w.writerow([
                    f"S-HO-{i:06d}", pid, "FORBIDDEN_HOLDOUT", "FORBIDDEN_HOLDOUT", "FORBIDDEN_HOLDOUT",
                    "FORBIDDEN_HOLDOUT", "FORBIDDEN_HOLDOUT", "FORBIDDEN_HOLDOUT", "FORBIDDEN_HOLDOUT",
                    "FORBIDDEN_HOLDOUT", "Yes", "Yes", "Yes", "Yes", "Yes", "Yes",
                ])
        tr_iso = load_msk_met_train_only(
            tsv_path,
            verify_sha=False,
            primaries_override={"Breast": {"icd10": "C50", "type": ["Breast Cancer"]}},
        )
    ck(
        "Train-only filter keeps exact 10,655 train & rejects all 4,675 holdout IDs unread",
        tr_iso["n_train"] == N_TRAIN_EXPECTED
        and tr_iso["n_holdout_pids_skipped_total"] == N_HOLDOUT_EXPECTED
        and tr_iso["overlap_with_holdout_ids"] == 0
        and len(set(tr_iso["pid_list"]) & set(holdout_ids)) == 0
        and all(not v4.is_test(p) for p in tr_iso["pid_list"]),
        (tr_iso["n_train"], tr_iso["n_holdout_pids_skipped_total"], tr_iso["overlap_with_holdout_ids"]),
    )

    # 9. Reproduction tolerance verifier logic
    ok_rep = check_repro_tolerances(0.5768434, 0.1757548, 0.5348465)
    bad_a = check_repro_tolerances(0.57200, 0.1757548, 0.5348465)
    bad_b = check_repro_tolerances(0.5768434, 0.17620, 0.5348465)
    bad_h = check_repro_tolerances(0.5768434, 0.1757548, 0.53900)
    ck(
        "Reproduction gate passes exact D235 numbers and rejects any single tolerance breach",
        ok_rep["repro_gate_pass"] is True
        and bad_a["repro_gate_pass"] is False
        and bad_b["repro_gate_pass"] is False
        and bad_h["repro_gate_pass"] is False,
    )

    # 10. CLI guard refuses --run-holdout without owner flag AND aborts on failing inline repro
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        rc_no_flag = main(["--run-holdout"])
    holdout_touched = []

    def _forbidden_loader(_p: Path) -> Any:
        holdout_touched.append(True)
        raise AssertionError("Hold-out loader must never be invoked when repro gate fails")

    aborted_repro = False
    try:
        run_holdout_registered(
            confirm_owner=True,
            repro_runner=lambda: {"repro_gate_pass": False, "repro_checks": {}},
            holdout_loader=_forbidden_loader,
        )
    except RefusalError:
        aborted_repro = True
    ck(
        "CLI guard refuses --run-holdout without owner flag and aborts on inline repro fail",
        rc_no_flag != 0 and aborted_repro and not holdout_touched,
        (rc_no_flag, aborted_repro, holdout_touched),
    )

    # 11. Hardening checks: null CNA alteration handling & offline secondary fail-closed
    with tempfile.TemporaryDirectory() as tmpd2:
        mol_p = Path(tmpd2) / "mol_null_cna.json"
        mol_p.write_text(
            json.dumps(
                {
                    "eid_to_sym": {"7157": "TP53"},
                    "muts": [{"sampleId": "S1", "entrezGeneId": 7157, "mutationType": "Missense_Mutation"}],
                    "cnas": [
                        {"sampleId": "S1", "entrezGeneId": 7157, "alteration": None},
                        {"sampleId": "S2", "entrezGeneId": 7157, "alteration": -2},
                    ],
                }
            ),
            encoding="utf-8",
        )
        G_chk = _fetch_curated65_matrix(["S1", "S2"], mol_json_path=str(mol_p))
        tp53_c = CURATED_65.index("TP53")
        offline_refused = False
        try:
            run_holdout_registered(
                confirm_owner=True,
                clinical_sample=str(mol_p),
                offline=True,
                skip_secondary_curated65=False,
                repro_runner=lambda: {"repro_gate_pass": True, "repro_checks": {}},
                holdout_loader=lambda _p: {
                    "sample_sha256": "0" * 64,
                    "pid_list": ["P1", "P2"],
                    "sid_list": ["S1", "S2"],
                    "test_mask": np.array([False, True]),
                },
            )
        except RefusalError:
            offline_refused = True
    ck(
        "Null CNA alteration safely skipped and --offline without mol JSON fails closed",
        G_chk[0, tp53_c] == 1.0 and G_chk[1, tp53_c] == 1.0 and offline_refused,
    )

    print(f"\nD235 HOLDOUT SELF-TEST: {sum(results)}/{len(results)} pass")
    return 0 if all(results) else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--selftest", action="store_true", help="Fast deterministic offline self-test")
    mode.add_argument(
        "--reproduce-only",
        action="store_true",
        help="Run exact 5-fold OOF reproduction strictly on n_train=10,655 (ZERO hold-out read)",
    )
    mode.add_argument(
        "--run-holdout",
        action="store_true",
        help="Run registered n=4,675 hold-out (requires owner flag + inline repro gate PASS)",
    )
    ap.add_argument(
        "--confirm-owner-authorized-holdout",
        action="store_true",
        help="Explicit owner authorization required to execute --run-holdout",
    )
    ap.add_argument(
        "--clinical-sample",
        default=None,
        help="Optional local path to pinned msk_met_2021 data_clinical_sample.txt",
    )
    ap.add_argument(
        "--curated65-mol-json",
        default=None,
        help="Optional cached Curated_65 mutation/CNA JSON for secondary diagnostic in --run-holdout",
    )
    ap.add_argument(
        "--skip-secondary-curated65",
        action="store_true",
        help="Skip secondary Curated_65_H20 diagnostic during --run-holdout",
    )
    ap.add_argument(
        "--offline",
        action="store_true",
        help="Disallow network fetches (requires local --clinical-sample or MSK_MET_SAMPLE_PATH)",
    )
    ap.add_argument("--out-json", default=None, help="Optional path to write structured JSON summary")
    args = ap.parse_args(argv)

    try:
        if args.selftest:
            return selftest()
        if args.reproduce_only:
            res = run_reproduce_only(clinical_sample=args.clinical_sample, offline=args.offline)
            if args.out_json:
                Path(args.out_json).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(res, indent=2))
            gate_str = "PASS" if res["repro_gate_pass"] else "FAIL"
            print(f"REPRO_GATE: {gate_str}")
            return 0 if res["repro_gate_pass"] else 3
        if args.run_holdout:
            res = run_holdout_registered(
                confirm_owner=args.confirm_owner_authorized_holdout,
                clinical_sample=args.clinical_sample,
                curated65_mol_json=args.curated65_mol_json,
                skip_secondary_curated65=args.skip_secondary_curated65,
                offline=args.offline,
            )
            if args.out_json:
                Path(args.out_json).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(res, indent=2))
            return 0
    except RefusalError as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2
    return 1


if __name__ == "__main__":
    sys.exit(main())
