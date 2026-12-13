#!/usr/bin/env python3
"""OrgaCell x CellGemma loop 2: z-scored target per section, 20 random-signature sets, rank reading.

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.
Rules: protocol/ORGACELL-CELLGEMMA-BRIDGE-LOOP2-PREREG.md, committed before this code.
Reuses loop 1's data reading, graph, features and ridge (sim/orgacell_cellgemma_bridge.py).

    python3 -I -B sim/orgacell_cellgemma_bridge_loop2.py --selftest
    python3 -I -B sim/orgacell_cellgemma_bridge_loop2.py --run DATA_DIR BANK.npz OUT_DIR
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgacell_cellgemma_bridge as b1  # noqa: E402

N_RANDOM = 20
SEED_BASE = 20261207
CG, OBS = "Spot_kNN_plus_CellGemmaSig180_Ridge", "Spot_kNN_plus_ReplogleObsSig180_Ridge"
SPOT, SPOTKNN = "Spot_HVG50_Ridge", "Spot_plus_kNNLaplacian_HVG50_Ridge"


def random_sets(cg_W):
    """20 sets; set j permutes knockdown i's weights with seed SEED_BASE + 1000 j + i."""
    return [np.array([np.random.default_rng(SEED_BASE + 1000 * j + i).permutation(w)
                      for i, w in enumerate(cg_W)]) for j in range(N_RANDOM)]


def zt(y):
    sd = y.std()
    return (y - y.mean()) / (sd if sd > 0 else 1.0)


def section_features(sec, target, hvg, sig_W, sig_genes):
    """Shared spot and kNN blocks, plus one block per signature set (target removed)."""
    X, genes, A = sec["X"], sec["genes"], sec["A"]
    gi = {g: i for i, g in enumerate(genes)}
    H = b1.zscore(X[:, [gi[g] for g in hvg]])
    L = b1.zscore(b1.laplacian_smooth(A, H))
    Z = b1.zscore(X)
    blocks = {name: b1.zscore(b1.sig_scores(Z, genes, W, sig_genes, target)[0]) for name, W in sig_W.items()}
    return H, L, blocks


def run_cell(src, dst, target, sig_W, sig_genes):
    ys = zt(src["X"][:, src["genes"].index(target)])
    yd = zt(dst["X"][:, dst["genes"].index(target)])          # used only to score
    shared = sorted(set(src["genes"]) & set(dst["genes"]) - {target})
    var = src["X"][:, [src["genes"].index(g) for g in shared]].var(0)
    hvg = [shared[i] for i in np.argsort(-var, kind="stable")[:b1.N_HVG]]
    Hs, Ls, Bs = section_features(src, target, hvg, sig_W, sig_genes)
    Hd, Ld, Bd = section_features(dst, target, hvg, sig_W, sig_genes)
    arms = {SPOT: (Hs, Hd), SPOTKNN: (np.hstack([Hs, Ls]), np.hstack([Hd, Ld]))}
    for name in sig_W:
        arms[name] = (np.hstack([Hs, Ls, Bs[name]]), np.hstack([Hd, Ld, Bd[name]]))
    res, preds = {"NoModel_ZeroZ": {"r2z": b1.r2(yd, np.zeros_like(yd)), "spearman": 0.0}}, {}
    for arm, (Fs, Fd) in arms.items():
        p, a = b1.ridge_cv_predict(Fs, ys, Fd)
        res[arm] = {"r2z": b1.r2(yd, p), "spearman": b1.spearman(yd, p), "alpha": a}
        preds[arm] = p.astype(np.float32)
    rnd = [res[f"Spot_kNN_plus_RandomSig180_set{j}"]["r2z"] for j in range(N_RANDOM)]
    res["_cellgemma_rank_of_21"] = int(1 + sum(r > res[CG]["r2z"] for r in rnd))
    res["_random_median_r2z"] = float(np.median(rnd))
    return res, preds


def readings(cells):
    top2 = sum(cells[c]["_cellgemma_rank_of_21"] <= 2 for c in cells)
    helps = sum(cells[c]["_random_median_r2z"] > cells[c][SPOTKNN]["r2z"] for c in cells)
    return {"cellgemma_top2_cells": int(top2),
            "cellgemma_reading": ("CellGemma signatures carry information beyond their gene content"
                                  if top2 >= 5 else "no evidence of transfer (the expected outcome)"),
            "random_median_beats_spot_knn_cells": int(helps),
            "projection_reading": ("signature projections help (any kind)" if helps >= 5
                                   else "no consistent help from signature projections")}


def contrast(cells, a, bkey, metric="r2z"):
    d = {}
    for c, v in cells.items():
        bv = v["_random_median_r2z"] if bkey == "random_median" else v[bkey][metric]
        d[c] = v[a][metric] - bv
    x = np.array(list(d.values()))
    w = min(d, key=d.get)
    return {"mean": float(x.mean()), "median": float(np.median(x)), "wins": int((x > 0).sum()),
            "complement": int((x <= 0).sum()), "n": len(x), "worst_cell": w, "worst_delta": float(d[w])}


