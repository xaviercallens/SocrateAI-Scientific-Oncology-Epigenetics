#!/usr/bin/env python3
"""Knockdown signatures of several cell lines, built with ONE formula on the same genes and knockdowns.

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.

Sources (observed data):
  - K562: Replogle 2022 essential-screen pseudobulk (the npz written by replogle_bulk_npz.py).
  - HepG2 and Jurkat: Nadig 2025, the scPerturb copies (Zenodo 13350497, CC BY 4.0).

Formula, the same for every line, over the shared gene list U:
    profile(cells) = log1p( S * pooled counts / sum of pooled counts over U ),   S = 12,142
    signature(knockdown) = profile(knockdown cells) - profile(control cells)
"Pooled counts" is the cell-weighted mean count vector. U = genes scored in the signature bank that
are present in all three lines. Knockdowns K = the bank's symbols with at least MIN_CELLS cells in
every line, in the bank's order.

No spatial data is read here. Nothing is fitted.

    python3 -I -B sim/perturb_signatures.py --selftest
    uv run --no-project --with numpy --with h5py python -I -B sim/perturb_signatures.py pool X.h5ad OUT.npz
    python3 -I -B sim/perturb_signatures.py build BANK.npz K562_BULK.npz HEPG2_POOL.npz JURKAT_POOL.npz OUT.npz
"""
from __future__ import annotations

import hashlib
import json
import sys

import numpy as np

S = 12142.0
MIN_CELLS = 25
CONTROL = "control"
CHUNK = 4096


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


# ---------- pooling a single-cell file by perturbation label ----------
def pool_rows(chunks, codes, n_groups, n_genes):
    """Sum of count rows per group. chunks yields (start, array); codes[i] is the group of row i."""
    sums = np.zeros((n_groups, n_genes))
    n = np.zeros(n_groups)
    for start, block in chunks:
        block = np.asarray(block, np.float64)
        if not np.isfinite(block).all() or (block < 0).any() or (block != np.round(block)).any():
            raise ValueError("X is not a matrix of raw counts (negative, non-finite or fractional values)")
        c = codes[start:start + len(block)]
        np.add.at(sums, c, block)
        np.add.at(n, c, 1.0)
    return sums, n


def pool_h5ad(path, out):
    import h5py

    with h5py.File(path, "r") as f:
        obs, var = f["obs"], f["var"]
        cats = obs["perturbation"]["categories"][:].astype(str)
        codes = obs["perturbation"]["codes"][:].astype(np.int64)
        genes = np.array([g.upper() for g in var[var.attrs["_index"]][:].astype(str)])
        X = f["X"]
        if not hasattr(X, "shape") or X.shape != (len(codes), len(genes)):
            raise ValueError("X is not a dense cells x genes dataset of the expected shape")
        if (codes < 0).any():
            raise ValueError("cells without a perturbation label")
        chunks = ((i, X[i:i + CHUNK]) for i in range(0, X.shape[0], CHUNK))
        sums, n = pool_rows(chunks, codes, len(cats), len(genes))
    if CONTROL not in set(cats):
        raise ValueError(f"no '{CONTROL}' label")
    np.savez_compressed(out, sums=sums, n_cells=n, perturbation=cats, genes=genes,
                        source_sha256=np.array(sha256(path)))
    return {"cells": int(n.sum()), "labels": int(len(cats)), "genes": int(len(genes)),
            "control_cells": int(n[list(cats).index(CONTROL)])}


# ---------- one formula for every line ----------
def profile(counts):
    tot = counts.sum()
    if tot <= 0:
        raise ValueError("empty profile")
    return np.log1p(counts * (S / tot))


def signatures(mean_counts, control_counts):
    """mean_counts (K, U) and control_counts (U,), both over the shared genes: K x U signatures."""
    ctrl = profile(control_counts)
    return np.array([profile(c) - ctrl for c in mean_counts])


