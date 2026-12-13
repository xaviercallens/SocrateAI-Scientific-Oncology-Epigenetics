#!/usr/bin/env python3
"""P0 preflight: does a blend of CellGemma and the leave-one-out observed mean beat the leave-one-out mean?

Written 2026-12-07 by a language model (Claude). Not human-checked.

Question (the owner asked to use the CellGemma result as a prior): on fresh K562 essential knockdowns, is
Pearson(blend, observed delta) > Pearson(leave-one-out mean, observed delta), where blend = w * CellGemma
(3 decodes, cell 0) + (1 - w) * leave-one-out mean, w fixed in advance?

Reads ONLY per-knockdown Pearson r of the committed replication result (64 knockdowns, model / mean shift /
leave-one-out). No new outcome data. The blend itself cannot be computed from these r: the delta vectors live on
the GPU machine. So the blend gain g is a SCENARIO, not an estimate; the script reports the sample size each g needs.
Spread: blend - LOO is about w * (model - LOO) in vector terms, so SD(r_blend - r_LOO) ~ w * SD(r_model - r_LOO),
checked at w = 0.5 and at the conservative w = 1 (SD 0.0285 from the data).

    python3 -I -B sim/cellgemma_blend_preflight.py --selftest
    python3 -I -B sim/cellgemma_blend_preflight.py RESULT.json OUT.json [POOL_FRESH]
"""
from __future__ import annotations

import json
import sys

import numpy as np
from scipy import stats

ALPHA = 0.025            # one-sided, equals the 95 % CI lower-bound rule
GAINS = (0.001, 0.002, 0.003, 0.005, 0.0089)
WEIGHTS = (0.5, 1.0)
NS = (64, 128, 192, 256, 400, 800, 1600)
WORLDS = 4000


def mde(n: int, sd: float, power: float = 0.80) -> float:
    """Minimum detectable paired mean difference, one-sided alpha 0.025, noncentral t (bracketed, LL-15)."""
    df = n - 1
    tcrit = stats.t.ppf(1 - ALPHA, df)
    lo, hi = 0.5, 5.5
    for _ in range(60):
        mid = (lo + hi) / 2
        if stats.nct.sf(tcrit, df, mid) < power:
            lo = mid
        else:
            hi = mid
    return hi * sd / np.sqrt(n)


def sim_power(n: int, g: float, sd: float, rng) -> float:
    """Paired t pass rate with bootstrap-free t rule on normal differences (g = 0 gives the false-pass rate)."""
    x = rng.normal(g, sd, (WORLDS, n))
    t = x.mean(1) / (x.std(1, ddof=1) / np.sqrt(n))
    return float((t > stats.t.ppf(1 - ALPHA, n - 1)).mean())


def run(result: dict, pool: int) -> dict:
    p = result["per_perturbation_r"]
    m, l = np.array(p["model"]), np.array(p["observed_mean_leave_one_out"])
    d = m - l
    base_sd = float(d.std(ddof=1))
    rng = np.random.default_rng(20261207)
    out = {"n_observed": len(d), "model_minus_loo_mean": float(d.mean()), "model_minus_loo_sd": base_sd,
           "false_pass_at_g0": sim_power(64, 0.0, base_sd, rng), "pool_fresh_assumed": pool, "grid": []}
    for w in WEIGHTS:
        sd = w * base_sd
        out["grid"].append({"w": w, "sd": sd,
                            "mde80": {str(n): float(mde(n, sd)) for n in NS},
                            "power": {f"g={g}": {str(n): sim_power(n, g, sd, rng) for n in NS} for g in GAINS},
                            "n_for_80pct": {f"g={g}": int(np.ceil(((stats.norm.ppf(1 - ALPHA) + 0.8416) * sd / g) ** 2))
                                            for g in GAINS}})
    return out


def selftest() -> None:
    rng = np.random.default_rng(1)
    assert abs(mde(64, 0.02) * np.sqrt(64) / 0.02 - 2.80) < 0.15      # about 2.8 SE for 80 % power
    assert 0.015 < sim_power(64, 0.0, 0.02, rng) < 0.035            # false pass near 0.025
    assert sim_power(64, 0.05, 0.02, rng) > 0.99
    assert mde(256, 0.02) < mde(64, 0.02)
    print("selftest OK")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
        sys.exit(0)
    res = run(json.load(open(sys.argv[1])), int(sys.argv[3]) if len(sys.argv) > 3 else 1600)
    json.dump(res, open(sys.argv[2], "w"), indent=2)
    print(f"model - LOO: {res['model_minus_loo_mean']:+.4f}, SD {res['model_minus_loo_sd']:.4f}, false pass {res['false_pass_at_g0']:.3f}")
    for g in res["grid"]:
        print(f"w={g['w']}: SD {g['sd']:.4f}; MDE80 at n=64/256/800/1600 = " +
              "/".join(f"{g['mde80'][str(n)]:.4f}" for n in (64, 256, 800, 1600)))
        for k, v in g["n_for_80pct"].items():
            print(f"   {k}: n for 80 % power = {v}")
