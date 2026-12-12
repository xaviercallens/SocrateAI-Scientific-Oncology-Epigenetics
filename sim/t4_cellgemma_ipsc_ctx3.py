#!/usr/bin/env python3
"""CellGemma blend with THREE control contexts per knockdown, on human iPSC knockdowns (targeted CRISPRi screen, Figshare 27989294, day 3).

Written by a language model (Claude), 2026-12-12, derived from sim/t4_cellgemma_ipsc.py (the registered single-context test, FAIL -0.0093).
Hypothesis from the exploratory auto-research round (results/cellgemma_autoresearch_20261212_*): three contexts beat one.
Pre-registration: protocol/CELLGEMMA-BLEND-IPSC-CTX3-PREREG.md.  Same bulk and controls files, same evaluation order, same bank. Pre-registration: protocol/CELLGEMMA-BLEND-IPSC-PRIMARY-PREREG.md and the
AMENDMENTS entry on the decoder and the control cell. Data: sim/ipsc_perturbseq_bulk.py (bulk file + control cells).

  decoder = vcc (the hESC decoder of the model)
  control cell = control cell 0 of ipsc_t_controls.json (3 non-targeting cells of one batch), 3 decodes (0, 1, 2), knockdown-major
  eligible = >= 100 assigned cells, target detected in the reference (>= 0.1 per 10,000), own expression <= 0.7 x reference
  evaluation set = first min(150, floor(0.6 x eligible)) by hash order; bank = the next up to 180; ref = mean observed delta of the bank
  blend = 0.1 * model + 0.9 * ref; d_g = r(blend, observed_g) - r(ref, observed_g)
  verdict (one): PASS if mean d_g >= +0.0035 and the 95 % bootstrap interval is above 0; NOT_EVALUABLE under 100 complete

Environment: CELLGEMMA_DIR (model), IPSC_BULK (ipsc_t_bulk.npz), IPSC_CONTROLS (ipsc_t_controls.json).
Run and analyse refuse unless --expect-bulk-sha and --expect-controls-sha match the files (the values are in AMENDMENTS).
    python3 -I -B t4_cellgemma_ipsc.py --selftest | --plan | --run --out-dir D --stop-new-rows-at T | --analyse --out-dir D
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
import t4_cellgemma_blend as bl  # noqa: E402
import t4_cellgemma_jurkat_ctx as jc  # noqa: E402

import numpy as np  # noqa: E402

cf, obs, v, n, runner, sp = bl.cf, bl.obs, bl.v, bl.n, bl.runner, bl.sp
RULES = os.path.join(HERE, "..", "protocol", "CELLGEMMA-BLEND-IPSC-CTX3-PREREG.md")
TAG = "ipsc-blend-v1"            # SAME tag as the single-context run: same hash order, same bank, same first evaluation knockdowns
RUN_TAG = "ipsc-ctx3-v1"
DEC = "vcc"
jc.DEC = DEC  # the context helpers of the Jurkat module read their decoder name from their own global
CELLS = (0, 1, 2)
REPEATS = (0,)
SEED_BASE = 20261217
N_RUN = 80          # the first 80 of the evaluation set of the single-context run
W_CTX = 0.2         # fixed weight of the primary contrast (set before any run)
MIN_RUN = 60
N_EVAL, N_BANK = 150, 180
EVAL_FRAC = 0.6  # evaluation set = min(N_EVAL, floor(EVAL_FRAC x eligible)); fixed before the eligible count is known
MIN_CELLS = 100
MIN_REF_CP10K = 0.1
MAX_RATIO = 0.7
MIN_COMPLETE = bl.MIN_COMPLETE
MIN_BANK = 100
EXCLUDED = {"KLF1", "TAL1", "GATA1", "OR1A1", "CTRL", "NON-TARGETING"}
EXPECT = {"bulk": None, "controls": None}


def paths() -> tuple[str, str]:
    return os.environ.get("IPSC_BULK", ""), os.environ.get("IPSC_CONTROLS", "")


def check_pins() -> None:
    for key, path in zip(("bulk", "controls"), paths()):
        if not path or not os.path.isfile(path):
            raise n.Refusal(f"set IPSC_{key.upper()} to an existing file")
        if EXPECT[key] is None or n.sha_file(path) != EXPECT[key]:
            raise n.Refusal(f"{path} does not match --expect-{key}-sha")


def load_bulk(path: str) -> dict:
    with np.load(path, allow_pickle=False) as z:
        b = {k: z[k] for k in ("X", "nt", "n_cells", "ad")}
        b["target"] = np.array([str(t).upper() for t in z["target"]])
        b["genes"] = [str(g).upper() for g in z["genes"]]
    return b


def eligible(bulk: dict) -> list[str]:
    """Targets with enough cells, a detected target gene and a visible drop of that gene only. No other gene is read."""
    if not bulk["nt"].any():
        raise n.Refusal("no reference row")
    gi = {g: i for i, g in enumerate(bulk["genes"])}
    X = bulk["X"]
    ref = X[bulk["nt"]][0]
    refc = ref / ref.sum() * 1e4
    out = []
    for r, t in enumerate(bulk["target"]):
        if bulk["nt"][r] or t in EXCLUDED or t not in gi or bulk["n_cells"][r] < MIN_CELLS:
            continue
        j = gi[t]
        kc = X[r, j] / X[r].sum() * 1e4
        if refc[j] >= MIN_REF_CP10K and kc <= MAX_RATIO * refc[j]:
            out.append(t)
    return out


def split(kg: dict, bulk: dict) -> tuple[list[str], list[str], int]:
    pool = [g for g in eligible(bulk) if g in kg]
    order = n.hash_order(pool, TAG)
    n_ev = min(N_EVAL, int(EVAL_FRAC * len(pool)))
    return order[:n_ev][:N_RUN], order[n_ev:n_ev + N_BANK], len(pool)


def load_controls() -> dict:
    with open(paths()[1]) as fh:
        return {DEC: json.load(fh)["ipsc_t"]}


def build_plan(kg: dict, symbols) -> list[dict]:
    rows = []
    for i, g in enumerate(symbols):
        for c in CELLS:
            rid = f"IPSCX_{i:03d}_{g}_c{c}"
            for rep in REPEATS:
                rows.append({"row_id": rid, "repeat": rep, "kind": "ipsc", "decoder": DEC, "symbol": g, "cell_idx": c,
                             "perturbation_text": f"Gene knockdown: {runner.kg_sentence(kg, g)}",
                             "seed": runner.row_seed(rid, rep, base=SEED_BASE)})
    return rows


def load_all(model_dir: str):
    check_pins()
    _, kg = n.load_inputs(model_dir)
    controls, bulk = load_controls(), load_bulk(paths()[0])
    ev, bank, n_pool = split(kg, bulk)
    rows = build_plan(kg, ev)
    d = os.path.join(model_dir, "decoders", DEC)
    ctx = {DEC: {"files": {x: n.sha_file(os.path.join(d, x)) for x in
                           ("config.json", "model.safetensors", "mean_delta_global.json")}}}
    cx = {c: jc.cell_ctx(model_dir, controls, c) for c in CELLS}
    for r in rows:
        k = cx[r["cell_idx"]]
        r["prompt"] = runner.build_prompt(r["perturbation_text"], k["genes"], k["ctrl"], k["baseline"])
        r["prompt_sha256"] = n.sha_bytes(r["prompt"].encode())
    identity = {
        "ipsc_sha256": n.sha_file(os.path.abspath(__file__)), "rules_sha256": n.sha_file(RULES),
        "jurkat_ctx_sha256": n.sha_file(jc.__file__), "blend_sha256": n.sha_file(bl.__file__),
        "confirm_sha256": n.sha_file(cf.__file__), "obs_sha256": n.sha_file(obs.__file__),
        "v3_sha256": n.sha_file(v.__file__), "runner_sha256": runner.runner_sha256(),
        "model_commit": runner.PINNED_COMMIT, "quantisation": runner.quantisation_label("bf16"),
        "temperature": runner.TEMPERATURE, "max_new_tokens": v.MAX_NEW, "seed_base": SEED_BASE,
        "cells": list(CELLS), "repeats": list(REPEATS), "decoder": DEC,
        "bulk_sha256": n.sha_file(paths()[0]), "controls_sha256": n.sha_file(paths()[1]),
        "n_run": N_RUN, "w_ctx": W_CTX, "run_tag": RUN_TAG, "evaluation_set_sha256": n.sha_bytes(",".join(ev).encode()), "bank_sha256": n.sha_bytes(",".join(bank).encode()),
        "n_eligible_in_kg": n_pool, "kg_sha256": n.sha_file(os.path.join(model_dir, "kg_sentences.json")),
    }
    return rows, ctx, identity


def verdict(boot: dict | None, n_complete: int) -> str:
    if boot is None or n_complete < MIN_RUN:
        return "NOT_EVALUABLE"
    return "PASS" if boot["mean"] >= bl.GOAL and boot["ci95"][0] > 0 else "FAIL"


def gated(model: np.ndarray, ref: np.ndarray, truth: np.ndarray) -> dict:
    """Descriptive: weight chosen by 2-fold cross-validation over knockdowns (seeded), gain reported on the held-out half."""
    P = truth.shape[0]
    perm = np.random.default_rng(1).permutation(P)
    folds = [perm[: P // 2], perm[P // 2:]]
    held, chosen = np.zeros(P), []
    for a_, b_ in ((0, 1), (1, 0)):
        tr, te = folds[a_], folds[b_]
        sc = {w: bl.gains(model[tr], ref, truth[tr], w).mean() for w in bl.WEIGHTS if w < 1.0}
        wb = max(sc, key=sc.get)
        chosen.append(wb)
        held[te] = bl.gains(model[te], ref, truth[te], wb)
    return {"boot": obs.boot_ci(held), "chosen_w": chosen}


def analyse(model_dir: str, out_dir: str) -> dict:
    runner.MODEL_DIR = model_dir
    check_pins()
    _, kg = n.load_inputs(model_dir)
    controls, bulk = load_controls(), load_bulk(paths()[0])
    ev, bank, n_pool = split(kg, bulk)
    rows, ctx, identity = load_all(model_dir)
    texts = {}
    for r in rows:
        body = n.read_checkpoint(os.path.join(out_dir, "rows", n.row_key(r) + ".raw.json"),
                                 n.fingerprint(identity, ctx, r))
        if body is not None:
            texts[(r["symbol"], r["cell_idx"])] = body["raw_text"]
    cx = {c: jc.cell_ctx(model_dir, controls, c) for c in CELLS}
    x = cx[0]
    cells = np.array([c["expression"] for c in controls[DEC]["cells"]], dtype=np.float64)
    o = sp.observed_deltas(bulk, x["genes"], cells, "anchored")
    keep, deltas = o["keep"], o["deltas"]
    dec, _ = runner.load_decoder(DEC)
    vocab = set(x["genes"])

    def residual(text, c):
        short, _ = v.truncate(text, vocab)
        return runner.reconstruct(short, x["genes"], cx[c]["ctrl"], cx[c]["baseline"], dec)[1].astype(np.float64)

    bank_use = [g for g in bank if g in deltas]
    use = [g for g in ev if g in deltas and all((g, c) in texts for c in CELLS)]
    result = {"header": {"label": "MODEL PREDICTION vs human iPSC targeted CRISPRi screen (Figshare 27989294, day 3); "
                         "three control contexts per knockdown, one decode each; not named among the model's fine-tuning "
                         "datasets, not provably unseen; reference = all assigned cells; vcc decoder; CellGemma as a prior "
                         "blended with the observed bank mean",
                         "gate_file": "protocol/CELLGEMMA-BLEND-IPSC-CTX3-PREREG.md", "identity": identity},
              "w": W_CTX, "goal": bl.GOAL, "n_eligible_in_kg": n_pool, "n_evaluation_planned": len(ev),
              "bank_planned": len(bank), "bank_with_effect": len(bank_use), "n_complete": len(use),
              "sessions": n.read_json_files(out_dir, "session-"),
              "headroom_breach": n.read_json_files(out_dir, "BREACH")}
    if len(use) >= 3 and len(bank_use) >= MIN_BANK:
        ref = np.mean([deltas[g] for g in bank_use], axis=0)
        c3, c1 = cells[list(CELLS)], cells[[CELLS[0]]]
        res = {g: np.stack([residual(texts[(g, c)], c) for c in CELLS]) for g in use}
        model = np.stack([sp.predicted_delta(c3, x["md"], res[g])[keep] for g in use])
        model1 = np.stack([sp.predicted_delta(c1, x["md"], res[g][:1])[keep] for g in use])
        truth = np.stack([deltas[g] for g in use])
        d = bl.gains(model, ref, truth, W_CTX)
        boot = obs.boot_ci(d)
        result["blend_gain"] = boot
        result["sd_of_gain_per_knockdown"] = float(d.std(ddof=1))
        result["share_positive"] = float((d > 0).mean())
        result["verdict"] = verdict(boot, len(use))
        result["one_context_blend_gain"] = obs.boot_ci(bl.gains(model1, ref, truth, W_CTX))
        result["three_minus_one_context"] = obs.boot_ci(bl.gains(model, ref, truth, W_CTX) - bl.gains(model1, ref, truth, W_CTX))
        result["by_weight_descriptive"] = {str(w): float(bl.gains(model, ref, truth, w).mean()) for w in bl.WEIGHTS}
        result["by_weight_one_context"] = {str(w): float(bl.gains(model1, ref, truth, w).mean()) for w in bl.WEIGHTS}
        result["gated_cv_descriptive"] = gated(model, ref, truth)
        result["model_alone_minus_ref"] = obs.boot_ci(
            bl.pearson_rows(model, truth) - bl.pearson_rows(np.broadcast_to(ref, model.shape), truth))
        nl = bl.null_gains(model, ref, truth, W_CTX, bl.B_NULL, bl.NULL_SEED)
        result["matched_null"] = {"b": bl.B_NULL, "mean": float(nl.mean()), "sd": float(nl.std(ddof=1)),
                                  "share_of_gain": float(nl.mean() / boot["mean"]) if boot["mean"] else None,
                                  "flag_ge_50pct": bool(boot["mean"] > 0 and nl.mean() / boot["mean"] >= 0.5),
                                  "empirical_p": float((1 + (nl >= boot["mean"]).sum()) / (bl.B_NULL + 1))}
    else:
        result["verdict"] = "NOT_EVALUABLE"
    n.atomic_write(os.path.join(out_dir, "ipsc_ctx3_result.json"), result)
    return result


def selftest() -> int:
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    results: list = []

    def ck(name, cond, detail=""):
        results.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:76s} {detail}")

    g = globals()
    env = {k: os.environ.get(k) for k in ("CELLGEMMA_DIR", "IPSC_BULK", "IPSC_CONTROLS")}
    saved = (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder, runner.gpu_free_mib,
             runner.MODEL_DIR, v.load_all, g["N_EVAL"], g["N_BANK"], g["MIN_COMPLETE"], g["MIN_BANK"], dict(EXPECT),
             bl.MIN_COMPLETE)
    try:
        ck("constants match the pre-registration and the K562 blend",
           (N_EVAL, N_BANK, N_RUN, MIN_RUN, MIN_CELLS, MIN_REF_CP10K, MAX_RATIO, REPEATS, CELLS, DEC, TAG, W_CTX, bl.GOAL)
           == (150, 180, 80, 60, 100, 0.1, 0.7, (0,), (0, 1, 2), "vcc", "ipsc-blend-v1", 0.2, 0.0035))
        tn = [f"T{i:03d}" for i in range(100)]
        kgf = {t: "s" for t in tn}
        Xf = np.full((101, 100), 10.0)
        Xf[np.arange(100), np.arange(100)] = 1.0   # each knockdown lowers its own gene only
        bf = {"X": Xf, "genes": tn, "target": np.array([*tn, "NON-TARGETING"]), "nt": np.array([False] * 100 + [True]),
              "n_cells": np.full(101, 500.0), "ad": np.zeros(101, dtype=np.int64)}
        evf, bankf, npf = split(kgf, bf)
        ck("fraction rule: 100 eligible -> evaluation 60 (0.6 x 100), bank the next 40, disjoint",
           npf == 100 and len(evf) == 60 and len(bankf) == 40 and not set(evf) & set(bankf), (len(evf), len(bankf)))
        saved_frac = g["EVAL_FRAC"]
        g["EVAL_FRAC"] = 1.0   # the stand-in runs below use their own small sizes
        rng = np.random.default_rng(3)
        genes = [f"G{i:03d}" for i in range(60)]
        names = ["OKAY", "FEWCELLS", "NODROP", "UNDETECTED", "KLF1", "OKAY2"]
        X = np.full((len(names) + 1, 60), 10.0)
        ncell = np.array([500, 50, 500, 500, 500, 500, 9000.0])
        X[:, :6] = 10.0
        for r, t in enumerate(names):
            if t in genes:
                pass
        genes[:6] = names
        X[1, 1] = 1.0       # FEWCELLS has a drop but too few cells
        X[0, 0] = 2.0       # OKAY: 2 vs 10 (ratio 0.2)
        X[2, 2] = 9.0       # NODROP: 0.9 of reference
        X[3, 3] = 0.0
        X[6, 3] = 0.0       # UNDETECTED: absent in the reference too
        X[4, 4] = 1.0       # KLF1 excluded
        X[5, 5] = 3.0       # OKAY2 ratio 0.3
        b = {"X": X, "genes": genes, "target": np.array([*names, "NON-TARGETING"]), "nt": np.array([False] * 6 + [True]),
             "n_cells": ncell, "ad": np.zeros(7, dtype=np.int64)}
        ck("eligibility: cells, detection and own-gene drop; excluded names and the reference row never pass",
           sorted(eligible(b)) == ["OKAY", "OKAY2"], eligible(b))
        kg = {t: "s" for t in ("OKAY", "OKAY2")}
        g["N_EVAL"], g["N_BANK"] = 1, 1
        ev, bank, npool = split(kg, b)
        ck("split: disjoint, deterministic, sized by the constants", len(ev) == 1 and len(bank) == 1 and ev != bank
           and (ev, bank, npool) == split(kg, b) and npool == 2)
        g["N_EVAL"], g["N_BANK"] = saved[7], saved[8]
        with tempfile.TemporaryDirectory() as tmp:
            md = os.path.join(tmp, "model")
            os.makedirs(md)
            k562 = n._mock_model_dir(md)["k562"]
            mnames = [t.upper() for t in k562["genes"]]
            os.makedirs(os.path.join(md, "decoders", DEC))
            with open(os.path.join(md, "decoders", DEC, "mean_delta_global.json"), "w") as fh:
                json.dump({t: float(rng.normal(0, 0.05)) for t in mnames}, fh)
            base = np.array(k562["cells"][0]["expression"])
            cj = os.path.join(tmp, "controls.json")
            json.dump({"ipsc_t": {"genes": mnames, "cells": [{"expression": list(base * rng.uniform(.8, 1.2, len(mnames)))}
                                                            for _ in range(3)]}}, open(cj, "w"))
            tg = [t for t in mnames if t.startswith("GENE")][:14]
            fgenes = [t for t in mnames if not t.startswith("SILENT")][::-1]
            Xb = np.full((len(tg) + 1, len(fgenes)), 8.0)
            Xb *= np.exp(rng.normal(0, 0.3, Xb.shape))
            gpos = {t: i for i, t in enumerate(fgenes)}
            for r, t in enumerate(tg):
                Xb[r, gpos[t]] = 1.0                       # every target has a visible own-gene drop
            bp = os.path.join(tmp, "bulk.npz")
            np.savez(bp, X=Xb, target=np.array([*tg, "NON-TARGETING"]), nt=np.array([False] * len(tg) + [True]),
                     n_cells=np.array([300.0] * len(tg) + [9000.0]), ad=np.zeros(len(tg) + 1, dtype=np.int64),
                     genes=np.array(fgenes), h5ad_sha256=np.array("x"))
            os.environ["IPSC_BULK"], os.environ["IPSC_CONTROLS"] = bp, cj
            g["N_EVAL"], g["N_BANK"], g["N_RUN"], g["MIN_RUN"], g["MIN_BANK"] = 6, 5, 6, 4, 3
            os.environ["CELLGEMMA_DIR"] = md
            try:
                load_all(md)
                ck("an unpinned or changed input file is refused", False)
            except n.Refusal:
                ck("an unpinned or changed input file is refused", True)
            EXPECT.update(bulk=n.sha_file(bp), controls=n.sha_file(cj))

            class Decoder:
                def __call__(self, feats, ctrl_vals):
                    return (feats[:, 0] * 2 - 1) / (1 + feats[:, 1] / 20.0)

            @contextlib.contextmanager
            def lease(ttl):
                yield

            v.clear_gpu, v.shared_lease = (lambda: []), lease
            runner.load_model = lambda wd, **kw: (n._StandInTok(mnames), n._StandInModel(len(mnames), 1.5, 0.3), {})
            runner.load_decoder = lambda name: (Decoder(), {})
            runner.gpu_free_mib = lambda: 14909
            rows, ctx, identity = load_all(md)
            ck("plan: 6 knockdowns x 3 contexts x 1 decode, vcc decoder, own seeds, different prompts per context",
               len(rows) == 18 and all(r["decoder"] == DEC and r["repeat"] == 0 for r in rows)
               and [r["cell_idx"] for r in rows[:3]] == [0, 1, 2] and len({r["seed"] for r in rows}) == 18
               and len({r["prompt"] for r in rows[:3]}) == 3)
            xx = jc.cell_ctx(md, load_controls(), 0)
            ck("the prompt of context 0 uses control cell 0 and the vcc mean shift, not the bundled K562 cell",
               rows[0]["prompt"] == runner.build_prompt(rows[0]["perturbation_text"], mnames, xx["ctrl"], xx["baseline"])
               and not np.allclose(xx["ctrl"], base))
            out = os.path.join(tmp, "out")
            later = (v.utc_now() + dt.timedelta(hours=1)).isoformat()
            argv = ["--expect-bulk-sha", EXPECT["bulk"], "--expect-controls-sha", EXPECT["controls"]]
            with contextlib.redirect_stdout(io.StringIO()):
                rc = main(["--run", "--out-dir", out, "--stop-new-rows-at", later, *argv])
                rc2 = main(["--analyse", "--out-dir", out, *argv])
            res = json.load(open(os.path.join(out, "ipsc_ctx3_result.json")))
            ck("full stand-in run: 6 complete, 5 bank knockdowns, a verdict from the blend gain",
               rc == 0 and rc2 == 0 and res["n_complete"] == 6 and res["bank_with_effect"] == 5
               and res["verdict"] == verdict(res["blend_gain"], 6) and res["verdict"] in ("PASS", "FAIL"),
               f"rc={rc},{rc2} {res.get('verdict')}")
            ck("secondary results present: one-context blend, 3-minus-1, weights, gated CV, model alone, matched null",
               {"sd_of_gain_per_knockdown", "share_positive", "by_weight_descriptive", "model_alone_minus_ref",
                "matched_null", "one_context_blend_gain", "three_minus_one_context", "gated_cv_descriptive"} <= set(res) and "0.0" in res["by_weight_descriptive"]
               and abs(res["by_weight_descriptive"]["0.0"]) < 1e-12)
            g["MIN_BANK"] = 99
            part = analyse(md, out)
            ck("a bank under the minimum is NOT_EVALUABLE", part["verdict"] == "NOT_EVALUABLE")
            g["MIN_BANK"] = 3
    finally:
        (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder, runner.gpu_free_mib,
         runner.MODEL_DIR, v.load_all, g["N_EVAL"], g["N_BANK"], g["MIN_COMPLETE"], g["MIN_BANK"], pinned, bl.MIN_COMPLETE) = saved
        g["N_RUN"], g["MIN_RUN"] = 80, 60
        g["EVAL_FRAC"] = saved_frac
        EXPECT.clear()
        EXPECT.update(pinned)
        for k, val in env.items():
            if val is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = val
    print(f"\nIPSC CTX3 SELF-TEST (stand-ins, no GPU, no weights): {sum(results)}/{len(results)} pass")
    print(f"sha256: {n.sha_file(os.path.abspath(__file__))}")
    return 0 if all(results) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    for m in ("selftest", "plan", "run", "analyse"):
        mode.add_argument(f"--{m}", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--stop-new-rows-at")
    ap.add_argument("--expect-bulk-sha")
    ap.add_argument("--expect-controls-sha")
    args = ap.parse_args(argv)
    try:
        if args.selftest:
            return selftest()
        model_dir = os.environ.get("CELLGEMMA_DIR", "")
        if not os.path.isdir(model_dir):
            ap.error("set CELLGEMMA_DIR")
        runner.MODEL_DIR = model_dir
        EXPECT["bulk"], EXPECT["controls"] = args.expect_bulk_sha, args.expect_controls_sha
        if args.plan:
            rows, _, ident = load_all(model_dir)
            print(len(rows), "rows;", len({r["symbol"] for r in rows}), "evaluation knockdowns; eligible in the KG:",
                  ident["n_eligible_in_kg"], "; first:", [r["row_id"] + f"__r{r['repeat']}" for r in rows[:3]],
                  "last:", rows[-1]["row_id"] + f"__r{rows[-1]['repeat']}")
            return 0
        if not args.out_dir:
            ap.error("--out-dir is required")
        if args.run:
            stop = dt.datetime.fromisoformat(args.stop_new_rows_at.replace("Z", "+00:00"))
            v.load_all = load_all
            v.LEASE_HOLDER = "cellgemma-ipsc-ctx3"
            return v.run(model_dir, args.out_dir, stop)
        res = analyse(model_dir, args.out_dir)
        print("complete knockdowns:", res["n_complete"], "verdict:", res["verdict"])
        if "blend_gain" in res:
            b = res["blend_gain"]
            print(f"blend gain (w={W_CTX}) {b['mean']:+.4f}  CI95 [{b['ci95'][0]:+.4f}, {b['ci95'][1]:+.4f}]")
        return 0
    except n.Refusal as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
