#!/usr/bin/env python3
"""Autoresearch loop for the bridge from cell-line knockdown signatures to tissue. EXPLORATORY.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

Pattern (after Karpathy's "autoresearch" loop): one fixed measure, one fixed budget, one change at
a time, keep or discard by a rule written before the first experiment, every experiment logged.
Rule: protocol/AMENDMENTS.md, 2026-12-08, "autoresearch round 1".

What is read: only sections already used in earlier loops (healthy marrow GSE269875, liver
metastasis Zenodo 18306028). Spleen is closed (loop 6) and the fresh healthy liver sections belong
to loop 7: neither is read here. The setting kept at the end is not a result. It earns one
registered test on fresh sections.

The instrument is tuned on MEASURED signatures only (the ceiling a perfect model would reach).
CellGemma's predicted set never enters a keep-or-discard decision; it is read twice, with the
starting setting and with the final one, as a share of the ceiling.

An experiment is a setting. Engine and null are unchanged (sim/orgacell_tissue_match.py,
gene-relabelled copies). Each change commutes with relabelling genes, so the copies stay a fair null:
  rank         H1  keep the top axes of the signature matrix (SVD) instead of one score per knockdown
  smooth       H2  add ("add") or use only ("replace") spatially smoothed scores (OrgaCell operator)
  center       H3  remove the mean signature, the effect common to all knockdowns
  top          H4  keep the knockdowns with the largest effect (row norm)
  compartment  H5  keep the spots with the highest score for the matched cell type's marker genes

    python3 -I -B sim/orgacell_autoresearch.py --selftest
    python3 -I -B sim/orgacell_autoresearch.py --run OUT_DIR [workers]
"""
from __future__ import annotations

import contextlib
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gene_modules as gm  # noqa: E402
import orgacell_cellgemma_bridge as b1  # noqa: E402
import orgacell_tissue_match as tm  # noqa: E402
import orgacell_tissue_match_run as tr  # noqa: E402
from checkpoint import Checkpoint  # noqa: E402

_D = "/mnt/disks/disk-socrateai-local-1/"
C8 = _D + "msigdb_c8_2023_2/c8.all.v2023.2.Hs.symbols.gmt"
C8_SHA = "3fb5ee65b3b2a313c4c4c5f2dba6bb17f0bdfbe3f0fa88c4e39b1780a61d0775"
DEV = {   # sections already read in loops 1 to 5; marker set of the matched cell type, chosen by name
    "marrow_healthy": {"dir": _D + "spatial_marrow_gse269875", "matched": "k562_obs",
                       "sections": ["GSM8329290_hHBM1", "GSM8329291_hHBM2", "GSM8329292_hHBM3"],
                       "markers": "HAY_BONE_MARROW_ERYTHROBLAST"},
    "liver_metastasis": {"dir": _D + "orgacell_bclm_zenodo18306028", "matched": "hepg2_obs",
                         "sections": ["A_0069226", "B_0069229"],
                         "markers": "AIZARANI_LIVER_C11_HEPATOCYTES_1"},
}
MEASURED = ("k562_obs", "hepg2_obs", "jurkat_obs")
PREDICTED = "k562_cellgemma"
N_COPIES = 99
SEED = tm.SEED_BASE
BASE = {"rank": None, "smooth": "none", "center": False, "top": None, "compartment": None}
SINGLES = (("H1", {"rank": 10}), ("H2", {"smooth": "add"}), ("H3", {"center": True}),
           ("H4", {"top": 30}), ("H5", {"compartment": 0.5}))
SECOND = {"H1": {"rank": 30}, "H2": {"smooth": "replace"}, "H4": {"top": 60}, "H5": {"compartment": 0.33}}
KEEP_DZ = 1.0          # a change is kept if the dev score (mean z) rises by at least this much ...
KEEP_DGAIN = -0.0005   # ... and the mean real gain (R2) does not fall by more than this
COMBO_SLACK = 0.5      # the combination is final if its score is within this of the best single change


