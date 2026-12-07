#!/usr/bin/env python3
"""P0 preflight for the tissue-matched signature test (sim/orgacell_tissue_match.py).

Written 2026-12-07 by a language model (Claude). Not human-checked.

What is read: only the signature bank v1 (the 180 x 7,631 observed K562 knockdown deltas, already
reported). No spatial dataset is read. Tissue expression is simulated.

Worlds: two sections (1,200 and 1,900 spots), 9,031 genes, log expression = gene mean + 15
spatially smooth factors x random loadings + noise, clipped at 0. Ten designated target genes are
made the top-variance genes. In an alternative world, a share f of each target's variance is linear
in the score of ONE real signature (the most favourable alternative: that score is among the 180
signature features). f = 0 is the null world. No published estimate of f exists, so the preflight
reports the smallest f detected with power >= 0.80 instead of the power at a cited effect.

Decision rule simulated: exact permutation p from 199 gene-relabelled sets; pass at p <= 0.05 / 3
(three primary matched pairs, Bonferroni), also reported at 0.05.

    python3 -I -B sim/orgacell_tissue_match_preflight.py --selftest
    python3 -I -B sim/orgacell_tissue_match_preflight.py BANK.npz OUT.json [processes, default 7]
"""
from __future__ import annotations

import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgacell_cellgemma_bridge as b1  # noqa: E402
import orgacell_tissue_match as tm  # noqa: E402

LEVELS = (0.0, 0.01, 0.03, 0.10)
WORLDS = 5
N_NULL_SETS = 199
ALPHA_PRIMARY = 0.05 / 3
SIZES = (1200, 1900)
N_EXTRA, N_TARGETS, N_FACTORS = 1400, 10, 15


def make_world(seed, f, W, sig_genes, sizes=SIZES, n_extra=N_EXTRA):
    r = np.random.default_rng(seed)
    nsig = len(sig_genes)
    genes = list(sig_genes) + [f"XTRA{i}" for i in range(n_extra)]
    ng = len(genes)
    L = r.normal(size=(N_FACTORS, ng)) * 0.5
    mu = r.gamma(2.0, 0.5, ng)
    k = int(r.integers(0, W.shape[0]))
    secs = []
    for s, n in enumerate(sizes):
        flat = r.choice(78 * 128, size=n, replace=False)
        coords = np.c_[flat // 128, flat % 128].astype(float)
        A = b1.knn_adjacency(coords)
        F = r.normal(size=(n, N_FACTORS))
        for _ in range(3):
            F = b1.laplacian_smooth(A, F, step=1.0)
        F = b1.zscore(F)
        X = np.maximum(0.0, mu + F @ L + r.normal(size=(n, ng)))
        prog = tm.zt(b1.zscore(X[:, :nsig]) @ W[k])
        for t in range(N_TARGETS):
            col = nsig + t
            X[:, col] = np.maximum(0.0, 15.0 + 5.0 * (np.sqrt(f) * prog + np.sqrt(1 - f) * tm.zt(X[:, col])))
        secs.append(tm.prep_section(f"S{s}", X, genes, coords))
    return secs, {"real": (W, list(sig_genes))}, [genes[nsig + t] for t in range(N_TARGETS)]


_W = {}


def _one(args):
    f, seed, n_null = args
    t0 = time.time()
    secs, src, designated = make_world(seed, f, _W["W"], _W["genes"], _W.get("sizes", SIZES),
                                       _W.get("n_extra", N_EXTRA))
    res = tm.run_tissue(secs, src, k=N_TARGETS, n_random=n_null, workers=1)
    s = res["summary"]["real"]
    ok_targets = all(set(v) == set(designated) for v in res["targets"].values())
    return {"f": f, "seed": seed, "p_perm": s["p_perm"], "z": s["z"], "mean_gain_real": s["mean_gain_real"],
            "targets_as_designed": ok_targets, "seconds": round(time.time() - t0, 1)}


def run(bank_path, out, levels=LEVELS, worlds=WORLDS, n_null=N_NULL_SETS, procs=7):
    with np.load(bank_path, allow_pickle=False) as z:
        _W["W"] = z["observed_delta"].astype(np.float64)
        _W["genes"] = [str(g) for g in z["decoder_genes"][z["scored_gene_index"]]]
    jobs = [(f, 1000 * i + j, n_null) for i, f in enumerate(levels) for j in range(worlds)]
    with Pool(procs, maxtasksperchild=1) as pool:      # a fresh process per world frees its memory
        rows = []
        for r in pool.imap_unordered(_one, jobs):
            rows.append(r)
            print(r, flush=True)
    rows.sort(key=lambda r: (r["f"], r["seed"]))
    summary = {}
    for f in levels:
        p = np.array([r["p_perm"] for r in rows if r["f"] == f])
        summary[str(f)] = {"worlds": int(len(p)), "pass_at_0.0167": float((p <= ALPHA_PRIMARY).mean()),
                           "pass_at_0.05": float((p <= 0.05).mean()), "median_p": float(np.median(p)),
                           "median_z": float(np.median([r["z"] for r in rows if r["f"] == f]))}
    res = {"levels": list(levels), "worlds_per_level": worlds, "null_sets": n_null,
           "alpha_primary": ALPHA_PRIMARY, "rows": rows, "summary": summary,
           "all_targets_as_designed": all(r["targets_as_designed"] for r in rows)}
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(summary, indent=1))
    return res


def selftest() -> int:
    r = np.random.default_rng(0)
    genes = [f"g{i}" for i in range(300)]
    _W.update(W=r.normal(size=(8, 300)), genes=genes, sizes=(150, 170), n_extra=40)
    strong = _one((0.5, 1, 19))
    ok = [strong["targets_as_designed"], strong["p_perm"] == 0.05]
    print("PASS" if ok[0] else "FAIL", " designated targets are the ones the rule selects")
    print("PASS" if ok[1] else "FAIL", " a strong planted programme tops all 19 relabelled sets", strong)
    _W.pop("sizes"), _W.pop("n_extra")
    print(f"\nTISSUE MATCH PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    run(sys.argv[1], sys.argv[2], procs=int(sys.argv[3]) if len(sys.argv) > 3 else 7)
