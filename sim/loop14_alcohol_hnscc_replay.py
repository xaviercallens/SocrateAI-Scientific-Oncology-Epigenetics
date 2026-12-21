#!/usr/bin/env python3
"""Loop 14 Locked Replay: Alcohol, Acetaldehyde (ALDH2), CXCL12-CXCR4, CYT_8 Immunity & Survival in HNSCC.

Written 2026-12-21 by a language model (Antigravity / Gemini). Not human-checked.
Feedback read: REV-2026-12-14-07.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.

Replays Wu T, Liang F et al., J Biol Chem (Oct 21, 2026), PMID:42906687, DOI:10.1016/j.jbc.2026.113664
and tests direct alcohol dose-response & smoking/HPV/purity confounding on two independent non-TCGA
human HNSCC cohorts (GPL10558):
  - Primary: GSE65858 (Leipzig, n=270, 4-level alcohol dose, smoking, HPV, OS/PFS)
  - External replication: GSE117973 (Heidelberg, n=77, binary alcohol, smoker, HPV, purity, PFS/DSS)

Pre-registration locked BEFORE expression download:
  protocol/PREREG-LOOP14-ALCOHOL-HNSCC-ALDH2-IMMUNE-2026-12-21.md (commit 8defad7)

Pure Python standard library; safe under `python3 -I -B`.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import gzip
import hashlib
import json
import math
from pathlib import Path
import random
from statistics import NormalDist
import sys
from typing import Any, Sequence

SCHEMA_VERSION = "socrate.loop14.alcohol_hnscc_replay.v1"
FEEDBACK_REF = "REV-2026-12-14-07"
PREREG_PATH = "protocol/PREREG-LOOP14-ALCOHOL-HNSCC-ALDH2-IMMUNE-2026-12-21.md"
PREREG_COMMIT = "8defad7"
TARGET_PMID = "42906687"
TARGET_DOI = "10.1016/j.jbc.2026.113664"
RNG_SEED = 20261221
B_PERM = 2000
B_PANEL = 2000
B_BOOT = 2000

PANELS: dict[str, tuple[str, ...]] = {
    "ALDH2": ("ALDH2",),
    "ETOH_DETOX_6": ("ALDH2", "ADH1B", "ADH1C", "ADH7", "ALDH1A1", "ALDH1B1"),
    "CYT_8": ("CD8A", "CD8B", "GZMA", "GZMB", "PRF1", "IFNG", "CXCL9", "CXCL10"),
    "CXCL12_CXCR4_2": ("CXCL12", "CXCR4"),
    "CXCL12": ("CXCL12",),
    "CXCR4": ("CXCR4",),
    "FA_REPAIR_8": ("FANCA", "FANCC", "FANCD2", "FANCE", "FANCF", "FANCG", "BRCA1", "BRCA2"),
    "ONECARBON_EPI_8": ("MAT1A", "MAT2A", "MTHFR", "MTR", "DNMT1", "DNMT3A", "DNMT3B", "TET2"),
    "WNT_9": ("AXIN2", "LEF1", "TCF7", "MYC", "CCND1", "LGR5", "ASCL2", "NKD1", "RNF43"),
    "CDKN2A": ("CDKN2A",),
}

_ND = NormalDist()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def mean(xs: Sequence[float]) -> float:
    return sum(xs) / float(len(xs)) if xs else 0.0


def zscore(xs: Sequence[float]) -> list[float]:
    n = len(xs)
    if n < 2:
        return [0.0] * n
    m = sum(xs) / float(n)
    var = sum((x - m) ** 2 for x in xs) / float(n)
    sd = math.sqrt(var)
    if sd <= 1e-12:
        return [0.0] * n
    return [(x - m) / sd for x in xs]


def iqr(xs: Sequence[float]) -> float:
    s = sorted(xs)
    n = len(s)
    if n < 4:
        return s[-1] - s[0] if n >= 2 else 0.0
    return s[(3 * n) // 4] - s[n // 4]


def average_ranks(xs: Sequence[float]) -> list[float]:
    n = len(xs)
    order = sorted(range(n), key=lambda i: xs[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg_r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_r
        i = j + 1
    return ranks


def pearson_r(xs: Sequence[float], ys: Sequence[float]) -> float:
    n = len(xs)
    if n < 3:
        return 0.0
    mx = sum(xs) / float(n)
    my = sum(ys) / float(n)
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    dx = sum((a - mx) ** 2 for a in xs)
    dy = sum((b - my) ** 2 for b in ys)
    if dx <= 1e-15 or dy <= 1e-15:
        return 0.0
    return max(-1.0, min(1.0, num / math.sqrt(dx * dy)))


def spearman_r(xs: Sequence[float], ys: Sequence[float]) -> float:
    return pearson_r(average_ranks(xs), average_ranks(ys))


def auroc_mw(labels: Sequence[int], scores: Sequence[float]) -> float:
    pos = [float(s) for y, s in zip(labels, scores) if y == 1]
    neg = [float(s) for y, s in zip(labels, scores) if y == 0]
    if not pos or not neg:
        return 0.5
    wins = sum(1.0 if p > q else (0.5 if p == q else 0.0) for p in pos for q in neg)
    return wins / float(len(pos) * len(neg))


def two_sided_norm_p(z: float) -> float:
    return max(1e-15, min(1.0, 2.0 * (1.0 - _ND.cdf(abs(z)))))


def solve_linear_system(a_mat: list[list[float]], b_vec: list[float]) -> list[float]:
    """Gaussian elimination with partial pivoting on small dense linear systems."""
    k = len(b_vec)
    aug = [row[:] + [b_vec[i]] for i, row in enumerate(a_mat)]
    for col in range(k):
        piv = max(range(col, k), key=lambda r: abs(aug[r][col]))
        if abs(aug[piv][col]) < 1e-12:
            raise ValueError("singular matrix")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        div = aug[col][col]
        for j in range(col, k + 1):
            aug[col][j] /= div
        for r in range(k):
            if r != col and aug[r][col] != 0.0:
                f = aug[r][col]
                for j in range(col, k + 1):
                    aug[r][j] -= f * aug[col][j]
    return [aug[i][k] for i in range(k)]


def invert_matrix(a_mat: list[list[float]]) -> list[list[float]]:
    k = len(a_mat)
    cols = []
    for j in range(k):
        e = [1.0 if i == j else 0.0 for i in range(k)]
        cols.append(solve_linear_system(a_mat, e))
    return [[cols[j][i] for j in range(k)] for i in range(k)]


def ols_fit(X: list[list[float]], y: list[float], ridge: float = 1e-8) -> dict[str, Any]:
    """OLS with tiny ridge safeguard on non-intercept columns; returns betas, SEs, t-stats, residuals."""
    n = len(y)
    k = len(X[0])
    xtx = [[0.0] * k for _ in range(k)]
    xty = [0.0] * k
    for row, yi in zip(X, y):
        for i in range(k):
            ri = row[i]
            xty[i] += ri * yi
            for j in range(i, k):
                xtx[i][j] += ri * row[j]
    for i in range(k):
        for j in range(i):
            xtx[i][j] = xtx[j][i]
        if i > 0:
            xtx[i][i] += ridge
    beta = solve_linear_system(xtx, xty)
    preds = [sum(row[j] * beta[j] for j in range(k)) for row in X]
    resids = [yi - pi for yi, pi in zip(y, preds)]
    df = max(1, n - k)
    sigma2 = sum(r * r for r in resids) / float(df)
    inv_xtx = invert_matrix(xtx)
    ses = [math.sqrt(max(1e-18, sigma2 * inv_xtx[j][j])) for j in range(k)]
    tstats = [beta[j] / ses[j] for j in range(k)]
    pvals = [two_sided_norm_p(t) for t in tstats]
    return {"beta": beta, "se": ses, "t": tstats, "p_asymp": pvals, "residuals": resids, "df": df}


def residualize_vector(v: list[float], Z: list[list[float]]) -> list[float]:
    """Project out covariate matrix Z (including intercept) from vector v via OLS."""
    return ols_fit(Z, v)["residuals"]


def gram_schmidt_cols(Z_rows: list[list[float]]) -> list[list[float]]:
    """Orthonormal column basis Q for covariate matrix Z."""
    n_r = len(Z_rows)
    k_c = len(Z_rows[0])
    basis: list[list[float]] = []
    for col in range(k_c):
        v = [Z_rows[i][col] for i in range(n_r)]
        for q in basis:
            dot = sum(v[i] * q[i] for i in range(n_r))
            for i in range(n_r):
                v[i] -= dot * q[i]
        norm = math.sqrt(sum(a * a for a in v))
        if norm > 1e-10:
            inv = 1.0 / norm
            basis.append([a * inv for a in v])
    return basis


def fast_resid(vec: list[float], q_basis: list[list[float]]) -> list[float]:
    """Project vector onto orthogonal complement M_Z = I - Q Q^T."""
    out = vec[:]
    n_r = len(out)
    for q in q_basis:
        dot = sum(out[i] * q[i] for i in range(n_r))
        for i in range(n_r):
            out[i] -= dot * q[i]
    return out


def partial_ols_with_perm(
    x: list[float],
    y: list[float],
    Z: list[list[float]],
    rng: random.Random,
    *,
    b_perm: int = B_PERM,
    direction: str = "two_sided",
    q_basis: list[list[float]] | None = None,
) -> dict[str, Any]:
    """Partial regression of y on x adjusting for Z via Frisch-Waugh-Lovell + exact Freedman-Lane permutation.

    In each draw, the permuted reduced-model residual vector is re-projected onto M_Z = I - Q Q^T
    (true Freedman-Lane, preserving exact df = n - k_cov - 1 null variance) with Phipson-Smyth (b+1)/(B+1).
    """
    qb = q_basis if q_basis is not None else gram_schmidt_cols(Z)
    rx = fast_resid(x, qb)
    ry = fast_resid(y, qb)
    n = len(y)
    k_cov = len(qb)
    sxx = sum(a * a for a in rx)
    syy = sum(b * b for b in ry)
    sxy = sum(a * b for a, b in zip(rx, ry))
    if sxx <= 1e-15 or syy <= 1e-15:
        return {"beta": 0.0, "se": 0.0, "partial_r": 0.0, "t": 0.0, "p_perm": 1.0, "n": n}
    beta = sxy / sxx
    r_part = max(-1.0, min(1.0, sxy / math.sqrt(sxx * syy)))
    df = max(1, n - k_cov - 1)
    sse = max(0.0, syy - beta * sxy)
    se = math.sqrt((sse / float(df)) / sxx) if sxx > 0 else 0.0
    t_val = beta / se if se > 1e-15 else 0.0

    # Exact Freedman-Lane: permute reduced-model residuals ry, then re-project onto M_Z
    sqrt_sxx = math.sqrt(sxx)
    ry_perm = ry[:]
    ge = 0
    for _ in range(b_perm):
        rng.shuffle(ry_perm)
        ry_p = fast_resid(ry_perm, qb)
        syy_p = sum(b * b for b in ry_p)
        if syy_p <= 1e-15:
            r_p = 0.0
        else:
            sxy_p = sum(rx[i] * ry_p[i] for i in range(n))
            r_p = sxy_p / (sqrt_sxx * math.sqrt(syy_p))
        if direction == "greater":
            if r_p >= r_part - 1e-15:
                ge += 1
        elif direction == "less":
            if r_p <= r_part + 1e-15:
                ge += 1
        else:
            if abs(r_p) >= abs(r_part) - 1e-15:
                ge += 1
    p_perm = (ge + 1.0) / float(b_perm + 1)
    return {
        "beta": round(beta, 6),
        "se": round(se, 6),
        "partial_r": round(r_part, 6),
        "t": round(t_val, 4),
        "p_perm": round(p_perm, 6),
        "n": n,
    }


def matched_random_panel_p(
    rx: list[float],
    res_gene_matrix: list[list[float]],
    panel_size: int,
    obs_partial_r: float,
    rng: random.Random,
    *,
    b_panel: int = B_PANEL,
    direction: str = "two_sided",
) -> dict[str, Any]:
    """Matched random k-gene panel null using pre-residualized gene vectors (fast & exact)."""
    n_genes = len(res_gene_matrix)
    n = len(rx)
    sxx = sum(a * a for a in rx)
    if sxx <= 1e-15 or n_genes < panel_size:
        return {"p_panel": 1.0, "null_mean_r": 0.0, "null_sd_r": 0.0}
    sqrt_sxx = math.sqrt(sxx)
    k = max(1, panel_size)
    # Precompute dot(rx, g_j) for every gene j? Note: sum of z-genes has varying syy!
    # Compute exact correlation of sum_{j in S} g_j with rx in O(k * n).
    null_rs: list[float] = []
    ge = 0
    for _ in range(b_panel):
        idxs = rng.sample(range(n_genes), k)
        agg = [0.0] * n
        for gi in idxs:
            gv = res_gene_matrix[gi]
            for i in range(n):
                agg[i] += gv[i]
        sxy_p = sum(rx[i] * agg[i] for i in range(n))
        syy_p = sum(a * a for a in agg)
        r_p = 0.0 if syy_p <= 1e-15 else sxy_p / (sqrt_sxx * math.sqrt(syy_p))
        null_rs.append(r_p)
        if direction == "greater":
            if r_p >= obs_partial_r - 1e-15:
                ge += 1
        elif direction == "less":
            if r_p <= obs_partial_r + 1e-15:
                ge += 1
        else:
            if abs(r_p) >= abs(obs_partial_r) - 1e-15:
                ge += 1
    m_null = sum(null_rs) / float(len(null_rs))
    sd_null = math.sqrt(sum((v - m_null) ** 2 for v in null_rs) / float(len(null_rs)))
    return {
        "p_panel": round((ge + 1.0) / float(b_panel + 1), 6),
        "null_mean_r": round(m_null, 6),
        "null_sd_r": round(sd_null, 6),
    }


def cox_ph_breslow(
    times: list[float],
    events: list[int],
    X: list[list[float]],
    *,
    ridge: float = 1e-4,
    max_iter: int = 35,
) -> dict[str, Any]:
    """Multivariable Cox proportional hazards regression (Breslow ties) via Newton-Raphson."""
    n = len(times)
    p = len(X[0])
    # Sort descending by time for O(n) risk-set sweeps
    order = sorted(range(n), key=lambda i: times[i], reverse=True)
    ts = [times[i] for i in order]
    es = [events[i] for i in order]
    xs = [X[i] for i in order]

    # Group tied times (descending)
    groups: list[tuple[float, list[int]]] = []
    idx = 0
    while idx < n:
        j = idx
        while j + 1 < n and ts[j + 1] == ts[idx]:
            j += 1
        groups.append((ts[idx], list(range(idx, j + 1))))
        idx = j + 1

    beta = [0.0] * p
    for _ in range(max_iter):
        eta = [max(-20.0, min(20.0, sum(xs[i][k] * beta[k] for k in range(p)))) for i in range(n)]
        w = [math.exp(e) for e in eta]

        grad = [-ridge * beta[k] for k in range(p)]
        hess = [[ridge if a == b else 0.0 for b in range(p)] for a in range(p)]

        s0 = 0.0
        s1 = [0.0] * p
        s2 = [[0.0] * p for _ in range(p)]

        for _, g_idxs in groups:
            d_cnt = 0
            x_ev = [0.0] * p
            for i in g_idxs:
                wi = w[i]
                xi = xs[i]
                s0 += wi
                for a in range(p):
                    s1[a] += wi * xi[a]
                    for b in range(a, p):
                        s2[a][b] += wi * xi[a] * xi[b]
                if es[i] == 1:
                    d_cnt += 1
                    for a in range(p):
                        x_ev[a] += xi[a]
            if d_cnt > 0 and s0 > 1e-15:
                inv_s0 = 1.0 / s0
                m1 = [s1[a] * inv_s0 for a in range(p)]
                for a in range(p):
                    grad[a] += x_ev[a] - d_cnt * m1[a]
                    for b in range(a, p):
                        info = d_cnt * (s2[a][b] * inv_s0 - m1[a] * m1[b])
                        hess[a][b] += info
        for a in range(p):
            for b in range(a):
                hess[a][b] = hess[b][a]
        step = solve_linear_system(hess, grad)
        # Backtracking clamp for stability
        max_step = max(abs(v) for v in step)
        scale = 1.0 if max_step <= 1.0 else (1.0 / max_step)
        for k in range(p):
            beta[k] += scale * step[k]
        if max_step < 1e-7:
            break

    # Final observed information inverse for SEs
    cov = invert_matrix(hess)
    ses = [math.sqrt(max(1e-18, cov[k][k])) for k in range(p)]
    zs = [beta[k] / ses[k] for k in range(p)]
    pvals = [two_sided_norm_p(z) for z in zs]
    hrs = [math.exp(b) for b in beta]
    ci_lo = [math.exp(b - 1.959963984540054 * s) for b, s in zip(beta, ses)]
    ci_hi = [math.exp(b + 1.959963984540054 * s) for b, s in zip(beta, ses)]
    return {
        "n": n,
        "events": sum(es),
        "beta": [round(b, 6) for b in beta],
        "se": [round(s, 6) for s in ses],
        "hr": [round(h, 6) for h in hrs],
        "ci95_lo": [round(v, 6) for v in ci_lo],
        "ci95_hi": [round(v, 6) for v in ci_hi],
        "z": [round(z, 4) for z in zs],
        "p": [round(pv, 6) for pv in pvals],
    }


def dersimonian_laird_r(rs: Sequence[float], ns: Sequence[int]) -> dict[str, Any]:
    """DerSimonian-Laird random-effects meta-analysis on Fisher-z transformed correlations."""
    zs = [math.atanh(max(-0.999, min(0.999, r))) for r in rs]
    vs = [1.0 / max(1.0, float(n - 3)) for n in ns]
    ws = [1.0 / v for v in vs]
    sw = sum(ws)
    z_fe = sum(w * z for w, z in zip(ws, zs)) / sw
    q_stat = sum(w * (z - z_fe) ** 2 for w, z in zip(ws, zs))
    df = len(rs) - 1
    c_val = sw - sum(w * w for w in ws) / sw
    tau2 = max(0.0, (q_stat - df) / c_val) if (df > 0 and c_val > 0) else 0.0
    w_re = [1.0 / (v + tau2) for v in vs]
    sw_re = sum(w_re)
    z_re = sum(w * z for w, z in zip(w_re, zs)) / sw_re
    se_re = math.sqrt(1.0 / sw_re)
    z_score = z_re / se_re
    i2 = 0.0 if q_stat <= df else (q_stat - df) / q_stat
    return {
        "r_pooled": round(math.tanh(z_re), 6),
        "ci95_lo": round(math.tanh(z_re - 1.959963984540054 * se_re), 6),
        "ci95_hi": round(math.tanh(z_re + 1.959963984540054 * se_re), 6),
        "z": round(z_score, 4),
        "p": round(two_sided_norm_p(z_score), 6),
        "tau2": round(tau2, 6),
        "i2_pct": round(100.0 * i2, 2),
    }


def fit_l2_logistic(X: list[list[float]], y: list[int], l2: float = 1.0, max_iter: int = 30) -> list[float]:
    """L2-regularized logistic regression (intercept unpenalized) via Newton-Raphson."""
    n = len(y)
    p = len(X[0])
    w = [0.0] * p
    for _ in range(max_iter):
        grad = [0.0] * p
        hess = [[0.0] * p for _ in range(p)]
        for row, yi in zip(X, y):
            eta = max(-20.0, min(20.0, sum(row[j] * w[j] for j in range(p))))
            prob = 1.0 / (1.0 + math.exp(-eta))
            diff = yi - prob
            wt = max(1e-9, prob * (1.0 - prob))
            for a in range(p):
                grad[a] += diff * row[a]
                for b in range(a, p):
                    hess[a][b] += wt * row[a] * row[b]
        for a in range(p):
            for b in range(a):
                hess[a][b] = hess[b][a]
            if a > 0:
                grad[a] -= l2 * w[a]
                hess[a][a] += l2
            else:
                hess[a][a] += 1e-6
        step = solve_linear_system(hess, grad)
        for j in range(p):
            w[j] += step[j]
        if max(abs(v) for v in step) < 1e-7:
            break
    return w


def bootstrap_auroc_ci(labels: list[int], scores: list[float], rng: random.Random, b_boot: int = B_BOOT) -> tuple[float, float, float]:
    obs = auroc_mw(labels, scores)
    n = len(labels)
    vals: list[float] = []
    for _ in range(b_boot):
        idxs = [rng.randrange(n) for _ in range(n)]
        yl = [labels[i] for i in idxs]
        if sum(yl) == 0 or sum(yl) == n:
            continue
        vals.append(auroc_mw(yl, [scores[i] for i in idxs]))
    vals.sort()
    lo = vals[int(0.025 * len(vals))] if vals else 0.5
    hi = vals[int(0.975 * len(vals))] if vals else 0.5
    return (round(obs, 6), round(lo, 6), round(hi, 6))


def load_gpl10558_map(annot_gz: Path) -> dict[str, str]:
    """Map GPL10558 probe ID -> primary HGNC gene symbol."""
    probe_to_gene: dict[str, str] = {}
    with gzip.open(annot_gz, "rt", encoding="utf-8", errors="replace") as fh:
        in_table = False
        header_seen = False
        for ln in fh:
            if ln.startswith("!platform_table_begin"):
                in_table = True
                continue
            if ln.startswith("!platform_table_end"):
                break
            if not in_table:
                continue
            if not header_seen:
                header_seen = True
                continue
            parts = ln.rstrip("\n").split("\t")
            if len(parts) >= 3:
                pid = parts[0].strip()
                sym = parts[2].strip()
                if pid and sym and sym != "---":
                    primary = sym.split("///")[0].strip().upper()
                    if primary:
                        probe_to_gene[pid] = primary
    return probe_to_gene


def load_geo_series(matrix_gz: Path, probe_to_gene: dict[str, str]) -> dict[str, Any]:
    """Parse GEO series_matrix.txt.gz into sample metadata + IQR-selected z-scored gene matrix."""
    sample_ids: list[str] = []
    char_rows: list[list[str]] = []
    best_probe_iqr: dict[str, tuple[float, str, list[float]]] = {}
    n_samples = 0

    with gzip.open(matrix_gz, "rt", encoding="utf-8", errors="replace") as fh:
        in_table = False
        header_seen = False
        for ln in fh:
            if not in_table:
                if ln.startswith("!Sample_geo_accession"):
                    sample_ids = [x.strip().strip('"') for x in ln.rstrip("\n").split("\t")[1:]]
                    n_samples = len(sample_ids)
                elif ln.startswith("!Sample_characteristics_ch1"):
                    vals = [x.strip().strip('"') for x in ln.rstrip("\n").split("\t")[1:]]
                    char_rows.append(vals)
                elif ln.startswith("!series_matrix_table_begin"):
                    in_table = True
                continue
            if ln.startswith("!series_matrix_table_end"):
                break
            if not header_seen:
                header_seen = True
                continue
            parts = ln.rstrip("\n").split("\t")
            if len(parts) < n_samples + 1:
                continue
            pid = parts[0].strip().strip('"')
            gene = probe_to_gene.get(pid)
            if not gene:
                continue
            try:
                vals_f = [float(x) for x in parts[1 : n_samples + 1]]
            except ValueError:
                continue
            if any(math.isnan(v) or math.isinf(v) for v in vals_f):
                continue
            q = iqr(vals_f)
            prev = best_probe_iqr.get(gene)
            if prev is None or q > prev[0]:
                best_probe_iqr[gene] = (q, pid, vals_f)

    # Assemble sample metadata dicts
    meta: list[dict[str, str]] = [{"gsm": gsm} for gsm in sample_ids]
    for row in char_rows:
        for i in range(min(n_samples, len(row))):
            cell = row[i]
            if ":" in cell:
                k, v = cell.split(":", 1)
                meta[i][k.strip().lower()] = v.strip()

    # Standardize each selected gene to z-score across all samples in cohort
    genes_z: dict[str, list[float]] = {g: zscore(rec[2]) for g, rec in best_probe_iqr.items()}
    return {"sample_ids": sample_ids, "meta": meta, "genes_z": genes_z, "n_genes": len(genes_z)}


def panel_score(genes_z: dict[str, list[float]], gene_list: Sequence[str], n: int) -> tuple[list[float], list[str]]:
    present = [g for g in gene_list if g in genes_z]
    if not present:
        return ([0.0] * n, [])
    inv_k = 1.0 / float(len(present))
    scores = [sum(genes_z[g][i] for g in present) * inv_k for i in range(n)]
    return (zscore(scores), present)


def parse_gse65858_covs(meta: list[dict[str, str]]) -> dict[str, Any]:
    alc_map = {"no": 0.0, "1 to 30": 1.0, "31 to 60": 2.0, ">60": 3.0}
    n = len(meta)
    alcohol = []
    smoking = []
    hpv_active = []
    hpv_dna = []
    age = []
    sex_m = []
    site_oro = []
    site_lar = []
    site_hyp = []
    stage_high = []
    os_t, os_e = [], []
    pfs_t, pfs_e = [], []

    for m in meta:
        alcohol.append(alc_map[m["alcohol"]])
        smoking.append(1.0 if m.get("smoking", "").lower() == "yes" else 0.0)
        hpv_active.append(1.0 if m.get("hpv16_dna_rna", "") == "DNA+RNA+" else 0.0)
        hpv_dna.append(1.0 if m.get("hpv_dna", "").lower() not in ("negative", "na", "") else 0.0)
        age.append(float(m["age"]))
        sex_m.append(1.0 if m.get("gender", "").upper() == "M" else 0.0)
        st = m.get("tumor_site", "").lower()
        site_oro.append(1.0 if "oropharynx" in st else 0.0)
        site_lar.append(1.0 if "larynx" in st else 0.0)
        site_hyp.append(1.0 if "hypopharynx" in st else 0.0)
        uicc = m.get("uicc_stage", "").upper()
        stage_high.append(1.0 if uicc.startswith(("III", "IV")) else 0.0)
        os_t.append(float(m["os"]))
        os_e.append(1 if m.get("os_event", "").upper() == "TRUE" else 0)
        pfs_t.append(float(m["pfs"]))
        pfs_e.append(1 if m.get("pfs_event", "").upper() == "TRUE" else 0)

    age_z = zscore(age)
    return {
        "n": n,
        "alcohol": alcohol,
        "smoking": smoking,
        "hpv_active": hpv_active,
        "hpv_dna": hpv_dna,
        "age_z": age_z,
        "sex_m": sex_m,
        "site_oro": site_oro,
        "site_lar": site_lar,
        "site_hyp": site_hyp,
        "stage_high": stage_high,
        "os_t": os_t,
        "os_e": os_e,
        "pfs_t": pfs_t,
        "pfs_e": pfs_e,
    }


def parse_gse117973_covs(meta: list[dict[str, str]]) -> dict[str, Any]:
    n = len(meta)
    alcohol = []
    smoking = []
    hpv = []
    age = []
    sex_m = []
    purity = []
    site_oro = []
    site_lar = []
    pfs_t, pfs_e = [], []
    dss_t, dss_e = [], []

    for m in meta:
        alcohol.append(1.0 if m.get("alcohol", "").lower() == "yes" else 0.0)
        smoking.append(1.0 if m.get("smoker", "").lower() == "yes" else 0.0)
        hpv.append(1.0 if m.get("hpv infection", "").lower() == "yes" else 0.0)
        age.append(float(m["age (years)"]))
        sex_m.append(1.0 if m.get("sex", "").lower() == "male" else 0.0)
        purity.append(float(m["tumor cell content"]))
        st = m.get("subsite", "").lower()
        site_oro.append(1.0 if "oropharynx" in st else 0.0)
        site_lar.append(1.0 if "larynx" in st else 0.0)
        pfs_t.append(float(m["pfs months"]))
        pfs_e.append(int(m["pfs event"]))
        dss_t.append(float(m["dss months"]))
        dss_e.append(int(m["dss event"]))

    return {
        "n": n,
        "alcohol": alcohol,
        "smoking": smoking,
        "hpv": hpv,
        "age_z": zscore(age),
        "sex_m": sex_m,
        "purity_z": zscore(purity),
        "site_oro": site_oro,
        "site_lar": site_lar,
        "pfs_t": pfs_t,
        "pfs_e": pfs_e,
        "dss_t": dss_t,
        "dss_e": dss_e,
    }


def run_loop14(data_dir: Path) -> dict[str, Any]:
    rng = random.Random(RNG_SEED)
    gpl_p = data_dir / "GPL10558.annot.gz"
    gse1_p = data_dir / "GSE65858_series_matrix.txt.gz"
    gse2_p = data_dir / "GSE117973_series_matrix.txt.gz"

    provenance = {
        "GPL10558.annot.gz": {"bytes": gpl_p.stat().st_size, "sha256": sha256_file(gpl_p)},
        "GSE65858_series_matrix.txt.gz": {"bytes": gse1_p.stat().st_size, "sha256": sha256_file(gse1_p)},
        "GSE117973_series_matrix.txt.gz": {"bytes": gse2_p.stat().st_size, "sha256": sha256_file(gse2_p)},
    }

    probe_map = load_gpl10558_map(gpl_p)
    d1 = load_geo_series(gse1_p, probe_map)
    d2 = load_geo_series(gse2_p, probe_map)
    c1 = parse_gse65858_covs(d1["meta"])
    c2 = parse_gse117973_covs(d2["meta"])
    n1, n2 = c1["n"], c2["n"]

    # Build locked panel scores
    p1: dict[str, list[float]] = {}
    p2: dict[str, list[float]] = {}
    panel_cov: dict[str, dict[str, Any]] = {}
    for pname, glist in PANELS.items():
        s1, m1 = panel_score(d1["genes_z"], glist, n1)
        s2, m2 = panel_score(d2["genes_z"], glist, n2)
        p1[pname] = s1
        p2[pname] = s2
        panel_cov[pname] = {"requested": len(glist), "gse65858_present": len(m1), "gse117973_present": len(m2)}

    # Covariate matrices
    # Z1_all: intercept + alcohol + smoking + hpv_active + age_z + sex_m + site_oro + site_lar + site_hyp
    Z1_all = [
        [1.0, c1["alcohol"][i], c1["smoking"][i], c1["hpv_active"][i], c1["age_z"][i], c1["sex_m"][i], c1["site_oro"][i], c1["site_lar"][i], c1["site_hyp"][i]]
        for i in range(n1)
    ]
    # Z1_no_alc: covariates WITHOUT alcohol (for testing alcohol -> pathway)
    Z1_no_alc = [
        [1.0, c1["smoking"][i], c1["hpv_active"][i], c1["age_z"][i], c1["sex_m"][i], c1["site_oro"][i], c1["site_lar"][i], c1["site_hyp"][i]]
        for i in range(n1)
    ]
    # Z2_all: intercept + alcohol + smoking + hpv + age_z + sex_m + purity_z + site_oro + site_lar
    Z2_all = [
        [1.0, c2["alcohol"][i], c2["smoking"][i], c2["hpv"][i], c2["age_z"][i], c2["sex_m"][i], c2["purity_z"][i], c2["site_oro"][i], c2["site_lar"][i]]
        for i in range(n2)
    ]
    Z2_no_alc = [
        [1.0, c2["smoking"][i], c2["hpv"][i], c2["age_z"][i], c2["sex_m"][i], c2["purity_z"][i], c2["site_oro"][i], c2["site_lar"][i]]
        for i in range(n2)
    ]

    q1_all = gram_schmidt_cols(Z1_all)
    q1_no_alc = gram_schmidt_cols(Z1_no_alc)
    q2_all = gram_schmidt_cols(Z2_all)
    q2_no_alc = gram_schmidt_cols(Z2_no_alc)

    all_g1_names = sorted(d1["genes_z"].keys())
    all_g2_names = sorted(d2["genes_z"].keys())
    res1_all = [fast_resid(d1["genes_z"][g], q1_all) for g in all_g1_names]
    res1_no_alc = [fast_resid(d1["genes_z"][g], q1_no_alc) for g in all_g1_names]
    res2_all = [fast_resid(d2["genes_z"][g], q2_all) for g in all_g2_names]
    res2_no_alc = [fast_resid(d2["genes_z"][g], q2_no_alc) for g in all_g2_names]

    verdicts: dict[str, str] = {}

    # -------------------------------------------------------------------------
    # H10: Positive & Anti-Confounding Controls (Validity Gate)
    # -------------------------------------------------------------------------
    hpv1_y = [int(v) for v in c1["hpv_active"]]
    hpv2_y = [int(v) for v in c2["hpv"]]
    p1_auroc_1, p1_lo_1, p1_hi_1 = bootstrap_auroc_ci(hpv1_y, p1["CDKN2A"], rng, b_boot=B_BOOT)
    p1_auroc_2, p1_lo_2, p1_hi_2 = bootstrap_auroc_ci(hpv2_y, p2["CDKN2A"], rng, b_boot=B_BOOT)
    r_alc_smk_1 = spearman_r(c1["alcohol"], c1["smoking"])
    smk_shuf = c1["smoking"][:]
    ge_as = 0
    for _ in range(B_PERM):
        rng.shuffle(smk_shuf)
        if spearman_r(c1["alcohol"], smk_shuf) >= r_alc_smk_1 - 1e-15:
            ge_as += 1
    p_alc_smk_1 = round((ge_as + 1.0) / float(B_PERM + 1), 6)
    r_alc_smk_2 = spearman_r(c2["alcohol"], c2["smoking"])
    h10_ok = (p1_auroc_1 > 0.80) and (p1_auroc_2 > 0.80) and (r_alc_smk_1 > 0.25) and (p_alc_smk_1 < 0.01)
    verdicts["H10"] = "CONFIRMED" if h10_ok else "NOT_CONFIRMED"
    h10_res = {
        "verdict": verdicts["H10"],
        "p1_cdkn2a_hpv_gse65858": {"auroc": p1_auroc_1, "ci95": [p1_lo_1, p1_hi_1], "n_pos": sum(hpv1_y), "n_neg": n1 - sum(hpv1_y)},
        "p1_cdkn2a_hpv_gse117973": {"auroc": p1_auroc_2, "ci95": [p1_lo_2, p1_hi_2], "n_pos": sum(hpv2_y), "n_neg": n2 - sum(hpv2_y)},
        "p2_alcohol_smoking_gse65858": {"spearman_r": round(r_alc_smk_1, 6), "p_perm_1s": p_alc_smk_1},
        "p2_alcohol_smoking_gse117973": {"spearman_r": round(r_alc_smk_2, 6)},
    }

    # -------------------------------------------------------------------------
    # H1: Wu 2026 Core Claim 1 — ALDH2 <-> CYT_8 in GSE65858 (n=270, two-sided perm & panel)
    # -------------------------------------------------------------------------
    rho_h1 = spearman_r(p1["ALDH2"], p1["CYT_8"])
    rho_h1_cd8a = spearman_r(p1["ALDH2"], d1["genes_z"]["CD8A"])
    ols_h1 = partial_ols_with_perm(p1["ALDH2"], p1["CYT_8"], Z1_all, rng, b_perm=B_PERM, direction="two_sided", q_basis=q1_all)
    rx_aldh2_1 = fast_resid(p1["ALDH2"], q1_all)
    pan_h1 = matched_random_panel_p(rx_aldh2_1, res1_all, panel_cov["CYT_8"]["gse65858_present"], ols_h1["partial_r"], rng, b_panel=B_PANEL, direction="two_sided")
    h1_ok = (rho_h1 > 0.0) and (ols_h1["beta"] > 0.0) and (ols_h1["p_perm"] < 0.05) and (pan_h1["p_panel"] < 0.05)
    verdicts["H1"] = "CONFIRMED" if h1_ok else "NOT_CONFIRMED"
    h1_res = {
        "verdict": verdicts["H1"],
        "spearman_aldh2_cyt8": round(rho_h1, 6),
        "spearman_aldh2_cd8a": round(rho_h1_cd8a, 6),
        "partial_ols": ols_h1,
        "random_panel_null": pan_h1,
    }

    # -------------------------------------------------------------------------
    # H2: Wu 2026 External Replication — ALDH2 <-> CYT_8 in GSE117973 (n=77, purity + subsite adjusted)
    # -------------------------------------------------------------------------
    rho_h2 = spearman_r(p2["ALDH2"], p2["CYT_8"])
    rho_h2_cd8a = spearman_r(p2["ALDH2"], d2["genes_z"]["CD8A"])
    ols_h2 = partial_ols_with_perm(p2["ALDH2"], p2["CYT_8"], Z2_all, rng, b_perm=B_PERM, direction="greater", q_basis=q2_all)
    rx_aldh2_2 = fast_resid(p2["ALDH2"], q2_all)
    pan_h2 = matched_random_panel_p(rx_aldh2_2, res2_all, panel_cov["CYT_8"]["gse117973_present"], ols_h2["partial_r"], rng, b_panel=B_PANEL, direction="greater")
    h2_ok = (ols_h2["beta"] > 0.0) and (ols_h2["p_perm"] < 0.05) and (pan_h2["p_panel"] < 0.05)
    verdicts["H2"] = "CONFIRMED" if h2_ok else "NOT_CONFIRMED"
    h2_res = {
        "verdict": verdicts["H2"],
        "spearman_aldh2_cyt8": round(rho_h2, 6),
        "spearman_aldh2_cd8a": round(rho_h2_cd8a, 6),
        "partial_ols_1s": ols_h2,
        "random_panel_null_1s": pan_h2,
    }

    # -------------------------------------------------------------------------
    # H3: Wu 2026 Mechanism — ALDH2 <-> CXCL12 & CXCL12_CXCR4_2 (Meta-analysis n=347, exact partial-r DF)
    # -------------------------------------------------------------------------
    ols_h3_cxcl12_1 = partial_ols_with_perm(p1["ALDH2"], p1["CXCL12"], Z1_all, rng, b_perm=B_PERM, direction="two_sided", q_basis=q1_all)
    ols_h3_cxcl12_2 = partial_ols_with_perm(p2["ALDH2"], p2["CXCL12"], Z2_all, rng, b_perm=B_PERM, direction="two_sided", q_basis=q2_all)
    # Fisher partial-r variance is 1/(n - q - 3), where q = number of non-intercept covariates = len(Z[0]) - 1.
    eff_n1 = n1 - (len(Z1_all[0]) - 1)
    eff_n2 = n2 - (len(Z2_all[0]) - 1)
    meta_cxcl12 = dersimonian_laird_r([ols_h3_cxcl12_1["partial_r"], ols_h3_cxcl12_2["partial_r"]], [eff_n1, eff_n2])

    ols_h3_pair_1 = partial_ols_with_perm(p1["ALDH2"], p1["CXCL12_CXCR4_2"], Z1_all, rng, b_perm=B_PERM, direction="two_sided", q_basis=q1_all)
    ols_h3_pair_2 = partial_ols_with_perm(p2["ALDH2"], p2["CXCL12_CXCR4_2"], Z2_all, rng, b_perm=B_PERM, direction="two_sided", q_basis=q2_all)
    meta_pair = dersimonian_laird_r([ols_h3_pair_1["partial_r"], ols_h3_pair_2["partial_r"]], [eff_n1, eff_n2])

    ols_h3_cxcr4_1 = partial_ols_with_perm(p1["ALDH2"], p1["CXCR4"], Z1_all, rng, b_perm=B_PERM, direction="two_sided", q_basis=q1_all)
    ols_h3_cxcr4_2 = partial_ols_with_perm(p2["ALDH2"], p2["CXCR4"], Z2_all, rng, b_perm=B_PERM, direction="two_sided", q_basis=q2_all)

    h3_ok = (meta_cxcl12["r_pooled"] > 0.0) and (meta_cxcl12["p"] < 0.05) and (ols_h3_cxcl12_1["partial_r"] > 0.0) and (ols_h3_cxcl12_2["partial_r"] > 0.0)
    verdicts["H3"] = "CONFIRMED" if h3_ok else "NOT_CONFIRMED"
    h3_res = {
        "verdict": verdicts["H3"],
        "aldh2_cxcl12_gse65858": ols_h3_cxcl12_1,
        "aldh2_cxcl12_gse117973": ols_h3_cxcl12_2,
        "meta_aldh2_cxcl12": meta_cxcl12,
        "aldh2_cxcl12_cxcr4_gse65858": ols_h3_pair_1,
        "aldh2_cxcl12_cxcr4_gse117973": ols_h3_pair_2,
        "meta_aldh2_cxcl12_cxcr4": meta_pair,
        "aldh2_cxcr4_gse65858": ols_h3_cxcr4_1,
        "aldh2_cxcr4_gse117973": ols_h3_cxcr4_2,
    }

    # -------------------------------------------------------------------------
    # H4: Direct Alcohol Dose -> CYT_8 Immune Suppression Beyond Smoking & HPV
    # -------------------------------------------------------------------------
    rx_alc_1 = fast_resid(c1["alcohol"], q1_no_alc)
    rx_alc_2 = fast_resid(c2["alcohol"], q2_no_alc)
    ols_h4_1 = partial_ols_with_perm(c1["alcohol"], p1["CYT_8"], Z1_no_alc, rng, b_perm=B_PERM, direction="less", q_basis=q1_no_alc)
    pan_h4_1 = matched_random_panel_p(rx_alc_1, res1_no_alc, panel_cov["CYT_8"]["gse65858_present"], ols_h4_1["partial_r"], rng, b_panel=B_PANEL, direction="less")
    ols_h4_2 = partial_ols_with_perm(c2["alcohol"], p2["CYT_8"], Z2_no_alc, rng, b_perm=B_PERM, direction="less", q_basis=q2_no_alc)
    pan_h4_2 = matched_random_panel_p(rx_alc_2, res2_no_alc, panel_cov["CYT_8"]["gse117973_present"], ols_h4_2["partial_r"], rng, b_panel=B_PANEL, direction="less")
    h4_ok = (ols_h4_1["beta"] < 0.0) and (ols_h4_1["p_perm"] < 0.05) and (pan_h4_1["p_panel"] < 0.05)
    verdicts["H4"] = "CONFIRMED" if h4_ok else "NOT_CONFIRMED"
    h4_res = {
        "verdict": verdicts["H4"],
        "gse65858_unadj_spearman": round(spearman_r(c1["alcohol"], p1["CYT_8"]), 6),
        "gse65858_adjusted": ols_h4_1,
        "gse65858_random_panel": pan_h4_1,
        "gse117973_unadj_spearman": round(spearman_r(c2["alcohol"], p2["CYT_8"]), 6),
        "gse117973_adjusted": ols_h4_2,
        "gse117973_random_panel": pan_h4_2,
    }

    # -------------------------------------------------------------------------
    # H5: Direct Alcohol Dose -> ALDH2 & ETOH_DETOX_6 Beyond Smoking & HPV
    # -------------------------------------------------------------------------
    ols_h5_detox_1 = partial_ols_with_perm(c1["alcohol"], p1["ETOH_DETOX_6"], Z1_no_alc, rng, b_perm=B_PERM, direction="two_sided", q_basis=q1_no_alc)
    pan_h5_detox_1 = matched_random_panel_p(rx_alc_1, res1_no_alc, panel_cov["ETOH_DETOX_6"]["gse65858_present"], ols_h5_detox_1["partial_r"], rng, b_panel=B_PANEL, direction="two_sided")
    ols_h5_aldh2_1 = partial_ols_with_perm(c1["alcohol"], p1["ALDH2"], Z1_no_alc, rng, b_perm=B_PERM, direction="two_sided", q_basis=q1_no_alc)
    ols_h5_detox_2 = partial_ols_with_perm(c2["alcohol"], p2["ETOH_DETOX_6"], Z2_no_alc, rng, b_perm=B_PERM, direction="two_sided", q_basis=q2_no_alc)
    ols_h5_aldh2_2 = partial_ols_with_perm(c2["alcohol"], p2["ALDH2"], Z2_no_alc, rng, b_perm=B_PERM, direction="two_sided", q_basis=q2_no_alc)
    h5_ok = (
        (ols_h5_detox_1["p_perm"] < 0.05)
        and (pan_h5_detox_1["p_panel"] < 0.05)
        and (ols_h5_detox_1["partial_r"] * ols_h5_aldh2_1["partial_r"] > 0.0)
    )
    verdicts["H5"] = "CONFIRMED" if h5_ok else "NOT_CONFIRMED"
    h5_res = {
        "verdict": verdicts["H5"],
        "gse65858_etoh_detox6": ols_h5_detox_1,
        "gse65858_etoh_detox6_panel": pan_h5_detox_1,
        "gse65858_aldh2": ols_h5_aldh2_1,
        "gse117973_etoh_detox6": ols_h5_detox_2,
        "gse117973_aldh2": ols_h5_aldh2_2,
    }

    # -------------------------------------------------------------------------
    # H6: Direct Alcohol Dose -> FA_REPAIR_8 or ONECARBON_EPI_8 (Bonferroni < 0.025)
    # -------------------------------------------------------------------------
    ols_h6_fa_1 = partial_ols_with_perm(c1["alcohol"], p1["FA_REPAIR_8"], Z1_no_alc, rng, b_perm=B_PERM, direction="two_sided", q_basis=q1_no_alc)
    pan_h6_fa_1 = matched_random_panel_p(rx_alc_1, res1_no_alc, panel_cov["FA_REPAIR_8"]["gse65858_present"], ols_h6_fa_1["partial_r"], rng, b_panel=B_PANEL, direction="two_sided")
    ols_h6_oc_1 = partial_ols_with_perm(c1["alcohol"], p1["ONECARBON_EPI_8"], Z1_no_alc, rng, b_perm=B_PERM, direction="two_sided", q_basis=q1_no_alc)
    pan_h6_oc_1 = matched_random_panel_p(rx_alc_1, res1_no_alc, panel_cov["ONECARBON_EPI_8"]["gse65858_present"], ols_h6_oc_1["partial_r"], rng, b_panel=B_PANEL, direction="two_sided")
    ols_h6_fa_2 = partial_ols_with_perm(c2["alcohol"], p2["FA_REPAIR_8"], Z2_no_alc, rng, b_perm=B_PERM, direction="two_sided", q_basis=q2_no_alc)
    ols_h6_oc_2 = partial_ols_with_perm(c2["alcohol"], p2["ONECARBON_EPI_8"], Z2_no_alc, rng, b_perm=B_PERM, direction="two_sided", q_basis=q2_no_alc)
    ols_wnt_1 = partial_ols_with_perm(c1["alcohol"], p1["WNT_9"], Z1_no_alc, rng, b_perm=B_PERM, direction="two_sided", q_basis=q1_no_alc)
    h6_ok = (
        (ols_h6_fa_1["p_perm"] < 0.025 and pan_h6_fa_1["p_panel"] < 0.025)
        or (ols_h6_oc_1["p_perm"] < 0.025 and pan_h6_oc_1["p_panel"] < 0.025)
    )
    verdicts["H6"] = "CONFIRMED" if h6_ok else "NOT_CONFIRMED"
    h6_res = {
        "verdict": verdicts["H6"],
        "gse65858_fa_repair8": ols_h6_fa_1,
        "gse65858_fa_repair8_panel": pan_h6_fa_1,
        "gse65858_onecarbon_epi8": ols_h6_oc_1,
        "gse65858_onecarbon_epi8_panel": pan_h6_oc_1,
        "gse117973_fa_repair8": ols_h6_fa_2,
        "gse117973_onecarbon_epi8": ols_h6_oc_2,
        "exploratory_gse65858_wnt9": ols_wnt_1,
    }

    # -------------------------------------------------------------------------
    # H7: Alcohol Dose -> Survival (OS & PFS) Beyond Smoking, HPV, Age, Sex, Stage (GSE65858)
    # -------------------------------------------------------------------------
    X_cox_h7 = [
        [c1["alcohol"][i], c1["smoking"][i], c1["hpv_active"][i], c1["age_z"][i], c1["sex_m"][i], c1["stage_high"][i]]
        for i in range(n1)
    ]
    cox_h7_os = cox_ph_breslow(c1["os_t"], c1["os_e"], X_cox_h7)
    cox_h7_pfs = cox_ph_breslow(c1["pfs_t"], c1["pfs_e"], X_cox_h7)
    X_cox_h7_2 = [
        [c2["alcohol"][i], c2["smoking"][i], c2["hpv"][i], c2["age_z"][i], c2["sex_m"][i]]
        for i in range(n2)
    ]
    cox_h7_pfs_2 = cox_ph_breslow(c2["pfs_t"], c2["pfs_e"], X_cox_h7_2)
    cox_h7_dss_2 = cox_ph_breslow(c2["dss_t"], c2["dss_e"], X_cox_h7_2)
    h7_ok = (cox_h7_os["hr"][0] > 1.0 and cox_h7_os["p"][0] < 0.025) or (cox_h7_pfs["hr"][0] > 1.0 and cox_h7_pfs["p"][0] < 0.025)
    verdicts["H7"] = "CONFIRMED" if h7_ok else "NOT_CONFIRMED"
    h7_res = {
        "verdict": verdicts["H7"],
        "cov_names_gse65858": ["alcohol_ord", "smoking", "hpv_active", "age_z", "sex_m", "stage_high"],
        "gse65858_os": cox_h7_os,
        "gse65858_pfs": cox_h7_pfs,
        "gse117973_pfs_alc_hr": {"hr": cox_h7_pfs_2["hr"][0], "ci95": [cox_h7_pfs_2["ci95_lo"][0], cox_h7_pfs_2["ci95_hi"][0]], "p": cox_h7_pfs_2["p"][0]},
        "gse117973_dss_alc_hr": {"hr": cox_h7_dss_2["hr"][0], "ci95": [cox_h7_dss_2["ci95_lo"][0], cox_h7_dss_2["ci95_hi"][0]], "p": cox_h7_dss_2["p"][0]},
    }

    # -------------------------------------------------------------------------
    # H8: Wu 2026 Claim 3 — ALDH2 (& CYT_8) Prognostic Value on PFS/OS Beyond Alcohol/Smoking/HPV/Stage
    # -------------------------------------------------------------------------
    X_cox_h8_aldh2_1 = [
        [p1["ALDH2"][i], c1["alcohol"][i], c1["smoking"][i], c1["hpv_active"][i], c1["age_z"][i], c1["sex_m"][i], c1["stage_high"][i]]
        for i in range(n1)
    ]
    cox_h8_pfs_1 = cox_ph_breslow(c1["pfs_t"], c1["pfs_e"], X_cox_h8_aldh2_1)
    cox_h8_os_1 = cox_ph_breslow(c1["os_t"], c1["os_e"], X_cox_h8_aldh2_1)

    X_cox_h8_cyt_1 = [
        [p1["CYT_8"][i], c1["alcohol"][i], c1["smoking"][i], c1["hpv_active"][i], c1["age_z"][i], c1["sex_m"][i], c1["stage_high"][i]]
        for i in range(n1)
    ]
    cox_h8_cyt_pfs_1 = cox_ph_breslow(c1["pfs_t"], c1["pfs_e"], X_cox_h8_cyt_1)
    cox_h8_cyt_os_1 = cox_ph_breslow(c1["os_t"], c1["os_e"], X_cox_h8_cyt_1)

    X_cox_h8_aldh2_2 = [
        [p2["ALDH2"][i], c2["alcohol"][i], c2["smoking"][i], c2["hpv"][i], c2["age_z"][i], c2["sex_m"][i]]
        for i in range(n2)
    ]
    cox_h8_pfs_2 = cox_ph_breslow(c2["pfs_t"], c2["pfs_e"], X_cox_h8_aldh2_2)
    cox_h8_dss_2 = cox_ph_breslow(c2["dss_t"], c2["dss_e"], X_cox_h8_aldh2_2)

    lar_idxs = [i for i in range(n1) if c1["site_lar"][i] == 1.0]
    X_lar = [[p1["ALDH2"][i], c1["age_z"][i], c1["stage_high"][i]] for i in lar_idxs]
    cox_lar_pfs = cox_ph_breslow([c1["pfs_t"][i] for i in lar_idxs], [c1["pfs_e"][i] for i in lar_idxs], X_lar)
    cox_lar_os = cox_ph_breslow([c1["os_t"][i] for i in lar_idxs], [c1["os_e"][i] for i in lar_idxs], X_lar)

    h8_ok = (cox_h8_pfs_1["hr"][0] < 1.0 and cox_h8_pfs_1["p"][0] < 0.05) and (cox_h8_pfs_2["hr"][0] < 1.0)
    verdicts["H8"] = "CONFIRMED" if h8_ok else "NOT_CONFIRMED"
    h8_res = {
        "verdict": verdicts["H8"],
        "gse65858_aldh2_pfs": {"hr": cox_h8_pfs_1["hr"][0], "ci95": [cox_h8_pfs_1["ci95_lo"][0], cox_h8_pfs_1["ci95_hi"][0]], "p": cox_h8_pfs_1["p"][0]},
        "gse65858_aldh2_os": {"hr": cox_h8_os_1["hr"][0], "ci95": [cox_h8_os_1["ci95_lo"][0], cox_h8_os_1["ci95_hi"][0]], "p": cox_h8_os_1["p"][0]},
        "gse65858_cyt8_pfs": {"hr": cox_h8_cyt_pfs_1["hr"][0], "ci95": [cox_h8_cyt_pfs_1["ci95_lo"][0], cox_h8_cyt_pfs_1["ci95_hi"][0]], "p": cox_h8_cyt_pfs_1["p"][0]},
        "gse65858_cyt8_os": {"hr": cox_h8_cyt_os_1["hr"][0], "ci95": [cox_h8_cyt_os_1["ci95_lo"][0], cox_h8_cyt_os_1["ci95_hi"][0]], "p": cox_h8_cyt_os_1["p"][0]},
        "gse117973_aldh2_pfs": {"hr": cox_h8_pfs_2["hr"][0], "ci95": [cox_h8_pfs_2["ci95_lo"][0], cox_h8_pfs_2["ci95_hi"][0]], "p": cox_h8_pfs_2["p"][0]},
        "gse117973_aldh2_dss": {"hr": cox_h8_dss_2["hr"][0], "ci95": [cox_h8_dss_2["ci95_lo"][0], cox_h8_dss_2["ci95_hi"][0]], "p": cox_h8_dss_2["p"][0]},
        "exploratory_lscc_larynx_n48": {
            "n": len(lar_idxs),
            "pfs_events": sum(c1["pfs_e"][i] for i in lar_idxs),
            "os_events": sum(c1["os_e"][i] for i in lar_idxs),
            "aldh2_pfs": {"hr": cox_lar_pfs["hr"][0], "ci95": [cox_lar_pfs["ci95_lo"][0], cox_lar_pfs["ci95_hi"][0]], "p": cox_lar_pfs["p"][0]},
            "aldh2_os": {"hr": cox_lar_os["hr"][0], "ci95": [cox_lar_os["ci95_lo"][0], cox_lar_os["ci95_hi"][0]], "p": cox_lar_os["p"][0]},
        },
    }

    # -------------------------------------------------------------------------
    # H9: Cross-Cohort Frozen Transfer (Train GSE65858 -> Test GSE117973, Zero Refit, full B_PANEL=2000)
    # -------------------------------------------------------------------------
    y1_alc_bin = [1 if v >= 2.0 else 0 for v in c1["alcohol"]]
    y2_alc_bin = [int(v) for v in c2["alcohol"]]

    # (a) Zero-parameter fixed suppression score -(z(ALDH2) + z(CYT_8)) aligned with GSE65858 alcohol-suppression direction
    s_fixed_2 = [-(p2["ALDH2"][i] + p2["CYT_8"][i]) for i in range(n2)]
    au_fix, lo_fix, hi_fix = bootstrap_auroc_ci(y2_alc_bin, s_fixed_2, rng, b_boot=B_BOOT)

    # (b) Frozen L2 logistic model trained ONLY on GSE65858 using the 9 shared genes (ALDH2 + CYT_8)
    shared_9 = [g for g in ("ALDH2",) + PANELS["CYT_8"] if g in d1["genes_z"] and g in d2["genes_z"]]
    X1_tr = [[1.0] + [d1["genes_z"][g][i] for g in shared_9] for i in range(n1)]
    X2_te = [[1.0] + [d2["genes_z"][g][i] for g in shared_9] for i in range(n2)]
    w_frozen = fit_l2_logistic(X1_tr, y1_alc_bin, l2=5.0)
    scores_l2_2 = [sum(X2_te[i][j] * w_frozen[j] for j in range(len(w_frozen))) for i in range(n2)]
    au_l2, lo_l2, hi_l2 = bootstrap_auroc_ci(y2_alc_bin, scores_l2_2, rng, b_boot=B_BOOT)

    # Full prereg B_PANEL = 2,000 matched random 9-gene panels trained on GSE65858 and frozen on GSE117973
    common_genes = sorted(set(all_g1_names) & set(all_g2_names))
    b_l2_null = B_PANEL
    rand_aus: list[float] = []
    ge_l2 = 0
    best_au = max(au_fix, au_l2)
    for _ in range(b_l2_null):
        rg = rng.sample(common_genes, len(shared_9))
        Xr1 = [[1.0] + [d1["genes_z"][g][i] for g in rg] for i in range(n1)]
        Xr2 = [[1.0] + [d2["genes_z"][g][i] for g in rg] for i in range(n2)]
        wr = fit_l2_logistic(Xr1, y1_alc_bin, l2=5.0, max_iter=10)
        sr2 = [sum(Xr2[i][j] * wr[j] for j in range(len(wr))) for i in range(n2)]
        ar = auroc_mw(y2_alc_bin, sr2)
        rand_aus.append(ar)
        if ar >= best_au - 1e-15:
            ge_l2 += 1
    p_panel_h9 = round((ge_l2 + 1.0) / float(b_l2_null + 1), 6)
    best_lo = lo_l2 if au_l2 >= au_fix else lo_fix
    h9_ok = (best_au > 0.60) and (best_lo > 0.50) and (p_panel_h9 < 0.05)
    verdicts["H9"] = "CONFIRMED" if h9_ok else "NOT_CONFIRMED"
    h9_res = {
        "verdict": verdicts["H9"],
        "shared_genes": shared_9,
        "fixed_score_ext_auroc": {"auroc": au_fix, "ci95": [lo_fix, hi_fix]},
        "frozen_l2_ext_auroc": {"auroc": au_l2, "ci95": [lo_l2, hi_l2]},
        "random_9gene_l2_null": {
            "b_panels": b_l2_null,
            "mean_auroc": round(mean(rand_aus), 6),
            "p_panel": p_panel_h9,
        },
    }

    confirmed_n = sum(1 for v in verdicts.values() if v == "CONFIRMED")
    summary_verdict = "CONFIRMED" if confirmed_n == len(verdicts) else ("MIXED" if confirmed_n > 0 else "NOT_CONFIRMED")

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "feedback_read": FEEDBACK_REF,
        "prereg_path": PREREG_PATH,
        "prereg_commit": PREREG_COMMIT,
        "target_article": {
            "pmid": TARGET_PMID,
            "doi": TARGET_DOI,
            "citation": "Wu T, Liang F et al., J Biol Chem 2026 Oct 21",
            "title": "Acetaldehyde dehydrogenase 2 remodels the tumor immune microenvironment via CXCR4-CXCL12 signaling in head and neck squamous cell carcinoma",
        },
        "provenance": provenance,
        "cohorts": {
            "GSE65858": {"n": n1, "mapped_genes": d1["n_genes"], "os_events": sum(c1["os_e"]), "pfs_events": sum(c1["pfs_e"]), "alcohol_dist": dict(sorted(Counter(int(v) for v in c1["alcohol"]).items()))},
            "GSE117973": {"n": n2, "mapped_genes": d2["n_genes"], "pfs_events": sum(c2["pfs_e"]), "dss_events": sum(c2["dss_e"]), "alcohol_dist": dict(sorted(Counter(int(v) for v in c2["alcohol"]).items()))},
            "common_mapped_genes": len(common_genes),
        },
        "panel_coverage": panel_cov,
        "summary": {
            "verdict": summary_verdict,
            "confirmed": confirmed_n,
            "total": len(verdicts),
            "verdicts": verdicts,
        },
        "hypotheses": {
            "H1": h1_res,
            "H2": h2_res,
            "H3": h3_res,
            "H4": h4_res,
            "H5": h5_res,
            "H6": h6_res,
            "H7": h7_res,
            "H8": h8_res,
            "H9": h9_res,
            "H10": h10_res,
        },
    }


def render_facts_md(res: dict[str, Any]) -> str:
    """Deterministic programmatic facts renderer with 100% JSON parity."""
    s = res["summary"]
    h = res["hypotheses"]
    c = res["cohorts"]
    prov = res["provenance"]

    lines = [
        "# Loop 14 Results — Alcohol, ALDH2, CXCL12-CXCR4, CYT_8 Immunity & Survival in HNSCC (`GSE65858` + `GSE117973`, n = 347)",
        "",
        f"*Generated deterministically by `sim/loop14_alcohol_hnscc_replay.py` against pre-registration `{res['prereg_path']}` (commit `{res['prereg_commit']}`). **Not human-checked.** `Feedback read: {res['feedback_read']}`. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*",
        "",
        f"Overall verdict is **{s['verdict']}** (**{s['confirmed']}/{s['total']} CONFIRMED**) across two independent non-TCGA German HNSCC cohorts (`GSE65858` n = `{c['GSE65858']['n']}`, `GSE117973` n = `{c['GSE117973']['n']}`; `GPL10558`, `{c['common_mapped_genes']}` common mapped genes), replaying Wu T *et al.* (*J Biol Chem* Oct 2026, `PMID:{res['target_article']['pmid']}`, `DOI:{res['target_article']['doi']}`) and testing direct alcohol dose-response beyond smoking, HPV, age, sex, subsite, stage, and tumor purity.",
        "",
        "## 1. Pre-Registered Hypotheses Summary (H1–H10)",
        "",
        "| ID | Hypothesis | Key Metric(s) | Permutation / Panel / Model p | Verdict |",
        "|---|---|---|---|---|",
        f"| **H1** | Wu 2026: `ALDH2 -> CYT_8` (`GSE65858`, n=270, adjusted) | Spearman `r={h['H1']['spearman_aldh2_cyt8']:.4f}` (`CD8A r={h['H1']['spearman_aldh2_cd8a']:.4f}`); partial `r={h['H1']['partial_ols']['partial_r']:.4f}`, `beta={h['H1']['partial_ols']['beta']:.4f}` | `p_perm={h['H1']['partial_ols']['p_perm']:.4f}`, `p_panel={h['H1']['random_panel_null']['p_panel']:.4f}` | **{h['H1']['verdict']}** |",
        f"| **H2** | Wu 2026: `ALDH2 -> CYT_8` external replication (`GSE117973`, n=77, purity+subsite-adjusted) | Spearman `r={h['H2']['spearman_aldh2_cyt8']:.4f}` (`CD8A r={h['H2']['spearman_aldh2_cd8a']:.4f}`); partial `r={h['H2']['partial_ols_1s']['partial_r']:.4f}`, `beta={h['H2']['partial_ols_1s']['beta']:.4f}` | `p_perm_1s={h['H2']['partial_ols_1s']['p_perm']:.4f}`, `p_panel_1s={h['H2']['random_panel_null_1s']['p_panel']:.4f}` | **{h['H2']['verdict']}** |",
        f"| **H3** | Wu 2026: `ALDH2 -> CXCL12` mechanism (meta-analysis n=347) | `r_1={h['H3']['aldh2_cxcl12_gse65858']['partial_r']:.4f}`, `r_2={h['H3']['aldh2_cxcl12_gse117973']['partial_r']:.4f}`; DL pooled `r={h['H3']['meta_aldh2_cxcl12']['r_pooled']:.4f}` (`I2={h['H3']['meta_aldh2_cxcl12']['i2_pct']:.1f}%`) | `p_meta={h['H3']['meta_aldh2_cxcl12']['p']:.4g}` (`CXCL12_CXCR4_2 p_meta={h['H3']['meta_aldh2_cxcl12_cxcr4']['p']:.4g}`) | **{h['H3']['verdict']}** |",
        f"| **H4** | Alcohol dose -> `CYT_8` suppression (beyond smoking & HPV) | `GSE65858`: unadj `r={h['H4']['gse65858_unadj_spearman']:.4f}`, adj `beta={h['H4']['gse65858_adjusted']['beta']:.4f}`, partial `r={h['H4']['gse65858_adjusted']['partial_r']:.4f}`; `GSE117973`: adj `r={h['H4']['gse117973_adjusted']['partial_r']:.4f}` | `p_perm_1s={h['H4']['gse65858_adjusted']['p_perm']:.4f}`, `p_panel_1s={h['H4']['gse65858_random_panel']['p_panel']:.4f}` | **{h['H4']['verdict']}** |",
        f"| **H5** | Alcohol dose -> `ETOH_DETOX_6` / `ALDH2` (beyond smoking & HPV) | `GSE65858`: `ETOH_DETOX_6` adj `r={h['H5']['gse65858_etoh_detox6']['partial_r']:.4f}`, `ALDH2` adj `r={h['H5']['gse65858_aldh2']['partial_r']:.4f}`; `GSE117973`: `ETOH_DETOX_6` adj `r={h['H5']['gse117973_etoh_detox6']['partial_r']:.4f}` | `p_perm={h['H5']['gse65858_etoh_detox6']['p_perm']:.4f}`, `p_panel={h['H5']['gse65858_etoh_detox6_panel']['p_panel']:.4f}` | **{h['H5']['verdict']}** |",
        f"| **H6** | Alcohol dose -> `FA_REPAIR_8` / `ONECARBON_EPI_8` (Bonferroni alpha=0.025) | `GSE65858`: `FA_REPAIR_8` adj `r={h['H6']['gse65858_fa_repair8']['partial_r']:.4f}`, `ONECARBON_EPI_8` adj `r={h['H6']['gse65858_onecarbon_epi8']['partial_r']:.4f}` | `FA p_perm={h['H6']['gse65858_fa_repair8']['p_perm']:.4f} / p_panel={h['H6']['gse65858_fa_repair8_panel']['p_panel']:.4f}`; `OC p_perm={h['H6']['gse65858_onecarbon_epi8']['p_perm']:.4f} / p_panel={h['H6']['gse65858_onecarbon_epi8_panel']['p_panel']:.4f}` | **{h['H6']['verdict']}** |",
        f"| **H7** | Alcohol dose -> OS / PFS survival (Cox adj. smoking, HPV, age, sex, stage) | `GSE65858` OS `HR={h['H7']['gse65858_os']['hr'][0]:.3f}` (`[{h['H7']['gse65858_os']['ci95_lo'][0]:.3f}, {h['H7']['gse65858_os']['ci95_hi'][0]:.3f}]`); PFS `HR={h['H7']['gse65858_pfs']['hr'][0]:.3f}` (`[{h['H7']['gse65858_pfs']['ci95_lo'][0]:.3f}, {h['H7']['gse65858_pfs']['ci95_hi'][0]:.3f}]`) | `p_OS={h['H7']['gse65858_os']['p'][0]:.4g}`, `p_PFS={h['H7']['gse65858_pfs']['p'][0]:.4g}` (Bonferroni alpha=0.025) | **{h['H7']['verdict']}** |",
        f"| **H8** | Wu 2026: `ALDH2` prognostic on PFS/OS (adj. alcohol, smoking, HPV, age, sex, stage) | `GSE65858` PFS `HR={h['H8']['gse65858_aldh2_pfs']['hr']:.3f}` (`OS HR={h['H8']['gse65858_aldh2_os']['hr']:.3f}`); `GSE117973` PFS `HR={h['H8']['gse117973_aldh2_pfs']['hr']:.3f}` (`CYT_8` PFS `HR={h['H8']['gse65858_cyt8_pfs']['hr']:.3f}`) | `p_PFS_1={h['H8']['gse65858_aldh2_pfs']['p']:.4g}`, `p_PFS_2={h['H8']['gse117973_aldh2_pfs']['p']:.4g}` (`CYT_8 p_PFS={h['H8']['gse65858_cyt8_pfs']['p']:.4g}`) | **{h['H8']['verdict']}** |",
        f"| **H9** | Frozen cross-cohort transfer (`GSE65858 -> GSE117973`, zero refit) | Fixed `-(ALDH2+CYT_8)` `AUROC={h['H9']['fixed_score_ext_auroc']['auroc']:.4f}` (`[{h['H9']['fixed_score_ext_auroc']['ci95'][0]:.4f}, {h['H9']['fixed_score_ext_auroc']['ci95'][1]:.4f}]`); Frozen L2 `AUROC={h['H9']['frozen_l2_ext_auroc']['auroc']:.4f}` (`[{h['H9']['frozen_l2_ext_auroc']['ci95'][0]:.4f}, {h['H9']['frozen_l2_ext_auroc']['ci95'][1]:.4f}]`) | `null_mean={h['H9']['random_9gene_l2_null']['mean_auroc']:.4f}`, `p_panel={h['H9']['random_9gene_l2_null']['p_panel']:.4f}` | **{h['H9']['verdict']}** |",
        f"| **H10** | Positive & anti-confounding controls (P1 `CDKN2A/HPV`; P2 `alcohol-smoking`) | P1 `CDKN2A` AUROC `GSE65858={h['H10']['p1_cdkn2a_hpv_gse65858']['auroc']:.4f}`, `GSE117973={h['H10']['p1_cdkn2a_hpv_gse117973']['auroc']:.4f}`; P2 `r(alc,smk)={h['H10']['p2_alcohol_smoking_gse65858']['spearman_r']:.4f}` | `p_perm_P2={h['H10']['p2_alcohol_smoking_gse65858']['p_perm_1s']:.4f}` | **{h['H10']['verdict']}** |",
        "",
        "## 2. Exploratory Subgroup & Comparator Readouts (Explicitly Non-Confirmatory)",
        "",
        f"- **Larynx (LSCC) subgroup in `GSE65858` (n = `{h['H8']['exploratory_lscc_larynx_n48']['n']}`, PFS events = `{h['H8']['exploratory_lscc_larynx_n48']['pfs_events']}`, OS events = `{h['H8']['exploratory_lscc_larynx_n48']['os_events']}`)**: `ALDH2` PFS `HR = {h['H8']['exploratory_lscc_larynx_n48']['aldh2_pfs']['hr']:.3f}` (`95% CI [{h['H8']['exploratory_lscc_larynx_n48']['aldh2_pfs']['ci95'][0]:.3f}, {h['H8']['exploratory_lscc_larynx_n48']['aldh2_pfs']['ci95'][1]:.3f}]`, `p = {h['H8']['exploratory_lscc_larynx_n48']['aldh2_pfs']['p']:.4g}`); OS `HR = {h['H8']['exploratory_lscc_larynx_n48']['aldh2_os']['hr']:.3f}` (`p = {h['H8']['exploratory_lscc_larynx_n48']['aldh2_os']['p']:.4g}`). Underpowered exploratory check only.",
        f"- **`ALDH2 -> CXCR4` (adjusted)**: `GSE65858` partial `r = {h['H3']['aldh2_cxcr4_gse65858']['partial_r']:.4f}` (`p_perm = {h['H3']['aldh2_cxcr4_gse65858']['p_perm']:.4f}`); `GSE117973` partial `r = {h['H3']['aldh2_cxcr4_gse117973']['partial_r']:.4f}` (`p_perm = {h['H3']['aldh2_cxcr4_gse117973']['p_perm']:.4f}`).",
        f"- **`WNT_9` (AureliaDB CRC comparator) vs alcohol dose in `GSE65858` (adjusted)**: partial `r = {h['H6']['exploratory_gse65858_wnt9']['partial_r']:.4f}` (`p_perm = {h['H6']['exploratory_gse65858_wnt9']['p_perm']:.4f}`).",
        f"- **Multivariable OS covariates in `GSE65858` (`H7`)**: smoking `HR = {h['H7']['gse65858_os']['hr'][1]:.3f}` (`p = {h['H7']['gse65858_os']['p'][1]:.4g}`), HPV16 active `HR = {h['H7']['gse65858_os']['hr'][2]:.3f}` (`p = {h['H7']['gse65858_os']['p'][2]:.4g}`), high stage `HR = {h['H7']['gse65858_os']['hr'][5]:.3f}` (`p = {h['H7']['gse65858_os']['p'][5]:.4g}`).",
        "",
        "## 3. Data Provenance (NCBI GEO Official FTP)",
        "",
        "| File | Bytes | SHA-256 |",
        "|---|---:|---|",
        f"| `GPL10558.annot.gz` | `{prov['GPL10558.annot.gz']['bytes']}` | `{prov['GPL10558.annot.gz']['sha256']}` |",
        f"| `GSE65858_series_matrix.txt.gz` | `{prov['GSE65858_series_matrix.txt.gz']['bytes']}` | `{prov['GSE65858_series_matrix.txt.gz']['sha256']}` |",
        f"| `GSE117973_series_matrix.txt.gz` | `{prov['GSE117973_series_matrix.txt.gz']['bytes']}` | `{prov['GSE117973_series_matrix.txt.gz']['sha256']}` |",
        "",
    ]
    return "\n".join(lines)


def run_selftest() -> int:
    """Isolated stdlib selftest verifying OLS/FWL, Cox PH, DerSimonian-Laird, and L2 logistic."""
    rng = random.Random(42)
    n = 120
    z = [rng.gauss(0.0, 1.0) for _ in range(n)]
    x = [0.6 * z[i] + rng.gauss(0.0, 1.0) for i in range(n)]
    y_pos = [0.8 * x[i] - 0.5 * z[i] + rng.gauss(0.0, 0.5) for i in range(n)]
    y_null = [-0.5 * z[i] + rng.gauss(0.0, 1.0) for i in range(n)]
    Z_mat = [[1.0, z[i]] for i in range(n)]
    r_pos = partial_ols_with_perm(x, y_pos, Z_mat, rng, b_perm=300, direction="two_sided")
    r_null = partial_ols_with_perm(x, y_null, Z_mat, rng, b_perm=300, direction="two_sided")
    assert r_pos["beta"] > 0.6 and r_pos["p_perm"] < 0.01, r_pos
    assert abs(r_null["partial_r"]) < 0.35 and r_null["p_perm"] > 0.05, r_null

    # Cox PH positive control: higher x -> shorter survival
    times = [max(0.1, 10.0 * math.exp(-0.8 * x[i]) + rng.uniform(0.1, 1.0)) for i in range(n)]
    events = [1 if i % 5 != 0 else 0 for i in range(n)]
    c_res = cox_ph_breslow(times, events, [[x[i], z[i]] for i in range(n)])
    assert c_res["hr"][0] > 1.5 and c_res["p"][0] < 0.01, c_res

    # DerSimonian-Laird positive control
    dl = dersimonian_laird_r([0.35, 0.30], [200, 80])
    assert 0.30 < dl["r_pooled"] < 0.36 and dl["p"] < 1e-4, dl

    # L2 logistic positive control
    yl = [1 if x[i] + rng.gauss(0.0, 0.4) > 0.0 else 0 for i in range(n)]
    w = fit_l2_logistic([[1.0, x[i]] for i in range(n)], yl, l2=1.0)
    assert w[1] > 1.0, w
    print("LOOP14_ALCOHOL_HNSCC_SELFTEST: PASS")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Loop 14 pre-registered alcohol-HNSCC dual-cohort replay.")
    parser.add_argument("--selftest", action="store_true", help="Run isolated synthetic controls.")
    parser.add_argument("--run", action="store_true", help="Run locked dual-cohort analysis on downloaded GEO files.")
    parser.add_argument("--data-dir", type=Path, default=Path("/tmp/loop14_geo"), help="Directory containing GPL10558 & GSE matrices.")
    parser.add_argument("--out-json", type=Path, default=None, help="Output JSON receipt path.")
    parser.add_argument("--out-facts", type=Path, default=None, help="Output facts Markdown path.")
    parser.add_argument("--verify-facts", nargs=2, metavar=("RESULT_JSON", "FACTS_MD"), default=None, help="Verify byte-for-byte parity.")
    args = parser.parse_args(argv)

    if args.selftest:
        return run_selftest()

    if args.verify_facts:
        rj, fm = Path(args.verify_facts[0]), Path(args.verify_facts[1])
        expected = render_facts_md(json.loads(rj.read_text(encoding="utf-8")))
        actual = fm.read_text(encoding="utf-8")
        if actual != expected:
            print("VERIFY_FACTS: FAIL", file=sys.stderr)
            return 1
        print("VERIFY_FACTS: PASS (byte-for-byte parity verified)")
        return 0

    if args.run:
        res = run_loop14(args.data_dir)
        if args.out_json:
            args.out_json.parent.mkdir(parents=True, exist_ok=True)
            args.out_json.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        if args.out_facts:
            args.out_facts.parent.mkdir(parents=True, exist_ok=True)
            args.out_facts.write_text(render_facts_md(res), encoding="utf-8")
        print(json.dumps(res["summary"], indent=2, sort_keys=True))
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
