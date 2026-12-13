#!/usr/bin/env python3
"""HepG2 control "cells" for CellGemma prompts, built from public raw counts (GEO GSE264667).

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.

Why: the model directory ships control cells for K562 and Tahoe only. The hepg2 decoder needs a
HepG2 control over the same 18,238 genes. The bundled K562 controls are sums of raw counts scaled
to 12,142 and log1p-transformed (checked: every bundled K562 control sums to 12,142.0 after expm1,
and its values are multiples of one unit). The technical report says they are micro-pseudobulks of
k = 3 cells from one condition, grouped by balanced k-means in 50-PC space.

What this script does (an approximation of that recipe, stated as such):
  - takes the non-targeting control cells of ONE gem group (batch-matched), labels from the
    scPerturb copy of Nadig 2025 (Zenodo 13350497), counts from the raw 10x matrix of that gem
    group in GSE264667_RAW.tar (all genes, not the filtered 9,624);
  - groups them in triplets of nearest neighbours in 50-PC space (greedy, in barcode order), which
    is not the report's balanced k-means with linear sum assignment;
  - sums raw counts per triplet over the decoder genes, scales to 12,142, takes log1p.
The raw matrix uses older gene names (H3F3A for H3-3A, ...). A decoder symbol absent from the raw
names is matched through its Ensembl id in the HGNC table (public, CC0), unless the raw row's own
name is another decoder gene. Symbols still absent stay at zero; their number is reported.

    python3 -I -B sim/hepg2_controls.py --selftest
    python3 -I -B sim/hepg2_controls.py offsets FILELIST.txt hepg2_1        # byte ranges inside the tar
    uv run --no-project --with numpy --with h5py --with scipy python -I -B sim/hepg2_controls.py \\
        build LABELS.h5ad RAW_DIR SAMPLE BATCH CONTROLS_SAMPLE.json OUT.json HGNC_COMPLETE_SET.txt
"""
from __future__ import annotations

import gzip
import hashlib
import json
import os
import sys

import numpy as np

