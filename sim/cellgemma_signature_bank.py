#!/usr/bin/env python3
"""CellGemma signature bank: the confirmatory run's predictions, stored decode by decode.

Written 2026-12-07 by a language model (Claude). Not human-checked.

Reads the 620 checkpointed rows of cellgemma_runs/confirm_941e6b7 through its FROZEN code copy (so
the fingerprints match), and stores, for each knockdown:
  - every decode's residual (decoder genes) and predicted delta (scored genes),
  - the mean shift per control cell, and the observed anchored delta (Replogle 2022 K562 bulk).
MODEL PREDICTION. These knockdowns were probably in CellGemma's training.

Usage rule learnt from the run (results/t4_confirm_k562_20261207_facts.md): one decode does NOT
beat the mean shift; the AVERAGE OF SEVERAL DECODES does (+0.0108 with 3). `prediction()` therefore
averages k decodes by default (k = all available, at least 3), and refuses k = 1 unless asked.

    python3 -I -B sim/cellgemma_signature_bank.py --selftest
    python3 -I -B sim/cellgemma_signature_bank.py --build RUN_DIR OUT.npz MANIFEST.json
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

import numpy as np

MIN_DECODES = 3


def prediction(bank: dict, symbol: str, k: int | None = None, allow_single: bool = False):
    """Average of the first k decodes' predicted deltas for one knockdown (scored genes)."""
    idx = np.flatnonzero(bank["row_symbol"] == symbol)
    if idx.size == 0:
        raise KeyError(symbol)
    k = idx.size if k is None else k
    if k < MIN_DECODES and not allow_single:
        raise ValueError(f"k={k}: one or two decodes do not beat the mean shift; "
                         f"use k >= {MIN_DECODES} or allow_single=True")
    if k > idx.size:
        raise ValueError(f"only {idx.size} decodes stored for {symbol}")
    return bank["pred_delta"][idx[:k]].mean(axis=0)


def load(path: str) -> dict:
    with np.load(path, allow_pickle=False) as z:
        return {k: z[k] for k in z.files}


def build(run_dir: str, out_npz: str, manifest: str) -> dict:
    frozen = os.path.join(run_dir, "frozen", "sim")
    sys.path.insert(0, frozen)
    import t4_cellgemma_confirm as cf  # frozen copy
    obs, n, runner, sp, v, oc = cf.obs, cf.n, cf.runner, cf.sp, cf.v, cf.oc
    md_dir = os.environ["CELLGEMMA_DIR"]
    runner.MODEL_DIR = md_dir
    rows, ctx, identity = cf.load_all(md_dir, obs.H5AD)
    controls, kg = n.load_inputs(md_dir)
    genes, cells, md = sp.load_model_inputs(md_dir)
    o = sp.observed_deltas(obs.load_bulk(obs.H5AD), genes, cells, "anchored")
    keep, deltas = o["keep"], o["deltas"]
    dec, _ = runner.load_decoder(n.K562)
    vocab = set(genes)
    ctxs = {c: oc.cell_ctx(md_dir, controls, c) for c in cf.CELLS}
    out_dir = os.path.join(run_dir, "out")
    R, P, sym, cel, rep, seeds = [], [], [], [], [], []
    for r in rows:
        body = n.read_checkpoint(os.path.join(out_dir, "rows", n.row_key(r) + ".raw.json"),
                                 n.fingerprint(identity, ctx, r))
        if body is None:
            continue
        short, _ = v.truncate(body["raw_text"], vocab)
        x = ctxs[r["cell_idx"]]
        res = runner.reconstruct(short, x["genes"], x["ctrl"], x["baseline"], dec)[1].astype(np.float64)
        c = r["cell_idx"]
        R.append(res.astype(np.float32))
        P.append(sp.predicted_delta(cells[[c]], md, res[None])[keep].astype(np.float32))
        sym.append(r["symbol"]); cel.append(c); rep.append(r["repeat"]); seeds.append(r["seed"])
    if len(R) != len(rows):
        raise SystemExit(f"read {len(R)} of {len(rows)} rows")
    symbols = list(dict.fromkeys(sym))
    bank = {
        "row_symbol": np.array(sym), "row_cell": np.array(cel), "row_repeat": np.array(rep),
        "row_seed": np.array(seeds, dtype=np.int64),
        "residual": np.stack(R), "pred_delta": np.stack(P),
        "symbols": np.array(symbols),
        "observed_delta": np.stack([deltas[g] for g in symbols]).astype(np.float32),
        "mean_shift_per_cell": np.stack([sp.predicted_delta(cells[[c]], md)[keep]
                                         for c in cf.CELLS]).astype(np.float32),
        "decoder_genes": np.array(genes), "scored_gene_index": np.asarray(keep),
    }
    np.savez_compressed(out_npz, **bank)
    sha = hashlib.sha256(open(out_npz, "rb").read()).hexdigest()
    man = {"label": "MODEL PREDICTION; CellGemma signature bank v1 from the confirmatory run; "
                    "probably in training; average >= 3 decodes",
           "npz": os.path.abspath(out_npz), "npz_sha256": sha,
           "run_dir": run_dir, "identity": identity,
           "n_rows": len(R), "n_knockdowns": len(symbols),
           "decodes_per_knockdown": {str(k): int(v) for k, v in
                                     zip(*np.unique(np.unique(sym, return_counts=True)[1],
                                                    return_counts=True))},
           "shapes": {k: list(a.shape) for k, a in bank.items()},
           "fields": {"residual": "per decode, decoder genes", "pred_delta": "per decode, scored genes",
                      "observed_delta": "Replogle 2022 anchored, scored genes",
                      "mean_shift_per_cell": "cells 0,1,2, scored genes"}}
    json.dump(man, open(manifest, "w"), indent=1)
    return man


def selftest() -> int:
    ok = []

    def ck(name, cond):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}")

    bank = {"row_symbol": np.array(["A"] * 5 + ["B"] * 3),
            "pred_delta": np.arange(8, dtype=float)[:, None] * np.ones((8, 2))}
    ck("default averages all stored decodes", np.allclose(prediction(bank, "A"), 2.0))
    ck("k = 3 averages the first three", np.allclose(prediction(bank, "A", 3), 1.0))
    try:
        prediction(bank, "B", 1)
        ck("a single decode is refused by default", False)
    except ValueError:
        ck("a single decode is refused by default", True)
    ck("a single decode only when asked", np.allclose(prediction(bank, "B", 1, allow_single=True), 5.0))
    try:
        prediction(bank, "B", 4)
        ck("asking for more decodes than stored is refused", False)
    except ValueError:
        ck("asking for more decodes than stored is refused", True)
    print(f"\nSIGNATURE BANK SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    if sys.argv[1:2] == ["--build"]:
        print(json.dumps({k: v for k, v in build(*sys.argv[2:5]).items() if k != "identity"}, indent=1))
        sys.exit(0)
    print(__doc__)
