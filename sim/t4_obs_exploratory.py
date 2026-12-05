#!/usr/bin/env python3
"""EXPLORATORY analyses of the observed-data run, as declared in
results/t4_night_plan_20261205.md (item 4) before any result was seen.
No test, no threshold. CPU only, no model call.

Written 2026-12-05 by a language model (Claude). Not human-checked.

    python3 -I -B t4_obs_exploratory.py --selftest
    python3 -I -B t4_obs_exploratory.py --out-dir OBS_RUN/out --result OUT.json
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

CLASSES = (("cytosolic ribosome", ("RPL", "RPS")),
           ("mitochondrial ribosome", ("MRPL", "MRPS")),
           ("complex I", ("NDUF",)),
           ("proteasome", ("PSM",)),
           ("RNA polymerase", ("POLR",)))


def gene_class(g: str) -> str:
    # Longest prefix first, so MRPL is not read as RPL (it does not start with RPL
    # anyway) and so the order of CLASSES cannot matter.
    best = ("other", 0)
    for name, prefixes in CLASSES:
        for p in prefixes:
            if g.startswith(p) and len(p) > best[1]:
                best = (name, len(p))
    return best[0]


def spearman(a, b) -> float | None:
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.size < 3:
        return None
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])


def explore(symbols, gain, effect, n_cells, echo_share) -> dict:
    """Pure. gain = r(model) - r(mean shift) per knockdown."""
    gain = np.asarray(gain, float)
    by = {}
    for s, x in zip(symbols, gain):
        by.setdefault(gene_class(s), []).append(float(x))
    return {
        "label": "EXPLORATORY; declared before results; no test, no threshold",
        "gain_by_class": {k: {"n": len(v), "mean": float(np.mean(v)),
                              "median": float(np.median(v))} for k, v in sorted(by.items())},
        "spearman_gain_vs_observed_effect_size": spearman(gain, effect),
        "spearman_gain_vs_n_cells": spearman(gain, n_cells),
        "share_of_named_genes_in_prompt_sentence": {
            "median": float(np.median(echo_share)), "mean": float(np.mean(echo_share)),
            "max": float(np.max(echo_share))},
    }


def from_run(out_dir: str, result_path: str) -> dict:
    import t4_cellgemma_obs as obs
    md = os.environ["CELLGEMMA_DIR"]
    obs.runner.MODEL_DIR = md
    res = json.load(open(os.path.join(out_dir, "obs_result.json")))
    symbols = res["symbols"]
    r = res["per_perturbation_r"]
    gain = np.array(r["model"]) - np.array(r["mean_shift"])
    genes, cells, mdv = obs.sp.load_model_inputs(md)
    bulk = obs.load_bulk(obs.H5AD)
    o = obs.sp.observed_deltas(bulk, genes, cells, "anchored")
    effect = [float(np.linalg.norm(o["deltas"][g])) for g in symbols]
    ncell = [o["meta"][g]["n_cells"] for g in symbols]
    _, kg = obs.n.load_inputs(md)
    rows, ctx, identity = obs.load_all(md)
    vocab = set(genes)
    texts = {}
    for row in rows:
        b = obs.n.read_checkpoint(os.path.join(out_dir, "rows", obs.n.row_key(row) + ".raw.json"),
                                  obs.n.fingerprint(identity, ctx, row))
        if b is not None:
            texts[row["symbol"]] = b["raw_text"]
    share = []
    for g in symbols:
        short, _ = obs.v.truncate(texts[g], vocab)
        named = {t[1:] for t in short.split()}
        sent = set(obs.echo_text(obs.runner.kg_sentence(kg, g), g, vocab, keep=10**6)
                   .replace("-", "").split())
        share.append(len(named & sent) / max(1, len(named)))
    out = explore(symbols, gain, effect, ncell, share)
    out["source"] = os.path.join(out_dir, "obs_result.json")
    json.dump(out, open(result_path, "w"), indent=1)
    return out


def selftest() -> int:
    ok = []

    def ck(name, cond):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}")

    ck("classes by prefix", [gene_class(g) for g in ("RPL5", "MRPL39", "NDUFA6", "PSMA1",
                                                    "POLR2A", "GTF3C4", "RPS6")]
       == ["cytosolic ribosome", "mitochondrial ribosome", "complex I", "proteasome",
           "RNA polymerase", "other", "cytosolic ribosome"])
    ck("spearman of a monotone pair is 1", abs(spearman([1, 2, 3, 9], [2, 4, 8, 10]) - 1) < 1e-12)
    e = explore(["RPL5", "RPS6", "X"], [0.1, 0.3, -0.1], [1, 2, 3], [5, 6, 7], [0, .5, 1])
    ck("class means", abs(e["gain_by_class"]["cytosolic ribosome"]["mean"] - 0.2) < 1e-12
       and e["gain_by_class"]["other"]["n"] == 1)
    ck("echo share summarised", e["share_of_named_genes_in_prompt_sentence"]["max"] == 1.0)
    print(f"\nEXPLORATORY SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--result")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    print(json.dumps(from_run(a.out_dir, a.result), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
