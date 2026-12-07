#!/usr/bin/env python3
"""Tissue-matched signature test (OrgaCell x CellGemma loops 3+).

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.

Question: do knockdown signatures from a cell line help predict a gene's spatial pattern across
tissue sections MORE than gene-relabelled copies of the same signatures, and more so when the
cell line matches the tissue?

Differences from loops 1-2 (sim/orgacell_cellgemma_bridge*.py):
  - Null sets relabel genes with ONE permutation per set, applied to every signature of the set.
    This keeps the set's correlation structure (its Gram matrix) and weight distributions and
    removes only gene identity. Loops 1-2 permuted each signature independently, which gave the
    random sets more independent directions than the real set: a dimensionality advantage.
  - Targets are chosen by a rule (top-K variance genes of the source section), not by hand.
  - One exact permutation p-value per (signature source, tissue), from N_RANDOM relabelled sets.

    python3 -I -B sim/orgacell_tissue_match.py --selftest
"""
from __future__ import annotations

import os
import sys
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgacell_cellgemma_bridge as b1  # noqa: E402

K_TARGETS = 10
N_RANDOM = 99
N_HVG = 50
ALPHA = 0.05
SEED_BASE = 20261208
ALPHAS = b1.ALPHAS


# ---------- ridge with the same CV rule as loop 1, through one eigendecomposition per fold ----------
def _path(Xc, yc):
    w, V = np.linalg.eigh(Xc.T @ Xc)
    q = V.T @ (Xc.T @ yc)
    return lambda a: V @ (q / (np.maximum(w, 0.0) + a))


def ridge_cv_predict(Xs, ys, Xd):
    mu_x, mu_y = Xs.mean(0), ys.mean()
    Xc, yc = Xs - mu_x, ys - mu_y
    fold = np.arange(len(ys)) % 5
    sse = np.zeros(len(ALPHAS))
    for f in range(5):
        tr, te = fold != f, fold == f
        mx, my = Xc[tr].mean(0), yc[tr].mean()
        beta = _path(Xc[tr] - mx, yc[tr] - my)
        Xte, yte = Xc[te] - mx, yc[te] - my
        for i, a in enumerate(ALPHAS):
            sse[i] += ((Xte @ beta(a) - yte) ** 2).sum()
    a = float(ALPHAS[int(np.argmin(sse))])
    return (Xd - mu_x) @ _path(Xc, yc)(a) + mu_y, a


# ---------- null sets ----------
def relabelled_sets(W, n=N_RANDOM, seed=SEED_BASE):
    """n copies of W with genes relabelled: one permutation of the gene axis per set."""
    g = W.shape[1]
    return [W[:, np.random.default_rng(seed + j).permutation(g)] for j in range(n)]


def zt(y):
    sd = y.std()
    return (y - y.mean()) / (sd if sd > 0 else 1.0)


# ---------- reading 10x Visium filtered matrices (gzipped MatrixMarket) ----------
MIN_UMI = 100          # spots under tissue with fewer counts are dropped (fixed before any fit)


