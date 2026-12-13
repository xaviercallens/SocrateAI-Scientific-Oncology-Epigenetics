#!/usr/bin/env python3
"""Replay of Wang et al., Cancer Commun 2026 (PMID 43054435): is the 30-gene neural-related signature (NRTS) more associated with
major pathological response (MPR) than random gene panels of the same expression profile? Authors' public data, GEO GSE343205.

Written 2026-12-13 by a language model (Claude). Not human-checked. Rule: protocol/NRTS-REPLAY-PREREG.md, committed with this script
before the run. One run, one analysis. numpy + scipy.
    python sim/nrts_replay.py --selftest
    python sim/nrts_replay.py --run DATA_DIR --out RESULT.json
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import sys

import numpy as np

SHA = {"GSE343205_TNI_NSCLC_Training68_TPM.tsv.gz": "ce7097bf21d07878d67cbce7b00eedf24da6be9544bdd760e18641bb25dac74b", "GSE343205_TNI_NSCLC_Validation61_TPM.tsv.gz": "421235f7a49206c43f2a434128f0cbcbc943ef6060010d216439e6e6a42d9cc7",
       "GSE343205_TNI_NSCLC_sample_metadata.tsv.gz": "07401791e8147cfb3afc213e02316c16acdcd20aebbde8fbb7c0531fe0d5a67e", "GSE343205_TNI_NSCLC_TNI30_signature.tsv.gz": "e6e15a1f10773552d59b068f4c4edac4918c39fc30ea86d52e625ef33bf2d9d6"}  # pinned before the run
B, SEED, ALPHA = 10000, 20261213, 0.05


def read_tsv(path):
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        rows = [ln.rstrip("\n").split("\t") for ln in fh]
    return rows[0], rows[1:]


def load(d):
    meta_h, meta = read_tsv(os.path.join(d, "GSE343205_TNI_NSCLC_sample_metadata.tsv.gz"))
    m = [dict(zip(meta_h, r)) for r in meta]
    _, sig = read_tsv(os.path.join(d, "GSE343205_TNI_NSCLC_TNI30_signature.tsv.gz"))
    sig = [r[1] for r in sig]
    cohorts = {}
    for name in ("Training68", "Validation61"):
        h, rows = read_tsv(os.path.join(d, f"GSE343205_TNI_NSCLC_{name}_TPM.tsv.gz"))
        genes = [r[0] for r in rows]
        X = np.log2(np.array([[float(x) for x in r[1:]] for r in rows]) + 1.0)
        samples = h[1:]
        md = {r["library_name"]: r for r in m}
        mpr = np.array([md[s]["MPR"] for s in samples])
        ok = np.isin(mpr, ["0", "1"])
        cohorts[name] = {"genes": genes, "X": X[:, ok], "mpr": mpr[ok].astype(int), "tni": np.array([md[s]["TNI_group"] for s in samples])[ok]}
    return cohorts, sig


def score(X, idx):
    """Mean over genes of within-cohort z-scores (genes with zero variance contribute 0)."""
    S = X[idx]
    sd = S.std(axis=1, keepdims=True)
    Z = np.where(sd > 0, (S - S.mean(axis=1, keepdims=True)) / np.where(sd > 0, sd, 1), 0.0)
    return Z.mean(axis=0)


def auc_low(s, y):
    """P(score of an MPR patient < score of a non-MPR patient); ties count 1/2. > 0.5 = higher score, less MPR (the paper's direction)."""
    a, b = s[y == 1], s[y == 0]
    if len(a) == 0 or len(b) == 0:
        return np.nan
    d = b[None, :] - a[:, None]
    return float(((d > 0).sum() + 0.5 * (d == 0).sum()) / d.size)


def pooled(cohorts, idx_by):
    vals, w = [], []
    for name, c in cohorts.items():
        vals.append(auc_low(score(c["X"], idx_by[name]), c["mpr"]))
        w.append(len(c["mpr"]))
    return float(np.average(vals, weights=w)), vals


def strata(X):
    """Expression decile x detection tertile of every gene, within a cohort."""
    mean, det = X.mean(axis=1), (X > 0).mean(axis=1)
    dq = np.searchsorted(np.quantile(mean, np.linspace(0, 1, 11)[1:-1]), mean)
    tq = np.searchsorted(np.quantile(det, [1 / 3, 2 / 3]), det)
    return dq * 3 + tq


def run(d, out):
    for f, s in SHA.items():
        h = hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()
        if s is not None and h != s:
            raise SystemExit(f"{f} differs")
        SHA[f] = h
    cohorts, sig = load(d)
    ref = cohorts["Training68"]
    common = [g for g in ref["genes"] if g in set(cohorts["Validation61"]["genes"])]
    pos = {n: {g: i for i, g in enumerate(c["genes"])} for n, c in cohorts.items()}
    sig_in = [g for g in sig if g in set(common)]
    idx = {n: np.array([pos[n][g] for g in sig_in]) for n in cohorts}
    obs, per = pooled(cohorts, idx)
    # matched random panels: strata from the pooled matrix of the common genes
    Xc = np.hstack([cohorts[n]["X"][[pos[n][g] for g in common]] for n in cohorts])
    st = strata(Xc)
    cpos = {g: i for i, g in enumerate(common)}
    excl = set(sig_in)
    pools = {}
    for i, g in enumerate(common):
        if g not in excl:
            pools.setdefault(st[i], []).append(g)
    need = [st[cpos[g]] for g in sig_in]
    rng = np.random.default_rng(SEED)
    null = np.empty(B)
    for b in range(B):
        panel = [pools[s][rng.integers(len(pools[s]))] for s in need]
        null[b] = pooled(cohorts, {n: np.array([pos[n][g] for g in panel]) for n in cohorts})[0]
    share = float((1 + (null >= obs).sum()) / (B + 1))
    perm = np.empty(2000)
    for b in range(2000):
        cc = {n: {**c, "mpr": rng.permutation(c["mpr"])} for n, c in cohorts.items()}
        perm[b] = pooled(cc, idx)[0]
    agree = {}
    for n, c in cohorts.items():
        s = score(c["X"], idx[n])
        ours = np.where(s > np.median(s), "TNI-High", "TNI-Low")
        agree[n] = float((ours == c["tni"]).mean())
    counts = {n: {g: {"n": int((c["tni"] == g).sum()), "mpr": int(c["mpr"][c["tni"] == g].sum())} for g in ("TNI-Low", "TNI-High")} for n, c in cohorts.items()}
    res = {"written_by": "a language model (Claude), not human-checked", "files_sha256": SHA, "signature_genes_found": len(sig_in), "signature_genes": len(sig),
           "E0_counts_by_GEO_group": counts, "E0_agreement_our_median_split_vs_GEO_group": agree,
           "E1_pooled_auc_low": obs, "E1_auc_low_by_cohort": dict(zip(cohorts, per)),
           "E1_random_panel_null": {"b": B, "mean": float(null.mean()), "sd": float(null.std(ddof=1)), "p95": float(np.quantile(null, 0.95)),
                                    "share_ge_observed": share, "verdict": "SPECIFIC" if share <= ALPHA else "NOT_SPECIFIC"},
           "E2_label_permutation": {"b": 2000, "mean": float(perm.mean()), "p_one_sided": float((1 + (perm >= obs).sum()) / 2001)}}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "files_sha256"}, indent=1))
    return 0


