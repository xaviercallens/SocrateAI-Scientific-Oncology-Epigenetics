#!/usr/bin/env python3
"""Follow-up of the observed-data run: protocol/OBS-T4-CELLGEMMA-K562-CELLS.md.

Written 2026-12-05 by a language model (Claude). Not human-checked.

For the first 40 knockdowns of the observed-data list, one more draw on control
cell 1 and one on control cell 2 (new seeds). Together with the cell-0 draw of
the first run, each knockdown then has three draws on three control cells,
averaged as score_pearson_delta.evaluate averages them. Compared with the
single-cell score and with the mean shift and wrong-knockdown rivals on the same
cells. Reported, not gates.

    python3 -I -B t4_cellgemma_obs_cells.py --selftest
    python3 -I -B t4_cellgemma_obs_cells.py --run --out-dir D --stop-new-rows-at T
    python3 -I -B t4_cellgemma_obs_cells.py --analyse --out-dir D --first-run-dir F
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import io
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import t4_cellgemma_obs as obs  # noqa: E402

import numpy as np  # noqa: E402

v, n, runner, sp = obs.v, obs.n, obs.runner, obs.sp
RULES = os.path.join(HERE, "..", "protocol", "OBS-T4-CELLGEMMA-K562-CELLS.md")
N_KNOCKDOWNS = 40
CELLS = (1, 2)
SEED_BASE = 20261207


def build_plan(kg: dict, symbols) -> list[dict]:
    rows = []
    for c in CELLS:                       # all of cell 1 first, then cell 2
        for i, g in enumerate(symbols[:N_KNOCKDOWNS]):
            rid = f"OBSC{c}_{i:03d}_{g}"
            rows.append({"row_id": rid, "repeat": 0, "kind": "observed_cell",
                         "decoder": n.K562, "symbol": g, "cell_idx": c,
                         "perturbation_text": f"Gene knockdown: {runner.kg_sentence(kg, g)}",
                         "seed": runner.row_seed(rid, 0, base=SEED_BASE)})
    return rows


def cell_ctx(model_dir: str, controls: dict, cell: int) -> dict:
    with open(os.path.join(model_dir, "decoders", n.K562, "mean_delta_global.json")) as fh:
        md = json.load(fh)
    genes, ctrl, base = runner.load_control_cell(controls, n.K562, cell, md)
    return {"genes": genes, "ctrl": ctrl, "baseline": base}


def load_all(model_dir: str, h5ad: str | None = None):
    h5ad = h5ad or obs.H5AD
    controls, kg = n.load_inputs(model_dir)
    rows = build_plan(kg, obs.population(kg, h5ad))
    d = os.path.join(model_dir, "decoders", n.K562)
    ctx = {n.K562: {"files": {x: n.sha_file(os.path.join(d, x)) for x in
                              ("config.json", "model.safetensors", "mean_delta_global.json")}}}
    cells = {c: cell_ctx(model_dir, controls, c) for c in CELLS}
    for r in rows:
        c = cells[r["cell_idx"]]
        r["prompt"] = runner.build_prompt(r["perturbation_text"], c["genes"], c["ctrl"], c["baseline"])
        r["prompt_sha256"] = n.sha_bytes(r["prompt"].encode())
    identity = {
        "cells_sha256": n.sha_file(os.path.abspath(__file__)),
        "rules_sha256": n.sha_file(RULES),
        "obs_sha256": n.sha_file(obs.__file__),
        "v3_sha256": n.sha_file(v.__file__),
        "runner_sha256": runner.runner_sha256(),
        "model_commit": runner.PINNED_COMMIT,
        "quantisation": runner.quantisation_label("bf16"),
        "temperature": runner.TEMPERATURE, "max_new_tokens": v.MAX_NEW,
        "seed_base": SEED_BASE, "cells": list(CELLS),
        "h5ad_sha256": n.sha_file(h5ad),
        "controls_sha256": n.sha_file(os.path.join(model_dir, "controls_sample.json")),
        "kg_sha256": n.sha_file(os.path.join(model_dir, "kg_sentences.json")),
    }
    return rows, ctx, identity


def read_texts(load, model_dir, out_dir) -> dict:
    rows, ctx, identity = load(model_dir)
    got = {}
    for r in rows:
        body = n.read_checkpoint(os.path.join(out_dir, "rows", n.row_key(r) + ".raw.json"),
                                 n.fingerprint(identity, ctx, r))
        if body is not None:
            got[(r["symbol"], r.get("cell_idx", n.CELL_IDX))] = body["raw_text"]
    return got


def analyse(model_dir: str, out_dir: str, first_dir: str, h5ad: str | None = None) -> dict:
    h5ad = h5ad or obs.H5AD
    runner.MODEL_DIR = model_dir
    controls, kg = n.load_inputs(model_dir)
    symbols = obs.population(kg, h5ad)[:N_KNOCKDOWNS]
    texts = read_texts(lambda m: obs.load_all(m, h5ad), model_dir, first_dir)
    texts.update(read_texts(lambda m: load_all(m, h5ad), model_dir, out_dir))
    genes, cells, md = sp.load_model_inputs(model_dir)
    obsd = sp.observed_deltas(obs.load_bulk(h5ad), genes, cells, "anchored")
    keep, deltas = obsd["keep"], obsd["deltas"]
    dec, _ = runner.load_decoder(n.K562)
    vocab = set(genes)
    allc = (n.CELL_IDX,) + CELLS
    ctxs = {c: cell_ctx(model_dir, controls, c) for c in allc}

    def residual(text, c):
        short, _ = v.truncate(text, vocab)
        x = ctxs[c]
        return runner.reconstruct(short, x["genes"], x["ctrl"], x["baseline"], dec)[1].astype(np.float64)

    use = [g for g in symbols if g in deltas and all((g, c) in texts for c in allc)]
    listing = {g: [c for c in allc if (g, c) in texts] for g in symbols}
    if len(use) < 3:
        return {"n_complete": len(use), "available": listing}
    truth = np.stack([deltas[g] for g in use])
    idx = list(allc)
    res3 = {g: np.stack([residual(texts[(g, c)], c) for c in allc]) for g in use}
    arms = {
        "model": np.stack([sp.predicted_delta(cells[idx], md, res3[g])[keep] for g in use]),
        "model_cell0_only": np.stack([sp.predicted_delta(cells[[idx[0]]], md, res3[g][:1])[keep]
                                      for g in use]),
        "mean_shift": np.stack([sp.predicted_delta(cells[idx], md)[keep] for _ in use]),
        "mean_shift_cell0_only": np.stack([sp.predicted_delta(cells[[idx[0]]], md)[keep]
                                           for _ in use]),
    }
    out = obs.compare(truth, arms)
    # draw-to-draw agreement of the model's own predicted deltas, per knockdown
    agree = []
    for g in use:
        p = [sp.predicted_delta(cells[[c]], md, res3[g][k:k + 1])[keep] for k, c in enumerate(allc)]
        agree.append(np.mean([sp.pearson(p[a], p[b]) for a in range(3) for b in range(a + 1, 3)]))
    out["model_self_agreement_across_cells"] = obs.boot_ci(np.array(agree))
    result = {"header": {"label": "MODEL PREDICTION vs Replogle 2022 K562 essential bulk; "
                         "overlap with training UNKNOWN; reported, not gates",
                         "gate_file": "protocol/OBS-T4-CELLGEMMA-K562-CELLS.md",
                         "identity": load_all(model_dir, h5ad)[2], "cells": list(allc)},
              "n_complete": len(use), "symbols": use, "available": listing, **out,
              "sessions": n.read_json_files(out_dir, "session-"),
              "headroom_breach": n.read_json_files(out_dir, "BREACH")}
    n.atomic_write(os.path.join(out_dir, "obs_cells_result.json"), result)
    return result


def selftest() -> int:
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    results: list = []

    def ck(name, cond, detail=""):
        results.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:66s} {detail}")

    g = globals()
    saved = (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder,
             runner.gpu_free_mib, runner.MODEL_DIR, runner.MAX_NEW_TOKENS,
             os.environ.get("CELLGEMMA_DIR"), obs.H5AD, g["N_KNOCKDOWNS"])
    seen: dict = {}
    try:
        with tempfile.TemporaryDirectory() as tmp:
            md = os.path.join(tmp, "model")
            os.makedirs(md)
            controls = n._mock_model_dir(md)
            c = controls["k562"]
            rng = np.random.default_rng(5)
            c["cells"] += [{"expression": list(np.array(c["cells"][0]["expression"])
                                               * rng.uniform(.8, 1.2, len(c["genes"])))}
                           for _ in range(2)]
            json.dump(controls, open(os.path.join(md, "controls_sample.json"), "w"))
            names = [x.upper() for x in c["genes"]]
            kg = json.load(open(os.path.join(md, "kg_sentences.json")))
            h5 = os.path.join(tmp, "screen.npz")
            obs._mock_h5ad(h5, names, [x for x in names if x.startswith("GENE")][:12], rng)
            obs.H5AD = h5
            g["N_KNOCKDOWNS"] = 8

            class Decoder:
                def __call__(self, feats, ctrl_vals):
                    return (feats[:, 0] * 2 - 1) / (1 + feats[:, 1] / 20.0)

            def fake_load(wd, **kw):
                seen.update(kw)
                return n._StandInTok(names), n._StandInModel(len(names), 1.5, 0.3), {}

            @contextlib.contextmanager
            def lease(ttl):
                yield

            v.clear_gpu, v.shared_lease = (lambda: []), lease
            runner.load_model, runner.load_decoder = fake_load, lambda name: (Decoder(), {})
            runner.gpu_free_mib = lambda: 14909
            os.environ["CELLGEMMA_DIR"] = md
            plan = build_plan(kg, obs.population(kg, h5))
            ck("plan: 8 knockdowns on cell 1, then the same on cell 2",
               [r["cell_idx"] for r in plan] == [1] * 8 + [2] * 8
               and [r["symbol"] for r in plan[:8]] == obs.population(kg, h5)[:8])
            full = load_all(md, h5)[0]
            ck("the same knockdown gets a different prompt on another control cell",
               full[0]["symbol"] == full[8]["symbol"]
               and full[0]["prompt_sha256"] != full[8]["prompt_sha256"])
            first, out = os.path.join(tmp, "first"), os.path.join(tmp, "out")
            later = (v.utc_now() + dt.timedelta(hours=1)).isoformat()
            with contextlib.redirect_stdout(io.StringIO()):
                obs.main(["--run", "--out-dir", first, "--stop-new-rows-at", later])
                v.load_all = None
                rc = main(["--run", "--out-dir", out, "--stop-new-rows-at", later])
                rc2 = main(["--analyse", "--out-dir", out, "--first-run-dir", first])
            res = json.load(open(os.path.join(out, "obs_cells_result.json")))
            ck("first run + this run give 8 knockdowns with three cells each",
               rc == 0 and rc2 == 0 and res["n_complete"] == 8, f"rc={rc},{rc2}")
            ck("arms: three-cell model, single-cell model, both mean shifts, wrong knockdown",
               set(res["mean_r"]) == {"model", "model_cell0_only", "mean_shift",
                                     "mean_shift_cell0_only", "model_wrong_knockdown"})
            ck("cap and lease settings are version 3's", seen.get("cap_mib") == 12900)
            shutil.rmtree(os.path.join(first, "rows"))
            ck("without the cell-0 draws of the first run nothing is scored",
               analyse(md, out, first, h5)["n_complete"] == 0)
    finally:
        (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder,
         runner.gpu_free_mib, runner.MODEL_DIR, runner.MAX_NEW_TOKENS, env, obs.H5AD,
         g["N_KNOCKDOWNS"]) = saved
        if env is None:
            os.environ.pop("CELLGEMMA_DIR", None)
        else:
            os.environ["CELLGEMMA_DIR"] = env
    print(f"\nOBS-CELLS SELF-TEST (stand-ins, no GPU, no weights): {sum(results)}/{len(results)} pass")
    print(f"sha256: {n.sha_file(os.path.abspath(__file__))}")
    return 0 if all(results) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    for m in ("selftest", "run", "analyse", "prompt-lengths"):
        mode.add_argument(f"--{m}", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--first-run-dir")
    ap.add_argument("--stop-new-rows-at")
    args = ap.parse_args(argv)
    try:
        if args.selftest:
            return selftest()
        model_dir = os.environ.get("CELLGEMMA_DIR", "")
        if not os.path.isdir(model_dir):
            ap.error("set CELLGEMMA_DIR")
        runner.MODEL_DIR = model_dir
        if args.prompt_lengths:
            from transformers import AutoTokenizer
            tok = AutoTokenizer.from_pretrained(model_dir, local_files_only=True)
            rows = load_all(model_dir)[0]
            m = sorted(len(tok(r["prompt"])["input_ids"]) for r in rows)
            print("prompt tokens min", m[0], "median", m[len(m) // 2], "max", m[-1])
            return 0
        if not args.out_dir:
            ap.error("--out-dir is required")
        if args.run:
            stop = dt.datetime.fromisoformat(args.stop_new_rows_at.replace("Z", "+00:00"))
            v.load_all = lambda md: load_all(md, obs.H5AD)
            v.LEASE_HOLDER = "cellgemma-obs-cells"
            return v.run(model_dir, args.out_dir, stop)
        if not args.first_run_dir:
            ap.error("--analyse needs --first-run-dir")
        res = analyse(model_dir, args.out_dir, args.first_run_dir)
        print("complete knockdowns (3 cells):", res["n_complete"])
        for k, x in res.get("model_minus", {}).items():
            print(f"model minus {k:30s} {x['mean']:+.4f}  CI95 "
                  f"[{x['ci95'][0]:+.4f}, {x['ci95'][1]:+.4f}]")
        return 0
    except n.Refusal as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