def read_visium(data_dir, prefix, min_umi=MIN_UMI):
    """Spots under tissue with >= min_umi counts; log1p of counts per 10,000; symbols in upper case.

    Files: {prefix}_barcodes.tsv.gz, _features.tsv.gz, _matrix.mtx.gz and _tissue_positions.csv
    (gzipped or not, with or without a header). Duplicate symbols: the first is kept, as in loop 1.
    Returns X (spots x genes), genes, coords (array row, array col), and the counts read.
    """
    import csv
    import gzip
    import scipy.io

    def op(name):
        path = os.path.join(data_dir, f"{prefix}_{name}")
        return gzip.open(path + ".gz", "rt") if os.path.exists(path + ".gz") else open(path)

    with op("features.tsv") as fh:
        feats = [l.rstrip("\n").split("\t") for l in fh]
    with op("barcodes.tsv") as fh:
        bcs = [l.strip() for l in fh]
    with gzip.open(os.path.join(data_dir, f"{prefix}_matrix.mtx.gz")) as fh:
        M = scipy.io.mmread(fh).tocsc()                        # genes x spots
    if M.shape != (len(feats), len(bcs)):
        raise ValueError(f"matrix {M.shape} does not match {len(feats)} features x {len(bcs)} barcodes")
    pos = {}
    with op("tissue_positions.csv") as fh:
        for row in csv.reader(fh):
            if row and row[0] != "barcode":
                pos[row[0]] = (int(row[1]), int(row[2]), int(row[3]))   # in_tissue, array_row, array_col
    rows = [i for i, f in enumerate(feats) if len(f) < 3 or f[2] == "Gene Expression"]
    M = M[rows]
    sym = [(feats[i][1] if len(feats[i]) > 1 else feats[i][0]).upper() for i in rows]
    tot = np.asarray(M.sum(0)).ravel()
    under = [j for j, b in enumerate(bcs) if b in pos and pos[b][0] == 1]
    keep = [j for j in under if tot[j] >= min_umi]
    first = {}
    for i, g in enumerate(sym):
        first.setdefault(g, i)
    cols = sorted(first.values())
    Mk = M[:, keep][cols]
    X = np.log1p(np.asarray(Mk.multiply(1e4 / tot[keep]).todense()).T)
    coords = np.array([[pos[bcs[j]][1], pos[bcs[j]][2]] for j in keep], float)
    info = {"barcodes": len(bcs), "under_tissue": len(under), "kept": len(keep), "genes": len(cols),
            "median_umi_kept": float(np.median(tot[keep])) if keep else 0.0,
            "median_genes_kept": float(np.median(np.asarray((Mk > 0).sum(0)).ravel())) if keep else 0.0}
    return X, [sym[i] for i in cols], coords, info


# ---------- sections ----------
def prep_section(name, X, genes, coords):
    X = np.asarray(X, np.float64)
    return {"name": name, "X": X, "genes": list(genes), "gi": {g: i for i, g in enumerate(genes)},
            "A": b1.knn_adjacency(coords), "Z": b1.zscore(X).astype(np.float32)}


def choose_targets(src, dst, k=K_TARGETS):
    """Top-k variance genes of the SOURCE section, among genes in both sections, no MT- genes."""
    shared = sorted(g for g in set(src["genes"]) & set(dst["genes"]) if not g.upper().startswith("MT-"))
    var = src["X"][:, [src["gi"][g] for g in shared]].var(0)
    order = np.argsort(-var, kind="stable")
    return [shared[i] for i in order[:k]], [shared[i] for i in order]


def set_index(g, n=N_RANDOM, seed=SEED_BASE):
    """Gene index of every set: entry 0 is the identity (the real set), entry j + 1 is the
    permutation that relabelled_sets uses for null set j."""
    return [np.arange(g)] + [np.random.default_rng(seed + j).permutation(g) for j in range(n)]


def projections(sec, sig_genes, W, n_random=0, seed=SEED_BASE):
    """Per set: unnormalised projection P (spots x signatures), gene index, squared norms.

    The relabelled matrices are never stored: set j is W[:, idx_j]. Keeping 200 full copies per
    section cost about 5 GB per simulated world and exhausted the machine's memory (2026-12-07).
    """
    pairs = [(sec["gi"][g], j) for j, g in enumerate(sig_genes) if g in sec["gi"]]
    a = np.array([p for p, _ in pairs])
    b = np.array([q for _, q in pairs])
    Za = sec["Z"][:, a]
    W32 = np.asarray(W, np.float32)
    out = []
    for idx in set_index(W32.shape[1], n_random, seed):
        cols = idx[b].astype(np.int32)
        Wb = W32[:, cols]
        out.append((Za @ Wb.T, cols, (Wb.astype(np.float64) ** 2).sum(1)))
    return {"pos": {sig_genes[q]: i for i, q in enumerate(b)}, "a": a, "W": W32, "sets": out}


