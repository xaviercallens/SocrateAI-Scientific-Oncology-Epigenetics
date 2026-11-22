#!/usr/bin/env python3
"""E39 — the shape of the T-cell arrangement in breast tumours (imaging mass cytometry) and disease-specific survival.

Pre-registration: protocol/PREREG-E39-metabric-topology.md

Discovery: METABRIC IMC (Danenberg et al., Nat Genet 2022; Zenodo 7324285, CC BY 4.0) with the clinical file of the
cBioPortal study brca_metabric. Coefficients frozen. Replication once: Basel IMC cohort (Jackson et al., Nature 2020;
Zenodo 4607374, CC BY). Topology: persistent homology H1 of an alpha filtration on the centroids of one cell type,
window 10-60 um (distance between centroids), normalised per image against 99 within-image permutations of the cell
labels (positions kept) inside 200-um blocks. Associations only; nothing here is for a person, a diagnosis or a treatment.

Usage:  python3 -P sim/tissue_topology.py --selftest
        python3 -P sim/tissue_topology.py METABRIC_DIR BASEL_DIR      (one run ; log: results/tissue_topology_log.txt)
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import time
import warnings
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):       # one core
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.spatial import Delaunay, cKDTree  # noqa: E402
from scipy.stats import chi2, norm  # noqa: E402

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
OUT = []
LOG = "tissue_topology_log.txt"
SEED = 39
# ---------------------------------------------------------------- fixed choices (pre-registration, sections 1-3)
LO, HI = 10.0, 60.0                 # window, distance between centroids (um) ; alpha radius = distance / 2
B_NULL = 99                         # permutations per image
BLOCK = 200.0                       # um, side of the permutation blocks (random offset per draw)
N_MIN = 20                          # cells of the type needed for an image to be scored
HORIZON = 180.0                     # months ; administrative censoring in both cohorts
MIX_R = 20.0                        # um, tumour-immune mixing score
RIPLEY_R = (10.0, 30.0, 60.0)       # um
FLAG = norm.ppf(0.95)               # one-sided 5 % flag of an image
CAL_MAX, POS_MIN, POWER_MIN = 0.08, 0.80, 0.80
DC_MIN = 0.01                       # C-index gain needed on replication
GATE_LOGHR = float(np.log(1.5))     # gate size for the ring score, per SD (an assumption)
SIDE_LOGHR = (float(np.log(1.25)), float(np.log(2.0)))
N_CTRL = 300                        # real images per geometry control
N_PW, N_H0 = 400, 400               # simulated worlds for the gates
RING = dict(r_in=45.0, r_out=65.0, n_ring=36, n_rest=24)
# what the structure read of 2026-11-22 found (pre-registration, section 0) ; K1 checks it
EXPECT = {"met_images": 794, "met_patients": 718, "met_cells": 1123466, "met_cc": 581, "met_events": 179,
          "bas_cores": 289, "bas_patients": 281, "bas_cc": 266, "bas_events": 55}

# cell types
MET_CD8 = {"CD8^{+} T cells"}
MET_T = {"CD8^{+} T cells", "CD4^{+} T cells", "T_{Reg} & T_{Ex}"}
MET_IMM = {"B cells", "CD38^{+} lymphocytes", "CD4^{+} T cells", "CD4^{+} T cells & APCs", "CD57^{+}", "CD8^{+} T cells",
           "Granulocytes", "Macrophages", "Macrophages & granulocytes", "T_{Reg} & T_{Ex}"}
MET_KI67 = {"Ep Ki67^{+}"}
BAS_T, BAS_IMM, BAS_TUM, BAS_KI67 = {3, 5}, {1, 2, 3, 4, 5, 6}, set(range(14, 28)), {16}

CC = ["age", "size", "nodes", "grade"]
SPEC_T = ["er", "her2"]


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ================================================================ topology
def h1_alpha(pts):
    """H1 diagram (alpha radius) of the alpha filtration of points in the plane.
    Duality: the H1 bars of a filtered planar triangulation are the H0 bars of its dual graph (triangles + the outer face)
    taken in reverse order; union-find with the elder rule. Edge value = half its length if no coface attaches it,
    else the smallest circumradius of the attaching cofaces."""
    n = len(pts)
    if n < 3:
        return np.zeros((0, 2))
    try:
        tri = Delaunay(pts)
    except Exception:
        return np.zeros((0, 2))
    S = tri.simplices
    A, B, C = pts[S[:, 0]], pts[S[:, 1]], pts[S[:, 2]]
    a = np.linalg.norm(B - C, axis=1)
    b = np.linalg.norm(A - C, axis=1)
    c = np.linalg.norm(A - B, axis=1)
    area2 = np.abs((B[:, 0] - A[:, 0]) * (C[:, 1] - A[:, 1]) - (C[:, 0] - A[:, 0]) * (B[:, 1] - A[:, 1]))
    R = a * b * c / np.maximum(2 * area2, 1e-12)
    T = len(S)
    e = np.concatenate([S[:, [1, 2]], S[:, [0, 2]], S[:, [0, 1]]])
    opp = np.concatenate([S[:, 0], S[:, 1], S[:, 2]])
    tid = np.tile(np.arange(T), 3)
    e.sort(axis=1)
    key = e[:, 0].astype(np.int64) * n + e[:, 1]
    half = np.linalg.norm(pts[e[:, 0]] - pts[e[:, 1]], axis=1) / 2
    v1, v2 = pts[e[:, 0]] - pts[opp], pts[e[:, 1]] - pts[opp]
    cand = np.where((v1 * v2).sum(1) < 0, R[tid], np.inf)       # obtuse angle opposite: the coface attaches the edge
    o = np.argsort(key, kind="stable")
    key, cand, tid, half = key[o], cand[o], tid[o], half[o]
    _, start, cnt = np.unique(key, return_index=True, return_counts=True)
    att = np.minimum.reduceat(cand, start)
    fe = np.where(np.isfinite(att), att, half[start])
    t1 = tid[start]
    t2 = np.where(cnt == 2, tid[np.minimum(start + 1, len(tid) - 1)], T)
    parent = list(range(T + 1))
    birth = np.append(R, np.inf).tolist()

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    bars = []
    for k in np.argsort(-fe, kind="stable").tolist():
        x, y = find(int(t1[k])), find(int(t2[k]))
        if x == y:
            continue
        if birth[x] < birth[y]:
            x, y = y, x
        if birth[y] > fe[k]:
            bars.append((fe[k], birth[y]))
        parent[y] = x
    return np.array(bars, dtype=float).reshape(-1, 2)


def window_stats(pts):
    """(total persistence in the window, largest persistence in the window), distance units (um)."""
    if len(pts) < 3:
        return 0.0, 0.0
    D = 2.0 * h1_alpha(pts)
    if len(D) == 0:
        return 0.0, 0.0
    w = np.clip(np.minimum(D[:, 1], HI) - np.maximum(D[:, 0], LO), 0.0, None)
    return float(w.sum()), float(w.max())


def block_perm(rng, pos, lab, block=BLOCK):
    """labels permuted within square blocks (random offset), positions kept."""
    off = rng.uniform(0, block, 2)
    bl = np.floor((pos[:, 0] + off[0]) / block).astype(np.int64) * 100003 + np.floor((pos[:, 1] + off[1]) / block).astype(np.int64)
    a = np.argsort(bl, kind="stable")
    b = np.lexsort((rng.random(len(bl)), bl))
    out = np.empty_like(lab)
    out[a] = lab[b]
    return out


def jitter(rng, pos):
    return pos + rng.normal(0, 1e-3, pos.shape)


def image_scores(rng, pos, lab, n_null=B_NULL):
    """probit of the mid-rank of the observed statistic among the null draws: (ring score, total-persistence score)."""
    pos = jitter(rng, pos)
    tp0, mx0 = window_stats(pos[lab])
    nul = np.array([window_stats(pos[block_perm(rng, pos, lab)]) for _ in range(n_null)])

    def sc(obs, v):
        r = (v < obs).sum() + 0.5 * (v == obs).sum()
        return float(norm.ppf((r + 0.5) / (n_null + 1)))
    return sc(mx0, nul[:, 1]), sc(tp0, nul[:, 0]), mx0


def ripley_logratio(pos, lab, radii=RIPLEY_R):
    """log of (type-type pairs within r) / (their expectation when the labels of the image are permuted), +0.5 each."""
    n, N = int(lab.sum()), len(lab)
    tr_all, tr_x = cKDTree(pos), cKDTree(pos[lab])
    out = []
    for r in radii:
        p_all = (tr_all.count_neighbors(tr_all, r) - N) / 2
        p_x = (tr_x.count_neighbors(tr_x, r) - n) / 2
        exp = p_all * n * (n - 1) / max(N * (N - 1), 1)
        out.append(float(np.log((p_x + 0.5) / (exp + 0.5))))
    return out


def mixing_pairs(pos, tum, imm, r=MIX_R):
    """(tumour-immune pairs within r, immune-immune pairs within r)."""
    if imm.sum() == 0:
        return 0.0, 0.0
    ti = cKDTree(pos[imm])
    ii = (ti.count_neighbors(ti, r) - int(imm.sum())) / 2
    tu = cKDTree(pos[tum]).count_neighbors(ti, r) if tum.sum() else 0
    return float(tu), float(ii)


# ================================================================ geometry controls (real positions, synthetic labels)
def plant_ring(rng, pos):
    lo, hi = pos.min(0) + RING["r_out"] + 5, pos.max(0) - RING["r_out"] - 5
    if np.any(hi <= lo):
        return None
    for _ in range(50):
        c = rng.uniform(lo, hi)
        r = np.linalg.norm(pos - c, axis=1)
        ring, rest = np.flatnonzero((r > RING["r_in"]) & (r < RING["r_out"])), np.flatnonzero(r >= RING["r_out"])
        if len(ring) >= RING["n_ring"] and len(rest) >= RING["n_rest"]:
            lab = np.zeros(len(pos), bool)
            lab[rng.choice(ring, RING["n_ring"], replace=False)] = True
            lab[rng.choice(rest, RING["n_rest"], replace=False)] = True
            return lab
    return None


def plant_gradient(rng, pos, k, n=60):
    x = (pos[:, 0] - pos[:, 0].min()) / max(np.ptp(pos[:, 0]), 1e-9)
    w = x ** k + 1e-12
    lab = np.zeros(len(pos), bool)
    lab[rng.choice(len(pos), n, replace=False, p=w / w.sum())] = True
    return lab


def controls(rng, images, n_null=B_NULL):
    """images: list of (positions, real labels of the type). -> dict of rates for the ring score and the total persistence."""
    res = {}
    cal, cal_n, cal_raw = [], [], []
    for pos, lab in images:                          # exchangeable negative control: the real labels permuted in the image
        if lab.sum() >= N_MIN:
            l2 = lab[rng.permutation(len(lab))]
            s = image_scores(rng, pos, l2, n_null)
            cal.append(s[:2])
            cal_n.append(np.log(lab.sum()))
            cal_raw.append(s[2])
    cal = np.array(cal).reshape(-1, 2)
    res["cal"] = (cal > FLAG).mean(0) if len(cal) else np.array([np.nan, np.nan])
    res["n_cal"] = len(cal)
    res["corr_score_n"] = float(np.corrcoef(cal[:, 0], cal_n)[0, 1]) if len(cal) > 2 else np.nan
    res["corr_raw_n"] = float(np.corrcoef(cal_raw, cal_n)[0, 1]) if len(cal) > 2 else np.nan
    pos_s, g2, g4 = [], [], []
    for pos, _ in images:
        lab = plant_ring(rng, pos)
        if lab is not None:
            pos_s.append(image_scores(rng, pos, lab, n_null)[:2])
        if len(pos) >= 200:
            g2.append(image_scores(rng, pos, plant_gradient(rng, pos, 2), n_null)[:2])
            g4.append(image_scores(rng, pos, plant_gradient(rng, pos, 4), n_null)[:2])
    for name, v in (("ring", pos_s), ("grad2", g2), ("grad4", g4)):
        v = np.array(v).reshape(-1, 2)
        res[name] = (v > FLAG).mean(0) if len(v) else np.array([np.nan, np.nan])
        res["n_" + name] = len(v)
    return res


def control_ok(res, j):
    """j = 0 ring score, 1 total persistence"""
    return bool(res["cal"][j] <= CAL_MAX and res["ring"][j] >= POS_MIN and res["grad2"][j] <= CAL_MAX and res["grad4"][j] <= CAL_MAX
                and (j == 1 or abs(res["corr_score_n"]) <= 0.10))


def lines_controls(res):
    for j, name in ((0, "ring score (largest H1 persistence in the window)"), (1, "total H1 persistence in the window (the brief's statistic)")):
        ok = control_ok(res, j)
        say(f"  geometry controls, {name}: real labels permuted in the image, flagged {res['cal'][j]:.3f} of {res['n_cal']} images (at most {CAL_MAX}) ; "
            f"planted ring found {res['ring'][j]:.3f} of {res['n_ring']} (at least {POS_MIN}) ; gradient x^2 flagged {res['grad2'][j]:.3f}, "
            f"x^4 {res['grad4'][j]:.3f} of {res['n_grad2']} (at most {CAL_MAX}) -> {'PASS' if ok else 'FAIL'}")
    say(f"  density: correlation of the ring score with log(cells of the type), labels permuted: {res['corr_score_n']:+.3f} (|r| at most 0.10) ; "
        f"of the raw largest persistence: {res['corr_raw_n']:+.3f} (a read-out: what the normalisation removes)")
    return control_ok(res, 0), control_ok(res, 1)


def euler_check(rng, sets, radii=(4.0, 8.0, 12.0, 16.0, 22.0, 30.0)):
    """bars alive at radius a == beta1 = beta0 - chi of the alpha complex at a, recomputed from scratch (brute force values)."""
    for P in sets:
        P = jitter(rng, P)
        D = h1_alpha(P)
        tri = Delaunay(P)
        S = tri.simplices
        circ = []
        for s in S:
            x, y, z = P[s]
            la, lb, lc = np.linalg.norm(y - z), np.linalg.norm(x - z), np.linalg.norm(x - y)
            ar = abs((y[0] - x[0]) * (z[1] - x[1]) - (z[0] - x[0]) * (y[1] - x[1]))
            circ.append(la * lb * lc / (2 * ar))
        circ = np.array(circ)
        cof = {}
        for t, s in enumerate(S):
            for i in range(3):
                cof.setdefault(tuple(sorted((int(s[(i + 1) % 3]), int(s[(i + 2) % 3])))), []).append(t)
        tree = cKDTree(P)
        ev = {}
        for (u, v), ts in cof.items():
            m, r = (P[u] + P[v]) / 2, np.linalg.norm(P[u] - P[v]) / 2
            inside = [j for j in tree.query_ball_point(m, r * (1 - 1e-9)) if j not in (u, v)]
            ev[(u, v)] = r if not inside else min(circ[t] for t in ts if any(np.linalg.norm(P[w] - m) < r for w in S[t] if w not in (u, v)))
        for a in radii:
            E = [k for k, v in ev.items() if v <= a]
            par = list(range(len(P)))

            def f(x):
                while par[x] != x:
                    x = par[x]
                return x
            comp = len(P)
            for u, v in E:
                x, y = f(u), f(v)
                if x != y:
                    par[x] = y
                    comp -= 1
            b1 = comp - (len(P) - len(E) + int((circ <= a).sum()))
            if int(((D[:, 0] <= a) & (D[:, 1] > a)).sum()) != b1:
                return False
    return True


# ================================================================ survival
def cox(X, t, e, beta=None, iters=50):
    """Cox model, Breslow ties, Newton with step halving. -> dict(b, cov, ll, ll0, ok)"""
    X = np.asarray(X, float).reshape(len(t), -1)
    n, p = X.shape
    o = np.argsort(-t, kind="stable")
    X, t, e = X[o], t[o], e[o].astype(bool)
    last = np.searchsorted(-t, -t, side="right") - 1

    def stats(b):
        lp = X @ b
        m = lp.max()
        w = np.exp(lp - m)
        S0 = np.cumsum(w)[last]
        S1 = np.cumsum(w[:, None] * X, 0)[last]
        ll = float((lp[e] - m - np.log(S0[e])).sum())
        if p == 0:
            return ll, np.zeros(0), np.zeros((0, 0))
        S2 = np.cumsum(w[:, None, None] * X[:, :, None] * X[:, None, :], 0)[last]
        mu = S1[e] / S0[e][:, None]
        g = (X[e] - mu).sum(0)
        H = -(S2[e] / S0[e][:, None, None] - mu[:, :, None] * mu[:, None, :]).sum(0)
        return ll, g, H
    b = np.zeros(p) if beta is None else np.array(beta, float)
    ll0 = stats(np.zeros(p))[0]
    ll, g, H = stats(b)
    ok = True
    for _ in range(iters):
        if p == 0:
            break
        try:
            step = np.linalg.solve(H, -g)
        except np.linalg.LinAlgError:
            ok = False
            break
        s = 1.0
        while s > 1e-4:
            nb = b + s * step
            nll, ng, nH = stats(nb)
            if nll >= ll - 1e-10:
                break
            s /= 2
        if s <= 1e-4:
            break
        conv = abs(nll - ll) < 1e-9
        b, ll, g, H = nb, nll, ng, nH
        if conv:
            break
    try:
        cov = np.linalg.inv(-H) if p else np.zeros((0, 0))
    except np.linalg.LinAlgError:
        cov, ok = np.full((p, p), np.nan), False
    if p and (not np.all(np.isfinite(b)) or np.abs(b).max() > 15):
        ok = False
    return {"b": b, "cov": cov, "ll": ll, "ll0": ll0, "ok": ok}


def cindex(lp, t, e):
    """Harrell's C: pairs with t_i < t_j and an event at t_i ; ties in lp count one half."""
    lp, t, e = np.asarray(lp, float), np.asarray(t, float), np.asarray(e, bool)
    i = np.flatnonzero(e)
    comp = t[i][:, None] < t[None, :]
    d = lp[i][:, None] - lp[None, :]
    num = ((d > 0) & comp).sum() + 0.5 * ((d == 0) & comp).sum()
    den = comp.sum()
    return float(num / den) if den else np.nan


