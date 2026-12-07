#!/usr/bin/env python3
"""Pearson delta of K562 predictions against OBSERVED Replogle 2022 pseudobulk.

Observed data: figshare+ 10.25452/figshare.plus.20029387.v1 (CC BY 4.0), the
`*_raw_bulk_01.h5ad` files (mean raw UMI per cell, one row per sgRNA target).

    observed  delta = log1p(norm(perturbed)) - log1p(norm(non-targeting))
    mean-shift delta = mean_i[ max(0, c_i + md) - c_i ]
    model      delta = mean_i[ max(0, max(0, c_i + md) + r_i) - c_i ]

`c_i` are the bundled k562 control cells, `md` is mean_delta_global and `r_i` is
a PREDICTED residual from the mean shift. A residual is never scored alone: the
card defines it relative to max(0, c + md).

THIS IS NOT THE CARD'S NUMBER. Three differences, none removable with bulk files:
the report averages log1p over k=3 micro-pseudobulks (here: log1p of the bulk
mean); its held-out perturbation list is not published (here: whatever is in the
screen, overlap with training unknown); its gene space is 19,881 (here: the
intersection of the 18,238 decoder genes with the file's genes).

Needs numpy and h5py. Run with `python -I`.

    score_pearson_delta.py --h5ad FILE [--residuals R.npz] [--perturbations KLF1 TAL1]

Residual file (npz): `genes` (G,), `perturbations` (R,), `residuals` (R, G) and
`cell_idx` (R,), the bundled control cell each residual was decoded against.
Several rows may share a perturbation; their predictions are averaged.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys

import numpy as np

MODEL_DIR = "/mnt/disks/disk-socrateai-local-1/cellgemma_hf/cellgemma-e4b-6212145e"
# Library-size target: report Table M.4 (Nadig & Replogle), and the bundled k562
# control cells sum to exactly this after expm1.
TARGET_SUM = 12142.0
TOP_K = (20, 50, 100)


# ------------------------------------------------------------------ the metric

def pearson(a: np.ndarray, b: np.ndarray) -> float:
    """Pearson r; NaN (not 0) when either side is constant or too short."""
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if a.shape != b.shape:
        raise ValueError(f"shape mismatch {a.shape} vs {b.shape}")
    if not (np.isfinite(a).all() and np.isfinite(b).all()):
        raise ValueError("non-finite values in a delta vector")
    if a.size < 3 or np.ptp(a) == 0 or np.ptp(b) == 0:
        return float("nan")
    a = a - a.mean()
    b = b - b.mean()
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


def top_k_idx(observed: np.ndarray, k: int) -> np.ndarray:
    """The k genes of largest |observed delta|. Chosen from the truth only."""
    return np.argsort(-np.abs(observed), kind="stable")[:k]


def score(pred: np.ndarray, observed: np.ndarray) -> dict:
    out = {"all": pearson(pred, observed)}
    for k in TOP_K:
        if k <= observed.size:
            i = top_k_idx(observed, k)
            out[f"top{k}"] = pearson(pred[i], observed[i])
    return out


# ------------------------------------------------------------------ prediction

def predicted_delta(ctrl: np.ndarray, md: np.ndarray,
                    residual: np.ndarray | None = None) -> np.ndarray:
    """ctrl (cells, G), md (G,), residual None or (cells, G). Returns (G,)."""
    ctrl = np.atleast_2d(np.asarray(ctrl, dtype=np.float64))
    pred = np.maximum(0.0, ctrl + md)
    if residual is not None:
        residual = np.atleast_2d(np.asarray(residual, dtype=np.float64))
        if residual.shape != ctrl.shape:
            raise ValueError(f"residual {residual.shape} != control {ctrl.shape}")
        if not np.isfinite(residual).all():
            raise ValueError("non-finite residual")
        pred = np.maximum(0.0, pred + residual)
    return (pred - ctrl).mean(axis=0)


def align(values: np.ndarray, from_genes, to_genes) -> np.ndarray:
    """Reorder the last axis by gene symbol. A missing gene is an error."""
    pos = {}
    for i, g in enumerate(from_genes):
        g = str(g).upper()
        if g in pos:
            raise ValueError(f"duplicate gene symbol {g}")
        pos[g] = i
    missing = [g for g in to_genes if g not in pos]
    if missing:
        raise ValueError(f"{len(missing)} genes missing, e.g. {missing[:5]}")
    return np.asarray(values)[..., [pos[g] for g in to_genes]]


# ---------------------------------------------------------------- observed data

def collapse_genes(X: np.ndarray, symbols) -> tuple[np.ndarray, list[str]]:
    """Sum the raw counts of columns sharing a symbol."""
    symbols = [str(s).upper() for s in symbols]
    uniq = list(dict.fromkeys(symbols))
    if len(uniq) == len(symbols):
        return X, uniq
    pos = {g: i for i, g in enumerate(uniq)}
    out = np.zeros((X.shape[0], len(uniq)))
    for j, s in enumerate(symbols):
        out[:, pos[s]] += X[:, j]
    return out, uniq


def pool(X: np.ndarray, n_cells: np.ndarray) -> np.ndarray:
    """Cell-weighted mean of per-row mean-count profiles."""
    w = np.asarray(n_cells, dtype=np.float64)
    w = np.where(np.isfinite(w), w, 0.0)
    if w.sum() <= 0:
        raise ValueError("no cells to pool")
    return (w[:, None] * X).sum(axis=0) / w.sum()


def log_norm(counts: np.ndarray, target: float) -> np.ndarray:
    s = counts.sum()
    if s <= 0:
        raise ValueError("empty profile")
    return np.log1p(counts * (target / s))


def load_bulk(path: str) -> dict:
    import h5py

    with h5py.File(path, "r") as f:
        names = f["obs/gene_transcript"][:].astype(str)
        cats = f["var/__categories/gene_name"][:].astype(str)
        symbols = cats[f["var/gene_name"][:]]
        X = f["X"][:].astype(np.float64)
        n_cells = f["obs/num_cells_filtered"][:].astype(np.float64)
        ad = f["obs/anderson_darling_counts"][:]
    if not np.isfinite(X).all() or (X < 0).any():
        raise ValueError("X is not a non-negative finite count matrix")
    target = np.array([n.split("_")[1].upper() for n in names])
    nt = np.array(["non-targeting" in n.lower() for n in names])
    X, genes = collapse_genes(X, symbols)
    return {"X": X, "genes": genes, "target": target, "nt": nt,
            "n_cells": n_cells, "ad": ad}


def observed_deltas(bulk: dict, decoder_genes, ctrl_cells: np.ndarray,
                    normalisation: str = "anchored") -> dict:
    """Observed delta per target over decoder ∩ file genes, in decoder order.

    "anchored": scale the shared genes to TARGET_SUM times the fraction of the
    bundled control library that those genes carry, so both sides have the same
    units. "measured": scale the shared genes to TARGET_SUM outright.
    """
    file_pos = {g: i for i, g in enumerate(bulk["genes"])}
    keep = [i for i, g in enumerate(decoder_genes) if g in file_pos]
    cols = [file_pos[decoder_genes[i]] for i in keep]
    X = bulk["X"][:, cols]
    lin = np.expm1(ctrl_cells)
    frac = float((lin[:, keep].sum(1) / lin.sum(1)).mean())
    if normalisation == "anchored":
        target = TARGET_SUM * frac
    elif normalisation == "measured":
        target = TARGET_SUM
    else:
        raise ValueError(normalisation)
    nt = bulk["nt"]
    if not nt.any():
        raise ValueError("no non-targeting rows")
    ctrl_prof = log_norm(pool(X[nt], bulk["n_cells"][nt]), target)
    deltas, meta = {}, {}
    for t in sorted(set(bulk["target"][~nt])):
        m = (bulk["target"] == t) & ~nt
        n = float(np.nansum(bulk["n_cells"][m]))
        if n <= 0:
            continue
        deltas[t] = log_norm(pool(X[m], bulk["n_cells"][m]), target) - ctrl_prof
        meta[t] = {"n_cells": n, "n_rows": int(m.sum()),
                   "anderson_darling_degs": int(bulk["ad"][m].max())}
    return {"keep": np.array(keep), "deltas": deltas, "meta": meta,
            "ctrl_profile": ctrl_prof, "target_sum": target,
            "control_library_fraction": frac}


# ------------------------------------------------------------------ model files

def load_model_inputs(model_dir: str):
    with open(os.path.join(model_dir, "controls_sample.json")) as fh:
        c = json.load(fh)["k562"]
    genes = [g.upper() for g in c["genes"]]
    cells = np.array([x["expression"] for x in c["cells"]], dtype=np.float64)
    with open(os.path.join(model_dir, "decoders/k562/mean_delta_global.json")) as fh:
        md = {k.upper(): float(v) for k, v in json.load(fh).items()}
    return genes, cells, np.array([md[g] for g in genes])


def load_residuals(path: str, genes) -> dict:
    with np.load(path, allow_pickle=False) as z:
        res = align(z["residuals"], z["genes"], genes)
        perts = [str(p).upper() for p in z["perturbations"]]
        idx = z["cell_idx"].astype(int)
    if not (res.ndim == 2 and len(perts) == res.shape[0] == len(idx)):
        raise ValueError("perturbations, residuals and cell_idx disagree in length")
    out: dict = {}
    for p, r, i in zip(perts, res, idx):
        out.setdefault(p, []).append((int(i), r))
    return out


# ---------------------------------------------------------------------- summary

def summarise(rows: list[dict]) -> dict:
    out = {}
    if not rows:
        return out
    for key in rows[0]:
        v = np.array([r[key] for r in rows], dtype=np.float64)
        ok = v[np.isfinite(v)]
        out[key] = {
            "n": int(ok.size), "n_nan": int(v.size - ok.size),
            "mean": float(ok.mean()) if ok.size else float("nan"),
            "sem": float(ok.std(ddof=1) / np.sqrt(ok.size)) if ok.size > 1 else float("nan"),
            "median": float(np.median(ok)) if ok.size else float("nan"),
        }
    return out


def evaluate(obs: dict, ctrl_cells: np.ndarray, md: np.ndarray,
             residuals: dict | None = None, perturbations=None) -> dict:
    keep = obs["keep"]
    avail = obs["deltas"]
    wanted = [p.upper() for p in perturbations] if perturbations else list(avail)
    no_residual: list = []
    if residuals is not None:
        if perturbations:
            no_residual = [p for p in wanted if p not in residuals]
            wanted = [p for p in wanted if p in residuals]
        else:
            wanted = list(residuals)
        bad = sorted({i for p in wanted for i, _ in residuals[p]
                      if not 0 <= i < len(ctrl_cells)})
        if bad:
            raise ValueError(f"cell_idx out of range: {bad}")
    filtered = set(obs.get("filtered_out", ()))
    dropped = [p for p in wanted if p in filtered]
    wanted = [p for p in wanted if p not in filtered]
    absent = [p for p in wanted if p not in avail]
    wanted = [p for p in wanted if p in avail]
    shift = predicted_delta(ctrl_cells, md)[keep]
    per = {}
    for p in wanted:
        truth = avail[p]
        if residuals is None:
            per[p] = {"mean_shift": score(shift, truth)}
        else:
            # Both arms on the SAME control cells, so only the residual differs.
            idx = [i for i, _ in residuals[p]]
            r = np.stack([r for _, r in residuals[p]])
            per[p] = {
                "mean_shift": score(predicted_delta(ctrl_cells[idx], md)[keep], truth),
                "model": score(predicted_delta(ctrl_cells[idx], md, r)[keep], truth),
                "cell_idx": idx,
            }
        per[p]["observed"] = obs["meta"][p]
    summary = {arm: summarise([per[p][arm] for p in per])
               for arm in ("mean_shift", "model") if per and arm in next(iter(per.values()))}
    return {"n_scored": len(per), "absent_from_screen": absent,
            "filtered_out_by_min_cells_or_degs": dropped,
            "requested_without_residual": no_residual,
            "n_genes": int(keep.size), "summary": summary, "per_perturbation": per}


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--h5ad", required=True)
    ap.add_argument("--model-dir", default=MODEL_DIR)
    ap.add_argument("--residuals", help="npz of PREDICTED residuals (see above)")
    ap.add_argument("--perturbations", nargs="*")
    ap.add_argument("--normalisation", choices=("anchored", "measured"), default="anchored")
    ap.add_argument("--min-cells", type=float, default=0)
    ap.add_argument("--min-degs", type=int, default=0,
                    help="min anderson_darling_counts; a proxy, NOT the report's filter")
    ap.add_argument("--out")
    args = ap.parse_args(argv)

    genes, cells, md = load_model_inputs(args.model_dir)
    obs = observed_deltas(load_bulk(args.h5ad), genes, cells, args.normalisation)
    passing = {t: d for t, d in obs["deltas"].items()
               if obs["meta"][t]["n_cells"] >= args.min_cells
               and obs["meta"][t]["anderson_darling_degs"] >= args.min_degs}
    obs["filtered_out"] = [t for t in obs["deltas"] if t not in passing]
    obs["deltas"] = passing
    res = load_residuals(args.residuals, genes) if args.residuals else None
    out = evaluate(obs, cells, md, res, args.perturbations)
    out["header"] = {
        "label": "Pearson delta vs Replogle 2022 K562 bulk; overlap with CellGemma "
                 "training UNKNOWN; not a reproduction of the card's number",
        "h5ad": os.path.basename(args.h5ad), "h5ad_sha256": sha256(args.h5ad),
        "script_sha256": sha256(__file__), "normalisation": args.normalisation,
        "target_sum_used": obs["target_sum"],
        "control_library_fraction": obs["control_library_fraction"],
        "min_cells": args.min_cells, "min_degs": args.min_degs,
        "residuals": args.residuals,
    }
    print(json.dumps({k: out[k] for k in ("header", "n_scored", "n_genes",
                                          "absent_from_screen",
                                          "filtered_out_by_min_cells_or_degs",
                                          "requested_without_residual", "summary")}, indent=1))
    if args.perturbations:
        print(json.dumps(out["per_perturbation"], indent=1))
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(out, fh, indent=1)
    if out["n_scored"] == 0:
        print("nothing scored", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
