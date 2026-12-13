#!/usr/bin/env python3
"""Second analysis (named as such) of the CD4+ decoder comparison: genes restricted to those every decoder knows.

Written 2026-12-13 by a language model (Claude). Not human-checked. Rule: protocol/CELLGEMMA-GUARD-REPLAY-PREREG.md, P2, as
amended in protocol/AMENDMENTS.md (2026-12-13, "decoder comparison on the common genes"), committed before this run.
Why a second analysis: the first (sim/cellgemma_guard_replay.py) stopped for parse/tisch/vcc with a KeyError before any value
was computed for them: their mean-delta tables lack some genes of the CD4+ control list (e.g. OR4F5). The decoders themselves are
gene-agnostic (inputs: up/down flag, rank, counts, task, baseline value), so only the mean-delta table depends on the gene.
Change: every decoder, jurkat included, is scored on the same gene list = CD4+ control genes present in ALL FOUR mean-delta tables.
Same guard, same w (0.1), same goal, same bootstrap. One run.
    CELLGEMMA_DIR=... CD4_BULK=... CD4_CONTROLS=... python3 -B sim/cellgemma_decoder_replay.py --out-dir D --result F \
        --expect-bulk-sha S --expect-controls-sha S
    python3 -B sim/cellgemma_decoder_replay.py --selftest
"""
from __future__ import annotations

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402

import cellgemma_guard_replay as gr  # noqa: E402
import cellgemma_length_guard as lg  # noqa: E402


def restrict(ctl, keep_genes):
    """Control block (genes, cells[expression]) restricted to keep_genes, order of the original list."""
    up = [g.upper() for g in ctl["genes"]]
    idx = [i for i, g in enumerate(up) if g in keep_genes]
    return {**ctl, "genes": [ctl["genes"][i] for i in idx],
            "cells": [{**c, "expression": [c["expression"][i] for i in idx]} for c in ctl["cells"]]}, len(idx), len(up)


def common_genes(model_dir, names):
    sets = []
    for nm in names:
        with open(os.path.join(model_dir, "decoders", nm, "mean_delta_global.json")) as fh:
            sets.append({k.upper() for k in json.load(fh)})
    return set.intersection(*sets)


def analyse(model_dir, out_dir):
    bl, jc, obs, v, n, runner, sp = gr._setup()
    import t4_cellgemma_cd4 as cd
    runner.MODEL_DIR = model_dir
    cd.check_pins()
    _, kg = n.load_inputs(model_dir)
    common = common_genes(model_dir, gr.CD4_DECODERS)
    ctl, n_kept, n_all = restrict(cd.load_controls()["jurkat"], common)
    bulk = cd.load_bulk(cd.paths()[0])
    ev, bank, _ = cd.split(kg, bulk)
    rows, ctx, identity = cd.load_all(model_dir)
    texts = gr._texts(rows, out_dir, identity, ctx, n, lambda r: (r["symbol"], r["repeat"]))
    per = {}
    for name in gr.CD4_DECODERS:
        jc.DEC = name
        x = jc.cell_ctx(model_dir, {name: ctl}, 0)
        cells = np.array([c["expression"] for c in ctl["cells"]], dtype=np.float64)
        o = sp.observed_deltas(bulk, x["genes"], cells, "anchored")
        keep, deltas = o["keep"], o["deltas"]
        dec, _m = runner.load_decoder(name)
        vocab = set(x["genes"])
        bank_use = [g for g in bank if g in deltas]
        use = [g for g in ev if g in deltas and all((g, k) in texts for k in cd.REPEATS)]
        ref = np.mean([deltas[g] for g in bank_use], axis=0)
        cr = np.repeat(cells[[0]], len(cd.REPEATS), axis=0)
        gu, nfall = [], 0
        for g in use:
            tt = [texts[(g, k)] for k in cd.REPEATS]
            res = np.stack([runner.reconstruct(v.truncate(t, vocab)[0], x["genes"], x["ctrl"], x["baseline"], dec)[1].astype(np.float64) for t in tt])
            m, k_ = gr.guarded_model(res, lg.valid_mask(tt, vocab), cr, x["md"], keep, ref, sp.predicted_delta)
            nfall += (k_ == 0)
            gu.append(m)
        truth = np.stack([deltas[g] for g in use])
        per[name] = {"use": use, "d": bl.gains(np.stack(gu), ref, truth, bl.W), "fall": int(nfall)}
    out = {"label": "SECOND analysis (named): CD4+ decoder comparison on the genes known to all four decoders, guard on; stored decodes; "
                    "registered FAIL of the original CD4+ test unchanged",
           "genes_common_to_decoders": n_kept, "genes_in_control_list": n_all, "w": bl.W, "goal": gr.GOAL,
           "decoders": {nm: {"n": len(p["use"]), "guarded": obs.boot_ci(p["d"]), "knockdowns_all_decodes_invalid": p["fall"]} for nm, p in per.items()}}
    j = per["jurkat"]
    for nm in ("parse", "tisch", "vcc"):
        if per[nm]["use"] == j["use"]:
            b = obs.boot_ci(per[nm]["d"] - j["d"])
            out[f"P2_{nm}_minus_jurkat"] = {**b, "verdict": gr.verdict(b), "primary": nm == "parse"}
        else:
            out[f"P2_{nm}_minus_jurkat"] = {"error": "different knockdown sets"}
    return out


def selftest():
    ctl = {"genes": ["a", "B", "c"], "cells": [{"expression": [1, 2, 3]}, {"expression": [4, 5, 6]}]}
    r, k, t = restrict(ctl, {"A", "C"})
    ok = r["genes"] == ["a", "c"] and r["cells"][1]["expression"] == [4, 6] and (k, t) == (2, 3) and ctl["genes"] == ["a", "B", "c"]
    print("PASS" if ok else "FAIL", "restrict keeps order, matches case-insensitively, leaves the input untouched")
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    for a in ("--out-dir", "--result", "--expect-bulk-sha", "--expect-controls-sha"):
        ap.add_argument(a)
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not all((a.out_dir, a.result, a.expect_bulk_sha, a.expect_controls_sha)):
        ap.error("all of --out-dir --result --expect-bulk-sha --expect-controls-sha are required")
    import t4_cellgemma_cd4 as cd
    cd.EXPECT["bulk"], cd.EXPECT["controls"] = a.expect_bulk_sha, a.expect_controls_sha
    res = analyse(os.environ["CELLGEMMA_DIR"], a.out_dir)
    with open(a.result, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print("done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