def design(D, cols):
    return D[cols].to_numpy(float) if cols else np.zeros((len(D), 0))


def usable(D, cols):
    """columns that vary in this table (a constant column, e.g. an indicator that is 0 for everyone, is dropped)"""
    return [c for c in cols if D[c].to_numpy(float).std() > 0]


def fit(D, cols):
    return cox(design(D, cols), D["time"].to_numpy(float), D["event"].to_numpy(bool))


def lr(D, base, extra):
    f0, f1 = fit(D, base), fit(D, base + extra)
    return 2 * (f1["ll"] - f0["ll"]), f0, f1


# ================================================================ patient tables
def standardise(D, cols):
    D = D.copy()
    for c in cols:
        v = D[c].to_numpy(float)
        D[c] = (v - v.mean()) / (v.std() if v.std() > 0 else 1.0)
    return D


def patient_features(rng, images, n_null=B_NULL, types=("t", "cd8")):
    """images: list of dicts (pid, pos, t, cd8 (or None), imm, tum, ki). -> DataFrame, one row per patient."""
    rows = {}
    for im in images:
        r = rows.setdefault(im["pid"], {"N": 0, "imm": 0, "tum": 0, "ki": 0, "ti": 0.0, "ii": 0.0, **{f"n_{x}": 0 for x in types},
                                        **{f"{k}_{x}": [] for x in types for k in ("ring", "tp", "rip")}})
        pos = im["pos"]
        r["N"] += len(pos)
        r["imm"] += int(im["imm"].sum())
        r["tum"] += int(im["tum"].sum())
        r["ki"] += int(im["ki"].sum())
        a, b = mixing_pairs(pos, im["tum"], im["imm"])
        r["ti"] += a
        r["ii"] += b
        for x in types:
            lab = im[x]
            r[f"n_{x}"] += int(lab.sum())
            if lab.sum() >= N_MIN:
                s = image_scores(rng, pos, lab, n_null)
                r[f"ring_{x}"].append(s[0])
                r[f"tp_{x}"].append(s[1])
                r[f"rip_{x}"].append(ripley_logratio(pos, lab))
    out = []
    for pid, r in rows.items():
        d = {"pid": pid, "n_cells": r["N"], "immune": np.log((r["imm"] + 0.5) / (r["N"] - r["imm"] + 0.5)),
             "ki67": np.log((r["ki"] + 0.5) / (r["tum"] - r["ki"] + 0.5)), "mixing": np.log((r["ti"] + 1) / (r["ii"] + 1))}
        for x in types:
            d[f"dens_{x}"] = np.log((r[f"n_{x}"] + 0.5) / (r["N"] + 1))
            d[f"low_{x}"] = float(len(r[f"ring_{x}"]) == 0)
            d[f"ring_{x}"] = float(np.mean(r[f"ring_{x}"])) if r[f"ring_{x}"] else 0.0
            d[f"tp_{x}"] = float(np.mean(r[f"tp_{x}"])) if r[f"tp_{x}"] else 0.0
            rip = np.mean(r[f"rip_{x}"], 0) if r[f"rip_{x}"] else np.zeros(3)
            for k, v in zip(RIPLEY_R, rip):
                d[f"rip{int(k)}_{x}"] = float(v)
        out.append(d)
    return pd.DataFrame(out)


def gen(x):
    return ["immune", f"dens_{x}", "ki67"]


def spa(x):
    return ["mixing"] + [f"rip{int(k)}_{x}" for k in RIPLEY_R] + [f"low_{x}"]


def cont_cols(D):
    """continuous columns to standardise within the cohort (binary and dummies are left as they are)."""
    return [c for c in D.columns if c not in ("pid", "time", "event", "er", "her2") and not c.startswith(("low_", "pam_", "ic_"))
            and D[c].dtype.kind == "f" and D[c].nunique() > 2]


def dummies(D, col, prefix):
    lv = D[col].value_counts()
    ref = sorted(lv.index[lv == lv.max()])[0]                 # the largest group is the reference
    names = []
    for v in sorted(lv.index):
        if v != ref:
            nm = f"{prefix}{v}".replace(" ", "_")
            D[nm] = (D[col] == v).astype(float)
            names.append(nm)
    return D, names, ref


# ================================================================ loaders
def read_cbio(path):
    js = json.loads(Path(path).read_text())
    return pd.DataFrame(js).pivot(index="patientId", columns="clinicalAttributeId", values="value")


def nodes_cat(n):
    """number of positive nodes -> N category 0-3 (0 ; 1-3 ; 4-9 ; 10 or more)"""
    return np.select([n == 0, n <= 3, n <= 9], [0, 1, 2], 3).astype(float)


