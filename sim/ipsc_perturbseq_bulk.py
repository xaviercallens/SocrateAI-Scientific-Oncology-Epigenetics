#!/usr/bin/env python3
"""Bulk builder for the iPSC CRISPRi targeted screen (DRAFT, not registered, not run on the real file).

Written 2026-12-11 by a language model (Claude). Not human-checked.

Source: Figshare 10.6084/m9.figshare.27989294 (Cell Genomics 6(2) 101076, MIT licence), files
  TargetedScreen_RNA-UMI-Counts.csv.gz   dense CSV, one row per gene ("ENSG...:SYMBOL:Gene-Expression"), one column per cell
  TargetedScreen_Cell-Metadata.tsv.gz    Cell_ID, Batch, Guide_Call, Cell_Line
Cell assignment is the authors' own Guide_Call ("SYMBOL_GUIDESEQ", "NonTarget_GUIDESEQ", or "unassigned").

Output (same layout as sim/cd4_perturbseq_bulk.py, read by the run script):
  ipsc_t_bulk.npz       X (targets + reference row x genes, MEAN counts per cell), target, nt, n_cells, ad, genes, h5ad_sha256
  ipsc_t_controls.json  key "ipsc_t": 80 control cells, each the sum of 3 non-targeting cells of ONE batch, decoder genes,
                        scaled to 12142, log1p
  ipsc_t_build.json     counts only

Reference row = mean of ALL non-targeting cells (real controls exist in this screen, unlike the CD4+ set).
Single streaming pass over the gene rows; no expression value is printed. Modes: --selftest, --build.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
import re
import sys
import tempfile

import numpy as np

TARGET_SUM = 12142.0
N_CONTROLS = 80
CELLS_PER_CONTROL = 3
SEED = 20261216
NT_PREFIX = "NonTarget"


def norm_id(cell_id: str) -> str:
    """Metadata ids read 'PC-P1-D3_I1_BARCODE-1', the count file header 'P1_I1_BARCODE-1': same cells, same counts per inlet."""
    return re.sub(r"^PC-(P\d+)-D\d+_", r"\1_", cell_id.strip('"'))


def read_meta(path: str):
    """cell id -> (batch, target or None, is_nt)."""
    op = gzip.open if path.endswith(".gz") else open
    out = {}
    with op(path, "rt") as fh:
        head = fh.readline().rstrip("\n").split("\t")
        ci, bi, gi = head.index("Cell_ID"), head.index("Batch"), head.index("Guide_Call")
        for ln in fh:
            f = ln.rstrip("\n").split("\t")
            g = f[gi]
            if g == "unassigned":
                continue
            if g.startswith(NT_PREFIX + "_"):
                out[norm_id(f[ci])] = (f[bi], None, True)
            else:
                out[norm_id(f[ci])] = (f[bi], g.rsplit("_", 1)[0].upper(), False)
    return out


def symbol(row_label: str) -> str:
    """'ENSG...:SYMBOL:Gene-Expression' (possibly quoted) -> SYMBOL."""
    s = row_label.strip().strip('"')
    p = s.split(":")
    return (p[1] if len(p) >= 3 else s).upper()


def build(rna_path: str, meta_path: str, out_dir: str, decoder_genes: list[str]) -> dict:
    meta = read_meta(meta_path)
    op = gzip.open if rna_path.endswith(".gz") else open
    with op(rna_path, "rt") as fh:
        header = fh.readline().rstrip("\n").split(",")
        cells = [c.strip('"') for c in header[1:]]
        grp = np.full(len(cells), -1, dtype=np.int64)
        tname: dict[str, int] = {}
        for i, c in enumerate(cells):
            m = meta.get(c)
            if m is None:
                continue
            if m[2]:
                grp[i] = 0  # reference row index 0 for now = non-targeting
            else:
                grp[i] = tname.setdefault(m[1], len(tname) + 1)
        T = len(tname) + 1
        matched = int((grp >= 0).sum())
        if matched < 0.98 * len(meta):
            raise SystemExit(f"only {matched} of {len(meta)} assigned metadata cells found in the count file header: ids do not match")
        n_g = np.bincount(grp[grp >= 0], minlength=T).astype(np.float64)
        if n_g[0] == 0:
            raise SystemExit("no non-targeting cell found in the metadata")
        # control cells: groups of 3 non-targeting cells of the same batch, fixed by the seed, chosen before any count is read
        rng = np.random.default_rng(SEED)
        by_batch: dict[str, list[int]] = {}
        for i, c in enumerate(cells):
            m = meta.get(c)
            if m is not None and m[2]:
                by_batch.setdefault(m[0], []).append(i)
        batches = sorted(b for b, v in by_batch.items() if len(v) >= CELLS_PER_CONTROL)
        ctrl_idx = []
        for k in range(N_CONTROLS):
            b = batches[k % len(batches)]
            ctrl_idx.append(rng.choice(by_batch[b], CELLS_PER_CONTROL, replace=False))
        ctrl_idx = np.array(ctrl_idx)  # N_CONTROLS x 3
        sym: list[str] = []
        S, C = [], []
        for ln in fh:
            lab, rest = ln.split(",", 1)
            v = np.fromstring(rest, sep=",", dtype=np.float64)
            if len(v) != len(cells):
                raise SystemExit(f"row {len(sym) + 1}: {len(v)} values for {len(cells)} cells")
            sym.append(symbol(lab))
            ok = grp >= 0
            S.append(np.bincount(grp[ok], weights=v[ok], minlength=T))
            C.append(v[ctrl_idx].sum(axis=1))
            if len(sym) % 2000 == 0:
                print(f"{len(sym)} genes", flush=True)
    S = np.array(S)  # genes x groups
    C = np.array(C)  # genes x controls
    uniq: dict[str, int] = {}
    for g in sym:
        uniq.setdefault(g, len(uniq))
    import scipy.sparse as sp

    P = sp.csr_matrix((np.ones(len(sym)), (np.arange(len(sym)), [uniq[g] for g in sym])), shape=(len(sym), len(uniq)))
    Sm = np.asarray(P.T @ S) / np.maximum(n_g, 1)[None, :]  # mean counts per cell, merged symbols
    Cm = np.asarray(P.T @ C)
    names = ["NON-TARGETING"] + sorted(tname, key=tname.get)
    keep = n_g > 0
    order = [i for i in range(1, T) if keep[i]] + [0]  # reference row last, as in the CD4 file
    X = Sm[:, order].T
    target = np.array([names[i] for i in order])
    nt = np.array([False] * (len(order) - 1) + [True])
    n_cells = n_g[order]
    gl = np.array(list(uniq))
    src = hashlib.sha256(("|".join(sorted(os.path.basename(p) for p in (rna_path, meta_path))) + f"|{SEED}|{N_CONTROLS}").encode()).hexdigest()
    os.makedirs(out_dir, exist_ok=True)
    np.savez_compressed(os.path.join(out_dir, "ipsc_t_bulk.npz"), X=X, target=target, nt=nt, n_cells=n_cells,
                        ad=np.zeros(len(target), dtype=np.int64), genes=gl, h5ad_sha256=np.array(src))
    dg = [g.upper() for g in decoder_genes]
    pos = {g: i for i, g in enumerate(gl)}
    cells_out = []
    for k in range(Cm.shape[1]):
        vec = np.array([Cm[pos[g], k] if g in pos else 0.0 for g in dg])
        if vec.sum() <= 0:
            continue
        cells_out.append({"expression": list(np.log1p(vec * (TARGET_SUM / vec.sum())))})
    with open(os.path.join(out_dir, "ipsc_t_controls.json"), "w") as fh2:
        json.dump({"ipsc_t": {"cell_line": "human iPSC (targeted CRISPRi screen, day 3)", "genes": dg, "cells": cells_out},
                   "provenance": {"source": "figshare 27989294", "seed": SEED,
                                  "recipe": "sum of 3 non-targeting cells of one batch, decoder genes, scaled to 12142, log1p"}}, fh2)
    info = {"cells_in_file": len(cells), "cells_with_call": int((grp >= 0).sum()), "nt_cells": int(n_g[0]),
            "targets_with_cells": int(keep[1:].sum()), "median_cells_per_target": float(np.median(n_g[1:][keep[1:]])),
            "targets_ge_100_cells": int((n_g[1:] >= 100).sum()), "control_cells": len(cells_out), "genes": len(gl),
            "source_sha256": src}
    with open(os.path.join(out_dir, "ipsc_t_build.json"), "w") as fh3:
        json.dump(info, fh3, indent=2)
    print(json.dumps(info, indent=2))
    return info


def selftest() -> int:
    rng = np.random.default_rng(1)
    ng, ncell = 30, 400
    genes = [f"G{i}" for i in range(ng)] + ["G3"]  # one duplicated symbol, merged by sum
    cells = [f"P1_I{1 + i % 4}_{i:06d}-1" for i in range(ncell)]
    mcells = [c.replace("P1_", "PC-P1-D3_", 1) for c in cells]  # metadata spelling
    call = []
    for i in range(ncell):
        call.append("unassigned" if i % 10 == 0 else ("NonTarget_AAAA" if i % 4 == 0 else f"{'ABC'[i % 3]}1_GGGG{i % 2}"))
    batch = [f"TargetedScreen_Pool1_Day3_Inlet{1 + i % 4}" for i in range(ncell)]
    M = rng.poisson(5, size=(ng + 1, ncell)).astype(float)
    M[genes.index("G0")][[i for i in range(ncell) if call[i].startswith("A")]] = 0  # knockdown of G0 ... target 'A1'
    with tempfile.TemporaryDirectory() as d:
        rp, mp, od = os.path.join(d, "r.csv.gz"), os.path.join(d, "m.tsv"), os.path.join(d, "o")
        with gzip.open(rp, "wt") as fh:
            fh.write("," + ",".join(f'"{c}"' for c in cells) + "\n")
            for gi, g in enumerate(genes):
                fh.write(f'"ENSG{gi:05d}:{g}:Gene-Expression",' + ",".join(str(int(x)) for x in M[gi]) + "\n")
        with open(mp, "w") as fh:
            fh.write("Cell_ID\tBatch\tGuide_Call\tCell_Line\n")
            for c, b, g in zip(mcells, batch, call):
                fh.write(f"{c}\t{b}\t{g}\tl_1\n")
        info = build(rp, mp, od, [f"G{i}" for i in range(ng)])
        z = np.load(os.path.join(od, "ipsc_t_bulk.npz"))
        tg = [str(t) for t in z["target"]]
        ok = []
        ok.append(("reference row last and flagged", tg[-1] == "NON-TARGETING" and bool(z["nt"][-1]) and z["nt"].sum() == 1))
        ok.append(("targets are A1,B1,C1", sorted(tg[:-1]) == ["A1", "B1", "C1"]))
        ok.append(("duplicate symbol merged", len(z["genes"]) == ng))
        j = list(map(str, z["genes"])).index("G0")
        ok.append(("knockdown visible in its own gene", z["X"][tg.index("A1"), j] < 0.2 * z["X"][-1, j]))
        exp_nt = sum(1 for i in range(ncell) if call[i].startswith("NonTarget"))
        ok.append(("NT count", info["nt_cells"] == exp_nt))
        mean_a = M[:, [i for i in range(ncell) if call[i].startswith("A")]].mean(axis=1)
        g3 = [i for i, g in enumerate(genes) if g == "G3"]
        ok.append(("mean counts per cell of a target (merged G3)", abs(z["X"][tg.index("A1"), list(map(str, z["genes"])).index("G3")] - mean_a[g3].sum()) < 1e-9))
        cj = json.load(open(os.path.join(od, "ipsc_t_controls.json")))["ipsc_t"]
        ok.append(("80 controls over decoder genes", len(cj["cells"]) == N_CONTROLS and len(cj["cells"][0]["expression"]) == ng))
        try:  # ids that do not match at all
            with gzip.open(rp, "wt") as fh:
                fh.write("," + ",".join(f"X_{c}" for c in cells) + "\n")
                fh.write('"ENSG0:G0:Gene-Expression",' + ",".join("1" for _ in cells) + "\n")
            build(rp, mp, od, ["G0"])
            ok.append(("unmatched ids refused", False))
        except SystemExit:
            ok.append(("unmatched ids refused", True))
        try:
            with gzip.open(rp, "wt") as fh:
                fh.write("," + ",".join(cells[:-1]) + "\n")
                fh.write('"ENSG0:G0:Gene-Expression",' + ",".join("1" for _ in cells) + "\n")
            build(rp, mp, od, ["G0"])
            ok.append(("row-length mismatch refused", False))
        except SystemExit:
            ok.append(("row-length mismatch refused", True))
    for name, v in ok:
        print(("PASS " if v else "FAIL ") + name)
    print(f"selftest {sum(v for _, v in ok)}/{len(ok)}")
    return 0 if all(v for _, v in ok) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--build", action="store_true")
    ap.add_argument("--rna")
    ap.add_argument("--meta")
    ap.add_argument("--out-dir")
    ap.add_argument("--decoder-genes", help="text file, one gene per line")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.build:
        dg = [x.strip() for x in open(a.decoder_genes) if x.strip()]
        build(a.rna, a.meta, a.out_dir, dg)
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
