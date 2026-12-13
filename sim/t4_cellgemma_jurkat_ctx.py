#!/usr/bin/env python3
"""CellGemma on Jurkat, context instead of decodes: protocol/JURKAT-CONTEXT-CELLGEMMA-PREREG.md.

Written 2026-12-10 by a language model (Claude). Not human-checked.

A copy of sim/t4_cellgemma_jurkat.py (the first Jurkat run, #334) with one change of design: each of the
same 152 knockdowns is decoded ONCE under each of THREE Jurkat control contexts (micro-pseudobulks 1, 2, 3
of jurkat_controls_v1.json) instead of three times under pseudobulk 0. Same decoder, model, temperature,
knockdown order and measured effects; its own row names and seed base. 456 rows.
Outputs:
  - primary verdict: PASS if the 95 % bootstrap CI of model (mean over the 3 contexts) minus the observed
    leave-one-out mean is above 0 (the contrast the first run did not clear); NOT_EVALUABLE under 40;
  - secondary (paired by knockdown): this model minus the first run's model (pseudobulk 0, 3 decodes),
    recomputed from the first run's stored residuals (--first-run, sha256 pinned);
  - the predicted signatures (mean over contexts) on the shared genes.

    python3 -I -B t4_cellgemma_jurkat_ctx.py --selftest
    python3 -I -B t4_cellgemma_jurkat_ctx.py --plan
    python3 -I -B t4_cellgemma_jurkat_ctx.py --preflight              # CPU only, no model output
    python3 -I -B t4_cellgemma_jurkat_ctx.py --run --out-dir D --stop-new-rows-at T
    python3 -I -B t4_cellgemma_jurkat_ctx.py --analyse --out-dir D [--first-run jurkat_cellgemma_signatures.npz]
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

obs, v, n, runner, sp = cf.obs, cf.v, cf.n, cf.runner, cf.sp
RULES = os.path.join(HERE, "..", "protocol", "JURKAT-CONTEXT-CELLGEMMA-PREREG.md")
DEC = "jurkat"
REPEATS = (0,)
CELLS = (1, 2, 3)
SEED_BASE = 20261214
FIRST_RUN_SHA = "c2a2e6d28d9cc9386a19cc6f295068dbb235b787291a8a9c0dff43ac6d591c27"
MIN_COMPLETE = 40
_D = "/mnt/disks/disk-socrateai-local-1/"
CONTROLS = _D + "jurkat_controls_built/jurkat_controls_v1.json"
SIGS = _D + "perturb_signatures/signatures_3lines_v1.npz"
POOL = _D + "perturb_signatures/nadig_jurkat_pool.npz"
PINNED = {"controls": "2eeb57d4a3a53ad275262a783b7b73b60f64e4daf6174151eacaf09fd474e08f",
          "sigs": "7fffcb3c160a8b03d6ad26579536951bf70c02fadc2a75196651e58f26bbab18",
          "pool": "3f748492dc78c42dde0072158d8b482a6488cfec03220705686ffc8678a521ee"}


def inputs() -> tuple[dict, list[str], list[str]]:
    """Jurkat controls, the knockdown list and the shared genes; each file checked against its pin."""
    for key, path in (("controls", CONTROLS), ("sigs", SIGS), ("pool", POOL)):
        if PINNED[key] is not None and n.sha_file(path) != PINNED[key]:
            raise n.Refusal(f"{path} differs from the pinned file")
    with open(CONTROLS) as fh:
        controls = json.load(fh)
    with np.load(SIGS, allow_pickle=False) as z:
        return controls, [str(s) for s in z["symbols"]], [str(g) for g in z["genes"]]


def population(kg: dict, symbols) -> list[str]:
    return [g for g in symbols if g in kg]


def cell_ctx(model_dir: str, controls: dict, idx: int = 0) -> dict:
    with open(os.path.join(model_dir, "decoders", DEC, "mean_delta_global.json")) as fh:
        md = json.load(fh)
    genes, ctrl, base = runner.load_control_cell(controls, DEC, idx, md)
    mdv = np.array([{k.upper(): float(x) for k, x in md.items()}[g] for g in genes])
    return {"genes": genes, "ctrl": ctrl, "baseline": base, "md": mdv}


def build_plan(kg: dict, symbols) -> list[dict]:
    rows = []
    for i, g in enumerate(symbols):
        for c in CELLS:
            rid = f"JKCTX_{i:03d}_{g}_c{c}"
            for rep in REPEATS:
                rows.append({"row_id": rid, "repeat": rep, "kind": "jurkat", "decoder": DEC,
                             "symbol": g, "cell_idx": c,
                             "perturbation_text": f"Gene knockdown: {runner.kg_sentence(kg, g)}",
                             "seed": runner.row_seed(rid, rep, base=SEED_BASE)})
    return rows


def load_all(model_dir: str):
    _, kg = n.load_inputs(model_dir)
    controls, symbols, _ = inputs()
    rows = build_plan(kg, population(kg, symbols))
    d = os.path.join(model_dir, "decoders", DEC)
    ctx = {DEC: {"files": {x: n.sha_file(os.path.join(d, x)) for x in
                           ("config.json", "model.safetensors", "mean_delta_global.json")}}}
    cx = {c: cell_ctx(model_dir, controls, c) for c in CELLS}
    for r in rows:
        c0 = cx[r["cell_idx"]]
        r["prompt"] = runner.build_prompt(r["perturbation_text"], c0["genes"], c0["ctrl"], c0["baseline"])
        r["prompt_sha256"] = n.sha_bytes(r["prompt"].encode())
    identity = {
        "jurkat_ctx_sha256": n.sha_file(os.path.abspath(__file__)),
        "rules_sha256": n.sha_file(RULES),
        "confirm_sha256": n.sha_file(cf.__file__),
        "obs_sha256": n.sha_file(obs.__file__),
        "v3_sha256": n.sha_file(v.__file__),
        "runner_sha256": runner.runner_sha256(),
        "model_commit": runner.PINNED_COMMIT,
        "quantisation": runner.quantisation_label("bf16"),
        "temperature": runner.TEMPERATURE, "max_new_tokens": v.MAX_NEW,
        "seed_base": SEED_BASE, "cells": list(CELLS), "repeats": list(REPEATS),
        "controls_sha256": n.sha_file(CONTROLS), "signatures_sha256": n.sha_file(SIGS),
        "pool_sha256": n.sha_file(POOL),
        "kg_sha256": n.sha_file(os.path.join(model_dir, "kg_sentences.json")),
    }
    return rows, ctx, identity


def bulk_from_pool(path: str) -> dict:
    """The pooled counts of sim/perturb_signatures.py, in the layout sp.observed_deltas reads."""
    with np.load(path, allow_pickle=False) as z:
        nc = z["n_cells"].astype(np.float64)
        names = np.array([str(p).upper() for p in z["perturbation"]])
        ok = nc > 0
        X = z["sums"][ok] / nc[ok, None]
        genes = [str(g).upper() for g in z["genes"]]
    return {"X": X, "genes": genes, "target": names[ok], "nt": names[ok] == "CONTROL",
            "n_cells": nc[ok], "ad": np.zeros(int(ok.sum()), dtype=np.int64)}


def observed(model_dir: str, controls: dict):
    x = cell_ctx(model_dir, controls)
    cells = np.array([c["expression"] for c in controls[DEC]["cells"]], dtype=np.float64)
    o = sp.observed_deltas(bulk_from_pool(POOL), x["genes"], cells, "anchored")
    return x, cells, o


def verdict(mm: dict | None, n_complete: int) -> str:
    if n_complete < MIN_COMPLETE or mm is None:
        return "NOT_EVALUABLE"
    return "PASS" if mm["ci95"][0] > 0 else "FAIL"


def preflight(model_dir: str) -> dict:
    """Bars the model must clear, from measured data and the shipped mean shift only. No model output."""
    _, kg = n.load_inputs(model_dir)
    controls, symbols, _ = inputs()
    x, cells, o = observed(model_dir, controls)
    keep, deltas = o["keep"], o["deltas"]
    use = [g for g in population(kg, symbols) if g in deltas]
    total = sum(deltas.values())
    ms = sp.predicted_delta(cells[[0]], x["md"])[keep]
    r_ms = np.array([sp.pearson(ms, deltas[g]) for g in use])
    r_loo = np.array([sp.pearson((total - deltas[g]) / (len(deltas) - 1), deltas[g]) for g in use])
    msx = sp.predicted_delta(cells[list(CELLS)], x["md"])[keep]
    r_msx = np.array([sp.pearson(msx, deltas[g]) for g in use])
    lc = np.log1p(cells[:, keep])
    spread = {f"corr_log_expression_cell0_vs_cell{c}": float(np.corrcoef(lc[0], lc[c])[0, 1]) for c in CELLS}
    eff = np.stack([deltas[g] for g in use])
    return {"knockdowns_planned": len(population(kg, symbols)), "with_measured_effect": len(use),
            "genes_scored": int(len(keep)), "control_library_fraction": o["control_library_fraction"],
            "targets_in_file": len(deltas), "control_pseudobulks": int(len(cells)),
            "mean_r_mean_shift": float(r_ms.mean()), "mean_r_observed_mean_leave_one_out": float(r_loo.mean()),
            "loo_minus_mean_shift": obs.boot_ci(r_loo - r_ms),
            "mean_r_mean_shift_contexts_1_2_3": float(r_msx.mean()), **spread,
            "sd_between_contexts_per_gene_median": float(np.median((cells[list(CELLS)][:, keep]).std(axis=0))),
            "sd_knockdown_effect_per_gene_median": float(np.median(np.abs(eff).mean(axis=0)))}


def analyse(model_dir: str, out_dir: str, first_run: str | None = None) -> dict:
    runner.MODEL_DIR = model_dir
    _, kg = n.load_inputs(model_dir)
    controls, symbols, shared = inputs()
    rows, ctx, identity = load_all(model_dir)
    texts = {}
    for r in rows:
        body = n.read_checkpoint(os.path.join(out_dir, "rows", n.row_key(r) + ".raw.json"),
                                 n.fingerprint(identity, ctx, r))
        if body is not None:
            texts[(r["symbol"], r["cell_idx"])] = body["raw_text"]
    x, cells, o = observed(model_dir, controls)
    keep, deltas = o["keep"], o["deltas"]
    total = sum(deltas.values())
    dec, _ = runner.load_decoder(DEC)
    vocab = set(x["genes"])

    cx = {c: cell_ctx(model_dir, controls, c) for c in CELLS}

    def residual(text, c):
        short, _ = v.truncate(text, vocab)
        return runner.reconstruct(short, x["genes"], cx[c]["ctrl"], cx[c]["baseline"], dec)[1].astype(np.float64)

    plan = population(kg, symbols)
    done = [g for g in plan if all((g, c) in texts for c in CELLS)]
    use = [g for g in done if g in deltas]
    result = {"header": {"label": "MODEL PREDICTION vs Nadig 2025 Jurkat knockdown effects; Jurkat screen "
                         "probably in training; control cell rebuilt from raw counts (approximation); "
                         "verdict by the owner's threshold",
                         "gate_file": "protocol/JURKAT-CONTEXT-CELLGEMMA-PREREG.md", "identity": identity},
              "n_planned": len(plan), "n_decoded": len(done), "n_complete": len(use),
              "sessions": n.read_json_files(out_dir, "session-"),
              "headroom_breach": n.read_json_files(out_dir, "BREACH")}
    md = x["md"]
    c3, c1 = cells[list(CELLS)], cells[[CELLS[0]]]
    res = {g: np.stack([residual(texts[(g, c)], c) for c in CELLS]) for g in done}
    if done:                                               # signatures for the tissue-matched test
        pos = {g: i for i, g in enumerate(x["genes"])}
        ui = [pos[g] for g in shared]
        W = np.stack([sp.predicted_delta(c3, md, res[g])[ui] for g in done]).astype(np.float32)
        path = os.path.join(out_dir, "jurkat_ctx_cellgemma_signatures.npz")
        np.savez_compressed(path, symbols=np.array(done), genes=np.array(shared), W_jurkat_cellgemma=W,
                            residual=np.stack([res[g] for g in done]).astype(np.float32),
                            decoder_genes=np.array(x["genes"]))
        result["signatures"] = {"file": path, "sha256": n.sha_file(path), "knockdowns": len(done),
                                "genes": len(shared)}
    if len(use) >= 3:
        truth = np.stack([deltas[g] for g in use])
        arms = {
            "model": np.stack([sp.predicted_delta(c3, md, res[g])[keep] for g in use]),
            "mean_shift": np.stack([sp.predicted_delta(c3, md)[keep] for _ in use]),
            "observed_mean_leave_one_out": np.stack([(total - deltas[g]) / (len(deltas) - 1) for g in use]),
            "model_1_context": np.stack([sp.predicted_delta(c1, md, res[g][:1])[keep] for g in use]),
        }
        if first_run:
            if n.sha_file(first_run) != FIRST_RUN_SHA:
                raise n.Refusal("first-run signature file differs from the pinned one")
            with np.load(first_run, allow_pickle=False) as z:
                fr = {str(s): z["residual"][i].astype(np.float64) for i, s in enumerate(z["symbols"])}
            cz = cells[[0, 0, 0]]
            if all(g in fr for g in use):
                arms["first_run_cell0_3_decodes"] = np.stack([sp.predicted_delta(cz, md, fr[g])[keep] for g in use])
        out = obs.compare(truth, arms)
        result.update(out)
        result["primary"] = out["model_minus"]["observed_mean_leave_one_out"]
        result["verdict"] = verdict(result["primary"], len(use))
    else:
        result["verdict"] = "NOT_EVALUABLE"
    n.atomic_write(os.path.join(out_dir, "jurkat_ctx_result.json"), result)
    return result


def selftest() -> int:
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    results: list = []

    def ck(name, cond, detail=""):
        results.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:70s} {detail}")

    g = globals()
    env = os.environ.get("CELLGEMMA_DIR")
    saved = (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder, runner.gpu_free_mib,
             runner.MODEL_DIR, v.load_all, g["CONTROLS"], g["SIGS"], g["POOL"], dict(PINNED), g["MIN_COMPLETE"])
    seen: dict = {}
    try:
        ck("verdict: CI above 0 passes, below fails, too few is not evaluable",
           verdict({"ci95": [0.001, 0.01]}, 50) == "PASS"
           and verdict({"ci95": [-0.001, 0.01]}, 50) == "FAIL"
           and verdict({"ci95": [0.001, 0.01]}, 39) == "NOT_EVALUABLE")
        with tempfile.TemporaryDirectory() as tmp:
            md = os.path.join(tmp, "model")
            os.makedirs(md)
            k562 = n._mock_model_dir(md)["k562"]
            names = [x.upper() for x in k562["genes"]]
            rng = np.random.default_rng(5)
            os.makedirs(os.path.join(md, "decoders", DEC))
            with open(os.path.join(md, "decoders", DEC, "mean_delta_global.json"), "w") as fh:
                json.dump({x: float(rng.normal(0, 0.05)) for x in names}, fh)
            base = np.array(k562["cells"][0]["expression"])
            ctl = {DEC: {"genes": names, "cells": [{"expression": list(base * rng.uniform(.8, 1.2, len(names)))}
                                                  for _ in range(4)]}}
            g["CONTROLS"] = os.path.join(tmp, "controls.json")
            json.dump(ctl, open(g["CONTROLS"], "w"))
            targets = [x for x in names if x.startswith("GENE")][:8]
            file_genes = [x for x in names if not x.startswith("SILENT")][::-1]      # fewer genes, other order
            counts = rng.random(len(file_genes)) * 50 + 5
            sums = np.stack([counts * np.exp(rng.normal(0, 0.3, len(file_genes))) * 40 for _ in targets]
                            + [counts * 400, counts * 0])
            g["POOL"] = os.path.join(tmp, "pool.npz")
            np.savez(g["POOL"], sums=sums, n_cells=np.array([40.0] * len(targets) + [400.0, 0.0]),
                     perturbation=np.array(targets + ["control", "EMPTY"]), genes=np.array(file_genes))
            shared = [x for x in file_genes if x.startswith("GENE")][:30]
            g["SIGS"] = os.path.join(tmp, "sigs.npz")
            np.savez(g["SIGS"], symbols=np.array(targets[:6] + ["NOSENTENCE"]), genes=np.array(shared))
            PINNED.update(controls=n.sha_file(g["CONTROLS"]), sigs=n.sha_file(g["SIGS"]), pool=n.sha_file(g["POOL"]))
            g["MIN_COMPLETE"] = 4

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
            rows, ctx, identity = load_all(md)
            ck("plan: knockdowns of the signature file that have a sentence, contexts 1, 2, 3, one decode each",
               len(rows) == 18 and [(r["symbol"], r["cell_idx"]) for r in rows[:4]]
               == [(targets[0], 1), (targets[0], 2), (targets[0], 3), (targets[1], 1)]
               and all(r["decoder"] == DEC and r["repeat"] == 0 and r["cell_idx"] in CELLS for r in rows))
            ck("every row has its own seed; the three contexts of a knockdown have three different prompts",
               len({r["seed"] for r in rows}) == len(rows)
               and len({rows[i]["prompt_sha256"] for i in range(3)}) == 3)
            x = cell_ctx(md, ctl, 2)
            ck("the prompt of context 2 uses pseudobulk 2 and the jurkat mean shift, not the bundled K562 cell",
               rows[1]["prompt"] == runner.build_prompt(rows[1]["perturbation_text"], names, x["ctrl"], x["baseline"])
               and not np.allclose(x["ctrl"], base) and list(ctx) == [DEC])
            b = bulk_from_pool(g["POOL"])
            ck("pool file: mean counts per label, control flagged, empty labels dropped",
               b["X"].shape == (9, len(file_genes)) and b["nt"].sum() == 1
               and np.allclose(b["X"][-1], counts) and "EMPTY" not in set(b["target"]))
            pf = preflight(md)
            ck("preflight: bars from measured data only, for the planned knockdowns",
               pf["with_measured_effect"] == 6 and pf["genes_scored"] == len(file_genes)
               and -1 <= pf["mean_r_mean_shift"] <= 1)
            PINNED["pool"] = "0" * 64
            try:
                inputs()
                ck("a changed input file is refused", False)
            except n.Refusal:
                ck("a changed input file is refused", True)
            PINNED["pool"] = n.sha_file(g["POOL"])
            out = os.path.join(tmp, "out")
            later = (v.utc_now() + dt.timedelta(hours=1)).isoformat()
            with contextlib.redirect_stdout(io.StringIO()):
                rc = main(["--run", "--out-dir", out, "--stop-new-rows-at", later])
                rc2 = main(["--analyse", "--out-dir", out])
            res = json.load(open(os.path.join(out, "jurkat_ctx_result.json")))
            ck("full stand-in run: 6 complete knockdowns; the verdict reads model minus leave-one-out",
               rc == 0 and rc2 == 0 and res["n_complete"] == 6 and res["verdict"] in ("PASS", "FAIL")
               and res["primary"] == res["model_minus"]["observed_mean_leave_one_out"]
               and res["verdict"] == verdict(res["primary"], 6), f"rc={rc},{rc2} {res.get('verdict')}")
            ck("arms reported: wrong knockdown, leave-one-out mean, mean shift",
               {"model_wrong_knockdown", "observed_mean_leave_one_out", "mean_shift"} <= set(res["mean_r"]))
            with np.load(res["signatures"]["file"]) as z:
                W, sy, ge = z["W_jurkat_cellgemma"], list(z["symbols"]), list(z["genes"])
                r0 = z["residual"][0]
            pos = {s: i for i, s in enumerate(names)}
            cs = np.array([cell_ctx(md, ctl, c)["ctrl"] for c in CELLS], float)
            want = sp.predicted_delta(cs, x["md"], r0.astype(float))[[pos[s] for s in shared]]
            ck("signatures stored: mean over the 3 contexts on the shared genes, in their order",
               W.shape == (6, 30) and sy == targets[:6] and ge == shared and np.allclose(W[0], want, atol=1e-5))
            ck("cap is version 3's 12,900 MiB", seen.get("cap_mib") == 12900)
            for f in sorted(os.listdir(os.path.join(out, "rows"))):
                if "_c3" in f and (targets[0] in f or targets[1] in f or targets[2] in f):
                    os.remove(os.path.join(out, "rows", f))
            part = analyse(md, out)
            ck("knockdowns missing a context are neither scored nor stored; under the minimum: NOT_EVALUABLE",
               part["verdict"] == "NOT_EVALUABLE" and part["n_complete"] == 3 and part["signatures"]["knockdowns"] == 3)
    finally:
        (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder, runner.gpu_free_mib,
         runner.MODEL_DIR, v.load_all, g["CONTROLS"], g["SIGS"], g["POOL"], pinned, g["MIN_COMPLETE"]) = saved
        PINNED.clear()
        PINNED.update(pinned)
        if env is None:
            os.environ.pop("CELLGEMMA_DIR", None)
        else:
            os.environ["CELLGEMMA_DIR"] = env
    print(f"\nJURKAT CONTEXT SELF-TEST (stand-ins, no GPU, no weights): {sum(results)}/{len(results)} pass")
    print(f"sha256: {n.sha_file(os.path.abspath(__file__))}")
    return 0 if all(results) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    for m in ("selftest", "plan", "preflight", "run", "analyse"):
        mode.add_argument(f"--{m}", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--stop-new-rows-at")
    ap.add_argument("--first-run")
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
        if args.preflight:
            print(json.dumps(preflight(model_dir), indent=1))
            return 0
        if not args.out_dir:
            ap.error("--out-dir is required")
        if args.run:
            stop = dt.datetime.fromisoformat(args.stop_new_rows_at.replace("Z", "+00:00"))
            v.load_all = load_all
            v.LEASE_HOLDER = "cellgemma-jurkat-ctx"
            return v.run(model_dir, args.out_dir, stop)
        res = analyse(model_dir, args.out_dir, args.first_run)
        print("decoded knockdowns:", res["n_decoded"], "scored:", res["n_complete"], "verdict:", res["verdict"])
        for k, x in res.get("model_minus", {}).items():
            print(f"model minus {k:30s} {x['mean']:+.4f}  CI95 [{x['ci95'][0]:+.4f}, {x['ci95'][1]:+.4f}]")
        return 0
    except n.Refusal as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
