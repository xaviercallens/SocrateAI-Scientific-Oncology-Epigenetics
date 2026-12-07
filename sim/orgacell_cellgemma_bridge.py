#!/usr/bin/env python3
"""First OrgaCell x CellGemma x OrgaGemma loop on liver-metastasis Visium (Zenodo 18306028).

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.
Rules: protocol/ORGACELL-CELLGEMMA-BRIDGE-PREREG.md (f6cbfb7), committed before any download.
Plumbing and rival-structure test; a null result is the expected one (K562 signatures, liver tissue).

    python3 -I -B sim/orgacell_cellgemma_bridge.py --selftest
    python3 -I -B sim/orgacell_cellgemma_bridge.py --run DATA_DIR BANK.npz OUT_DIR
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VENDOR = os.path.join(HERE, "vendor_orgacell", "spatial_pipeline_spec.py")
VENDOR_SHA = "e1cfe90ff6b37690d4dd71e637f5ed67e923dbbd64ad73548381927866642ab4"
BANK_SHA = "cd5c4ba4f423c834e3fe23e4bf3608f3e8b1eccdb7675b10dc5700cd7d1d7a6b"
SECTIONS = ["A_0069226", "B_0069229"]
MD5 = {"A_0069226_matrix.mtx.gz": "44d6ea2c8c984be8021cac14c73c6306",
       "A_0069226_features.tsv.gz": "5eccd2ec6ff85c3b72fbabfddd6dbf55",
       "A_0069226_barcodes.tsv.gz": "91413f38240c8d4d34bbc2698ce38d83",
       "A_0069226_tissue_positions.csv": "3cdeb158c76ee23af10da745f168bb2b",
       "B_0069229_matrix.mtx.gz": "87ee355fd84e75674fde462cdd16cfa5",
       "B_0069229_features.tsv.gz": "fbb007289173fefc6d597a375825aa9c",
       "B_0069229_barcodes.tsv.gz": "ee612cc0e1c618cc8a590b0c88e71667",
       "B_0069229_tissue_positions.csv": "f9818137f0000eee127c2de63dd7d50a"}
TARGETS = ["ALB", "ERBB2", "CD8A"]
K_NN, STEP, N_HVG = 6, 0.5, 50
ALPHAS = np.logspace(-2, 4, 13)
ARMS = ["NoModel_SourceMean", "kNNLaplacianSmooth_HVG50_Ridge", "Spot_HVG50_Ridge",
        "Spot_plus_kNNLaplacian_HVG50_Ridge", "Spot_kNN_plus_RandomSig180_Ridge",
        "Spot_kNN_plus_ReplogleObsSig180_Ridge", "Spot_kNN_plus_CellGemmaSig180_Ridge"]
CONTRASTS = [("Spot_kNN_plus_CellGemmaSig180_Ridge", "Spot_kNN_plus_RandomSig180_Ridge"),
             ("Spot_kNN_plus_CellGemmaSig180_Ridge", "Spot_kNN_plus_ReplogleObsSig180_Ridge"),
             ("Spot_kNN_plus_ReplogleObsSig180_Ridge", "Spot_kNN_plus_RandomSig180_Ridge"),
             ("Spot_plus_kNNLaplacian_HVG50_Ridge", "Spot_HVG50_Ridge"),
             ("kNNLaplacianSmooth_HVG50_Ridge", "Spot_HVG50_Ridge")]


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


# ---------- spatial graph (numpy equal of the vendored OrgaCell reference) ----------
def knn_adjacency(coords, k=K_NN):
    """Union kNN, Gaussian weights with sigma = median kNN distance, ties broken by index."""
    c = np.asarray(coords, float)
    n = len(c)
    d2 = ((c[:, None, :] - c[None, :, :]) ** 2).sum(-1)
    np.fill_diagonal(d2, np.inf)
    idx = np.arange(n)
    A = np.zeros((n, n))
    dists = []
    nbrs = []
    for i in range(n):
        order = np.lexsort((idx, d2[i]))[:k]
        nbrs.append(order)
        dists.extend(np.sqrt(d2[i, order]))
    sigma = float(np.median(dists))
    sigma = sigma if sigma > 1e-12 else 1.0
    for i in range(n):
        w = np.maximum(1e-300, np.exp(-d2[i, nbrs[i]] / (2 * sigma * sigma)))
        A[i, nbrs[i]] = np.maximum(A[i, nbrs[i]], w)
    return np.maximum(A, A.T)


def laplacian_smooth(A, X, step=STEP):
    """Columns of X smoothed as OrgaCell's normalized_laplacian_smoothing: x - step * L_sym x."""
    deg = A.sum(1)
    inv = np.where(deg > 1e-15, 1 / np.sqrt(np.maximum(deg, 1e-300)), 0.0)
    LX = X - inv[:, None] * (A @ (inv[:, None] * X))
    LX[deg <= 1e-15] = 0.0
    return X - step * LX


