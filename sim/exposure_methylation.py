#!/usr/bin/env python3
"""E1 — does an endocrine disruptor change DNA methylation in human cells?
(protocol/PREREG-E1-exposure-methylation.md)

    python3 sim/exposure_methylation.py --selftest
    python3 sim/exposure_methylation.py DIR > results/exposure_methylation_log.txt

DIR holds GSE75133_series_matrix.txt.gz. Human mesenchymal stem cells
differentiated into adipocytes under continuous exposure; 450K array.
"""
from __future__ import annotations

import gzip
import re
import sys
from pathlib import Path

import numpy as np

LABELS = ["DMSO", "TCDD", "PFOS", "TBT"]
CHEM = LABELS[1:]
MAIN = [1, 2, 4]          # experiments that have a vehicle sample
N_PERM = 2000
SEED = 2026


def moved(D, thr):
    """D: (3 experiments, n probes) differences. Same sign in all, |mean| >= thr."""
    same = (np.sign(D) == np.sign(D[0])).all(0) & (D[0] != 0)
    return same & (np.abs(D.mean(0)) >= thr)


def counts(B, thr=0.05):
    """B: (3 experiments, 4 labels, n). Number of moved probes for labels 1..3 against label 0."""
    return np.array([moved(B[:, j] - B[:, 0], thr).sum() for j in (1, 2, 3)])


def all_pairs(B, thr=0.05):
    """Amendment E1-a: number of moved probes summed over the six pairs of labels (symmetric in the labels)."""
    return int(sum(moved(B[:, j] - B[:, i], thr).sum() for i in range(4) for j in range(i + 1, 4)))


def permute(B, rng, n=N_PERM):
    """Returns (n, 4): counts against label 0 for labels 1..3, then the all-pairs count."""
    out = np.empty((n, 4), int)
    for k in range(n):
        P = np.stack([B[e, rng.permutation(4)] for e in range(B.shape[0])])
        out[k, :3] = counts(P)
        out[k, 3] = all_pairs(P)
    return out


def pval(obs, null):
    return (1 + int((null >= obs).sum())) / (1 + len(null))


