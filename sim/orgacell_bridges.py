#!/usr/bin/env python3
"""Three specialised bridges from a cell line's knockdown signatures to its own tissue.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

A bridge = a cell line, its tissue, the marker set of its cell type, and one setting of the
instrument (sim/orgacell_autoresearch.py). On a list of sections it reads three things:
  ceiling    the MEASURED signature set of the bridge's cell line: what a perfect model would give
  predicted  CellGemma's predicted set for the same knockdowns, as a share of that ceiling
  specific   the bridge's cell line against the two other cell lines (is the bridge specialised?)

The engine and the null are unchanged (sim/orgacell_tissue_match.py, gene-relabelled copies).
This module does no test by itself: a registered run fixes sections, pairs, thresholds and setting.

    python3 -I -B sim/orgacell_bridges.py --selftest
"""
from __future__ import annotations

import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgacell_autoresearch as ar  # noqa: E402
import orgacell_tissue_match as tm  # noqa: E402

LINES = ("k562", "hepg2", "jurkat")
BRIDGES = {   # marker sets: MSigDB C8 v2023.2 (ar.C8, sha256 ar.C8_SHA), chosen by name before any fit
    "liver": {"line": "hepg2", "tissue": "liver", "markers": "AIZARANI_LIVER_C11_HEPATOCYTES_1"},
    "blood": {"line": "k562", "tissue": "bone marrow", "markers": "HAY_BONE_MARROW_ERYTHROBLAST"},
    "tcell": {"line": "jurkat", "tissue": "thymus", "markers": "HAY_BONE_MARROW_NAIVE_T_CELL"},
}
SETTING = dict(ar.BASE)   # frozen 2026-12-08: autoresearch round 1 kept none of its five changes
#                           (results/orgacell_autoresearch1_20261208_facts.md); used by the registered tests


def read_bridge(bridge, raw, sources, marker_sets, setting=None, n_random=199, workers=6, pairs=None,
                k=tm.K_TARGETS, seed=tm.SEED_BASE, extra=()):
    """raw: [(name, X, genes, coords)], sections of the bridge's tissue.
    sources: {'<line>_obs': (W, genes)} for the three lines, and optionally '<line>_cellgemma' for the
    bridge's own line (same knockdowns as its measured set, or the share of the ceiling means nothing).
    marker_sets: {set name: genes}. pairs: ordered section pairs; all of them when None.
    extra: other source names read the same way (e.g. 'k562_cellgemma' when the bridge's own line has no
    predicted set); for 'k562_cellgemma' the share of the measured K562 lead is given."""
    spec = BRIDGES[bridge]
    cfg = {**ar.BASE, **(SETTING if setting is None else setting)}
    matched, pred = f"{spec['line']}_obs", f"{spec['line']}_cellgemma"
    names = [f"{l}_obs" for l in LINES] + ([pred] if pred in sources else [])
    names += [e for e in extra if e not in names]
    missing = [n for n in names if n not in sources]
    if missing:
        raise SystemExit(f"bridge {bridge}: missing sources {missing}")
    if pred in sources and sources[pred][0].shape != sources[matched][0].shape:
        raise SystemExit(f"bridge {bridge}: predicted and measured sets differ in shape")
    n_markers = None
    if cfg["compartment"]:
        cut = [ar.compartment(s, marker_sets[spec["markers"]], cfg["compartment"]) for s in raw]
        raw, n_markers = [c[0] for c in cut], [c[1] for c in cut]
    secs = [tm.prep_section(*s) for s in raw]
    pairs = pairs or [(i, j) for i in range(len(secs)) for j in range(len(secs)) if i != j]
    out, targets = {}, None
    for name in names:
        W, genes = sources[name]
        with ar.smoothed_scores(cfg["smooth"]):
            res = tm.run_tissue(secs, {name: (ar.transform(W, cfg), genes)}, k=k, n_random=n_random, seed=seed,
                                workers=workers, pairs=pairs)
        s, targets = res["summary"][name], res["targets"]
        G = np.array([c["gain"][name] for c in res["cells"]])                 # cells x (1 + copies)
        out[name] = {"z": s["z"], "p": s["p_perm"], "gain": s["mean_gain_real"],
                     "lead": s["mean_gain_real"] - s["mean_gain_null_mean"], "cells": s["n_cells"],
                     "base_r2": float(np.median([c["base_r2z"] for c in res["cells"]])),
                     "set_means": G.mean(0).tolist(), "cell_gains": G.astype(np.float32)}
    others = [f"{l}_obs" for l in LINES if f"{l}_obs" != matched]
    pick = ("z", "p", "gain", "lead")
    reading = {"ceiling": {x: out[matched][x] for x in pick},
               "specific": {"lead_matched_minus_others": out[matched]["lead"] - float(np.mean([out[o]["lead"] for o in others])),
                            "z_matched": out[matched]["z"], "z_others": {o: out[o]["z"] for o in others}},
               "predicted": None}
    if pred in out:
        top = out[matched]["lead"]
        reading["predicted"] = {**{x: out[pred][x] for x in pick},
                                "share_of_ceiling": float(out[pred]["lead"] / top) if top > 0 else None}
    if "k562_cellgemma" in out and "k562_cellgemma" != pred:
        top = out["k562_obs"]["lead"]
        reading["k562_predicted"] = {**{x: out["k562_cellgemma"][x] for x in pick},
                                     "share_of_k562_ceiling": float(out["k562_cellgemma"]["lead"] / top) if top > 0 else None}
    return {"bridge": bridge, "line": spec["line"], "setting": cfg, "pairs": [list(p) for p in pairs],
            "spots": [int(s["X"].shape[0]) for s in secs], "markers_used": n_markers, "targets": targets,
            "sources": out, "reading": reading}