# ---------- ridge with 5-fold CV, numpy ----------
def _fit(X, y, a):
    p = X.shape[1]
    return np.linalg.solve(X.T @ X + a * np.eye(p), X.T @ y)


def ridge_cv_predict(Xs, ys, Xd):
    mu_x, mu_y = Xs.mean(0), ys.mean()
    Xc, yc = Xs - mu_x, ys - mu_y
    fold = np.arange(len(ys)) % 5
    mse = []
    for a in ALPHAS:
        e = 0.0
        for f in range(5):
            tr, te = fold != f, fold == f
            mx, my = Xc[tr].mean(0), yc[tr].mean()
            b = _fit(Xc[tr] - mx, yc[tr] - my, a)
            e += (((Xc[te] - mx) @ b + my - yc[te]) ** 2).sum()
        mse.append(e)
    a = float(ALPHAS[int(np.argmin(mse))])
    b = _fit(Xc, yc, a)
    return (Xd - mu_x) @ b + mu_y, a


def r2(y, p):
    return float(1 - ((y - p) ** 2).sum() / max(((y - y.mean()) ** 2).sum(), 1e-300))


def spearman(y, p):
    ry, rp = np.argsort(np.argsort(y)).astype(float), np.argsort(np.argsort(p)).astype(float)
    # average ranks for ties
    for v, r in ((y, ry), (p, rp)):
        _, inv, cnt = np.unique(v, return_inverse=True, return_counts=True)
        sums = np.bincount(inv, weights=r)
        r[:] = (sums / cnt)[inv]
    ry, rp = ry - ry.mean(), rp - rp.mean()
    den = np.sqrt((ry @ ry) * (rp @ rp))
    return float(ry @ rp / den) if den > 0 else 0.0


def zscore(X):
    sd = X.std(0)
    return (X - X.mean(0)) / np.where(sd > 0, sd, 1.0)


# ---------- data ----------
def read_section(data_dir, s):
    import scipy.io
    feats = [l.rstrip("\n").split("\t") for l in gzip.open(os.path.join(data_dir, f"{s}_features.tsv.gz"), "rt")]
    bcs = [l.strip() for l in gzip.open(os.path.join(data_dir, f"{s}_barcodes.tsv.gz"), "rt")]
    M = scipy.io.mmread(gzip.open(os.path.join(data_dir, f"{s}_matrix.mtx.gz"))).tocsc()  # genes x spots
    pos = {}
    with open(os.path.join(data_dir, f"{s}_tissue_positions.csv")) as fh:
        rd = csv.reader(fh)
        for row in rd:
            if not row or row[0] == "barcode":
                continue
            pos[row[0]] = (int(row[1]), int(row[2]), int(row[3]))  # in_tissue, array_row, array_col
    keep = [j for j, b in enumerate(bcs) if b in pos and pos[b][0] == 1]
    M = M[:, keep]
    sym = [f[1] if len(f) > 1 else f[0] for f in feats]
    gene_expr = [i for i, f in enumerate(feats) if len(f) < 3 or f[2] == "Gene Expression"]
    M = M[gene_expr]
    sym = [sym[i] for i in gene_expr]
    tot = np.asarray(M.sum(0)).ravel()
    X = np.log1p(np.asarray((M.multiply(1e4 / np.maximum(tot, 1))).todense()).T)  # spots x genes
    # collapse duplicate symbols by keeping the first
    first = {}
    for i, g in enumerate(sym):
        first.setdefault(g, i)
    cols = sorted(first.values())
    coords = np.array([[pos[bcs[j]][1], pos[bcs[j]][2]] for j in keep], float)
    return X[:, cols], [sym[i] for i in cols], coords


