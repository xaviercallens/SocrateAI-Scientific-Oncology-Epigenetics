#!/usr/bin/env python3
"""P0 preflight for G4: does a 5-decode average beat the 3-decode average on Jurkat knockdowns?

Written 2026-12-13 by a language model (Claude). Not human-checked.

Reads no Jurkat value. Inputs from outside the test data:
  - the effect size: the K562 decodes preflight (results/cellgemma_decodes_preflight_20261207.json) fitted
    gain(k) = a - b/k on the K562 replication, b = 0.0119; the step from 3 to 5 decodes is b * (1/3 - 1/5);
  - the spread: the HepG2 run (results/hepg2_cellgemma_20261208_result.json), per-knockdown r of the
    3-decode minus the 2-decode average. Under independent decode noise the 5-minus-3 difference has the
    shape of the 3-minus-2 difference, scaled by (1/3 - 1/5) / (1/2 - 1/3) = 0.8.
Worlds: per-knockdown differences drawn by resampling the centred HepG2 differences (scaled by 0.8), plus
the world's true mean. Verdict per world: the percentile bootstrap 95 % interval (1,000 draws here, 10,000
in the real test) of the mean difference is above 0.

    python3 -I -B sim/cellgemma_g4_preflight.py --selftest
    python3 -I -B sim/cellgemma_g4_preflight.py --run OUT.json
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
DECODES = os.path.join(ROOT, "results", "cellgemma_decodes_preflight_20261207.json")
HEPG2 = os.path.join(ROOT, "results", "hepg2_cellgemma_20261208_result.json")
SEED = 20261213
WORLDS = 2000
BOOT = 1000
NS = (60, 75)
SCALE = (1 / 3 - 1 / 5) / (1 / 2 - 1 / 3)


def inputs():
    b = json.load(open(DECODES))["fit_b"]
    p = json.load(open(HEPG2))["per_perturbation_r"]
    d = np.asarray(p["model"], float) - np.asarray(p["model_2_decodes"], float)
    return float(b), d


def passes(x, rng, boot=BOOT):
    m = x[rng.integers(0, x.size, (boot, x.size))].mean(axis=1)
    return bool(np.quantile(m, 0.025) > 0)


def rate(mu, n, pool, rng, worlds=WORLDS):
    c = (pool - pool.mean()) * SCALE
    return float(np.mean([passes(rng.choice(c, n) + mu, rng) for _ in range(worlds)]))


def run(out):
    b, pool = inputs()
    delta = b * (1 / 3 - 1 / 5)
    rng = np.random.default_rng(SEED)
    res = {"effect_from_k562_fit": delta, "b_k562": b, "sd_hepg2_3minus2": float(pool.std(ddof=1)),
           "sd_assumed_5minus3": float(pool.std(ddof=1) * SCALE), "worlds": WORLDS, "boot": BOOT, "seed": SEED,
           "by_n": {}}
    for n in NS:
        res["by_n"][str(n)] = {"null": rate(0.0, n, pool, rng), "alt_full": rate(delta, n, pool, rng),
                               "alt_half": rate(delta / 2, n, pool, rng)}
    ok = [n for n in NS if res["by_n"][str(n)]["null"] <= 0.05 and res["by_n"][str(n)]["alt_full"] >= 0.80]
    res["registrable"] = bool(ok)
    res["n_chosen"] = min(ok) if ok else None
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(res, indent=1))
    return 0


def selftest():
    ok = []
    rng = np.random.default_rng(1)
    pool = rng.normal(0, 0.0025, 152)
    ck = lambda c: ok.append(bool(c))
    ck(abs(SCALE - 0.8) < 1e-12)
    ck(rate(0.0, 75, pool, np.random.default_rng(2), worlds=300) <= 0.06)
    ck(rate(0.002, 75, pool, np.random.default_rng(3), worlds=200) >= 0.95)
    ck(passes(np.full(20, 0.01) + rng.normal(0, 1e-4, 20), rng) and not passes(np.full(20, -0.01), rng))
    print(f"G4 PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        sys.exit(run(sys.argv[sys.argv.index("--run") + 1]))
    print(__doc__)