def selftest():
    rng = np.random.default_rng(3)
    ok = []
    y = np.array([1] * 10 + [0] * 30)
    s = np.r_[rng.normal(-1, 1, 10), rng.normal(1, 1, 30)]
    ok.append(("auc_low > 0.5 when MPR patients score lower", auc_low(s, y) > 0.8))
    ok.append(("auc_low = 0.5 for identical scores", auc_low(np.zeros(40), y) == 0.5))
    X = rng.normal(size=(50, 40))
    ok.append(("score is the mean z of the chosen genes", np.allclose(score(X, np.array([0, 1])), ((X[[0, 1]] - X[[0, 1]].mean(1, keepdims=True)) / X[[0, 1]].std(1, keepdims=True)).mean(0))))
    Xs = np.abs(rng.normal(size=(300, 20))) * np.arange(1, 301)[:, None]
    Xs[rng.random(Xs.shape) < np.linspace(0, 0.8, 300)[:, None]] = 0.0   # detection varies across genes
    st = strata(Xs)
    ok.append(("strata span deciles x tertiles", st.min() >= 0 and st.max() <= 29 and len(set(st)) > 10))
    for n, c in ok:
        print("PASS" if c else "FAIL", n)
    print(f"\nNRTS REPLAY SELF-TEST: {sum(c for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
