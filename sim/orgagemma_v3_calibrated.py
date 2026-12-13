#!/usr/bin/env python3
"""OrgaGemma v3 with one calibration step per source. EXPLORATORY, on two sources already used.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

Why: the registered v3 test against Hara 2025 failed (gain +0.003). Its profiles suggest that a source
has its own site levels (autopsy: more lung, less brain and bone than clinical records), which a
no-model profile taken from the source knows and the model cannot. Idea for a next version: the model
brings only what is specific to a primary; the levels of each site are learnt on the OTHER primaries
of the source (leave one primary out), as the no-model profile is.

    factor of site s for primary p = geometric mean over the other primaries q of
                                     source share(q, s) / model share(q, s)
    calibrated row of p            = v3 row of p times these factors, renormalised

This file reads only sources already used (Hara 2025 through the result file of the registered test;
Riihimaki 2018 through the v2 result file). Nothing here is a test. A calibrated version would need
its own fresh source.

    python3 -I -B sim/orgagemma_v3_calibrated.py --selftest
    python3 -I -B sim/orgagemma_v3_calibrated.py --explore results/orgagemma_v3_calibrated_explore_20261208.json
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgagemma_v3 as v3  # noqa: E402
import orgagemma_v3_preflight as pf  # noqa: E402
import orgagemma_v3_sites as vs  # noqa: E402

RES = os.path.join(HERE, "..", "results")
HARA = os.path.join(RES, "orgagemma_v3_sites_20261208.json")
RIIHIMAKI = os.path.join(RES, "orgagemma_indep_sites_20261206.json")
RII_SITE = {"Liver_Met": "Liver", "Lung_Met": "Lung", "Bone_Met": "Bone", "Peritoneum_Met": "Peritoneum",
            "Brain_Met": "Nervous system"}
RII_PRIMARY = {"Oesophagus": "Esophagus", "Stomach": "Stomach", "Colorectum": "Colorectum", "Liver": "Liver",
               "Pancreas": "Pancreas", "Lung": "Lung", "Prostate": "Prostate", "Kidney": "Kidney", "Bladder": "Bladder",
               "Skin_melanoma": "Melanoma", "Breast": "Breast", "Ovary": "Ovary"}
EPS = 1e-3      # added to shares before a ratio, so that an empty cell cannot give an infinite factor


def keep(p):
    own = v3.OWN.get(p)
    return [i for i, s in enumerate(pf.TESTED) if s != own]


def shares(vec, k):
    v = np.zeros(len(pf.TESTED))
    v[k] = pf.norm(np.asarray(vec, float)[k])
    return v


def calibrated_gains(model, source, prim):
    """model, source: {primary: vector over pf.TESTED}. Returns plain gains, calibrated gains, factors.
    The factor of a site for primary p uses only the other primaries for which that site is kept."""
    plain, cal, fac = [], [], {}
    for p in prim:
        k = keep(p)
        others = [q for q in prim if q != p]
        loo = np.mean([pf.norm(np.asarray(source[q], float)[k]) for q in others], axis=0)
        f = np.ones(len(pf.TESTED))
        for i in k:
            r = [np.log((shares(source[q], keep(q))[i] + EPS) / (shares(model[q], keep(q))[i] + EPS))
                 for q in others if i in keep(q)]
            f[i] = float(np.exp(np.mean(r)))
        pred = (np.asarray(model[p], float) * f)[k]
        s = np.asarray(source[p], float)[k]
        plain.append(pf.tv(loo, s) - pf.tv(np.asarray(model[p], float)[k], s))
        cal.append(pf.tv(loo, s) - pf.tv(pred, s))
        fac[p] = {pf.TESTED[i]: round(float(f[i]), 3) for i in k}
    return np.array(plain), np.array(cal), fac


def model_vectors():
    """v3 patient counts over the tested sites, plus a pooled colorectum row for the Swedish registry."""
    counts = vs.load_counts()
    m = {p: np.array([c[s] for s in pf.TESTED]) for p, c in counts.items()}
    m["Colorectum"] = m["Colon"] + m["Rectum"]
    return m


def hara_vectors():
    res = json.load(open(HARA))
    ec = res["extracted_counts"]
    return {p: np.array([sum(ec[c][vs.SOURCE_COL[s]] for c in vs.SOURCE_ROWS[p]) for s in pf.TESTED], float)
            for p in res["tested_primaries"]}


def riihimaki_vectors():
    ec = json.load(open(RIIHIMAKI))["extracted_counts_men_plus_women"]
    return {p: np.array([ec[name].get(RII_SITE[s], 0) for s in pf.TESTED], float) for p, name in RII_PRIMARY.items()
            if name in ec}


def explore(out_path):
    model = model_vectors()
    out = {"label": "EXPLORATORY on two sources already used; not a test; a calibrated version needs a fresh source"}
    for name, src in (("hara_2025_autopsy", hara_vectors()), ("riihimaki_2018_registry", riihimaki_vectors())):
        prim = [p for p in src if p in model]
        g0, g1, fac = calibrated_gains(model, src, prim)
        out[name] = {"primaries": prim, "v3_plain": vs.summary(g0, prim), "v3_calibrated": vs.summary(g1, prim),
                     "calibrated_minus_plain": vs.summary(g1 - g0, prim),
                     "mean_factor_per_site": {s: round(float(np.exp(np.mean([np.log(fac[p][s]) for p in prim if s in fac[p]]))), 3)
                                              for s in pf.TESTED}}
        for key in ("v3_plain", "v3_calibrated", "calibrated_minus_plain"):
            d = out[name][key]
            print("%-24s %-24s mean %+.4f CI [%+.4f, %+.4f] positive %d/%d" % (name, key, d["mean"], d["ci95"][0], d["ci95"][1],
                                                                               d["n_positive"], d["n"]))
        print("   site factors", out[name]["mean_factor_per_site"])
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
    return 0


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    rng = np.random.default_rng(0)
    prim = ["Oesophagus", "Colon", "Pancreas", "Breast", "Ovary", "Liver", "Lung"]
    model = {p: rng.dirichlet(np.ones(5) * 3) * 1000 for p in prim}
    lev = np.array([1.0, 2.5, 0.6, 1.2, 0.3])                    # the source's own site levels
    src = {p: model[p] * lev for p in prim}
    g0, g1, fac = calibrated_gains(model, src, prim)
    ck("own organ: liver and lung primaries keep four sites, the others five",
       keep("Liver") == [1, 2, 3, 4] and keep("Lung") == [0, 2, 3, 4] and keep("Colon") == [0, 1, 2, 3, 4])
    ck("a source that is the model with its own site levels: calibration beats the plain row for every primary",
       (g1 > g0).all() and g1.mean() > g0.mean() + 0.02, (g0.round(3), g1.round(3)))
    same = {p: model[p].copy() for p in prim}
    h0, h1, f2 = calibrated_gains(model, same, prim)
    ck("a source equal to the model: factors are 1 and calibration changes nothing",
       np.allclose(h0, h1, atol=1e-9) and all(abs(x - 1) < 1e-9 for d in f2.values() for x in d.values()))
    ck("the factor of a primary never uses that primary's own source row",
       np.allclose(calibrated_gains(model, {**src, "Ovary": src["Ovary"] * np.array([9, 1, 1, 1, 1])}, prim)[2]["Ovary"]["Liver_Met"],
                   fac["Ovary"]["Liver_Met"]))
    common = {p: np.mean([pf.norm(model[q]) for q in prim], axis=0) * lev for p in prim}
    c0, c1, _ = calibrated_gains(model, common, prim)
    ck("a source with one common row: no positive mean gain, calibrated or not", c0.mean() < 0 and c1.mean() < 0.01, (c0.mean(), c1.mean()))
    if os.path.exists(HARA) and os.path.exists(v3.FROZEN):
        res = json.load(open(HARA))
        m, s = model_vectors(), hara_vectors()
        g, _, _ = calibrated_gains(m, s, res["tested_primaries"])
        ck("on the registered source the plain gains reproduce the registered verdict (+0.003)",
           abs(g.mean() - res["verdict_arm"]["mean"]) < 2e-3, (g.mean(), res["verdict_arm"]["mean"]))
    print(f"\nORGAGEMMA V3 CALIBRATED SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--explore" in sys.argv:
        sys.exit(explore(sys.argv[sys.argv.index("--explore") + 1]))
    print(__doc__)
