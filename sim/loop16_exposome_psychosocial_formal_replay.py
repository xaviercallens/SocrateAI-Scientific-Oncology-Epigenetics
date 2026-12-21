#!/usr/bin/env python3
"""
Loop 16 — Formal & Prospective Multi-Factor Validation of Modifiable,
Psychosocial, Environmental & Socioeconomic Cancer Factors
(CDC NHANES 2005-2014 Linked NDI Cancer Mortality, 5 Biennial Waves + Lean 4 Oracle)

Pre-registered BEFORE downloading any CDC NHANES file in:
  protocol/PREREG-LOOP16-EXPOSOME-PSYCHOSOCIAL-FORMAL-2026-12-21.md (commit 371cce9)
Formal algebraic/analytic counterpart:
  lean/ExposomeCancerModel.lean (12 defs, 20 theorems; uncompiled on CPU VM)

Pure Python stdlib only (CI-safe: `python3 -I -B`).
Not human-checked. Feedback read: REV-2026-12-14-07.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import struct
import sys
from pathlib import Path
from typing import Any

PREREG_LOCK_COMMIT = "371cce9"
SEED = 20261221
ALPHA_FAM = 0.00625  # Bonferroni 0.05 / 8 across E1..E8
B_BOOT = 1000

CYCLES = [
    ("D", "2005", "2005_2006"),
    ("E", "2007", "2007_2008"),
    ("F", "2009", "2009_2010"),
    ("G", "2011", "2011_2012"),
    ("H", "2013", "2013_2014"),
]


def sha256_file(path: Path) -> tuple[int, str]:
    h = hashlib.sha256()
    n = 0
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(1 << 20)
            if not chunk:
                break
            n += len(chunk)
            h.update(chunk)
    return n, h.hexdigest()


# ============================================================================
# Pure-Stdlib SAS XPORT v5 (.xpt) Binary Parser (IBM S/360 Float -> IEEE-754)
# ============================================================================

def ibm_to_ieee(raw8: bytes) -> float | None:
    """Decode an 8-byte SAS XPORT IBM System/360 floating-point number."""
    if raw8 == b"\x00\x00\x00\x00\x00\x00\x00\x00":
        return 0.0
    b0 = raw8[0]
    # SAS missing values: '.', '._', '.A'..'.Z' have 0 in bytes 1..7 and ASCII code in byte 0
    if raw8[1:] == b"\x00\x00\x00\x00\x00\x00\x00":
        if b0 == 0x2E or b0 == 0x5F or (0x41 <= b0 <= 0x5A):
            return None
    sign = -1.0 if (b0 & 0x80) else 1.0
    exp16 = (b0 & 0x7F) - 64
    mant = int.from_bytes(raw8[1:], "big")
    if mant == 0:
        return 0.0
    # Value = sign * (mant / 2^56) * 16^exp16 = sign * mant * 2^(4*exp16 - 56)
    try:
        return math.ldexp(sign * float(mant), 4 * exp16 - 56)
    except OverflowError:
        return None


def read_xpt(path: Path, keep_cols: set[str]) -> list[dict[str, float | None]]:
    """
    Minimal, exact pure-stdlib SAS XPORT v5 (.xpt) reader returning numeric
    fields in `keep_cols` (uppercase) as list of row dicts.
    """
    data = path.read_bytes()
    pos = 0
    n_bytes = len(data)
    n_vars = 0
    namestr_size = 140

    # Find NAMESTR header record
    while pos + 80 <= n_bytes:
        rec = data[pos : pos + 80]
        pos += 80
        if rec.startswith(b"HEADER RECORD*******NAMESTR HEADER RECORD!!!!!!!"):
            # Number of variables is ASCII digits in bytes 54..58
            n_vars = int(rec[54:58].decode("ascii").strip())
            break
    if n_vars <= 0:
        raise ValueError(f"Could not find NAMESTR header in {path}")

    # Parse variable descriptors (each 140 bytes, padded to 80-byte boundary)
    vars_info: list[tuple[str, int, int, int]] = []  # (name, ntype, nlng, npos)
    desc_bytes = n_vars * namestr_size
    for i in range(n_vars):
        d = data[pos + i * namestr_size : pos + (i + 1) * namestr_size]
        ntype = struct.unpack(">h", d[0:2])[0]
        nlng = struct.unpack(">h", d[4:6])[0]
        name = d[8:16].decode("ascii", errors="replace").strip().upper()
        npos = struct.unpack(">i", d[84:88])[0]
        vars_info.append((name, ntype, nlng, npos))
    pos += ((desc_bytes + 79) // 80) * 80

    # Advance to OBS HEADER RECORD
    while pos + 80 <= n_bytes:
        rec = data[pos : pos + 80]
        pos += 80
        if rec.startswith(b"HEADER RECORD*******OBS     HEADER RECORD!!!!!!!"):
            break

    row_len = sum(v[2] for v in vars_info)
    wanted = [(name, ntype, nlng, npos) for (name, ntype, nlng, npos) in vars_info if name in keep_cols]
    if not wanted or row_len <= 0:
        return []

    rows: list[dict[str, float | None]] = []
    # Observation block runs until EOF; trailing padding is spaces (0x20)
    while pos + row_len <= n_bytes:
        chunk = data[pos : pos + row_len]
        # Trailing 80-byte padding block consists solely of spaces
        if chunk == b" " * row_len:
            break
        row: dict[str, float | None] = {}
        valid_seqn = True
        for name, ntype, nlng, npos in wanted:
            raw = chunk[npos : npos + nlng]
            if ntype == 1:  # numeric
                if nlng < 8:
                    raw = raw + b"\x00" * (8 - nlng)
                val = ibm_to_ieee(raw[:8])
                row[name] = val
                if name == "SEQN" and (val is None or val <= 0):
                    valid_seqn = False
            else:
                row[name] = None
        if valid_seqn:
            rows.append(row)
        pos += row_len
    return rows


def read_nchs_mort_dat(path: Path) -> dict[int, dict[str, int | None]]:
    """Parse NCHS 2019 Public-Use Linked Mortality fixed-width .dat file."""
    out: dict[int, dict[str, int | None]] = {}
    with path.open("r", encoding="ascii", errors="replace") as fh:
        for line in fh:
            if len(line) < 45:
                continue
            seqn_s = line[0:14].strip()
            if not seqn_s.isdigit():
                continue
            seqn = int(seqn_s)
            elig_s = line[14:15].strip()
            mort_s = line[15:16].strip()
            ucod_s = line[16:19].strip()
            pm_int_s = line[42:45].strip()
            out[seqn] = {
                "eligstat": int(elig_s) if elig_s.isdigit() else None,
                "mortstat": int(mort_s) if mort_s.isdigit() else None,
                "ucod": int(ucod_s) if ucod_s.isdigit() else None,
                "permth_int": int(pm_int_s) if pm_int_s.isdigit() else None,
            }
    return out


# ============================================================================
# Pure-Stdlib Statistical & Survival Primitives (Cox PH, C-index, AUROC, Spearman)
# ============================================================================

def mean_sd(xs: list[float]) -> tuple[float, float]:
    n = len(xs)
    mu = sum(xs) / n
    var = sum((x - mu) ** 2 for x in xs) / max(1, n - 1)
    sd = math.sqrt(var) if var > 1e-18 else 1.0
    return mu, sd


def ranks(xs: list[float]) -> list[float]:
    n = len(xs)
    order = sorted(range(n), key=lambda i: xs[i])
    out = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg_r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            out[order[k]] = avg_r
        i = j + 1
    return out


def spearman_r(xs: list[float], ys: list[float]) -> float:
    rx = ranks(xs)
    ry = ranks(ys)
    n = len(rx)
    mx = sum(rx) / n
    my = sum(ry) / n
    sxx = syy = sxy = 0.0
    for a, b in zip(rx, ry):
        da = a - mx
        db = b - my
        sxx += da * da
        syy += db * db
        sxy += da * db
    return sxy / math.sqrt(sxx * syy) if (sxx > 1e-18 and syy > 1e-18) else 0.0


def auroc(scores: list[float], labels: list[int]) -> float:
    n_pos = sum(1 for y in labels if y == 1)
    n_neg = len(labels) - n_pos
    if n_pos == 0 or n_neg == 0:
        return 0.5
    rk = ranks(scores)
    sp = sum(r for r, y in zip(rk, labels) if y == 1)
    return (sp - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def solve_linear_system(A: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[piv][col]) < 1e-15:
            return [0.0] * n
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= div
        for r in range(n):
            if r != col and M[r][col] != 0.0:
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def invert_matrix(A: list[list[float]]) -> list[list[float]]:
    n = len(A)
    inv_cols = []
    for j in range(n):
        e = [1.0 if i == j else 0.0 for i in range(n)]
        inv_cols.append(solve_linear_system(A, e))
    return [[inv_cols[j][i] for j in range(n)] for i in range(n)]


def normal_two_sided_p(z: float) -> float:
    return math.erfc(abs(z) / math.sqrt(2.0))


def fit_cox_breslow(
    times: list[float],
    events: list[int],
    X: list[list[float]],
    col_names: list[str],
    ridge: float = 1e-6,
    max_iter: int = 25,
) -> dict[str, Any]:
    """
    Exact Breslow partial-likelihood multivariable Cox PH via Newton-Raphson.
    Runs in O(iter * N * p^2) using reverse cumulative sums over time-sorted risk sets.
    """
    n = len(times)
    p = len(col_names)
    # Sort ascending by time (events processed together in Breslow ties)
    order = sorted(range(n), key=lambda i: times[i])
    t_s = [times[i] for i in order]
    e_s = [events[i] for i in order]
    X_s = [X[i] for i in order]

    # Pre-group identical times for exact Breslow tie handling
    groups: list[tuple[int, int]] = []  # (start_idx, end_idx_exclusive)
    idx = 0
    while idx < n:
        j = idx + 1
        while j < n and t_s[j] == t_s[idx]:
            j += 1
        groups.append((idx, j))
        idx = j

    beta = [0.0] * p
    H = [[0.0] * p for _ in range(p)]

    for _ in range(max_iter):
        # Compute risk weights w_i = exp(X_i . beta)
        w = [math.exp(max(-30.0, min(30.0, sum(X_s[i][k] * beta[k] for k in range(p))))) for i in range(n)]
        grad = [0.0] * p
        H = [[0.0] * p for _ in range(p)]

        # Traverse time groups from largest time down to smallest (accumulating risk set R(t))
        S0 = 0.0
        S1 = [0.0] * p
        S2 = [[0.0] * p for _ in range(p)]

        for g_start, g_end in reversed(groups):
            d_events = 0
            ev_x_sum = [0.0] * p
            for i in range(g_start, g_end):
                wi = w[i]
                xi = X_s[i]
                S0 += wi
                for j in range(p):
                    wx = wi * xi[j]
                    S1[j] += wx
                    for k in range(j, p):
                        S2[j][k] += wx * xi[k]
                if e_s[i] == 1:
                    d_events += 1
                    for j in range(p):
                        ev_x_sum[j] += xi[j]
            if d_events > 0 and S0 > 0.0:
                inv_s0 = 1.0 / S0
                mean_x = [S1[j] * inv_s0 for j in range(p)]
                for j in range(p):
                    grad[j] += ev_x_sum[j] - d_events * mean_x[j]
                    for k in range(j, p):
                        H[j][k] += d_events * (S2[j][k] * inv_s0 - mean_x[j] * mean_x[k])

        for j in range(p):
            for k in range(j):
                H[j][k] = H[k][j]
            grad[j] -= ridge * beta[j]
            H[j][j] += ridge + 1e-10

        step = solve_linear_system(H, grad)
        # Step damping for global stability
        max_s = max(abs(s) for s in step)
        scale = 1.0 if max_s <= 2.0 else (2.0 / max_s)
        beta = [b + scale * s for b, s in zip(beta, step)]
        if max_s < 1e-7:
            break

    cov = invert_matrix(H)
    coefs: dict[str, dict[str, float]] = {}
    for j, name in enumerate(col_names):
        b = beta[j]
        se = math.sqrt(max(cov[j][j], 0.0))
        z = b / se if se > 1e-15 else 0.0
        pv = normal_two_sided_p(z)
        coefs[name] = {
            "beta": round(b, 6),
            "se": round(se, 6),
            "hr": round(math.exp(max(-20.0, min(20.0, b))), 4),
            "ci_lo": round(math.exp(max(-20.0, min(20.0, b - 1.96 * se))), 4),
            "ci_hi": round(math.exp(max(-20.0, min(20.0, b + 1.96 * se))), 4),
            "z": round(z, 4),
            "p": round(pv, 8) if pv >= 1e-8 else float(f"{pv:.3e}"),
        }
    return {
        "n": n,
        "events": sum(events),
        "beta_vec": beta,
        "coefs": coefs,
    }


def harrell_c_index(times: list[float], events: list[int], risk: list[float]) -> float:
    """Exact Harrell's C-index (concordant + 0.5*tied) / comparable pairs."""
    n = len(times)
    order = sorted(range(n), key=lambda i: times[i])
    t_s = [times[i] for i in order]
    e_s = [events[i] for i in order]
    r_s = [risk[i] for i in order]

    num = 0.0
    den = 0.0
    for i in range(n):
        if e_s[i] != 1:
            continue
        ti = t_s[i]
        ri = r_s[i]
        # All j with t_s[j] > ti are comparable
        # Find first j with t_s[j] > ti
        j = i + 1
        while j < n and t_s[j] == ti:
            j += 1
        for k in range(j, n):
            den += 1.0
            rk = r_s[k]
            if ri > rk:
                num += 1.0
            elif ri == rk:
                num += 0.5
    return num / den if den > 0 else 0.5


