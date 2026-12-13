#!/usr/bin/env python3
"""P0 preflight for the OrgaGemma v3.1 test against US SEER data at diagnosis. Simulation only.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

Read here: the frozen v3 rows (the model's own source), and the two sources ALREADY used (Hara 2025
through the result file of the registered v3 test, Riihimaki 2018 through the v2 result file), cut
down to the four sites of the new source. They give, from outside the new source, how far a
calibrated v3 row stays from a source row, and how much a source's site levels differ from the
model's. Of the new source (Hudock 2023, SEER): nothing but its layout and its list of primaries,
reported by a screening agent that relayed no site value.

Test simulated (sim/orgagemma_v31_sites.py): 13 primaries, four sites (liver, lung, bone, brain),
own organ dropped. PASS if two 95 % percentile-bootstrap intervals of a mean gain are above 0:
calibrated v3 row against the no-model profile, and against the same calibration applied to a row
common to all primaries.

    python3 -I -B sim/orgagemma_v31_preflight.py --selftest
    python3 -I -B sim/orgagemma_v31_preflight.py --run results/orgagemma_v31_preflight_20261208.json
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgagemma_v3_calibrated as vc  # noqa: E402
import orgagemma_v3_preflight as pf  # noqa: E402
import orgagemma_v31_sites as t  # noqa: E402

K13 = list(t.SEER_LABEL)
K10 = [p for p in K13 if p not in ("Skin_melanoma", "Corpus_uteri", "Ovary")]   # if three primaries cannot be tested
WORLDS, BOOT_SIM, SEED = 2000, 2000, 20261208
C_SOURCE = 500            # records per primary in a simulated source row (real registry rows are larger)
POWER_BAR, FALSE_BAR = 0.80, 0.05
FOUR = [pf.TESTED.index(s) for s in t.SITES]      # the four sites inside the five-site list of the used sources
KINDS = ("null_iid", "null_resampled", "null_common", "null_swapped", "null_flat_model",
         "alt", "alt_1.5", "alt_2.0", "alt_3broken")


def lower(g, rng, n_boot=BOOT_SIM):
    return float(np.quantile(g[rng.integers(0, len(g), size=(n_boot, len(g)))].mean(1), 0.025))


def passes(g1, g2, rng):
    return bool(lower(g1, rng) > 0 and lower(g2, rng) > 0)


def source(rows, prim, levels, sigma, rng, c=C_SOURCE):
    """Source rows: the given rows times the source's own site levels, disagreeing by sigma, then c records."""
    return {p: pf.distort(np.asarray(rows[p], float) * levels, sigma, rng, c) for p in prim}


def world(kind, model, prim, sigma, tau, rng, ref_gains=None):
    """Two gain vectors of one simulated world (the two conditions of the verdict)."""
    n = len(prim)
    if kind == "null_iid":                       # zero-mean gains as spread out as on a used source: tests the interval
        g = rng.normal(0.0, ref_gains.std(ddof=1), size=n)
        return g, g
    if kind == "null_resampled":                 # the used source's gains, centred, drawn with replacement
        g = rng.choice(ref_gains - ref_gains.mean(), size=n)
        return g, g
    levels = np.exp(tau * rng.normal(size=len(t.SITES)))
    pooled = t.flat_model(model, prim)
    used = model
    if kind == "null_common":                    # the source has one common row: nothing primary-specific to find
        src = source(pooled, prim, levels, sigma, rng)
    elif kind == "null_swapped":                 # source rows belong to other primaries
        d = pf.derangement(n, rng)
        src = source({p: model[prim[d[i]]] for i, p in enumerate(prim)}, prim, levels, sigma, rng)
    elif kind == "null_flat_model":              # the source is primary-specific, the model has one common row
        src = source(model, prim, levels, sigma, rng)
        used = pooled
    else:
        mult = {"alt": 1.0, "alt_1.5": 1.5, "alt_2.0": 2.0, "alt_3broken": 1.0}[kind]
        rows = dict(model)
        if kind == "alt_3broken":                # three primaries answer to another primary's row
            for i in rng.choice(n, size=3, replace=False):
                rows[prim[i]] = model[prim[rng.choice([x for x in range(n) if x != i])]]
        src = source(rows, prim, levels, sigma * mult, rng)
    g = t.gains(used, src, prim)
    return g["cal"], g["cal_vs_flat"]


