#!/usr/bin/env python3
"""P0 preflight for the OrgaGemma v4 test (subtype added to the primary, held-out patients). Simulation only.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

Read here, of the real file: EXPOSURES only, that is, for each metastatic patient of the 18 v3 primaries, the
primary, the value of the SUBTYPE column and the side of the fixed split. The metastatic sites of the patients
are not read. The share of each site per primary comes from the frozen v3 rows (already published).

Simulated worlds keep the real patients (primary, subtype, split) and draw their sites: the log-odds of a site
is the primary's, plus, for each subtype of a primary that has several, a shift drawn with standard deviation
tau. tau = 0 is the null (the subtype tells nothing). The test of sim/orgagemma_v4.py is then applied:
PASS if the mean AUROC gain over the six sites is at least +0.01 and its 95 % bootstrap interval is above 0.

    python3 -I -B sim/orgagemma_v4_preflight.py --selftest
    python3 -I -B sim/orgagemma_v4_preflight.py --run DATA_CLINICAL_SAMPLE.txt results/orgagemma_v4_preflight_20261208.json
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgagemma_v3 as v3  # noqa: E402
import orgagemma_v4 as v4  # noqa: E402

TAUS = (0.0, 0.15, 0.25, 0.35, 0.5)
WORLDS = {0.0: 1000, 0.15: 400, 0.25: 400, 0.35: 400, 0.5: 400}
BOOT_SIM, SEED = 400, 20261208
POWER_BAR, FALSE_BAR, TAU_BAR = 0.80, 0.05, 0.35


def exposures(path):
    """The real patients without their sites: the table of v4 with the outcome array removed."""
    t = v4.load(path)
    t.pop("y")
    return t


def frozen_rates(names):
    """primaries x sites: share of the primary's metastatic patients with the site, from the frozen v3 rows."""
    out = {}
    with open(v3.FROZEN) as fh:
        head = fh.readline().rstrip("\n").split("|")
        for line in fh:
            d = dict(zip(head, line.rstrip("\n").split("|")))
            out[d["primary"]] = [float(d[f"n_{s}"]) / float(d["n_metastatic"]) for s in v4.SITES]
    return np.clip(np.array([out[p] for p in names]), 0.005, 0.995)


def world(t, rates, tau, rng):
    """The table with simulated sites. Subtypes of a primary with a single subtype get no shift."""
    cp = t["cell_primary"]
    several = np.bincount(cp)[cp] > 1
    shift = tau * rng.normal(size=(len(cp), rates.shape[1])) * several[:, None]
    logit = np.log(rates[cp] / (1 - rates[cp])) + shift
    p = 1 / (1 + np.exp(-logit))
    y = rng.random((len(t["cell"]), rates.shape[1])) < p[t["cell"]]
    return {**t, "y": y}


def run(path, out_path):
    t0 = time.time()
    t = exposures(path)
    rates = frozen_rates(t["primaries"])
    cp = t["cell_primary"]
    out = {"label": "P0 preflight, simulation only; exposures read, no metastatic site of a patient read",
           "patients": int(len(t["cell"])), "test_patients": int(t["test"].sum()), "cells": len(t["cells"]),
           "primaries_with_several_subtypes": int((np.bincount(cp) > 1).sum()),
           "patients_meeting_two_primary_rules": t["double"],
           "worlds": {str(k): v for k, v in WORLDS.items()}, "boot": BOOT_SIM, "seed": SEED, "goal": v4.GOAL, "table": {}}
    for ti, tau in enumerate(TAUS):
        rng = np.random.default_rng(SEED + 1000 * ti)
        res = [v4.evaluate(world(t, rates, tau, rng), boot=BOOT_SIM, seed=int(rng.integers(0, 2 ** 31))) for _ in range(WORLDS[tau])]
        d = np.array([r["mean_delta"] for r in res])
        out["table"][str(tau)] = {"pass_rate": float(np.mean([r["verdict"] == "PASS" for r in res])), "mean_gain": float(d.mean()),
                                  "sd_gain": float(d.std()), "share_gain_at_least_goal": float((d >= v4.GOAL).mean()),
                                  "share_interval_above_0": float(np.mean([r["ci95"][0] > 0 for r in res]))}
        print("tau %.2f pass %.3f mean gain %+.4f sd %.4f (%.0f s)" % (tau, out["table"][str(tau)]["pass_rate"], d.mean(), d.std(),
                                                                   time.time() - t0), flush=True)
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
    cell = rng.integers(0, 6, size=6000)
    t = {"primaries": names, "cells": [(names[p], "s%d" % i) for i, p in enumerate(cp)], "cell": cell, "cell_primary": cp,
         "test": rng.random(6000) < 0.3, "double": 0}
    rates = np.array([[0.3, 0.2, 0.4, 0.35, 0.1, 0.3], [0.25, 0.3, 0.2, 0.5, 0.1, 0.15], [0.1, 0.3, 0.1, 0.8, 0.05, 0.05]])
    w0 = world(t, rates, 0.0, rng)
    got = np.array([w0["y"][cp[cell] == p].mean(0) for p in range(3)])
    ck("with no subtype effect the simulated shares are the primary's shares", np.abs(got - rates).max() < 0.04, np.abs(got - rates).max())
    w1 = world(t, rates, 1.0, rng)
    one = np.array([w1["y"][cell == 5].mean(0)])
    ck("a primary with a single subtype gets no shift; subtypes of a primary with several do differ",
       np.abs(one - rates[2]).max() < 0.06 and np.abs(w1["y"][cell == 0].mean(0) - w1["y"][cell == 1].mean(0)).max() > 0.1)
    r0 = [v4.evaluate(world(t, rates, 0.0, rng), boot=200, seed=i) for i in range(12)]
    r1 = [v4.evaluate(world(t, rates, 0.8, rng), boot=200, seed=i) for i in range(12)]
    ck("the null does not pass; a strong subtype effect passes",
       sum(r["verdict"] == "PASS" for r in r0) == 0 and sum(r["verdict"] == "PASS" for r in r1) >= 10,
       ([round(r["mean_delta"], 4) for r in r0], [round(r["mean_delta"], 4) for r in r1]))
    ck("the null gain is centred at or below 0", np.mean([r["mean_delta"] for r in r0]) < 0.003)
    if os.path.exists(v3.FROZEN):
        fr = frozen_rates(["Lung", "Prostate"])
        ck("frozen v3 shares are read per primary and site, own organ included as recorded",
           fr.shape == (2, 6) and (fr > 0).all() and (fr < 1).all() and fr[1, v4.SITES.index("Bone_Met")] > 0.5, fr)
    print(f"\nORGAGEMMA V4 PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--time" in sys.argv:                      # cost of one null world under the load of the moment; no result shown
        t_ = exposures(sys.argv[sys.argv.index("--time") + 1])
        r_ = frozen_rates(t_["primaries"])
        t0_ = time.time()
        v4.evaluate(world(t_, r_, 0.0, np.random.default_rng(1)), boot=BOOT_SIM, seed=1)
        print("patients %d test %d cells %d | seconds per world: %.2f" % (len(t_["cell"]), t_["test"].sum(), len(t_["cells"]), time.time() - t0_))
        sys.exit(0)
    if "--run" in sys.argv:
        i = sys.argv.index("--run")
        sys.exit(run(sys.argv[i + 1], sys.argv[i + 2]))
    print(__doc__)