def signature_matrix(bank, kind, seed_base=20261207):
    sys.path.insert(0, HERE)
    import cellgemma_signature_bank as sb
    syms = list(bank["symbols"])
    W = []
    for i, g in enumerate(syms):
        if kind == "cellgemma":
            W.append(sb.prediction(bank, g, 3))
        elif kind == "observed":
            W.append(bank["observed_delta"][i].astype(float))
        elif kind == "random":
            w = sb.prediction(bank, g, 3)
            W.append(np.random.default_rng(seed_base + i).permutation(w))
    return np.array(W), syms


def sig_scores(Z, genes, sig_W, sig_genes, target):
    """Z: spots x genes (within-section z). sig over sig_genes. Target removed."""
    gi = {g: i for i, g in enumerate(genes)}
    shared = [(gi[g], j) for j, g in enumerate(sig_genes) if g in gi and g != target]
    a, b = np.array([x for x, _ in shared]), np.array([y for _, y in shared])
    W = sig_W[:, b]
    W = W / np.maximum(np.linalg.norm(W, axis=1, keepdims=True), 1e-300)
    return Z[:, a] @ W.T, len(shared)


def features(sec, target, hvg, sigs):
    X, genes, A = sec["X"], sec["genes"], sec["A"]
    gi = {g: i for i, g in enumerate(genes)}
    H = zscore(X[:, [gi[g] for g in hvg]])
    L = zscore(laplacian_smooth(A, H))
    out = {"kNNLaplacianSmooth_HVG50_Ridge": L, "Spot_HVG50_Ridge": H,
           "Spot_plus_kNNLaplacian_HVG50_Ridge": np.hstack([H, L])}
    Z = zscore(X)
    for kind, arm in (("random", "Spot_kNN_plus_RandomSig180_Ridge"),
                      ("observed", "Spot_kNN_plus_ReplogleObsSig180_Ridge"),
                      ("cellgemma", "Spot_kNN_plus_CellGemmaSig180_Ridge")):
        S, n_shared = sig_scores(Z, genes, sigs[kind][0], sigs["genes"], target)
        out[arm] = np.hstack([H, L, zscore(S)])
        out["_n_shared"] = n_shared
        out["_scores_" + kind] = S
    return out


def run_cell(src, dst, target, sigs):
    ys = src["X"][:, src["genes"].index(target)]
    yd = dst["X"][:, dst["genes"].index(target)]
    shared = sorted(set(src["genes"]) & set(dst["genes"]) - {target})
    var = src["X"][:, [src["genes"].index(g) for g in shared]].var(0)
    hvg = [shared[i] for i in np.argsort(-var, kind="stable")[:N_HVG]]
    fs, fd = features(src, target, hvg, sigs), features(dst, target, hvg, sigs)
    res, preds = {}, {}
    for arm in ARMS:
        if arm == "NoModel_SourceMean":
            p, a = np.full_like(yd, ys.mean()), None
        else:
            p, a = ridge_cv_predict(fs[arm], ys, fd[arm])
        res[arm] = {"r2": r2(yd, p), "spearman": spearman(yd, p), "alpha": a}
        preds[arm] = p.astype(np.float32)
    return res, preds, hvg, fs["_n_shared"]


def contrasts(cells, metric):
    out = {}
    for a, b in CONTRASTS:
        d = {c: cells[c][a][metric] - cells[c][b][metric] for c in cells}
        v = np.array(list(d.values()))
        worst = min(d, key=d.get)
        out[f"{a} - {b}"] = {"mean": float(v.mean()), "median": float(np.median(v)),
                             "wins": int((v > 0).sum()), "complement": int((v <= 0).sum()),
                             "n": len(v), "worst_cell": worst, "worst_delta": float(d[worst])}
    return out


def reading(cells):
    a, b = CONTRASTS[0]
    v = np.array([cells[c][a]["r2"] - cells[c][b]["r2"] for c in cells])
    ok = (v > 0).sum() >= 5 and v.mean() > 0
    return ("CellGemma signatures carry information beyond their gene content (pre-registered reading)"
            if ok else "no evidence of transfer (the expected outcome)")