def scores_without_target(sec, proj, j, target):
    """Signature scores of set j with the target gene removed from every signature."""
    P, cols, n2 = proj["sets"][j]
    P = P.astype(np.float64)
    i = proj["pos"].get(target)
    if i is not None:
        w = proj["W"][:, cols[i]].astype(np.float64)
        P = P - np.outer(sec["Z"][:, proj["a"][i]].astype(np.float64), w)
        n2 = n2 - w ** 2
    return b1.zscore(P / np.sqrt(np.maximum(n2, 1e-300)))


# ---------- one cell = (source section, destination section, target gene) ----------
_G = {}


def _cell(args):
    si, di, target, ranked = args
    src, dst = _G["secs"][si], _G["secs"][di]
    ys = zt(src["X"][:, src["gi"][target]])
    yd = zt(dst["X"][:, dst["gi"][target]])            # used only to score
    hvg = [g for g in ranked if g != target][:N_HVG]
    blocks = []
    for sec in (src, dst):
        H = b1.zscore(sec["X"][:, [sec["gi"][g] for g in hvg]])
        blocks.append(np.hstack([H, b1.zscore(b1.laplacian_smooth(sec["A"], H))]))
    Bs, Bd = blocks
    if _G.get("extra"):                                # optional extra baseline block (loop 5: gene modules)
        Bs = np.hstack([Bs, scores_without_target(src, _G["extra"][si], 0, target)])
        Bd = np.hstack([Bd, scores_without_target(dst, _G["extra"][di], 0, target)])
    base = b1.r2(yd, ridge_cv_predict(Bs, ys, Bd)[0])
    out = {"cell": f"{target}:{src['name']}->{dst['name']}", "base_r2z": base, "gain": {}}
    for name in _G["proj"][si]:
        ps, pd = _G["proj"][si][name], _G["proj"][di][name]
        gains = []
        for j in range(len(ps["sets"])):
            Fs = np.hstack([Bs, scores_without_target(src, ps, j, target)])
            Fd = np.hstack([Bd, scores_without_target(dst, pd, j, target)])
            gains.append(b1.r2(yd, ridge_cv_predict(Fs, ys, Fd)[0]) - base)
        out["gain"][name] = gains                      # index 0 = real set, 1.. = relabelled sets
    return out


def summarise(cells, name):
    G = np.array([c["gain"][name] for c in cells]).mean(0)      # mean over cells, per set
    real, rnd = float(G[0]), G[1:]
    p = float((1 + (rnd >= real).sum()) / (1 + len(rnd)))
    sd = float(rnd.std(ddof=1)) if len(rnd) > 1 else float("nan")
    per_cell = np.array([c["gain"][name][0] - np.median(c["gain"][name][1:]) for c in cells])
    return {"mean_gain_real": real, "mean_gain_null_mean": float(rnd.mean()), "null_sd": sd,
            "z": float((real - rnd.mean()) / sd) if sd > 0 else float("nan"), "p_perm": p,
            "n_null_sets": int(len(rnd)), "n_cells": len(cells),
            "cells_real_above_null_median": int((per_cell > 0).sum()),
            "reading": ("signatures carry gene-specific information here" if p <= ALPHA
                        else "no evidence beyond gene-relabelled signatures")}


def run_tissue(secs, sources, k=K_TARGETS, n_random=N_RANDOM, seed=SEED_BASE, workers=7, pairs=None,
               extra_baseline=None):
    """secs: list from prep_section. sources: {name: (W, sig_genes)}. Returns cells and summaries.

    extra_baseline: optional (M, genes). The scores of the rows of M (target gene removed) join the
    baseline features of every cell, for the real set and its copies alike. None changes nothing."""
    proj = []
    for sec in secs:
        proj.append({name: projections(sec, sg, W, n_random, seed) for name, (W, sg) in sources.items()})
    extra = [projections(sec, extra_baseline[1], extra_baseline[0]) for sec in secs] if extra_baseline else None
    _G.update(secs=secs, proj=proj, extra=extra)
    pairs = pairs or [(0, 1), (1, 0)]
    jobs, targets = [], {}
    for si, di in pairs:
        tg, ranked = choose_targets(secs[si], secs[di], k)
        targets[f"{secs[si]['name']}->{secs[di]['name']}"] = tg
        jobs += [(si, di, t, ranked) for t in tg]
    if workers > 1:
        with Pool(workers) as pool:
            cells = pool.map(_cell, jobs)
    else:
        cells = [_cell(j) for j in jobs]
    _G.clear()                                         # do not keep a finished tissue in memory
    return {"targets": targets, "cells": cells,
            "summary": {name: summarise(cells, name) for name in sources}}