# ---------- self-test ----------
def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    def world(seed, line, noise):
        """Two sections where a programme along one signature of `line` drives 4 genes; the predicted
        set of that line is its measured set plus noise."""
        r = np.random.default_rng(seed)
        ng, nk = 220, 12
        genes = [f"g{i}" for i in range(ng)]
        W = {l: r.normal(size=(nk, ng)) for l in LINES}
        raws = []
        for s in range(3):
            n = 240
            coords = np.c_[r.integers(0, 20, n), r.integers(0, 20, n)].astype(float)
            X = np.abs(r.normal(size=(n, ng)))
            prog = ar.b1.zscore(X)[:, 60:] @ W[line][0, 60:]
            X[:, :4] = np.abs(X[:, :4] * 0.3 + 2.0 + 0.5 * ar.b1.zscore(prog[:, None]))
            X[:, :4] *= 3.0
            X[:, 200:210] += np.linspace(0, 3, n)[:, None]
            raws.append((f"S{s}", X, genes, coords))
        src = {f"{l}_obs": (W[l], genes) for l in LINES}
        src[f"{line}_cellgemma"] = (W[line] + noise * r.normal(size=(nk, ng)), genes)
        return raws, src

    mk = {v["markers"]: [f"g{i}" for i in range(200, 210)] for v in BRIDGES.values()}
    raws, src = world(3, "hepg2", 0.5)
    res = read_bridge("liver", raws, src, mk, n_random=19, workers=1, k=4)
    rd = res["reading"]
    ck("ceiling: the bridge's own measured set is ahead of every copy; the two other lines are not",
       rd["ceiling"]["p"] == 0.05 and rd["ceiling"]["lead"] > 0 and all(res["sources"][o]["p"] > 0.05
                                                                         for o in ("k562_obs", "jurkat_obs"))
       and rd["specific"]["lead_matched_minus_others"] > 0, rd)
    ck("predicted set: read as a share of the ceiling, between 0 and about 1 for a noisy copy of the measured set",
       rd["predicted"] is not None and 0.2 < rd["predicted"]["share_of_ceiling"] < 1.2, rd["predicted"])
    ck("all ordered pairs by default (3 sections: 6 pairs, 24 cells); stored gains are cells x (1 + copies)",
       len(res["pairs"]) == 6 and res["sources"]["hepg2_obs"]["cells"] == 24
       and res["sources"]["hepg2_obs"]["cell_gains"].shape == (24, 20)
       and np.isclose(res["sources"]["hepg2_obs"]["set_means"][0], rd["ceiling"]["gain"]))
    one = read_bridge("liver", raws, src, mk, n_random=9, workers=1, k=4, pairs=[(0, 2), (2, 0)])
    ck("a pair list restricts the cells", one["sources"]["hepg2_obs"]["cells"] == 8 and one["pairs"] == [[0, 2], [2, 0]])
    sec = [tm.prep_section(*s) for s in raws]
    ref = tm.run_tissue(sec, {"hepg2_obs": src["hepg2_obs"]}, k=4, n_random=19, workers=1,
                        pairs=[tuple(p) for p in res["pairs"]])
    ck("with the starting setting a bridge reproduces the engine exactly",
       np.isclose(ref["summary"]["hepg2_obs"]["mean_gain_real"], rd["ceiling"]["gain"])
       and np.isclose(ref["summary"]["hepg2_obs"]["z"], rd["ceiling"]["z"]))
    cut = read_bridge("liver", raws, src, mk, setting={"compartment": 0.5, "rank": 5}, n_random=9, workers=1, k=4)
    ck("a setting is applied: compartment cuts the spots with the bridge's marker set, other keys pass through",
       cut["spots"] == [120, 120, 120] and cut["markers_used"] == [10, 10, 10] and cut["setting"]["rank"] == 5)
    raws2, src2 = world(4, "jurkat", 0.5)
    r2 = read_bridge("tcell", raws2, src2, mk, n_random=19, workers=1, k=4)
    ck("each bridge reads its own line: T-cell bridge with a Jurkat programme, no predicted set for the others",
       r2["reading"]["ceiling"]["p"] == 0.05 and r2["line"] == "jurkat" and "k562_cellgemma" not in r2["sources"])
    del src2["jurkat_cellgemma"]
    r3 = read_bridge("tcell", raws2, src2, mk, n_random=9, workers=1, k=4, pairs=[(0, 1)])
    ck("without a predicted set the bridge still gives ceiling and specificity", r3["reading"]["predicted"] is None
       and r3["reading"]["ceiling"]["lead"] > 0)
    try:
        read_bridge("blood", raws, {k2: v for k2, v in src.items() if k2 != "k562_obs"}, mk, n_random=3, workers=1)
        refused = False
    except SystemExit:
        refused = True
    ck("a bridge refuses to run without the three measured sets", refused)
    print(f"\nBRIDGES SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    print(__doc__)
