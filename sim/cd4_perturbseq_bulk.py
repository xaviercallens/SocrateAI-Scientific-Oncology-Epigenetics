#!/usr/bin/env python3
"""Primary human CD4+ T cell Perturb-seq (GEO GSE314342, Rest condition) -> bulk file + control cells.

Written by a language model (Claude), 2026-12-10. Pre-registration: protocol/CELLGEMMA-BLEND-CD4-PRIMARY-PREREG.md
(and the AMENDMENTS entry on the decoder and the control cell). CPU only. Needs numpy, scipy and h5py.

Modes
  --selftest                         synthetic lanes; no network
  --download DIR                     the 94 Rest lanes of the series (from the series filelist), resumable, size-checked
  --build DIR --out-dir OUT --decoder-genes FILE
                                     reads the lane files, assigns cells to targets, writes
                                       OUT/cd4_rest_bulk.npz        what sim/score_pearson_delta.py reads (mean counts per cell per row;
                                                                    row 'nt' = reference = all assigned cells)
                                       OUT/cd4_rest_controls.json   80 micro-pseudobulks (sum of 3 reference cells of one lane, over the
                                                                    decoder genes, scaled to 12,142, log1p)
                                       OUT/cd4_rest_build.json      counts only (cells, assigned, targets), no expression values
Assignment (fixed in the pre-registration): top guide >= 3 UMI and at least 3 times the second guide; target = guide name
without the final '-1'/'-2'; guides named CTRL* are not targets (those cells are unassigned).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np

GSE = "GSE314342"
FTP = "https://ftp.ncbi.nlm.nih.gov/geo"
UA = {"User-Agent": "Python-urllib/3.11"}
MIN_UMI, RATIO = 3, 3
TARGET_SUM = 12142.0
N_PSEUDOBULKS, CELLS_PER_PSEUDOBULK = 80, 3
CHUNK = 10_000
SEED = 20261215


def _get(url: str, rng: tuple[int, int] | None = None) -> bytes:
    h = dict(UA)
    if rng:
        h["Range"] = f"bytes={rng[0]}-{rng[1]}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120) as r:
        return r.read()


def rest_lanes() -> list[tuple[str, str, int]]:
    """(gsm, file name, size) of the Rest lanes, from the series filelist."""
    txt = _get(f"{FTP}/series/{GSE[:-3]}nnn/{GSE}/suppl/filelist.txt").decode()
    out = []
    for ln in txt.splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 4 and p[0] == "File" and "_Rest_" in p[1] and p[1].endswith(".h5"):
            out.append((p[1].split("_")[0], p[1], int(p[3])))
    return out


def lane_url(gsm: str, name: str) -> str:
    return f"{FTP}/samples/{gsm[:-3]}nnn/{gsm}/suppl/{name}"


def download(d: str, workers: int = 3) -> int:
    os.makedirs(d, exist_ok=True)
    lanes = rest_lanes()
    print(f"{len(lanes)} Rest lanes, {sum(s for *_, s in lanes) / 1e9:.1f} GB", flush=True)

    def one(x):
        gsm, name, size = x
        path = os.path.join(d, name)
        have = os.path.getsize(path) if os.path.exists(path) else 0
        if have == size:
            return name, "ok"
        with open(path, "ab" if have < size else "wb") as fh:
            if have > size:
                have = 0
            pos = have
            while pos < size:
                end = min(size - 1, pos + 64 * 2**20 - 1)
                blk = _get(lane_url(gsm, name), (pos, end))
                fh.write(blk)
                pos += len(blk)
        return name, "ok" if os.path.getsize(path) == size else "SIZE MISMATCH"

    bad = 0
    with ThreadPoolExecutor(workers) as ex:
        for name, st in ex.map(one, lanes):
            bad += st != "ok"
            print(name, st, flush=True)
    print("done; problems:", bad)
    return 1 if bad else 0


# --------------------------------------------------------------------------- build

def assign(guide_csc, guide_target: np.ndarray) -> np.ndarray:
    """Target index per cell (-1 = unassigned) from a guides x cells CSC matrix."""
    n = guide_csc.shape[1]
    ip, d, r = guide_csc.indptr, guide_csc.data, guide_csc.indices
    cnt = np.diff(ip)
    col = np.repeat(np.arange(n), cnt)
    order = np.lexsort((-d.astype(np.int64), col))
    ds, rs = d[order], r[order]
    out = -np.ones(n, dtype=np.int64)
    ne = np.nonzero(cnt > 0)[0]
    if len(ne) == 0:
        return out
    st = ip[:-1][ne]
    best = ds[st].astype(np.int64)
    second = np.where(cnt[ne] >= 2, ds[np.minimum(st + 1, len(ds) - 1)], 0).astype(np.int64)
    ok = (best >= MIN_UMI) & (second * RATIO <= best)
    out[ne[ok]] = guide_target[rs[st][ok]]
    return out


def build(lane_dir: str, out_dir: str, decoder_genes: list[str], files: list[str] | None = None) -> dict:
    import h5py
    import scipy.sparse as sp

    files = files or sorted(f for f in os.listdir(lane_dir) if f.endswith(".h5") and "_Rest_" in f)
    if not files:
        raise SystemExit("no Rest lane files found")
    rng = np.random.default_rng(SEED)
    tname: dict[str, int] = {}
    X = ref = None
    n_t = np.zeros(0, dtype=np.int64)
    genes = None
    ctrl: list[np.ndarray] = []
    stats = {"lanes": 0, "cells": 0, "assigned": 0}
    for fi, fn in enumerate(files):
        with h5py.File(os.path.join(lane_dir, fn), "r") as f:
            m = f["matrix"]
            ft = np.array([x.decode() for x in m["features"]["feature_type"][:]])
            nm = np.array([x.decode() for x in m["features"]["name"][:]])
            fid = np.array([x.decode() for x in m["features"]["id"][:]])
            ng = int((ft == "Gene Expression").sum())
            assert (ft[:ng] == "Gene Expression").all() and (ft[ng:] == "CRISPR Guide Capture").all(), "unexpected feature layout"
            perm = None
            if genes is None:
                genes, gene_ids = list(nm[:ng]), list(fid[:ng])
                X = np.zeros((0, ng))
                ref = np.zeros(ng)
            elif list(fid[:ng]) != gene_ids:
                # same genes in another order (the R2 lanes): map each gene to its place in the first lane, by id
                pos_ref = {g: i for i, g in enumerate(gene_ids)}
                if len(set(fid[:ng])) != ng or set(fid[:ng]) != set(gene_ids):
                    raise SystemExit(f"{fn}: gene ids differ from the first lane (not only their order)")
                perm = np.array([pos_ref[g] for g in fid[:ng]], dtype=np.int64)
            gt = np.empty(len(nm) - ng, dtype=np.int64)
            for i, g in enumerate(nm[ng:]):
                t = g.rsplit("-", 1)[0].upper()
                if t.startswith("CTRL"):
                    gt[i] = -1
                else:
                    if t not in tname:
                        tname[t] = len(tname)
                    gt[i] = tname[t]
            if len(tname) > X.shape[0]:
                X = np.vstack([X, np.zeros((len(tname) - X.shape[0], ng))])
                n_t = np.concatenate([n_t, np.zeros(len(tname) - len(n_t), dtype=np.int64)])
            ip_all = m["indptr"][:]
            ncell, nfeat = len(ip_all) - 1, len(nm)
            lane_assigned: list[np.ndarray] = []
            for c0 in range(0, ncell, CHUNK):
                c1 = min(ncell, c0 + CHUNK)
                s, e = int(ip_all[c0]), int(ip_all[c1])
                d_, r_ = m["data"][s:e], m["indices"][s:e]
                ip = ip_all[c0:c1 + 1] - s
                isg = r_ < ng
                cs = np.concatenate([[0], np.cumsum(isg)])
                cg = np.concatenate([[0], np.cumsum(~isg)])
                ri = r_[isg] if perm is None else perm[r_[isg]]
                Gc = sp.csr_matrix((d_[isg], ri, cs[ip]), shape=(c1 - c0, ng))  # cells x genes, first-lane gene order
                Gd = sp.csc_matrix((d_[~isg], r_[~isg] - ng, cg[ip]), shape=(nfeat - ng, c1 - c0))  # guides x cells
                tgt = assign(Gd, gt)
                ok = np.nonzero(tgt >= 0)[0]
                stats["cells"] += c1 - c0
                if len(ok) == 0:
                    continue
                Mg = Gc[ok]  # assigned cells x genes
                A = sp.csr_matrix((np.ones(len(ok)), (tgt[ok], np.arange(len(ok)))), shape=(X.shape[0], len(ok)))
                C = (A @ Mg).tocoo()
                X[C.row, C.col] += C.data
                np.add.at(n_t, tgt[ok], 1)
                ref += np.asarray(Mg.sum(axis=0)).ravel()
                stats["assigned"] += len(ok)
                if sum(len(x) for x in lane_assigned) < 300:
                    lane_assigned.append(Mg[: min(len(ok), 300)].toarray())
            pool = np.vstack(lane_assigned) if lane_assigned else np.zeros((0, ng))
            if len(pool) >= CELLS_PER_PSEUDOBULK and len(ctrl) < N_PSEUDOBULKS:
                pick = rng.choice(len(pool), CELLS_PER_PSEUDOBULK, replace=False)
                ctrl.append(pool[pick].sum(axis=0))
            stats["lanes"] += 1
        print(f"[{fi + 1}/{len(files)}] {fn}: assigned so far {stats['assigned']}", flush=True)
    # collapse duplicated gene symbols, then write
    uniq: dict[str, int] = {}
    for i, g in enumerate(genes):
        uniq.setdefault(g.upper(), len(uniq))
    import scipy.sparse as sp2

    P = sp2.csr_matrix((np.ones(len(genes)), (np.arange(len(genes)), [uniq[g.upper()] for g in genes])),
                       shape=(len(genes), len(uniq)))  # sparse: a dense 18k x 18k product took minutes
    names = np.array(sorted(tname, key=tname.get))
    keep = n_t > 0
    Xm = np.asarray((P.T @ (X[keep] / n_t[keep, None]).T).T)
    refm = np.asarray(P.T @ (ref / max(1, stats["assigned"])))
    target = np.concatenate([names[keep], np.array(["NON-TARGETING"])])
    Xall = np.vstack([Xm, refm[None, :]])
    nt = np.concatenate([np.zeros(int(keep.sum()), dtype=bool), [True]])
    n_cells = np.concatenate([n_t[keep], [stats["assigned"]]]).astype(np.float64)
    src = hashlib.sha256(("|".join(files) + "|" + str(SEED) + "|" + str(MIN_UMI) + str(RATIO)).encode()).hexdigest()
    gl = np.array(list(uniq))
    os.makedirs(out_dir, exist_ok=True)
    np.savez_compressed(os.path.join(out_dir, "cd4_rest_bulk.npz"), X=Xall, target=target, nt=nt, n_cells=n_cells,
                        ad=np.zeros(len(target), dtype=np.int64), genes=gl, h5ad_sha256=np.array(src))
    dg = [g.upper() for g in decoder_genes]
    pos = {g: i for i, g in enumerate(gl)}
    cells = []
    for v in ctrl:
        cv = np.asarray(P.T @ v)
        vec = np.array([cv[pos[g]] if g in pos else 0.0 for g in dg])
        cells.append({"expression": list(np.log1p(vec * (TARGET_SUM / vec.sum())))})
    with open(os.path.join(out_dir, "cd4_rest_controls.json"), "w") as fh:
        json.dump({"cd4_rest": {"cell_line": "primary CD4+ T (Rest)", "genes": dg, "cells": cells},
                   "provenance": {"source": GSE, "files": len(files), "seed": SEED,
                                  "recipe": "sum of 3 assigned reference cells of one lane, decoder genes, scaled to 12142, log1p"}}, fh)
    info = {**stats, "targets_with_cells": int(keep.sum()), "median_cells_per_target": float(np.median(n_t[keep])),
            "targets_ge_100_cells": int((n_t >= 100).sum()), "control_pseudobulks": len(cells), "source_sha256": src}
    with open(os.path.join(out_dir, "cd4_rest_build.json"), "w") as fh:
        json.dump(info, fh, indent=2)
    print(json.dumps(info, indent=2))
    return info


# --------------------------------------------------------------------------- self-test

def _synthetic_lane(path: str, rng, ng: int = 40, tg=("AAA", "BBB", "CCC"), ncell: int = 600, dup: bool = False, shuffle: bool = False) -> None:
    import h5py
    import scipy.sparse as sp

    guides = [f"{t}-{k}" for t in tg for k in (1, 2)] + ["CTRL-1", "CTRL-2"]
    nf = ng + len(guides)
    cols = []
    truth = []
    for c in range(ncell):
        kind = c % 6
        col = {}
        for g in range(ng):
            col[g] = int(rng.poisson(1.0))
        if kind < 3:  # clean target cell
            gi = ng + 2 * kind
            col[gi] = 20
            truth.append(kind)
        elif kind == 3:  # two guides of similar size -> unassigned
            col[ng] = 9
            col[ng + 2] = 8
            truth.append(-1)
        elif kind == 4:  # control guide
            col[ng + 6] = 30
            truth.append(-1)
        else:  # weak guide (2 UMI) -> unassigned
            col[ng] = 2
            truth.append(-1)
        cols.append(col)
    rows, cc, dd = [], [], []
    for c, col in enumerate(cols):
        for r, v in col.items():
            if v:
                rows.append(r); cc.append(c); dd.append(v)
    gperm = np.arange(ng)
    if shuffle:
        gperm = np.random.default_rng(7).permutation(ng)
        rows = [int(gperm[r]) if r < ng else r for r in rows]
    M = sp.csc_matrix((dd, (rows, cc)), shape=(nf, ncell), dtype=np.int32)
    with h5py.File(path, "w") as f:
        m = f.create_group("matrix")
        m.create_dataset("data", data=M.data)
        m.create_dataset("indices", data=M.indices.astype(np.int64))
        m.create_dataset("indptr", data=M.indptr.astype(np.int64))
        m.create_dataset("shape", data=np.array([nf, ncell], dtype=np.int32))
        fe = m.create_group("features")
        nm = [f"G{i}" for i in range(ng)] + guides
        ids = [f"ID{i}" for i in range(ng)] + guides
        if dup:
            nm[1] = "G0"
        if shuffle:
            nm2, id2 = list(nm), list(ids)
            for i in range(ng):
                nm2[int(gperm[i])], id2[int(gperm[i])] = nm[i], ids[i]
            nm, ids = nm2, id2
        fe.create_dataset("id", data=np.array(ids, dtype="S17"))
        fe.create_dataset("name", data=np.array(nm, dtype="S17"))
        fe.create_dataset("feature_type", data=np.array(["Gene Expression"] * ng + ["CRISPR Guide Capture"] * len(guides), dtype="S20"))
    np.save(path + ".truth.npy", np.array(truth))


def selftest() -> int:
    import tempfile

    ok = []

    def ck(name, cond, det=""):
        ok.append(bool(cond))
        print(("PASS  " if cond else "FAIL  ") + name, det if not cond else "")

    rng = np.random.default_rng(1)
    with tempfile.TemporaryDirectory() as td:
        lanes = os.path.join(td, "lanes")
        os.makedirs(lanes)
        for i in range(2):
            _synthetic_lane(os.path.join(lanes, f"GSM{i}_x_D1_Rest_sample_filtered_feature_bc_matrix.h5"), rng)
        out = os.path.join(td, "out")
        dg = [f"G{i}" for i in range(40)] + ["ABSENT"]
        info = build(lanes, out, dg)
        z = np.load(os.path.join(out, "cd4_rest_bulk.npz"), allow_pickle=False)
        ck("only clean target cells are assigned (3 of 6 per block, 600 cells x 2 lanes -> 600)", info["assigned"] == 600, info)
        ck("three targets, 200 cells each, CTRL not a target", sorted(z["target"][~z["nt"]].tolist()) == ["AAA", "BBB", "CCC"]
           and (z["n_cells"][~z["nt"]] == 200).all())
        ck("exactly one reference row, with all assigned cells", int(z["nt"].sum()) == 1 and z["n_cells"][z["nt"]][0] == 600)
        ck("rows are mean counts per cell (about 1.0 per gene for Poisson(1))", abs(float(z["X"][:, :40].mean()) - 1.0) < 0.15, float(z["X"][:, :40].mean()))
        c = json.load(open(os.path.join(out, "cd4_rest_controls.json")))["cd4_rest"]
        e = np.expm1(np.array(c["cells"][0]["expression"]))
        ck("control cell: decoder genes, scaled to 12,142, absent gene is 0",
           len(c["genes"]) == 41 and abs(e.sum() - TARGET_SUM) < 1e-6 and e[-1] == 0.0 and len(c["cells"]) == 2, (len(c["cells"]), e.sum()))
        # reproducible
        build(lanes, out + "2", dg)
        z2 = np.load(os.path.join(out + "2", "cd4_rest_bulk.npz"), allow_pickle=False)
        ck("build is deterministic", np.array_equal(z["X"], z2["X"]) and str(z["h5ad_sha256"]) == str(z2["h5ad_sha256"]))
        # duplicated gene symbols are summed (sparse merge)
        l2 = os.path.join(td, "lanes2")
        os.makedirs(l2)
        _synthetic_lane(os.path.join(l2, "GSM9_x_D1_Rest_sample_filtered_feature_bc_matrix.h5"), np.random.default_rng(2), dup=True)
        build(l2, os.path.join(td, "out3"), dg)
        z3 = np.load(os.path.join(td, "out3", "cd4_rest_bulk.npz"), allow_pickle=False)
        ck("a duplicated gene symbol is merged into one column (39 genes, G0 about twice the others)",
           len(z3["genes"]) == 39 and 1.6 < float(z3["X"][:, 0].mean()) / float(z3["X"][:, 1:].mean()) < 2.4,
           (len(z3["genes"]), float(z3["X"][:, 0].mean()), float(z3["X"][:, 1:].mean())))
        # same genes in another order (the R2 lanes of the real series) give the same bulk file
        l3, l4 = os.path.join(td, "lanes3"), os.path.join(td, "lanes4")
        os.makedirs(l3)
        os.makedirs(l4)
        _synthetic_lane(os.path.join(l3, "GSM1_x_D1_Rest_sample_filtered_feature_bc_matrix.h5"), np.random.default_rng(5))
        _synthetic_lane(os.path.join(l3, "GSM2_x_D1_Rest_sample_filtered_feature_bc_matrix.h5"), np.random.default_rng(6))
        _synthetic_lane(os.path.join(l4, "GSM1_x_D1_Rest_sample_filtered_feature_bc_matrix.h5"), np.random.default_rng(5))
        _synthetic_lane(os.path.join(l4, "GSM2_x_D1_Rest_sample_filtered_feature_bc_matrix.h5"), np.random.default_rng(6), shuffle=True)
        build(l3, os.path.join(td, "o3"), dg)
        build(l4, os.path.join(td, "o4"), dg)
        za, zb = (np.load(os.path.join(td, o, "cd4_rest_bulk.npz"), allow_pickle=False) for o in ("o3", "o4"))
        ck("a lane with the genes in another order gives the same bulk file (matched by gene id)",
           np.allclose(za["X"], zb["X"]) and list(za["genes"]) == list(zb["genes"]) and (za["n_cells"] == zb["n_cells"]).all())
    print(f"CD4 BULK SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--selftest", action="store_true")
    g.add_argument("--download", metavar="DIR")
    g.add_argument("--build", metavar="DIR")
    ap.add_argument("--out-dir")
    ap.add_argument("--decoder-genes", help="JSON file with a 'genes' list (e.g. jurkat_controls_v1.json: key jurkat) ")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.download:
        return download(a.download)
    if not (a.out_dir and a.decoder_genes):
        ap.error("--build needs --out-dir and --decoder-genes")
    j = json.load(open(a.decoder_genes))
    genes = j["genes"] if "genes" in j else next(v["genes"] for v in j.values() if isinstance(v, dict) and "genes" in v)
    build(a.build, a.out_dir, genes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