# ---------- the five changes ----------
def transform(W, cfg):
    """Signature matrix under a setting: strongest knockdowns, then centring, then top axes."""
    W = np.asarray(W, np.float64)
    if cfg.get("top"):
        keep = np.sort(np.argsort(-np.linalg.norm(W, axis=1), kind="stable")[:cfg["top"]])
        W = W[keep]
    if cfg.get("center"):
        W = W - W.mean(0, keepdims=True)
    if cfg.get("rank"):
        Vt = np.linalg.svd(W, full_matrices=False)[2]
        W = Vt[:min(cfg["rank"], len(Vt))]
    return W


@contextlib.contextmanager
def smoothed_scores(mode):
    """While active, signature scores (target gene already removed) get their spatially smoothed
    version added or substituted. Baseline blocks (the optional extra baseline) are never touched."""
    if mode == "none":
        yield
        return
    if mode not in ("add", "replace"):
        raise ValueError(mode)
    orig = tm.scores_without_target

    def patched(sec, proj, j, target):
        S = orig(sec, proj, j, target)
        extra = tm._G.get("extra")
        if extra is not None and any(proj is e for e in extra):
            return S
        Sm = b1.zscore(b1.laplacian_smooth(sec["A"], S))
        return np.hstack([S, Sm]) if mode == "add" else Sm

    tm.scores_without_target = patched
    try:
        yield
    finally:
        tm.scores_without_target = orig


def compartment(raw, markers, frac):
    """raw = (name, X, genes, coords). Keeps the fraction of spots with the highest mean z-score
    over the marker genes present. Returns the cut section and the number of marker genes used."""
    name, X, genes, coords = raw
    pos = {g: i for i, g in enumerate(genes)}
    idx = [pos[g] for g in markers if g in pos]
    if len(idx) < 5:
        raise SystemExit(f"{name}: fewer than 5 marker genes present")
    s = b1.zscore(X[:, idx]).mean(1)
    n = max(int(round(frac * len(s))), 1)
    keep = np.sort(np.argsort(-s, kind="stable")[:n])
    return (name, X[keep], genes, coords[keep]), len(idx)


# ---------- one experiment ----------
def evaluate(cfg, raw, sources, markers, names=MEASURED, n_random=N_COPIES, workers=6, k=tm.K_TARGETS):
    """raw: {tissue: [(name, X, genes, coords)]}; markers: {tissue: [genes]}. One row per (tissue, source)."""
    cfg = {**BASE, **cfg}
    rows = []
    for t, secs_raw in raw.items():
        if cfg["compartment"]:
            secs_raw = [compartment(s, markers[t], cfg["compartment"])[0] for s in secs_raw]
        secs = [tm.prep_section(*s) for s in secs_raw]
        pairs = [(i, j) for i in range(len(secs)) for j in range(len(secs)) if i != j]
        for name in names:
            W, genes = sources[name]
            with smoothed_scores(cfg["smooth"]):
                res = tm.run_tissue(secs, {name: (transform(W, cfg), genes)}, k=k, n_random=n_random,
                                    seed=SEED, workers=workers, pairs=pairs)
            s = res["summary"][name]
            rows.append({"tissue": t, "source": name, "z": s["z"], "p": s["p_perm"],
                         "gain": s["mean_gain_real"], "lead": s["mean_gain_real"] - s["mean_gain_null_mean"],
                         "cells": s["n_cells"], "spots": [int(x["X"].shape[0]) for x in secs],
                         "base_r2": float(np.median([c["base_r2z"] for c in res["cells"]]))})
        del secs
    return rows


def score(rows):
    """Dev score: mean over (tissue, measured source) of z; with it the mean real gain and mean lead."""
    return {key: float(np.mean([r[key] for r in rows])) for key in ("z", "gain", "lead")}


def decide(base, new):
    return bool(new["z"] - base["z"] >= KEEP_DZ and new["gain"] - base["gain"] >= KEEP_DGAIN)


