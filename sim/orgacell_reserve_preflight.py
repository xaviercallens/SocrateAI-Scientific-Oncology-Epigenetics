#!/usr/bin/env python3
"""P0 preflight for loop 6: one more look, on a spleen section kept in reserve, at two observations
of loop 5 (results/orgacell_modules_20261208_facts.md).

Written 2026-12-08 by a language model (Claude). Not human-checked.

The two lines that loop 6 would register, each with its own signature matrix and baseline:
  jurkat_with_modules   measured Jurkat signatures; the 50 Hallmark scores in the baseline
  cellgemma_plain       CellGemma's predicted K562 signatures; plain baseline

What is read: the two signature matrices of the 3-line file (152 x 6,449) and the Hallmark gene
sets. No spatial dataset is read. Worlds are built by sim/orgacell_modules_preflight.make_world
(two sections of 1,200 and 1,900 spots, both directions, 20 cells). The registered design has 60
cells (every ordered pair that includes the fresh section), so these worlds are the smaller case.

Per line: 5 worlds without programme and 5 with 10 % of each target's variance along one signature
of that line's matrix. Decision rule simulated: exact permutation p from 199 gene-relabelled sets;
pass at p <= 0.05 / 2.

    python3 -I -B sim/orgacell_reserve_preflight.py --selftest
    python3 -I -B sim/orgacell_reserve_preflight.py SIGNATURES.npz HALLMARK.gmt OUT.json [processes, default 3]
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
import orgacell_tissue_match as tm  # noqa: E402
import orgacell_modules_preflight as pf  # noqa: E402
import gene_modules as gm  # noqa: E402

LINES = {"jurkat_with_modules": ("W_jurkat_obs", True), "cellgemma_plain": ("W_k562_cellgemma", False)}
WORLD_KINDS = ("null", "signature")
WORLDS = 5
N_NULL_SETS = 199
ALPHA_PRIMARY = 0.05 / 2
_W = {}


def jobs(worlds=WORLDS, n_null=N_NULL_SETS):
    """(line, world kind, seed, copies); every (line, kind) has its own block of seeds."""
    return [(line, kind, 60000 + 1000 * (2 * i + j) + w, n_null)
            for i, line in enumerate(LINES) for j, kind in enumerate(WORLD_KINDS) for w in range(worlds)]


def _one(args):
    line, kind, seed, n_null = args
    t0 = time.time()
    W = _W[line]
    secs, src, designated, _ = pf.make_world(seed, kind, W, _W["genes"], _W["M"], _W["mod_genes"],
                                             _W.get("sizes", pf.SIZES), _W.get("n_extra", pf.N_EXTRA),
                                             _W.get("f", pf.F_PLANTED))
    extra = (_W["M"], _W["mod_genes"]) if LINES[line][1] else None
    res = tm.run_tissue(secs, src, k=pf.N_TARGETS, n_random=n_null, workers=1, extra_baseline=extra)
    s = res["summary"]["real"]
    return {"line": line, "kind": kind, "seed": seed, "p_perm": s["p_perm"], "z": s["z"],
            "mean_gain_real": s["mean_gain_real"], "mean_gain_null": s["mean_gain_null_mean"],
            "targets_as_designed": all(set(v) == set(designated) for v in res["targets"].values()),
            "seconds": round(time.time() - t0, 1)}


def summarise(rows, worlds=WORLDS):
    out = {}
    for line in LINES:
        out[line] = {}
        for kind in WORLD_KINDS:
            p = np.array([r["p_perm"] for r in rows if r["line"] == line and r["kind"] == kind])
            out[line][kind] = {"worlds": int(len(p)), "pass_at_0.025": int((p <= ALPHA_PRIMARY).sum()),
                               "pass_at_0.05": int((p <= 0.05).sum()), "median_p": float(np.median(p)),
                               "median_z": float(np.median([r["z"] for r in rows
                                                            if r["line"] == line and r["kind"] == kind]))}
        ok = out[line]["null"]["pass_at_0.025"] <= 1 and out[line]["signature"]["pass_at_0.025"] >= worlds - 1
        out[line]["verdict"] = "REGISTRABLE" if ok else "NOT REGISTRABLE"
    return out


def load(sig_path, gmt_path):
    with np.load(sig_path, allow_pickle=False) as z:
        _W["genes"] = [str(g) for g in z["genes"]]
        for line, (key, _) in LINES.items():
            _W[line] = z[key].astype(np.float64)
    _W["M"], _W["mod_genes"], _W["names"] = gm.module_matrix(gm.read_gmt(gmt_path))


def run(sig_path, gmt_path, out, procs=3):
    load(sig_path, gmt_path)
    with Pool(procs, maxtasksperchild=1) as pool:      # a fresh process per world frees its memory
        rows = []
        for r in pool.imap_unordered(_one, jobs()):
            rows.append(r)
            print(r, flush=True)
    order = {k: i for i, k in enumerate((j[0], j[1], j[2]) for j in jobs())}
    rows.sort(key=lambda r: order[(r["line"], r["kind"], r["seed"])])
    summary = summarise(rows)
    res = {"lines": {k: list(v) for k, v in LINES.items()}, "worlds_per_kind": WORLDS, "null_sets": N_NULL_SETS,
           "alpha_primary": ALPHA_PRIMARY, "f_planted": pf.F_PLANTED, "rows": rows, "summary": summary,
           "all_targets_as_designed": all(r["targets_as_designed"] for r in rows)}
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(summary, indent=1))
    return res


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    js = jobs()
    ck("20 worlds: 5 per line and kind, every one with its own seed",
       len(js) == 20 and len({j[2] for j in js}) == 20
       and all(sum(1 for j in js if j[:2] == (line, k)) == 5 for line in LINES for k in WORLD_KINDS))
    r = np.random.default_rng(0)
    genes = [f"g{i}" for i in range(300)]
    mod_genes = [f"g{i}" for i in range(250, 300)] + [f"m{i}" for i in range(60)]
    M = np.zeros((4, len(mod_genes)), np.float32)
    for i in range(4):
        M[i, r.choice(len(mod_genes), 25, replace=False)] = 1.0
    _W.update(genes=genes, M=M, mod_genes=mod_genes, sizes=(150, 170), n_extra=40, f=0.5,
              jurkat_with_modules=r.normal(size=(8, 300)), cellgemma_plain=r.normal(size=(8, 300)))
    seen, orig = [], tm.run_tissue

    def spy(*a, **k):
        seen.append((a[1]["real"][0], k.get("extra_baseline")))
        return orig(*a, **k)

    tm.run_tissue = spy
    try:
        rows = [_one((line, kind, 3, 5)) for line in LINES for kind in WORLD_KINDS]
    finally:
        tm.run_tissue = orig
    ck("each line uses its own signature matrix; module scores join the baseline for the Jurkat line only",
       all(seen[i][0] is _W["jurkat_with_modules"] and seen[i][1] is not None for i in (0, 1))
       and all(seen[i][0] is _W["cellgemma_plain"] and seen[i][1] is None for i in (2, 3)))
    ck("designated targets are the ones the rule selects; each world returns one exact p",
       all(x["targets_as_designed"] for x in rows) and all(x["p_perm"] in [i / 6 for i in range(1, 7)] for x in rows))

    def fake(p_null, p_sig):
        return [{"line": line, "kind": k, "seed": i, "p_perm": p, "z": 0.0}
                for line in LINES for k, ps in (("null", p_null), ("signature", p_sig)) for i, p in enumerate(ps)]

    good = summarise(fake([0.5, 0.3, 0.9, 0.02, 0.6], [0.005, 0.005, 0.025, 0.01, 0.2]))
    weak = summarise(fake([0.5, 0.3, 0.9, 0.02, 0.6], [0.005, 0.005, 0.03, 0.01, 0.2]))
    hot = summarise(fake([0.5, 0.02, 0.9, 0.02, 0.6], [0.005] * 5))
    ck("verdict per line: at most 1 null pass and at least 4 signature passes of 5, at p <= 0.025",
       good["cellgemma_plain"]["verdict"] == "REGISTRABLE" and good["cellgemma_plain"]["null"]["pass_at_0.025"] == 1
       and weak["jurkat_with_modules"]["verdict"] == "NOT REGISTRABLE" and hot["cellgemma_plain"]["verdict"] == "NOT REGISTRABLE")
    for k in ("sizes", "n_extra", "f"):
        _W.pop(k)
    print(f"\nRESERVE PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    run(sys.argv[1], sys.argv[2], sys.argv[3], procs=int(sys.argv[4]) if len(sys.argv) > 4 else 3)
