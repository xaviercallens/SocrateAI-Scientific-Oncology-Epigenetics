#!/usr/bin/env python3
"""Replay of two statements of Birla et al., PNAS 2026 (doi 10.1073/pnas.2617943123) on the authors' own public bulk
RNA-seq (GEO GSE320009, U266 myeloma cells, 6 conditions x 3 biological replicates).

Written 2026-12-12 by a language model (Claude). Not human-checked. Rule: protocol/MAIT-ENTEROCOCCUS-REPLAY-PREREG.md
(registered by the commit that holds it, before the run; the owner's merge confirms). Research only, in vitro data, nothing
clinical. Needs numpy and scipy (run it with a Python that has them).

Column to condition map (GEO sample descriptions, verified 2026-12-12: library names A1..A18 = GSM9531719..GSM9531736):
  A1-3 untreated | A4-6 5-A-RU 6.25 uM (titled "Riboflavin" in GEO) | A7-9 E. faecalis | A10-12 E. faecalis + 5-A-RU
  A13-15 E. coli | A16-18 E. coli + 5-A-RU

  python3 -I -B sim/mait_enterococcus_replay.py --selftest
  python3 -I -B sim/mait_enterococcus_replay.py --run --counts GSE320009_gene_count_all_samples.txt.gz --out-json OUT.json
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import sys

import numpy as np
from scipy import stats

COUNTS_SHA = "c71c5c6b397a00f94c29fd986e620a246efd9d92154d40ac98b19c5ac96cd1c3"
GROUPS = {"ctl": [1, 2, 3], "ru": [4, 5, 6], "ef": [7, 8, 9], "ef_ru": [10, 11, 12], "ec": [13, 14, 15], "ec_ru": [16, 17, 18]}
NAMED = ["DEPP1", "MT1G", "BBS12", "FICD", "HILPDA"]   # genes the paper names as higher with E. faecalis than with E. coli
MIN_COUNT, MIN_SAMPLES = 10, 3
EQUIV_LOG2 = 0.585        # |log2 FC| below 1.5-fold counts as "unchanged" for the MR1 statement
B_RAND = 10000
SEED = 20261213
DE_P, DE_LFC = 0.01, 1.5  # the paper's volcano thresholds, descriptive only


def load(path):
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rt") as fh:
        head = fh.readline().rstrip("\n").split("\t")
        ix = {h: i for i, h in enumerate(head)}
        names, mat = [], []
        for ln in fh:
            f = ln.rstrip("\n").split("\t")
            names.append(f[ix["gene_name"]])
            mat.append([float(f[ix[f"A{k}"]]) for k in range(1, 19)])
    return names, np.array(mat)


def normalise(counts):
    keep = (counts >= MIN_COUNT).sum(axis=1) >= MIN_SAMPLES
    c = counts[keep]
    with np.errstate(divide="ignore"):
        lg = np.log(np.where(c > 0, c, np.nan))
    ref = np.nanmean(lg, axis=1)
    ok = np.isfinite(ref)
    ratios = lg[ok] - ref[ok, None]
    size = np.exp(np.nanmedian(ratios, axis=0))
    return keep, np.log2(c / size + 1.0), size


def contrast(L, a, b):
    """log2 fold change (a over b) and Welch t two-sided p per gene; groups are lists of 1-based column ids."""
    A, Bm = L[:, [i - 1 for i in a]], L[:, [i - 1 for i in b]]
    lfc = A.mean(axis=1) - Bm.mean(axis=1)
    t, p = stats.ttest_ind(A, Bm, axis=1, equal_var=False)
    p = np.where(np.isfinite(p), p, 1.0)
    return lfc, p


def bh(p):
    n = len(p)
    o = np.argsort(p)
    q = np.empty(n)
    q[o] = np.minimum.accumulate((p[o] * n / (np.arange(n) + 1))[::-1])[::-1]
    return np.minimum(q, 1.0)


def matched_p(lfc, mean_expr, idx, rng, b=B_RAND):
    """One-sided empirical p of the mean lfc over genes `idx`, against random genes drawn from the same expression decile."""
    deciles = np.quantile(mean_expr, np.linspace(0, 1, 11))
    bins = np.clip(np.searchsorted(deciles, mean_expr, side="right") - 1, 0, 9)
    pools = [np.setdiff1d(np.where(bins == bins[i])[0], idx) for i in idx]
    obs = float(lfc[idx].mean())
    draws = np.array([np.mean([lfc[rng.choice(p)] for p in pools]) for _ in range(b)])
    return obs, float((1 + (draws >= obs).sum()) / (b + 1)), float(draws.mean())


def analyse(names, counts):
    keep, L, size = normalise(counts)
    nm = [n for n, k in zip(names, keep) if k]
    pos = {}
    for i, n in enumerate(nm):
        pos.setdefault(n, i)
    mean_expr = L.mean(axis=1)
    out = {"n_genes_total": len(names), "n_genes_kept": int(keep.sum()), "size_factors": [float(x) for x in size]}
    # sanity (label structure, global expression only): within-condition replicate correlation vs between-condition
    top = np.argsort(mean_expr)[-5000:]
    R = np.corrcoef(L[top].T)
    lab = np.repeat(np.arange(6), 3)
    within = [R[i, j] for i in range(18) for j in range(i + 1, 18) if lab[i] == lab[j]]
    between = [R[i, j] for i in range(18) for j in range(i + 1, 18) if lab[i] != lab[j]]
    flag = []
    for i in range(18):
        w = np.mean([R[i, j] for j in range(18) if j != i and lab[j] == lab[i]])
        bt = max(np.mean([R[i, j] for j in range(18) if lab[j] == g]) for g in range(6) if g != lab[i])
        if w < bt:
            flag.append(f"A{i + 1}")
    out["sanity"] = {"median_within": float(np.median(within)), "median_between": float(np.median(between)), "samples_closer_to_another_condition": flag}
    # P1: MR1 mRNA, E. faecalis + 5-A-RU versus 5-A-RU alone
    lfc, p = contrast(L, GROUPS["ef_ru"], GROUPS["ru"])
    q = bh(p)
    m = pos.get("MR1")
    if m is None:
        out["P1"] = {"status": "MR1_NOT_EXPRESSED_ENOUGH"}
    else:
        A, Bm = L[m, [i - 1 for i in GROUPS["ef_ru"]]], L[m, [i - 1 for i in GROUPS["ru"]]]
        se = np.sqrt(A.var(ddof=1) / 3 + Bm.var(ddof=1) / 3)
        df = 4
        d = float(lfc[m])
        ci = [d - stats.t.ppf(0.95, df) * se, d + stats.t.ppf(0.95, df) * se]
        within = abs(d) < EQUIV_LOG2 and p[m] > 0.05
        out["P1"] = {"log2fc": d, "p": float(p[m]), "ci90": ci, "ci90_inside_bound": bool(ci[0] > -EQUIV_LOG2 and ci[1] < EQUIV_LOG2),
                     "unchanged_by_rule": bool(within), "abs_lfc_rank_among_genes": int((np.abs(lfc) > abs(d)).sum() + 1),
                     "mean_expr_log2": float(mean_expr[m])}
    # descriptive: paper's volcano thresholds
    out["volcano_ef_ru_vs_ru"] = {"n_up": int(((q < DE_P) & (lfc > DE_LFC)).sum()), "n_down": int(((q < DE_P) & (lfc < -DE_LFC)).sum())}
    # P2: five named genes, E. faecalis over E. coli, with and without ligand, against matched random genes
    rng = np.random.default_rng(SEED)
    idx = [pos[g] for g in NAMED if g in pos]
    out["P2"] = {"genes_present": [g for g in NAMED if g in pos], "genes_missing": [g for g in NAMED if g not in pos]}
    for tag, a, b in (("ef_vs_ec", "ef", "ec"), ("ef_ru_vs_ec_ru", "ef_ru", "ec_ru")):
        l2, pp = contrast(L, GROUPS[a], GROUPS[b])
        obs, pm, rm = matched_p(l2, mean_expr, np.array(idx), rng)
        out["P2"][tag] = {"per_gene_log2fc": {g: float(l2[pos[g]]) for g in NAMED if g in pos}, "mean_log2fc": obs, "matched_random_mean": rm,
                          "p_one_sided": pm, "up": bool(obs > 0)}
    ok = [out["P2"][t]["up"] and out["P2"][t]["p_one_sided"] <= 0.05 for t in ("ef_vs_ec", "ef_ru_vs_ec_ru")]
    out["P2"]["verdict"] = "CONFIRMED" if all(ok) else ("PARTIAL" if any(ok) else "NOT_CONFIRMED")
    if m is not None:
        out["P1"]["verdict"] = "CONFIRMED" if out["P1"]["unchanged_by_rule"] else "NOT_CONFIRMED"
    return out


def selftest():
    rng = np.random.default_rng(1)
    n = 3000
    base = rng.lognormal(5, 1.6, n)
    names = [f"G{i}" for i in range(n)]
    names[0], names[1] = "MR1", "DEPP1"
    for k, g in enumerate(["MT1G", "BBS12", "FICD", "HILPDA"]):
        names[2 + k] = g

    def build(effect_named, effect_mr1):
        cols = []
        for g in range(6):
            mu = base.copy()
            if g in (2, 3):
                mu[1:6] *= effect_named        # E. faecalis conditions: named genes up
            if g == 3:
                mu[0] *= effect_mr1
            cols += [rng.poisson(mu * s) for s in rng.uniform(0.8, 1.2, 3)]
        M = np.array(cols).T.astype(float)
        extra = np.arange(n)
        return M
    res = {}
    ok = True
    for label, en, em, want_p2, want_p1 in (("planted_named_up_mr1_flat", 4.0, 1.0, "CONFIRMED", "CONFIRMED"),
                                            ("null_everything_flat", 1.0, 1.0, "NOT_CONFIRMED", "CONFIRMED"),
                                            ("mr1_up_x3", 1.0, 3.0, "NOT_CONFIRMED", "NOT_CONFIRMED")):
        r = analyse(names, build(en, em))
        a, b = r["P2"]["verdict"], r["P1"]["verdict"]
        good = (a == want_p2) and (b == want_p1)
        ok &= good
        print(f"{'PASS' if good else 'FAIL'}  {label}: P2 {a} (want {want_p2}), P1 {b} (want {want_p1})")
    r1 = analyse(names, build(4.0, 1.0))
    rec = 1.5 < r1["P2"]["ef_vs_ec"]["mean_log2fc"] < 2.5
    print(f"{'PASS' if rec else 'FAIL'}  planted effect size recovered (mean log2fc {r1['P2']['ef_vs_ec']['mean_log2fc']:.2f}, planted 2.00)")
    ok &= rec
    r0 = analyse(names, build(1.0, 1.0))
    quiet = abs(r0["P2"]["ef_vs_ec"]["mean_log2fc"]) < 0.5 and r0["P1"]["ci90_inside_bound"]
    print(f"{'PASS' if quiet else 'FAIL'}  no planted effect: named-gene mean log2fc {r0['P2']['ef_vs_ec']['mean_log2fc']:+.2f} near 0 and the MR1 interval inside the bound")
    ok &= quiet
    print(f"\nMAIT REPLAY SELF-TEST: {'all pass' if ok else 'FAILED'}")
    print("sha256:", hashlib.sha256(open(__file__, 'rb').read()).hexdigest())
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--counts")
    ap.add_argument("--out-json")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not (a.run and a.counts and a.out_json):
        ap.error("--run needs --counts and --out-json")
    sha = hashlib.sha256(open(a.counts, "rb").read()).hexdigest()
    if sha != COUNTS_SHA:
        print(f"counts sha256 mismatch: {sha}", file=sys.stderr)
        return 2
    names, counts = load(a.counts)
    res = analyse(names, counts)
    res["counts_sha256"] = sha
    res["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    with open(a.out_json, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print("written", a.out_json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
