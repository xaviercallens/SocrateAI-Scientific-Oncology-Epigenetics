#!/usr/bin/env python3
"""RP1: the Birla et al. (PNAS 2026) RNA-seq replayed with a negative-binomial test of the DESeq2 type (pydeseq2), as powerful as the
usual one behind a volcano plot, on the authors' public counts (GEO GSE320009).

Written 2026-12-13 by a language model (Claude). Not human-checked. Rule: protocol/MAIT-NB-REPLAY-PREREG.md, committed with this script
before the run. One run, one analysis. Needs numpy, pandas, pydeseq2 (scratch venv; version printed in the output).
    python sim/mait_nb_replay.py --selftest
    python sim/mait_nb_replay.py --run COUNTS.txt.gz --out RESULT.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402

COUNTS_SHA = "c71c5c6b397a00f94c29fd986e620a246efd9d92154d40ac98b19c5ac96cd1c3"
GROUPS = {"ctl": [1, 2, 3], "ru": [4, 5, 6], "ef": [7, 8, 9], "ef_ru": [10, 11, 12], "ec": [13, 14, 15], "ec_ru": [16, 17, 18]}
PADJ, LFC = 0.01, 1.5          # thresholds of the paper's Fig. 4A legend ("adjusted P-value < 0.01 and |LFC| > 1.5")
MIN_REPRODUCED = 10            # rule R1: >= 10 genes = the volcano is reproduced; 1-9 partial; 0 not reproduced
MR1_EQUIV, MR1_P = 0.585, 0.05  # rule R2 (same bounds as the first replay)


def load(path):
    import gzip
    with gzip.open(path, "rt") as fh:
        head = fh.readline().rstrip("\n").split("\t")
        ix = {h: i for i, h in enumerate(head)}
        names, mat = [], []
        for ln in fh:
            f = ln.rstrip("\n").split("\t")
            names.append(f[ix["gene_name"]])
            mat.append([int(round(float(f[ix[f"A{k}"]]))) for k in range(1, 19)])
    return names, np.array(mat, dtype=np.int64)


def deseq(counts, names, groups, a, b):
    """Full design on all 18 samples (~condition), Wald test a vs b. Rows with all zeros dropped. Returns a DataFrame."""
    import pandas as pd
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    keep = counts.sum(axis=1) > 0
    ids = [f"g{i}" for i in np.where(keep)[0]]
    cols = [f"A{k}" for g in groups for k in groups[g]]
    order = [k - 1 for g in groups for k in groups[g]]
    df = pd.DataFrame(counts[keep][:, order].T, index=cols, columns=ids)
    meta = pd.DataFrame({"condition": [g for g in groups for _ in groups[g]]}, index=cols)
    dds = DeseqDataSet(counts=df, metadata=meta, design="~condition", quiet=True)
    dds.deseq2()
    st = DeseqStats(dds, contrast=["condition", a, b], quiet=True)
    st.summary()
    r = st.results_df.copy()
    r["gene_name"] = [names[int(i[1:])] for i in r.index]
    return r


def call(r):
    up = r[(r.padj < PADJ) & (r.log2FoldChange > LFC)]
    dn = r[(r.padj < PADJ) & (r.log2FoldChange < -LFC)]
    return up, dn


def verdict_r1(n):
    return "REPRODUCED" if n >= MIN_REPRODUCED else ("PARTIAL" if n >= 1 else "NOT_REPRODUCED")


def verdict_r2(lfc, padj):
    return "CONFIRMED" if (abs(lfc) < MR1_EQUIV and (padj != padj or padj > MR1_P)) else "NOT_CONFIRMED"


def run(path, out):
    import pydeseq2
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if sha != COUNTS_SHA:
        raise SystemExit(f"count file differs: {sha}")
    names, counts = load(path)
    r = deseq(counts, names, GROUPS, "ef_ru", "ru")
    up, dn = call(r)
    mr1 = r[r.gene_name == "MR1"].iloc[0]
    five = r[r.gene_name.isin(["DEPP1", "MT1G", "BBS12", "FICD", "HILPDA"])]
    res = {"written_by": "a language model (Claude), not human-checked", "pydeseq2": pydeseq2.__version__, "counts_sha256": sha,
           "contrast": "E. faecalis + 5-A-RU (A10-12) vs 5-A-RU (A4-6), design ~condition on all 18 samples",
           "genes_tested": int(r.padj.notna().sum()), "genes_in_model": int(len(r)),
           "R1_n_genes_padj_lt_0.01_abs_lfc_gt_1.5": {"up": int(len(up)), "down": int(len(dn)), "total": int(len(up) + len(dn)),
                                                      "verdict": verdict_r1(len(up) + len(dn))},
           "R1_genes_up": sorted(up.gene_name.tolist())[:200], "R1_genes_down": sorted(dn.gene_name.tolist())[:200],
           "R2_MR1": {"log2FoldChange": float(mr1.log2FoldChange), "lfcSE": float(mr1.lfcSE), "pvalue": float(mr1.pvalue),
                      "padj": float(mr1.padj), "verdict": verdict_r2(float(mr1.log2FoldChange), float(mr1.padj))},
           "descriptive_padj_lt_0.05": int((r.padj < 0.05).sum()),
           "descriptive_five_genes_in_this_contrast": {g: round(float(x), 3) for g, x in zip(five.gene_name, five.log2FoldChange)}}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k.startswith(("R1_n", "R2", "genes", "pydeseq2", "descriptive_padj"))}, indent=1))
    return 0


def selftest():
    rng = np.random.default_rng(7)
    g, mu = 2000, rng.lognormal(5, 1.5, 2000)
    names = [f"G{i}" for i in range(g)]
    names[5] = "MR1"
    counts = np.zeros((g, 18), dtype=np.int64)
    disp = 0.05
    for j in range(18):
        m = mu.copy()
        if j in (9, 10, 11):           # ef_ru: 60 planted genes x 8 (log2 3)
            m[100:160] *= 8
        p = 1 / (1 + m * disp)
        counts[:, j] = rng.negative_binomial(1 / disp, p)
    r = deseq(counts, names, GROUPS, "ef_ru", "ru")
    up, dn = call(r)
    hit = set(up.index) & {f"g{i}" for i in range(100, 160)}
    c1 = len(hit) >= 50 and len(dn) <= 2
    r0 = deseq(counts, names, GROUPS, "ec", "ctl")
    u0, d0 = call(r0)
    c2 = len(u0) + len(d0) <= 2
    c3 = verdict_r1(10) == "REPRODUCED" and verdict_r1(3) == "PARTIAL" and verdict_r1(0) == "NOT_REPRODUCED"
    c4 = verdict_r2(0.1, 0.8) == "CONFIRMED" and verdict_r2(-0.45, 0.2) == "CONFIRMED" and verdict_r2(-0.7, 0.3) == "NOT_CONFIRMED" and verdict_r2(0.1, 0.01) == "NOT_CONFIRMED"
    for n_, ok in (("planted 60 genes x8 recovered (>= 50), few false downs", c1), ("no-effect contrast stays quiet (<= 2 calls)", c2),
                   ("R1 verdict bands", c3), ("R2 verdict needs small effect AND padj > 0.05", c4)):
        print("PASS" if ok else "FAIL", n_)
    print(f"\nNB REPLAY SELF-TEST: {sum((c1, c2, c3, c4))}/4 pass  (recovered {len(hit)}/60; null calls {len(u0) + len(d0)})")
    return 0 if all((c1, c2, c3, c4)) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
