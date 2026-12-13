#!/usr/bin/env python3
"""Jurkat control "cells" for CellGemma prompts: the recipe of sim/hepg2_controls.py on a Jurkat sample.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

The model directory ships no Jurkat control. This script calls the builder of sim/hepg2_controls.py
unchanged (non-targeting cells of one gem group, raw 10x counts of GEO GSE264667, nearest-neighbour
triplets in 50-PC space, summed counts scaled to 12,142, log1p) and only renames the result for the
jurkat decoder. The limits written in that file hold here too.

    python3 -I -B sim/jurkat_controls.py --selftest
    uv run --no-project --with numpy --with h5py --with scipy python -I -B sim/jurkat_controls.py \\
        build LABELS.h5ad RAW_DIR SAMPLE BATCH CONTROLS_SAMPLE.json OUT.json HGNC_COMPLETE_SET.txt
"""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import hepg2_controls as hc  # noqa: E402

LINE, NAME = "jurkat", "Jurkat"
LABELS = "scPerturb NadigOConner2024_jurkat.h5ad (Zenodo 13350497, CC BY 4.0): perturbation == control"


def relabel(doc: dict, sample: str) -> dict:
    """The document written by hc.build, keyed and named for the Jurkat line. No value changes."""
    body = doc["hepg2"]
    cells = [{**c, "cell_id": f"{LINE}_{sample}_ctrl_pb{m}"} for m, c in enumerate(body["cells"])]
    prov = {**doc["provenance"], "labels": LABELS,
            "built_by": "sim/jurkat_controls.py, calling the builder of sim/hepg2_controls.py unchanged"}
    return {LINE: {"cell_line": NAME, "genes": body["genes"], "cells": cells}, "provenance": prov}


def build(labels_h5ad, raw_dir, sample, batch, controls_sample, out, hgnc_path):
    part = out + ".part"
    info = hc.build(labels_h5ad, raw_dir, sample, batch, controls_sample, part, hgnc_path)
    with open(part) as fh:
        doc = relabel(json.load(fh), sample)
    with open(out, "w") as fh:
        json.dump(doc, fh)
    os.remove(part)
    info.update(labels=LABELS, out_sha256=hc.sha256(out), built_by=doc["provenance"]["built_by"])
    return info


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    src = {"hepg2": {"cell_line": "HepG2", "genes": ["A", "B", "C"],
                     "cells": [{"cell_id": "hepg2_s_ctrl_pb0", "members": ["x", "y", "z"], "raw_counts_total": 30.0,
                                "expression": [0.5, 0.0, 2.25]},
                               {"cell_id": "hepg2_s_ctrl_pb1", "members": ["u", "v", "w"], "raw_counts_total": 12.0,
                                "expression": [1.5, 1.0, 0.0]}]},
           "provenance": {"labels": "the HepG2 file", "batch": 11, "k": 3, "scale": hc.S}}
    keep = json.dumps(src, sort_keys=True)
    out = relabel(src, "jurkat_1")
    ck("the document is keyed for the jurkat decoder and names the Jurkat line and its labels file",
       list(out) == [LINE, "provenance"] and out[LINE]["cell_line"] == NAME
       and out["provenance"]["labels"] == LABELS and "hepg2" not in out, out)
    ck("genes, members, totals and expression values are unchanged, in the same order",
       out[LINE]["genes"] == ["A", "B", "C"]
       and [(c["members"], c["raw_counts_total"], c["expression"]) for c in out[LINE]["cells"]]
       == [(c["members"], c["raw_counts_total"], c["expression"]) for c in src["hepg2"]["cells"]])
    ck("cell ids carry the line and the sample; other provenance fields are kept; the input is not modified",
       [c["cell_id"] for c in out[LINE]["cells"]] == ["jurkat_jurkat_1_ctrl_pb0", "jurkat_jurkat_1_ctrl_pb1"]
       and out["provenance"]["batch"] == 11 and out["provenance"]["scale"] == hc.S
       and json.dumps(src, sort_keys=True) == keep)
    print(f"\nJURKAT CONTROLS SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["build"]:
        print(json.dumps(build(*a[1:8]), indent=1))
        sys.exit(0)
    print(__doc__)
