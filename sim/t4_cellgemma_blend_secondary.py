#!/usr/bin/env python3
"""Pre-specified secondary: CellGemma as a prior blended with the observed leave-one-out mean, on Jurkat.

Written 2026-12-10 by a language model (Claude). Not human-checked. Registered in protocol/AMENDMENTS.md
("Blend prior: pre-specified secondary on the two Jurkat runs", 2026-12-10) BEFORE it is computed.

The K562 blend test (protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md) passed: w = 0.1, +0.0067 [+0.0039, +0.0095].
This replicates the same rule on another cell line, with the weight fixed at that test's w = 0.1 (NOT the
w = 0.3 seen afterwards):
    blend = (1 - w) * observed leave-one-out mean + w * model
    gain  = per knockdown, r(blend, measured) - r(observed leave-one-out mean, measured)
    PASS  if mean gain >= +0.0035 and the 95 % bootstrap lower bound is above 0 (same rule as K562).
Specificity control: the same blend with the model prediction of ANOTHER knockdown (rows shifted by one).

It does not change the registered analyses: it wraps obs.compare, records the blend on the same truth and
arms, and writes blend_secondary.json. Run it on a COPY of the run folder, never on the run folder itself
(the wrapped analyse() writes its own result files).

    python3 -I -B t4_cellgemma_blend_secondary.py --selftest
    CELLGEMMA_DIR=... python3 -I -B t4_cellgemma_blend_secondary.py --module t4_cellgemma_jurkat_ctx \
        --out-dir COPY [--first-run NPZ]
    CELLGEMMA_DIR=... python3 -I -B t4_cellgemma_blend_secondary.py --module t4_cellgemma_jurkat --out-dir COPY
"""
from __future__ import annotations

import argparse
import importlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)

import numpy as np  # noqa: E402

W = 0.1
GOAL = 0.0035
MODULES = ("t4_cellgemma_jurkat", "t4_cellgemma_jurkat_ctx")


def blend_block(truth: np.ndarray, arms: dict, pearson, boot_ci) -> dict:
    """Pure. truth (P, G); arms must hold 'model' and 'observed_mean_leave_one_out', both (P, G)."""
    loo, m = arms["observed_mean_leave_one_out"], arms["model"]
    P = truth.shape[0]
    blend = (1 - W) * loo + W * m
    wrong = (1 - W) * loo + W * np.roll(m, 1, axis=0)
    r = lambda a: np.array([pearson(a[i], truth[i]) for i in range(P)])  # noqa: E731
    r_loo, r_b, r_w = r(loo), r(blend), r(wrong)
    gain = boot_ci(r_b - r_loo)
    verdict = ("NOT_EVALUABLE" if P < 40 else
               "PASS" if gain["mean"] >= GOAL and gain["ci95"][0] > 0 else "FAIL")
    return {"w": W, "goal": GOAL, "n": int(P), "verdict": verdict,
            "blend_minus_loo": gain,
            "wrong_knockdown_blend_minus_loo": boot_ci(r_w - r_loo),
            "blend_minus_wrong_knockdown_blend": boot_ci(r_b - r_w),
            "mean_r": {"loo": float(r_loo.mean()), "blend": float(r_b.mean()), "wrong_blend": float(r_w.mean())}}


def run(module: str, out_dir: str, first_run: str | None) -> dict:
    if module not in MODULES:
        raise SystemExit(f"module must be one of {MODULES}")
    mod = importlib.import_module(module)
    obs, sp = mod.obs, mod.sp
    captured = {}
    orig = obs.compare

    def wrapped(truth, arms):
        res = orig(truth, arms)
        captured.update(blend_block(truth, arms, sp.pearson, obs.boot_ci))
        captured["registered_primary_unchanged"] = res["model_minus"]["observed_mean_leave_one_out"]
        return res

    obs.compare = wrapped
    try:
        model_dir = os.environ.get("CELLGEMMA_DIR", "")
        if not os.path.isdir(model_dir):
            raise SystemExit("set CELLGEMMA_DIR")
        mod.runner.MODEL_DIR = model_dir
        args = (model_dir, out_dir) + ((first_run,) if module.endswith("_ctx") else ())
        mod.analyse(*args)
    finally:
        obs.compare = orig
    captured.update(module=module, script_sha256=mod.n.sha_file(os.path.abspath(__file__)),
                    analysed_module_sha256=mod.n.sha_file(mod.__file__))
    with open(os.path.join(out_dir, "blend_secondary.json"), "w") as fh:
        json.dump(captured, fh, indent=1)
    return captured


def selftest() -> int:
    rng = np.random.default_rng(0)
    res = []

    def ck(name, ok):
        res.append(bool(ok)); print(("PASS  " if ok else "FAIL  ") + name)

    def pearson(a, b):
        return float(np.corrcoef(a, b)[0, 1])

    def boot_ci(d):
        d = np.asarray(d, float); g = np.random.default_rng(0)
        m = d[g.integers(0, d.size, (2000, d.size))].mean(axis=1)
        return {"n": int(d.size), "mean": float(d.mean()),
                "ci95": [float(np.quantile(m, .025)), float(np.quantile(m, .975))]}

    P, G = 60, 300
    common = rng.normal(size=G)
    spec = rng.normal(size=(P, G))
    truth = common + spec
    loo = np.tile(common, (P, 1)) + rng.normal(scale=.1, size=(P, G))
    good = {"observed_mean_leave_one_out": loo, "model": common + spec + rng.normal(scale=2, size=(P, G))}
    b = blend_block(truth, good, pearson, boot_ci)
    ck("a model carrying knockdown-specific signal passes and beats its wrong-knockdown blend",
       b["verdict"] == "PASS" and b["blend_minus_wrong_knockdown_blend"]["ci95"][0] > 0)
    bad = {"observed_mean_leave_one_out": loo, "model": np.tile(common, (P, 1)) + rng.normal(scale=2, size=(P, G))}
    b2 = blend_block(truth, bad, pearson, boot_ci)
    ck("a generic-only model does not beat its wrong-knockdown blend",
       b2["blend_minus_wrong_knockdown_blend"]["ci95"][0] <= 0 <= b2["blend_minus_wrong_knockdown_blend"]["ci95"][1]
       or abs(b2["blend_minus_wrong_knockdown_blend"]["mean"]) < 0.002)
    ck("under 40 knockdowns: NOT_EVALUABLE",
       blend_block(truth[:10], {k: x[:10] for k, x in good.items()}, pearson, boot_ci)["verdict"] == "NOT_EVALUABLE")
    ck("weight and goal are the K562 test's (w 0.1, goal +0.0035)", W == 0.1 and GOAL == 0.0035)
    print(f"\nBLEND SECONDARY SELF-TEST: {sum(res)}/{len(res)} pass")
    return 0 if all(res) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--module")
    ap.add_argument("--out-dir")
    ap.add_argument("--first-run")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    r = run(a.module, a.out_dir, a.first_run)
    g = r["blend_minus_loo"]
    print(f"{a.module}: blend (w={W}) minus leave-one-out {g['mean']:+.4f} CI95 [{g['ci95'][0]:+.4f}, {g['ci95'][1]:+.4f}]"
          f" -> {r['verdict']}; specific part {r['blend_minus_wrong_knockdown_blend']['mean']:+.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
