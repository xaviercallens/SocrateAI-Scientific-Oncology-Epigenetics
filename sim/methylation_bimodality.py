#!/usr/bin/env python3
"""G4d — bimodality of CpG methylation in a public dataset
(protocol/PREREG-G4d-methylation-bimodality.md, with the amendment of
2026-11-17 on the valley criterion).

    python3 sim/methylation_bimodality.py MAIN.csv META.csv > results/methylation_bimodality_log.txt

MAIN.csv: beta values of openaging/human_methylation_bench_ver1_train at the
pinned revision. Needs numpy and pandas only.
"""
from __future__ import annotations

import hashlib
import sys

import numpy as np
import pandas as pd

SEED = 2026
MIN_SITES = 1000
BC_T = 5.0 / 9.0


def bc(x: np.ndarray) -> float:
    """Sarle's bimodality coefficient with the small-sample correction."""
    n = x.size
    d = x - x.mean()
    m2, m3, m4 = (d ** 2).mean(), (d ** 3).mean(), (d ** 4).mean()
    if m2 == 0:
        return float("nan")
    g1 = m3 / m2 ** 1.5
    g2 = m4 / m2 ** 2 - 3.0
    G1 = g1 * np.sqrt(n * (n - 1)) / (n - 2)
    G2 = ((n - 1) / ((n - 2) * (n - 3))) * ((n + 1) * g2 + 6)
    return float((G1 ** 2 + 1) / (G2 + 3 * (n - 1) ** 2 / ((n - 2) * (n - 3))))


def describe(x: np.ndarray) -> tuple[float, bool, float, bool]:
    """extreme fraction, valley (amended), BC, bimodal call."""
    x = x[np.isfinite(x)]
    n = x.size
    low = np.count_nonzero(x < 0.2) / n
    high = np.count_nonzero(x > 0.8) / n
    mid = np.count_nonzero((x >= 0.4) & (x <= 0.6)) / n
    # equal band widths (0.2), so shares compare as densities
    valley = mid < 0.5 * low and mid < 0.5 * high
    b = bc(x)
    return low + high, bool(valley), b, bool(valley and b > BC_T)


def controls(n_sites: int, rng: np.random.Generator) -> bool:
    gens = {
        "positive  mixture Beta(0.5,8)/Beta(8,0.5)": (
            lambda: np.where(rng.random(n_sites) < 0.5, rng.beta(0.5, 8, n_sites), rng.beta(8, 0.5, n_sites)),
            lambda k: k >= 95),
        "negative1 Uniform(0,1)": (lambda: rng.random(n_sites), lambda k: k <= 5),
        "negative2 Beta(5,5)": (lambda: rng.beta(5, 5, n_sites), lambda k: k <= 5),
        "negative3 Beta(0.5,8) one-sided": (lambda: rng.beta(0.5, 8, n_sites), lambda k: k <= 5),
    }
    ok = True
    for name, (gen, rule) in gens.items():
        k = sum(describe(gen())[3] for _ in range(100))
        good = rule(k)
        ok &= good
        print(f"[{'PASS' if good else 'FAIL'}] {name}: called bimodal in {k} of 100 draws")
    return ok


def main() -> int:
    main_csv, meta_csv = sys.argv[1], sys.argv[2]
    h = hashlib.sha256()
    with open(main_csv, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            h.update(chunk)
    print("G4d — BIMODALITY OF CpG METHYLATION")
    print("  dataset openaging/human_methylation_bench_ver1_train @ 86aeb0f5cf9a89931e5332e667bc0f2a43aebc55")
    print(f"  main file sha256 {h.hexdigest()}")
    df = pd.read_csv(main_csv, index_col=0)
    print(f"  table {df.shape[0]} rows x {df.shape[1]} columns ; first row label {df.index[0]!r} ; "
          f"first column label {df.columns[0]!r}")
    if str(df.index[0]).startswith("cg") or str(df.index[0]).startswith("ch."):
        df = df.T  # rows must be samples
    X = df.to_numpy(dtype=np.float32)
    n_samples, n_sites = X.shape
    finite = np.isfinite(X)
    print(f"  samples {n_samples} ; sites {n_sites} ; missing values {100 * (1 - finite.mean()):.2f} % ; "
          f"min {np.nanmin(X):.3f} max {np.nanmax(X):.3f}")
    out_of_range = np.count_nonzero((X[finite] < 0) | (X[finite] > 1))
    print(f"  values outside [0, 1]: {out_of_range}\n")

    rng = np.random.default_rng(SEED)
    print(f"CONTROLS (synthetic, {n_sites} values per draw)")
    ok = controls(n_sites, rng)

    print("\nPER SAMPLE")
    keep = finite.sum(1) >= MIN_SITES
    print(f"  excluded for fewer than {MIN_SITES} non-missing sites: {int((~keep).sum())}")
    res = np.array([describe(X[i]) for i in np.flatnonzero(keep)], dtype=float)
    E, V, B, call = res[:, 0], res[:, 1].astype(bool), res[:, 2], res[:, 3].astype(bool)
    print(f"  extreme fraction E: median {np.median(E):.3f} ; 5th-95th percentile "
          f"{np.percentile(E, 5):.3f}-{np.percentile(E, 95):.3f}")
    print(f"  valley true: {V.sum()} of {V.size} ({100 * V.mean():.1f} %)")
    print(f"  BC: median {np.median(B):.3f} ; BC > 5/9 in {100 * (B > BC_T).mean():.1f} %")
    share = call.mean()
    print(f"  called bimodal: {call.sum()} of {call.size} ({100 * share:.1f} %)")

    meta = pd.read_csv(meta_csv)
    idcol = "SampleID" if "SampleID" in meta.columns else meta.columns[0]
    meta = meta.set_index(idcol).reindex(df.index[keep])
    for col in ("PlatformID", "Tissue"):
        if col in meta.columns:
            print(f"  by {col} (groups of 50 samples or more):")
            g = pd.DataFrame({"k": meta[col].to_numpy(), "c": call}).groupby("k")["c"].agg(["size", "mean"])
            for k, r in g[g["size"] >= 50].sort_values("size", ascending=False).head(8).iterrows():
                print(f"     {str(k)[:40]:40s} n={int(r['size']):5d} bimodal {100 * r['mean']:.1f} %")

    print("\nACROSS SITES (per-site mean over samples)")
    sm = np.nanmean(X[keep], axis=0)
    e, v, b, c = describe(sm)
    print(f"  extreme fraction {e:.3f} ; share < 0.2: {np.mean(sm < 0.2):.3f} ; share > 0.8: {np.mean(sm > 0.8):.3f} ; "
          f"share in [0.4, 0.6]: {np.mean((sm >= 0.4) & (sm <= 0.6)):.3f}")
    print(f"  valley {v} ; BC {b:.3f} ; called bimodal: {c}")
    hist, _ = np.histogram(sm, bins=10, range=(0, 1))
    print("  histogram of site means, ten bins from 0 to 1: " + " ".join(str(int(k)) for k in hist))

    print("\nPRE-REGISTERED VERDICT")
    if not ok:
        verdict = "UNINFORMATIVE (a control failed)"
    elif share >= 0.90 and c:
        verdict = "SUPPORTED on this dataset"
    elif share >= 0.50:
        verdict = "PARTIAL (between 50 % and 90 % of samples bimodal, or site means not bimodal)"
    else:
        verdict = "NOT SUPPORTED on this dataset"
    print(" ", verdict)
    print("  Bimodality across sites is compatible with bistable dynamics; it does not demonstrate them.")
    print("  Selected array probes, mostly blood. Arithmetic on a public file; no human has checked it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
