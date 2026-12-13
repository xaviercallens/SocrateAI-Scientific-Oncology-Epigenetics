#!/usr/bin/env python3
"""Replay of Baruch et al., Nature 2025 (PMID 40836096, doi 10.1038/s41586-025-09370-8), Fig. 1f: is the published
perineural-invasion / nerve-injury gene signature (Supplementary Table 1) enriched in the pretreatment tumours of
non-responders to neoadjuvant anti-PD-1, in the authors' own public counts (GEO GSE289743), (E1) more than random gene
panels of the same expression profile and (E2) more than under a relabelling of the patients?

Written 2026-12-13 by a language model (Claude). Not human-checked. Research only; no clinical claim.
Rule: protocol/IMMUNOTHERAPY-SIGNATURE-PNI-REPLAY-PREREG.md, committed with this script before the run.
One run, one analysis. numpy + standard library only.
    python sim/immunotherapy-signature-pni_replay.py --selftest
    python sim/immunotherapy-signature-pni_replay.py --run DATA_DIR --out RESULT.json
DATA_DIR holds the three files named in SHA (GEO supplementary counts, GEO series matrix, Supplementary Table 1 of the paper).
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import itertools
import json
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

import numpy as np

COUNTS = "GSE289743_Raw_counts_RNAseq_18139NR-R.csv.gz"
MATRIX = "GSE289743_series_matrix.txt.gz"
SIGX = "41586_2025_9370_MOESM2_ESM.xlsx"
SHA = {COUNTS: "7fef19fc1b9e6d62b5fa44045b50e281ad45ab6e6aa539435e28856784153e2f",
       MATRIX: "cc3851d3a84adf3165794a7ce183cc2f660ff9138a7b40c0ea5dd847dc5af27c",
       SIGX: "2a454fd2c7b6a04b9ac40cafc7c2b9ef1d408d9677501c71a65ff4c68a25c76e"}  # pinned before the run
B, SEED, ALPHA, MIN_SIG, MAX_ENUM = 10000, 20261213, 0.05, 30, 20000
# Positive control fixed before the run (not a claim of the paper): 18-gene T-cell-inflamed profile, Ayers et al., J Clin Invest 2017, unweighted.
GEP18 = ["CCL5", "CD27", "CD274", "CD276", "CD8A", "CMKLR1", "CXCL9", "CXCR6", "HLA-DQA1", "HLA-DRB1", "HLA-E", "IDO1", "LAG3", "NKG7",
         "PDCD1LG2", "PSMB10", "STAT1", "TIGIT"]


def read_signature(path):
    """Column C ('GeneSymbol') of the single sheet of Supplementary Table 1, rows after the header row."""
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    z = zipfile.ZipFile(path)
    ss = ["".join(t.text or "" for t in si.iter(ns + "t")) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    col, seen_header = [], False
    for row in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(ns + "row"):
        for c in row:
            if re.match(r"[A-Z]+", c.get("r")).group() != "C":
                continue
            v = c.find(ns + "v")
            if v is None:
                continue
            val = ss[int(v.text)] if c.get("t") == "s" else v.text
            if val == "GeneSymbol":
                seen_header = True
            elif seen_header and val.strip():
                col.append(val.strip())
    return list(dict.fromkeys(col))


def read_meta(path):
    rows = {}
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as fh:
        for ln in fh:
            if ln.startswith("!Sample_title") or ln.startswith("!Sample_characteristics_ch1"):
                v = [x.strip('"') for x in ln.rstrip("\n").split("\t")[1:]]
                key = "title" if ln.startswith("!Sample_title") else v[0].split(":")[0].strip()
                rows[key] = [x.split(":", 1)[1].strip() if key != "title" else x for x in v]
    return {t: {"time": a, "response": b, "patient": c} for t, a, b, c in zip(rows["title"], rows["sample.collection.time"], rows["response"], rows["patient.id"])}


def read_counts(path):
    with gzip.open(path, "rt", encoding="utf-8", newline="") as fh:
        rd = csv.reader(fh)
        head = next(rd)
        sym, M = [], []
        for r in rd:
            sym.append(r[1])
            M.append(r[2:])
    return head[2:], sym, np.array(M, dtype=float)


def prepare(samples, sym, C, keep):
    """log2(CPM+1) of the kept samples; one row per gene symbol (largest total kept); genes with >= 10 reads in >= 5 kept samples."""
    C = C[:, [samples.index(s) for s in keep]]
    lib = C.sum(axis=0)
    ok = np.array([bool(s) and s != "NA" for s in sym])
    tot = C.sum(axis=1)
    best = {}
    for i in np.flatnonzero(ok):
        if sym[i] not in best or tot[i] > tot[best[sym[i]]]:
            best[sym[i]] = i
    idx = np.array(sorted(best.values()))
    idx = idx[(C[idx] >= 10).sum(axis=1) >= 5]
    X = np.log2(C[idx] / lib * 1e6 + 1.0)
    return [sym[i] for i in idx], X


def snr(X, y):
    """GSEA signal-to-noise, class 1 minus class 0, with the GSEA floor on the standard deviation (0.2 x |mean|, minimum 0.2)."""
    a, b = X[:, y == 1], X[:, y == 0]
    ma, mb = a.mean(axis=1), b.mean(axis=1)
    sa = np.maximum(a.std(axis=1, ddof=1) if a.shape[1] > 1 else np.zeros(len(ma)), 0.2 * np.abs(ma))
    sb = np.maximum(b.std(axis=1, ddof=1) if b.shape[1] > 1 else np.zeros(len(mb)), 0.2 * np.abs(mb))
    sa, sb = np.where(sa == 0, 0.2, sa), np.where(sb == 0, 0.2, sb)
    return (ma - mb) / (sa + sb)


def es_from_order(r_sorted, hit_sorted):
    """Weighted Kolmogorov-Smirnov enrichment score of GSEA (weight 1), signed; positive = set near the top (class 1)."""
    w = np.abs(r_sorted) * hit_sorted
    tw = w.sum()
    nm = len(r_sorted) - hit_sorted.sum()
    if tw == 0 or nm == 0:
        return 0.0
    dev = np.cumsum(w) / tw - np.cumsum(1 - hit_sorted) / nm
    return float(dev[np.argmax(np.abs(dev))])


def es(r, idx):
    order = np.argsort(-r, kind="stable")
    hit = np.zeros(len(r))
    hit[idx] = 1.0
    return es_from_order(r[order], hit[order])


def zscore_mean(X, idx):
    S = X[idx]
    sd = S.std(axis=1, keepdims=True)
    return np.where(sd > 0, (S - S.mean(axis=1, keepdims=True)) / np.where(sd > 0, sd, 1), 0.0).mean(axis=0)


def auc_high(s, y):
    """P(score of a class-1 sample > score of a class-0 sample); ties count 1/2."""
    d = s[y == 1][:, None] - s[y == 0][None, :]
    return float(((d > 0).sum() + 0.5 * (d == 0).sum()) / d.size)


def strata(X):
    """Decile of mean log-expression x tertile of standard deviation, across the analysed samples."""
    m, s = X.mean(axis=1), X.std(axis=1)
    return np.searchsorted(np.quantile(m, np.linspace(0, 1, 11)[1:-1]), m) * 3 + np.searchsorted(np.quantile(s, [1 / 3, 2 / 3]), s)


def matched_panels(st, idx, rng, b):
    """b random panels: for each signature gene one other gene of the same stratum, without replacement inside a panel, signature excluded."""
    excl = set(idx.tolist())
    pools = {s: np.array([i for i in np.flatnonzero(st == s) if i not in excl]) for s in set(st[idx].tolist())}
    need = {s: int((st[idx] == s).sum()) for s in pools}
    for s in pools:
        if len(pools[s]) < need[s]:
            raise SystemExit(f"stratum {s} too small for matching")
    return [np.concatenate([rng.choice(pools[s], size=need[s], replace=False) for s in sorted(pools)]) for _ in range(b)]


def relabelings(patients, y_pat, rng):
    """All assignments of the class-1 label to the same number of patients (exact) if <= MAX_ENUM, else B random ones (plus the observed)."""
    n, k = len(patients), int(sum(y_pat))
    total = 1
    for i in range(k):
        total = total * (n - i) // (i + 1)
    if total <= MAX_ENUM:
        return [np.array(c) for c in itertools.combinations(range(n), k)], True
    obs = np.flatnonzero(np.array(y_pat) == 1)
    return [obs] + [np.sort(rng.choice(n, size=k, replace=False)) for _ in range(B)], False


def analyse(genes, X, y, pat, sig, seed):
    """y: 1 = the class in which enrichment is claimed. Returns the statistics for one gene set."""
    pos = {g: i for i, g in enumerate(genes)}
    found = [g for g in sig if g in pos]
    idx = np.array([pos[g] for g in found], dtype=int)
    out = {"genes_listed": len(sig), "genes_found": len(found), "genes_missing": [g for g in sig if g not in pos]}
    if len(found) < 2:
        return out
    rng = np.random.default_rng(seed)
    r = snr(X, y)
    order = np.argsort(-r, kind="stable")
    rs = r[order]
    rank_of = np.empty(len(r), dtype=int)
    rank_of[order] = np.arange(len(r))

    def es_idx(ix):
        hit = np.zeros(len(r))
        hit[rank_of[ix]] = 1.0
        return es_from_order(rs, hit)

    obs_es = es_idx(idx)
    sc = zscore_mean(X, idx)
    obs_auc = auc_high(sc, y)
    panels = matched_panels(strata(X), idx, rng, B)
    null_es = np.array([es_idx(p) for p in panels])
    null_auc = np.array([auc_high(zscore_mean(X, p), y) for p in panels])
    patients = list(dict.fromkeys(pat))
    y_pat = [int(y[[i for i, q in enumerate(pat) if q == p][0]]) for p in patients]
    for p, v in zip(patients, y_pat):
        if any(int(y[i]) != v for i, q in enumerate(pat) if q == p):
            raise SystemExit("a patient has samples in both classes")
    pidx = np.array([patients.index(q) for q in pat])
    rel, exact = relabelings(patients, y_pat, rng)
    perm_es, perm_auc = np.empty(len(rel)), np.empty(len(rel))
    for j, ones in enumerate(rel):
        yp = np.isin(pidx, ones).astype(int)
        perm_es[j] = es(snr(X, yp), idx)
        perm_auc[j] = auc_high(sc, yp)
    eps = 1e-12
    out.update({
        "n_genes_universe": len(genes), "n_samples": int(len(y)), "n_class1_samples": int(y.sum()), "n_patients": len(patients), "n_class1_patients": int(sum(y_pat)),
        "ES": obs_es, "AUC_mean_z": obs_auc,
        "E1_matched_random_panels": {"b": B, "ES_null_mean": float(null_es.mean()), "ES_null_sd": float(null_es.std(ddof=1)), "ES_null_p95": float(np.quantile(null_es, 0.95)),
                                     "p_ES": float((1 + (null_es >= obs_es - eps).sum()) / (B + 1)),
                                     "AUC_null_mean": float(null_auc.mean()), "AUC_null_p95": float(np.quantile(null_auc, 0.95)),
                                     "p_AUC": float((1 + (null_auc >= obs_auc - eps).sum()) / (B + 1))},
        "E2_patient_relabelling": {"n_relabelings": len(rel), "exact_enumeration": exact, "ES_null_mean": float(perm_es.mean()), "ES_null_p95": float(np.quantile(perm_es, 0.95)),
                                   "p_ES": float((perm_es >= obs_es - eps).mean()), "AUC_null_p95": float(np.quantile(perm_auc, 0.95)),
                                   "p_AUC": float((perm_auc >= obs_auc - eps).mean())}})
    return out


def verdict(a):
    if a["genes_found"] < MIN_SIG:
        return "INCONCLUSIVE"
    p1, p2 = a["E1_matched_random_panels"]["p_ES"], a["E2_patient_relabelling"]["p_ES"]
    if a["ES"] <= 0:
        return "NOT_CONFIRMED"
    if p1 <= ALPHA and p2 <= ALPHA:
        return "CONFIRMED"
    if p1 <= ALPHA:
        return "CONFIRMED_AGAINST_RANDOM_GENES_ONLY"
    if p2 <= ALPHA:
        return "NOT_SPECIFIC"
    return "NOT_CONFIRMED"


def run(d, out):
    for f, s in SHA.items():
        if hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest() != s:
            raise SystemExit(f"{f} differs from the pinned file")
    meta = read_meta(os.path.join(d, MATRIX))
    samples, sym, C = read_counts(os.path.join(d, COUNTS))
    sig = read_signature(os.path.join(d, SIGX))
    counts = {}
    for s in samples:
        k = meta[s]["time"] + " / " + meta[s]["response"]
        counts[k] = counts.get(k, 0) + 1
    keep = [s for s in samples if meta[s]["time"] == "Pre-treatment"]
    genes, X = prepare(samples, sym, C, keep)
    nr = np.array([1 if meta[s]["response"] == "Non-responders" else 0 for s in keep])
    pat = [meta[s]["patient"] for s in keep]
    r1 = analyse(genes, X, nr, pat, sig, SEED)
    r1["verdict"] = verdict(r1)
    r1["as_strong_as_stated_p_le_0.01_both"] = bool(r1.get("ES", 0) > 0 and r1["E1_matched_random_panels"]["p_ES"] <= 0.01 and r1["E2_patient_relabelling"]["p_ES"] <= 0.01) if "ES" in r1 else False
    pc = analyse(genes, X, 1 - nr, pat, GEP18, SEED + 1)
    res = {"written_by": "a language model (Claude), not human-checked", "paper": "Baruch et al., Nature 2025, PMID 40836096, doi 10.1038/s41586-025-09370-8",
           "data": "GEO GSE289743 (counts, series matrix); Supplementary Table 1 of the paper", "files_sha256": SHA,
           "E0_sample_counts": counts, "E0_pretreatment_samples": len(keep), "E0_signature_genes_in_table": len(sig), "E0_paper_says_genes": 46,
           "R1_signature_enriched_in_nonresponders": r1, "E3_positive_control_GEP18_enriched_in_responders": pc}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "files_sha256"}, indent=1))
    return 0


def selftest():
    rng = np.random.default_rng(5)
    ok = []
    r = np.arange(10, 0, -1).astype(float) - 5.5
    ok.append(("ES is positive and maximal when the set is the top of the ranking", es(r, np.array([0, 1])) > 0.99))
    ok.append(("ES is negative when the set is the bottom of the ranking", es(r, np.array([8, 9])) < -0.99))
    G, pats = 3000, [f"P{i}" for i in range(15)]
    pat = pats + pats[:2]                      # two patients with two samples, as in the real labels
    y = np.array([1 if int(p[1:]) < 5 else 0 for p in pat])
    base = rng.uniform(1, 9, G)[:, None]
    X = base + rng.normal(0, 1, (G, len(pat))) * rng.uniform(0.3, 1.5, G)[:, None]
    genes = [f"g{i}" for i in range(G)]
    sig = [f"g{i}" for i in range(0, 80, 2)]
    Xp = X.copy()
    Xp[[genes.index(g) for g in sig]] += 1.6 * y
    global B
    keep_b, B = B, 400
    a = analyse(genes, Xp, y, pat, sig, 1)
    ok.append(("planted signature: ES > 0, p <= 0.05 under both nulls", a["ES"] > 0 and a["E1_matched_random_panels"]["p_ES"] <= 0.05 and a["E2_patient_relabelling"]["p_ES"] <= 0.05 and verdict(a) == "CONFIRMED"))
    ok.append(("patient relabelling is exact: C(15,5) = 3003", a["E2_patient_relabelling"]["n_relabelings"] == 3003 and a["E2_patient_relabelling"]["exact_enumeration"]))
    n = analyse(genes, X, y, pat, sig, 2)
    ok.append(("no planted effect: not CONFIRMED", verdict(n) != "CONFIRMED" and n["E1_matched_random_panels"]["p_ES"] > 0.01))
    # a whole-sample shift carried by every gene (a global axis): random panels show it too, so E1 must not call it specific
    Xg = X + 1.2 * y * rng.uniform(0.5, 1.5, G)[:, None]
    g = analyse(genes, Xg, y, pat, sig, 3)
    ok.append(("global shift shared by all genes: E1 does not call the set specific", g["E1_matched_random_panels"]["p_ES"] > 0.05))
    B = keep_b
    st = strata(X)
    ok.append(("strata span deciles x tertiles", st.min() >= 0 and st.max() <= 29 and len(set(st.tolist())) > 20))
    p = matched_panels(st, np.arange(40), np.random.default_rng(0), 5)
    ok.append(("matched panels: same size, same strata, no signature gene, no duplicate", all(len(q) == 40 and len(set(q.tolist())) == 40 and min(q) >= 40 and sorted(st[q].tolist()) == sorted(st[:40].tolist()) for q in p)))
    s = np.r_[rng.normal(1, 1, 8), rng.normal(-1, 1, 20)]
    ok.append(("auc_high > 0.5 when class 1 scores higher; 0.5 on ties", auc_high(s, np.r_[np.ones(8), np.zeros(20)].astype(int)) > 0.8 and auc_high(np.zeros(6), np.array([1, 1, 0, 0, 0, 0])) == 0.5))
    for name, c in ok:
        print("PASS" if c else "FAIL", name)
    print(f"\nIMMUNOTHERAPY-SIGNATURE-PNI REPLAY SELF-TEST: {sum(bool(c) for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