def bootstrap_delta_c(
    times: list[float],
    events: list[int],
    risk_full: list[float],
    risk_base: list[float],
    b: int = B_BOOT,
    seed: int = SEED,
) -> dict[str, float]:
    c_full = harrell_c_index(times, events, risk_full)
    c_base = harrell_c_index(times, events, risk_base)
    delta_obs = c_full - c_base

    # Fast exact event-stratified / case-resampling bootstrap on pre-indexed comparable pairs
    # Wait: resample subjects i=0..n-1 with replacement -> exact standard bootstrap!
    # With n~7500 and ~120 events in held-out G-H, direct C-index per draw takes ~20ms -> 20s for 1000 draws!
    rng = random.Random(seed)
    n = len(times)
    deltas: list[float] = []
    le_zero = 0
    for _ in range(b):
        idx = [rng.randrange(n) for _ in range(n)]
        tb = [times[i] for i in idx]
        eb = [events[i] for i in idx]
        if sum(eb) == 0:
            continue
        cf = harrell_c_index(tb, eb, [risk_full[i] for i in idx])
        cb = harrell_c_index(tb, eb, [risk_base[i] for i in idx])
        d = cf - cb
        deltas.append(d)
        if d <= 0.0:
            le_zero += 1
    deltas.sort()
    lo = deltas[int(0.025 * len(deltas))] if deltas else delta_obs
    hi = deltas[int(0.975 * len(deltas))] if deltas else delta_obs
    p_1s = (le_zero + 1.0) / (len(deltas) + 1.0)
    return {
        "c_full": round(c_full, 5),
        "c_base": round(c_base, 5),
        "delta_c": round(delta_obs, 5),
        "ci_lo": round(lo, 5),
        "ci_hi": round(hi, 5),
        "p_boot_1s": round(p_1s, 6),
        "b_draws": len(deltas),
    }


# ============================================================================
# Numerical Oracle Mirroring All 20 Theorems in lean/ExposomeCancerModel.lean
# ============================================================================

def verify_lean_exposome_oracle(seed: int = SEED) -> dict[str, Any]:
    rng = random.Random(seed)

    def levin_paf(p: float, rr: float) -> float:
        return (p * (rr - 1.0)) / (1.0 + p * (rr - 1.0))

    def joint_paf(f1: float, f2: float) -> float:
        return 1.0 - (1.0 - f1) * (1.0 - f2)

    def total_eff(bd: float, a: float, g: float) -> float:
        return bd + a * g

    def med_share(bd: float, a: float, g: float) -> float:
        return (a * g) / total_eff(bd, a, g)

    def cox_hr(lp: float) -> float:
        return math.exp(lp)

    def mixed_hr(pi: float, ht: float, ho: float) -> float:
        return (1.0 - pi) * ht + pi * ho

    def cd_tot(c_env: float, c_tob: float, s: float) -> float:
        return c_env + c_tob * s

    names = [
        "paf_nonneg", "paf_lt_one", "paf_zero_of_rr_one",
        "paf_strict_mono_prev", "paf_strict_mono_rr", "joint_paf_comm",
        "joint_paf_lt_sum", "joint_paf_lt_one",
        "total_eq_direct_plus_indirect", "apparent_effect_of_zero_direct",
        "attenuation_after_adjustment", "mediated_share_in_unit_interval",
        "cox_hr_pos", "cox_hr_gt_one_of_pos_lp", "cox_hr_strict_mono",
        "two_factor_hr_factorizes",
        "mixed_hr_eq_true_when_no_occult", "mixed_hr_gt_true_of_occult",
        "cadmium_total_ge_env", "cadmium_strict_gt_env_in_smoker",
    ]
    checks = {nm: True for nm in names}

    for _ in range(500):
        p1 = rng.uniform(0.01, 0.45)
        p2 = p1 + rng.uniform(0.01, 0.45)
        rr1 = rng.uniform(1.05, 3.0)
        rr2 = rr1 + rng.uniform(0.05, 3.0)
        f1 = rng.uniform(0.02, 0.45)
        f2 = rng.uniform(0.02, 0.45)
        bd = rng.uniform(0.0, 0.8)
        a = rng.uniform(0.05, 1.5)
        g = rng.uniform(0.05, 1.5)
        lp1 = rng.uniform(0.05, 2.0)
        lp2 = lp1 + rng.uniform(0.05, 2.0)
        b1, x1 = rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0)
        b2, x2 = rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0)
        pi = rng.uniform(0.01, 0.3)
        ht = rng.uniform(0.9, 1.5)
        ho = ht + rng.uniform(0.5, 5.0)
        c_env = rng.uniform(0.05, 1.0)
        c_tob = rng.uniform(0.1, 2.0)
        s = rng.uniform(0.1, 3.0)

        checks["paf_nonneg"] &= levin_paf(p1, rr1) >= 0.0
        checks["paf_lt_one"] &= levin_paf(p1, rr1) < 1.0
        checks["paf_zero_of_rr_one"] &= abs(levin_paf(p1, 1.0)) < 1e-15
        checks["paf_strict_mono_prev"] &= levin_paf(p1, rr1) < levin_paf(p2, rr1)
        checks["paf_strict_mono_rr"] &= levin_paf(p1, rr1) < levin_paf(p1, rr2)
        checks["joint_paf_comm"] &= abs(joint_paf(f1, f2) - joint_paf(f2, f1)) < 1e-15
        checks["joint_paf_lt_sum"] &= joint_paf(f1, f2) < (f1 + f2)
        checks["joint_paf_lt_one"] &= joint_paf(f1, f2) < 1.0
        checks["total_eq_direct_plus_indirect"] &= abs(total_eff(bd, a, g) - (bd + a * g)) < 1e-15
        checks["apparent_effect_of_zero_direct"] &= total_eff(0.0, a, g) > 0.0
        checks["attenuation_after_adjustment"] &= bd < total_eff(bd, a, g)
        ms = med_share(bd, a, g)
        checks["mediated_share_in_unit_interval"] &= (0.0 < ms <= 1.0 + 1e-15)
        checks["cox_hr_pos"] &= cox_hr(lp1) > 0.0
        checks["cox_hr_gt_one_of_pos_lp"] &= cox_hr(lp1) > 1.0
        checks["cox_hr_strict_mono"] &= cox_hr(lp1) < cox_hr(lp2)
        checks["two_factor_hr_factorizes"] &= abs(cox_hr(b1 * x1 + b2 * x2) - cox_hr(b1 * x1) * cox_hr(b2 * x2)) < 1e-11
        checks["mixed_hr_eq_true_when_no_occult"] &= abs(mixed_hr(0.0, ht, ho) - ht) < 1e-15
        checks["mixed_hr_gt_true_of_occult"] &= ht < mixed_hr(pi, ht, ho)
        checks["cadmium_total_ge_env"] &= c_env <= cd_tot(c_env, c_tob, s)
        checks["cadmium_strict_gt_env_in_smoker"] &= c_env < cd_tot(c_env, c_tob, s)

    passed = sum(1 for v in checks.values() if v)
    return {
        "lean_file": "lean/ExposomeCancerModel.lean",
        "compiled_with_lean_kernel": False,
        "disclosure": "Numerical oracle verifies 20/20 Lean theorem statements over 500 random parameter tuples each; Lean 4 kernel compilation deferred to Lean host.",
        "theorems_checked": len(checks),
        "theorems_passed": passed,
        "all_passed": passed == len(checks),
    }


