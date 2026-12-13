#!/usr/bin/env python3
"""P0 preflight: can averaging more decodes make CellGemma catch the leave-one-out observed mean?

Written 2026-12-07 by a language model (Claude). Not human-checked.
Reads only the replication result already reported (results/t4_replicate_k562_cell0_20261207_result.json):
the mean gain over the mean shift with 1, 2 and 3 decodes, and the leave-one-out observed mean's
gain over the mean shift. Fits gain(k) = a - b / k (independent decode noise averages as 1/k) and
extrapolates to k = 5 and k -> infinity.

    python3 -I -B sim/cellgemma_decodes_preflight.py --selftest
    python3 -I -B sim/cellgemma_decodes_preflight.py RESULT.json OUT.json
"""
from __future__ import annotations

import json
import sys

import numpy as np


def fit(ks, gains):
    X = np.c_[np.ones(len(ks)), -1.0 / np.asarray(ks, float)]
    (a, b), *_ = np.linalg.lstsq(X, np.asarray(gains, float), rcond=None)
    return float(a), float(b)


def selftest():
    a, b = fit([1, 2, 3], [0.01 - 0.02, 0.01 - 0.01, 0.01 - 0.02 / 3])
    ok = abs(a - 0.01) < 1e-12 and abs(b - 0.02) < 1e-12
    print(f"DECODES PREFLIGHT SELF-TEST: {int(ok)}/1 pass")
    return 0 if ok else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    d = json.load(open(sys.argv[1]))
    g = d["gain_by_number_of_decodes"]
    ks, gains = [1, 2, 3], [g[str(k)]["mean"] for k in (1, 2, 3)]
    a, b = fit(ks, gains)
    loo = d["mean_r"]["observed_mean_leave_one_out"] - d["mean_r"]["mean_shift"]
    out = {"gains_observed": dict(zip(map(str, ks), gains)), "fit_a": a, "fit_b": b,
           "pred_gain_k5": a - b / 5, "pred_gain_infinite": a,
           "loo_gain_over_mean_shift": loo,
           "pred_model5_minus_loo": a - b / 5 - loo, "pred_model_inf_minus_loo": a - loo}
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    print(json.dumps(out, indent=1))
