#!/usr/bin/env python3
"""Blend gain of CellGemma with the leave-one-out observed mean, from the stored signature bank (CPU only).

Written 2026-12-07 by a language model (Claude). Not human-checked.
MODEL PREDICTION vs Replogle 2022 K562 essential bulk; probably in training. Reads the confirmatory bank
(results/cellgemma_signature_bank_v1_manifest.json). These knockdowns are USED by this planning step and must not
be reused in the registered test. The observed deltas were already analysed (confirmatory run); this only
measures how far the blend moves Pearson r, to fix the scenario gain g of sim/cellgemma_blend_preflight.py.

For each knockdown with >= 3 cell-0 decodes: model = mean of its first 3 cell-0 predicted deltas,
loo = mean of the observed deltas of all OTHER knockdowns in the bank, blend_w = w*model + (1-w)*loo.
Reports mean Pearson r per arm, mean r(blend_w) - r(loo) with its SD and share positive, for w in 0..1.

    python3 -I -B sim/cellgemma_blend_gain.py --selftest
    python3 -I -B sim/cellgemma_blend_gain.py BANK.npz OUT.json
"""
import json
import sys

import numpy as np

WS = (0.0, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0)


def pearson(a, b):
    a, b = a - a.mean(), b - b.mean()
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


def analyse(bank) -> dict:
    obs = bank["observed_delta"].astype(float)
    total = obs.sum(0)
    n = len(obs)
    rows = []
    for i, g in enumerate(bank["symbols"]):
        m = (bank["row_symbol"] == g) & (bank["row_cell"] == 0)
        if m.sum() < 3:
            continue
        model = bank["pred_delta"][m][:3].astype(float).mean(0)
        loo = (total - obs[i]) / (n - 1)
        rows.append([pearson(w * model + (1 - w) * loo, obs[i]) for w in WS])
    r = np.array(rows)
    out = {"n_knockdowns": len(r), "n_bank": n, "weights": list(WS), "mean_r": r.mean(0).tolist(), "by_w": {}}
    for j, w in enumerate(WS):
        d = r[:, j] - r[:, 0]
        out["by_w"][str(w)] = {"gain_over_loo": float(d.mean()), "sd": float(d.std(ddof=1)) if len(d) > 1 else 0.0,
                               "share_positive": float((d > 0).mean())}
    return out


def selftest():
    rng = np.random.default_rng(0)
    gn = 300
    truth = rng.normal(size=(6, gn))
    bank = {"symbols": np.array([f"G{i}" for i in range(6)]),
            "row_symbol": np.repeat([f"G{i}" for i in range(6)], 3), "row_cell": np.zeros(18, int),
            "observed_delta": truth, "pred_delta": np.repeat(truth, 3, 0) + rng.normal(size=(18, gn)) * 0.1}
    o = analyse(bank)
    assert o["n_knockdowns"] == 6 and o["by_w"]["1.0"]["gain_over_loo"] > 0.5  # a good model beats the mean
    assert abs(o["by_w"]["0.0"]["gain_over_loo"]) < 1e-12
    print("selftest OK")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
        sys.exit(0)
    b = np.load(sys.argv[1], allow_pickle=False)
    res = analyse({k: b[k] for k in ("symbols", "row_symbol", "row_cell", "observed_delta", "pred_delta")})
    json.dump(res, open(sys.argv[2], "w"), indent=2)
    print("n =", res["n_knockdowns"], "of", res["n_bank"], "| mean r by w:", dict(zip(res["weights"], np.round(res["mean_r"], 4))))
    for w, v in res["by_w"].items():
        print(f"w={w}: gain over LOO {v['gain_over_loo']:+.4f} SD {v['sd']:.4f} share+ {v['share_positive']:.2f}")