def run(data_dir, bank_path, out_dir):
    if b1.sha256(b1.VENDOR) != b1.VENDOR_SHA or b1.sha256(bank_path) != b1.BANK_SHA:
        raise SystemExit("sha mismatch")
    bad = [f for f in b1.MD5 if b1.md5(os.path.join(data_dir, f)) != b1.MD5[f]]
    if bad:
        raise SystemExit(f"MD5 mismatch {bad}")
    import cellgemma_signature_bank as sb
    bank = sb.load(bank_path)
    sig_genes = list(bank["decoder_genes"][bank["scored_gene_index"]])
    cg_W = b1.signature_matrix(bank, "cellgemma")[0]
    sig_W = {CG: cg_W, OBS: b1.signature_matrix(bank, "observed")[0]}
    for j, W in enumerate(random_sets(cg_W)):
        sig_W[f"Spot_kNN_plus_RandomSig180_set{j}"] = W
    secs = {}
    for s in b1.SECTIONS:
        X, genes, coords = b1.read_section(data_dir, s)
        secs[s] = {"X": X, "genes": genes, "A": b1.knn_adjacency(coords)}
    cells, store = {}, {}
    for t in b1.TARGETS:
        for s, d in ((b1.SECTIONS[0], b1.SECTIONS[1]), (b1.SECTIONS[1], b1.SECTIONS[0])):
            key = f"{t}:{s}->{d}"
            cells[key], preds = run_cell(secs[s], secs[d], t, sig_W, sig_genes)
            for arm, p in preds.items():
                store[f"pred|{key}|{arm}"] = p
            print(key, "rank", cells[key]["_cellgemma_rank_of_21"], flush=True)
    os.makedirs(out_dir, exist_ok=True)
    npz = os.path.join(out_dir, "loop2_intermediate.npz")
    np.savez_compressed(npz, **store)
    result = {"label": "real public Visium BCLM; CellGemma = MODEL PREDICTION (K562, probably in training); "
                       "descriptive only, 6 cells, sign floor 1/64; second look at loop 1's data",
              "rules": "protocol/ORGACELL-CELLGEMMA-BRIDGE-LOOP2-PREREG.md",
              "cells": cells, "readings": readings(cells),
              "contrasts_r2z": {
                  "CellGemma - random median": contrast(cells, CG, "random_median"),
                  "CellGemma - observed Replogle": contrast(cells, CG, OBS),
                  "observed Replogle - random median": contrast(cells, OBS, "random_median"),
                  "spot+kNN - spot": contrast(cells, SPOTKNN, SPOT)},
              "contrasts_spearman": {
                  "CellGemma - observed Replogle": contrast(cells, CG, OBS, "spearman"),
                  "spot+kNN - spot": contrast(cells, SPOTKNN, SPOT, "spearman")},
              "intermediate_npz": npz, "intermediate_sha256": b1.sha256(npz), "n_arrays": len(store)}
    json.dump(result, open(os.path.join(out_dir, "loop2_result.json"), "w"), indent=1)
    return result


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    rng = np.random.default_rng(0)
    W = rng.normal(size=(3, 8))
    R = random_sets(W)
    ck("20 random sets, each a per-row permutation, reproducible",
       len(R) == 20 and all(np.allclose(np.sort(R[j][i]), np.sort(W[i])) for j in range(20) for i in range(3))
       and np.allclose(random_sets(W)[7], R[7]) and not np.allclose(R[0], R[1]))
    y = rng.normal(5, 3, 100)
    ck("z-scored target has mean 0, sd 1", abs(zt(y).mean()) < 1e-12 and abs(zt(y).std() - 1) < 1e-12)
    # leakage: destination target never enters features
    mk = lambda seed: {"X": np.abs(np.random.default_rng(seed).normal(size=(60, 70))),
                       "genes": [f"g{i}" for i in range(69)] + ["ALB"],
                       "A": b1.knn_adjacency(np.random.default_rng(seed).normal(size=(60, 2)))}
    sg = [f"g{i}" for i in range(69)] + ["ALB"]
    sw = {CG: rng.normal(size=(4, 70)), OBS: rng.normal(size=(4, 70))}
    for j, Wr in enumerate(random_sets(sw[CG])):
        sw[f"Spot_kNN_plus_RandomSig180_set{j}"] = Wr
    s, d = mk(1), mk(2)
    hvg = [f"g{i}" for i in range(50)]
    f1 = section_features(d, "ALB", hvg, sw, sg)
    d2 = {**d, "X": d["X"].copy()}
    d2["X"][:, -1] = 99.0
    f2 = section_features(d2, "ALB", hvg, sw, sg)
    ck("changing the destination target leaves every destination feature unchanged",
       np.allclose(f1[0], f2[0]) and np.allclose(f1[1], f2[1]) and all(np.allclose(f1[2][k], f2[2][k]) for k in sw))
    res, _ = run_cell(s, d, "ALB", sw, sg)
    ck("rank of CellGemma among 21 is in 1..21", 1 <= res["_cellgemma_rank_of_21"] <= 21)
    ck("no-model z arm has R2z of exactly 0", abs(res["NoModel_ZeroZ"]["r2z"]) < 1e-12)
    fake = {f"c{i}": {"_cellgemma_rank_of_21": 1 if i < 5 else 9, "_random_median_r2z": 0.2,
                      SPOTKNN: {"r2z": 0.1}} for i in range(6)}
    r = readings(fake)
    ck("readings: 5/6 top-2 fires; random median above spot+kNN in 6/6 fires",
       r["cellgemma_reading"].startswith("CellGemma") and r["projection_reading"].startswith("signature"))
    fake["c4"]["_cellgemma_rank_of_21"] = 3
    ck("4/6 top-2 gives no evidence", readings(fake)["cellgemma_reading"].startswith("no evidence"))
    print(f"\nLOOP2 SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    if sys.argv[1:2] == ["--run"]:
        r = run(*sys.argv[2:5])
        print(json.dumps({k: r[k] for k in ("readings", "contrasts_r2z", "contrasts_spearman")}, indent=1))
        sys.exit(0)
    print(__doc__)
