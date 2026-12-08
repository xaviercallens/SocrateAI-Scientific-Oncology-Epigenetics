#!/usr/bin/env python3
"""OrgaCell x CellGemma loop 6: one more look, on a spleen section kept in reserve, at two
observations of loop 5.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.
Engine: sim/orgacell_tissue_match.py; steps and checkpoints: sim/orgacell_modules_run.py.

Sections MPN3, MPN5, MPN6 (used in loop 5) and MPN7 (never read). Only the ordered pairs that
include MPN7 are used, so every cell is fitted on, or scored on, the fresh section.

Two primary lines, Bonferroni 0.05 / 2:
  k562_cellgemma, plain baseline          (loop 5: p = 0.035, one uncorrected secondary test)
  jurkat_obs, Hallmark scores in baseline (loop 5: p = 0.010, one of three gated tests)

    python3 -I -B sim/orgacell_reserve_run.py --selftest
    python3 -I -B sim/orgacell_reserve_run.py --run OUT_DIR [workers, default 6]
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgacell_tissue_match as tm  # noqa: E402
import orgacell_tissue_match_run as tr  # noqa: E402
import orgacell_modules_run as mr  # noqa: E402

TISSUE = "spleen_mpn_reserve"
FRESH = "GSM9750817_MPN7"
TISSUES = {TISSUE: {"dir": "/mnt/disks/disk-socrateai-local-1/spatial_spleen_gse332563_fresh",
                    "sections": ["GSM9750813_MPN3", "GSM9750815_MPN5", "GSM9750816_MPN6", FRESH],
                    "pairs": [[0, 3], [1, 3], [2, 3], [3, 0], [3, 1], [3, 2]]}}
PRIMARY = (("k562_cellgemma", "plain"), ("jurkat_obs", "modules"))
PLAN = {TISSUE: list(PRIMARY) + [("jurkat_obs", "plain")]}
ALPHA_PRIMARY = 0.05 / len(PRIMARY)
NAMES = {"k562_cellgemma|plain": "CellGemma's predicted K562 signatures carry gene-specific information "
                                 "in myelofibrosis spleen",
         "jurkat_obs|modules": "measured Jurkat signatures carry information beyond the Hallmark modules "
                               "in myelofibrosis spleen"}


def readings(table, gains, fresh=FRESH):
    """table["source|baseline"] = step record; gains[key] = cells x (1 + copies)."""
    out = {"alpha_primary": ALPHA_PRIMARY, "primary": {}, "by_direction": {}}
    for s, b in PRIMARY:
        key = f"{s}|{b}"
        v = table[key]["summary"]
        ok = bool(v["p_perm"] <= ALPHA_PRIMARY)
        out["primary"][key] = {"p_perm": v["p_perm"], "z": v["z"], "lead": mr.lead(v), "pass": ok,
                               "reading": ("confirmed on the fresh section: " if ok else "not confirmed: no evidence that ")
                               + NAMES[key]}
    for key, rec in table.items():
        G = np.asarray(gains[key], float)
        to_fresh = np.array([c.endswith("->" + fresh) for c in rec["cells"]])
        out["by_direction"][key] = {}
        for name, sel in (("fresh section scored", to_fresh), ("fresh section fitted", ~to_fresh)):
            m = G[sel].mean(0)
            out["by_direction"][key][name] = {"cells": int(sel.sum()), "lead": float(m[0] - m[1:].mean()),
                                              "copies_at_or_above": int((m[1:] >= m[0]).sum())}
    n = sum(v["pass"] for v in out["primary"].values())
    out["headline"] = f"{n} of {len(PRIMARY)} primary lines confirmed at p <= {ALPHA_PRIMARY:.3f} on the reserve section"
    return out


def run(out_dir, workers=6, tissues=None, plan=None, **kw):
    tissues, plan = tissues or TISSUES, plan or PLAN
    res = mr.run(out_dir, workers=workers, tissues=tissues, plan=plan, **kw)
    with np.load(res["intermediate_npz"]) as z:
        gains = {k.split("|", 2)[2]: z[k] for k in z.files}
    res["readings"] = readings(res["table"][TISSUE], gains, fresh=tissues[TISSUE]["sections"][-1])
    res["label"] = "loop 6, reserve section; " + res["label"]
    with open(os.path.join(out_dir, "reserve_result.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    return res


def selftest() -> int:
    import gzip
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    pr = TISSUES[TISSUE]["pairs"]
    ck("pairs: every one includes the fresh section, three in each direction; primary steps come first",
       all(3 in p for p in pr) and sorted(map(tuple, pr)) == [(0, 3), (1, 3), (2, 3), (3, 0), (3, 1), (3, 2)]
       and TISSUES[TISSUE]["sections"][3] == FRESH and PLAN[TISSUE][:2] == list(PRIMARY))

    def rec(p, cells, z=1.0, real=0.02, null=0.01):
        return {"summary": {"p_perm": p, "z": z, "mean_gain_real": real, "mean_gain_null_mean": null}, "cells": cells}

    cells = ["A:S0->F", "B:S0->F", "A:F->S0", "B:F->S0"]
    G = np.array([[0.04, 0.0, 0.0], [0.02, 0.0, 0.0], [0.0, 0.01, 0.03], [0.0, 0.01, 0.03]])
    tab = {"k562_cellgemma|plain": rec(0.025, cells), "jurkat_obs|modules": rec(0.03, cells),
           "jurkat_obs|plain": rec(0.5, cells)}
    rd = readings(tab, {k: G for k in tab}, fresh="F")
    ck("primary: p = 0.025 passes the corrected threshold, p = 0.03 does not; each line has its named reading",
       rd["primary"]["k562_cellgemma|plain"]["pass"] is True and rd["primary"]["jurkat_obs|modules"]["pass"] is False
       and rd["primary"]["k562_cellgemma|plain"]["reading"].startswith("confirmed")
       and rd["primary"]["jurkat_obs|modules"]["reading"].startswith("not confirmed")
       and rd["headline"].startswith("1 of 2") and abs(rd["primary"]["jurkat_obs|modules"]["lead"] - 0.01) < 1e-12, rd)
    d = rd["by_direction"]["k562_cellgemma|plain"]
    ck("by direction: cells are split by whether the fresh section is scored or fitted",
       d["fresh section scored"] == {"cells": 2, "lead": 0.03, "copies_at_or_above": 0}
       and d["fresh section fitted"]["cells"] == 2 and abs(d["fresh section fitted"]["lead"] + 0.02) < 1e-12
       and d["fresh section fitted"]["copies_at_or_above"] == 2, d)

    r = np.random.default_rng(0)
    ng, nk = 120, 6
    genes = [f"G{i}" for i in range(ng)]
    Wt = r.normal(size=(nk, ng))
    with tempfile.TemporaryDirectory() as td:
        def write(prefix, seed):
            q = np.random.default_rng(seed)
            n = 150
            lam = np.abs(q.normal(3.0, 1.0, size=(n, ng)))
            prog = tm.b1.zscore(np.log1p(lam))[:, 20:] @ Wt[0, 20:]
            lam[:, :3] = np.exp(1.5 + 0.9 * tm.b1.zscore(prog[:, None])) * [3.0, 4.0, 5.0]
            C = q.poisson(lam * 6)
            rows, cols = np.nonzero(C.T)
            with gzip.open(os.path.join(td, f"{prefix}_matrix.mtx.gz"), "wt") as fh:
                fh.write(f"%%MatrixMarket matrix coordinate integer general\n{ng} {n} {len(rows)}\n")
                fh.write("".join(f"{i + 1} {j + 1} {C[j, i]}\n" for i, j in zip(rows, cols)))
            with gzip.open(os.path.join(td, f"{prefix}_features.tsv.gz"), "wt") as fh:
                fh.write("".join(f"E{i}\t{g}\tGene Expression\n" for i, g in enumerate(genes)))
            with gzip.open(os.path.join(td, f"{prefix}_barcodes.tsv.gz"), "wt") as fh:
                fh.write("".join(f"b{j}\n" for j in range(n)))
            with gzip.open(os.path.join(td, f"{prefix}_tissue_positions.csv.gz"), "wt") as fh:
                fh.write("".join(f"b{j},1,{j // 15},{j % 15},0,0\n" for j in range(n)))
        for i, pre in enumerate(("S0", "S1", "S2", "S3")):
            write(pre, 10 + i)
        sig = os.path.join(td, "sigs.npz")
        np.savez(sig, genes=np.array(genes), symbols=np.array([f"KD{i}" for i in range(nk)]),
                 W_k562_obs=r.normal(size=(nk, ng)), W_hepg2_obs=r.normal(size=(nk, ng)),
                 W_jurkat_obs=r.normal(size=(nk, ng)), W_k562_cellgemma=Wt)
        gmt = os.path.join(td, "m.gmt")
        with open(gmt, "w") as fh:
            for i in range(3):
                fh.write(f"MOD{i}\turl\t" + "\t".join(f"G{j}" for j in range(30 + 25 * i, 60 + 25 * i)) + "\n")
        tissues = {TISSUE: {"dir": td, "sections": ["S0", "S1", "S2", "S3"], "pairs": pr}}
        seen, orig = [], tm.run_tissue

        def spy(*a, **k):
            seen.append((list(a[1])[0], k.get("extra_baseline") is not None, k.get("pairs")))
            return orig(*a, **k)

        tm.run_tissue = spy
        try:
            res = run(os.path.join(td, "out"), workers=1, tissues=tissues, sigs=sig, sigs_sha=None, gmt=gmt,
                      gmt_sha=None, n_random=19, k_targets=3)
        finally:
            tm.run_tissue = orig
        ck("three steps, each on the six chosen pairs; module scores join the baseline for the Jurkat line only",
           [(s, m) for s, m, _ in seen] == [("k562_cellgemma", False), ("jurkat_obs", True), ("jurkat_obs", False)]
           and all(p == [tuple(x) for x in pr] for _, _, p in seen), seen)
        row = res["table"][TISSUE]
        rd = res["readings"]
        ck("18 cells, all with the fresh section; the planted set tops its 19 copies (p = 1/20, above 0.025)",
           row["k562_cellgemma|plain"]["summary"]["n_cells"] == 18
           and all("S3" in c.split(":")[1] for c in row["k562_cellgemma|plain"]["cells"])
           and rd["primary"]["k562_cellgemma|plain"]["p_perm"] == 0.05
           and rd["primary"]["k562_cellgemma|plain"]["pass"] is False
           and rd["by_direction"]["k562_cellgemma|plain"]["fresh section scored"]["cells"] == 9, rd["primary"])
        ck("result file written with the readings; checkpoint design records the chosen pairs",
           json.load(open(os.path.join(td, "out", "reserve_result.json")))["readings"]["headline"] == rd["headline"]
           and res["meta"]["pairs"] == {TISSUE: pr})
    print(f"\nRESERVE RUN SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["--run"]:
        out = run(a[1], workers=int(a[2]) if len(a) > 2 else 6)
        print(json.dumps(out["readings"], indent=1))
        sys.exit(0)
    print(__doc__)