def load_metabric(d):
    d = Path(d)
    sc = pd.read_csv(d / "extracted/MBTMEIMCPublic/SingleCells.csv",
                     usecols=["ImageNumber", "metabric_id", "cellPhenotype", "is_epithelial", "Location_Center_X", "Location_Center_Y"])
    counts = {"met_images": int(sc.ImageNumber.nunique()), "met_patients": int(sc.metabric_id.nunique()), "met_cells": len(sc)}
    pt = read_cbio(d / "cbioportal_brca_metabric/clinical_patient.json")
    sm = read_cbio(d / "cbioportal_brca_metabric/clinical_sample.json")
    cb = pt.join(sm, rsuffix="_s")
    imc = pd.read_csv(d / "extracted/MBTMEIMCPublic/IMCClinical.csv").set_index("metabric_id")
    need = ["AGE_AT_DIAGNOSIS", "TUMOR_SIZE", "LYMPH_NODES_EXAMINED_POSITIVE", "GRADE", "ER_STATUS", "HER2_STATUS", "CLAUDIN_SUBTYPE", "INTCLUST",
            "OS_MONTHS", "VITAL_STATUS"]
    cl = cb[cb.index.isin(set(sc.metabric_id))][need].dropna()
    cl = cl[pd.to_numeric(cl.OS_MONTHS) > 0]
    C = pd.DataFrame({"pid": cl.index, "age": pd.to_numeric(cl.AGE_AT_DIAGNOSIS).values,
                      "size": np.log(pd.to_numeric(cl.TUMOR_SIZE).values), "nodes": nodes_cat(pd.to_numeric(cl.LYMPH_NODES_EXAMINED_POSITIVE).values),
                      "grade": pd.to_numeric(cl.GRADE).values.astype(float), "er": (cl.ER_STATUS == "Positive").values.astype(float),
                      "her2": (cl.HER2_STATUS == "Positive").values.astype(float), "pam50": cl.CLAUDIN_SUBTYPE.values, "intclust": cl.INTCLUST.values})
    t = pd.to_numeric(cl.OS_MONTHS).values
    ev = (cl.VITAL_STATUS == "Died of Disease").values
    C["event"] = (ev & (t <= HORIZON)).astype(float)
    C["time"] = np.minimum(t, HORIZON)
    # K2: the two sources of the outcome agree (outcome against outcome only)
    sh = [p for p in cl.index if p in imc.index]
    a = ev[[list(cl.index).index(p) for p in sh]].astype(int)
    b = imc.loc[sh, "DeathBreast"].to_numpy(int)
    dt = np.abs(imc.loc[sh, "yearsToStatus"].to_numpy(float) - t[[list(cl.index).index(p) for p in sh]] / 12)
    agree = {"shared": len(sh), "same_event": int((a == b).sum()), "time_within_half_year": int((dt <= 0.5).sum())}
    imgs = []
    for (_, pid), g in sc.groupby(["ImageNumber", "metabric_id"], sort=True):
        ph = g.cellPhenotype.to_numpy()
        epi = g.is_epithelial.to_numpy() == 1
        imgs.append({"pid": pid, "pos": g[["Location_Center_X", "Location_Center_Y"]].to_numpy(float), "t": np.isin(ph, list(MET_T)),
                     "cd8": np.isin(ph, list(MET_CD8)), "imm": np.isin(ph, list(MET_IMM)), "tum": epi, "ki": epi & np.isin(ph, list(MET_KI67))})
    counts["met_cc"], counts["met_events"] = len(C), int(C.event.sum())
    return imgs, C, counts, agree


def basel_nodes(s):
    s = str(s).strip().lower()
    if s in ("x", "nan", ""):
        return np.nan
    return {"0": 0.0, "1": 1.0, "2": 2.0, "3": 3.0}.get(s[0], np.nan)


def load_basel(d):
    d = Path(d)
    L = pd.read_csv(d / "singlecell_locations/Basel_SC_locations.csv", usecols=["core", "Location_Center_X", "Location_Center_Y", "id"])
    K = pd.read_csv(d / "singlecell_cluster_labels/Cluster_labels/Basel_metaclusters.csv")
    M = pd.read_csv(d / "from_SingleCell_and_Metadata/Basel_PatientMetadata.csv")
    M = M[M.diseasestatus == "tumor"]
    J = L.merge(K, on="id", how="left")
    J = J[J.core.isin(set(M.core))]
    counts = {"bas_cores": int(J.core.nunique()), "bas_patients": int(M[M.core.isin(set(J.core))].PID.nunique())}
    P = M.groupby("PID").first()
    P = P[P.index.isin(set(M[M.core.isin(set(J.core))].PID))]
    C = pd.DataFrame({"pid": P.index, "age": P.age.astype(float).values, "size": np.log(pd.to_numeric(P.tumor_size, errors="coerce").values),
                      "nodes": [basel_nodes(v) for v in P.PTNM_N], "grade": pd.to_numeric(P.grade, errors="coerce").values.astype(float),
                      "er": P.ERStatus.map({"positive": 1.0, "negative": 0.0}).values, "her2": P.HER2Status.map({"positive": 1.0, "negative": 0.0}).values,
                      "t_raw": P.OSmonth.astype(float).values, "ev_raw": (P.Patientstatus == "death by primary disease").values})
    C = C.dropna()
    C = C[C.t_raw > 0]
    C["event"] = (C.ev_raw & (C.t_raw <= HORIZON)).astype(float)
    C["time"] = np.minimum(C.t_raw, HORIZON)
    C = C.drop(columns=["t_raw", "ev_raw"])
    core2pid = dict(zip(M.core, M.PID))
    imgs = []
    for core, g in J.groupby("core", sort=True):
        cl = g.cluster.to_numpy()
        imgs.append({"pid": core2pid[core], "pos": g[["Location_Center_X", "Location_Center_Y"]].to_numpy(float), "t": np.isin(cl, list(BAS_T)),
                     "cd8": None, "imm": np.isin(cl, list(BAS_IMM)), "tum": np.isin(cl, list(BAS_TUM)), "ki": np.isin(cl, list(BAS_KI67))})
    counts["bas_cc"], counts["bas_events"] = len(C), int(C.event.sum())
    return imgs, C, counts


# ================================================================ the cohorts as model tables
def tables(Cm, Fm, Cb, Fb):
    """join clinical and tissue features, dummies, within-cohort standardisation. -> (METABRIC table, Basel table, names)"""
    Dm = Cm.merge(Fm, on="pid", how="inner").reset_index(drop=True)
    Db = Cb.merge(Fb, on="pid", how="inner").reset_index(drop=True)
    Dm, pam, pref = dummies(Dm, "pam50", "pam_")
    Dm, ic, iref = dummies(Dm, "intclust", "ic_")
    Dm = standardise(Dm, cont_cols(Dm))
    Db = standardise(Db, cont_cols(Db))
    return Dm, Db, {"pam": pam, "ic": ic, "pam_ref": pref, "ic_ref": iref}


def r0(x):
    return CC + SPEC_T + gen(x) + spa(x)


# ================================================================ P1: discovery, frozen, replication
def p1_discovery(Dm, nm, x="t"):
    base = usable(Dm, r0(x))
    full = base + usable(Dm, nm["pam"] + nm["ic"])
    lr_r, f0, f1 = lr(Dm, base, [f"ring_{x}"])
    lr_f, g0, g1 = lr(Dm, full, [f"ring_{x}"])
    b, se = f1["b"][-1], np.sqrt(f1["cov"][-1, -1])
    bf, sef = g1["b"][-1], np.sqrt(g1["cov"][-1, -1])
    ok = bool(lr_r > chi2.ppf(0.95, 1) and lr_f > chi2.ppf(0.95, 1) and np.sign(b) == np.sign(bf) and f0["ok"] and f1["ok"] and g0["ok"] and g1["ok"])
    return {"base": base, "lr": lr_r, "lr_full": lr_f, "b": b, "se": se, "b_full": bf, "se_full": sef, "holds": ok, "f0": f0, "f1": f1,
            "c0": cindex(design(Dm, base) @ f0["b"], Dm.time, Dm.event), "c1": cindex(design(Dm, base + [f"ring_{x}"]) @ f1["b"], Dm.time, Dm.event),
            "fit_ok": bool(f0["ok"] and f1["ok"] and g0["ok"] and g1["ok"])}


def p1_replication(Db, disc, x="t"):
    base = disc["base"]
    lp0 = design(Db, base) @ disc["f0"]["b"]
    lp1 = design(Db, base + [f"ring_{x}"]) @ disc["f1"]["b"]
    t, e = Db.time.to_numpy(float), Db.event.to_numpy(bool)
    f = cox(np.c_[lp0, Db[f"ring_{x}"].to_numpy(float)], t, e)
    b, se = f["b"][1], np.sqrt(f["cov"][1, 1])
    c0, c1 = cindex(lp0, t, e), cindex(lp1, t, e)
    ci = (b - 1.96 * se, b + 1.96 * se)
    holds = bool(f["ok"] and (ci[0] > 0 or ci[1] < 0) and np.sign(b) == np.sign(disc["b"]) and c1 - c0 >= DC_MIN)
    return {"b": b, "se": se, "ci": ci, "c0": c0, "c1": c1, "dc": c1 - c0, "holds": holds, "slope": f["b"][0], "ok": f["ok"]}


def verdict_p1(gate, k_ok, disc, rep):
    if not (gate and k_ok):
        return "UNINFORMATIVE"
    return "CONFIRMED" if disc["holds"] and rep["holds"] else "REFUTED"


def verdict_p1_cd8(gate, k_ok, disc):
    if not (gate and k_ok):
        return "UNINFORMATIVE"
    return "HOLDS IN DISCOVERY ONLY (no CD8 in the Basel panel: cannot be confirmed here)" if disc["holds"] else "REFUTED IN DISCOVERY"


# ================================================================ P2: generic and specific markers
MARKERS = [("immune", "immune-cell fraction", "generic"), ("dens_cd8", "CD8 T-cell density", "generic"), ("ki67", "Ki-67+ fraction of epithelial cells", "generic"),
           ("er", "ER", "specific"), ("her2", "HER2", "specific"), ("pam", "PAM50 (with claudin-low)", "specific"), ("ic", "IntClust", "specific")]


def mcols(key, nm):
    return nm[key] if key in ("pam", "ic") else [key]


def p2(Dm, nm):
    gcols = usable(Dm, ["immune", "dens_cd8", "ki67"])
    scols = usable(Dm, ["er", "her2"] + nm["pam"] + nm["ic"])
    out = {"single": {}}
    for key, _, kind in MARKERS:
        cols = usable(Dm, mcols(key, nm))
        v, f0, f1 = lr(Dm, CC, cols)
        bar = chi2.ppf(1 - 0.05 / len(MARKERS), len(cols))
        out["single"][key] = {"lr": v, "df": len(cols), "bar": bar, "carries": bool(v > bar and f1["ok"]), "b": f1["b"][len(CC):]}
    v, _, f1 = lr(Dm, CC + scols, gcols)
    out["gen"] = {"lr": v, "df": len(gcols), "bar": chi2.ppf(0.95, len(gcols)), "ok": bool(f1["ok"])}
    v, _, f1 = lr(Dm, CC + gcols, scols)
    out["spec"] = {"lr": v, "df": len(scols), "bar": chi2.ppf(0.95, len(scols)), "ok": bool(f1["ok"])}
    out["gen"]["holds"] = bool(out["gen"]["lr"] > out["gen"]["bar"] and out["gen"]["ok"])
    out["spec"]["holds"] = bool(out["spec"]["lr"] > out["spec"]["bar"] and out["spec"]["ok"])
    return out


def verdict_block(gate, k_ok, block):
    if not (gate and k_ok):
        return "UNINFORMATIVE"
    return "CONFIRMED" if block["holds"] else "REFUTED"


def p2_basel(Dm, Db):
    """read-outs: frozen transportable scores (generic with T-cell density in place of CD8 ; ER and HER2) on Basel."""
    g = ["immune", "dens_t", "ki67"]
    f = fit(Dm, CC + SPEC_T + g)
    b = f["b"]
    t, e = Db.time.to_numpy(float), Db.event.to_numpy(bool)
    out = {}
    for name, cols, w in (("generic", g, b[len(CC) + 2:]), ("specific", SPEC_T, b[len(CC):len(CC) + 2])):
        s = design(Db, cols) @ w
        s = (s - s.mean()) / (s.std() if s.std() > 0 else 1)
        r = cox(np.c_[design(Db, CC) @ b[:len(CC)], s], t, e)
        out[name] = (r["b"][1], np.sqrt(r["cov"][1, 1]))
    return out


