#!/usr/bin/env python3
"""P0 preflight for the CellGemma replication run (3 decodes on cell 0 vs the mean shift).

Written 2026-12-07 by a language model (Claude). Not human-checked.
Reads only the signature bank of the confirmatory run (its 40 knockdowns with 3 cell-0 decodes):
per-knockdown gain = r(mean of 3 cell-0 decodes) - r(cell-0 mean shift). No new outcome data.
Power: resample those gains (alternative) or the same gains centred at 0 (null) to n knockdowns,
apply the owner's rule (95 % paired bootstrap CI lower bound > 0), count passes.

    python3 -I -B sim/cellgemma_replicate_preflight.py --selftest
    python3 -I -B sim/cellgemma_replicate_preflight.py BANK.npz OUT.json
"""
from __future__ import annotations

import json
import sys

import numpy as np

SIZES = (48, 56, 64, 72)
WORLDS, BOOT = 2000, 2000


def pearson(a, b):
    a, b = a - a.mean(), b - b.mean()
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


def gains(bank):
    out = []
    ms0 = bank["mean_shift_per_cell"][0].astype(float)
    for i, g in enumerate(bank["symbols"]):
        m = (bank["row_symbol"] == g) & (bank["row_cell"] == 0)
        if m.sum() < 3:
            continue
        p = bank["pred_delta"][m][:3].astype(float).mean(0)
        o = bank["observed_delta"][i].astype(float)
        out.append(pearson(p, o) - pearson(ms0, o))
    return np.array(out)


def passes(x, rng):
    idx = rng.integers(0, len(x), (BOOT, len(x)))
    return np.percentile(x[idx].mean(1), 2.5) > 0


def simulate(g, n, shift, seed):
    rng = np.random.default_rng(seed)
    base = g - g.mean() + shift
    return float(np.mean([passes(base[rng.integers(0, len(g), n)], rng) for _ in range(WORLDS)]))


def selftest():
    ok = []
    rng = np.random.default_rng(0)
    g = rng.normal(0.01, 0.02, 40)
    ok.append(simulate(g, 64, 0.0, 1) < 0.06)
    ok.append(simulate(g, 64, 0.02, 2) > 0.95)
    print(f"REPLICATE PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    with np.load(sys.argv[1]) as z:
        bank = {k: z[k] for k in z.files}
    g = gains(bank)
    res = {"n_source_knockdowns": len(g), "observed_gain_mean": float(g.mean()), "gain_sd": float(g.std(ddof=1)),
           "worlds": WORLDS, "boot": BOOT, "rows": []}
    for n in SIZES:
        res["rows"].append({"n": n, "false_pass": simulate(g, n, 0.0, 10 + n),
                            "power_at_observed": simulate(g, n, g.mean(), 20 + n),
                            "power_at_half": simulate(g, n, g.mean() / 2, 30 + n)})
        print(res["rows"][-1], flush=True)
    res["gain_mean"], res["sd"] = float(g.mean()), float(g.std(ddof=1))
    json.dump(res, open(sys.argv[2], "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}))