def plan_after_singles(base, singles):
    """singles: {H: score}. Second values to try for the kept hypotheses (H3 has none)."""
    kept = [h for h, _ in SINGLES if h in singles and decide(base, singles[h])]
    return kept, [(h + "b", SECOND[h]) for h in kept if h in SECOND]


def final_setting(base, scores, settings):
    """scores/settings by experiment id. Per kept hypothesis the better of its two values; then the
    combination if it was run and is within COMBO_SLACK of the best single change; else that best
    single change; the starting setting if nothing was kept."""
    kept, _ = plan_after_singles(base, scores)
    if not kept:
        return "E0", dict(BASE), {}
    best = {}
    for h in kept:
        b = h + "b"
        best[h] = b if b in scores and scores[b]["z"] > scores[h]["z"] else h
    combo = {}
    for h in kept:
        combo.update(settings[best[h]])
    top = max(best.values(), key=lambda e: scores[e]["z"])
    if len(kept) >= 2 and "COMBO" in scores and scores["COMBO"]["z"] >= scores[top]["z"] - COMBO_SLACK:
        return "COMBO", {**BASE, **combo}, best
    return top, {**BASE, **settings[top]}, best


def share_of_ceiling(rows_pred, rows_meas, matched="k562_obs"):
    """Per tissue: lead of the predicted set over the lead of the measured set of the same cell line."""
    out = {}
    for r in rows_pred:
        m = next(x for x in rows_meas if x["tissue"] == r["tissue"] and x["source"] == matched)
        out[r["tissue"]] = {"lead_predicted": r["lead"], "z_predicted": r["z"], "p_predicted": r["p"],
                            "lead_measured": m["lead"], "z_measured": m["z"],
                            "share": float(r["lead"] / m["lead"]) if m["lead"] > 0 else None}
    return out


# ---------- the loop ----------
def loop(out_dir, raw, sources, markers, workers=6, n_random=N_COPIES, k=tm.K_TARGETS, meta=None):
    os.makedirs(out_dir, exist_ok=True)
    ck = Checkpoint(os.path.join(out_dir, "ledger.jsonl"),
                    {"seed": SEED, "n_random": n_random, "k": k, "keep_dz": KEEP_DZ, "keep_dgain": KEEP_DGAIN,
                     "dev": sorted(raw), "measured": list(MEASURED), **(meta or {})})
    scores, settings = {}, {}

    def experiment(eid, cfg, names=MEASURED):
        key = eid if names is MEASURED else eid + "|predicted"
        if key not in ck:
            t0 = time.time()
            rows = evaluate(cfg, raw, sources, markers, names, n_random, workers, k)
            ck.add(key, {"setting": {**BASE, **cfg}, "rows": rows, "seconds": round(time.time() - t0, 1)})
        rec = ck[key]
        if names is MEASURED:
            scores[eid], settings[eid] = score(rec["rows"]), cfg
            print(eid, json.dumps(cfg), "z %.2f gain %+.5f lead %+.5f (%ss)"
                  % (scores[eid]["z"], scores[eid]["gain"], scores[eid]["lead"], rec["seconds"]), flush=True)
        return rec["rows"]

    base_rows = experiment("E0", {})
    for h, cfg in SINGLES:
        experiment(h, cfg)
    kept, seconds = plan_after_singles(scores["E0"], scores)
    for eid, cfg in seconds:
        experiment(eid, cfg)
    if len(kept) >= 2:
        _, _, best = final_setting(scores["E0"], scores, settings)
        combo = {}
        for h in kept:
            combo.update(settings[best[h]])
        experiment("COMBO", combo)
    final_id, final_cfg, best = final_setting(scores["E0"], scores, settings)
    final_rows = ck[final_id]["rows"]
    pred = {"start": share_of_ceiling(experiment("E0", {}, (PREDICTED,)), base_rows)}
    if final_id != "E0":
        cfg = {k2: v for k2, v in final_cfg.items() if v != BASE[k2]}
        pred["final"] = share_of_ceiling(experiment(final_id, cfg, (PREDICTED,)), final_rows)
    result = {"label": "EXPLORATORY: tuned on sections already read; not a test; the final setting "
                       "earns one registered test on fresh sections",
              "rule": {"keep_dz": KEEP_DZ, "keep_dgain": KEEP_DGAIN, "combo_slack": COMBO_SLACK,
                       "copies": n_random, "seed": SEED},
              "experiments": {e: {"setting": {**BASE, **settings[e]}, "score": scores[e],
                                  "kept": (None if e in ("E0", "COMBO") else decide(scores["E0"], scores[e])),
                                  "rows": ck[e]["rows"], "seconds": ck[e]["seconds"]} for e in scores},
              "kept_hypotheses": kept, "best_value": best, "final": {"id": final_id, "setting": final_cfg,
                                                                     "score": scores[final_id]},
              "predicted_k562_cellgemma": pred, **(meta or {})}
    with open(os.path.join(out_dir, "autoresearch_result.json"), "w") as fh:
        json.dump(result, fh, indent=1)
    with open(os.path.join(out_dir, "ledger.tsv"), "w") as fh:
        fh.write("experiment\tsetting\tmean_z\tmean_gain\tmean_lead\tstatus\tseconds\n")
        for e in scores:
            st = ("start" if e == "E0" else "final" if e == final_id else
                  "keep" if decide(scores["E0"], scores[e]) else "discard")
            fh.write("%s\t%s\t%.3f\t%+.5f\t%+.5f\t%s\t%s\n" % (
                e, json.dumps(settings[e]), scores[e]["z"], scores[e]["gain"], scores[e]["lead"], st,
                ck[e]["seconds"]))
    return result