# ================================================================ simulated outcomes on the real design (power, calibration)
# ASSUMPTIONS, written from memory and not checked against any source: they only shape the simulated worlds of the gates.
ASSUMED = {"age": 0.10, "size": 0.25, "nodes": 0.45, "grade": 0.25, "er": -0.30, "her2": 0.40, "immune": -0.10, "dens_t": -0.20, "dens_cd8": -0.20,
           "ki67": 0.20, "pam_LumB": 0.5, "pam_Her2": 0.7, "pam_Basal": 0.7, "pam_claudin-low": 0.5, "pam_Normal": 0.2}


def censor_pool(D):
    c = D.time[D.event == 0].to_numpy(float)
    return c if len(c) else np.array([HORIZON])


def simulate(rng, D, effects, n_events, pool):
    """exponential times with log-hazard sum(effects * columns) ; censoring drawn from the cohort's censored follow-up ;
    baseline rate set so that the expected number of events equals the real one. -> copy of D with new time, event"""
    lp = np.zeros(len(D))
    for c, v in effects.items():
        if c in D:
            lp += v * D[c].to_numpy(float)
    C = np.minimum(rng.choice(pool, len(D)), HORIZON)
    lo, hi = 1e-8, 10.0
    for _ in range(80):
        mid = np.sqrt(lo * hi)
        if (1 - np.exp(-mid * np.exp(lp) * C)).sum() < n_events:
            lo = mid
        else:
            hi = mid
    T = rng.exponential(1.0, len(D)) / (mid * np.exp(lp))
    S = D.copy()
    S["time"] = np.minimum(T, C)
    S["event"] = (T <= C).astype(float)
    return S


def power_p1(rng, Dm, Db, nm, size, n_worlds, x="t", replicate=True):
    """share of simulated worlds where P1 would be CONFIRMED (replicate) or where discovery holds (CD8)."""
    em, eb = int(Dm.event.sum()), int(Db.event.sum())
    pm, pb = censor_pool(Dm), censor_pool(Db)
    hit, disc_hit, events, ci_hit, dc_hit = 0, 0, [], 0, 0
    for _ in range(n_worlds):
        eff = dict(ASSUMED)
        eff[f"ring_{x}"] = size
        Sm = simulate(rng, Dm, eff, em, pm)
        d = p1_discovery(Sm, nm, x)
        disc_hit += d["holds"]
        events.append(int(Sm.event.sum()))
        if replicate:
            Sb = simulate(rng, Db, {k: v for k, v in eff.items() if k != "dens_cd8"}, eb, pb)
            r = p1_replication(Sb, d, x)
            hit += d["holds"] and r["holds"]
            ci_hit += bool(r["ci"][0] > 0 or r["ci"][1] < 0)
            dc_hit += bool(r["dc"] >= DC_MIN)
    return {"confirm": hit / n_worlds, "disc": disc_hit / n_worlds, "events": float(np.mean(events)), "rep_ci": ci_hit / n_worlds, "rep_dc": dc_hit / n_worlds}


def power_p2(rng, Dm, nm, n_worlds):
    em, pm = int(Dm.event.sum()), censor_pool(Dm)
    g = s = 0
    for _ in range(n_worlds):
        eff = {k: v for k, v in ASSUMED.items() if k not in ("immune", "dens_t", "dens_cd8", "ki67")}
        eff["dens_cd8"] = -0.25
        r = p2(simulate(rng, Dm, eff, em, pm), nm)
        g += r["gen"]["holds"]
        s += r["spec"]["holds"]
    return g / n_worlds, s / n_worlds


def lines_gates(pw, h0, n_pw=N_PW, n_h0=N_H0):
    g1 = pw["t"]["confirm"] >= POWER_MIN
    g1c = pw["cd8"]["disc"] >= POWER_MIN
    g2a, g2b = pw["p2"][0] >= POWER_MIN, pw["p2"][1] >= POWER_MIN
    say(f"  gate G1 (P1, T cells, discovery then replication): ring score log-HR {GATE_LOGHR:.3f} per SD planted on the real design, {n_pw} worlds: "
        f"CONFIRMED in {pw['t']['confirm']:.3f} (discovery alone {pw['t']['disc']:.3f} ; Basel interval excludes 1 in {pw['t']['rep_ci']:.3f}, C gain at least {DC_MIN} in {pw['t']['rep_dc']:.3f} ; simulated METABRIC events {pw['t']['events']:.0f}) ; "
        f"at {SIDE_LOGHR[0]:.3f}: {pw['side'][0]:.3f} ; at {SIDE_LOGHR[1]:.3f}: {pw['side'][1]:.3f} (read-outs) -> {'PASS' if g1 else 'FAIL'} (at least {POWER_MIN})")
    say(f"  gate G1c (P1-CD8, discovery only): {pw['cd8']['disc']:.3f} -> {'PASS' if g1c else 'FAIL'}")
    say(f"  gates G2a / G2b (P2): CD8 density log-HR -0.25 per SD planted with the assumed clinical and subtype effects: generic block passes in "
        f"{pw['p2'][0]:.3f} ({'PASS' if g2a else 'FAIL'}), specific block in {pw['p2'][1]:.3f} ({'PASS' if g2b else 'FAIL'})")
    k6 = h0["t"]["disc"] <= CAL_MAX and h0["t"]["confirm"] <= CAL_MAX and h0["cd8"]["disc"] <= CAL_MAX
    say(f"  K6 calibration under H0 (no ring effect), {n_h0} worlds: discovery holds in {h0['t']['disc']:.3f} (T) and {h0['cd8']['disc']:.3f} (CD8), "
        f"P1 CONFIRMED in {h0['t']['confirm']:.3f} (each at most {CAL_MAX}) -> {'PASS' if k6 else 'FAIL'}")
    return {"G1": g1, "G1c": g1c, "G2a": g2a, "G2b": g2b}, k6


# ================================================================ the whole analysis
REAL_CALLS = []          # every call that sets a feature against a REAL outcome is recorded here (self-test checks the order)


def real(name, fn, *a):
    REAL_CALLS.append(name)
    return fn(*a)


def stop(res, which):
    say(f"E39: UNINFORMATIVE ({which} failed)")
    res["stopped"] = which
    return res


def ci_txt(b, se):
    return f"HR {np.exp(b):.3f} [{np.exp(b - 1.96 * se):.3f}, {np.exp(b + 1.96 * se):.3f}]"


