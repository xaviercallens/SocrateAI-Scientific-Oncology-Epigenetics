#!/usr/bin/env python3
"""Replay of Yang et al., J Clin Invest 2026 (PMID 42809629, doi 10.1172/JCI208317): what the deposited RNA-seq (GEO GSE281562,
CD34+ bone-marrow cells of MDS patients before azacitidine) says about three statements of the paper on gene expression and response.

  R1  "transcriptional profiles alone failed to distinguish responders"       -> cross-validated expression-only classifier
  R2  "a supervised analysis approach identified only 25 DEGs"                -> negative-binomial test (pydeseq2), platform + response
  R3  responders have "a lower degree of inflammation"                        -> Hallmark Inflammatory Response score against
                                                                                 10,000 expression-matched random panels
The methylation statements (AUC 0.82, 0.93, 0.88; cluster VI) are NOT replayed: the ERRBS archive (GSE281610) is 20 GB.

Written 2026-12-13 by a language model (Claude). Not human-checked. Research only; no clinical claim.
Rule: protocol/EPIGENETIC-THERAPY-REPLAY-PREREG.md, committed with this script before the run. One run, one analysis.
Needs numpy, scipy, pandas, pydeseq2 (scratch environment; versions printed in the output).
    python sim/epigenetic_therapy_replay.py --selftest
    python sim/epigenetic_therapy_replay.py --run DATA_DIR --out RESULT.json
DATA_DIR holds the four pinned files (names in SHA below).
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
import tarfile
import tempfile

import numpy as np

SHA = {"GSE281562_RAW.tar": "0dae6b0af93df9c6aa9773f62d9a537df77f71a4d9a4366fb3172792d943ff0e",
       "GSE281562_family.soft.gz": "c6ee34d83b561989eac8924b82ef96a84e175044fb7fc65ff4838e27046dae57",
       "MSigDB_Hallmark_2020.txt": "4275592957a1587652092bb398cf77216fde5b8daa2aedaa0e016f7d10bbdb81",
       "gencode.v19.annotation.gtf.gz": "9909e8123a40eca090c3f8e501633f7cc65cd6c4adb83b95009745eca3564d70"}  # pinned before the run
SEED = 20261213
MIN_COUNT, MIN_SAMPLES = 10, 20            # gene filter: at least 10 reads in at least 20 of the labelled samples
# R1
TOPK, FOLDS, REPEATS, R1_PERM = 200, 5, 5, 1000
R1_CONFIRM_BELOW, R1_REFUTE_FROM, ALPHA = 0.65, 0.70, 0.05
N_PCS, PCA_PERM = 5, 2000
PLANT_GENES, PLANT_DELTAS, PLANT_DRAWS = 100, (0.4, 0.8), 20
# R2
PAPER_DEGS, PADJ, LFC = 25, 0.05, float(np.log2(1.5))
R2_FEW_MAX, R2_REFUTE_ABOVE = 125, 250
# R3
PRIMARY = "Inflammatory Response"
SECONDARY = ("TNF-alpha Signaling via NF-kB", "Interferon Gamma Response", "Interferon Alpha Response", "IL-6/JAK/STAT3 Signaling")
B_PANELS, R3_PERM = 10000, 2000


# ---------------------------------------------------------------- reading
def read_soft(path):
    """One dict per sample: gsm, title, platform, responder (or None), sex, individual."""
    out, cur = [], None
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as fh:
        for ln in fh:
            ln = ln.rstrip("\n")
            if ln.startswith("^SAMPLE = "):
                cur = {"gsm": ln.split(" = ", 1)[1].strip(), "responder": None, "sex": None, "individual": None, "platform": None, "title": None}
                out.append(cur)
            elif cur is not None and ln.startswith("!Sample_title = "):
                cur["title"] = ln.split(" = ", 1)[1].strip()
            elif cur is not None and ln.startswith("!Sample_platform_id = "):
                cur["platform"] = ln.split(" = ", 1)[1].strip()
            elif cur is not None and ln.startswith("!Sample_characteristics_ch1 = "):
                k, _, v = ln.split(" = ", 1)[1].partition(":")
                k, v = k.strip().lower(), v.strip()
                if k == "responder":
                    cur["responder"] = v
                elif k == "sex":
                    cur["sex"] = v
                elif k in ("individual", "genotype"):
                    cur["individual"] = v
    return out


def read_tar(path):
    """{gsm: (gene_ids, counts)} from the featureCounts files (two columns: gene id, count; '#' and header lines skipped)."""
    out = {}
    with tarfile.open(path) as tf:
        for m in tf.getmembers():
            if not m.isfile():
                continue
            name = os.path.basename(m.name)
            gsm = name.split("_", 1)[0]
            raw = tf.extractfile(m).read()
            txt = gzip.decompress(raw).decode("utf-8", errors="replace") if name.endswith(".gz") else raw.decode("utf-8", errors="replace")
            ids, vals = [], []
            for ln in txt.splitlines():
                if not ln or ln.startswith("#"):
                    continue
                p = ln.split("\t")
                try:
                    v = int(float(p[-1]))
                except ValueError:
                    continue                      # header line
                ids.append(p[0])
                vals.append(v)
            out[gsm] = (ids, np.array(vals, dtype=np.int64))
    return out


def read_gtf_names(path):
    """Ensembl gene id (with version, as in the count files) -> gene symbol, from the 'gene' rows."""
    m = {}
    rg, rn = re.compile(r'gene_id "([^"]+)"'), re.compile(r'gene_name "([^"]+)"')
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as fh:
        for ln in fh:
            if ln.startswith("#"):
                continue
            p = ln.split("\t", 9)
            if len(p) < 9 or p[2] != "gene":
                continue
            a, b = rg.search(p[8]), rn.search(p[8])
            if a and b:
                m[a.group(1)] = b.group(1)
    return m


def read_sets(path):
    s = {}
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            p = ln.rstrip("\n").split("\t")
            if len(p) > 2:
                s[p[0].strip()] = [g.strip() for g in p[1:] if g.strip()]
    return s


def load(d):
    meta = read_soft(os.path.join(d, "GSE281562_family.soft.gz"))
    tar = read_tar(os.path.join(d, "GSE281562_RAW.tar"))
    names = read_gtf_names(os.path.join(d, "gencode.v19.annotation.gtf.gz"))
    sets = read_sets(os.path.join(d, "MSigDB_Hallmark_2020.txt"))
    lab = [m for m in meta if m["responder"] in ("Responder", "NonResp") and m["gsm"] in tar]
    ids = tar[lab[0]["gsm"]][0]
    for m in lab:
        if tar[m["gsm"]][0] != ids:
            raise SystemExit(f"gene ids differ between files ({m['gsm']})")
    C = np.column_stack([tar[m["gsm"]][1] for m in lab])
    y = np.array([1 if m["responder"] == "Responder" else 0 for m in lab])
    plat = np.array([m["platform"] for m in lab])
    sex = np.array([m["sex"] or "NA" for m in lab])
    return {"C": C, "ids": ids, "y": y, "plat": plat, "sex": sex, "names": names, "sets": sets,
            "n_samples_in_series": len(meta), "n_files_in_tar": len(tar), "gsm": [m["gsm"] for m in lab]}


# ---------------------------------------------------------------- statistics
def prep(C, plat):
    """Filter, log2(CPM + 1) on the library size of all genes, then z-score each gene inside each platform (no label used)."""
    keep = (C >= MIN_COUNT).sum(axis=1) >= min(MIN_SAMPLES, C.shape[1])
    lib = C.sum(axis=0).astype(float)
    L = np.log2(C[keep] / lib[None, :] * 1e6 + 1.0)
    Z = np.zeros_like(L)
    for p in np.unique(plat):
        j = plat == p
        S = L[:, j]
        sd = S.std(axis=1, keepdims=True)
        Z[:, j] = np.where(sd > 0, (S - S.mean(axis=1, keepdims=True)) / np.where(sd > 0, sd, 1), 0.0)
    return keep, L, Z


def auc_high(s, y):
    """P(score of a responder > score of a non-responder); ties count 1/2."""
    a, b = s[y == 1], s[y == 0]
    if len(a) == 0 or len(b) == 0:
        return np.nan
    d = a[:, None] - b[None, :]
    return float(((d > 0).sum() + 0.5 * (d == 0).sum()) / d.size)


def pooled_auc_low(s, y, plat):
    """P(responder score < non-responder score) inside each platform, averaged with weights = platform size."""
    vals, w = [], []
    for p in np.unique(plat):
        j = plat == p
        vals.append(1.0 - auc_high(s[j], y[j]))
        w.append(int(j.sum()))
    return float(np.average(vals, weights=w)), dict(zip([str(p) for p in np.unique(plat)], vals))


def perm_within(y, plat, rng):
    out = y.copy()
    for p in np.unique(plat):
        j = np.where(plat == p)[0]
        out[j] = y[rng.permutation(j)]
    return out


def welch_t(Z, y):
    a, b = Z[:, y == 1], Z[:, y == 0]
    va, vb = a.var(axis=1, ddof=1) / a.shape[1], b.var(axis=1, ddof=1) / b.shape[1]
    den = np.sqrt(va + vb)
    return np.where(den > 0, (a.mean(axis=1) - b.mean(axis=1)) / np.where(den > 0, den, 1), 0.0)


def folds(y, plat, rng):
    """Stratified on label x platform: each stratum is shuffled and dealt round-robin into FOLDS folds."""
    f = np.empty(len(y), dtype=int)
    k = 0
    for p in np.unique(plat):
        for c in (0, 1):
            j = np.where((plat == p) & (y == c))[0]
            j = j[rng.permutation(len(j))]
            for i in j:
                f[i] = k % FOLDS
                k += 1
    return f


def cv_auc(Z, y, plat, rng, topk=TOPK, repeats=REPEATS):
    """Mean test-fold AUC. In each training fold: Welch t per gene, the topk genes by |t|, score = sum of t x z on the test fold."""
    vals = []
    for _ in range(repeats):
        f = folds(y, plat, rng)
        for k in range(FOLDS):
            tr, te = f != k, f == k
            if y[te].min() == y[te].max():
                continue
            t = welch_t(Z[:, tr], y[tr])
            top = np.argsort(-np.abs(t))[:topk]
            vals.append(auc_high(t[top] @ Z[top][:, te], y[te]))
    return float(np.mean(vals))


def pca_stat(Z, y):
    """Largest |AUC - 0.5| over the first N_PCS principal components of the samples."""
    X = Z - Z.mean(axis=1, keepdims=True)
    _, s, vt = np.linalg.svd(X, full_matrices=False)
    aucs = [auc_high(vt[i], y) for i in range(min(N_PCS, vt.shape[0]))]
    return vt[:N_PCS], aucs, (s[:N_PCS] ** 2 / (s ** 2).sum()).tolist()


def strata(L, det):
    """Expression decile x detection tertile of every gene."""
    mean = L.mean(axis=1)
    dq = np.searchsorted(np.quantile(mean, np.linspace(0, 1, 11)[1:-1]), mean)
    tq = np.searchsorted(np.quantile(det, [1 / 3, 2 / 3]), det)
    return dq * 3 + tq


def panel_test(Z, st, idx, y, plat, rng, b_panels=B_PANELS, n_perm=R3_PERM):
    obs, per = pooled_auc_low(Z[idx].mean(axis=0), y, plat)
    excl = set(idx.tolist())
    pools = {}
    for i, s in enumerate(st):
        if i not in excl:
            pools.setdefault(int(s), []).append(i)
    pools = {s: np.array(v) for s, v in pools.items()}
    need = [int(st[i]) for i in idx if int(st[i]) in pools]
    null = np.empty(b_panels)
    for b in range(b_panels):
        panel = np.array([pools[s][rng.integers(len(pools[s]))] for s in need])
        null[b] = pooled_auc_low(Z[panel].mean(axis=0), y, plat)[0]
    sc = Z[idx].mean(axis=0)
    perm = np.array([pooled_auc_low(sc, perm_within(y, plat, rng), plat)[0] for _ in range(n_perm)])
    return {"n_genes": int(len(idx)), "n_genes_matched": len(need), "pooled_auc_low": obs, "auc_low_by_platform": per,
            "random_panels": {"b": b_panels, "mean": float(null.mean()), "sd": float(null.std(ddof=1)), "p05": float(np.quantile(null, 0.05)),
                              "p95": float(np.quantile(null, 0.95)), "share_ge_observed": float((1 + (null >= obs).sum()) / (b_panels + 1)),
                              "share_le_observed": float((1 + (null <= obs).sum()) / (b_panels + 1))},
            "label_permutation": {"b": n_perm, "p_one_sided_lower_in_responders": float((1 + (perm >= obs).sum()) / (n_perm + 1))}}


def deseq(C, gene_ids, y, plat, with_platform=True):
    import pandas as pd
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    cols = [f"S{i}" for i in range(C.shape[1])]
    df = pd.DataFrame(C.T, index=cols, columns=list(gene_ids))
    levels = {p: f"P{i}" for i, p in enumerate(sorted(set(plat.tolist())))}
    meta = pd.DataFrame({"platform": [levels[p] for p in plat], "response": ["R" if v == 1 else "NR" for v in y]}, index=cols)
    design = "~platform + response" if (with_platform and len(levels) > 1) else "~response"
    dds = DeseqDataSet(counts=df, metadata=meta, design=design, quiet=True)
    dds.deseq2()
    st = DeseqStats(dds, contrast=["response", "R", "NR"], quiet=True)
    st.summary()
    return st.results_df.copy(), design


def count_degs(r):
    up = r[(r.padj <= PADJ) & (r.log2FoldChange >= LFC)]
    dn = r[(r.padj <= PADJ) & (r.log2FoldChange <= -LFC)]
    return up, dn


# ---------------------------------------------------------------- verdicts (written before the run)
def verdict_r1(auc, p):
    if auc >= R1_REFUTE_FROM and p <= ALPHA:
        return "REFUTED"                      # expression alone does distinguish responders in these data
    if auc < R1_CONFIRM_BELOW or p > ALPHA:
        return "CONFIRMED"                    # expression alone does not distinguish responders, as the paper says
    return "INCONCLUSIVE"


def verdict_r2(n):
    return "CONFIRMED" if n <= R2_FEW_MAX else ("REFUTED" if n > R2_REFUTE_ABOVE else "INCONCLUSIVE")


def verdict_r3(p_perm, share):
    if p_perm > ALPHA:
        return "NOT_CONFIRMED"
    return "CONFIRMED_SPECIFIC" if share <= ALPHA else "ASSOCIATED_NOT_SPECIFIC"


# ---------------------------------------------------------------- run
def analyse(D, quick=False):
    import scipy
    from scipy.stats import fisher_exact
    rng = np.random.default_rng(SEED)
    C, y, plat = D["C"], D["y"], D["plat"]
    keep, L, Z = prep(C, plat)
    ids = [g for g, k in zip(D["ids"], keep) if k]
    Ck = C[keep]
    res = {"written_by": "a language model (Claude), not human-checked", "numpy": np.__version__, "scipy": scipy.__version__}
    # E0 descriptive
    tab = {str(p): {"responders": int(((plat == p) & (y == 1)).sum()), "non_responders": int(((plat == p) & (y == 0)).sum())} for p in np.unique(plat)}
    sx = [[int(((D["sex"] == s) & (y == c)).sum()) for c in (1, 0)] for s in ("Male", "Female")]
    pf = [[tab[p]["responders"], tab[p]["non_responders"]] for p in tab]
    res["E0"] = {"samples_in_series": D["n_samples_in_series"], "files_in_tar": D["n_files_in_tar"], "labelled_MDS": int(len(y)),
                 "responders": int(y.sum()), "non_responders": int((1 - y).sum()), "by_platform": tab,
                 "platform_x_response_fisher_p": float(fisher_exact(pf)[1]) if len(pf) == 2 else None,
                 "sex_x_response": {"male_R_NR": sx[0], "female_R_NR": sx[1], "fisher_p": float(fisher_exact(sx)[1])},
                 "genes_total": int(C.shape[0]), "genes_after_filter": int(keep.sum())}
    # R1
    nperm = 20 if quick else R1_PERM
    obs = cv_auc(Z, y, plat, rng)
    null = np.array([cv_auc(Z, perm_within(y, plat, rng), plat, rng) for _ in range(nperm)])
    p1 = float((1 + (null >= obs).sum()) / (nperm + 1))
    pcs, aucs, ve = pca_stat(Z, y)
    pobs = float(np.max(np.abs(np.array(aucs) - 0.5)))
    npc = 20 if quick else PCA_PERM
    pnull = np.array([np.max(np.abs(np.array([auc_high(v, yp) for v in pcs]) - 0.5)) for yp in (perm_within(y, plat, rng) for _ in range(npc))])
    plant = {}
    for delta in PLANT_DELTAS:
        v = []
        for _ in range(3 if quick else PLANT_DRAWS):
            yp = perm_within(y, plat, rng)
            Zp = Z.copy()
            g = rng.choice(Z.shape[0], size=min(PLANT_GENES, Z.shape[0]), replace=False)
            Zp[np.ix_(g, np.where(yp == 1)[0])] += delta
            v.append(cv_auc(Zp, yp, plat, rng))
        plant[f"delta_{delta}"] = {"draws": len(v), "mean_cv_auc": float(np.mean(v)), "min": float(np.min(v)),
                                   "share_at_or_above_refute_threshold": float(np.mean(np.array(v) >= R1_REFUTE_FROM))}
    res["R1"] = {"cv_auc": obs, "topk": TOPK, "folds": FOLDS, "repeats": REPEATS,
                 "label_permutation": {"b": nperm, "mean": float(null.mean()), "p95": float(np.quantile(null, 0.95)), "p_one_sided": p1},
                 "verdict": verdict_r1(obs, p1),
                 "descriptive_other_topk": {str(k): cv_auc(Z, y, plat, np.random.default_rng(SEED + k), topk=k) for k in (50, 1000)},
                 "R1b_pca": {"auc_high_by_pc": aucs, "variance_share": ve, "max_abs_auc_minus_half": pobs,
                             "p_label_permutation": float((1 + (pnull >= pobs).sum()) / (npc + 1)), "b": npc},
                 "sensitivity_planted_signal": {"genes": PLANT_GENES, "unit": "within-platform z", **plant}}
    # R3
    sym = [D["names"].get(g, "") for g in ids]
    mean_count = Ck.mean(axis=1)
    best = {}
    for i, s in enumerate(sym):
        if s and (s not in best or mean_count[i] > mean_count[best[s]]):
            best[s] = i
    det = (Ck > 0).mean(axis=1)
    st = strata(L, det)
    r3 = {}
    for name in (PRIMARY,) + SECONDARY:
        genes = D["sets"].get(name)
        if genes is None:
            r3[name] = {"error": "gene set not in the file"}
            continue
        idx = np.array(sorted({best[g] for g in genes if g in best}))
        t = panel_test(Z, st, idx, y, plat, rng, 200 if quick else B_PANELS, 200 if quick else R3_PERM)
        t["n_genes_in_set"] = len(genes)
        r3[name] = t
    pr = r3[PRIMARY]
    res["R3"] = {"primary": PRIMARY, "sets": r3,
                 "verdict": verdict_r3(pr["label_permutation"]["p_one_sided_lower_in_responders"], pr["random_panels"]["share_ge_observed"])}
    # R2 (last: the slow part)
    import pydeseq2
    r, design = deseq(Ck, ids, y, plat, True)
    up, dn = count_degs(r)
    n = int(len(up) + len(dn))
    r0, _ = deseq(Ck, ids, y, plat, False)
    up0, dn0 = count_degs(r0)
    top = r.dropna(subset=["padj"]).sort_values("padj").head(30)
    res["R2"] = {"pydeseq2": pydeseq2.__version__, "design": design, "genes_tested": int(r.padj.notna().sum()), "n_degs": n,
                 "up_in_responders": int(len(up)), "down_in_responders": int(len(dn)), "paper_n_degs": PAPER_DEGS, "verdict": verdict_r2(n),
                 "padj_le_0.05_any_fold_change": int((r.padj <= PADJ).sum()),
                 "descriptive_without_platform_term": {"n_degs": int(len(up0) + len(dn0)), "padj_le_0.05_any_fold_change": int((r0.padj <= PADJ).sum())},
                 "degs": [{"id": g, "symbol": D["names"].get(g, ""), "log2fc": float(x.log2FoldChange), "padj": float(x.padj)}
                          for g, x in __import__("pandas").concat([up, dn]).sort_values("padj").iterrows()][:300],
                 "top30_by_padj": [{"id": g, "symbol": D["names"].get(g, ""), "log2fc": float(x.log2FoldChange), "padj": float(x.padj)} for g, x in top.iterrows()]}
    return res


def run(d, out):
    sha = {}
    for f, s in SHA.items():
        h = hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()
        if h != s:
            raise SystemExit(f"{f} differs from the pinned file")
        sha[f] = h
    res = analyse(load(d))
    res["files_sha256"] = sha
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    short = json.loads(json.dumps(res))
    short["R2"].pop("degs", None)
    short.pop("files_sha256", None)
    print(json.dumps(short, indent=1))
    print("\nVERDICTS  R1:", res["R1"]["verdict"], " R2:", res["R2"]["verdict"], " R3:", res["R3"]["verdict"])
    return 0


# ---------------------------------------------------------------- self-test on synthetic data
def synth_dir(d, rng, n_genes=1500, effect=True):
    """Writes the four input files in the real formats, with a planted response signal in 60 genes when effect is True."""
    n = 60
    y = np.array([1] * 20 + [0] * 40)
    plat = np.array((["GPLA"] * 8 + ["GPLB"] * 12) + (["GPLA"] * 14 + ["GPLB"] * 26))
    base = rng.gamma(2.0, 150.0, size=n_genes)
    mu = np.tile(base[:, None], (1, n)) * rng.lognormal(0, 0.15, size=(1, n))
    mu[:, plat == "GPLB"] *= rng.lognormal(0, 0.3, size=(n_genes, 1))          # platform effect
    if effect:
        mu[:60, :][:, y == 1] *= 0.4                                           # genes 0..59 lower in responders
    C = rng.negative_binomial(5, 5 / (5 + mu))
    ids = [f"ENSG{i:011d}.1" for i in range(n_genes)]
    with tarfile.open(os.path.join(d, "GSE281562_RAW.tar"), "w") as tf:
        for j in range(n + 2):
            col = C[:, j] if j < n else C[:, 0]
            data = gzip.compress("".join(f"{g}\t{v}\n" for g, v in zip(ids, col)).encode())
            ti = tarfile.TarInfo(f"GSM{j:04d}_featureCounts_X_{j:03d}.txt.gz")
            ti.size = len(data)
            tf.addfile(ti, io.BytesIO(data))
    with gzip.open(os.path.join(d, "GSE281562_family.soft.gz"), "wt") as fh:
        for j in range(n + 2):
            fh.write(f"^SAMPLE = GSM{j:04d}\n!Sample_title = X_{j:03d}\n")
            if j < n:
                fh.write(f"!Sample_characteristics_ch1 = individual: MDS patient\n!Sample_characteristics_ch1 = responder: {'Responder' if y[j] else 'NonResp'}\n")
                fh.write(f"!Sample_characteristics_ch1 = Sex: {'Male' if j % 3 else 'Female'}\n!Sample_platform_id = {plat[j]}\n")
            else:
                fh.write("!Sample_characteristics_ch1 = genotype: Healthy\n!Sample_platform_id = GPLA\n")
    with gzip.open(os.path.join(d, "gencode.v19.annotation.gtf.gz"), "wt") as fh:
        fh.write("##description: synthetic\n")
        for i, g in enumerate(ids):
            fh.write(f'chr1\tX\tgene\t1\t2\t.\t+\t.\tgene_id "{g}"; gene_type "protein_coding"; gene_name "G{i}";\n')
            fh.write(f'chr1\tX\texon\t1\t2\t.\t+\t.\tgene_id "{g}"; gene_name "WRONG{i}";\n')
    with open(os.path.join(d, "MSigDB_Hallmark_2020.txt"), "w", encoding="utf-8") as fh:
        fh.write(PRIMARY + "\t\t" + "\t".join(f"G{i}" for i in range(0, 40)) + "\tABSENT1\n")
        for k, name in enumerate(SECONDARY):
            fh.write(name + "\t\t" + "\t".join(f"G{i}" for i in range(200 + 50 * k, 240 + 50 * k)) + "\n")
    return y, plat


def selftest():
    rng = np.random.default_rng(3)
    ok = []
    y = np.array([1] * 10 + [0] * 30)
    s = np.r_[rng.normal(1, 1, 10), rng.normal(-1, 1, 30)]
    ok.append(("auc_high > 0.8 when responders score higher", auc_high(s, y) > 0.8))
    ok.append(("auc_high = 0.5 for identical scores", auc_high(np.zeros(40), y) == 0.5))
    plat = np.array(["a"] * 20 + ["b"] * 20)
    yy = np.array(([1] * 5 + [0] * 15) * 2)
    yp = perm_within(yy, plat, rng)
    ok.append(("permutation keeps the number of responders inside each platform", yp[:20].sum() == 5 and yp[20:].sum() == 5))
    f = folds(yy, plat, rng)
    ok.append(("folds are balanced and every fold has both classes", all(0 < yy[f == k].sum() < (f == k).sum() for k in range(FOLDS)) and np.bincount(f).max() - np.bincount(f).min() <= 1))
    ok.append(("verdict R1: 0.75 with p 0.01 is REFUTED", verdict_r1(0.75, 0.01) == "REFUTED"))
    ok.append(("verdict R1: 0.60 is CONFIRMED; 0.72 with p 0.2 is CONFIRMED", verdict_r1(0.60, 0.001) == "CONFIRMED" and verdict_r1(0.72, 0.2) == "CONFIRMED"))
    ok.append(("verdict R1: 0.67 with p 0.01 is INCONCLUSIVE", verdict_r1(0.67, 0.01) == "INCONCLUSIVE"))
    ok.append(("verdict R2: 0, 25, 125 CONFIRMED; 200 INCONCLUSIVE; 251 REFUTED", [verdict_r2(n) for n in (0, 25, 125, 200, 251)] == ["CONFIRMED"] * 3 + ["INCONCLUSIVE", "REFUTED"]))
    ok.append(("verdict R3: three outcomes", [verdict_r3(0.2, 0.01), verdict_r3(0.01, 0.2), verdict_r3(0.01, 0.01)] == ["NOT_CONFIRMED", "ASSOCIATED_NOT_SPECIFIC", "CONFIRMED_SPECIFIC"]))
    # end to end on synthetic files in the real formats
    for effect in (True, False):
        with tempfile.TemporaryDirectory() as d:
            y0, p0 = synth_dir(d, np.random.default_rng(11 if effect else 12), effect=effect)
            D = load(d)
            ok.append((f"[effect={effect}] loader: 60 labelled samples, labels and platforms as written", len(D["y"]) == 60 and (D["y"] == y0).all() and (D["plat"] == p0).all()))
            ok.append((f"[effect={effect}] loader: symbols from 'gene' rows only", D["names"]["ENSG00000000000.1"] == "G0"))
            r = analyse(D, quick=True)
            if effect:
                ok.append(("planted signal: R1 cv AUC >= 0.9 and verdict REFUTED", r["R1"]["cv_auc"] >= 0.9 and r["R1"]["verdict"] == "REFUTED"))
                ok.append(("planted signal: DEGs found, most of the 60 planted, lower in responders", r["R2"]["down_in_responders"] >= 40 and r["R2"]["up_in_responders"] <= 10))
                ok.append(("planted signal: primary panel lower in responders and beats random panels", r["R3"]["verdict"] == "CONFIRMED_SPECIFIC" and r["R3"]["sets"][PRIMARY]["pooled_auc_low"] > 0.9))
                ok.append(("planted signal: an untouched secondary panel does not beat random panels", r["R3"]["sets"][SECONDARY[1]]["random_panels"]["share_ge_observed"] > 0.05))
                ok.append(("panel genes absent from the data are dropped (40 of 41)", r["R3"]["sets"][PRIMARY]["n_genes"] == 40 and r["R3"]["sets"][PRIMARY]["n_genes_in_set"] == 41))
            else:
                ok.append(("no signal: R1 verdict CONFIRMED (cv AUC below 0.65 or p above 0.05)", r["R1"]["verdict"] == "CONFIRMED"))
                ok.append(("no signal: at most 5 DEGs, R2 CONFIRMED", r["R2"]["n_degs"] <= 5 and r["R2"]["verdict"] == "CONFIRMED"))
                ok.append(("no signal: R3 not CONFIRMED_SPECIFIC", r["R3"]["verdict"] != "CONFIRMED_SPECIFIC"))
                ok.append(("no signal, planted delta 0.8 in 100 genes is detected by the classifier", r["R1"]["sensitivity_planted_signal"]["delta_0.8"]["mean_cv_auc"] >= 0.8))
    for n, c in ok:
        print("PASS" if c else "FAIL", n)
    print(f"\nEPIGENETIC-THERAPY REPLAY SELF-TEST: {sum(bool(c) for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