def load_dev(dev=None):
    raw = {}
    for t, spec in (dev or DEV).items():
        raw[t] = []
        for pre in spec["sections"]:
            X, genes, coords, _ = tm.read_visium(spec["dir"], pre)
            raw[t].append((pre, X, genes, coords))
    return raw


def run(out_dir, workers=6):
    if tr.sha256(C8) != C8_SHA:
        raise SystemExit("cell-type gene set file differs from the pinned one")
    if tr.sha256(tr.SIGS) != tr.SIGS_SHA:
        raise SystemExit("signature file differs from the pinned one")
    sets = gm.read_gmt(C8)
    markers = {t: sets[spec["markers"]] for t, spec in DEV.items()}
    sources, _ = tr.load_sources(tr.SIGS)
    res = loop(out_dir, load_dev(), sources, markers, workers,
               meta={"signatures_sha256": tr.SIGS_SHA, "markers_sha256": C8_SHA,
                     "marker_sets": {t: spec["markers"] for t, spec in DEV.items()}})
    print(json.dumps({"kept": res["kept_hypotheses"], "final": res["final"],
                      "predicted": res["predicted_k562_cellgemma"]}, indent=1))
    return 0


# ---------- self-test ----------
def selftest() -> int:
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    rng = np.random.default_rng(0)
    W = rng.normal(size=(12, 40)) + 2.0 * rng.normal(size=(1, 40)) + np.outer(rng.normal(size=12), rng.normal(size=40))
    perm = rng.permutation(40)
    full = {"top": 8, "center": True, "rank": 3}
    A, B = transform(W, full), transform(W[:, perm], full)
    ck("the three matrix changes commute with relabelling genes (same axes, genes moved)",
       A.shape == (3, 40) and np.allclose(A[:, perm].T @ A[:, perm], B.T @ B, atol=1e-9))
    ck("empty setting leaves the matrix unchanged; centring removes the mean signature; top keeps the largest rows",
       np.array_equal(transform(W, BASE), W) and np.allclose(transform(W, {"center": True}).mean(0), 0)
       and np.array_equal(transform(W, {"top": 4}), W[np.sort(np.argsort(-np.linalg.norm(W, axis=1))[:4])]))

    def world(seed, signal=True):
        r = np.random.default_rng(seed)
        ng, nk = 220, 12
        genes = [f"g{i}" for i in range(ng)]
        Wt = r.normal(size=(nk, ng))
        raws = []
        for s in range(2):
            n = 260
            coords = np.c_[r.integers(0, 20, n), r.integers(0, 20, n)].astype(float)
            X = np.abs(r.normal(size=(n, ng)))
            if signal:                                   # a programme along signature 0 drives 4 genes
                prog = b1.zscore(X)[:, 60:] @ Wt[0, 60:]
                X[:, :4] = np.abs(X[:, :4] * 0.3 + 2.0 + 0.5 * b1.zscore(prog[:, None]))
                X[:, :4] *= 3.0
            X[:, 200:210] += np.linspace(0, 3, n)[:, None]          # marker genes: a gradient over spots
            raws.append((f"S{s}", X, genes, coords))
        return raws, {"k562_obs": (Wt, genes), "hepg2_obs": (r.normal(size=(nk, ng)), genes),
                      "jurkat_obs": (r.normal(size=(nk, ng)), genes), PREDICTED: (Wt + r.normal(size=(nk, ng)), genes)}

    raws, src = world(1)
    cut, nm = compartment(raws[0], [f"g{i}" for i in range(200, 210)] + ["absent"], 0.5)
    s_all = b1.zscore(raws[0][1][:, 200:210]).mean(1)
    ck("compartment keeps the requested share of spots, the ones with the highest marker score",
       nm == 10 and cut[1].shape == (130, 220) and cut[3].shape == (130, 2)
       and np.isclose(np.sort(s_all)[-130:].sum(), b1.zscore(raws[0][1][:, 200:210]).mean(1)[np.isin(
           np.arange(260), np.argsort(-s_all, kind="stable")[:130])].sum()))
    sec = tm.prep_section(*raws[0])
    proj = tm.projections(sec, src["k562_obs"][1], src["k562_obs"][0])
    plain = tm.scores_without_target(sec, proj, 0, "g0")
    with smoothed_scores("add"):
        added = tm.scores_without_target(sec, proj, 0, "g0")
    with smoothed_scores("replace"):
        repl = tm.scores_without_target(sec, proj, 0, "g0")
    with smoothed_scores("none"):
        same = tm.scores_without_target(sec, proj, 0, "g0")
    ck("smoothing adds or substitutes the smoothed scores, built after the target gene is removed; the engine "
       "function is restored afterwards",
       added.shape == (260, 24) and np.allclose(added[:, :12], plain) and np.allclose(added[:, 12:], repl)
       and np.allclose(repl, b1.zscore(b1.laplacian_smooth(sec["A"], plain))) and np.array_equal(same, plain)
       and tm.scores_without_target.__name__ == "scores_without_target")
    tm._G["extra"] = [proj]
    with smoothed_scores("replace"):
        untouched = tm.scores_without_target(sec, proj, 0, "g0")
    tm._G.clear()
    ck("a baseline block is never smoothed", np.array_equal(untouched, plain))

    raw = {"T": raws}
    mk = {"T": [f"g{i}" for i in range(200, 210)]}
    rows = evaluate({}, raw, src, mk, names=("k562_obs", "hepg2_obs"), n_random=19, workers=1, k=4)
    res = tm.run_tissue([tm.prep_section(*s) for s in raws], {"k562_obs": src["k562_obs"]}, k=4, n_random=19,
                        seed=SEED, workers=1)
    ck("the starting setting reproduces the engine exactly (same gain, same z)",
       np.isclose(rows[0]["gain"], res["summary"]["k562_obs"]["mean_gain_real"])
       and np.isclose(rows[0]["z"], res["summary"]["k562_obs"]["z"]), rows[0])
    ck("planted programme: the measured set that carries it is ahead of every copy; the unrelated set is not",
       rows[0]["p"] == 0.05 and rows[0]["lead"] > 0 and rows[1]["p"] > 0.05, rows)
    rows_c = evaluate({"compartment": 0.5}, raw, src, mk, names=("k562_obs",), n_random=9, workers=1, k=4)
    ck("a compartment setting fits on the cut sections", rows_c[0]["spots"] == [130, 130], rows_c[0]["spots"])

    b = {"z": 3.0, "gain": -0.002, "lead": 0.002}
    ck("keep rule: needs +1.0 of mean z and no loss of real gain beyond 0.0005",
       decide(b, {"z": 4.0, "gain": -0.0025, "lead": 0}) and not decide(b, {"z": 3.9, "gain": 0.01, "lead": 0})
       and not decide(b, {"z": 9.0, "gain": -0.0026, "lead": 0}))
    sc = {"E0": b, "H1": {"z": 5.0, "gain": 0.0, "lead": 0}, "H2": {"z": 3.2, "gain": 0.0, "lead": 0},
          "H3": {"z": 4.5, "gain": 0.0, "lead": 0}, "H4": {"z": 1.0, "gain": 0.0, "lead": 0},
          "H5": {"z": 2.0, "gain": 0.0, "lead": 0}}
    st = {"E0": {}, **dict(SINGLES)}
    kept, seconds = plan_after_singles(b, sc)
    sc["H1b"], st["H1b"] = {"z": 6.0, "gain": 0.0, "lead": 0}, SECOND["H1"]
    f1 = final_setting(b, sc, st)
    sc["COMBO"] = {"z": 5.6, "gain": 0.0, "lead": 0}
    f2 = final_setting(b, sc, st)
    sc["COMBO"] = {"z": 5.4, "gain": 0.0, "lead": 0}
    f3 = final_setting(b, sc, st)
    ck("plan: kept hypotheses get a second value; final = combination if within 0.5 of the best single, else that single",
       kept == ["H1", "H3"] and seconds == [("H1b", {"rank": 30})] and f1[0] == "H1b" and f1[1]["rank"] == 30
       and f2[0] == "COMBO" and f2[1] == {**BASE, "rank": 30, "center": True} and f3[0] == "H1b"
       and final_setting(b, {"E0": b, **{h: b for h, _ in SINGLES}}, st)[0] == "E0", (kept, seconds, f1, f2, f3))

    with tempfile.TemporaryDirectory() as d:
        r1 = loop(d, raw, src, mk, workers=1, n_random=9, k=4)
        n_lines = sum(1 for _ in open(os.path.join(d, "ledger.jsonl")))
        r2 = loop(d, raw, src, mk, workers=1, n_random=9, k=4)
        tsv = open(os.path.join(d, "ledger.tsv")).read().splitlines()
        ck("the loop runs start, five single changes and what the rule asks; a second call resumes without refitting",
           {"E0", "H1", "H2", "H3", "H4", "H5"} <= set(r1["experiments"]) and r1["final"]["id"] in r1["experiments"]
           and sum(1 for _ in open(os.path.join(d, "ledger.jsonl"))) == n_lines
           and r1["final"] == r2["final"] and len(tsv) == 1 + len(r1["experiments"])
           and "start" in r1["predicted_k562_cellgemma"], (list(r1["experiments"]), r1["final"]))
        ck("the predicted set is read with the starting setting (and the final one), never in a keep decision",
           all(PREDICTED not in [x["source"] for x in e["rows"]] for e in r1["experiments"].values())
           and set(r1["predicted_k562_cellgemma"]) <= {"start", "final"}
           and "T" in r1["predicted_k562_cellgemma"]["start"])
    print(f"\nAUTORESEARCH SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        i = sys.argv.index("--run")
        sys.exit(run(sys.argv[i + 1], int(sys.argv[i + 2]) if len(sys.argv) > i + 2 else 6))
    print(__doc__)
