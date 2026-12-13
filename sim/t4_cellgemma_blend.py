#!/usr/bin/env python3
"""CellGemma as a prior, blended with the observed mean: protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md.

Written 2026-12-08 by a language model (Claude). Not human-checked. DRAFT: not run; frozen only when the
pre-registration is committed alone and the owner has confirmed the window and the memory floor.

150 fresh K562 essential knockdowns (not the 150 of obs_60cedad, not the 180 of the confirmatory bank), one control
cell (cell 0), decodes 0, 1, 2 (450 rows, knockdown-major), the K562 decoder. Then, with CPU only:
  blend = W * model + (1 - W) * ref        W = 0.1, ref = mean observed delta of the 180 confirmatory knockdowns
  d_g   = pearson(blend, observed_g) - pearson(ref, observed_g)
  PASS  if mean(d_g) >= GOAL and the lower end of the 95 % bootstrap CI (10,000 draws, seed 0) is above 0;
  NOT_EVALUABLE under MIN_COMPLETE complete knockdowns; FAIL otherwise.
Reported, not in the verdict: share of d_g above 0; the gain at the other weights of the planning grid; model alone
minus ref; and a matched null (B = 200 cyclic re-pairings of the model signatures with the wrong knockdown).

    python3 -I -B t4_cellgemma_blend.py --selftest
    python3 -I -B t4_cellgemma_blend.py --plan                      # CPU, reads the target list only
    python3 -I -B t4_cellgemma_blend.py --run --out-dir D --stop-new-rows-at T
    python3 -I -B t4_cellgemma_blend.py --analyse --out-dir D       # CPU
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import t4_cellgemma_confirm as cf  # noqa: E402

import numpy as np  # noqa: E402

obs, oc, v, n, runner, sp = cf.obs, cf.oc, cf.v, cf.n, cf.runner, cf.sp
RULES = os.path.join(HERE, "..", "protocol", "CELLGEMMA-BLEND-PRIOR-PREREG.md")
TAG = "blend-prior-v1"
N_KD = 150
W = 0.1
WEIGHTS = (0.0, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0)      # descriptive; only W enters the verdict
GOAL = 0.0035
REPEATS = (0, 1, 2)
SEED_BASE = 20261211
MIN_COMPLETE = 100
B_NULL = 200
NULL_SEED = 0


def population(kg: dict, h5ad: str) -> list[str]:
    """Fresh knockdowns: the target list of the screen only; no observed value is read."""
    used = set(obs.population(kg, h5ad)) | set(cf.population(kg, h5ad))
    pool = [g for g in obs.screen_targets(h5ad) if g in kg and g not in obs.EXCLUDED and g not in used]
    return n.hash_order(pool, TAG)[:N_KD]


def build_plan(kg: dict, symbols) -> list[dict]:
    rows = []
    for i, g in enumerate(symbols):                   # knockdown-major
        rid = f"BLEND_{i:03d}_{g}_c0"
        for rep in REPEATS:
            rows.append({"row_id": rid, "repeat": rep, "kind": "blend", "decoder": n.K562,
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
        "blend_sha256": n.sha_file(os.path.abspath(__file__)),
        "rules_sha256": n.sha_file(RULES),
        "confirm_sha256": n.sha_file(cf.__file__),
        "obs_sha256": n.sha_file(obs.__file__),
        "obs_cells_sha256": n.sha_file(oc.__file__),
        "v3_sha256": n.sha_file(v.__file__),
        "runner_sha256": runner.runner_sha256(),
        "model_commit": runner.PINNED_COMMIT,
        "quantisation": runner.quantisation_label("bf16"),
        "temperature": runner.TEMPERATURE, "max_new_tokens": v.MAX_NEW,
        "seed_base": SEED_BASE, "cell": 0, "repeats": list(REPEATS), "w": W, "goal": GOAL,
        "h5ad_sha256": n.sha_file(h5ad),
        "controls_sha256": n.sha_file(os.path.join(model_dir, "controls_sample.json")),
        "kg_sha256": n.sha_file(os.path.join(model_dir, "kg_sentences.json")),
    }
    return rows, ctx, identity


# ---- pure arithmetic (tested without any model) -------------------------------------------------------------
def pearson_rows(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    A = A - A.mean(1, keepdims=True)
    B = B - B.mean(1, keepdims=True)
    return (A * B).sum(1) / np.sqrt((A * A).sum(1) * (B * B).sum(1))


def gains(model: np.ndarray, ref: np.ndarray, truth: np.ndarray, w: float) -> np.ndarray:
    """d_g for every knockdown: r(w*model + (1-w)*ref, truth) - r(ref, truth). Rows are knockdowns."""
    refs = np.broadcast_to(ref, model.shape)
    return pearson_rows(w * model + (1.0 - w) * refs, truth) - pearson_rows(refs, truth)


def null_gains(model: np.ndarray, ref: np.ndarray, truth: np.ndarray, w: float, b: int, seed: int) -> np.ndarray:
    """Mean gain under B cyclic re-pairings of the model rows with another knockdown (never the same one)."""
    rng = np.random.default_rng(seed)
    k = len(model)
    out = np.empty(b)
    for i in range(b):
        s = int(rng.integers(1, k))
        out[i] = gains(np.roll(model, s, axis=0), ref, truth, w).mean()
    return out


def verdict(boot: dict | None, n_complete: int) -> str:
    if n_complete < MIN_COMPLETE or boot is None:
        return "NOT_EVALUABLE"
    return "PASS" if (boot["mean"] >= GOAL and boot["ci95"][0] > 0) else "FAIL"


def analyse(model_dir: str, out_dir: str, h5ad: str | None = None) -> dict:
    h5ad = h5ad or obs.H5AD
    runner.MODEL_DIR = model_dir
    controls, kg = n.load_inputs(model_dir)
    symbols = population(kg, h5ad)
    rows, ctx, identity = load_all(model_dir, h5ad)
    texts = {}
    for r in rows:
        body = n.read_checkpoint(os.path.join(out_dir, "rows", n.row_key(r) + ".raw.json"),
                                 n.fingerprint(identity, ctx, r))
        if body is not None:
            texts[(r["symbol"], r["repeat"])] = body["raw_text"]
    genes, cells, md = sp.load_model_inputs(model_dir)
    o = sp.observed_deltas(obs.load_bulk(h5ad), genes, cells, "anchored")
    keep, deltas = o["keep"], o["deltas"]
    dec, _ = runner.load_decoder(n.K562)
    vocab = set(genes)
    c0 = oc.cell_ctx(model_dir, controls, 0)

    def residual(text):
        short, _ = v.truncate(text, vocab)
        return runner.reconstruct(short, c0["genes"], c0["ctrl"], c0["baseline"], dec)[1].astype(np.float64)

    ref_set = [g for g in cf.population(kg, h5ad) if g in deltas]       # the 180 confirmatory knockdowns
    ref = np.mean([deltas[g] for g in ref_set], axis=0)
    use = [g for g in symbols if g in deltas and all((g, k) in texts for k in REPEATS)]
    result = {"header": {"label": "MODEL PREDICTION vs Replogle 2022 K562 essential bulk; probably in training; "
                         "CellGemma as a prior blended with the observed mean (w fixed in the pre-registration)",
                         "gate_file": "protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md", "identity": identity},
              "w": W, "goal": GOAL, "reference_knockdowns": len(ref_set),
              "n_planned": len(symbols), "n_complete": len(use),
              "sessions": n.read_json_files(out_dir, "session-"),
              "headroom_breach": n.read_json_files(out_dir, "BREACH")}
    if len(use) >= 3:
        c3 = cells[[0, 0, 0]]
        model = np.stack([sp.predicted_delta(c3, md, np.stack([residual(texts[(g, k)]) for k in REPEATS]))[keep]
                          for g in use])
        truth = np.stack([deltas[g] for g in use])
        d = gains(model, ref, truth, W)
        boot = obs.boot_ci(d)
        result["blend_gain"] = boot
        result["verdict"] = verdict(boot, len(use))
        result["by_weight_descriptive"] = {str(w): float(gains(model, ref, truth, w).mean()) for w in WEIGHTS}
        result["model_alone_minus_ref"] = obs.boot_ci(
            pearson_rows(model, truth) - pearson_rows(np.broadcast_to(ref, model.shape), truth))
        nl = null_gains(model, ref, truth, W, B_NULL, NULL_SEED)
        result["matched_null"] = {"b": B_NULL, "mean": float(nl.mean()), "sd": float(nl.std(ddof=1)),
                                  "share_of_gain": float(nl.mean() / boot["mean"]) if boot["mean"] else None,
                                  "empirical_p": float((1 + (nl >= boot["mean"]).sum()) / (B_NULL + 1))}
    else:
        result["verdict"] = "NOT_EVALUABLE"
    n.atomic_write(os.path.join(out_dir, "blend_result.json"), result)
    return result


def selftest() -> int:
    results: list = []

    def ck(name, cond, detail=""):
        results.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:72s} {detail}")

    rng = np.random.default_rng(1)
    k, m = 150, 400
    ref = rng.normal(size=m)
    truth = 0.6 * ref + rng.normal(size=(k, m))
    good = 0.4 * truth + rng.normal(size=(k, m))               # informative model
    junk = rng.normal(size=(k, m))                              # uninformative model
    g_good, g_junk = gains(good, ref, truth, 0.1), gains(junk, ref, truth, 0.1)
    ck("w = 0 gives exactly zero gain", np.allclose(gains(good, ref, truth, 0.0), 0.0))
    ck("an informative model has positive mean gain", g_good.mean() > 0.003, f"{g_good.mean():+.4f}")
    ck("an uninformative model has a lower gain than an informative one", g_junk.mean() < g_good.mean(),
       f"{g_junk.mean():+.4f}")
    ck("pearson_rows matches numpy.corrcoef", np.isclose(pearson_rows(good[:1], truth[:1])[0],
                                                        np.corrcoef(good[0], truth[0])[0, 1]))
    nl = null_gains(good, ref, truth, 0.1, 50, 0)
    idx = np.arange(k)
    ck("a cyclic re-pairing (shift 1..k-1) never pairs a model with its own knockdown",
       all(((idx - sh) % k != idx).all() for sh in range(1, k)))
    ck("rolled rows are a permutation of the model rows", np.allclose(np.sort(np.roll(good, 7, 0), 0), np.sort(good, 0)))
    ck("the matched null is below the true gain for an informative model", nl.mean() < g_good.mean(),
       f"null {nl.mean():+.4f} < {g_good.mean():+.4f}")
    ck("null draws are reproducible with the seed", np.allclose(nl, null_gains(good, ref, truth, 0.1, 50, 0)))
    b = {"mean": 0.0040, "ci95": [0.0005, 0.0075]}
    ck("verdict PASS above the goal with the interval above 0", verdict(b, 150) == "PASS")
    ck("verdict FAIL below the goal", verdict({"mean": 0.0030, "ci95": [0.0005, 0.0055]}, 150) == "FAIL")
    ck("verdict FAIL when the interval contains 0", verdict({"mean": 0.0050, "ci95": [-0.0002, 0.0100]}, 150) == "FAIL")
    ck("verdict NOT_EVALUABLE under the minimum", verdict(b, MIN_COMPLETE - 1) == "NOT_EVALUABLE")
    ck("the population constants match the pre-registration",
       (N_KD, W, GOAL, REPEATS, TAG) == (150, 0.1, 0.0035, (0, 1, 2), "blend-prior-v1"))
    print(f"\nBLEND SELF-TEST (no GPU, no weights): {sum(results)}/{len(results)} pass")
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
            print(len(rows), "rows;", len({r["symbol"] for r in rows}), "knockdowns; first:",
                  [r["row_id"] + f"__r{r['repeat']}" for r in rows[:4]],
                  "last:", rows[-1]["row_id"] + f"__r{rows[-1]['repeat']}")
            return 0
        if not args.out_dir:
            ap.error("--out-dir is required")
        if args.run:
            stop = dt.datetime.fromisoformat(args.stop_new_rows_at.replace("Z", "+00:00"))
            v.load_all = lambda md: load_all(md, obs.H5AD)
            v.LEASE_HOLDER = "cellgemma-blend"
            return v.run(model_dir, args.out_dir, stop)
        res = analyse(model_dir, args.out_dir)
        print("complete knockdowns:", res["n_complete"], "verdict:", res["verdict"])
        if "blend_gain" in res:
            b = res["blend_gain"]
            print(f"blend gain (w={W}) {b['mean']:+.4f}  CI95 [{b['ci95'][0]:+.4f}, {b['ci95'][1]:+.4f}]")
        return 0
    except n.Refusal as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
