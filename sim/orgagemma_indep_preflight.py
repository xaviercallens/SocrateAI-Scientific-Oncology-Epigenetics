#!/usr/bin/env python3
"""P0 preflight for an OrgaGemma metastatic-site test against an INDEPENDENT source.

Written 2026-12-06 by a language model (Claude). Not human-checked.

What is read (repo JSON only, no network, NO independent-source data):
  - OrgaGemma's per-primary tropism rows: results/ext_d27_orgagemma_multi_organ_atlas.json
  - MSK-MET per-primary 6-sink profiles already in the repo (CT-07 of
    results/ext_d30_10organ_adversarial_countertests.json). These are the data OrgaGemma's
    weights were taken from; they serve here as the effect size from outside the new source
    (simulated "true" profiles) and as the rival "MSK-MET row, no OrgaGemma layer".

Test simulated (per primary p in the 5 solid primaries):
  d_p = spearman(OrgaGemma row p, source row p) - spearman(LOO_p, source row p)
  LOO_p = mean of the source's rows over its OTHER primaries (strongest no-model baseline).
  PASS if the 95 % bootstrap CI of mean(d_p) over primaries (10,000 draws, seed 0) is above 0.

Worlds:
  null : every primary in the source shares one profile (MSK-MET pooled), plus sampling
         noise; any primary-specific prediction is wrong by construction.
  alt  : each primary's true profile is its MSK-MET row (primaries differ as in MSK-MET).
  The source row is Dirichlet(c * truth) with c in a grid (c = concentration; a source
  counting ~c patients per primary). Source with K = 5 primaries (ours only) or K = 10
  (MSK-MET's ten).

    python3 -I -B sim/orgagemma_indep_preflight.py --selftest
    python3 -I -B sim/orgagemma_indep_preflight.py --run OUT.json [v1|v2]
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
S = ["Liver_Met", "Lymph_Node_Met", "Lung_Met", "Bone_Met", "Peritoneum_Met", "Brain_Met"]
OURS = ["Pancreas", "Colon", "Lung", "Liver", "Esophagus"]
WORLDS, BOOT, SEED = 2000, 2000, 20261206
GRID_C = (10, 30, 100, 300, 1000)


def ranks(x):
    x = np.asarray(x, float)
    return np.array([(x < v).sum() + ((x == v).sum() + 1) / 2 for v in x])


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    if ra.std() == 0 or rb.std() == 0:
        return 0.0
    return float(np.corrcoef(ra, rb)[0, 1])


def boot_lower(d, rng, n=BOOT):
    d = np.asarray(d, float)
    idx = rng.integers(0, len(d), size=(n, len(d)))
    return float(np.quantile(d[idx].mean(1), 0.025))


def load_rows():
    d27 = json.load(open(os.path.join(RES, "ext_d27_orgagemma_multi_organ_atlas.json")))
    og = {p: np.zeros(len(S)) for p in OURS}
    for e in d27["macro_body_metastatic_graph"]["directed_edges"]:
        if e["source_organ"] in og:
            og[e["source_organ"]][S.index(e["target_site"])] = e["tropism_weight"]
    ct = json.load(open(os.path.join(RES, "ext_d30_10organ_adversarial_countertests.json")))
    ct = ct["adversarial_countertests_CT01_to_CT10"]["CT-07"]
    msk = {r["organ"]: np.array([r["p_6sinks_conditional"][s] for s in S])
           for r in ct["upgraded_d30_10organ_empirical_gbody"]}
    pooled = np.array([ct["live_msk_met_6sink_counts_all_10143"][s] for s in S], float)
    return og, msk, pooled / pooled.sum()


SELF = {"Liver": "Liver_Met", "Lung": "Lung_Met"}
MASK = None  # None: all 6 sinks. "registered": no lymph node, own-organ sink dropped.
METRIC = "spearman"  # or "tv": total variation distance on profiles renormalised over kept sinks


def tv(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a / max(a.sum(), 1e-12), b / max(b.sum(), 1e-12)
    return 0.5 * float(np.abs(a - b).sum())


def score(model, truth):
    """Higher is better for both metrics."""
    return spearman(model, truth) if METRIC == "spearman" else -tv(model, truth)


def keep(p):
    if MASK != "registered":
        return list(range(len(S)))
    return [i for i, s in enumerate(S) if s != "Lymph_Node_Met" and s != SELF.get(p)]


def decide(og, src, rng):
    """src: dict primary -> observed profile (includes OURS, maybe more)."""
    d = []
    for p in OURS:
        k = keep(p)
        others = [src[q] for q in src if q != p]
        loo = np.mean(others, axis=0)
        d.append(score(og[p][k], src[p][k]) - score(loo[k], src[p][k]))
    return boot_lower(d, rng) > 0, float(np.mean(d))


def simulate(og, msk, pooled, world, c, K, rng):
    names = OURS if K == 5 else list(msk)
    src = {}
    for p in names:
        truth = pooled if world == "null" else msk[p]
        src[p] = rng.dirichlet(c * truth + 1e-3)
    return decide(og, src, rng)


def run(out, arm="v1"):
    global MASK, METRIC
    if arm.endswith("-tv"):
        METRIC, arm = "tv", arm[: -len("-tv")]
    if arm.endswith("-registered"):
        MASK, arm = "registered", arm[: -len("-registered")]
    og, msk, pooled = load_rows()
    if arm == "v2":
        # Candidate OrgaGemma v2 metastatic layer: the full 6-sink MSK-MET row of each
        # primary (no hand-set proxy, no dropped sink). Frozen before any new source is read.
        og = {p: msk[p].copy() for p in OURS}
    rng = np.random.default_rng(SEED)
    res = {"label": "P0 PREFLIGHT; simulated worlds only; no independent-source data read",
           "arm": arm, "mask": MASK, "metric": METRIC,
           "worlds_per_cell": WORLDS, "boot_draws_in_preflight": BOOT, "seed": SEED,
           "rows_orgagemma": {p: og[p].round(4).tolist() for p in OURS},
           "cells": []}
    for K in (5, 10):
        for c in GRID_C:
            for world in ("null", "alt"):
                r = [simulate(og, msk, pooled, world, c, K, rng) for _ in range(WORLDS)]
                rate = float(np.mean([x[0] for x in r]))
                res["cells"].append({"K_source_primaries": K, "c": c, "world": world,
                                     "pass_rate": rate,
                                     "mean_d": float(np.mean([x[1] for x in r]))})
                print(f"K={K:2d} c={c:5d} {world:4s} pass={rate:.3f} mean_d={res['cells'][-1]['mean_d']:+.3f}",
                      flush=True)
    # The noise-free alt world: the source equals MSK-MET exactly.
    res["noise_free_alt_K10_pass"], res["noise_free_alt_K10_mean_d"] = decide(og, msk, rng)
    json.dump(res, open(out, "w"), indent=1)
    return res


def selftest():
    ok = []

    def ck(name, cond):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}")

    ck("spearman monotone = 1", abs(spearman([1, 2, 3, 4], [2, 5, 9, 10]) - 1) < 1e-12)
    ck("spearman reversed = -1", abs(spearman([1, 2, 3, 4], [4, 3, 2, 1]) + 1) < 1e-12)
    ck("spearman of a constant is 0, not nan", spearman([1, 1, 1], [1, 2, 3]) == 0.0)
    rng = np.random.default_rng(0)
    ck("bootstrap lower bound of all-positive d is > 0", boot_lower([.2, .3, .25, .4, .1], rng) > 0)
    ck("bootstrap lower bound with a negative unit can be < 0",
       boot_lower([.2, .3, -.9, .4, .1], rng) < 0)
    og, msk, pooled = load_rows()
    ck("OrgaGemma rows loaded for 5 primaries, 6 sinks", all(og[p].shape == (6,) for p in OURS)
       and abs(og["Pancreas"][0] - 0.6805) < 1e-9)
    ck("MSK-MET rows for our 5 primaries present", all(p in msk for p in OURS))
    same = {p: og[p] + 1e-9 for p in OURS}
    same.update({q: msk[q] for q in msk if q not in OURS})
    passed, md = decide(og, same, np.random.default_rng(1))
    ck("a source identical to OrgaGemma's rows gives positive mean d", md > 0)
    ck("total variation of identical profiles is 0, of disjoint ones is 1",
       tv([1, 1, 0], [2, 2, 0]) == 0 and abs(tv([1, 0], [0, 1]) - 1) < 1e-12)
    print(f"\nORGAGEMMA PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    if sys.argv[1:2] == ["--run"]:
        run(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "v1")
        sys.exit(0)
    print(__doc__)
