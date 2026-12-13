#!/usr/bin/env python3
"""P0 preflight for the test "do knockdown signatures add anything beyond known gene modules?"
(OrgaCell x CellGemma loop 5; engine sim/orgacell_tissue_match.py with an extra baseline block).

Written 2026-12-07 by a language model (Claude). Not human-checked.

What is read: the measured K562 signatures of the 3-line file (152 x 6,449, already reported) and
the MSigDB Hallmark gene sets (50 sets). No spatial dataset is read. Tissue expression is simulated
exactly as in sim/orgacell_tissue_match_preflight.py (two sections of 1,200 and 1,900 spots, 15
spatially smooth factors, ten designated top-variance targets).

Four kinds of world, five worlds each:
  null          no programme;                                   module scores in the baseline
  signature     10 % of each target's variance along ONE real signature;  module scores in the baseline
  module        10 % of each target's variance along ONE Hallmark module score;  module scores in the baseline
  module_plain  the same worlds as "module", plain baseline (descriptive: can a module programme alone
                make the real signature set beat its relabelled copies?)

Decision rule simulated: exact permutation p from 199 gene-relabelled sets; pass at p <= 0.05 / 3.

    python3 -I -B sim/orgacell_modules_preflight.py --selftest
    python3 -I -B sim/orgacell_modules_preflight.py SIGNATURES.npz HALLMARK.gmt OUT.json [processes, default 6]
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
import gene_modules as gm  # noqa: E402

KINDS = ("null", "signature", "module", "module_plain")
F_PLANTED = 0.10
WORLDS = 5
N_NULL_SETS = 199
ALPHA_PRIMARY = 0.05 / 3
SIZES = (1200, 1900)
N_EXTRA, N_TARGETS, N_FACTORS = 1400, 10, 15
SOURCE_KEY = "W_k562_obs"


def make_world(seed, kind, W, sig_genes, M, mod_genes, sizes=SIZES, n_extra=N_EXTRA, f=F_PLANTED):
    """Sections, the signature source, the designated targets, and the indices of the signature and
    of the module along which a programme is planted (drawn from the seed whatever the kind, so that
    worlds of different kinds with one seed differ only by the programme)."""
    r = np.random.default_rng(seed)
    nsig = len(sig_genes)
    only_mod = [g for g in mod_genes if g not in set(sig_genes)]
    genes = list(sig_genes) + only_mod + [f"XTRA{i}" for i in range(n_extra)]
    ng, first_x = len(genes), nsig + len(only_mod)
    gi = {g: i for i, g in enumerate(genes)}
    mcols = np.array([gi[g] for g in mod_genes])
    L = r.normal(size=(N_FACTORS, ng)) * 0.5
    mu = r.gamma(2.0, 0.5, ng)
    k = int(r.integers(0, W.shape[0]))
    m = int(r.integers(0, M.shape[0]))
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
        if kind == "signature":
            prog = tm.zt(b1.zscore(X[:, :nsig]) @ W[k])
        elif kind in ("module", "module_plain"):
            prog = tm.zt(b1.zscore(X[:, mcols]) @ M[m].astype(np.float64))
        else:
            prog = np.zeros(n)
        share = 0.0 if kind == "null" else f
        for t in range(N_TARGETS):
            col = first_x + t
            X[:, col] = np.maximum(0.0, 15.0 + 5.0 * (np.sqrt(share) * prog + np.sqrt(1 - share) * tm.zt(X[:, col])))
        secs.append(tm.prep_section(f"S{s}", X, genes, coords))
    return (secs, {"real": (W, list(sig_genes))}, [genes[first_x + t] for t in range(N_TARGETS)],
            {"signature": k, "module": m})


_W = {}


def _one(args):
    kind, seed, n_null = args
    t0 = time.time()
    secs, src, designated, _ = make_world(seed, kind, _W["W"], _W["genes"], _W["M"], _W["mod_genes"],
                                          _W.get("sizes", SIZES), _W.get("n_extra", N_EXTRA),
                                          _W.get("f", F_PLANTED))
    extra = None if kind.endswith("_plain") else (_W["M"], _W["mod_genes"])
    res = tm.run_tissue(secs, src, k=N_TARGETS, n_random=n_null, workers=1, extra_baseline=extra)
    s = res["summary"]["real"]
    return {"kind": kind, "seed": seed, "p_perm": s["p_perm"], "z": s["z"], "mean_gain_real": s["mean_gain_real"],
            "mean_gain_null": s["mean_gain_null_mean"],
            "mean_base_r2z": float(np.mean([c["base_r2z"] for c in res["cells"]])),
            "targets_as_designed": all(set(v) == set(designated) for v in res["targets"].values()),
            "seconds": round(time.time() - t0, 1)}


def seeds(kinds=KINDS, worlds=WORLDS):
    """'module' and 'module_plain' share their worlds, so the two baselines are compared on the same data."""
    base = {"null": 0, "signature": 1000, "module": 2000, "module_plain": 2000}
    return [(k, 50000 + base[k] + j) for k in kinds for j in range(worlds)]


def load(sig_path, gmt_path):
    with np.load(sig_path, allow_pickle=False) as z:
        _W["W"] = z[SOURCE_KEY].astype(np.float64)
        _W["genes"] = [str(g) for g in z["genes"]]
    M, mod_genes, names = gm.module_matrix(gm.read_gmt(gmt_path))
    _W["M"], _W["mod_genes"], _W["names"] = M, mod_genes, names


def run(sig_path, gmt_path, out, kinds=KINDS, worlds=WORLDS, n_null=N_NULL_SETS, procs=6):
    load(sig_path, gmt_path)
    jobs = [(k, s, n_null) for k, s in seeds(kinds, worlds)]
    with Pool(procs, maxtasksperchild=1) as pool:      # a fresh process per world frees its memory
        rows = []
        for r in pool.imap_unordered(_one, jobs):
            rows.append(r)
            print(r, flush=True)
    rows.sort(key=lambda r: (kinds.index(r["kind"]), r["seed"]))
    summary = {}
    for k in kinds:
        sel = [r for r in rows if r["kind"] == k]
        p = np.array([r["p_perm"] for r in sel])
        summary[k] = {"worlds": int(len(p)), "pass_at_0.0167": int((p <= ALPHA_PRIMARY).sum()),
                      "pass_at_0.05": int((p <= 0.05).sum()), "median_p": float(np.median(p)),
                      "median_z": float(np.median([r["z"] for r in sel])),
                      "mean_base_r2z": float(np.mean([r["mean_base_r2z"] for r in sel]))}
    need = worlds - 1
    verdict = ("REGISTRABLE" if summary["null"]["pass_at_0.0167"] <= 1 and summary["module"]["pass_at_0.0167"] <= 1
               and summary["signature"]["pass_at_0.0167"] >= need else "NOT REGISTRABLE")
    res = {"kinds": list(kinds), "worlds_per_kind": worlds, "null_sets": n_null, "alpha_primary": ALPHA_PRIMARY,
           "f_planted": F_PLANTED, "source": SOURCE_KEY, "modules": len(_W["names"]),
           "module_genes": len(_W["mod_genes"]), "rows": rows, "summary": summary, "verdict": verdict,
           "all_targets_as_designed": all(r["targets_as_designed"] for r in rows)}
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(summary, indent=1))
    print("VERDICT", verdict)
    return res


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    r = np.random.default_rng(0)
    genes = [f"g{i}" for i in range(300)]
    mod_genes = [f"g{i}" for i in range(250, 300)] + [f"m{i}" for i in range(60)]
    M = np.zeros((4, len(mod_genes)), np.float32)
    for i in range(4):
        M[i, r.choice(len(mod_genes), 25, replace=False)] = 1.0
    W = r.normal(size=(8, 300))
    f = 0.5
    kw = dict(sizes=(150, 170), n_extra=40, f=f)
    worlds = {k: make_world(7, k, W, genes, M, mod_genes, **kw) for k in KINDS}
    null, des, planted = worlds["null"][0], worlds["null"][2], worlds["null"][3]

    def programme(kind, s, t):
        """The programme carried by target t of section s, recovered from the world and its null twin."""
        y = worlds[kind][0][s]["X"][:, worlds[kind][0][s]["gi"][des[t]]]
        y0 = null[s]["X"][:, null[s]["gi"][des[t]]]
        return ((y - 15.0) - np.sqrt(1 - f) * (y0 - 15.0)) / (5.0 * np.sqrt(f))

    def score(s, names, w):
        sec = null[s]
        return tm.zt(b1.zscore(sec["X"][:, [sec["gi"][g] for g in names]]) @ np.asarray(w, np.float64))

    ck("signature world: every target carries share f of the planted signature's score, in both sections",
       all(np.allclose(programme("signature", s, t), score(s, genes, W[planted["signature"]]), atol=1e-8)
           for s in (0, 1) for t in (0, 9)))
    ck("module world: every target carries share f of the planted module's score, in both sections",
       all(np.allclose(programme("module", s, t), score(s, mod_genes, M[planted["module"]]), atol=1e-8)
           for s in (0, 1) for t in (0, 9)))
    ck("worlds of one seed differ only in the target genes; module and module_plain are the same world",
       all(np.array_equal(np.delete(worlds[k][0][s]["X"], np.s_[360:370], 1), np.delete(null[s]["X"], np.s_[360:370], 1))
           for k in KINDS for s in (0, 1))
       and all(np.array_equal(worlds["module"][0][s]["X"], worlds["module_plain"][0][s]["X"]) for s in (0, 1))
       and worlds["module"][2] == des and null[0]["genes"][360:370] == des)
    _W.update(W=W, genes=genes, M=M, mod_genes=mod_genes, **kw)
    seen, orig = [], tm.run_tissue

    def spy(*a, **k):
        seen.append(k.get("extra_baseline"))
        return orig(*a, **k)

    tm.run_tissue = spy
    try:
        rows = [_one((k, 7, 5)) for k in KINDS]
    finally:
        tm.run_tissue = orig
    ck("module scores join the baseline for every kind except module_plain",
       [e is not None for e in seen] == [True, True, True, False] and seen[0][0] is M)
    ck("designated targets are the ones the rule selects; each world returns one exact p",
       all(x["targets_as_designed"] for x in rows) and all(x["p_perm"] in [i / 6 for i in range(1, 7)] for x in rows),
       [(x["kind"], x["p_perm"]) for x in rows])
    sd = seeds()
    ck("module and module_plain share their seeds; the other kinds have their own",
       [s for k, s in sd if k == "module"] == [s for k, s in sd if k == "module_plain"]
       and len({s for _, s in sd}) == 3 * WORLDS and len(sd) == 4 * WORLDS)
    for k in kw:
        _W.pop(k)
    print(f"\nMODULES PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    run(sys.argv[1], sys.argv[2], sys.argv[3], procs=int(sys.argv[4]) if len(sys.argv) > 4 else 6)
