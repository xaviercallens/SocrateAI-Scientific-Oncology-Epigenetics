#!/usr/bin/env python3
"""Replay of two finished CellGemma blend runs with the length guard and, for CD4+, with other decoders. No new decode.

Written 2026-12-13 by a language model (Claude). Not human-checked. Registered rule: protocol/CELLGEMMA-GUARD-REPLAY-PREREG.md
(committed with this script before the run). One run, one analysis. Needs the model folder, the stored row files and the data
files of the two runs (VM T4); CPU only (CUDA_VISIBLE_DEVICES= to keep the GPU free).

    python3 -B sim/cellgemma_guard_replay.py --selftest
    CELLGEMMA_DIR=... python3 -B sim/cellgemma_guard_replay.py --analyse cd4  --out-dir <cd4 out> --result FILE   (set CD4_BULK, CD4_CONTROLS / IPSC_BULK, IPSC_CONTROLS as in that run; --expect-bulk-sha, --expect-controls-sha required)
    CELLGEMMA_DIR=... python3 -B sim/cellgemma_guard_replay.py --analyse ctx3 --out-dir <ctx3 out> --result FILE
"""
from __future__ import annotations

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402

import cellgemma_length_guard as lg  # noqa: E402

GOAL = 0.0035
CD4_DECODERS = ("jurkat", "parse", "tisch", "vcc")    # jurkat = registered; parse = the one named a priori (primary immune cells)


def verdict(boot):
    return "PASS" if (boot["mean"] >= GOAL and boot["ci95"][0] > 0) else "FAIL"


def guarded_model(res, valid, ctrl, md, keep, ref, predicted_delta):
    """Model signature of one knockdown from its valid decodes only; none valid -> the reference (gain 0)."""
    idx = [i for i, ok in enumerate(valid) if ok]
    if not idx:
        return np.asarray(ref, dtype=np.float64), 0
    return predicted_delta(ctrl[idx], md, res[idx])[keep], len(idx)


def _setup():
    import t4_cellgemma_blend as bl
    import t4_cellgemma_jurkat_ctx as jc
    return bl, jc, bl.obs, bl.v, bl.n, bl.runner, bl.sp


def _texts(rows, out_dir, identity, ctx, n, key):
    t = {}
    for r in rows:
        body = n.read_checkpoint(os.path.join(out_dir, "rows", n.row_key(r) + ".raw.json"), n.fingerprint(identity, ctx, r))
        if body is not None:
            t[key(r)] = body["raw_text"]
    return t


