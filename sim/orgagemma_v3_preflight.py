#!/usr/bin/env python3
"""P0 preflight for the OrgaGemma v3 test against a fresh independent source. Simulation only.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

Read here: the frozen v3 rows (MSK-MET, the model's own source), the frozen v2 rows, and the
published v2 test result against Riihimaki 2018 (results/orgagemma_indep_sites_20261206.json),
which gives the size of the disagreement between MSK-MET rows and an independent source.
Of the new source (Hara 2025, Japanese autopsy registry): nothing but its layout and the list of
primaries with their numbers of autopsies, reported by a screening agent that printed no site value.

Test simulated (same form as the v2 test): per primary, gain = TV(no-model profile, source row)
- TV(v3 row, source row), profiles renormalised over the tested sinks without the primary's own
organ; the no-model profile is the mean of the other tested primaries' SOURCE rows; verdict PASS if
the 95 % percentile-bootstrap interval of the mean gain over primaries is above 0.

    python3 -I -B sim/orgagemma_v3_preflight.py --selftest
    python3 -I -B sim/orgagemma_v3_preflight.py --run results/orgagemma_v3_preflight_20261208.json
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgagemma_v3 as v3  # noqa: E402

RES = os.path.join(HERE, "..", "results")
V2_RESULT = os.path.join(RES, "orgagemma_indep_sites_20261206.json")
V2_ROWS = os.path.join(RES, "orgagemma_v2_metastatic_rows.psv")
TESTED = ["Liver_Met", "Lung_Met", "Bone_Met", "Peritoneum_Met", "Brain_Met"]   # the new source has no lymph nodes
CERTAIN = ["Oesophagus", "Stomach", "Colon", "Rectum", "Liver", "Gallbladder", "Pancreas", "Lung", "Breast",
           "Corpus_uteri", "Ovary", "Prostate", "Kidney", "Bladder", "Thyroid"]   # rows seen in the source's list
MAYBE = ["Mesothelioma", "Testis"]                                               # own source row not checked yet
WORLDS, BOOT_SIM, SEED = 2000, 2000, 20261208
C_SOURCE = 500            # records per primary in a simulated source row (the real rows are larger)
POWER_BAR, FALSE_BAR = 0.80, 0.05


def keep(p):
    return [v3.S.index(s) for s in TESTED if v3.OWN.get(p) != s]


def norm(v):
    v = np.asarray(v, float)
    return v / v.sum()


def tv(a, b):
    return 0.5 * float(np.abs(norm(a) - norm(b)).sum())


def gains(model, source, prim):
    """Per primary: TV(mean of the other primaries' source rows, source row) - TV(model row, source row)."""
    out = []
    for p in prim:
        k = keep(p)
        loo = np.mean([norm(source[q][k]) for q in prim if q != p], axis=0)
        out.append(tv(loo, source[p][k]) - tv(model[p][k], source[p][k]))
    return np.array(out)


def passes(g, rng, n_boot=BOOT_SIM):
    m = g[rng.integers(0, len(g), size=(n_boot, len(g)))].mean(1)
    return bool(np.quantile(m, 0.025) > 0)


def distort(row, sigma, rng, c=C_SOURCE):
    """A source row: the given row with log-normal disagreement per site, then c sampled records."""
    p = norm(np.asarray(row, float) * np.exp(sigma * rng.normal(size=len(row))))
    return rng.multinomial(c, p) / c


def derangement(n, rng):
    while True:
        p = rng.permutation(n)
        if not (p == np.arange(n)).any():
            return p


def v2_disagreement():
    """Mean TV between a v2 row and the Riihimaki row over the 5 primaries of the v2 test, and the
    per-primary gains of that test (the effect size taken from outside the new source)."""
    res = json.load(open(V2_RESULT))["primary"]
    src = res["source_profiles_kept_sinks"]
    rows = {}
    with open(V2_ROWS) as fh:
        head = fh.readline().rstrip("\n").split("|")
        for line in fh:
            d = dict(zip(head, line.rstrip("\n").split("|")))
            rows[d["primary"]] = d
    t = [tv([float(rows[p][s]) for s in src[p]], [src[p][s] for s in src[p]]) for p in src]
    g = list(res["tv"]["v2_minus_NoModel_LOO_source"]["per_primary"].values())
    return float(np.mean(t)), np.array(g, float)


def mean_tv(model, prim, sigma, rng, draws=400):
    return float(np.mean([tv(model[p][keep(p)], distort(model[p], sigma, rng)[keep(p)])
                          for _ in range(draws) for p in prim]))


def calibrate(model, prim, target, seed=SEED):
    """Disagreement sigma at which a simulated source row is as far from its model row as the
    Riihimaki rows were from the v2 rows (mean TV), by bisection with common random numbers."""
    lo, hi = 0.0, 3.0
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        if mean_tv(model, prim, mid, np.random.default_rng(seed)) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def world(kind, model, prim, sigma, rng, g_v2=None):
    """Per-primary gains of one simulated world."""
    n = len(prim)
    if kind == "null_iid":                       # zero-mean gains as spread out as the v2 gains: tests the interval
        return rng.normal(0.0, g_v2.std(ddof=1), size=n)
    if kind == "null_resampled":                 # the five v2 gains, centred, drawn with replacement: skew kept
        return rng.choice(g_v2 - g_v2.mean(), size=n)
    pooled = np.mean([norm(model[p]) for p in prim], axis=0)
    if kind == "null_common":                    # every source row is the common profile: no primary-specific truth
        src = {p: distort(pooled, sigma, rng) for p in prim}
    elif kind == "null_swapped":                 # source rows belong to other primaries: specificity is wrong
        d = derangement(n, rng)
        src = {p: distort(model[prim[d[i]]], sigma, rng) for i, p in enumerate(prim)}
    else:                                        # alternatives: the source row is the model row, disagreeing by sigma
        mult = {"alt": 1.0, "alt_1.5": 1.5, "alt_2.0": 2.0, "alt_3broken": 1.0}[kind]
        src = {p: distort(model[p], sigma * mult, rng) for p in prim}
        if kind == "alt_3broken":                # three primaries answer to another primary's row
            bad = rng.choice(n, size=3, replace=False)
            for i in bad:
                j = rng.choice([x for x in range(n) if x != i])
                src[prim[i]] = distort(model[prim[j]], sigma, rng)
    return gains(model, src, prim)


KINDS = ("null_iid", "null_resampled", "null_common", "null_swapped", "alt", "alt_1.5", "alt_2.0", "alt_3broken")


def run(out_path, worlds=WORLDS):
    model, n_met, _ = v3.load_frozen()
    target, g_v2 = v2_disagreement()
    out = {"label": "P0 preflight, simulation only; no value of the new source read",
           "v2_reference": {"mean_tv_model_to_source": target, "gains": g_v2.tolist(), "mean_gain": float(g_v2.mean()),
                            "sd_gain": float(g_v2.std(ddof=1))},
           "worlds": worlds, "boot": BOOT_SIM, "seed": SEED, "c_source": C_SOURCE, "designs": {}}
    for name, prim in (("K15", CERTAIN), ("K17", CERTAIN + MAYBE)):
        prim = [p for p in prim if p in model]
        sigma = calibrate(model, prim, target)
        tab = {}
        for ki, kind in enumerate(KINDS):
            rng = np.random.default_rng(SEED + 1000 * ki + len(prim))
            G = [world(kind, model, prim, sigma, rng, g_v2) for _ in range(worlds)]
            ps = np.mean([passes(g, rng) for g in G])
            tab[kind] = {"pass_rate": float(ps), "mean_gain": float(np.mean(G)), "sd_of_world_means": float(np.std([g.mean() for g in G]))}
            print(name, kind, "pass %.3f mean gain %+.4f" % (ps, tab[kind]["mean_gain"]), flush=True)
        nulls = max(tab[k]["pass_rate"] for k in KINDS if k.startswith("null"))
        out["designs"][name] = {"primaries": prim, "sigma": sigma, "table": tab, "max_false_pass": float(nulls),
                                "power_alt": tab["alt"]["pass_rate"],
                                "registrable": bool(nulls <= FALSE_BAR and tab["alt"]["pass_rate"] >= POWER_BAR)}
    out["decision"] = ("REGISTRABLE" if out["designs"]["K15"]["registrable"] else "NOT REGISTRABLE as a confirmatory test")
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("decision:", out["decision"])
    return 0


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    rng = np.random.default_rng(0)
    prim = ["Liver", "Lung", "Colon", "Pancreas", "Breast", "Ovary"]
    model = {p: norm(rng.dirichlet(np.ones(6) * 2)) for p in prim}
    ck("tested sinks: no lymph node, and never the primary's own organ",
       keep("Colon") == [0, 2, 3, 4, 5] and keep("Liver") == [2, 3, 4, 5] and keep("Lung") == [0, 3, 4, 5])
    exact = {p: model[p].copy() for p in prim}
    g = gains(model, exact, prim)
    ck("a source equal to the model gives gains equal to the distance of the no-model profile (all positive)",
       (g > 0).all() and np.isclose(g[2], tv(np.mean([norm(model[q][keep("Colon")]) for q in prim if q != "Colon"], axis=0),
                                             model["Colon"][keep("Colon")])))
    same = {p: np.mean([model[q] for q in prim], axis=0) for p in prim}
    ck("a source with one common row gives no positive gain", (gains(model, same, prim) <= 1e-12).all())
    ck("verdict: clear positive gains pass, zero-centred or negative gains do not",
       passes(np.array([0.1, 0.2, 0.15, 0.05, 0.12]), rng) and not passes(np.array([0.1, -0.1, 0.05, -0.06, 0.0]), rng)
       and not passes(-np.array([0.1, 0.2, 0.15, 0.05, 0.12]), rng))
    d = [derangement(7, rng) for _ in range(50)]
    ck("a derangement moves every primary", all((x != np.arange(7)).all() and sorted(x) == list(range(7)) for x in d))
    big = distort(model["Colon"], 0.0, rng, c=10 ** 7)
    ck("no disagreement and many records: the source row is the model row; disagreement moves it",
       np.allclose(big, model["Colon"], atol=1e-3) and tv(distort(model["Colon"], 1.0, rng, 10 ** 6), model["Colon"]) > 0.05)
    s = calibrate(model, prim, 0.15, seed=1)
    ck("calibration finds the disagreement that gives the target mean distance",
       abs(mean_tv(model, prim, s, np.random.default_rng(1)) - 0.15) < 0.01 and 0 < s < 3, s)
    r2 = np.random.default_rng(5)
    alt = np.mean([passes(world("alt", model, prim, 0.2, r2), r2, 300) for _ in range(60)])
    nul = np.mean([passes(world("null_swapped", model, prim, 0.2, r2), r2, 300) for _ in range(60)])
    ck("worlds: an agreeing source passes most of the time, a source with swapped primaries does not",
       alt > 0.8 and nul < 0.1, (alt, nul))
    if os.path.exists(V2_RESULT) and os.path.exists(V2_ROWS):
        t, gv = v2_disagreement()
        ck("v2 reference: five gains with the published mean (+0.112), and a distance between 0 and 1",
           len(gv) == 5 and abs(gv.mean() - 0.1117) < 1e-3 and 0 < t < 1, (t, gv))
    print(f"\nORGAGEMMA V3 PREFLIGHT SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        sys.exit(run(sys.argv[sys.argv.index("--run") + 1]))
    print(__doc__)