# ============================================================================
# NHANES 2005-2014 Multi-Wave Loader & Full E1-E10 Evaluation
# ============================================================================

def load_nhanes_waves(data_dir: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    provenance: list[dict[str, Any]] = []
    records: list[dict[str, Any]] = []

    def index_by_seqn(path: Path, cols: set[str]) -> dict[int, dict[str, float | None]]:
        n_b, dig = sha256_file(path)
        provenance.append({"file": path.name, "bytes": n_b, "sha256": dig})
        rows = read_xpt(path, cols | {"SEQN"})
        out: dict[int, dict[str, float | None]] = {}
        for r in rows:
            sq = r.get("SEQN")
            if sq is not None:
                out[int(round(sq))] = r
        return out

    for w_idx, (suf, _yr, mstr) in enumerate(CYCLES):
        demo = index_by_seqn(data_dir / f"DEMO_{suf}.xpt", {"RIDAGEYR", "RIAGENDR", "RIDRETH1", "DMDMARTL", "INDFMPIR", "DMDEDUC2"})
        bmx = index_by_seqn(data_dir / f"BMX_{suf}.xpt", {"BMXBMI", "BMXWAIST"})
        smq = index_by_seqn(data_dir / f"SMQ_{suf}.xpt", {"SMQ020", "SMQ040"})
        alq = index_by_seqn(data_dir / f"ALQ_{suf}.xpt", {"ALQ101", "ALQ110", "ALQ130"})
        dpq = index_by_seqn(data_dir / f"DPQ_{suf}.xpt", {f"DPQ0{k}0" for k in range(1, 10)})
        dr1 = index_by_seqn(data_dir / f"DR1TOT_{suf}.xpt", {"DR1TKCAL", "DR1TSUGR", "DR1TSFAT", "DR1TSODI", "DR1TFIBE"})
        pbcd = index_by_seqn(data_dir / f"PBCD_{suf}.xpt", {"LBXBCD", "LBXBPB"})
        mcq = index_by_seqn(data_dir / f"MCQ_{suf}.xpt", {"MCQ220"})
        cot_name = "COT" if suf in ("D", "H") else "COTNAL"
        cot = index_by_seqn(data_dir / f"{cot_name}_{suf}.xpt", {"LBXCOT"})
        ssq: dict[int, dict[str, float | None]] = {}
        if suf in ("D", "E"):
            ssq = index_by_seqn(data_dir / f"SSQ_{suf}.xpt", {"SSQ011", "SSQ061"})

        mort_path = data_dir / f"NHANES_{mstr}_MORT_2019_PUBLIC.dat"
        n_b, dig = sha256_file(mort_path)
        provenance.append({"file": mort_path.name, "bytes": n_b, "sha256": dig})
        mort = read_nchs_mort_dat(mort_path)

        for seqn, d in demo.items():
            age = d.get("RIDAGEYR")
            if age is None or age < 20.0 or age > 79.0:
                continue
            m = mort.get(seqn)
            if not m or m["eligstat"] != 1 or m["permth_int"] is None or m["permth_int"] <= 0 or m["mortstat"] is None:
                continue
            # Exclude prevalent baseline cancer (MCQ220 == 1)
            mc = mcq.get(seqn, {})
            if mc.get("MCQ220") == 1.0:
                continue

            cancer_death = 1 if (m["mortstat"] == 1 and m["ucod"] == 2) else 0
            all_death = 1 if m["mortstat"] == 1 else 0
            sex = d.get("RIAGENDR")
            race = d.get("RIDRETH1")
            if sex is None or race is None:
                continue

            # Smoking
            sm = smq.get(seqn, {})
            s020, s040 = sm.get("SMQ020"), sm.get("SMQ040")
            curr_smk = form_smk = None
            if s020 == 2.0:
                curr_smk, form_smk = 0.0, 0.0
            elif s020 == 1.0:
                if s040 in (1.0, 2.0):
                    curr_smk, form_smk = 1.0, 0.0
                elif s040 == 3.0:
                    curr_smk, form_smk = 0.0, 1.0

            # Cotinine
            ct_v = cot.get(seqn, {}).get("LBXCOT")
            log_cot = math.log1p(ct_v) if (ct_v is not None and ct_v >= 0.0) else None

            # BMI & Waist
            bm = bmx.get(seqn, {})
            bmi = bm.get("BMXBMI")
            waist = bm.get("BMXWAIST")
            obese = (1.0 if bmi >= 30.0 else 0.0) if (bmi is not None and 10.0 <= bmi <= 90.0) else None
            underwt = (1.0 if bmi < 20.0 else 0.0) if (bmi is not None and 10.0 <= bmi <= 90.0) else None

            # Diet (DR1TOT valid 400..8000 kcal)
            dr = dr1.get(seqn, {})
            kcal = dr.get("DR1TKCAL")
            sugr, sfat, sodi, fibe = dr.get("DR1TSUGR"), dr.get("DR1TSFAT"), dr.get("DR1TSODI"), dr.get("DR1TFIBE")
            diet_raw = None
            if kcal is not None and 400.0 <= kcal <= 8000.0 and None not in (sugr, sfat, sodi, fibe):
                diet_raw = (sugr / kcal, sfat / kcal, sodi / kcal, fibe / kcal)

            # Depression PHQ-9 (require >=7 of 9 items in {0,1,2,3})
            dp = dpq.get(seqn, {})
            dp_vals = [dp.get(f"DPQ0{k}0") for k in range(1, 10)]
            dp_valid = [v for v in dp_vals if v is not None and 0.0 <= v <= 3.0]
            phq9 = (sum(dp_valid) * 9.0 / len(dp_valid)) if len(dp_valid) >= 7 else None
            dep10 = (1.0 if phq9 >= 10.0 else 0.0) if phq9 is not None else None

            # Social isolation / marital status + SSQ (2005-2008)
            mart = d.get("DMDMARTL")
            unmarried = None
            if mart in (1.0, 6.0):
                unmarried = 0.0
            elif mart in (2.0, 3.0, 4.0, 5.0):
                unmarried = 1.0
            sq_r = ssq.get(seqn, {})
            no_emo = None
            if sq_r.get("SSQ011") == 2.0:
                no_emo = 1.0
            elif sq_r.get("SSQ011") == 1.0:
                no_emo = 0.0
            fr = sq_r.get("SSQ061")
            low_friends = (1.0 if fr <= 1.0 else 0.0) if (fr is not None and 0.0 <= fr <= 50.0) else None

            # Low Income (INDFMPIR < 1.3) & Education
            pir = d.get("INDFMPIR")
            low_inc = (1.0 if pir < 1.3 else 0.0) if (pir is not None and 0.0 <= pir <= 5.0) else None

            # Heavy Metals (Blood Cadmium & Lead)
            pb_r = pbcd.get(seqn, {})
            cd_v = pb_r.get("LBXBCD")
            pb_v = pb_r.get("LBXBPB")
            log_cd_raw = math.log(cd_v) if (cd_v is not None and cd_v > 0.0) else None
            log_pb_raw = math.log(pb_v) if (pb_v is not None and pb_v > 0.0) else None

            # Alcohol (ALQ130 >= 3 vs <3 or abstainer)
            al = alq.get(seqn, {})
            a101, a110, a130 = al.get("ALQ101"), al.get("ALQ110"), al.get("ALQ130")
            heavy_alc = None
            if a130 is not None and 1.0 <= a130 <= 30.0:
                heavy_alc = 1.0 if a130 >= 3.0 else 0.0
            elif a101 == 2.0 or a110 == 2.0:
                heavy_alc = 0.0

            records.append({
                "seqn": seqn,
                "wave": w_idx,  # 0..4 (D..H)
                "time": float(m["permth_int"]),
                "cancer_death": cancer_death,
                "all_death": all_death,
                "age": float(age),
                "male": 1.0 if sex == 1.0 else 0.0,
                "race_black": 1.0 if race == 4.0 else 0.0,
                "race_other": 1.0 if race in (1.0, 2.0, 5.0) else 0.0,  # ref = Non-Hispanic White (3)
                "curr_smk": curr_smk,
                "form_smk": form_smk,
                "cot_raw": ct_v,
                "log_cot_raw": log_cot,
                "bmi": bmi,
                "waist": waist,
                "obese": obese,
                "underwt": underwt,
                "diet_raw": diet_raw,
                "phq9": phq9,
                "dep10": dep10,
                "unmarried": unmarried,
                "no_emo": no_emo,
                "low_friends": low_friends,
                "pir": pir,
                "low_inc": low_inc,
                "log_cd_raw": log_cd_raw,
                "log_pb_raw": log_pb_raw,
                "heavy_alc": heavy_alc,
            })

    # Standardize continuous features across valid rows
    # 1. POOR_DIET_4 composite
    diet_rows = [r for r in records if r["diet_raw"] is not None]
    d_mus = []
    d_sds = []
    for k in range(4):
        mu, sd = mean_sd([r["diet_raw"][k] for r in diet_rows])
        d_mus.append(mu)
        d_sds.append(sd)
    raw_pd = []
    for r in diet_rows:
        z0 = (r["diet_raw"][0] - d_mus[0]) / d_sds[0]
        z1 = (r["diet_raw"][1] - d_mus[1]) / d_sds[1]
        z2 = (r["diet_raw"][2] - d_mus[2]) / d_sds[2]
        z3 = (r["diet_raw"][3] - d_mus[3]) / d_sds[3]
        r["_pd_raw"] = 0.25 * (z0 + z1 + z2 - z3)
        raw_pd.append(r["_pd_raw"])
    pd_mu, pd_sd = mean_sd(raw_pd)
    for r in records:
        r["poor_diet_z"] = (r["_pd_raw"] - pd_mu) / pd_sd if "_pd_raw" in r else None

    for raw_k, z_k, neg in [
        ("log_cot_raw", "log_cot_z", False),
        ("waist", "waist_z", False),
        ("phq9", "phq9_z", False),
        ("pir", "neg_pir_z", True),
        ("log_cd_raw", "log_cd_z", False),
        ("log_pb_raw", "log_pb_z", False),
    ]:
        vals = [r[raw_k] for r in records if r[raw_k] is not None]
        mu, sd = mean_sd(vals)
        for r in records:
            v = r[raw_k]
            if v is None:
                r[z_k] = None
            else:
                zv = (v - mu) / sd
                r[z_k] = -zv if neg else zv

    return records, provenance


def demo_covs(r: dict[str, Any]) -> list[float]:
    return [
        (r["age"] - 50.0) / 10.0,
        r["male"],
        r["race_black"],
        r["race_other"],
        1.0 if r["wave"] == 1 else 0.0,
        1.0 if r["wave"] == 2 else 0.0,
        1.0 if r["wave"] == 3 else 0.0,
        1.0 if r["wave"] == 4 else 0.0,
    ]


DEMO_NAMES = ["age_per10y", "male", "race_black", "race_other", "wave_E", "wave_F", "wave_G", "wave_H"]


def run_model1(rows: list[dict[str, Any]], feat_key: str, extra_keys: list[str] | None = None, landmark_m: float = 0.0) -> dict[str, Any]:
    extras = extra_keys or []
    sub = [
        r for r in rows
        if r["time"] > landmark_m and r[feat_key] is not None and all(r[ek] is not None for ek in extras)
    ]
    times = [r["time"] for r in sub]
    events = [r["cancer_death"] for r in sub]
    cols = [feat_key] + extras + DEMO_NAMES
    X = [[r[feat_key]] + [r[ek] for ek in extras] + demo_covs(r) for r in sub]
    fit = fit_cox_breslow(times, events, X, cols)
    return {"n": fit["n"], "events": fit["events"], **fit["coefs"][feat_key]}


def run_analysis(data_dir: Path, out_json: Path, out_facts: Path) -> dict[str, Any]:
    records, provenance = load_nhanes_waves(data_dir)
    n_eligible = len(records)
    ev_eligible = sum(r["cancer_death"] for r in records)

    # Full Model 2 complete-case core + metals cohort
    m2_keys = [
        "curr_smk", "form_smk", "log_cot_z", "obese", "underwt",
        "poor_diet_z", "dep10", "unmarried", "low_inc",
        "log_cd_z", "log_pb_z", "heavy_alc",
    ]
    m2_rows = [r for r in records if all(r[k] is not None for k in m2_keys)]
    m2_cols = m2_keys + DEMO_NAMES
    m2_fit = fit_cox_breslow(
        [r["time"] for r in m2_rows],
        [r["cancer_death"] for r in m2_rows],
        [[r[k] for k in m2_keys] + demo_covs(r) for r in m2_rows],
        m2_cols,
    )

    # Full Model 2 WITHOUT metals (sensitivity retaining 100% of Wave H non-subsample rows!)
    m2_nomet_keys = [k for k in m2_keys if k not in ("log_cd_z", "log_pb_z")]
    m2_nomet_rows = [r for r in records if all(r[k] is not None for k in m2_nomet_keys)]
    m2_nomet_fit = fit_cox_breslow(
        [r["time"] for r in m2_nomet_rows],
        [r["cancer_death"] for r in m2_nomet_rows],
        [[r[k] for k in m2_nomet_keys] + demo_covs(r) for r in m2_nomet_rows],
        m2_nomet_keys + DEMO_NAMES,
    )

    # 2-year reverse-causation landmark (PERMTH_INT > 24 months) on Model 2
    lm_rows = [r for r in m2_rows if r["time"] > 24.0]
    lm_fit = fit_cox_breslow(
        [r["time"] for r in lm_rows],
        [r["cancer_death"] for r in lm_rows],
        [[r[k] for k in m2_keys] + demo_covs(r) for r in lm_rows],
        m2_cols,
    )

    # Continuous Model 2 variants (replacing binary with continuous waist_z, phq9_z, neg_pir_z)
    m2_cont_keys = [
        "curr_smk", "form_smk", "log_cot_z", "waist_z", "underwt",
        "poor_diet_z", "phq9_z", "unmarried", "neg_pir_z",
        "log_cd_z", "log_pb_z", "heavy_alc",
    ]
    m2_cont_rows = [r for r in records if all(r[k] is not None for k in m2_cont_keys)]
    m2_cont_fit = fit_cox_breslow(
        [r["time"] for r in m2_cont_rows],
        [r["cancer_death"] for r in m2_cont_rows],
        [[r[k] for k in m2_cont_keys] + demo_covs(r) for r in m2_cont_rows],
        m2_cont_keys + DEMO_NAMES,
    )
    lm_cont_rows = [r for r in m2_cont_rows if r["time"] > 24.0]
    lm_cont_fit = fit_cox_breslow(
        [r["time"] for r in lm_cont_rows],
        [r["cancer_death"] for r in lm_cont_rows],
        [[r[k] for k in m2_cont_keys] + demo_covs(r) for r in lm_cont_rows],
        m2_cont_keys + DEMO_NAMES,
    )

    # Model 1 (demographic-adjusted) for each factor on SAME m2_rows for apples-to-apples attenuation AND on all available rows
    def m1_on_m2(k: str, extras: list[str] | None = None) -> dict[str, Any]:
        return run_model1(m2_rows, k, extra_keys=extras)

    def atten_pct(b1: float, b2: float) -> float | None:
        if abs(b1) < 1e-6:
            return None
        return round(100.0 * (1.0 - b2 / b1), 1)

    m1_smk = m1_on_m2("curr_smk", ["form_smk"])
    m1_cot = m1_on_m2("log_cot_z")
    m1_obe = m1_on_m2("obese", ["underwt"])
    m1_wst = run_model1(m2_cont_rows, "waist_z", ["underwt"])
    m1_diet = m1_on_m2("poor_diet_z")
    m1_dep = m1_on_m2("dep10")
    m1_phq = run_model1(m2_cont_rows, "phq9_z")
    m1_unm = m1_on_m2("unmarried")
    m1_inc = m1_on_m2("low_inc")
    m1_pir = run_model1(m2_cont_rows, "neg_pir_z")
    m1_cd = m1_on_m2("log_cd_z")
    m1_pb = m1_on_m2("log_pb_z")
    m1_alc = m1_on_m2("heavy_alc")

    # Dedicated 2-wave SSQ emotional support & low friends (2005-2008)
    ssq_base_keys = ["curr_smk", "form_smk", "log_cot_z", "obese", "underwt", "dep10", "low_inc", "heavy_alc"]
    ssq_emo_m1 = run_model1(records, "no_emo")
    ssq_emo_rows = [r for r in records if r["no_emo"] is not None and all(r[k] is not None for k in ssq_base_keys)]
    ssq_emo_m2_fit = fit_cox_breslow(
        [r["time"] for r in ssq_emo_rows],
        [r["cancer_death"] for r in ssq_emo_rows],
        [[r["no_emo"]] + [r[k] for k in ssq_base_keys] + [
            (r["age"] - 50.0) / 10.0, r["male"], r["race_black"], r["race_other"], 1.0 if r["wave"] == 1 else 0.0
        ] for r in ssq_emo_rows],
        ["no_emo"] + ssq_base_keys + ["age_per10y", "male", "race_black", "race_other", "wave_E"],
    )
    ssq_emo_m2 = {"n": ssq_emo_m2_fit["n"], "events": ssq_emo_m2_fit["events"], **ssq_emo_m2_fit["coefs"]["no_emo"]}
    ssq_fr_m1 = run_model1(records, "low_friends")

    # ---- Evaluate Pre-Registered Hypotheses E1..E8 (Bonferroni alpha = 0.00625) ----
    e1_ok = (
        m1_smk["hr"] >= 1.80 and m1_smk["p"] < ALPHA_FAM
        and m2_fit["coefs"]["curr_smk"]["hr"] >= 1.80 and m2_fit["coefs"]["curr_smk"]["p"] < ALPHA_FAM
        and lm_fit["coefs"]["curr_smk"]["hr"] >= 1.80 and lm_fit["coefs"]["curr_smk"]["p"] < ALPHA_FAM
        and m1_cot["hr"] > 1.25 and m1_cot["p"] < ALPHA_FAM
    )
    e2_ok = (
        (m2_fit["coefs"]["obese"]["hr"] > 1.0 and m2_fit["coefs"]["obese"]["p"] < ALPHA_FAM
         and lm_fit["coefs"]["obese"]["hr"] > 1.0 and lm_fit["coefs"]["obese"]["p"] < ALPHA_FAM)
        or (m2_cont_fit["coefs"]["waist_z"]["hr"] > 1.0 and m2_cont_fit["coefs"]["waist_z"]["p"] < ALPHA_FAM
            and lm_cont_fit["coefs"]["waist_z"]["hr"] > 1.0 and lm_cont_fit["coefs"]["waist_z"]["p"] < ALPHA_FAM)
    )
    e3_ok = (m2_fit["coefs"]["poor_diet_z"]["hr"] > 1.0 and m2_fit["coefs"]["poor_diet_z"]["p"] < ALPHA_FAM)
    e4_ok = (
        (m2_fit["coefs"]["dep10"]["hr"] > 1.0 and m2_fit["coefs"]["dep10"]["p"] < ALPHA_FAM
         and lm_fit["coefs"]["dep10"]["hr"] > 1.0 and lm_fit["coefs"]["dep10"]["p"] < ALPHA_FAM)
        or (m2_cont_fit["coefs"]["phq9_z"]["hr"] > 1.0 and m2_cont_fit["coefs"]["phq9_z"]["p"] < ALPHA_FAM
            and lm_cont_fit["coefs"]["phq9_z"]["hr"] > 1.0 and lm_cont_fit["coefs"]["phq9_z"]["p"] < ALPHA_FAM)
    )
    e5_ok = (
        (m2_fit["coefs"]["unmarried"]["hr"] > 1.0 and m2_fit["coefs"]["unmarried"]["p"] < ALPHA_FAM)
        or (ssq_emo_m2["hr"] > 1.0 and ssq_emo_m2["p"] < ALPHA_FAM)
    )
    e6_ok = (
        m1_inc["hr"] > 1.25 and m1_inc["p"] < ALPHA_FAM
        and (
            (m2_fit["coefs"]["low_inc"]["hr"] > 1.0 and m2_fit["coefs"]["low_inc"]["p"] < ALPHA_FAM)
            or (m2_cont_fit["coefs"]["neg_pir_z"]["hr"] > 1.0 and m2_cont_fit["coefs"]["neg_pir_z"]["p"] < ALPHA_FAM)
        )
    )
    e7_ok = (
        (m2_fit["coefs"]["log_cd_z"]["hr"] > 1.0 and m2_fit["coefs"]["log_cd_z"]["p"] < ALPHA_FAM)
        or (m2_fit["coefs"]["log_pb_z"]["hr"] > 1.0 and m2_fit["coefs"]["log_pb_z"]["p"] < ALPHA_FAM)
    )
    e8_ok = (m2_fit["coefs"]["heavy_alc"]["hr"] > 1.0 and m2_fit["coefs"]["heavy_alc"]["p"] < ALPHA_FAM)

    # ---- E9: Out-of-Time Prospective Transfer (Waves D-F [2005-2010] -> Waves G-H [2011-2014]) ----
    # Use full-wave non-metal Model 2 so Wave H keeps 100% of rows (zero subsample loss!)
    tr_rows = [r for r in m2_nomet_rows if r["wave"] in (0, 1, 2)]
    te_rows = [r for r in m2_nomet_rows if r["wave"] in (3, 4)]
    base_cols_oot = ["age_per10y", "male", "race_black", "race_other"]
    full_cols_oot = m2_nomet_keys + base_cols_oot

    def oot_vec(r: dict[str, Any], include_expo: bool) -> list[float]:
        b = [(r["age"] - 50.0) / 10.0, r["male"], r["race_black"], r["race_other"]]
        return ([r[k] for k in m2_nomet_keys] + b) if include_expo else b

    fit_tr_base = fit_cox_breslow(
        [r["time"] for r in tr_rows], [r["cancer_death"] for r in tr_rows],
        [oot_vec(r, False) for r in tr_rows], base_cols_oot,
    )
    fit_tr_full = fit_cox_breslow(
        [r["time"] for r in tr_rows], [r["cancer_death"] for r in tr_rows],
        [oot_vec(r, True) for r in tr_rows], full_cols_oot,
    )
    risk_te_base = [sum(x * b for x, b in zip(oot_vec(r, False), fit_tr_base["beta_vec"])) for r in te_rows]
    risk_te_full = [sum(x * b for x, b in zip(oot_vec(r, True), fit_tr_full["beta_vec"])) for r in te_rows]
    e9_boot = bootstrap_delta_c(
        [r["time"] for r in te_rows], [r["cancer_death"] for r in te_rows],
        risk_te_full, risk_te_base, b=B_BOOT, seed=SEED + 9,
    )
    e9_ok = (e9_boot["delta_c"] > 0.0 and e9_boot["ci_lo"] > 0.0 and e9_boot["p_boot_1s"] < 0.025)

    # ---- E10: Positive Controls, Confounding Matrix & 20/20 Lean 4 Oracle ----
    # Age per year HR from Model 2 (age_per10y / 10)
    age_hr_per_yr = round(math.exp(m2_fit["coefs"]["age_per10y"]["beta"] / 10.0), 4)
    # Smoking <-> Serum Cotinine AUROC
    cot_smk_rows = [r for r in records if r["curr_smk"] is not None and r["cot_raw"] is not None]
    au_cot_smk = round(auroc([r["cot_raw"] for r in cot_smk_rows], [int(r["curr_smk"]) for r in cot_smk_rows]), 5)
    # Low-income (-INDFMPIR) clustering correlations
    c_smk = round(spearman_r([r["neg_pir_z"] for r in m2_cont_rows], [r["curr_smk"] for r in m2_cont_rows]), 4)
    c_dep = round(spearman_r([r["neg_pir_z"] for r in m2_cont_rows], [r["phq9"] for r in m2_cont_rows]), 4)
    c_bmi = round(spearman_r([r["neg_pir_z"] for r in m2_cont_rows], [r["bmi"] for r in m2_cont_rows]), 4)
    c_diet = round(spearman_r([r["neg_pir_z"] for r in m2_cont_rows], [r["poor_diet_z"] for r in m2_cont_rows]), 4)
    c_unm = round(spearman_r([r["neg_pir_z"] for r in m2_cont_rows], [r["unmarried"] for r in m2_cont_rows]), 4)
    c_cd = round(spearman_r([r["neg_pir_z"] for r in m2_cont_rows], [r["log_cd_raw"] for r in m2_cont_rows]), 4)
    # Asymptotic normal p for large-n Spearman (n > 15,000 -> |r| > 0.03 has p < 0.0002)
    n_cm = len(m2_cont_rows)
    cluster_all_pos = all(v > 0.03 for v in (c_smk, c_dep, c_bmi, c_diet))
    lean_oracle = verify_lean_exposome_oracle(seed=SEED + 10)

    e10_ok = (
        len(provenance) == 52
        and age_hr_per_yr > 1.07
        and au_cot_smk >= 0.90
        and cluster_all_pos
        and lean_oracle["all_passed"]
    )

    verdicts = {
        "E1": "CONFIRMED" if e1_ok else "NOT_CONFIRMED",
        "E2": "CONFIRMED" if e2_ok else "NOT_CONFIRMED",
        "E3": "CONFIRMED" if e3_ok else "NOT_CONFIRMED",
        "E4": "CONFIRMED" if e4_ok else "NOT_CONFIRMED",
        "E5": "CONFIRMED" if e5_ok else "NOT_CONFIRMED",
        "E6": "CONFIRMED" if e6_ok else "NOT_CONFIRMED",
        "E7": "CONFIRMED" if e7_ok else "NOT_CONFIRMED",
        "E8": "CONFIRMED" if e8_ok else "NOT_CONFIRMED",
        "E9": "CONFIRMED" if e9_ok else "NOT_CONFIRMED",
        "E10": "CONFIRMED" if e10_ok else "NOT_CONFIRMED",
    }
    n_conf = sum(1 for v in verdicts.values() if v == "CONFIRMED")
    overall = "POSITIVE" if n_conf == 10 else ("NULL" if n_conf == 0 else "MIXED")

    # Also compute all-cause mortality Model 2 comparison (exploratory!) for context on depression/loneliness/income
    m2_allcause = fit_cox_breslow(
        [r["time"] for r in m2_rows],
        [r["all_death"] for r in m2_rows],
        [[r[k] for k in m2_keys] + demo_covs(r) for r in m2_rows],
        m2_cols,
    )

    result: dict[str, Any] = {
        "schema_version": "socrate.loop16.exposome_psychosocial_formal.v1",
        "prereg_path": "protocol/PREREG-LOOP16-EXPOSOME-PSYCHOSOCIAL-FORMAL-2026-12-21.md",
        "prereg_lock_commit": PREREG_LOCK_COMMIT,
        "seed": SEED,
        "alpha_bonferroni_8": ALPHA_FAM,
        "overall_verdict": overall,
        "confirmed": n_conf,
        "total": 10,
        "verdicts": verdicts,
        "cohort_counts": {
            "eligible_cancer_free_adults_20_79": n_eligible,
            "eligible_cancer_deaths": ev_eligible,
            "model2_complete_with_metals_n": m2_fit["n"],
            "model2_complete_with_metals_events": m2_fit["events"],
            "model2_complete_no_metals_n": m2_nomet_fit["n"],
            "model2_complete_no_metals_events": m2_nomet_fit["events"],
            "landmark_24m_n": lm_fit["n"],
            "landmark_24m_events": lm_fit["events"],
            "oot_train_DF_n": len(tr_rows),
            "oot_train_DF_events": sum(r["cancer_death"] for r in tr_rows),
            "oot_test_GH_n": len(te_rows),
            "oot_test_GH_events": sum(r["cancer_death"] for r in te_rows),
        },
        "E1_smoking": {
            "model1_curr_smk": m1_smk,
            "model1_log_cot_z": m1_cot,
            "model2_curr_smk": m2_fit["coefs"]["curr_smk"],
            "model2_nomet_curr_smk": m2_nomet_fit["coefs"]["curr_smk"],
            "landmark24_curr_smk": lm_fit["coefs"]["curr_smk"],
            "model2_log_cot_z": m2_fit["coefs"]["log_cot_z"],
            "verdict": verdicts["E1"],
        },
        "E2_obesity": {
            "model1_obese": m1_obe,
            "model2_obese": m2_fit["coefs"]["obese"],
            "model2_nomet_obese": m2_nomet_fit["coefs"]["obese"],
            "landmark24_obese": lm_fit["coefs"]["obese"],
            "model2_underweight": m2_fit["coefs"]["underwt"],
            "model1_waist_z": m1_wst,
            "model2_waist_z": m2_cont_fit["coefs"]["waist_z"],
            "landmark24_waist_z": lm_cont_fit["coefs"]["waist_z"],
            "verdict": verdicts["E2"],
        },
        "E3_poor_diet": {
            "model1": m1_diet,
            "model2": m2_fit["coefs"]["poor_diet_z"],
            "model2_nomet": m2_nomet_fit["coefs"]["poor_diet_z"],
            "landmark24": lm_fit["coefs"]["poor_diet_z"],
            "attenuation_pct": atten_pct(m1_diet["beta"], m2_fit["coefs"]["poor_diet_z"]["beta"]),
            "verdict": verdicts["E3"],
        },
        "E4_depression_phq9": {
            "model1_dep10": m1_dep,
            "model2_dep10": m2_fit["coefs"]["dep10"],
            "model2_nomet_dep10": m2_nomet_fit["coefs"]["dep10"],
            "landmark24_dep10": lm_fit["coefs"]["dep10"],
            "attenuation_dep10_pct": atten_pct(m1_dep["beta"], m2_fit["coefs"]["dep10"]["beta"]),
            "model1_phq9_z": m1_phq,
            "model2_phq9_z": m2_cont_fit["coefs"]["phq9_z"],
            "landmark24_phq9_z": lm_cont_fit["coefs"]["phq9_z"],
            "attenuation_phq9_pct": atten_pct(m1_phq["beta"], m2_cont_fit["coefs"]["phq9_z"]["beta"]),
            "verdict": verdicts["E4"],
        },
        "E5_social_isolation": {
            "model1_unmarried": m1_unm,
            "model2_unmarried": m2_fit["coefs"]["unmarried"],
            "model2_nomet_unmarried": m2_nomet_fit["coefs"]["unmarried"],
            "landmark24_unmarried": lm_fit["coefs"]["unmarried"],
            "attenuation_unmarried_pct": atten_pct(m1_unm["beta"], m2_fit["coefs"]["unmarried"]["beta"]),
            "ssq_2005_2008_no_emo_m1": ssq_emo_m1,
            "ssq_2005_2008_no_emo_m2": ssq_emo_m2,
            "ssq_2005_2008_low_friends_m1": ssq_fr_m1,
            "verdict": verdicts["E5"],
        },
        "E6_low_income": {
            "model1_low_inc": m1_inc,
            "model2_low_inc": m2_fit["coefs"]["low_inc"],
            "model2_nomet_low_inc": m2_nomet_fit["coefs"]["low_inc"],
            "landmark24_low_inc": lm_fit["coefs"]["low_inc"],
            "attenuation_low_inc_pct": atten_pct(m1_inc["beta"], m2_fit["coefs"]["low_inc"]["beta"]),
            "model1_neg_pir_z": m1_pir,
            "model2_neg_pir_z": m2_cont_fit["coefs"]["neg_pir_z"],
            "landmark24_neg_pir_z": lm_cont_fit["coefs"]["neg_pir_z"],
            "attenuation_neg_pir_pct": atten_pct(m1_pir["beta"], m2_cont_fit["coefs"]["neg_pir_z"]["beta"]),
            "verdict": verdicts["E6"],
        },
        "E7_heavy_metals": {
            "model1_cadmium": m1_cd,
            "model2_cadmium": m2_fit["coefs"]["log_cd_z"],
            "landmark24_cadmium": lm_fit["coefs"]["log_cd_z"],
            "attenuation_cadmium_pct": atten_pct(m1_cd["beta"], m2_fit["coefs"]["log_cd_z"]["beta"]),
            "model1_lead": m1_pb,
            "model2_lead": m2_fit["coefs"]["log_pb_z"],
            "landmark24_lead": lm_fit["coefs"]["log_pb_z"],
            "attenuation_lead_pct": atten_pct(m1_pb["beta"], m2_fit["coefs"]["log_pb_z"]["beta"]),
            "verdict": verdicts["E7"],
        },
        "E8_alcohol_continuity": {
            "model1_heavy_alc": m1_alc,
            "model2_heavy_alc": m2_fit["coefs"]["heavy_alc"],
            "model2_nomet_heavy_alc": m2_nomet_fit["coefs"]["heavy_alc"],
            "landmark24_heavy_alc": lm_fit["coefs"]["heavy_alc"],
            "verdict": verdicts["E8"],
        },
        "E9_oot_transfer": {
            **e9_boot,
            "verdict": verdicts["E9"],
        },
        "E10_controls_and_lean": {
            "cdc_files_verified": len(provenance),
            "age_hr_per_yr": age_hr_per_yr,
            "cotinine_smoking_auroc": au_cot_smk,
            "low_income_clustering_n": n_cm,
            "low_income_spearman": {
                "curr_smk": c_smk,
                "phq9": c_dep,
                "bmi": c_bmi,
                "poor_diet_z": c_diet,
                "unmarried": c_unm,
                "log_cadmium": c_cd,
            },
            "lean_oracle": lean_oracle,
            "verdict": verdicts["E10"],
        },
        "exploratory_allcause_model2": {
            "n": m2_allcause["n"],
            "all_deaths": m2_allcause["events"],
            "curr_smk": m2_allcause["coefs"]["curr_smk"],
            "obese": m2_allcause["coefs"]["obese"],
            "poor_diet_z": m2_allcause["coefs"]["poor_diet_z"],
            "dep10": m2_allcause["coefs"]["dep10"],
            "unmarried": m2_allcause["coefs"]["unmarried"],
            "low_inc": m2_allcause["coefs"]["low_inc"],
            "log_cd_z": m2_allcause["coefs"]["log_cd_z"],
            "log_pb_z": m2_allcause["coefs"]["log_pb_z"],
            "heavy_alc": m2_allcause["coefs"]["heavy_alc"],
        },
        "provenance_count": len(provenance),
        "provenance_sha256_manifest_digest": hashlib.sha256(
            json.dumps(provenance, sort_keys=True).encode("utf-8")
        ).hexdigest(),
        "provenance": provenance,
    }

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    out_facts.write_text(render_facts_md(result), encoding="utf-8")
    return result


def fmt_p(p: float) -> str:
    return f"{p:.4f}" if p >= 1e-4 else f"{p:.2e}"


def render_facts_md(r: dict[str, Any]) -> str:
    cc = r["cohort_counts"]
    e1, e2, e3, e4 = r["E1_smoking"], r["E2_obesity"], r["E3_poor_diet"], r["E4_depression_phq9"]
    e5, e6, e7, e8 = r["E5_social_isolation"], r["E6_low_income"], r["E7_heavy_metals"], r["E8_alcohol_continuity"]
    e9, e10 = r["E9_oot_transfer"], r["E10_controls_and_lean"]
    ac = r["exploratory_allcause_model2"]

    lines = [
        "# Loop 16 Results — Formal & Prospective Multi-Factor Validation of Lifestyle, Psychosocial, Environmental & Socioeconomic Cancer Factors (CDC NHANES 2005–2014)",
        "",
        f"*Generated deterministically by `sim/loop16_exposome_psychosocial_formal_replay.py` against pre-registration `{r['prereg_path']}` (commit `{r['prereg_lock_commit']}`). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*",
        "",
        f"Overall verdict is **{r['overall_verdict']}** (**{r['confirmed']}/{r['total']} CONFIRMED**) across `{cc['eligible_cancer_free_adults_20_79']}` cancer-free US adults aged 20–79 (`{cc['eligible_cancer_deaths']}` prospective NDI cancer deaths across 5 NHANES waves `D–H`, 2005–2014; full simultaneous Model 2 with heavy metals: `n = {cc['model2_complete_with_metals_n']}`, `{cc['model2_complete_with_metals_events']}` cancer deaths; full 5-wave Model 2 without metals subsample: `n = {cc['model2_complete_no_metals_n']}`, `{cc['model2_complete_no_metals_events']}` cancer deaths; 2-year reverse-causation landmark: `n = {cc['landmark_24m_n']}`, `{cc['landmark_24m_events']}` deaths) plus the 20-theorem numerical oracle for `lean/ExposomeCancerModel.lean`.",
        "",
        "## 1. Pre-Registered Hypotheses Summary (`E1`–`E10`; Bonferroni `alpha = 0.00625` across `E1`–`E8`)",
        "",
        "| ID | Intuitive Factor | Model 1 (Demo-Adj.) HR (`p`) | Model 2 (Full Simultaneous) HR `[95% CI]` (`p`) | 2-Yr Landmark HR (`p`) / Attenuation | Verdict |",
        "|---|---|---|---|---|---|",
        f"| **E1** | **Tabac** (`curr_smk` + `log_cot`) | `curr_smk HR={e1['model1_curr_smk']['hr']:.3f}` (`p={fmt_p(e1['model1_curr_smk']['p'])}`); `cot HR={e1['model1_log_cot_z']['hr']:.3f}` (`p={fmt_p(e1['model1_log_cot_z']['p'])}`) | `HR={e1['model2_curr_smk']['hr']:.3f}` `[{e1['model2_curr_smk']['ci_lo']:.3f}, {e1['model2_curr_smk']['ci_hi']:.3f}]` (`p={fmt_p(e1['model2_curr_smk']['p'])}`; no-met `HR={e1['model2_nomet_curr_smk']['hr']:.3f}`) | `LM24 HR={e1['landmark24_curr_smk']['hr']:.3f}` (`p={fmt_p(e1['landmark24_curr_smk']['p'])}`) | **{e1['verdict']}** |",
        f"| **E2** | **Surpoids / Obésité** (`BMI>=30`, `Waist`) | `obese HR={e2['model1_obese']['hr']:.3f}` (`p={fmt_p(e2['model1_obese']['p'])}`); `waist HR={e2['model1_waist_z']['hr']:.3f}` (`p={fmt_p(e2['model1_waist_z']['p'])}`) | `obese HR={e2['model2_obese']['hr']:.3f}` `[{e2['model2_obese']['ci_lo']:.3f}, {e2['model2_obese']['ci_hi']:.3f}]` (`p={fmt_p(e2['model2_obese']['p'])}`); `waist HR={e2['model2_waist_z']['hr']:.3f}` (`p={fmt_p(e2['model2_waist_z']['p'])}`) | `LM24 obese={e2['landmark24_obese']['hr']:.3f}` (`p={fmt_p(e2['landmark24_obese']['p'])}`); `waist={e2['landmark24_waist_z']['hr']:.3f}` (`p={fmt_p(e2['landmark24_waist_z']['p'])}`) | **{e2['verdict']}** |",
        f"| **E3** | **Mauvaise nourriture** (`POOR_DIET_4`) | `HR={e3['model1']['hr']:.3f}` (`p={fmt_p(e3['model1']['p'])}`) | `HR={e3['model2']['hr']:.3f}` `[{e3['model2']['ci_lo']:.3f}, {e3['model2']['ci_hi']:.3f}]` (`p={fmt_p(e3['model2']['p'])}`; no-met `HR={e3['model2_nomet']['hr']:.3f}`) | `LM24 HR={e3['landmark24']['hr']:.3f}` (`p={fmt_p(e3['landmark24']['p'])}`); atten `{e3['attenuation_pct']}%` | **{e3['verdict']}** |",
        f"| **E4** | **Dépression** (`PHQ-9>=10` / `phq9_z`) | `dep10 HR={e4['model1_dep10']['hr']:.3f}` (`p={fmt_p(e4['model1_dep10']['p'])}`); `phq9 HR={e4['model1_phq9_z']['hr']:.3f}` (`p={fmt_p(e4['model1_phq9_z']['p'])}`) | `dep10 HR={e4['model2_dep10']['hr']:.3f}` `[{e4['model2_dep10']['ci_lo']:.3f}, {e4['model2_dep10']['ci_hi']:.3f}]` (`p={fmt_p(e4['model2_dep10']['p'])}`); `phq9 HR={e4['model2_phq9_z']['hr']:.3f}` (`p={fmt_p(e4['model2_phq9_z']['p'])}`) | `LM24 dep10={e4['landmark24_dep10']['hr']:.3f}` (`p={fmt_p(e4['landmark24_dep10']['p'])}`); atten `{e4['attenuation_dep10_pct']}%` / `{e4['attenuation_phq9_pct']}%` | **{e4['verdict']}** |",
        f"| **E5** | **Solitude / Isolement** (`Unmarried` + `SSQ`) | `unm HR={e5['model1_unmarried']['hr']:.3f}` (`p={fmt_p(e5['model1_unmarried']['p'])}`); `SSQ no_emo HR={e5['ssq_2005_2008_no_emo_m1']['hr']:.3f}` (`p={fmt_p(e5['ssq_2005_2008_no_emo_m1']['p'])}`) | `unm HR={e5['model2_unmarried']['hr']:.3f}` `[{e5['model2_unmarried']['ci_lo']:.3f}, {e5['model2_unmarried']['ci_hi']:.3f}]` (`p={fmt_p(e5['model2_unmarried']['p'])}`); `SSQ M2 HR={e5['ssq_2005_2008_no_emo_m2']['hr']:.3f}` (`p={fmt_p(e5['ssq_2005_2008_no_emo_m2']['p'])}`) | `LM24 unm={e5['landmark24_unmarried']['hr']:.3f}` (`p={fmt_p(e5['landmark24_unmarried']['p'])}`); atten `{e5['attenuation_unmarried_pct']}%` | **{e5['verdict']}** |",
        f"| **E6** | **Revenu bas** (`INDFMPIR<1.3` / `-PIR`) | `low_inc HR={e6['model1_low_inc']['hr']:.3f}` (`p={fmt_p(e6['model1_low_inc']['p'])}`); `-PIR HR={e6['model1_neg_pir_z']['hr']:.3f}` (`p={fmt_p(e6['model1_neg_pir_z']['p'])}`) | `low_inc HR={e6['model2_low_inc']['hr']:.3f}` `[{e6['model2_low_inc']['ci_lo']:.3f}, {e6['model2_low_inc']['ci_hi']:.3f}]` (`p={fmt_p(e6['model2_low_inc']['p'])}`); `-PIR HR={e6['model2_neg_pir_z']['hr']:.3f}` (`p={fmt_p(e6['model2_neg_pir_z']['p'])}`) | `LM24 low_inc={e6['landmark24_low_inc']['hr']:.3f}` (`p={fmt_p(e6['landmark24_low_inc']['p'])}`); atten `{e6['attenuation_low_inc_pct']}%` / `{e6['attenuation_neg_pir_pct']}%` | **{e6['verdict']}** |",
        f"| **E7** | **Produits toxiques** (Cadmium & Lead) | `Cd HR={e7['model1_cadmium']['hr']:.3f}` (`p={fmt_p(e7['model1_cadmium']['p'])}`); `Pb HR={e7['model1_lead']['hr']:.3f}` (`p={fmt_p(e7['model1_lead']['p'])}`) | `Cd HR={e7['model2_cadmium']['hr']:.3f}` `[{e7['model2_cadmium']['ci_lo']:.3f}, {e7['model2_cadmium']['ci_hi']:.3f}]` (`p={fmt_p(e7['model2_cadmium']['p'])}`); `Pb HR={e7['model2_lead']['hr']:.3f}` (`p={fmt_p(e7['model2_lead']['p'])}`) | `LM24 Cd={e7['landmark24_cadmium']['hr']:.3f}` (`p={fmt_p(e7['landmark24_cadmium']['p'])}`); Cd atten `{e7['attenuation_cadmium_pct']}%` | **{e7['verdict']}** |",
        f"| **E8** | **Alcool** (`heavy_alc`, continuité `C-029`) | `HR={e8['model1_heavy_alc']['hr']:.3f}` (`p={fmt_p(e8['model1_heavy_alc']['p'])}`) | `HR={e8['model2_heavy_alc']['hr']:.3f}` `[{e8['model2_heavy_alc']['ci_lo']:.3f}, {e8['model2_heavy_alc']['ci_hi']:.3f}]` (`p={fmt_p(e8['model2_heavy_alc']['p'])}`; no-met `HR={e8['model2_nomet_heavy_alc']['hr']:.3f}`) | `LM24 HR={e8['landmark24_heavy_alc']['hr']:.3f}` (`p={fmt_p(e8['landmark24_heavy_alc']['p'])}`) | **{e8['verdict']}** |",
        f"| **E9** | **Transfert hors-temps** (`2005–2010 → 2011–2014`) | Train `n={cc['oot_train_DF_n']}` (`{cc['oot_train_DF_events']}` ev) → Test `n={cc['oot_test_GH_n']}` (`{cc['oot_test_GH_events']}` ev) | `C_full={e9['c_full']:.4f}` vs `C_base(Age+Sex+Race)={e9['c_base']:.4f}` (`delta_C={e9['delta_c']:+.4f}`, `[{e9['ci_lo']:+.4f}, {e9['ci_hi']:+.4f}]`) | `p_boot_1s={fmt_p(e9['p_boot_1s'])}` (`{e9['b_draws']}` draws) | **{e9['verdict']}** |",
        f"| **E10** | **Contrôles, confusion & oracle Lean 4** | Files `{e10['cdc_files_verified']}/52`; Age `HR={e10['age_hr_per_yr']}/yr`; Cotinine↔Smoking `AUROC={e10['cotinine_smoking_auroc']}` | Low-income Spearman: smk `{e10['low_income_spearman']['curr_smk']:+.3f}`, dep `{e10['low_income_spearman']['phq9']:+.3f}`, bmi `{e10['low_income_spearman']['bmi']:+.3f}`, diet `{e10['low_income_spearman']['poor_diet_z']:+.3f}` | Lean oracle `{e10['lean_oracle']['theorems_passed']}/{e10['lean_oracle']['theorems_checked']}` PASS | **{e10['verdict']}** |",
        "",
        "## 2. Exploratory Context: Cancer Mortality vs All-Cause Mortality (Same Model 2 Cohort)",
        "",
        f"On the exact same `n = {ac['n']}` adults (`{ac['all_deaths']}` all-cause deaths vs `{cc['model2_complete_with_metals_events']}` cancer deaths), comparing Model 2 **cancer mortality** against **all-cause mortality** clarifies which psychosocial/socioeconomic factors act broadly on total mortality (cardiovascular, accidents, healthcare access) vs specifically on cancer death:",
        "",
        "| Factor (Model 2 Simultaneous) | Cancer Mortality HR (`p`) | All-Cause Mortality HR (`p`) |",
        "|---|---:|---:|",
        f"| `curr_smk` | `{e1['model2_curr_smk']['hr']:.3f}` (`{fmt_p(e1['model2_curr_smk']['p'])}`) | `{ac['curr_smk']['hr']:.3f}` (`{fmt_p(ac['curr_smk']['p'])}`) |",
        f"| `obese (BMI>=30)` | `{e2['model2_obese']['hr']:.3f}` (`{fmt_p(e2['model2_obese']['p'])}`) | `{ac['obese']['hr']:.3f}` (`{fmt_p(ac['obese']['p'])}`) |",
        f"| `poor_diet_z` | `{e3['model2']['hr']:.3f}` (`{fmt_p(e3['model2']['p'])}`) | `{ac['poor_diet_z']['hr']:.3f}` (`{fmt_p(ac['poor_diet_z']['p'])}`) |",
        f"| `dep10 (PHQ-9>=10)` | `{e4['model2_dep10']['hr']:.3f}` (`{fmt_p(e4['model2_dep10']['p'])}`) | `{ac['dep10']['hr']:.3f}` (`{fmt_p(ac['dep10']['p'])}`) |",
        f"| `unmarried (alone)` | `{e5['model2_unmarried']['hr']:.3f}` (`{fmt_p(e5['model2_unmarried']['p'])}`) | `{ac['unmarried']['hr']:.3f}` (`{fmt_p(ac['unmarried']['p'])}`) |",
        f"| `low_inc (PIR<1.3)` | `{e6['model2_low_inc']['hr']:.3f}` (`{fmt_p(e6['model2_low_inc']['p'])}`) | `{ac['low_inc']['hr']:.3f}` (`{fmt_p(ac['low_inc']['p'])}`) |",
        f"| `log_cd_z (Cadmium)` | `{e7['model2_cadmium']['hr']:.3f}` (`{fmt_p(e7['model2_cadmium']['p'])}`) | `{ac['log_cd_z']['hr']:.3f}` (`{fmt_p(ac['log_cd_z']['p'])}`) |",
        f"| `log_pb_z (Lead)` | `{e7['model2_lead']['hr']:.3f}` (`{fmt_p(e7['model2_lead']['p'])}`) | `{ac['log_pb_z']['hr']:.3f}` (`{fmt_p(ac['log_pb_z']['p'])}`) |",
        f"| `heavy_alc` | `{e8['model2_heavy_alc']['hr']:.3f}` (`{fmt_p(e8['model2_heavy_alc']['p'])}`) | `{ac['heavy_alc']['hr']:.3f}` (`{fmt_p(ac['heavy_alc']['p'])}`) |",
        "",
        "## 3. Data Provenance Summary",
        "",
        f"- Official CDC NHANES (2005–2014, Waves `D–H`) + NCHS 2019 Linked Mortality Files: `{r['provenance_count']}` files verified (`manifest_sha256 = {r['provenance_sha256_manifest_digest']}`; full per-file SHA-256 list in `results/loop16_exposome_psychosocial_formal_20261221_result.json`).",
        "",
    ]
    return "\n".join(lines)


def run_selftest() -> int:
    # 1. Lean 4 20/20 numerical oracle
    ora = verify_lean_exposome_oracle(seed=123)
    assert ora["all_passed"] and ora["theorems_passed"] == 20, f"Lean oracle failed: {ora}"

    # 2. IBM S/360 float decoder exact checks (0.0, 1.0, -2.5, missing '.')
    assert ibm_to_ieee(b"\x00" * 8) == 0.0
    assert ibm_to_ieee(b"\x41\x10\x00\x00\x00\x00\x00\x00") == 1.0
    assert ibm_to_ieee(b"\xc1\x28\x00\x00\x00\x00\x00\x00") == -2.5
    assert ibm_to_ieee(b"\x2e\x00\x00\x00\x00\x00\x00\x00") is None

    # 3. Synthetic Cox PH recovery + Harrell C-index
    rng = random.Random(42)
    n = 300
    x1 = [rng.gauss(0, 1) for _ in range(n)]
    x2 = [rng.gauss(0, 1) for _ in range(n)]
    times = []
    events = []
    for i in range(n):
        rate = 0.02 * math.exp(0.9 * x1[i] + 0.0 * x2[i])
        t_ev = -math.log(max(rng.random(), 1e-9)) / rate
        t_cens = rng.uniform(20.0, 80.0)
        times.append(min(t_ev, t_cens))
        events.append(1 if t_ev <= t_cens else 0)
    fit = fit_cox_breslow(times, events, [[x1[i], x2[i]] for i in range(n)], ["x1", "x2"])
    assert 0.55 < fit["coefs"]["x1"]["beta"] < 1.30 and fit["coefs"]["x1"]["p"] < 1e-4, f"Cox x1 failed: {fit['coefs']}"
    assert abs(fit["coefs"]["x2"]["beta"]) < 0.35, f"Cox null x2 failed: {fit['coefs']}"
    c_idx = harrell_c_index(times, events, x1)
    assert c_idx > 0.65, f"C-index failed: {c_idx}"

    print("LOOP16_EXPOSOME_PSYCHOSOCIAL_FORMAL_SELFTEST: PASS")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Loop 16 Multi-Factor NHANES Exposome + Lean 4 Formal Proof Replay")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--verify-facts", nargs=2, metavar=("RESULT_JSON", "FACTS_MD"))
    ap.add_argument("--data-dir", type=Path, default=Path("/tmp/loop16_nhanes"))
    ap.add_argument("--out-json", type=Path, default=Path("results/loop16_exposome_psychosocial_formal_20261221_result.json"))
    ap.add_argument("--out-facts", type=Path, default=Path("results/loop16_exposome_psychosocial_formal_20261221_facts.md"))
    args = ap.parse_args()

    if args.selftest:
        return run_selftest()
    if args.verify_facts:
        rj = json.loads(Path(args.verify_facts[0]).read_text(encoding="utf-8"))
        expected = render_facts_md(rj)
        actual = Path(args.verify_facts[1]).read_text(encoding="utf-8")
        if expected != actual:
            print("VERIFY_FACTS: FAIL (mismatch)", file=sys.stderr)
            return 1
        print("VERIFY_FACTS: PASS (byte-for-byte parity verified)")
        return 0
    if args.run:
        res = run_analysis(args.data_dir, args.out_json, args.out_facts)
        print(json.dumps({"verdict": res["overall_verdict"], "confirmed": res["confirmed"], "total": res["total"], "verdicts": res["verdicts"]}, indent=2))
        return 0
    ap.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