def analyse_cd4(model_dir, out_dir):
    bl, jc, obs, v, n, runner, sp = _setup()
    import t4_cellgemma_cd4 as cd
    runner.MODEL_DIR = model_dir
    cd.check_pins()
    _, kg = n.load_inputs(model_dir)
    ctl_raw = cd.load_controls()["jurkat"]
    bulk = cd.load_bulk(cd.paths()[0])
    ev, bank, _ = cd.split(kg, bulk)
    rows, ctx, identity = cd.load_all(model_dir)
    texts = _texts(rows, out_dir, identity, ctx, n, lambda r: (r["symbol"], r["repeat"]))
    per = {}
    for name in CD4_DECODERS:
        try:
            jc.DEC = name
            controls = {name: ctl_raw}
            x = jc.cell_ctx(model_dir, controls, 0)
            cells = np.array([c["expression"] for c in ctl_raw["cells"]], dtype=np.float64)
            o = sp.observed_deltas(bulk, x["genes"], cells, "anchored")
            keep, deltas = o["keep"], o["deltas"]
            dec, _m = runner.load_decoder(name)
            vocab = set(x["genes"])
            bank_use = [g for g in bank if g in deltas]
            use = [g for g in ev if g in deltas and all((g, k) in texts for k in cd.REPEATS)]
            ref = np.mean([deltas[g] for g in bank_use], axis=0)
            c1 = cells[[0]]
            def residual(text):
                short, _c = v.truncate(text, vocab)
                return runner.reconstruct(short, x["genes"], x["ctrl"], x["baseline"], dec)[1].astype(np.float64)
            un, gu, nfall, nvalid = [], [], 0, 0
            for g in use:
                res = np.stack([residual(texts[(g, k)]) for k in cd.REPEATS])
                valid = lg.valid_mask([texts[(g, k)] for k in cd.REPEATS], vocab)
                nvalid += sum(valid)
                cr = np.repeat(c1, len(cd.REPEATS), axis=0)
                un.append(sp.predicted_delta(cr, x["md"], res)[keep])
                m, k_ = guarded_model(res, valid, cr, x["md"], keep, ref, sp.predicted_delta)
                nfall += (k_ == 0)
                gu.append(m)
            truth = np.stack([deltas[g] for g in use])
            d_un, d_gu = bl.gains(np.stack(un), ref, truth, bl.W), bl.gains(np.stack(gu), ref, truth, bl.W)
            per[name] = {"n": len(use), "unguarded": d_un.tolist(), "guarded": d_gu.tolist(), "knockdowns_all_decodes_invalid": int(nfall),
                         "share_valid_decodes": nvalid / (len(use) * len(cd.REPEATS))}
        except Exception as ex:  # a decoder that cannot be loaded is reported, not fatal
            per[name] = {"error": f"{type(ex).__name__}: {ex}"[:200]}
    out = {"label": "CD4+ blend replay with the length guard and other decoders; stored decodes, no new decode; registered FAIL of the original test unchanged",
           "w": bl.W, "goal": GOAL, "decoders": {}}
    for name, p in per.items():
        if "error" in p:
            out["decoders"][name] = p
            continue
        out["decoders"][name] = {"n": p["n"], "unguarded": obs.boot_ci(np.array(p["unguarded"])), "guarded": obs.boot_ci(np.array(p["guarded"])),
                                 "knockdowns_all_decodes_invalid": p["knockdowns_all_decodes_invalid"], "share_valid_decodes": p["share_valid_decodes"]}
    if "jurkat" in per and "error" not in per["jurkat"]:
        b = obs.boot_ci(np.array(per["jurkat"]["guarded"]) - np.array(per["jurkat"]["unguarded"]))
        out["P1_guard_minus_noguard_jurkat"] = {**b, "verdict": verdict(b)}
        for nm in ("parse", "tisch", "vcc"):
            if nm in per and "error" not in per[nm] and per[nm]["n"] == per["jurkat"]["n"]:
                b = obs.boot_ci(np.array(per[nm]["guarded"]) - np.array(per["jurkat"]["guarded"]))
                out[f"P2_{nm}_guarded_minus_jurkat_guarded"] = {**b, "verdict": verdict(b), "primary": nm == "parse"}
    return out


def analyse_ctx3(model_dir, out_dir):
    bl, jc, obs, v, n, runner, sp = _setup()
    import t4_cellgemma_ipsc_ctx3 as c3
    runner.MODEL_DIR = model_dir
    c3.check_pins()
    _, kg = n.load_inputs(model_dir)
    controls, bulk = c3.load_controls(), c3.load_bulk(c3.paths()[0])
    ev, bank, _ = c3.split(kg, bulk)
    rows, ctx, identity = c3.load_all(model_dir)
    texts = _texts(rows, out_dir, identity, ctx, n, lambda r: (r["symbol"], r["cell_idx"]))
    cx = {c: jc.cell_ctx(model_dir, controls, c) for c in c3.CELLS}
    x = cx[0]
    cells = np.array([c["expression"] for c in controls[c3.DEC]["cells"]], dtype=np.float64)
    o = sp.observed_deltas(bulk, x["genes"], cells, "anchored")
    keep, deltas = o["keep"], o["deltas"]
    dec, _m = runner.load_decoder(c3.DEC)
    vocab = set(x["genes"])
    bank_use = [g for g in bank if g in deltas]
    use = [g for g in ev if g in deltas and all((g, c) in texts for c in c3.CELLS)]
    ref = np.mean([deltas[g] for g in bank_use], axis=0)
    def residual(text, c):
        short, _c = v.truncate(text, vocab)
        return runner.reconstruct(short, x["genes"], cx[c]["ctrl"], cx[c]["baseline"], dec)[1].astype(np.float64)
    un, gu, nfall = [], [], 0
    ctrl3 = cells[list(c3.CELLS)]
    for g in use:
        res = np.stack([residual(texts[(g, c)], c) for c in c3.CELLS])
        valid = lg.valid_mask([texts[(g, c)] for c in c3.CELLS], vocab)
        un.append(sp.predicted_delta(ctrl3, x["md"], res)[keep])
        m, k_ = guarded_model(res, valid, ctrl3, x["md"], keep, ref, sp.predicted_delta)
        nfall += (k_ == 0)
        gu.append(m)
    truth = np.stack([deltas[g] for g in use])
    d_un, d_gu = bl.gains(np.stack(un), ref, truth, c3.W_CTX), bl.gains(np.stack(gu), ref, truth, c3.W_CTX)
    b = obs.boot_ci(d_gu - d_un)
    return {"label": "iPSC three-context blend replay with the length guard; stored decodes; registered FAIL of the original test unchanged",
            "w": c3.W_CTX, "n": len(use), "unguarded": obs.boot_ci(d_un), "guarded": obs.boot_ci(d_gu),
            "knockdowns_all_contexts_invalid": int(nfall), "P3_guard_minus_noguard": {**b, "verdict": verdict(b)}}