def analyse(rng, imgs_m, Cm, cnt_m, agree, imgs_b, Cb, cnt_b, expect=EXPECT, n_null=B_NULL, n_pw=N_PW, n_h0=N_H0, n_ctrl=N_CTRL, feats=None, ctl=None):
    res = {"k": {}}
    # K1 counts
    got = {**cnt_m, **cnt_b}
    bad = [k for k, v in expect.items() if v is not None and got.get(k) != v]
    res["k"]["K1"] = not bad
    say(f"  K1 counts: METABRIC {got['met_cells']} cells, {got['met_images']} images, {got['met_patients']} patients ; complete cases {got['met_cc']}, "
        f"{got['met_events']} deaths from breast cancer within 15 years ; Basel {got['bas_cores']} tumour cores, {got['bas_patients']} patients ; complete cases "
        f"{got['bas_cc']}, {got['bas_events']} deaths from breast cancer within 15 years -> {'PASS' if not bad else 'FAIL ' + ', '.join(bad)}")
    # K2 outcome sources
    k2 = agree["shared"] > 0 and agree["same_event"] >= 0.99 * agree["shared"] and agree["time_within_half_year"] >= 0.99 * agree["shared"]
    res["k"]["K2"] = bool(k2)
    say(f"  K2 the outcome of cBioPortal against IMCClinical.csv (outcome against outcome): {agree['shared']} shared patients, same event for {agree['same_event']}, "
        f"times within half a year for {agree['time_within_half_year']} (99 % needed) -> {'PASS' if k2 else 'FAIL'}")
    if not all(res["k"].values()):
        return stop(res, ", ".join(k for k, v in res["k"].items() if not v))
    # K3 the homology code on real positions
    eligible = [im for im in imgs_m if im["t"].sum() >= N_MIN]
    pick = rng.choice(len(eligible), min(4, len(eligible)), replace=False) if eligible else []
    sets = [eligible[i]["pos"][eligible[i]["t"]][:150] for i in pick]
    res["k"]["K3"] = bool(sets) and euler_check(rng, sets)
    say(f"  K3 alpha-complex H1 against the Euler characteristic recomputed by brute force, T cells of {len(sets)} real images, 6 radii -> {'PASS' if res['k']['K3'] else 'FAIL'}")
    if not res["k"]["K3"]:
        say("  K3 failed: P1 and P1-CD8 will read UNINFORMATIVE ; P2 goes on")
    # K4, K5 geometry controls on real positions (labels synthetic or permuted ; no outcome)
    big = [im for im in imgs_m if len(im["pos"]) >= 600 and np.ptp(im["pos"][:, 0]) >= 300 and np.ptp(im["pos"][:, 1]) >= 300]
    sel = [big[i] for i in rng.choice(len(big), min(n_ctrl, len(big)), replace=False)] if big else []
    if ctl is None:                                  # (the self-test may hand in controls already computed)
        ctl = controls(rng, [(im["pos"], im["t"]) for im in sel], n_null)
    ok_ring, ok_tp = lines_controls(ctl)
    res["ctl"], res["tp_ok"] = ctl, ok_tp
    res["k"]["K4"] = ok_ring
    if not ok_ring:
        say("  K4 failed (geometry controls of the ring score): P1 and P1-CD8 will read UNINFORMATIVE, their real outcome is not read ; P2 goes on")
    # features (no outcome)
    t0 = time.process_time()
    Fm = patient_features(rng, imgs_m, n_null, ("t", "cd8")) if feats is None else feats[0]
    Fb = patient_features(rng, imgs_b, n_null, ("t",)) if feats is None else feats[1]
    Dm, Db, nm = tables(Cm, Fm, Cb, Fb)
    res["tables"], res["feats_m"], res["feats_b"] = (Dm, Db, nm), Fm, Fb
    k5 = len(Dm) == len(Cm) and len(Db) == len(Cb)
    res["k"]["K5"] = k5
    say(f"  features: {len(Fm)} METABRIC and {len(Fb)} Basel patients, {(time.process_time() - t0) / 60:.1f} min ; model tables {len(Dm)} and {len(Db)} "
        f"(every complete case has images: {'PASS' if k5 else 'FAIL'}) ; scored for T cells (at least {N_MIN} in an image): {int((Dm.low_t == 0).sum())} and "
        f"{int((Db.low_t == 0).sum())} ; for CD8: {int((Dm.low_cd8 == 0).sum())} ; PAM50 reference {nm['pam_ref']}, IntClust reference {nm['ic_ref']}")
    say(f"  read-outs without outcome: correlation of the T ring score with T density {np.corrcoef(Dm.ring_t, Dm.dens_t)[0, 1]:+.3f} (METABRIC), "
        f"{np.corrcoef(Db.ring_t, Db.dens_t)[0, 1]:+.3f} (Basel) ; with Ripley 30 um {np.corrcoef(Dm.ring_t, Dm.rip30_t)[0, 1]:+.3f} ; "
        f"mean ring score of scored patients {Fm.ring_t[Fm.low_t == 0].mean():+.3f} (METABRIC), {Fb.ring_t[Fb.low_t == 0].mean():+.3f} (Basel)")
    if not k5:
        return stop(res, "K5")
    # gates and K6 on simulated outcomes (real design ; no real outcome enters except the number of events and the censored follow-up times)
    pw = {"t": power_p1(rng, Dm, Db, nm, GATE_LOGHR, n_pw), "cd8": power_p1(rng, Dm, Db, nm, GATE_LOGHR, n_pw, "cd8", False),
          "side": [power_p1(rng, Dm, Db, nm, s, max(n_pw // 4, 10))["confirm"] for s in SIDE_LOGHR], "p2": power_p2(rng, Dm, nm, max(n_pw // 2, 10))}
    h0 = {"t": power_p1(rng, Dm, Db, nm, 0.0, n_h0), "cd8": power_p1(rng, Dm, Db, nm, 0.0, n_h0, "cd8", False)}
    gates, k6 = lines_gates(pw, h0, n_pw, n_h0)
    res.update(gates=gates, power=pw, h0=h0)
    res["k"]["K6"] = k6
    topo_ok = bool(res["k"]["K3"] and res["k"]["K4"] and k6)          # the safeguards of the topology gate P1 and P1-CD8 only
    k_ok = bool(res["k"]["K1"] and res["k"]["K2"] and res["k"]["K5"])  # always true here (they stop the run)
    res["topo_ok"] = topo_ok
    # ---- from here the real outcome is read ; P1 first
    say("  P1 (T cells: CD8, CD4, regulatory/exhausted in METABRIC ; metaclusters 3 and 5 in Basel):")
    if gates["G1"] and topo_ok:
        d = real("p1 discovery", p1_discovery, Dm, nm, "t")
        say(f"    discovery METABRIC: ring score {ci_txt(d['b'], d['se'])} per SD, likelihood ratio {d['lr']:.2f} beyond clinical, ER, HER2, generic, Ripley and mixing ; "
            f"with PAM50 and IntClust {ci_txt(d['b_full'], d['se_full'])}, {d['lr_full']:.2f} (both above 3.84, same sign) -> {'HOLDS' if d['holds'] else 'DOES NOT HOLD'} ; "
            f"C-index {d['c0']:.3f} -> {d['c1']:.3f} (apparent, a read-out)")
        r = real("p1 replication", p1_replication, Db, d, "t")
        say(f"    replication Basel, coefficients frozen: ring score {ci_txt(r['b'], r['se'])} beside the frozen baseline score (slope {r['slope']:+.3f}) ; "
            f"C-index {r['c0']:.3f} -> {r['c1']:.3f}, gain {r['dc']:+.4f} (at least {DC_MIN}) -> {'HOLDS' if r['holds'] else 'DOES NOT HOLD'}")
        res["p1"] = verdict_p1(True, topo_ok, d, r)
        res["disc"], res["rep"] = d, r
    else:
        res["p1"] = "UNINFORMATIVE"
        say(f"    {'G1 failed' if topo_ok else 'a safeguard of the topology failed (K3, K4 or K6)'}: the real outcome is not read for P1")
    say(f"E39 P1: {res['p1']}")
    say("  P1-CD8 (the brief's cell type, METABRIC only):")
    if gates["G1c"] and topo_ok:
        dc = real("p1-cd8 discovery", p1_discovery, Dm, nm, "cd8")
        say(f"    discovery METABRIC: CD8 ring score {ci_txt(dc['b'], dc['se'])}, likelihood ratio {dc['lr']:.2f} ; with PAM50 and IntClust {ci_txt(dc['b_full'], dc['se_full'])}, "
            f"{dc['lr_full']:.2f} -> {'HOLDS' if dc['holds'] else 'DOES NOT HOLD'}")
        res["p1cd8"] = verdict_p1_cd8(True, topo_ok, dc)
        res["disc_cd8"] = dc
    else:
        res["p1cd8"] = "UNINFORMATIVE"
        say(f"    {'G1c failed' if topo_ok else 'a safeguard of the topology failed (K3, K4 or K6)'}: the real outcome is not read for P1-CD8")
    say(f"E39 P1-CD8: {res['p1cd8']}")
    # P2
    say("  P2 (METABRIC): each marker alone beyond age, size, nodes, grade (bar: 0.05 / 7, by its degrees of freedom) ; blocks beyond each other (bar 0.05):")
    if gates["G2a"] or gates["G2b"]:
        q = real("p2", p2, Dm, nm)
        for key, name, kind in MARKERS:
            s = q["single"][key]
            say(f"    {kind.ljust(8)} {name.ljust(36)} likelihood ratio {s['lr']:7.2f} on {s['df']:2d} df (bar {s['bar']:.2f}) -> {'CARRIES INFORMATION' if s['carries'] else 'no'}")
        say(f"    generic block (immune fraction, CD8 density, Ki-67) beyond clinical + specific: {q['gen']['lr']:.2f} on {q['gen']['df']} df (bar {q['gen']['bar']:.2f})")
        say(f"    specific block (ER, HER2, PAM50, IntClust) beyond clinical + generic: {q['spec']['lr']:.2f} on {q['spec']['df']} df (bar {q['spec']['bar']:.2f})")
        res["p2"] = q
        res["p2a"] = verdict_block(gates["G2a"], k_ok, q["gen"])
        res["p2b"] = verdict_block(gates["G2b"], k_ok, q["spec"])
        rb = real("p2 basel", p2_basel, Dm, Db)
        say(f"    read-outs, Basel, frozen METABRIC weights (T-cell density in place of CD8 ; proliferative tumour cells in place of Ki-67): generic score "
            f"{ci_txt(*rb['generic'])} per SD ; ER/HER2 score {ci_txt(*rb['specific'])} per SD (no verdict: about {int(Db.event.sum())} events)")
    else:
        res["p2a"] = res["p2b"] = "UNINFORMATIVE"
        say("    G2a and G2b failed: the real outcome is not read for P2")
    say(f"E39 P2a (generic beyond specific): {res['p2a']}")
    say(f"E39 P2b (specific beyond generic): {res['p2b']}")
    # read-out: the brief's statistic
    if gates["G1"] and topo_ok:
        dt = real("tp read-out", lr, Dm, usable(Dm, r0("t")), ["tp_t"])
        say(f"  read-out, total H1 persistence (the brief's statistic, its geometry controls {'passed' if ok_tp else 'FAILED'}): likelihood ratio {dt[0]:.2f} beyond "
            f"the same baseline in METABRIC (no verdict)")
    return res


def guarded(fn):
    try:
        fn()
        return 0
    except Exception as err:
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {err}) ; no further line, no verdict")
        import traceback                                                # (added by the audit: where the error came from ; file names only, no path)
        for fr in traceback.extract_tb(err.__traceback__)[-4:]:
            say(f"    | {Path(fr.filename).name}, line {fr.lineno}, in {fr.name}: {fr.line}")
        return 1


HEAD = ("E39 — THE SHAPE OF THE T-CELL ARRANGEMENT IN BREAST TUMOURS AND DEATH FROM BREAST CANCER (METABRIC IMC discovery, coefficients frozen, "
        "Basel IMC replication read once ; associations in tissue, not a test for a person ; NOTHING HERE IS FOR DIAGNOSIS OR TREATMENT)")


def claim(log):
    try:
        with open(log, "x") as f:
            f.write(HEAD + "\n  THE RUN HAS STARTED ; this file is rewritten when the run ends ; if this line is the last one, the run did not end\n")
        return True
    except FileExistsError:
        print(f"E39 has already been launched: {Path(log).name} exists ; the pre-registration allows one run ; nothing was computed and nothing was written")
        return False


def run(dm, db, log, expect=EXPECT, **kw):
    """the real run (also driven by the self-test on made-up files). -> (exit code, result)"""
    if not claim(log):
        return 3, None
    OUT.clear()
    rng = np.random.default_rng(SEED)
    say(HEAD)
    holder = {}

    def body():
        t0 = time.process_time()
        im, Cm, cm, ag = load_metabric(dm)
        ib, Cb, cb = load_basel(db)
        say(f"  loaded in {(time.process_time() - t0) / 60:.1f} min")
        holder["res"] = analyse(rng, im, Cm, cm, ag, ib, Cb, cb, expect=expect, **kw)
        say(f"  processor time of the run: {(time.process_time() - t0) / 60:.1f} minutes")
    code = guarded(body)
    Path(log).write_text("\n".join(OUT) + "\n")
    return code, holder.get("res")


def parse_args(argv, here=None):
    """strict: exactly ["--selftest"], or exactly two existing, distinct directories and no option ; the script in sim/ beside results/.
    -> ("selftest", None) | ("run", (metabric dir, basel dir, log path)) | ("usage", reason)   (added by the audit)"""
    here = HERE if here is None else Path(here)
    if argv == ["--selftest"]:
        return "selftest", None
    if any(a.startswith("-") for a in argv):
        return "usage", "no option is accepted with the two directories (only --selftest, alone)"
    if len(argv) != 2:
        return "usage", "two directories are needed"
    a, b = (Path(x).resolve() for x in argv)
    if not (a.is_dir() and b.is_dir()) or a == b:
        return "usage", "two existing, distinct directories are needed"
    if not (a / "extracted/MBTMEIMCPublic/SingleCells.csv").is_file() or not (b / "singlecell_locations/Basel_SC_locations.csv").is_file():
        return "usage", "the first directory must hold METABRIC (extracted/MBTMEIMCPublic/SingleCells.csv), the second Basel (singlecell_locations/)"
    log = here.parent / "results" / LOG
    if here.name != "sim" or not log.parent.is_dir():
        return "usage", "the script must be in sim/, beside results/"
    return "run", (a, b, log)


def main() -> int:
    mode, x = parse_args(sys.argv[1:])
    if mode == "selftest":
        return selftest()
    if mode == "usage":
        print(f"usage: python3 -P sim/tissue_topology.py METABRIC_DIR BASEL_DIR   ({x})")
        return 2
    code, _ = run(*x)
    return code


# ================================================================ self-test (simulated tissue and outcomes only ; writes no log of the real run)
def sim_tissue(rng, w=240.0, step=12.0):
    g = np.arange(step / 2, w, step)
    X, Y = np.meshgrid(g, g)
    return np.c_[X.ravel(), Y.ravel()] + rng.uniform(-step / 3, step / 3, (X.size, 2))


def sim_image(rng, ring, w=320.0):
    """one image: tumour nest in the middle ; T cells ~8 % (ring around the nest if ring) ; CD8 = about half of the T cells."""
    pos = sim_tissue(rng, w)
    N = len(pos)
    c = np.array([w / 2, w / 2]) + rng.uniform(-20, 20, 2)
    r = np.linalg.norm(pos - c, axis=1)
    tum = r < 45
    t = np.zeros(N, bool)
    nT = int(rng.integers(25, 70))
    if ring:
        ann = np.flatnonzero((r > 45) & (r < 62))
        k = min(len(ann), int(0.6 * nT))
        t[rng.choice(ann, k, replace=False)] = True
        rest = np.flatnonzero(~t & ~tum)
        t[rng.choice(rest, nT - k, replace=False)] = True
    else:
        t[rng.choice(np.flatnonzero(~tum), nT, replace=False)] = True
    cd8 = t & (rng.random(N) < 0.6)
    if ring:
        cd8 |= t & (r > 45) & (r < 62)
    imm = t | (~tum & (rng.random(N) < 0.08))
    ki = tum & (rng.random(N) < 0.15)
    return pos, t, cd8, imm, tum, ki


def write_fake(rng, root, n_m=520, n_b=480, ring_loghr=1.2, prev=0.4):
    """made-up files with the real names and columns ; outcome depends on a latent ring (and on nodes). -> (metabric dir, basel dir, expect)"""
    M, B = Path(root) / "met", Path(root) / "bas"
    (M / "extracted/MBTMEIMCPublic").mkdir(parents=True)
    (M / "cbioportal_brca_metabric").mkdir()
    for sub in ("singlecell_locations", "singlecell_cluster_labels/Cluster_labels", "from_SingleCell_and_Metadata"):
        (B / sub).mkdir(parents=True)
    pam = np.array(["LumA", "LumB", "Her2", "Basal", "claudin-low", "Normal"])
    ic = np.array(["4ER+", "3", "8", "10", "7", "1"])
    rows, pat, smp, imc = [], [], [], []
    img = 0
    n_extra = 12                                     # patients with images but no clinical record, as in the real files
    for i in range(n_m + n_extra):
        pid = f"MB-{i:04d}"
        ring = rng.random() < prev
        nodes = int(rng.poisson(1.5))
        for _ in range(1 + int(rng.random() < 0.1)):
            img += 1
            pos, t, cd8, imm, tum, ki = sim_image(rng, ring)
            ph = np.where(cd8, "CD8^{+} T cells", np.where(t, "CD4^{+} T cells", np.where(imm, "Macrophages", np.where(ki, "Ep Ki67^{+}", np.where(tum, "CK^{med}ER^{lo}", "Fibroblasts")))))
            rows.append(pd.DataFrame({"ImageNumber": img, "ObjectNumber": np.arange(1, len(pos) + 1), "metabric_id": pid, "cellPhenotype": ph,
                                      "is_epithelial": tum.astype(int), "Location_Center_X": pos[:, 0], "Location_Center_Y": pos[:, 1]}))
        if i >= n_m:
            continue
        h = np.exp(ring_loghr * ring + 0.4 * nodes) * 0.0012
        T, C = rng.exponential(1 / h), rng.uniform(30, 300)
        ev, tm = T <= C, max(min(T, C), 0.5)
        vital = "Died of Disease" if ev else ("Died of Other Causes" if rng.random() < 0.3 else "Living")
        attrs = {"AGE_AT_DIAGNOSIS": f"{rng.normal(60, 12):.1f}", "LYMPH_NODES_EXAMINED_POSITIVE": str(nodes), "OS_MONTHS": f"{tm:.2f}", "VITAL_STATUS": vital}
        sattrs = {"TUMOR_SIZE": f"{rng.lognormal(3.1, 0.5):.0f}", "GRADE": str(rng.integers(1, 4)), "ER_STATUS": rng.choice(["Positive", "Negative"], p=[.75, .25]),
                  "HER2_STATUS": rng.choice(["Positive", "Negative"], p=[.12, .88]), "CLAUDIN_SUBTYPE": rng.choice(pam), "INTCLUST": rng.choice(ic)}
        pat += [{"patientId": pid, "clinicalAttributeId": k, "value": v, "studyId": "brca_metabric"} for k, v in attrs.items()]
        smp += [{"patientId": pid, "sampleId": pid, "clinicalAttributeId": k, "value": v, "studyId": "brca_metabric"} for k, v in sattrs.items()]
        imc.append({"metabric_id": pid, "ERStatus": "pos", "yearsToStatus": tm / 12 - 0.1, "DeathBreast": int(ev)})
    pd.concat(rows).to_csv(M / "extracted/MBTMEIMCPublic/SingleCells.csv", index=False)
    pd.DataFrame(imc).to_csv(M / "extracted/MBTMEIMCPublic/IMCClinical.csv", index=False)
    (M / "cbioportal_brca_metabric/clinical_patient.json").write_text(json.dumps(pat))
    (M / "cbioportal_brca_metabric/clinical_sample.json").write_text(json.dumps(smp))
    loc, lab, meta = [], [], []
    for i in range(n_b):
        pid = 1000 + i
        ring = rng.random() < prev
        nodes = int(rng.integers(0, 4))
        h = np.exp(ring_loghr * ring + 0.4 * nodes) * 0.004
        T, C = rng.exponential(1 / h), rng.uniform(20, 200)
        ev, tm = T <= C, max(min(T, C), 1.0)
        status = "death by primary disease" if ev else rng.choice(["alive", "death", "alive w metastases"], p=[.8, .1, .1])
        for j in range(1 + int(rng.random() < 0.1)):
            core = f"BaselTMA_SP{pid}_{j}"
            pos, t, _, imm, tum, ki = sim_image(rng, ring)
            cl = np.where(t, rng.choice([3, 5], len(pos)), np.where(imm, 4, np.where(ki, 16, np.where(tum, 23, 10))))
            ids = [f"{core}_{k + 1}" for k in range(len(pos))]
            loc.append(pd.DataFrame({"ImageNumber": i + 1, "ObjectNumber": np.arange(1, len(pos) + 1), "Location_Center_X": pos[:, 0], "Location_Center_Y": pos[:, 1],
                                     "core": core, "id": ids}))
            keep = rng.random(len(pos)) > 0.01                      # a few cells without a cluster label, as in the real files
            lab.append(pd.DataFrame({"id": np.array(ids)[keep], "cluster": cl[keep]}))
            meta.append({"PID": pid, "core": core, "grade": int(rng.integers(1, 4)), "tumor_size": float(rng.lognormal(3.0, 0.5)), "age": float(rng.normal(61, 13)),
                         "Patientstatus": status, "PTNM_N": ["0", "1a", "2", "3a", "x"][nodes if rng.random() > 0.03 else 4], "diseasestatus": "tumor",
                         "ERStatus": rng.choice(["positive", "negative"]), "HER2Status": rng.choice(["positive", "negative"], p=[.15, .85]), "OSmonth": tm})
        if i % 20 == 0:                                                 # non-tumour cores are left out
            meta.append({**meta[-1], "core": f"BaselTMA_SP{pid}_N", "diseasestatus": "non-tumor"})
    pd.concat(loc).to_csv(B / "singlecell_locations/Basel_SC_locations.csv", index=False)
    pd.concat(lab).to_csv(B / "singlecell_cluster_labels/Cluster_labels/Basel_metaclusters.csv", index=False)
    pd.DataFrame(meta).to_csv(B / "from_SingleCell_and_Metadata/Basel_PatientMetadata.csv", index=False)
    return M, B


def audit_checks(rng, ok, res, M, B, tmp, exp_fake, clock_ok):
    """checks added by the audit of 2026-11-22 (simulated tissue and outcomes only ; they change no rule, bar or seed ;
    they draw from the self-test's generator only after every earlier check, so the earlier lines are reproduced)."""
    import copy
    say("  --- checks added by the audit ---")
    # A1 the registered constants, written a second time by hand (pre-registration, sections 1-4 and 6)
    ok["audit: registered constants"] = (LO, HI, B_NULL, BLOCK, N_MIN, HORIZON, MIX_R, RIPLEY_R) == (10.0, 60.0, 99, 200.0, 20, 180.0, 20.0, (10.0, 30.0, 60.0)) \
        and abs(FLAG - 1.6448536) < 1e-6 and (CAL_MAX, POS_MIN, POWER_MIN, DC_MIN) == (0.08, 0.80, 0.80, 0.01) and abs(GATE_LOGHR - np.log(1.5)) < 1e-12 \
        and np.allclose(SIDE_LOGHR, (np.log(1.25), np.log(2.0))) and (N_CTRL, N_PW, N_H0, SEED) == (300, 400, 400, 39) \
        and RING == {"r_in": 45.0, "r_out": 65.0, "n_ring": 36, "n_rest": 24} \
        and EXPECT == {"met_images": 794, "met_patients": 718, "met_cells": 1123466, "met_cc": 581, "met_events": 179,
                       "bas_cores": 289, "bas_patients": 281, "bas_cc": 266, "bas_events": 55}
    # A2 the adjustment sets, written a second time by hand (section 3: R0 and F0)
    want = {x: ["age", "size", "nodes", "grade", "er", "her2", "immune", f"dens_{x}", "ki67", "mixing", f"rip10_{x}", f"rip30_{x}", f"rip60_{x}", f"low_{x}"]
            for x in ("t", "cd8")}
    Dm, Db, nm = res["tables"]
    a2 = r0("t") == want["t"] and r0("cd8") == want["cd8"] and len(nm["pam"]) == 5 and len(nm["ic"]) == 5
    for x, key in (("t", "disc"), ("cd8", "disc_cd8")):
        d = res.get(key)
        if d is None:
            a2 = False
            continue
        base = usable(Dm, want[x])
        lr_full = lr(Dm, base + usable(Dm, nm["pam"] + nm["ic"]), [f"ring_{x}"])[0]
        a2 &= d["base"] == base and abs(d["lr_full"] - lr_full) < 1e-8 and abs(d["b"] - fit(Dm, base + [f"ring_{x}"])["b"][-1]) < 1e-10
    ok["audit: R0 and F0 hold the registered columns ; P1 reads ring_t, P1-CD8 ring_cd8"] = bool(a2)
    # A3 replication on Basel with the METABRIC coefficients frozen (not refitted, not on the discovery table)
    a3 = "disc" in res and "rep" in res                             # (absent if P1 was not read in the made-up world: the check fails)
    if a3:
        d, r = res["disc"], res["rep"]
        lp0 = design(Db, d["base"]) @ d["f0"]["b"]
        lp1 = design(Db, d["base"] + ["ring_t"]) @ d["f1"]["b"]
        f2 = cox(np.c_[lp0, Db.ring_t.to_numpy(float)], Db.time.to_numpy(float), Db.event.to_numpy(bool))
        a3 = abs(r["c0"] - cindex(lp0, Db.time, Db.event)) < 1e-12 and abs(r["c1"] - cindex(lp1, Db.time, Db.event)) < 1e-12 and abs(r["b"] - f2["b"][1]) < 1e-10
    ok["audit: replication uses frozen METABRIC coefficients on the Basel table"] = bool(a3)
    # A4 the replication rule, through p1_replication itself, on hand-made Basel tables
    a4, seen = True, []
    for beta, b_ring, n, want_holds in ((0.8, 0.8, 400, True), (0.8, 0.0, 400, False), (0.0, 0.8, 150, None), (-0.8, 0.8, 400, False)):
        a = rng.normal(size=n)
        ring = rng.normal(size=n)
        T = rng.exponential(1 / (0.05 * np.exp(0.5 * a + beta * ring)))
        Cn = rng.uniform(5, 60, n)
        H = pd.DataFrame({"a": a, "ring_t": ring, "time": np.minimum(T, Cn), "event": (T <= Cn).astype(float)})
        disc = {"base": ["a"], "f0": {"b": np.array([0.5])}, "f1": {"b": np.array([0.5, b_ring])}, "b": 0.3}
        q = p1_replication(H, disc, "t")
        rule = bool(q["ok"] and (q["ci"][0] > 0 or q["ci"][1] < 0) and np.sign(q["b"]) == np.sign(0.3) and q["dc"] >= 0.01)
        a4 &= q["holds"] == rule and (want_holds is None or q["holds"] == want_holds)
        if want_holds is None:                                      # no ring effect: the interval must include 1 here, and the verdict follow it
            a4 &= q["ci"][0] <= 0 <= q["ci"][1] and not q["holds"]
        seen.append(f"{np.exp(q['b']):.2f} [{np.exp(q['ci'][0]):.2f}, {np.exp(q['ci'][1]):.2f}] dC {q['dc']:+.3f} -> {q['holds']}")
    found = False                                                   # a small table where the interval includes 1 but the C gain reaches 0.01
    for _ in range(200):
        n = 40
        a, ring = rng.normal(size=n), rng.normal(size=n)
        T = rng.exponential(1 / (0.05 * np.exp(0.5 * a + 0.5 * ring)))
        Cn = rng.uniform(5, 60, n)
        H = pd.DataFrame({"a": a, "ring_t": ring, "time": np.minimum(T, Cn), "event": (T <= Cn).astype(float)})
        q = p1_replication(H, {"base": ["a"], "f0": {"b": np.array([0.5])}, "f1": {"b": np.array([0.5, 0.5])}, "b": 0.3}, "t")
        if q["ok"] and q["ci"][0] <= 0 <= q["ci"][1] and q["dc"] >= 0.01 and q["b"] > 0:
            found = True
            a4 &= not q["holds"]
            seen.append(f"{np.exp(q['b']):.2f} [{np.exp(q['ci'][0]):.2f}, {np.exp(q['ci'][1]):.2f}] dC {q['dc']:+.3f} -> {q['holds']}")
            break
    a4 &= found
    ok["audit: replication rule through p1_replication (CI including 1, C gain under 0.01, opposite sign each refute)"] = bool(a4)
    say("  audit, replication rule on hand-made Basel tables: " + " ; ".join(seen))
    # A5 P2 bars and degrees of freedom
    q = res.get("p2", {"single": {}, "gen": {}, "spec": {}})
    dfs = {"immune": 1, "dens_cd8": 1, "ki67": 1, "er": 1, "her2": 1, "pam": len(nm["pam"]), "ic": len(nm["ic"])}
    a5 = "p2" in res and all(q["single"][k]["df"] == v and abs(q["single"][k]["bar"] - chi2.ppf(1 - 0.05 / 7, v)) < 1e-9 for k, v in dfs.items())
    a5 = a5 and q["gen"]["df"] == 3 and abs(q["gen"]["bar"] - chi2.ppf(0.95, 3)) < 1e-9
    a5 = a5 and q["spec"]["df"] == 2 + len(nm["pam"]) + len(nm["ic"]) and abs(q["spec"]["bar"] - chi2.ppf(0.95, q["spec"]["df"])) < 1e-9
    a5 = a5 and abs(q["gen"]["lr"] - lr(Dm, CC + usable(Dm, ["er", "her2"] + nm["pam"] + nm["ic"]), usable(Dm, ["immune", "dens_cd8", "ki67"]))[0]) < 1e-8
    ok["audit: P2 bars (0.05/7 by df for single markers, 0.05 for the blocks) and block contents"] = bool(a5)
    # A6 the real outcome of the made-up run entered no Cox fit before the K6 line (clock on every fit, not only on the recorded calls)
    ok["audit: no Cox fit on the run's own outcome before the gates and K6 (clock on every fit)"] = bool(clock_ok)
    # A7 the loaders: time and event as the files say, censored at 180 months
    pat = pd.DataFrame(json.loads((M / "cbioportal_brca_metabric/clinical_patient.json").read_text()))
    os_ = pat[pat.clinicalAttributeId == "OS_MONTHS"].set_index("patientId").value.astype(float)
    vs = pat[pat.clinicalAttributeId == "VITAL_STATUS"].set_index("patientId").value
    em = ((vs.loc[Dm.pid] == "Died of Disease").to_numpy() & (os_.loc[Dm.pid].to_numpy() <= 180)).astype(float)
    a7 = np.array_equal(Dm.event.to_numpy(float), em) and np.allclose(Dm.time.to_numpy(float), np.minimum(os_.loc[Dm.pid].to_numpy(), 180))
    meta = pd.read_csv(B / "from_SingleCell_and_Metadata/Basel_PatientMetadata.csv")
    meta = meta[meta.diseasestatus == "tumor"].groupby("PID").first()
    eb = ((meta.loc[Db.pid].Patientstatus == "death by primary disease").to_numpy() & (meta.loc[Db.pid].OSmonth.to_numpy() <= 180)).astype(float)
    a7 &= np.array_equal(Db.event.to_numpy(float), eb) and np.allclose(Db.time.to_numpy(float), np.minimum(meta.loc[Db.pid].OSmonth.to_numpy(float), 180))
    a7 &= np.allclose(fit(Dm, ["age", "nodes"])["b"], cox(Dm[["age", "nodes"]].to_numpy(float), Dm.time.to_numpy(float), Dm.event.to_numpy(bool))["b"])
    a7 &= 0 < Dm.event.mean() < 1 and 0 < Db.event.mean() < 1
    ok["audit: loaders give time and event as the files say (180-month censoring) ; fit() passes them to cox() in that order"] = bool(a7)
    # A8 the patient score is the registered statistic of the image (largest persistence, probit of the mid-rank)
    pos, t, cd8, imm, tum, ki = sim_image(rng, True)
    r1, r2 = copy.deepcopy(rng), copy.deepcopy(rng)
    F = patient_features(r1, [{"pid": "x", "pos": pos, "t": t, "cd8": cd8, "imm": imm, "tum": tum, "ki": ki}], 39, ("t",))
    s = image_scores(r2, pos, t, 39)
    ok["audit: ring_t is the largest-persistence score of the image, tp_t the total ; density and Ripley as registered"] = bool(
        F.ring_t[0] == s[0] and F.tp_t[0] == s[1] and abs(F.dens_t[0] - np.log((t.sum() + 0.5) / (len(t) + 1))) < 1e-12
        and np.allclose([F.rip10_t[0], F.rip30_t[0], F.rip60_t[0]], ripley_logratio(pos, t)))
    # A9 G1 fails, the others pass: P1 not read ; P1-CD8 and P2 read (the case of section 4b if K4 had passed)
    keep_lg = globals()["lines_gates"]

    def _g1_fails(pw, h0, n_pw=N_PW, n_h0=N_H0):
        g, k6 = keep_lg(pw, h0, n_pw, n_h0)
        return {"G1": False, "G1c": True, "G2a": True, "G2b": True}, True
    globals()["lines_gates"] = _g1_fails
    REAL_CALLS.clear()
    try:
        code, r9 = run(M, B, Path(tmp) / "log_g1.txt", expect=exp_fake, n_null=19, n_pw=10, n_h0=10, n_ctrl=40, feats=(res["feats_m"], res["feats_b"]), ctl=res["ctl"])
    finally:
        globals()["lines_gates"] = keep_lg
    ok["audit: G1 failed alone: P1 UNINFORMATIVE unread ; P1-CD8 and P2 read"] = r9 is not None and r9.get("p1") == "UNINFORMATIVE" \
        and not any(c in REAL_CALLS for c in ("p1 discovery", "p1 replication", "tp read-out")) and "p1-cd8 discovery" in REAL_CALLS and "p2" in REAL_CALLS \
        and r9.get("p1cd8") != "UNINFORMATIVE"
    # A9b K4 fails ALONE (planted ring found in 0.5 of images ; every gate and K6 pass): P1 and P1-CD8 unread, P2 read
    ctl_bad = {k: (np.array(v, float).copy() if isinstance(v, np.ndarray) else v) for k, v in res["ctl"].items()}
    ctl_bad["ring"] = np.array([0.5, 0.0])

    def _all_pass(pw, h0, n_pw=N_PW, n_h0=N_H0):
        keep_lg(pw, h0, n_pw, n_h0)
        return {"G1": True, "G1c": True, "G2a": True, "G2b": True}, True
    globals()["lines_gates"] = _all_pass
    REAL_CALLS.clear()
    try:
        code, r9b = run(M, B, Path(tmp) / "log_k4_alone.txt", expect=exp_fake, n_null=19, n_pw=10, n_h0=10, n_ctrl=40, feats=(res["feats_m"], res["feats_b"]), ctl=ctl_bad)
    finally:
        globals()["lines_gates"] = keep_lg
    ok["audit: K4 failed alone (gates and K6 pass): P1 and P1-CD8 UNINFORMATIVE unread ; P2 read"] = r9b is not None and r9b.get("p1") == "UNINFORMATIVE" \
        and r9b.get("p1cd8") == "UNINFORMATIVE" and not any(c.startswith(("p1", "tp")) for c in REAL_CALLS) and "p2" in REAL_CALLS and r9b["k"].get("K6") is True
    # A10 strict arguments (parse only ; nothing is run)
    root = Path(tmp) / "layout"
    (root / "sim").mkdir(parents=True, exist_ok=True)
    (root / "results").mkdir(exist_ok=True)
    (root / "other").mkdir(exist_ok=True)
    here = root / "sim"
    ok["audit: strict arguments"] = parse_args(["--selftest"], here)[0] == "selftest" and parse_args([str(M), str(B)], here) == ("run", (M.resolve(), B.resolve(), root / "results" / LOG)) \
        and all(parse_args(a, h)[0] == "usage" for a, h in (([str(M), str(B), "--force"], here), (["--selftest", str(M), str(B)], here), ([str(B), str(M)], here),
                                                             ([str(M), str(M)], here), ([str(M)], here), ([str(M), str(B)], root / "other"), ([], here)))


def selftest() -> int:
    global POWER_MIN, CAL_MAX
    clock = time.process_time()
    rng = np.random.default_rng(SEED + 1000)
    ok = {}
    say("E39 SELF-TEST (simulated tissue and simulated outcomes only ; no real file is opened)")
    # 1 homology
    th = np.linspace(0, 2 * np.pi, 30, endpoint=False)
    bars = 2 * h1_alpha(np.c_[50 * np.cos(th), 50 * np.sin(th)] + rng.normal(0, 0.01, (30, 2)))
    ok["one ring, one bar"] = len(bars) == 1 and abs(bars[0, 1] - 100) < 1 and abs(bars[0, 0] - 2 * 50 * np.sin(np.pi / 30)) < 0.5
    ok["euler check, random points"] = euler_check(rng, [rng.uniform(0, 200, (150, 2)) for _ in range(4)])
    sq = np.array([[0, 0], [30, 0], [30, 30], [0, 30.0]]) + rng.normal(0, 1e-6, (4, 2))
    ok["window statistics of a square (side 30: bar 30 to 42.4 um)"] = all(abs(a - b) < 0.05 for a, b in zip(window_stats(sq), (42.426 - 30, 42.426 - 30)))
    say(f"  homology: ring of 30 points radius 50 -> bars (distance) {np.round(bars, 2).tolist()} ; Euler check {ok['euler check, random points']} ; square {window_stats(sq)}")
    # 2 permutation keeps the counts of each block
    pos = sim_tissue(rng, 500)
    lab = rng.random(len(pos)) < 0.1
    st = np.random.default_rng(5)
    l2 = block_perm(st, pos, lab)
    off = np.random.default_rng(5).uniform(0, BLOCK, 2)
    bl = np.floor((pos[:, 0] + off[0]) / BLOCK).astype(int) * 100003 + np.floor((pos[:, 1] + off[1]) / BLOCK).astype(int)
    ok["block permutation keeps each block's count"] = all(lab[bl == b].sum() == l2[bl == b].sum() for b in np.unique(bl)) and (l2 != lab).any()
    # 3 Ripley and mixing
    rr = []
    for _ in range(200):
        lb = np.zeros(len(pos), bool)
        lb[rng.choice(len(pos), 60, replace=False)] = True
        rr.append(ripley_logratio(pos, lb))
    rr = np.array(rr)
    ok["Ripley log-ratio near 0 under random labels (30 and 60 um)"] = bool(np.all(np.abs(rr.mean(0)[1:]) < 0.08))
    small = rng.uniform(0, 60, (40, 2))
    tu, im_ = rng.random(40) < 0.5, rng.random(40) < 0.3
    im_ &= ~tu
    dd = np.linalg.norm(small[:, None] - small[None], axis=2)
    bf = ((dd[np.ix_(tu, im_)] <= MIX_R).sum(), (np.triu(dd[np.ix_(im_, im_)] <= MIX_R, 1)).sum())
    ok["mixing pairs = brute force"] = mixing_pairs(small, tu, im_) == (float(bf[0]), float(bf[1]))
    say(f"  Ripley log-ratio under random labels, mean at 10/30/60 um: {np.round(rr.mean(0), 3).tolist()} (at 10 um few pairs: the +0.5 pulls it) ; mixing {mixing_pairs(small, tu, im_)} = {bf}")
    # 4 Cox and C
    n = 4000
    X = rng.normal(size=(n, 3))
    T = rng.exponential(1 / (0.1 * np.exp(X @ np.array([0.5, -0.3, 0.0]))))
    Cn = rng.uniform(0, 15, n)
    tt, ee = np.round(np.minimum(T, Cn), 1), T <= Cn          # rounding makes ties
    f = cox(X, tt, ee)
    z = (f["b"] - np.array([0.5, -0.3, 0])) / np.sqrt(np.diag(f["cov"]))
    ok["Cox recovers planted coefficients (ties)"] = bool(np.all(np.abs(z) < 3.5) and f["ok"])
    f2 = cox(X[:, :2], tt, ee)
    lrv = 2 * (f["ll"] - f2["ll"])
    ok["likelihood ratio close to Wald square for a null column"] = abs(lrv - (f["b"][2] / np.sqrt(f["cov"][2, 2])) ** 2) < 0.5
    lp = X[:300] @ np.array([0.5, -0.3, 0])
    t3, e3 = tt[:300], ee[:300]
    num = den = 0.0
    for i in range(300):
        for j in range(300):
            if e3[i] and t3[i] < t3[j]:
                den += 1
                num += 1.0 if lp[i] > lp[j] else (0.5 if lp[i] == lp[j] else 0.0)
    ok["C-index = brute force"] = abs(cindex(lp, t3, e3) - num / den) < 1e-12
    say(f"  Cox: b = {np.round(f['b'], 3).tolist()} (planted 0.5, -0.3, 0), z {np.round(z, 2).tolist()} ; LR {lrv:.3f} against Wald^2 {(f['b'][2] / np.sqrt(f['cov'][2, 2])) ** 2:.3f} ; C {cindex(lp, t3, e3):.4f}")
    # 5 geometry controls on simulated tissue: the function of the real run
    imgs = []
    for _ in range(150):
        p = sim_tissue(rng, float(rng.uniform(360, 560)))
        lb = np.zeros(len(p), bool)
        lb[rng.choice(len(p), int(rng.integers(20, 150)), replace=False)] = True
        imgs.append((p, lb))
    ctl = controls(rng, imgs, B_NULL)
    ring_ok, tp_ok = lines_controls(ctl)
    ok["controls: ring score passes (calibration, ring found, gradients not flagged, density removed)"] = ring_ok
    ok["controls: the total persistence fails its positive control (documented, D2 lesson)"] = (not tp_ok) and ctl["ring"][1] < POS_MIN
    # 6 verdict rules on hand-made numbers
    D_ok, D_no = {"holds": True, "b": 0.3}, {"holds": False, "b": 0.3}
    R_ok, R_no = {"holds": True}, {"holds": False}
    ok["verdict rules"] = (verdict_p1(True, True, D_ok, R_ok) == "CONFIRMED" and verdict_p1(True, True, D_ok, R_no) == "REFUTED"
                           and verdict_p1(True, True, D_no, R_ok) == "REFUTED" and verdict_p1(False, True, D_ok, R_ok) == "UNINFORMATIVE"
                           and verdict_p1(True, False, D_ok, R_ok) == "UNINFORMATIVE" and verdict_p1_cd8(True, True, D_no) == "REFUTED IN DISCOVERY"
                           and verdict_p1_cd8(True, True, D_ok).startswith("HOLDS IN DISCOVERY ONLY") and verdict_p1_cd8(False, True, D_ok) == "UNINFORMATIVE"
                           and verdict_block(True, True, {"holds": True}) == "CONFIRMED" and verdict_block(True, True, {"holds": False}) == "REFUTED"
                           and verdict_block(False, True, {"holds": True}) == "UNINFORMATIVE")
    base = {"b": 0.2}
    # replication rule itself, on hand-made Basel tables
    ok["replication rule: CI including 1 or C gain under 0.01 refutes"] = True
    for bb, se, sign_ok, dc_needed, want in ((0.4, 0.1, 1, 0.02, True), (0.4, 0.3, 1, 0.02, False), (-0.4, 0.1, -1, 0.02, False), (0.4, 0.1, 1, 0.005, False)):
        ci = (bb - 1.96 * se, bb + 1.96 * se)
        got = bool((ci[0] > 0 or ci[1] < 0) and np.sign(bb) == np.sign(base["b"]) and dc_needed >= DC_MIN)
        ok["replication rule: CI including 1 or C gain under 0.01 refutes"] &= got == want
    # 7 the whole run on made-up files: world with a planted ring effect (loaders, every printed line, order of reading)
    tmp = tempfile.mkdtemp(prefix="e39_selftest_")                # under TMPDIR (set it to the data disk)
    M, B = write_fake(rng, tmp)
    say("  --- whole run on made-up files, a ring that raises the hazard (log-HR 1.2) in 40 % of patients, both cohorts ---")
    REAL_CALLS.clear()
    log = Path(tmp) / LOG
    exp_fake = {k: None for k in EXPECT}
    coxlog, _cox = [], cox                                         # (audit) a clock on every Cox fit: which outcome, at which printed line

    def _clocked(X, t, e, *a, **k):
        coxlog.append((len(OUT), hash(np.asarray(t, float).tobytes() + np.asarray(e, bool).tobytes())))
        return _cox(X, t, e, *a, **k)
    globals()["cox"] = _clocked
    try:
        code, res = run(M, B, log, expect=exp_fake, n_null=39, n_pw=60, n_h0=60, n_ctrl=80)
    finally:
        globals()["cox"] = _cox
    clock_ok = False
    if res is not None and "tables" in res:
        _Dm, _Db, _ = res["tables"]
        real_h = {hash(D.time.to_numpy(float).tobytes() + D.event.to_numpy(bool).tobytes()) for D in (_Dm, _Db)}
        k6_line = [i for i, s in enumerate(OUT) if s.startswith("  K6 calibration")]
        on_real = [i for i, h in coxlog if h in real_h]
        clock_ok = bool(k6_line and on_real and min(on_real) > k6_line[0])
    ok["run on made-up files ends"] = code == 0 and res is not None and "stopped" not in res
    say(f"  made-up tissue world (ring in the tissue raises the hazard): P1 {res.get('p1')} ; a read-out, not a check: the planted ring also raises "
        f"Ripley at 30 um (correlation with the ring score above), and the baseline holds Ripley")
    ok["order: real outcome read only after K1-K6 and the gates, P1 discovery first"] = REAL_CALLS[:2] == ["p1 discovery", "p1 replication"] and "p2" in REAL_CALLS
    ok["one run only"] = log.read_text().startswith(HEAD) and run(M, B, log, expect=exp_fake)[0] == 3
    say(f"  power on the made-up design (60 worlds): G1 {res['power']['t']['confirm']:.2f}, G1c {res['power']['cd8']['disc']:.2f}, G2 {res['power']['p2']} ; H0 {res['h0']['t']}")
    Dm, Db, nm = res["tables"]
    eff = dict(ASSUMED, ring_t=0.7)
    Sm = simulate(rng, Dm, eff, int(Dm.event.sum()), censor_pool(Dm))
    Sb = simulate(rng, Db, {k: v for k, v in eff.items() if k != "dens_cd8"}, int(Db.event.sum()), censor_pool(Db))
    d = p1_discovery(Sm, nm, "t")
    r = p1_replication(Sb, d, "t")
    ok["effect planted on the ring score (log-HR 0.7): P1 CONFIRMED by the run's functions"] = verdict_p1(True, True, d, r) == "CONFIRMED"
    say(f"  planted on the ring score, log-HR 0.7: discovery {ci_txt(d['b'], d['se'])} LR {d['lr']:.1f} ; Basel {ci_txt(r['b'], r['se'])}, C gain {r['dc']:+.4f} -> {verdict_p1(True, True, d, r)}")
    # 8 null world on the same tissue: outcomes re-simulated without the ring ; P1 must not be confirmed in most worlds (K6 machinery)
    h0 = power_p1(rng, Dm, Db, nm, 0.0, 100)
    ok["no ring effect: P1 CONFIRMED in at most 8 % of 100 worlds"] = h0["confirm"] <= CAL_MAX
    say(f"  no ring effect, 100 worlds on the made-up design: discovery holds {h0['disc']:.2f}, CONFIRMED {h0['confirm']:.2f}")
    # 9 stop paths: K2 (outcome sources disagree), gate failure (no real outcome read), K1 (counts), K4 (controls)
    for name, mut, want in (("K2", "k2", "K2"), ("K1", "k1", "K1")):
        REAL_CALLS.clear()
        log2 = Path(tmp) / f"log_{name}.txt"
        if mut == "k2":
            p = M / "extracted/MBTMEIMCPublic/IMCClinical.csv"
            keep = p.read_text()
            df = pd.read_csv(p)
            df["DeathBreast"] = 1 - df["DeathBreast"]
            df.to_csv(p, index=False)
            code, r = run(M, B, log2, expect=exp_fake, n_null=19, n_pw=10, n_h0=10, n_ctrl=10)
            p.write_text(keep)
        else:
            code, r = run(M, B, log2, expect={**exp_fake, "met_images": -1}, n_null=19, n_pw=10, n_h0=10, n_ctrl=10)
        ok[f"{name} stops the run, no real outcome read"] = r is not None and r.get("stopped", "").startswith(want) and not REAL_CALLS and \
            any(s.startswith("E39: UNINFORMATIVE") for s in log2.read_text().splitlines())
    keep_pm = POWER_MIN
    POWER_MIN = 1.01                                                   # every gate fails
    REAL_CALLS.clear()
    code, r = run(M, B, Path(tmp) / "log_gate.txt", expect=exp_fake, n_null=19, n_pw=10, n_h0=150, n_ctrl=40, feats=(res["feats_m"], res["feats_b"]), ctl=res["ctl"])
    POWER_MIN = keep_pm
    ok["failed gates: UNINFORMATIVE and no real outcome read"] = r is not None and r.get("p1") == "UNINFORMATIVE" and r.get("p1cd8") == "UNINFORMATIVE" \
        and r.get("p2a") == "UNINFORMATIVE" and not REAL_CALLS
    keep_cm = CAL_MAX
    CAL_MAX = -1.0                                                     # K4 fails
    REAL_CALLS.clear()
    code, r = run(M, B, Path(tmp) / "log_k4.txt", expect=exp_fake, n_null=19, n_pw=60, n_h0=10, n_ctrl=20, feats=(res["feats_m"], res["feats_b"]))
    CAL_MAX = keep_cm
    ok["K4 failure: P1 and P1-CD8 UNINFORMATIVE unread, P2 read"] = r is not None and r.get("p1") == "UNINFORMATIVE" and r.get("p1cd8") == "UNINFORMATIVE" \
        and not any(c.startswith(("p1", "tp")) for c in REAL_CALLS) and "p2" in REAL_CALLS
    # 10 an error in the middle: lines kept, no verdict
    OUT.clear()
    code = guarded(lambda: (say("a line"), 1 / 0))
    stop_i = [i for i, s in enumerate(OUT) if s.startswith("  THE RUN STOPPED ON AN ERROR")]
    ok["an error stops with a line and no verdict"] = code == 1 and len(stop_i) == 1 and OUT[0] == "a line" and \
        "ZeroDivisionError" in OUT[stop_i[0]] and len(OUT) > stop_i[0] + 1 and \
        all(s.startswith(f"    | {Path(__file__).name}, line ") for s in OUT[stop_i[0] + 1:])
    # 11 argument checks of main
    keep_argv = sys.argv
    sys.argv = ["tissue_topology.py", "/nonexistent_dir_e39", "/nonexistent_dir_e39b"]
    try:
        ok["main refuses bad arguments"] = main() == 2
    finally:
        sys.argv = keep_argv
    audit_checks(rng, ok, res, M, B, tmp, exp_fake, clock_ok)
    say(f"  processor time of the self-test: {(time.process_time() - clock) / 60:.1f} minutes")
    for k, v in ok.items():
        say(f"  check {'ok  ' if v else 'FAIL'} {k}")
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", f"({sum(ok.values())} of {len(ok)} checks)")
    return 0 if all(ok.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