# ---------- self-test ----------
def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    rng = np.random.default_rng(0)
    Xs, Xd = rng.normal(size=(300, 40)), rng.normal(size=(200, 40))
    ys = Xs[:, 0] - 0.5 * Xs[:, 3] + 0.3 * rng.normal(size=300)
    p_fast, a_fast = ridge_cv_predict(Xs, ys, Xd)
    p_ref, a_ref = b1.ridge_cv_predict(Xs, ys, Xd)
    ck("fast ridge CV equals loop 1's ridge CV (same alpha, same predictions)",
       a_fast == a_ref and np.allclose(p_fast, p_ref, atol=1e-8), (a_fast, a_ref))
    W = rng.normal(size=(6, 30)) + rng.normal(size=(1, 30))       # correlated signatures
    R = relabelled_sets(W, 5)
    ck("relabelled sets keep the Gram matrix and weight distributions; only genes move",
       all(np.allclose(r @ r.T, W @ W.T) for r in R) and not np.allclose(R[0], W)
       and np.allclose(relabelled_sets(W, 5)[3], R[3]))

    def world(signal, seed):
        r = np.random.default_rng(seed)
        ng, nk = 220, 12
        genes = [f"g{i}" for i in range(ng)]
        Wt = r.normal(size=(nk, ng))
        secs = []
        for s in range(2):
            n = 260
            coords = np.c_[r.integers(0, 20, n), r.integers(0, 20, n)].astype(float)
            X = np.abs(r.normal(size=(n, ng)))
            if signal:                                   # a programme along signature 0 drives 4 genes
                prog = b1.zscore(X)[:, 60:] @ Wt[0, 60:]
                X[:, :4] = np.abs(X[:, :4] * 0.3 + 2.0 + 0.5 * b1.zscore(prog[:, None]))
                X[:, :4] *= 3.0                          # make them the top-variance genes
            secs.append(prep_section(f"S{s}", X, genes, coords))
        return secs, {"real": (Wt, genes)}

    secs, src = world(True, 1)
    res = run_tissue(secs, src, k=4, n_random=19, workers=1)
    ck("planted programme: real signatures beat every relabelled set (p = 1/20)",
       res["summary"]["real"]["p_perm"] == 0.05 and res["summary"]["real"]["mean_gain_real"] > 0,
       res["summary"]["real"])
    ck("targets come from the source section's top-variance genes",
       set(res["targets"]["S0->S1"]) == {"g0", "g1", "g2", "g3"}, res["targets"])
    # Null worlds: the real set is exchangeable with its relabelled copies, so p is uniform on
    # {1/20, ..., 1}. One world alone hits 0.05 one time in 20; five worlds with fixed seeds 10..14
    # may hit it at most once (two or more has probability 0.023 under the exact null).
    p0 = []
    for seed in range(10, 15):
        secs0, src0 = world(False, seed)
        p0.append(run_tissue(secs0, src0, k=3, n_random=19, workers=1)["summary"]["real"]["p_perm"])
    ck("no programme: at most 1 of 5 null worlds reaches p = 0.05", sum(p <= 0.05 for p in p0) <= 1, p0)
    # leakage: the destination target never enters a destination feature
    pj = projections(secs[1], src["real"][1], src["real"][0])
    s1 = scores_without_target(secs[1], pj, 0, "g0")
    alt = {**secs[1], "Z": secs[1]["Z"].copy()}
    alt["Z"][:, 0] = 7.0
    s2 = scores_without_target(alt, projections(alt, src["real"][1], src["real"][0]), 0, "g0")
    ck("signature scores do not change when the target gene's values change", np.allclose(s1, s2, atol=1e-5))
    # memory change of 2026-12-07: index-based sets must equal the explicit relabelled matrices
    Wt, sg = src["real"]
    sub = sg[5:150][::-1]                              # signature genes in another order than the section
    Wsub = Wt[:, [sg.index(g) for g in sub]]
    pn = projections(secs[0], sub, Wsub, 6, 77)
    R6 = relabelled_sets(Wsub, 6, 77)
    Zs = secs[0]["Z"][:, pn["a"]]
    same = all(np.allclose(pn["sets"][j + 1][0], Zs @ np.asarray(R6[j], np.float32).T, atol=1e-4)
               and np.allclose(pn["W"][:, pn["sets"][j + 1][1]], R6[j], atol=1e-6) for j in range(6))
    ck("index-based null sets equal the explicit relabelled matrices (projections and weights)",
       same and np.allclose(pn["sets"][0][0], Zs @ np.asarray(Wsub, np.float32).T, atol=1e-4))
    # reader: a tiny gzipped Visium folder, positions without a header, one spot off tissue, one too poor
    import gzip
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        def wr(name, text):
            with gzip.open(os.path.join(td, f"S_{name}.gz"), "wt") as fh:
                fh.write(text)
        wr("features.tsv", "E1\tAlb\tGene Expression\nE2\tMT-CO1\tGene Expression\nE3\tALB\tGene Expression\n"
                           "E4\tAb1\tAntibody Capture\n")
        wr("barcodes.tsv", "b1\nb2\nb3\nb4\n")
        wr("matrix.mtx", "%%MatrixMarket matrix coordinate integer general\n4 4 6\n1 1 150\n2 1 50\n1 2 300\n"
                         "3 2 100\n1 3 20\n1 4 500\n")
        wr("tissue_positions.csv", "b1,1,0,0,10,10\nb2,1,0,2,10,30\nb3,1,1,1,20,20\nb4,0,5,5,60,60\n")
        Xr, gr, cr, info = read_visium(td, "S")
    ck("reader: spots under tissue with enough counts, gene-expression rows, upper-case symbols, CP10k log",
       info["under_tissue"] == 3 and info["kept"] == 2 and gr == ["ALB", "MT-CO1"] and Xr.shape == (2, 2)
       and np.allclose(Xr[0], np.log1p([7500.0, 2500.0])) and np.allclose(cr, [[0, 0], [0, 2]]), (info, gr))
    # extra baseline (loop 5): the planted signature itself in the baseline takes the real set's lead away
    secs, src = world(True, 1)
    plain = run_tissue(secs, src, k=4, n_random=19, workers=1)["summary"]["real"]
    held = run_tissue(secs, src, k=4, n_random=19, workers=1,
                      extra_baseline=(src["real"][0][:1], src["real"][1]))["summary"]["real"]
    other = run_tissue(secs, src, k=4, n_random=19, workers=1,
                       extra_baseline=(np.random.default_rng(5).normal(size=(3, 220)), src["real"][1]))["summary"]["real"]
    ck("extra baseline: the planted signature in the baseline removes the lead; unrelated scores do not",
       plain["mean_gain_real"] == res["summary"]["real"]["mean_gain_real"] and plain["p_perm"] == 0.05
       and held["mean_gain_real"] < 0.2 * plain["mean_gain_real"] and held["p_perm"] > 0.05
       and other["p_perm"] == 0.05,
       (plain["mean_gain_real"], held["mean_gain_real"], held["p_perm"], other["p_perm"]))
    fake = [{"gain": {"x": [0.05] + [0.0] * 99}}, {"gain": {"x": [0.03] + [0.01] * 99}}]
    s = summarise(fake, "x")
    ck("summary: p = 1/100 when the real set tops 99 null sets", s["p_perm"] == 0.01 and s["n_cells"] == 2)
    print(f"\nTISSUE MATCH SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    print(__doc__)