def mean_dist(model, prim, sigma, tau, seed, draws=60):
    rng = np.random.default_rng(seed)
    return float(np.mean([t.gains(model, source(model, prim, np.exp(tau * rng.normal(size=len(t.SITES))), sigma, rng), prim)["dist"].mean()
                          for _ in range(draws)]))


def calibrate_sigma(model, prim, tau, target, seed=SEED):
    """Disagreement at which a simulated calibrated row is as far from its source row as on the used
    sources (mean total variation), by bisection with common random numbers."""
    lo, hi = 0.0, 3.0
    for _ in range(24):
        mid = 0.5 * (lo + hi)
        if mean_dist(model, prim, mid, tau, seed) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def used_sources():
    """The two used sources cut to the four sites: residual distance after calibration, spread of the
    site levels (sd of the log factors), and the calibrated gains (reference only, not a test)."""
    m5 = vc.model_vectors()
    model = {p: v[FOUR] for p, v in m5.items()}
    hara = vc.hara_vectors()
    if "Colon" in hara and "Rectum" in hara:
        hara["Colorectum"] = hara["Colon"] + hara["Rectum"]
    out = {}
    for name, src5 in (("hara_2025_autopsy", hara), ("riihimaki_2018_registry", vc.riihimaki_vectors())):
        prim = [p for p in K13 if p in src5 and p in model]
        src = {p: np.asarray(src5[p], float)[FOUR] for p in prim}
        g = t.gains(model, src, prim)
        logf = [np.log(g["fac"][p][s]) for p in prim for s in g["fac"][p]]
        per_site = {s: float(np.mean([np.log(g["fac"][p][s]) for p in prim if s in g["fac"][p]])) for s in t.SITES}
        v1, v2, verdict = t.verdict_of(g, prim)
        out[name] = {"primaries": prim, "mean_distance_calibrated_row_to_source": float(g["dist"].mean()),
                     "sd_of_mean_log_site_factors": float(np.std(list(per_site.values()), ddof=1)),
                     "mean_log_site_factors": per_site, "sd_of_all_log_factors": float(np.std(logf, ddof=1)),
                     "cal_gains": g["cal"].tolist(), "calibrated_gain": {k: v1[k] for k in ("mean", "ci95", "n_positive", "n")},
                     "gain_against_calibrated_common_row": {k: v2[k] for k in ("mean", "ci95", "n_positive", "n")},
                     "would_be_verdict_not_a_test": verdict}
    return out


