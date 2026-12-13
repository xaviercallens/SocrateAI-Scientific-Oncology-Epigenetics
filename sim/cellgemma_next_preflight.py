#!/usr/bin/env python3
"""P0 preflight for the next CellGemma observed-data run under the owner's threshold
(protocol/OWNER-THRESHOLD-OBSERVED-DATA.md: PASS if the 95 % bootstrap CI of model minus mean shift
is above 0).

Written 2026-12-06 by a language model (Claude). Not human-checked.

Effect size and spread come from an earlier run, not from the next run's data: the per-knockdown
paired differences (3-cell model minus 3-cell mean shift) of the follow-up run
results/t4_obs_k562_cells_20261206_result.json (26 knockdowns). The next run uses fresh knockdowns.
Worlds: resample those 26 differences, recentre them on a true effect delta, draw n knockdowns, and
apply the decision rule (bootstrap 2,000 draws in the preflight; 10,000 in the real run).

    python3 -I -B sim/cellgemma_next_preflight.py --selftest
    python3 -I -B sim/cellgemma_next_preflight.py --run OUT.json
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "results", "t4_obs_k562_cells_20261206_result.json")
WORLDS, BOOT, SEED = 2000, 2000, 20261206
SECONDS_PER_ROW, DECODES, WINDOW_HOURS = 113, 3, 6.5


def diffs():
    r = json.load(open(SRC))["per_perturbation_r"]
    return np.array(r["model"], float) - np.array(r["mean_shift"], float)


def passes(d, rng):
    idx = rng.integers(0, len(d), size=(BOOT, len(d)))
    return np.quantile(d[idx].mean(1), 0.025) > 0


def power(base, delta, n, rng):
    centred = base - base.mean()
    return float(np.mean([passes(rng.choice(centred, n) + delta, rng) for _ in range(WORLDS)]))


def run(out):
    base = diffs()
    rng = np.random.default_rng(SEED)
    res = {"label": "P0 PREFLIGHT; resampled from the 2026-12-06 follow-up run; not a result",
           "source_n": len(base), "source_mean": float(base.mean()), "source_sd": float(base.std(ddof=1)),
           "cells": []}
    for delta in (0.0, 0.004, 0.008):
        for n in (40, 80, 120, 180, 240):
            p = power(base, delta, n, rng)
            nights = n * DECODES * SECONDS_PER_ROW / 3600 / WINDOW_HOURS
            res["cells"].append({"delta": delta, "n_knockdowns": n, "pass_rate": p,
                                 "gpu_nights_at_113s": round(nights, 2)})
            print(f"delta={delta:.3f} n={n:3d} pass={p:.3f} nights={nights:.1f}", flush=True)
    json.dump(res, open(out, "w"), indent=1)


def selftest():
    ok = []

    def ck(name, cond):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}")

    rng = np.random.default_rng(0)
    ck("a clearly positive sample passes", passes(np.full(30, 0.01) + rng.normal(0, 1e-3, 30), rng))
    ck("a clearly negative sample fails", not passes(np.full(30, -0.01), rng))
    b = diffs()
    ck("26 paired differences read", len(b) == 26)
    ck("their mean matches the facts file (+0.0036)", abs(b.mean() - 0.0036) < 5e-4)
    print(f"\nCELLGEMMA NEXT PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    if sys.argv[1:2] == ["--run"]:
        run(sys.argv[2])
        sys.exit(0)
    print(__doc__)
