#!/usr/bin/env python3
"""CellGemma confirmatory run: protocol/CONFIRM-T4-CELLGEMMA-K562.md.

Written 2026-12-06 by a language model (Claude). Not human-checked.

180 fresh K562 essential knockdowns (not among the 150 of the observed-data run), knockdown-major:
control cells 0, 1, 2 with one decode each; then, for the first 40, two more decodes on cell 0.
Verdict by the owner's threshold: PASS if the 95 % bootstrap CI of model_3cells minus
mean_shift_3cells is above 0 (NOT_EVALUABLE under 40 complete knockdowns).

    python3 -I -B t4_cellgemma_confirm.py --selftest
    python3 -I -B t4_cellgemma_confirm.py --plan
    python3 -I -B t4_cellgemma_confirm.py --run --out-dir D --stop-new-rows-at T
    python3 -I -B t4_cellgemma_confirm.py --analyse --out-dir D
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
import t4_cellgemma_obs_cells as oc  # noqa: E402

import numpy as np  # noqa: E402

v, n, runner, sp = obs.v, obs.n, obs.runner, obs.sp
RULES = os.path.join(HERE, "..", "protocol", "CONFIRM-T4-CELLGEMMA-K562.md")
TAG = "confirm-k562-essential-v1"
N_KD, N_SEP = 180, 40
CELLS = (0, 1, 2)
SEP_REPEATS = (1, 2)
SEED_BASE = 20261208
MIN_COMPLETE = 40


def population(kg: dict, h5ad: str) -> list[str]:
    seen = set(obs.population(kg, h5ad))          # the 150 already scored
    pool = [g for g in obs.screen_targets(h5ad)
            if g in kg and g not in obs.EXCLUDED and g not in seen]
    return n.hash_order(pool, TAG)[:N_KD]


def build_plan(kg: dict, symbols) -> list[dict]:
    rows = []

    def add(i, g, c, rep):
        rid = f"CONF_{i:03d}_{g}_c{c}"
        rows.append({"row_id": rid, "repeat": rep, "kind": "confirm", "decoder": n.K562,
                     "symbol": g, "cell_idx": c,
                     "perturbation_text": f"Gene knockdown: {runner.kg_sentence(kg, g)}",
                     "seed": runner.row_seed(rid, rep, base=SEED_BASE)})

    for i, g in enumerate(symbols):               # knockdown-major primary rows
        for c in CELLS:
            add(i, g, c, 0)
    for rep in SEP_REPEATS:                       # then the separating rows
        for i, g in enumerate(symbols[:N_SEP]):
            add(i, g, 0, rep)
    return rows


def load_all(model_dir: str, h5ad: str | None = None):
    h5ad = h5ad or obs.H5AD
    controls, kg = n.load_inputs(model_dir)
    rows = build_plan(kg, population(kg, h5ad))
    d = os.path.join(model_dir, "decoders", n.K562)
    ctx = {n.K562: {"files": {x: n.sha_file(os.path.join(d, x)) for x in
                              ("config.json", "model.safetensors", "mean_delta_global.json")}}}
    cells = {c: oc.cell_ctx(model_dir, controls, c) for c in CELLS}
    for r in rows:
        c = cells[r["cell_idx"]]
        r["prompt"] = runner.build_prompt(r["perturbation_text"], c["genes"], c["ctrl"], c["baseline"])
        r["prompt_sha256"] = n.sha_bytes(r["prompt"].encode())
    identity = {
        "confirm_sha256": n.sha_file(os.path.abspath(__file__)),
        "rules_sha256": n.sha_file(RULES),
        "obs_sha256": n.sha_file(obs.__file__),
        "obs_cells_sha256": n.sha_file(oc.__file__),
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


def read_texts(model_dir, out_dir, h5ad) -> dict:
    rows, ctx, identity = load_all(model_dir, h5ad)
    got = {}
    for r in rows:
        body = n.read_checkpoint(os.path.join(out_dir, "rows", n.row_key(r) + ".raw.json"),
                                 n.fingerprint(identity, ctx, r))
        if body is not None:
            got[(r["symbol"], r["cell_idx"], r["repeat"])] = body["raw_text"]
    return got


def verdict(model_minus_mean_shift: dict | None, n_complete: int) -> str:
    if n_complete < MIN_COMPLETE or model_minus_mean_shift is None:
        return "NOT_EVALUABLE"
    return "PASS" if model_minus_mean_shift["ci95"][0] > 0 else "FAIL"


def analyse(model_dir: str, out_dir: str, h5ad: str | None = None) -> dict:
    h5ad = h5ad or obs.H5AD
    runner.MODEL_DIR = model_dir
    controls, kg = n.load_inputs(model_dir)
    symbols = population(kg, h5ad)
    texts = read_texts(model_dir, out_dir, h5ad)
    genes, cells, md = sp.load_model_inputs(model_dir)
    o = sp.observed_deltas(obs.load_bulk(h5ad), genes, cells, "anchored")
    keep, deltas = o["keep"], o["deltas"]
    total = sum(deltas.values())
    dec, _ = runner.load_decoder(n.K562)
    vocab = set(genes)
    ctxs = {c: oc.cell_ctx(model_dir, controls, c) for c in CELLS}

    def residual(text, c):
        short, _ = v.truncate(text, vocab)
        x = ctxs[c]
        return runner.reconstruct(short, x["genes"], x["ctrl"], x["baseline"], dec)[1].astype(np.float64)

    use = [g for g in symbols if g in deltas and all((g, c, 0) in texts for c in CELLS)]
    result = {"header": {"label": "MODEL PREDICTION vs Replogle 2022 K562 essential bulk; "
                         "probably in training; verdict by the owner's threshold",
                         "gate_file": "protocol/CONFIRM-T4-CELLGEMMA-K562.md",
                         "identity": load_all(model_dir, h5ad)[2]},
              "n_planned": len(symbols), "n_complete": len(use),
              "sessions": n.read_json_files(out_dir, "session-"),
              "headroom_breach": n.read_json_files(out_dir, "BREACH")}
    if len(use) >= 3:
        idx = list(CELLS)
        res = {g: np.stack([residual(texts[(g, c, 0)], c) for c in CELLS]) for g in use}
        truth = np.stack([deltas[g] for g in use])
        arms = {
            "model": np.stack([sp.predicted_delta(cells[idx], md, res[g])[keep] for g in use]),
            "mean_shift": np.stack([sp.predicted_delta(cells[idx], md)[keep] for _ in use]),
            "observed_mean_leave_one_out": np.stack([(total - deltas[g]) / (len(deltas) - 1)
                                                     for g in use]),
            "model_cell0_only": np.stack([sp.predicted_delta(cells[[0]], md, res[g][:1])[keep]
                                          for g in use]),
            "mean_shift_cell0_only": np.stack([sp.predicted_delta(cells[[0]], md)[keep] for _ in use]),
        }
        out = obs.compare(truth, arms)
        result.update(out)
        mm = out["model_minus"]["mean_shift"]
        r = out["per_perturbation_r"]
        result["cell0_only_gain_over_its_mean_shift"] = obs.boot_ci(
            np.array(r["model_cell0_only"]) - np.array(r["mean_shift_cell0_only"]))
        result["verdict"] = verdict(mm, len(use))
        # Cells or averaging: first 40 knockdowns, three decodes on cell 0 vs three cells.
        sep = [g for g in use[:N_SEP] if all((g, 0, k) in texts for k in (0,) + SEP_REPEATS)]
        if len(sep) >= 3:
            t = np.stack([deltas[g] for g in sep])
            seeds = {g: np.stack([residual(texts[(g, 0, k)], 0) for k in (0,) + SEP_REPEATS])
                     for g in sep}
            c0 = cells[[0, 0, 0]]
            a3s = np.stack([sp.predicted_delta(c0, md, seeds[g])[keep] for g in sep])
            ms3s = np.stack([sp.predicted_delta(c0, md)[keep] for _ in sep])
            a3c = np.stack([sp.predicted_delta(cells[idx], md, res[g])[keep] for g in sep])
            ms3c = np.stack([sp.predicted_delta(cells[idx], md)[keep] for _ in sep])
            pr = lambda A: np.array([sp.pearson(A[i], t[i]) for i in range(len(sep))])  # noqa: E731
            g3s, g3c = pr(a3s) - pr(ms3s), pr(a3c) - pr(ms3c)
            result["cells_or_averaging"] = {
                "n": len(sep),
                "gain_3seeds_cell0": obs.boot_ci(g3s),
                "gain_3cells": obs.boot_ci(g3c),
                "gain_3cells_minus_gain_3seeds": obs.boot_ci(g3c - g3s)}
    else:
        result["verdict"] = "NOT_EVALUABLE"
    n.atomic_write(os.path.join(out_dir, "confirm_result.json"), result)
    return result


def selftest() -> int:
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    results: list = []

    def ck(name, cond, detail=""):
        results.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:70s} {detail}")

    g = globals()
    env = os.environ.get("CELLGEMMA_DIR")
    saved = (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder,
             runner.gpu_free_mib, runner.MODEL_DIR, obs.H5AD, obs.N_ROWS,
             g["N_KD"], g["N_SEP"], g["MIN_COMPLETE"], v.load_all)
    seen: dict = {}
    try:
        ck("verdict: CI above 0 passes, below fails, too few is not evaluable",
           verdict({"ci95": [0.001, 0.01]}, 50) == "PASS"
           and verdict({"ci95": [-0.001, 0.01]}, 50) == "FAIL"
           and verdict({"ci95": [0.001, 0.01]}, 39) == "NOT_EVALUABLE")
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
            obs.N_ROWS = 4
            g["N_KD"], g["N_SEP"], g["MIN_COMPLETE"] = 6, 3, 4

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
            first = set(obs.population(kg, h5))
            pop = population(kg, h5)
            ck("fresh knockdowns only: none of the observed-data run's, none excluded",
               len(pop) == 6 and not (set(pop) & first) and not (set(pop) & set(obs.EXCLUDED)))
            plan = build_plan(kg, pop)
            ck("knockdown-major: cells 0,1,2 for each knockdown, then 2 x 3 separating rows",
               [(r["symbol"], r["cell_idx"]) for r in plan[:6]]
               == [(pop[0], 0), (pop[0], 1), (pop[0], 2), (pop[1], 0), (pop[1], 1), (pop[1], 2)]
               and len(plan) == 6 * 3 + 2 * 3
               and all(r["cell_idx"] == 0 and r["repeat"] in (1, 2) for r in plan[18:]))
            ck("every row has its own seed", len({r["seed"] for r in plan}) == len(plan))
            full = load_all(md, h5)[0]
            ck("same knockdown, other cell: different prompt; other repeat: same prompt",
               full[0]["prompt_sha256"] != full[1]["prompt_sha256"]
               and full[0]["prompt_sha256"] == full[18]["prompt_sha256"])
            out = os.path.join(tmp, "out")
            later = (v.utc_now() + dt.timedelta(hours=1)).isoformat()
            with contextlib.redirect_stdout(io.StringIO()):
                rc = main(["--run", "--out-dir", out, "--stop-new-rows-at", later])
                rc2 = main(["--analyse", "--out-dir", out])
            res = json.load(open(os.path.join(out, "confirm_result.json")))
            ck("full stand-in run: 6 complete knockdowns, a verdict, the separating arm",
               rc == 0 and rc2 == 0 and res["n_complete"] == 6
               and res["verdict"] in ("PASS", "FAIL") and res["cells_or_averaging"]["n"] == 3,
               f"rc={rc},{rc2} {res.get('verdict')}")
            ck("arms reported: wrong knockdown, leave-one-out mean, cell-0 pair",
               {"model_wrong_knockdown", "observed_mean_leave_one_out", "mean_shift",
                "model_cell0_only", "mean_shift_cell0_only"} <= set(res["mean_r"]))
            ck("cap is version 3's 12,900 MiB", seen.get("cap_mib") == 12900)
            rows_dir = os.path.join(out, "rows")
            for f in sorted(os.listdir(rows_dir)):
                if "_c1__r0" in f:
                    os.remove(os.path.join(rows_dir, f))
            ck("knockdowns missing a cell are not scored; under the minimum: NOT_EVALUABLE",
               analyse(md, out, h5)["verdict"] == "NOT_EVALUABLE")
    finally:
        (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder,
         runner.gpu_free_mib, runner.MODEL_DIR, obs.H5AD, obs.N_ROWS,
         g["N_KD"], g["N_SEP"], g["MIN_COMPLETE"], v.load_all) = saved
        if env is None:
            os.environ.pop("CELLGEMMA_DIR", None)
        else:
            os.environ["CELLGEMMA_DIR"] = env
    print(f"\nCONFIRM SELF-TEST (stand-ins, no GPU, no weights): {sum(results)}/{len(results)} pass")
    print(f"sha256: {n.sha_file(os.path.abspath(__file__))}")
    return 0 if all(results) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    for m in ("selftest", "plan", "run", "analyse"):
        mode.add_argument(f"--{m}", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--stop-new-rows-at")
    args = ap.parse_args(argv)
    try:
        if args.selftest:
            return selftest()
        model_dir = os.environ.get("CELLGEMMA_DIR", "")
        if not os.path.isdir(model_dir):
            ap.error("set CELLGEMMA_DIR")
        runner.MODEL_DIR = model_dir
        if args.plan:
            rows = load_all(model_dir)[0]
            print(len(rows), "rows; first:", [r["row_id"] + f"__r{r['repeat']}" for r in rows[:4]],
                  "last:", rows[-1]["row_id"] + f"__r{rows[-1]['repeat']}")
            return 0
        if not args.out_dir:
            ap.error("--out-dir is required")
        if args.run:
            stop = dt.datetime.fromisoformat(args.stop_new_rows_at.replace("Z", "+00:00"))
            v.load_all = lambda md: load_all(md, obs.H5AD)
            v.LEASE_HOLDER = "cellgemma-confirm"
            return v.run(model_dir, args.out_dir, stop)
        res = analyse(model_dir, args.out_dir)
        print("complete knockdowns:", res["n_complete"], "verdict:", res["verdict"])
        for k, x in res.get("model_minus", {}).items():
            print(f"model minus {k:30s} {x['mean']:+.4f}  CI95 [{x['ci95'][0]:+.4f}, {x['ci95'][1]:+.4f}]")
        return 0
    except n.Refusal as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