def run(out_path, worlds=WORLDS):
    t0 = time.time()
    m4 = t.model_vectors()
    used = used_sources()
    target = max(u["mean_distance_calibrated_row_to_source"] for u in used.values())     # the less favourable of the two
    tau = max(u["sd_of_mean_log_site_factors"] for u in used.values())
    ref = np.array(used["hara_2025_autopsy"]["cal_gains"], float)
    out = {"label": "P0 preflight, simulation only; no value of the new source read",
           "used_sources_four_sites": used, "target_mean_distance": target, "tau_site_levels": tau,
           "worlds": worlds, "boot": BOOT_SIM, "seed": SEED, "c_source": C_SOURCE, "designs": {}}
    for name, prim in (("K13", K13), ("K10", K10)):
        model = {p: m4[p] for p in prim}
        sigma = calibrate_sigma(model, prim, tau, target)
        tab = {}
        for ki, kind in enumerate(KINDS):
            rng = np.random.default_rng(SEED + 1000 * ki + len(prim))
            G = [world(kind, model, prim, sigma, tau, rng, ref) for _ in range(worlds)]
            ps = np.mean([passes(g1, g2, rng) for g1, g2 in G])
            tab[kind] = {"pass_rate": float(ps), "mean_gain": float(np.mean([g1.mean() for g1, _ in G])),
                         "mean_gain_against_calibrated_common_row": float(np.mean([g2.mean() for _, g2 in G]))}
            print(name, kind, "pass %.3f mean gain %+.4f (%.0f s)" % (ps, tab[kind]["mean_gain"], time.time() - t0), flush=True)
        nulls = max(tab[k]["pass_rate"] for k in KINDS if k.startswith("null"))
        out["designs"][name] = {"primaries": prim, "sigma": sigma, "table": tab, "max_false_pass": float(nulls),
                                "power_alt": tab["alt"]["pass_rate"],
                                "meets_bars": bool(nulls <= FALSE_BAR and tab["alt"]["pass_rate"] >= POWER_BAR)}
    d = out["designs"]
    out["decision"] = ("REGISTRABLE" if d["K13"]["meets_bars"] else "NOT REGISTRABLE as a confirmatory test")
    out["minimum_primaries_for_a_verdict"] = 10 if d["K10"]["meets_bars"] else 13
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("decision:", out["decision"], "| minimum primaries for a verdict:", out["minimum_primaries_for_a_verdict"])
    return 0


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    rng = np.random.default_rng(0)
    prim = K13
    model = {p: rng.dirichlet(np.ones(4) * 2) * 1000 for p in prim}
    ck("designs: 13 primaries, and 10 when three cannot be tested; four sites taken from the five of the used sources",
       len(K13) == 13 and len(K10) == 10 and [pf.TESTED[i] for i in FOUR] == t.SITES)
    W = {k: [world(k, model, prim, 0.3, 0.5, rng, np.array([0.1, -0.05, 0.02, 0.2, -0.1])) for _ in range(60)] for k in KINDS}
    rate = {k: float(np.mean([passes(a, b, rng) for a, b in W[k]])) for k in KINDS}
    ck("a source that follows the model, with its own site levels, passes nearly always", rate["alt"] > 0.9, rate)
    ck("a source with one common row, and rows swapped between primaries, do not pass",
       rate["null_common"] <= 0.05 and rate["null_swapped"] <= 0.05, rate)
    ck("a model with one common row never passes: the second condition is exactly 0",
       rate["null_flat_model"] == 0.0 and all(np.abs(b).max() < 1e-12 for _, b in W["null_flat_model"]), rate)
    ck("zero-centred gains rarely pass", rate["null_iid"] <= 0.15 and rate["null_resampled"] <= 0.15, rate)
    ck("more disagreement lowers the mean gain",
       np.mean([a.mean() for a, _ in W["alt"]]) > np.mean([a.mean() for a, _ in W["alt_2.0"]]))
    d0, d1 = mean_dist(model, prim, 0.0, 0.5, 1, 20), mean_dist(model, prim, 0.6, 0.5, 1, 20)
    s = calibrate_sigma(model, prim, 0.5, 0.5 * (d0 + d1))
    ck("the disagreement is found back by bisection: distance grows with it, and the answer lies between the two ends",
       d0 < d1 and 0.0 < s < 0.6 and abs(mean_dist(model, prim, s, 0.5, SEED) - 0.5 * (d0 + d1)) < 0.01, (d0, d1, s))
    ck("the verdict needs both intervals above 0",
       passes(np.full(13, 0.1) + 0.01 * rng.normal(size=13), np.full(13, 0.1) + 0.01 * rng.normal(size=13), rng)
       and not passes(np.full(13, 0.1) + 0.01 * rng.normal(size=13), 0.05 * rng.normal(size=13) - 0.05, rng))
    if os.path.exists(vc.HARA) and os.path.exists(vc.RIIHIMAKI):
        u = used_sources()
        ck("the used sources are read on four sites with the primaries they share with the new design",
           all(8 <= len(x["primaries"]) <= 13 and 0 < x["mean_distance_calibrated_row_to_source"] < 0.5 for x in u.values()),
           {k: len(x["primaries"]) for k, x in u.items()})
    print(f"\nORGAGEMMA V31 PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        sys.exit(run(sys.argv[sys.argv.index("--run") + 1]))
    if "--time" in sys.argv:                      # cost of one world under the load of the moment, no result kept
        r = np.random.default_rng(1)
        m = {p: r.dirichlet(np.ones(4) * 2) * 1000 for p in K13}
        t0 = time.time()
        for _ in range(50):
            a, b = world("alt", m, K13, 0.3, 0.5, r)
            passes(a, b, r)
        print("seconds per world: %.4f" % ((time.time() - t0) / 50))
        sys.exit(0)
    print(__doc__)