def run(data_dir, bank_path, out_dir):
    if sha256(VENDOR) != VENDOR_SHA:
        raise SystemExit("vendored OrgaCell file sha mismatch")
    if sha256(bank_path) != BANK_SHA:
        raise SystemExit("signature bank sha mismatch")
    bad = {f: md5(os.path.join(data_dir, f)) for f in MD5 if md5(os.path.join(data_dir, f)) != MD5[f]}
    if bad:
        raise SystemExit(f"MD5 mismatch {bad}")
    sys.path.insert(0, HERE)
    import cellgemma_signature_bank as sb
    import orgagemma_v2 as og
    bank = sb.load(bank_path)
    genes_scored = list(bank["decoder_genes"][bank["scored_gene_index"]])
    sigs = {"genes": genes_scored}
    for kind in ("cellgemma", "observed", "random"):
        sigs[kind] = signature_matrix(bank, kind)
    secs = {}
    for s in SECTIONS:
        X, genes, coords = read_section(data_dir, s)
        secs[s] = {"X": X, "genes": genes, "coords": coords, "A": knn_adjacency(coords)}
    os.makedirs(out_dir, exist_ok=True)
    cells, store, meta = {}, {}, {}
    for t in TARGETS:
        for s, d in ((SECTIONS[0], SECTIONS[1]), (SECTIONS[1], SECTIONS[0])):
            key = f"{t}:{s}->{d}"
            res, preds, hvg, n_shared = run_cell(secs[s], secs[d], t, sigs)
            cells[key] = res
            meta[key] = {"hvg50": hvg, "signature_genes_shared": n_shared,
                         "dst_nonzero_share": float((secs[d]["X"][:, secs[d]["genes"].index(t)] > 0).mean())}
            for arm, p in preds.items():
                store[f"pred|{key}|{arm}"] = p
    for s in SECTIONS:
        store[f"coords|{s}"] = secs[s]["coords"]
        store[f"knn_adj_nnz_rows|{s}"] = (secs[s]["A"] > 0).sum(1)
        Z = zscore(secs[s]["X"])
        for kind in ("cellgemma", "observed", "random"):
            store[f"sigscores|{s}|{kind}"] = sig_scores(Z, secs[s]["genes"], sigs[kind][0],
                                                       sigs["genes"], None)[0].astype(np.float32)
    npz = os.path.join(out_dir, "bridge_intermediate.npz")
    np.savez_compressed(npz, **store)
    breast = og.rows().get("Breast")
    result = {
        "label": "real public Visium BCLM; CellGemma = MODEL PREDICTION (K562, probably in training); "
                 "descriptive only, 6 cells, sign floor 1/64",
        "rules": "protocol/ORGACELL-CELLGEMMA-BRIDGE-PREREG.md (f6cbfb7)",
        "spots": {s: int(secs[s]["X"].shape[0]) for s in SECTIONS},
        "genes": {s: len(secs[s]["genes"]) for s in SECTIONS},
        "cells": cells, "cell_meta": meta,
        "contrasts_r2": contrasts(cells, "r2"), "contrasts_spearman": contrasts(cells, "spearman"),
        "reading": reading(cells),
        "orgagemma_v2_annotation": {"Breast_to_Liver_Met": None if breast is None else float(breast[0]),
                                    "note": "annotation only; both sections are already liver metastases"},
        "intermediate_npz": npz, "intermediate_sha256": sha256(npz),
        "intermediate_keys": sorted(store)[:12] + ["..."], "n_intermediate_arrays": len(store),
    }
    json.dump(result, open(os.path.join(out_dir, "bridge_result.json"), "w"), indent=1)
    return result