def line_from_pool(pool):
    names = [str(p).upper() for p in pool["perturbation"]]
    n = pool["n_cells"].astype(float)
    mean = pool["sums"] / np.maximum(n, 1.0)[:, None]
    i = names.index(CONTROL.upper())
    return {"genes": [str(g) for g in pool["genes"]], "mean": {p: mean[j] for j, p in enumerate(names) if j != i},
            "n": {p: n[j] for j, p in enumerate(names) if j != i}, "ctrl": mean[i], "n_ctrl": n[i]}


def line_from_bulk(bulk):
    """Replogle pseudobulk rows (mean counts per row, with cell numbers): cell-weighted pooling per target."""
    X, w = bulk["X"].astype(float), np.where(np.isfinite(bulk["n_cells"]), bulk["n_cells"], 0.0)
    nt, target = bulk["nt"].astype(bool), np.array([str(t).upper() for t in bulk["target"]])

    def pooled(mask):
        return (w[mask, None] * X[mask]).sum(0) / w[mask].sum(), float(w[mask].sum())

    mean, n = {}, {}
    for t in sorted(set(target[~nt])):
        m = (target == t) & ~nt
        if w[m].sum() > 0:
            mean[t], n[t] = pooled(m)
    ctrl, n_ctrl = pooled(nt)
    return {"genes": [str(g).upper() for g in bulk["genes"]], "mean": mean, "n": n, "ctrl": ctrl, "n_ctrl": n_ctrl}


def shared_genes(scored, lines):
    """Bank-scored genes present in every line, in the bank's order."""
    sets = [set(L["genes"]) for L in lines.values()]
    return [g for g in scored if all(g in s for s in sets)]


def build(symbols, scored, lines, min_cells=MIN_CELLS):
    """lines: {name: line}. Returns genes U, knockdowns K and {name: K x U signatures}."""
    for name, L in lines.items():
        if len(set(L["genes"])) != len(L["genes"]):
            raise ValueError(f"{name}: duplicate gene symbols")
    U = shared_genes(scored, lines)
    K = [s for s in symbols if all(s in L["mean"] and L["n"][s] >= min_cells for L in lines.values())]
    W, cells = {}, {}
    for name, L in lines.items():
        pos = {g: i for i, g in enumerate(L["genes"])}
        cols = [pos[g] for g in U]
        W[name] = signatures(np.array([L["mean"][s][cols] for s in K]), L["ctrl"][cols])
        cells[name] = [float(L["n"][s]) for s in K]
    return U, K, W, cells