def selftest() -> int:
    rng = np.random.default_rng(1)
    n = 20000
    base = rng.uniform(0.1, 0.9, n)
    B = base + rng.normal(0, 0.02, (3, 4, n))
    null = permute(B, np.random.default_rng(2), 200)
    p0 = pval(all_pairs(B), null[:, 3])
    B2 = B.copy()
    B2[:, 1, :500] += 0.10
    B2[:, 2, 500:1000] -= 0.10      # a second chemical: with one alone, p cannot go below 1/16 (amendment E1-a)
    obs2 = counts(B2)
    null2 = permute(B2, np.random.default_rng(2), 200)
    p1 = pval(all_pairs(B2), null2[:, 3])
    D = np.array([[0.06, -0.06, 0.06, 0.01], [0.06, 0.06, 0.07, 0.01], [0.06, 0.06, 0.05, 0.01]])
    ok = [p0 > 0.05, p1 <= 0.05, obs2[0] >= 450, list(moved(D, 0.05)) == [True, False, True, False]]
    print(f"selftest: no effect p = {p0:.3f} (needs > 0.05); planted effect p = {p1:.3f} (needs <= 0.05), "
          f"found {obs2[0]} of 500; moved() on a hand case {'right' if ok[3] else 'WRONG'}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def read(path):
    titles, ids, rows = None, [], []
    with gzip.open(path, "rt") as f:
        for line in f:
            if line.startswith("!Sample_title"):
                titles = [t.strip('"') for t in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith('"cg'):
                p = line.rstrip("\n").split("\t")
                ids.append(p[0].strip('"'))
                rows.append([float(x) if x not in ("", "NA", "null", "NaN") else np.nan for x in p[1:]])
    return titles, np.array(ids), np.array(rows, float)


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    d = Path(sys.argv[1])
    titles, ids, X = read(d / "GSE75133_series_matrix.txt.gz")
    print("E1 — CONTINUOUS EXPOSURE TO TCDD, PFOS OR TBT AND DNA METHYLATION (GSE75133; human mesenchymal stem cells "
          "differentiated into adipocytes, day 10; 450K; the authors' processed beta values)")
    col = {}
    for k, t in enumerate(titles):
        m = re.fullmatch(r"Sample\d+_(DMSO|TCDD|PFOS|TBT)_D10_n(\d)", t)
        if m:
            col[(m.group(1), int(m.group(2)))] = k
    expected = {(lab, e) for lab in LABELS for e in MAIN} | {(c, 3) for c in CHEM}

    print("\nCONTROLS")
    ok = True
    c = set(col) == expected and len(titles) == 15
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K1 layout: {len(titles)} samples; vehicle in experiments {sorted(e for lab, e in col if lab == 'DMSO')}; "
          f"each chemical in {sorted(e for lab, e in col if lab == 'TCDD')}")
    if not c:
        print("\nVERDICT: UNINFORMATIVE")
        return 1
    full = ~np.isnan(X).any(1)
    X, ids = X[full], ids[full]
    c = len(X) >= 300000 and X.min() >= 0 and X.max() <= 1
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K2 complete probes: {len(X)} (needs >= 300,000); beta from {X.min():.3f} to {X.max():.3f}")
    mb = X.mean(1)
    ext = ((mb < 0.2) | (mb > 0.8)).mean()
    c = ext >= 0.5
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K3 bimodal: {100 * ext:.1f} % of probes with a mean beta below 0.2 or above 0.8 (needs >= 50 %)")
    print("  K4 self-test: run separately with --selftest")
    print("  stated weakness: three vehicle samples; one cell model; the authors' processing")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    B = np.stack([np.stack([X[:, col[(lab, e)]] for lab in LABELS]) for e in MAIN])   # (3, 4, n)
    n = B.shape[2]
    print("\nPREDICTIONS")
    obs = counts(B)
    null = permute(B, np.random.default_rng(SEED))
    t_obs = all_pairs(B)
    p_any = pval(t_obs, null[:, 3])
    print(f"  moved probes (same sign in experiments 1, 2, 4 and |mean difference| >= 0.05), of {n}:")
    for j, x in enumerate(CHEM):
        print(f"    {x}: {obs[j]} ({100 * obs[j] / n:.2f} %) ; relabellings: median {int(np.median(null[:, j]))}, "
              f"95th percentile {int(np.percentile(null[:, j], 95))}, largest {null[:, j].max()}")
    print(f"    summed over the six pairs of labels (amendment E1-a): {t_obs} ; relabellings: median {int(np.median(null[:, 3]))}, "
          f"95th percentile {int(np.percentile(null[:, 3], 95))}, largest {null[:, 3].max()} ; p = {p_any:.4f}")
    p1 = p_any <= 0.05
    print(f"P1 (omnibus, p <= 0.05): {'CONFIRMED' if p1 else 'REFUTED'}")
    for j, x in enumerate(CHEM):
        p = pval(obs[j], null[:, j])
        print(f"P{j + 2} ({x}): p = {p:.4f} ; NO VERDICT (amendment E1-a: this p cannot go much below 1/16 by construction) ; "
              f"observed / median of relabellings = {obs[j] / max(1, np.median(null[:, j])):.1f}")

    print("  hold-out, experiment 3 (no vehicle; each chemical against the mean of the two others):")
    good = 0
    for x in CHEM:
        others = [o for o in CHEM if o != x]
        C = np.stack([X[:, col[(x, e)]] - np.mean([X[:, col[(o, e)]] for o in others], 0) for e in MAIN])
        sel = moved(C, 0.05)
        c3 = X[:, col[(x, 3)]] - np.mean([X[:, col[(o, 3)]] for o in others], 0)
        agree = float((np.sign(c3[sel]) == np.sign(C[:, sel].mean(0))).mean()) if sel.sum() else float("nan")
        enough = sel.sum() >= 200
        good += int(enough and agree >= 0.65)
        print(f"    {x}: selected {int(sel.sum())}{'' if enough else ' (fewer than 200: UNINFORMATIVE)'} ; "
              f"same direction in experiment 3: {agree:.3f} (chance 0.5)")
    p5 = good >= 2
    print(f"P5 (agreement >= 0.65 for at least two chemicals): {'CONFIRMED' if p5 else 'REFUTED'}")
    big = np.array([moved(B[:, j] - B[:, 0], 0.10).sum() for j in (1, 2, 3)])
    p6 = bool((big / n < 0.01).all())
    print(f"  moved with |mean difference| >= 0.10: " + ", ".join(f"{x} {big[j]} ({100 * big[j] / n:.3f} %)" for j, x in enumerate(CHEM)))
    print(f"P6 (fewer than 1 % each): {'CONFIRMED' if p6 else 'REFUTED'}")

    print("  descriptive (tier X):")
    sets = {}
    for j, x in enumerate(CHEM):
        D = B[:, j + 1] - B[:, 0]
        m = moved(D, 0.05)
        sets[x] = m
        gain = float((D[:, m].mean(0) > 0).mean()) if m.sum() else float("nan")
        print(f"    {x}: moved at 0.02 / 0.05 / 0.10: {moved(D, 0.02).sum()} / {m.sum()} / {moved(D, 0.10).sum()} ; "
              f"share gaining methylation {gain:.3f} ; median beta difference over all probes {np.median(D.mean(0)):+.4f}")
    print(f"    moved by all three: {int((sets['TCDD'] & sets['PFOS'] & sets['TBT']).sum())} ; "
          f"by at least two: {int(((sets['TCDD'].astype(int) + sets['PFOS'] + sets['TBT']) >= 2).sum())}")

    print("\n" + "=" * 78)
    if p1 and p5:
        print("VERDICT: in this cell model, exposure moves DNA methylation, and the direction is found again in a fourth experiment")
    elif p1:
        print("VERDICT: a difference in three experiments, not found again in the fourth")
    else:
        print("VERDICT: with three vehicle samples the published claim is not supported by this test")
    return 0


if __name__ == "__main__":
    sys.exit(main())
