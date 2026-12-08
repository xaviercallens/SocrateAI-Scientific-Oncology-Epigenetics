#!/usr/bin/env python3
"""P0 preflight for the SECOND design of the OrgaGemma v4 test: AUROC within the primary. Simulation only.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

The first design (all primaries together, goal +0.01) was NOT REGISTRABLE (protocol/AMENDMENTS.md,
2026-12-08): a subtype effect moves the pooled AUROC by +0.004, not +0.01. This second design counts pairs of
test patients of the same primary only, where "primary alone" gives exactly 0.5. Same goal: +0.01.

Same worlds as the first preflight (sim/orgagemma_v4_preflight.py): the real patients keep their primary,
subtype and side of the split; their sites are drawn; tau is the standard deviation of the subtype shift.
Read of the real file: exposures only. No metastatic site of a patient is read.

    python3 -I -B sim/orgagemma_v4_within_preflight.py --selftest
    python3 -I -B sim/orgagemma_v4_within_preflight.py --run DATA_CLINICAL_SAMPLE.txt results/orgagemma_v4_within_preflight_20261208.json
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgagemma_v4 as v4  # noqa: E402
import orgagemma_v4_preflight as p1  # noqa: E402

TAUS = (0.0, 0.15, 0.25, 0.35, 0.5)
WORLDS = {0.0: 1000, 0.15: 400, 0.25: 400, 0.35: 400, 0.5: 400}
BOOT_SIM, SEED = 400, 20261209          # a seed of its own: not the worlds of the first preflight
POWER_BAR, FALSE_BAR, TAU_BAR = 0.80, 0.05, 0.35


def table_of(t, rates, tau, worlds, rng):
    res = [v4.evaluate(p1.world(t, rates, tau, rng), boot=BOOT_SIM, seed=int(rng.integers(0, 2 ** 31))) for _ in range(worlds)]
    g = np.array([r["within"]["mean_gain"] for r in res])
    return {"pass_rate": float(np.mean([r["within"]["verdict"] == "PASS" for r in res])), "mean_gain": float(g.mean()),
            "sd_gain": float(g.std()), "share_gain_at_least_goal": float((g >= v4.GOAL).mean()),
            "share_interval_above_0": float(np.mean([r["within"]["ci95"][0] > 0 for r in res])),
            "pooled_mean_gain": float(np.mean([r["mean_delta"] for r in res]))}


def run(path, out_path):
    t0 = time.time()
    t = p1.exposures(path)
    rates = p1.frozen_rates(t["primaries"])
    out = {"label": "P0 preflight of the second design (within the primary), simulation only; exposures read, no "
                    "metastatic site of a patient read",
           "patients": int(len(t["cell"])), "test_patients": int(t["test"].sum()), "cells": len(t["cells"]),
           "worlds": {str(k): v for k, v in WORLDS.items()}, "boot": BOOT_SIM, "seed": SEED, "goal": v4.GOAL, "table": {}}
    for ti, tau in enumerate(TAUS):
        rng = np.random.default_rng(SEED + 1000 * ti)
        out["table"][str(tau)] = table_of(t, rates, tau, WORLDS[tau], rng)
        d = out["table"][str(tau)]
        print("tau %.2f pass %.3f mean gain within %+.4f sd %.4f | pooled %+.4f (%.0f s)"
              % (tau, d["pass_rate"], d["mean_gain"], d["sd_gain"], d["pooled_mean_gain"], time.time() - t0), flush=True)
    null, power = out["table"]["0.0"]["pass_rate"], out["table"][str(TAU_BAR)]["pass_rate"]
    out["decision"] = "REGISTRABLE" if (null <= FALSE_BAR and power >= POWER_BAR) else "NOT REGISTRABLE as a confirmatory test"
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("decision:", out["decision"])
    return 0


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    rng = np.random.default_rng(0)
    names = ["Lung", "Breast", "Prostate"]
    cp = np.array([0, 0, 0, 1, 1, 2])
    t = {"primaries": names, "cells": [(names[p], "s%d" % i) for i, p in enumerate(cp)], "cell": rng.integers(0, 6, size=6000),
         "cell_primary": cp, "test": rng.random(6000) < 0.3, "double": 0}
    rates = np.array([[0.3, 0.2, 0.4, 0.35, 0.1, 0.3], [0.25, 0.3, 0.2, 0.5, 0.1, 0.15], [0.1, 0.3, 0.1, 0.8, 0.05, 0.05]])
    old_boot = globals()["BOOT_SIM"]
    globals()["BOOT_SIM"] = 200
    try:
        a, b = table_of(t, rates, 0.0, 12, rng), table_of(t, rates, 0.8, 12, rng)
    finally:
        globals()["BOOT_SIM"] = old_boot
    ck("within the primary the null does not pass and its gain is centred near 0", a["pass_rate"] <= 0.1 and abs(a["mean_gain"]) < 0.01, a)
    ck("a strong subtype effect passes, and the gain within the primary is larger than the pooled gain",
       b["pass_rate"] >= 0.9 and b["mean_gain"] > b["pooled_mean_gain"] > 0, b)
    ck("the bars are those of the first preflight; the seed is its own",
       (POWER_BAR, FALSE_BAR, TAU_BAR) == (p1.POWER_BAR, p1.FALSE_BAR, p1.TAU_BAR) and SEED != p1.SEED and TAUS == p1.TAUS)
    print(f"\nORGAGEMMA V4 WITHIN PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        i = sys.argv.index("--run")
        sys.exit(run(sys.argv[i + 1], sys.argv[i + 2]))
    print(__doc__)