def run_build(bank_path, k562_bulk, hepg2_pool, jurkat_pool, out):
    with np.load(bank_path, allow_pickle=False) as b:
        scored = [str(g) for g in b["decoder_genes"][b["scored_gene_index"]]]
        symbols = [str(s) for s in b["symbols"]]
        bank_obs = b["observed_delta"].astype(float)
        pred = b["pred_delta"].astype(float)
        row_symbol = [str(s) for s in b["row_symbol"]]
    with np.load(k562_bulk, allow_pickle=False) as z:
        k562 = line_from_bulk({k: z[k] for k in ("X", "genes", "target", "nt", "n_cells")})
    lines = {"k562_obs": k562}
    for name, p in (("hepg2_obs", hepg2_pool), ("jurkat_obs", jurkat_pool)):
        with np.load(p, allow_pickle=False) as z:
            lines[name] = line_from_pool({k: z[k] for k in ("sums", "n_cells", "perturbation", "genes")})
    U, K, W, cells = build(symbols, scored, lines)
    ui = [scored.index(g) for g in U]
    # K562 CellGemma signatures: mean of the first 3 decodes stored in the bank, as the bank's own
    # prediction(bank, symbol, 3) does (loops 1 and 2 used the same)
    cg = []
    for s in K:
        rows = [i for i, r in enumerate(row_symbol) if r == s]
        if len(rows) < 3:
            raise ValueError(f"{s}: fewer than 3 decodes in the bank")
        cg.append(pred[rows[:3]][:, ui].mean(0))
    W["k562_cellgemma"] = np.array(cg)
    # agreement of the uniform-formula K562 signatures with the bank's own observed deltas (same data)
    ki = [symbols.index(s) for s in K]
    r = [float(np.corrcoef(W["k562_obs"][j], bank_obs[ki[j]][ui])[0, 1]) for j in range(len(K))]
    np.savez_compressed(out, genes=np.array(U), symbols=np.array(K),
                        **{f"W_{k}": v.astype(np.float32) for k, v in W.items()},
                        **{f"cells_{k}": np.array(v) for k, v in cells.items()})
    info = {"genes_shared": len(U), "knockdowns": len(K), "bank_symbols": len(symbols),
            "control_cells": {k: float(L["n_ctrl"]) for k, L in lines.items()},
            "min_cells_per_knockdown": {k: float(min(v)) for k, v in cells.items()},
            "k562_uniform_vs_bank_observed_r": {"median": float(np.median(r)), "min": float(min(r))},
            "decodes_per_knockdown_min": int(min(sum(1 for x in row_symbol if x == s) for s in K)),
            "out_sha256": sha256(out), "sources": list(W)}
    json.dump(info, open(out.replace(".npz", ".json"), "w"), indent=1)
    return info


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    r = np.random.default_rng(0)
    X = r.poisson(3.0, size=(50, 6)).astype(np.float32)
    codes = r.integers(0, 4, 50)
    sums, n = pool_rows(((i, X[i:i + 7]) for i in range(0, 50, 7)), codes, 4, 6)
    ck("chunked pooling equals a direct sum per label",
       all(np.allclose(sums[g], X[codes == g].sum(0)) for g in range(4)) and n.sum() == 50)
    try:
        pool_rows([(0, X + 0.5)], codes, 4, 6)
        ck("fractional values are refused", False)
    except ValueError:
        ck("fractional values are refused", True)
    c = np.array([10.0, 30.0, 60.0])
    ck("profile scales to S before the log", np.allclose(profile(c), np.log1p(S * c / 100.0)))
    ck("a knockdown equal to control has a zero signature; doubling one gene raises only its sign",
       np.allclose(signatures(np.array([c * 7]), c), 0)
       and (signatures(np.array([c * [2, 1, 1]]), c)[0] * [1, -1, -1] > 0).all())
    genes = ["A", "B", "C", "D"]
    mk = lambda n_b, extra: {"genes": genes + extra, "ctrl": np.array([5.0, 5, 5, 5] + [1.0] * len(extra)),
                             "mean": {"KD1": np.array([1.0, 5, 5, 5] + [1.0] * len(extra)),
                                      "KD2": np.array([5.0, 9, 5, 5] + [1.0] * len(extra))},
                             "n": {"KD1": 40.0, "KD2": n_b}, "n_ctrl": 100.0}
    U, K, W, cells = build(["KD2", "KD1", "KD3"], ["D", "B", "A", "ZZ"], {"x": mk(30.0, ["E"]), "y": mk(30.0, [])})
    ck("genes: bank order, present in every line; knockdowns: bank order, enough cells everywhere",
       U == ["D", "B", "A"] and K == ["KD2", "KD1"] and W["x"].shape == (2, 3) and np.allclose(W["x"], W["y"]))
    _, K2, _, _ = build(["KD2", "KD1"], ["A", "B"], {"x": mk(30.0, []), "y": mk(10.0, [])})
    ck("a knockdown with too few cells in one line is dropped for all lines", K2 == ["KD1"])
    bulk = {"X": np.array([[4.0, 4], [8, 0], [2, 2], [6, 6]]), "genes": ["a", "b"],
            "target": np.array(["g1", "g1", "non-targeting", "non-targeting"]),
            "nt": np.array([False, False, True, True]), "n_cells": np.array([10.0, 30, 5, 15])}
    L = line_from_bulk(bulk)
    ck("pseudobulk rows are pooled with cell weights",
       np.allclose(L["mean"]["G1"], [7.0, 1.0]) and L["n"]["G1"] == 40 and np.allclose(L["ctrl"], [5.0, 5.0]))
    print(f"\nPERTURB SIGNATURES SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["pool"]:
        print(json.dumps(pool_h5ad(a[1], a[2])))
        sys.exit(0)
    if a[:1] == ["build"]:
        print(json.dumps(run_build(*a[1:6]), indent=1))
        sys.exit(0)
    print(__doc__)
