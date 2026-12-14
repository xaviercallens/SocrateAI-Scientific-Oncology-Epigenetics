#!/usr/bin/env python3
"""P0 preflight for the BioLM held-out evaluation: B1 against its start checkpoint, paired over held-out functions.

Written 2026-12-14 by a language model (Claude). Not human-checked.

Reads no held-out result: none exists yet. Effect size from outside the held-out data: the HiveMind registered
scorings on the 8 historical bio tests (5 seeds each), turn-1 pass rate start 0.825 and B1 0.700, so a difference of
-0.125 (`rescore_bio.json`, `b1_rescore_bio.json`).

World: n functions. Each function has a true turn-1 pass probability for the start model, drawn from a Beta(a, b)
with mean 0.6 and a U-shape (code tasks are mostly all-or-nothing; a = b·0.6/0.4, a + b = 1.2). B1's probability is
the start's shifted on the logit scale so that the mean difference equals the effect. Each model is sampled k = 8
times per function (turn-1 pass@1 estimate = passes / 8). Statistic: mean over functions of (B1 rate - start rate).
Percentile bootstrap over functions (1,000 draws here, 10,000 in the real test).
Readings: "B1 worse" if the 95 % interval is below 0, "B1 better" if above 0, otherwise "no difference shown".

    python3 -I -B sim/biolm_heldout_preflight.py --selftest
    python3 -I -B sim/biolm_heldout_preflight.py --run OUT.json
    python3 -I -B sim/biolm_heldout_preflight.py --run-perm OUT.json     # second design

Second design (added 2026-12-14 after the first was not registrable, rule in AMENDMENTS before its run): the same
statistic, judged by a sign-flip permutation test on the per-function differences (Monte Carlo, PERM flips, p =
(1 + #|flipped mean| >= |observed mean|) / (PERM + 1)); "B1 worse" or "B1 better" by the sign of the mean if
p <= 0.05, otherwise "no difference shown". Its level is exact by construction.
"""
from __future__ import annotations

import json
import sys

import numpy as np

SEED = 20261214
WORLDS = 2000
BOOT = 1000
K = 8
NS = (30, 45)
EFFECT = 0.700 - 0.825
MEAN_P, CONC = 0.6, 1.2


def logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def expit(x):
    return 1 / (1 + np.exp(-x))


def shift_for(effect, ps):
    """Logit shift s so that mean(expit(logit(ps) + s)) - mean(ps) == effect (bisection)."""
    lo, hi = -10.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        d = expit(logit(ps) + mid).mean() - ps.mean()
        lo, hi = (mid, hi) if d < effect else (lo, mid)
    return (lo + hi) / 2


def world(n, effect, rng):
    a = CONC * MEAN_P
    ps = rng.beta(a, CONC - a, n)
    s = shift_for(effect, rng.beta(a, CONC - a, 20000)) if effect else 0.0
    pb = expit(logit(ps) + s) if effect else ps
    return rng.binomial(K, pb) / K - rng.binomial(K, ps) / K


def reading(d, rng, boot=BOOT):
    m = d[rng.integers(0, d.size, (boot, d.size))].mean(axis=1)
    lo, hi = np.quantile(m, [0.025, 0.975])
    return "B1 worse" if hi < 0 else ("B1 better" if lo > 0 else "no difference shown")


PERM = 500
PERM_TEST = 10000


def reading_perm(d, rng, perm=PERM):
    obs = d.mean()
    flips = rng.choice((-1.0, 1.0), (perm, d.size))
    p = (1 + int((np.abs((flips * d).mean(axis=1)) >= abs(obs) - 1e-12).sum())) / (perm + 1)
    if p > 0.05:
        return "no difference shown"
    return "B1 worse" if obs < 0 else "B1 better"


def rates(n, effect, rng, worlds=WORLDS, rd=None):
    rd = rd or reading
    r = [rd(world(n, effect, rng), rng) for _ in range(worlds)]
    return {k: r.count(k) / len(r) for k in ("B1 worse", "B1 better", "no difference shown")}


def run(out, perm=False):
    rng = np.random.default_rng(SEED + (1 if perm else 0))
    rd = reading_perm if perm else reading
    res = {"effect": EFFECT, "k_samples": K, "worlds": WORLDS, "boot": BOOT, "seed": SEED,
           "beta_mean": MEAN_P, "beta_concentration": CONC, "by_n": {}}
    for n in NS:
        res["by_n"][str(n)] = {"null": rates(n, 0.0, rng, rd=rd), "full": rates(n, EFFECT, rng, rd=rd),
                               "half": rates(n, EFFECT / 2, rng, rd=rd)}
    res["design"] = "sign-flip permutation, %d flips per world" % PERM if perm else "percentile bootstrap"
    ok = [n for n in NS if res["by_n"][str(n)]["null"]["B1 worse"] + res["by_n"][str(n)]["null"]["B1 better"] <= 0.05
          and res["by_n"][str(n)]["full"]["B1 worse"] >= 0.80]
    res["registrable"] = bool(ok)
    res["n_needed"] = min(ok) if ok else None
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(res, indent=1))
    return 0


def selftest():
    ok = []
    rng = np.random.default_rng(1)
    ps = rng.beta(0.72, 0.48, 5000)
    s = shift_for(-0.1, ps)
    ok.append(abs(expit(logit(ps) + s).mean() - ps.mean() + 0.1) < 1e-3)
    r0 = rates(45, 0.0, np.random.default_rng(2), worlds=300)
    ok.append(r0["B1 worse"] + r0["B1 better"] <= 0.09)
    r1 = rates(45, -0.3, np.random.default_rng(3), worlds=200)
    ok.append(r1["B1 worse"] >= 0.9)
    ok.append(reading(np.full(30, -0.2) + rng.normal(0, 0.01, 30), rng) == "B1 worse")
    rp = rates(45, 0.0, np.random.default_rng(4), worlds=300, rd=reading_perm)
    ok.append(rp["B1 worse"] + rp["B1 better"] <= 0.08)
    ok.append(reading_perm(np.full(30, -0.2) + rng.normal(0, 0.01, 30), rng) == "B1 worse"
              and reading_perm(np.zeros(30), rng) == "no difference shown")
    print(f"BIOLM HELDOUT PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        sys.exit(run(sys.argv[sys.argv.index("--run") + 1]))
    if "--run-perm" in sys.argv:
        sys.exit(run(sys.argv[sys.argv.index("--run-perm") + 1], perm=True))
    print(__doc__)