# ---------- self-test ----------
def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    ck("vendored OrgaCell file sha256 matches aea878f", sha256(VENDOR) == VENDOR_SHA)
    import importlib.util
    spec = importlib.util.spec_from_file_location("orgacell_ref", VENDOR)
    ref = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ref)
    rng = np.random.default_rng(0)
    coords = np.c_[rng.integers(0, 8, 30), rng.integers(0, 8, 30)].astype(float)  # many ties
    adj_ref, _ = ref.build_spatial_knn_graph(coords.tolist(), k=K_NN)
    A = knn_adjacency(coords)
    ck("numpy kNN graph equals the OrgaCell reference (ties by index)", np.allclose(A, np.array(adj_ref)),
       np.abs(A - np.array(adj_ref)).max())
    x = rng.normal(size=30)
    sm = ref.normalized_laplacian_smoothing(adj_ref, x.tolist(), step=STEP)["smoothed"]
    ck("numpy Laplacian smoothing equals the reference", np.allclose(laplacian_smooth(A, x[:, None])[:, 0], sm))
    # ridge recovers a planted linear signal and beats the mean
    Xs, Xd = rng.normal(size=(400, 5)), rng.normal(size=(300, 5))
    beta = np.array([1.0, -0.5, 0, 0, 0.2])
    ys, yd = Xs @ beta + 0.1 * rng.normal(size=400), Xd @ beta + 0.1 * rng.normal(size=300)
    p, a = ridge_cv_predict(Xs, ys, Xd)
    ck("ridge CV recovers a planted signal (R2 > 0.95)", r2(yd, p) > 0.95, r2(yd, p))
    ck("mean predictor has R2 <= 0 on the destination", r2(yd, np.full_like(yd, ys.mean())) <= 0.0)
    ck("spearman with ties matches a rank-correlation identity", abs(spearman(np.r_[1, 2, 2, 3.], np.r_[1, 2, 3, 4.]) - 0.9486833) < 1e-6)
    # signature score removes the target and normalises weights
    Z = rng.normal(size=(10, 4))
    S, n = sig_scores(Z, ["T", "a", "b", "c"], np.array([[5.0, 1, 0, 0]]), ["T", "a", "b", "c"], "T")
    ck("target removed from signatures; weights normalised", n == 3 and np.allclose(S[:, 0], Z[:, 1]))
    # leakage: destination target never used in features
    sec = lambda seed: {"X": np.abs(np.random.default_rng(seed).normal(size=(60, 70))),
                        "genes": [f"g{i}" for i in range(69)] + ["ALB"],
                        "A": knn_adjacency(np.random.default_rng(seed).normal(size=(60, 2)))}
    sg = {"genes": [f"g{i}" for i in range(69)] + ["ALB"],
          "cellgemma": (rng.normal(size=(4, 70)), None), "observed": (rng.normal(size=(4, 70)), None),
          "random": (rng.normal(size=(4, 70)), None)}
    s, d = sec(1), sec(2)
    r1, _, hvg, _ = run_cell(s, d, "ALB", sg)
    d2 = {**d, "X": d["X"].copy()}
    d2["X"][:, -1] = 0.0
    fd1 = features(d, "ALB", hvg, sg)
    fd2 = features(d2, "ALB", hvg, sg)
    ck("changing the destination target leaves every destination feature unchanged",
       all(np.allclose(fd1[a], fd2[a]) for a in ARMS[1:]) and "ALB" not in hvg)
    # contrasts and reading
    fake = {f"c{i}": {a: {"r2": (0.1 if a == CONTRASTS[0][0] else 0.0), "spearman": 0.0} for a in ARMS} for i in range(6)}
    ck("reading fires only with >= 5/6 wins and a positive mean", reading(fake).startswith("CellGemma"))
    fake["c0"][CONTRASTS[0][0]]["r2"] = -0.1
    fake["c1"][CONTRASTS[0][0]]["r2"] = -0.1
    ck("4/6 wins gives no evidence", reading(fake).startswith("no evidence"))
    print(f"\nBRIDGE SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    if sys.argv[1:2] == ["--run"]:
        r = run(*sys.argv[2:5])
        print(json.dumps({k: r[k] for k in ("spots", "genes", "reading", "contrasts_r2",
                                            "orgagemma_v2_annotation")}, indent=1))
        for c, v in r["cells"].items():
            print(c, " ".join(f"{a.split('_Ridge')[0][-22:]}={v[a]['r2']:+.3f}" for a in ARMS))
        sys.exit(0)
    print(__doc__)