def selftest():
    pd = lambda ctrl, md, res: np.asarray(res, dtype=np.float64).mean(axis=0)   # stand-in: mean residual
    ctrl, md, keep, ref = np.zeros((3, 4)), np.zeros(4), np.arange(4), np.array([9.0, 9, 9, 9])
    res = np.array([[1.0, 1, 1, 1], [3.0, 3, 3, 3], [5.0, 5, 5, 5]])
    m_all, k_all = guarded_model(res, [True, True, True], ctrl, md, keep, ref, pd)
    m_two, k_two = guarded_model(res, [True, False, True], ctrl, md, keep, ref, pd)
    m_none, k_none = guarded_model(res, [False, False, False], ctrl, md, keep, ref, pd)
    c = [("all valid uses all three decodes", np.allclose(m_all, 3.0) and k_all == 3),
         ("one invalid decode is left out", np.allclose(m_two, 3.0) and k_two == 2),
         ("an invalid third decode is left out (mean of 1 and 3 is 2)",
          np.allclose(guarded_model(res, [True, True, False], ctrl, md, keep, ref, pd)[0], 2.0)),
         ("no valid decode returns the reference", np.allclose(m_none, ref) and k_none == 0),
         ("verdict PASS at the goal with the interval above 0", verdict({"mean": 0.0036, "ci95": [0.0001, 0.007]}) == "PASS"),
         ("verdict FAIL when the interval holds 0", verdict({"mean": 0.01, "ci95": [-0.001, 0.02]}) == "FAIL"),
         ("verdict FAIL below the goal", verdict({"mean": 0.003, "ci95": [0.001, 0.005]}) == "FAIL")]
    for name, ok in c:
        print("PASS" if ok else "FAIL", name)
    print(f"\nGUARD REPLAY SELF-TEST: {sum(ok for _, ok in c)}/{len(c)} pass")
    return 0 if all(ok for _, ok in c) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--analyse", choices=("cd4", "ctx3"))
    ap.add_argument("--out-dir")
    ap.add_argument("--result")
    ap.add_argument("--expect-bulk-sha")
    ap.add_argument("--expect-controls-sha")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not (a.analyse and a.out_dir and a.result):
        ap.error("--analyse cd4|ctx3 --out-dir DIR --result FILE")
    md = os.environ.get("CELLGEMMA_DIR", "")
    if not os.path.isdir(md):
        ap.error("set CELLGEMMA_DIR")
    if not (a.expect_bulk_sha and a.expect_controls_sha):
        ap.error("--expect-bulk-sha and --expect-controls-sha are required")
    import importlib
    mod = importlib.import_module("t4_cellgemma_cd4" if a.analyse == "cd4" else "t4_cellgemma_ipsc_ctx3")
    mod.EXPECT["bulk"], mod.EXPECT["controls"] = a.expect_bulk_sha, a.expect_controls_sha
    res = (analyse_cd4 if a.analyse == "cd4" else analyse_ctx3)(md, a.out_dir)
    with open(a.result, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v_ for k, v_ in res.items() if k.startswith("P")}, indent=1)[:1500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