S = 12142.0
K = 3
N_PC = 50


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def tar_offsets(filelist_lines):
    """Data byte range [start, end) of each member of a plain tar, from GEO's file list (name, size)."""
    off, out = 0, {}
    for line in filelist_lines:
        p = line.rstrip("\n").split("\t")
        if p[0] != "File":
            continue
        size = int(p[3])
        out[p[1]] = (off + 512, off + 512 + size)
        off += 512 + ((size + 511) // 512) * 512
    return out


def triplets(pcs, k=K):
    """Greedy groups: the first free cell and its k-1 nearest free neighbours; leftovers dropped."""
    n = len(pcs)
    free = np.ones(n, bool)
    groups = []
    while free.sum() >= k:
        i = int(np.flatnonzero(free)[0])
        free[i] = False
        d = ((pcs - pcs[i]) ** 2).sum(1)
        d[~free] = np.inf
        nb = np.lexsort((np.arange(n), d))[:k - 1]
        free[nb] = False
        groups.append([i] + [int(j) for j in nb])
    return groups


def principal_components(counts, n_pc=N_PC):
    tot = counts.sum(1, keepdims=True)
    Y = np.log1p(counts * (1e4 / np.maximum(tot, 1.0)))
    Y = Y - Y.mean(0)
    U, s, _ = np.linalg.svd(Y, full_matrices=False)
    d = min(n_pc, len(counts) - 1)
    return U[:, :d] * s[:d]


def pseudobulk(counts, group):
    c = counts[group].sum(0)
    return np.log1p(c * (S / c.sum()))


def renamed_rows(dec_genes, feats, hgnc):
    """{decoder symbol: raw row} for decoder symbols absent from the raw names, through the Ensembl id.

    feats: raw rows [ensembl id, symbol, type]. hgnc: {current symbol (upper): ensembl id}.
    A raw row whose own symbol is a decoder gene is never reused."""
    dec = set(dec_genes)
    raw_sym = {f[1].upper() for f in feats if len(f) < 3 or f[2] == "Gene Expression"}
    by_id = {f[0]: j for j, f in enumerate(feats) if len(f) < 3 or f[2] == "Gene Expression"}
    out = {}
    for g in dec_genes:
        j = by_id.get(hgnc.get(g, ""))
        if g not in raw_sym and j is not None and feats[j][1].upper() not in dec:
            out[g] = j
    return out


def read_hgnc(path):
    import csv
    with open(path, newline="") as fh:
        return {r["symbol"].upper(): r["ensembl_gene_id"] for r in csv.DictReader(fh, delimiter="\t")
                if r["ensembl_gene_id"]}


def build(labels_h5ad, raw_dir, sample, batch, controls_sample, out, hgnc_path):
    import h5py
    import scipy.io

    batch = int(batch)
    with open(controls_sample) as fh:
        dec_genes = [g.upper() for g in json.load(fh)["k562"]["genes"]]
    with h5py.File(labels_h5ad, "r") as f:
        obs = f["obs"]
        bc = obs["cell_barcode"][:].astype(str)
        cats = obs["perturbation"]["categories"][:].astype(str)
        pert = cats[obs["perturbation"]["codes"][:]]
        b = obs["batch"][:]
    in_batch = b == batch
    ctrl = sorted(x.rsplit("-", 1)[0] for x in bc[in_batch & (pert == "control")])
    all_batch = set(x.rsplit("-", 1)[0] for x in bc[in_batch])
    if any(int(x.rsplit("-", 1)[1]) != batch for x in bc[in_batch]):
        raise ValueError("barcode suffix and batch disagree")

    def op(name):
        return gzip.open(os.path.join(raw_dir, f"{sample}_{name}.gz"), "rt")

    with op("barcodes.tsv") as fh:
        raw_bc = [l.strip().rsplit("-", 1)[0] for l in fh]
    with op("features.tsv") as fh:
        feats = [l.rstrip("\n").split("\t") for l in fh]
    frac = len(all_batch & set(raw_bc)) / len(all_batch)
    if frac < 0.99:
        raise ValueError(f"only {frac:.3f} of the batch's labelled cells are in sample {sample}: wrong sample")
    missing = [x for x in ctrl if x not in set(raw_bc)]
    if missing:
        raise ValueError(f"{len(missing)} control barcodes are not in the raw sample")
    with gzip.open(os.path.join(raw_dir, f"{sample}_matrix.mtx.gz")) as fh:
        M = scipy.io.mmread(fh).tocsc()                        # genes x cells
    if M.shape != (len(feats), len(raw_bc)):
        raise ValueError("matrix shape does not match features x barcodes")
    pos = {x: j for j, x in enumerate(raw_bc)}
    C = np.asarray(M[:, [pos[x] for x in ctrl]].todense(), np.float64).T      # control cells x genes
    if (C != np.round(C)).any() or (C < 0).any():
        raise ValueError("raw matrix is not integer counts")
    sym = [f[1].upper() for f in feats]
    is_gene = np.array([len(f) < 3 or f[2] == "Gene Expression" for f in feats])
    col = {}
    for j, g in enumerate(sym):                                # duplicate symbols: counts are summed
        if is_gene[j]:
            col.setdefault(g, []).append(j)
    renamed = renamed_rows(dec_genes, feats, read_hgnc(hgnc_path))
    D = np.zeros((len(ctrl), len(dec_genes)))
    absent = []
    for i, g in enumerate(dec_genes):
        if g in col:
            D[:, i] = C[:, col[g]].sum(1)
        elif g in renamed:
            D[:, i] = C[:, renamed[g]]
        else:
            absent.append(g)
    groups = triplets(principal_components(D))
    cells = [{"cell_id": f"hepg2_{sample}_ctrl_pb{m}", "members": [ctrl[i] for i in g],
              "raw_counts_total": float(D[g].sum()),
              "expression": [float(x) for x in pseudobulk(D, g)]} for m, g in enumerate(groups)]
    doc = {"hepg2": {"cell_line": "HepG2", "genes": dec_genes, "cells": cells},
           "provenance": {
               "counts": f"GEO GSE264667_RAW.tar, sample {sample} (raw 10x matrix, all genes)",
               "labels": "scPerturb NadigOConner2024_hepg2.h5ad (Zenodo 13350497, CC BY 4.0): perturbation == control",
               "labels_sha256": sha256(labels_h5ad),
               "raw_sha256": {n: sha256(os.path.join(raw_dir, f"{sample}_{n}.gz"))
                              for n in ("barcodes.tsv", "features.tsv", "matrix.mtx")},
               "batch": batch, "batch_cells_found_in_sample": frac, "control_cells": len(ctrl),
               "pseudobulks": len(cells), "k": K, "scale": S,
               "share_of_all_counts_on_decoder_genes": float(D.sum() / C[:, is_gene].sum()),
               "hgnc_sha256": sha256(hgnc_path), "decoder_genes_matched_by_ensembl_id": len(renamed),
               "decoder_genes_absent_from_raw": len(absent), "absent_examples": absent[:20],
               "recipe_note": "nearest-neighbour triplets in 50-PC space, an approximation of the report's "
                              "balanced k-means"}}
    with open(out, "w") as fh:
        json.dump(doc, fh)
    info = {k: v for k, v in doc["provenance"].items() if k not in ("raw_sha256", "absent_examples")}
    info["nonzero_genes_per_pseudobulk_median"] = float(np.median([(np.array(c["expression"]) > 0).sum() for c in cells]))
    info["out_sha256"] = sha256(out)
    return info


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    import io
    import tarfile
    buf = io.BytesIO()
    payload = {"a_barcodes.tsv.gz": b"x" * 700, "a_matrix.mtx.gz": b"y" * 1024, "b_features.tsv.gz": b"z" * 5}
    with tarfile.open(fileobj=buf, mode="w", format=tarfile.USTAR_FORMAT) as t:
        for name, data in payload.items():
            ti = tarfile.TarInfo(name)
            ti.size = len(data)
            t.addfile(ti, io.BytesIO(data))
    raw = buf.getvalue()
    lines = ["#Archive/File\tName\tTime\tSize\tType", "Archive\tx.tar\t-\t0\tTAR"] + \
            [f"File\t{n}\t-\t{len(d)}\tTSV" for n, d in payload.items()]
    off = tar_offsets(lines)
    ck("tar byte ranges computed from the file list return each member's bytes",
       all(raw[off[n][0]:off[n][1]] == d for n, d in payload.items()))
    r = np.random.default_rng(0)
    centres = np.repeat(r.normal(size=(4, 5)) * 20, 3, axis=0)
    order = r.permutation(12)
    pcs = (centres + r.normal(size=(12, 5)) * 0.1)[order]
    g = triplets(pcs)
    ck("triplets: every cell used once, each triplet is one tight cluster",
       sorted(i for t in g for i in t) == list(range(12))
       and all(len({int(order[i]) // 3 for i in t}) == 1 for t in g), g)
    ck("leftover cells are dropped", len(triplets(pcs[:11])) == 3)
    counts = r.poisson(2.0, size=(9, 40)).astype(float)
    x = pseudobulk(counts, [0, 4, 7])
    lin = np.expm1(x)
    c = counts[[0, 4, 7]].sum(0)
    ck("pseudobulk: summed counts, library exactly 12,142, values are multiples of one unit",
       abs(lin.sum() - S) < 1e-6 and np.allclose(lin, c * S / c.sum()))
    ck("principal components: at most n - 1", principal_components(counts).shape == (9, 8))
    feats = [["E1", "H3F3A", "Gene Expression"], ["E2", "ALB", "Gene Expression"], ["E3", "OLDX", "Gene Expression"],
             ["E4", "TTR", "Gene Expression"], ["E5", "g1", "CRISPR Guide Capture"]]
    rn = renamed_rows(["H3-3A", "ALB", "NEWX", "TTR", "GONE", "FIVE"], feats,
                      {"H3-3A": "E1", "NEWX": "E4", "ALB": "E2", "FIVE": "E5"})
    ck("renamed genes: matched by Ensembl id; never onto a row named as another decoder gene, never a guide row",
       rn == {"H3-3A": 0}, rn)
    print(f"\nHEPG2 CONTROLS SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["offsets"]:
        with open(a[1]) as fh:
            off = tar_offsets(fh)
        for name, (s, e) in off.items():
            if f"_{a[2]}_" in name:
                print(name, s, e - 1)
        sys.exit(0)
    if a[:1] == ["build"]:
        print(json.dumps(build(*a[1:8]), indent=1))
        sys.exit(0)
    print(__doc__)
