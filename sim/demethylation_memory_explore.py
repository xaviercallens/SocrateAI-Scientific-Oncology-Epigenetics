#!/usr/bin/env python3
"""G4e — EXPLORATORY description, written after the pre-registered run
(results/demethylation_memory_log.txt). Nothing here was registered; every
choice was made with the first results in view. Tier X.

    python3 sim/demethylation_memory_explore.py DIR > results/demethylation_memory_explore_log.txt
"""
from __future__ import annotations

import sys
from math import comb
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from demethylation_memory import CL, TC, fmt, gapfrac, zones  # noqa: E402


def main() -> int:
    d = Path(sys.argv[1])
    print("G4e — EXPLORATORY (not pre-registered, tier X)\n")
    df = pd.read_csv(d / "GSE149255_unmethylated_methylated.txt.gz", sep="\t", index_col=0)
    U, M, P = (df.iloc[:, i::3].to_numpy(float) for i in range(3))
    tot = M + U
    keep = ~np.isnan(tot).any(1) & (P <= 0.01).all(1) & (tot >= np.nanpercentile(tot, 5, axis=0)).all(1)
    B = (M / (M + U + 100))[keep]
    mock, bulk, C = B[:, 0], B[:, 1], B[:, 2:]
    H = mock >= 0.8
    print(f"A. CLONES (GSE149255). Sites high in the mock bulk: {H.sum()}")
    print(f"   mock bulk     : {fmt(zones(mock[H]))}")
    print(f"   treated bulk  : {fmt(zones(bulk[H]))}")
    for j in range(C.shape[1]):
        print(f"   {CL[j + 2]:6s}        : {fmt(zones(C[H, j]))}")
    print(f"   all clones    : {fmt(zones(C[H]))}")
    print(f"   beta(treated bulk) - beta(mock) over these sites: median {np.median(bulk[H] - mock[H]):+.3f}, "
          f"5th percentile {np.percentile(bulk[H] - mock[H], 5):+.3f}")
    lost = C[H] <= 0.6
    k = lost.sum(1)
    p = lost.mean()
    n = C.shape[1]
    print(f"\n   pairs (site, clone) with beta <= 0.6: {100 * p:.1f} %")
    print("   number of clones (of 9) in which a site is at beta <= 0.6: observed % of sites | expected if clones were independent")
    for i in range(n + 1):
        print(f"     {i}: {100 * np.mean(k == i):5.1f} | {100 * comb(n, i) * p ** i * (1 - p) ** (n - i):5.1f}")
    cc = np.corrcoef(C[H].T)
    print(f"   mean pairwise correlation between clones over these sites: {cc[np.triu_indices(n, 1)].mean():.3f}")
    both = ((C[H] <= 0.2).any(1) & (C[H] >= 0.8).any(1)).mean()
    print(f"   sites low (<= 0.2) in one clone and high (>= 0.8) in another: {100 * both:.1f} %")

    df2 = pd.read_csv(d / "GSE51810_average_beta.txt.gz", sep="\t", index_col=0)
    cols = [f"SAMPLE {i}" for i in TC.values()]
    B2 = df2[cols].to_numpy(float)
    P2 = df2[[df2.columns[df2.columns.get_loc(c) + 1] for c in cols]].to_numpy(float)
    B2 = B2[~np.isnan(B2).any(1) & (P2 <= 0.01).all(1)]
    names = list(TC)
    H2 = B2[:, 0] >= 0.8
    print(f"\nB. TIME COURSE (GSE51810). Sites high in control: {H2.sum()}. Zones of the bulk at each time:")
    for i in range(len(names)):
        print(f"   {names[i]:8s}: {fmt(zones(B2[H2, i]))}   gaps {100 * gapfrac(B2[H2, i]):.1f} %")
    print(f"   compare: clones pooled, gaps {100 * gapfrac(C[H]):.1f} % ; clone means of beta over their sites "
          f"{C[H].mean():.3f} ; bulk D5 mean {B2[H2, 1].mean():.3f}")

    T = H2 & (B2[:, 1] <= B2[:, 0] - 0.3)
    R = (B2[T] - B2[T, 1:2]) / (B2[T, 0] - B2[T, 1])[:, None]
    print(f"\nC. TIME COURSE, shape of the recovery over the {T.sum()} sites of T")
    print("   distribution of R at each time (% of sites): R<0.2 | 0.2-0.4 | 0.4-0.6 | 0.6-0.8 | >=0.8")
    for i in range(2, len(names)):
        h = np.histogram(R[:, i], bins=[-9, 0.2, 0.4, 0.6, 0.8, 9])[0] / T.sum() * 100
        print(f"   {names[i]:4s}: " + " | ".join(f"{x:5.1f}" for x in h))
    sl = (B2[T, 6] - B2[T, 4]) / 26
    print(f"   slope of beta between D42 and D68, per day: median {np.median(sl):+.5f} ; "
          f"sites still rising by more than 0.001/day: {100 * np.mean(sl > 0.001):.1f} % ; "
          f"flat or falling (<= 0.001/day) while R(D68) <= 0.5: {100 * np.mean((sl <= 0.001) & (R[:, 6] <= 0.5)):.1f} %")
    med = np.median(R[:, 2:], axis=0)
    days = np.array([14, 24, 42, 54, 68])
    a, b = np.polyfit(days, med, 1)
    print(f"   median R against day: straight-line fit R = {a:.4f} * day {b:+.3f} ; "
          f"R = 1 extrapolated at day {(1 - b) / a:.0f} (extrapolation, not a result)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
