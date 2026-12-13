#!/usr/bin/env python3
"""CellGemma replication run: protocol/REPLICATE-T4-CELLGEMMA-CELL0.md.

Written 2026-12-07 by a language model (Claude). Not human-checked.

64 fresh K562 essential knockdowns (none of the observed-data run's 150, none of the confirm run's 180),
knockdown-major: control cell 0, decodes 0, 1, 2. Verdict by the owner's threshold: PASS if the 95 %
bootstrap CI of model (mean of 3 decodes) minus mean shift is above 0; NOT_EVALUABLE under 40.

    python3 -I -B t4_cellgemma_replicate.py --selftest
    python3 -I -B t4_cellgemma_replicate.py --plan
    python3 -I -B t4_cellgemma_replicate.py --run --out-dir D --stop-new-rows-at T
    python3 -I -B t4_cellgemma_replicate.py --analyse --out-dir D
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import t4_cellgemma_confirm as cf  # noqa: E402

import numpy as np  # noqa: E402

obs, oc, v, n, runner, sp = cf.obs, cf.oc, cf.v, cf.n, cf.runner, cf.sp
RULES = os.path.join(HERE, "..", "protocol", "REPLICATE-T4-CELLGEMMA-CELL0.md")
TAG = "replicate-k562-cell0-v1"
N_KD = 64
REPEATS = (0, 1, 2)
SEED_BASE = 20261209
MIN_COMPLETE = 40


def population(kg: dict, h5ad: str) -> list[str]:
    seen = set(obs.population(kg, h5ad)) | set(cf.population(kg, h5ad))
    pool = [g for g in obs.screen_targets(h5ad)
            if g in kg and g not in obs.EXCLUDED and g not in seen]
    return n.hash_order(pool, TAG)[:N_KD]


def build_plan(kg: dict, symbols) -> list[dict]:
    rows = []
    for i, g in enumerate(symbols):
        rid = f"REPL_{i:03d}_{g}_c0"
        for rep in REPEATS:
            rows.append({"row_id": rid, "repeat": rep, "kind": "replicate", "decoder": n.K562,
                         "symbol": g, "cell_idx": 0,
                         "perturbation_text": f"Gene knockdown: {runner.kg_sentence(kg, g)}",
                         "seed": runner.row_seed(rid, rep, base=SEED_BASE)})
    return rows


def load_all(model_dir: str, h5ad: str | None = None):
    h5ad = h5ad or obs.H5AD
    controls, kg = n.load_inputs(model_dir)
    rows = build_plan(kg, population(kg, h5ad))
    d = os.path.join(model_dir, "decoders", n.K562)
    ctx = {n.K562: {"files": {x: n.sha_file(os.path.join(d, x)) for x in
                              ("config.json", "model.safetensors", "mean_delta_global.json")}}}
    c0 = oc.cell_ctx(model_dir, controls, 0)
    for r in rows:
        r["prompt"] = runner.build_prompt(r["perturbation_text"], c0["genes"], c0["ctrl"], c0["baseline"])
        r["prompt_sha256"] = n.sha_bytes(r["prompt"].encode())
    identity = {
        "replicate_sha256": n.sha_file(os.path.abspath(__file__)),
        "confirm_sha256": n.sha_file(cf.__file__),
        "rules_sha256": n.sha_file(RULES),
        "obs_sha256": n.sha_file(obs.__file__),
        "obs_cells_sha256": n.sha_file(oc.__file__),
        "v3_sha256": n.sha_file(v.__file__),
        "runner_sha256": runner.runner_sha256(),
        "model_commit": runner.PINNED_COMMIT,
        "quantisation": runner.quantisation_label("bf16"),
        "temperature": runner.TEMPERATURE, "max_new_tokens": v.MAX_NEW,
        "seed_base": SEED_BASE, "cell": 0, "repeats": list(REPEATS),
        "h5ad_sha256": n.sha_file(h5ad),
        "controls_sha256": n.sha_file(os.path.join(model_dir, "controls_sample.json")),
        "kg_sha256": n.sha_file(os.path.join(model_dir, "kg_sentences.json")),
    }
    return rows, ctx, identity


def verdict(mm: dict | None, n_complete: int) -> str:
    if n_complete < MIN_COMPLETE or mm is None:
        return "NOT_EVALUABLE"
    return "PASS" if mm["ci95"][0] > 0 else "FAIL"


def analyse(model_dir: str, out_dir: str, h5ad: str | None = None) -> dict:
    h5ad = h5ad or obs.H5AD
    runner.MODEL_DIR = model_dir
    controls, kg = n.load_inputs(model_dir)
    rows, ctx, identity = load_all(model_dir, h5ad)
    texts = {}
    for r in rows:
        body = n.read_checkpoint(os.path.join(out_dir, "rows", n.row_key(r) + ".raw.json"),
                                 n.fingerprint(identity, ctx, r))
        if body is not None:
            texts[(r["symbol"], r["repeat"])] = body["raw_text"]
    symbols = population(kg, h5ad)
    genes, cells, md = sp.load_model_inputs(model_dir)
    o = sp.observed_deltas(obs.load_bulk(h5ad), genes, cells, "anchored")
    keep, deltas = o["keep"], o["deltas"]
    total = sum(deltas.values())
    dec, _ = runner.load_decoder(n.K562)
    vocab = set(genes)
    x = oc.cell_ctx(model_dir, controls, 0)

    def residual(text):
        short, _ = v.truncate(text, vocab)
        return runner.reconstruct(short, x["genes"], x["ctrl"], x["baseline"], dec)[1].astype(np.float64)

    use = [g for g in symbols if g in deltas and all((g, k) in texts for k in REPEATS)]
    result = {"header": {"label": "MODEL PREDICTION vs Replogle 2022 K562 essential bulk; "
                         "probably in training; verdict by the owner's threshold",
                         "gate_file": "protocol/REPLICATE-T4-CELLGEMMA-CELL0.md",
                         "identity": identity},
              "n_planned": len(symbols), "n_complete": len(use),
              "sessions": n.read_json_files(out_dir, "session-"),
              "headroom_breach": n.read_json_files(out_dir, "BREACH")}
    if len(use) >= 3:
        res = {g: np.stack([residual(texts[(g, k)]) for k in REPEATS]) for g in use}
        truth = np.stack([deltas[g] for g in use])
        c3, c2, c1 = cells[[0, 0, 0]], cells[[0, 0]], cells[[0]]
        arms = {
            "model": np.stack([sp.predicted_delta(c3, md, res[g])[keep] for g in use]),
            "mean_shift": np.stack([sp.predicted_delta(c3, md)[keep] for _ in use]),
            "observed_mean_leave_one_out": np.stack([(total - deltas[g]) / (len(deltas) - 1) for g in use]),
            "model_1_decode": np.stack([sp.predicted_delta(c1, md, res[g][:1])[keep] for g in use]),
            "model_2_decodes": np.stack([sp.predicted_delta(c2, md, res[g][:2])[keep] for g in use]),
        }
        out = obs.compare(truth, arms)
        result.update(out)
        r = out["per_perturbation_r"]
        ms = np.array(r["mean_shift"])
        result["gain_by_number_of_decodes"] = {
            "1": obs.boot_ci(np.array(r["model_1_decode"]) - ms),
            "2": obs.boot_ci(np.array(r["model_2_decodes"]) - ms),
            "3": obs.boot_ci(np.array(r["model"]) - ms)}
        result["verdict"] = verdict(out["model_minus"]["mean_shift"], len(use))
    else:
        result["verdict"] = "NOT_EVALUABLE"
    n.atomic_write(os.path.join(out_dir, "replicate_result.json"), result)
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
             cf.N_KD, g["N_KD"], g["MIN_COMPLETE"], v.load_all)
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
            obs._mock_h5ad(h5, names, [x for x in names if x.startswith("GENE")][:14], rng)
            obs.H5AD = h5
            obs.N_ROWS = 4
            cf.N_KD = 4
            g["N_KD"], g["MIN_COMPLETE"] = 5, 4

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
            used = set(obs.population(kg, h5)) | set(cf.population(kg, h5))
            pop = population(kg, h5)
            ck("fresh knockdowns only: none of the two earlier runs', none excluded",
               len(pop) == 5 and not (set(pop) & used) and not (set(pop) & set(obs.EXCLUDED)),
               f"{len(pop)} {set(pop) & used}")
            plan = build_plan(kg, pop)
            ck("knockdown-major: cell 0, repeats 0,1,2 per knockdown",
               [(r["symbol"], r["repeat"]) for r in plan[:4]]
               == [(pop[0], 0), (pop[0], 1), (pop[0], 2), (pop[1], 0)]
               and len(plan) == 15 and all(r["cell_idx"] == 0 for r in plan))
            ck("every row has its own seed", len({r["seed"] for r in plan}) == len(plan))
            full = load_all(md, h5)[0]
            ck("repeats of a knockdown share the prompt", full[0]["prompt_sha256"] == full[2]["prompt_sha256"]
               and full[0]["prompt_sha256"] != full[3]["prompt_sha256"])
            out = os.path.join(tmp, "out")
            later = (v.utc_now() + dt.timedelta(hours=1)).isoformat()
            with contextlib.redirect_stdout(io.StringIO()):
                rc = main(["--run", "--out-dir", out, "--stop-new-rows-at", later])
                rc2 = main(["--analyse", "--out-dir", out])
            res = json.load(open(os.path.join(out, "replicate_result.json")))
            ck("full stand-in run: 5 complete knockdowns, a verdict, gains by number of decodes",
               rc == 0 and rc2 == 0 and res["n_complete"] == 5 and res["verdict"] in ("PASS", "FAIL")
               and set(res["gain_by_number_of_decodes"]) == {"1", "2", "3"},
               f"rc={rc},{rc2} {res.get('verdict')}")
            ck("arms reported: wrong knockdown, leave-one-out mean",
               {"model_wrong_knockdown", "observed_mean_leave_one_out", "mean_shift"} <= set(res["mean_r"]))
            ck("cap is version 3's 12,900 MiB", seen.get("cap_mib") == 12900)
            for f in sorted(os.listdir(os.path.join(out, "rows"))):
                if "__r2" in f:
                    os.remove(os.path.join(out, "rows", f))
            ck("knockdowns missing a decode are not scored; under the minimum: NOT_EVALUABLE",
               analyse(md, out, h5)["verdict"] == "NOT_EVALUABLE")
    finally:
        (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder,
         runner.gpu_free_mib, runner.MODEL_DIR, obs.H5AD, obs.N_ROWS,
         cf.N_KD, g["N_KD"], g["MIN_COMPLETE"], v.load_all) = saved
        if env is None:
            os.environ.pop("CELLGEMMA_DIR", None)
        else:
            os.environ["CELLGEMMA_DIR"] = env
    print(f"\nREPLICATE SELF-TEST (stand-ins, no GPU, no weights): {sum(results)}/{len(results)} pass")
    print(f"sha256: {n.sha_file(os.path.abspath(__file__))}")
    return 0 if all(results) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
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
            v.LEASE_HOLDER = "cellgemma-replicate"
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
