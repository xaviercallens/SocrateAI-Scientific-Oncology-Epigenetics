#!/usr/bin/env python3
"""G4e — persistence of demethylation in two public decitabine experiments
(protocol/PREREG-G4e-demethylation-memory.md).

    python3 sim/demethylation_memory.py DIR > results/demethylation_memory_log.txt

DIR holds GSE51810_average_beta.txt.gz and
GSE149255_unmethylated_methylated.txt.gz as distributed by GEO.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parent.parent
SHA = {"GSE51810_average_beta.txt.gz": "dbddb2d2ed8293f05849d0c8fb7cf7ff73b83b1556a23ac1b7bf3ff713ab6b17",
       "GSE149255_unmethylated_methylated.txt.gz": "dea708b2f0b75634eb8aeceb81442dcab378fb45574ecbcd25a836998a4f4581"}
# Column order. GSE51810: the GEO sample records carry the labels SAMPLE 1..7 for the wild type.
TC = {"control": 1, "D5": 2, "D14": 3, "D24": 4, "D42": 5, "D54": 6, "D68": 7}
# GSE149255: the records carry no column label; file order is ASSUMED to be accession order.
CL = ["mock bulk", "treated bulk", "H3-01", "H3-21", "H3-25", "H3-30", "H3-32", "H3-33", "H3-71", "H3-22", "H3-72"]


def zones(x):
    x = np.asarray(x)
    return {"low": float(np.mean(x <= 0.2)), "gap1": float(np.mean((x > 0.2) & (x < 0.4))),
            "middle": float(np.mean((x >= 0.4) & (x <= 0.6))), "gap2": float(np.mean((x > 0.6) & (x < 0.8))),
            "high": float(np.mean(x >= 0.8))}


def gapfrac(x):
    z = zones(x)
    return z["gap1"] + z["gap2"]


def fmt(z):
    return "  ".join(f"{k} {100 * v:5.1f} %" for k, v in z.items())


def verdict(name, ok):
    print(f"{name}: {'CONFIRMED' if ok else 'REFUTED'}")
    return ok


def clones(d: Path):
    print("=" * 78 + "\nCLONES — GSE149255\n" + "=" * 78)
    df = pd.read_csv(d / "GSE149255_unmethylated_methylated.txt.gz", sep="\t", index_col=0)
    n = len(CL)
    assert df.shape[1] == 3 * n, df.shape
    U = df.iloc[:, 0::3].to_numpy(float)
    M = df.iloc[:, 1::3].to_numpy(float)
    P = df.iloc[:, 2::3].to_numpy(float)
    tot = M + U
    keep = ~np.isnan(tot).any(1) & (P <= 0.01).all(1) & (tot >= np.nanpercentile(tot, 5, axis=0)).all(1)
    B = (M / (M + U + 100))[keep]
    print(f"probes {len(df)} ; kept after filters {keep.sum()}")
    mock, bulk, C = B[:, 0], B[:, 1], B[:, 2:]
    print(f"mean beta: " + " ; ".join(f"{CL[i]} {B[:, i].mean():.3f}" for i in range(n)))
    S = (mock >= 0.8) & (bulk <= mock - 0.2)
    Un = (mock >= 0.8) & (np.abs(bulk - mock) <= 0.05)
    Srev = (bulk >= 0.8) & (mock <= bulk - 0.2)
    print(f"sites high in mock: {(mock >= 0.8).sum()} ; S (demethylated in treated bulk): {S.sum()} ; "
          f"unaffected: {Un.sum()}")

    print("\nCONTROLS")
    ok = True
    zm = zones(mock)
    c = zm["low"] + zm["high"] >= 0.70
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] data quality: mock bulk, low or high zone {100 * (zm['low'] + zm['high']):.1f} % (needs >= 70)")
    hi_un = float(np.mean(C[Un] >= 0.8))
    c = hi_un >= 0.90
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] unaffected sites high in clones: {100 * hi_un:.1f} % of pairs (needs >= 90)")
    c = Srev.sum() < 0.05 * S.sum()
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] label shuffle: S with mock and treated exchanged has {Srev.sum()} sites, "
          f"{100 * Srev.sum() / max(S.sum(), 1):.2f} % of S (needs < 5)")
    if not ok:
        print("VERDICT (clones): UNINFORMATIVE")
        return None

    print("\nZONES at the sites of S")
    print(f"  treated bulk   : {fmt(zones(bulk[S]))}")
    print(f"  clones, pairs  : {fmt(zones(C[S]))}")
    for j in range(C.shape[1]):
        print(f"    {CL[j + 2]:6s}       : {fmt(zones(C[S, j]))}")
    g_bulk, g_cl = gapfrac(bulk[S]), gapfrac(C[S])
    lost = float(np.mean(C[S] <= 0.6))
    anylost = (C[S] <= 0.6).any(1)
    # another clone high: a site with a lost clone and at least one clone >= 0.8
    d3 = float(np.mean((C[S][anylost] >= 0.8).any(1))) if anylost.any() else float("nan")
    print("\nPREDICTIONS")
    print(f"gap fraction: treated bulk {100 * g_bulk:.1f} % ; clone pairs {100 * g_cl:.1f} % ; ratio {g_cl / g_bulk:.2f}")
    r = [verdict("D1 (gap fraction in clones at most half that of the treated bulk)", g_cl <= 0.5 * g_bulk)]
    print(f"pairs with beta <= 0.6: {100 * lost:.1f} %")
    r.append(verdict("D2 (at least 10 % of pairs with beta <= 0.6)", lost >= 0.10))
    print(f"sites of S lost in at least one clone: {anylost.sum()} ; of these, high in another clone: {100 * d3:.1f} %")
    r.append(verdict("D3 (at least half of them high in another clone)", d3 >= 0.5))
    return r


def timecourse(d: Path):
    print("\n" + "=" * 78 + "\nTIME COURSE — GSE51810, wild type\n" + "=" * 78)
    df = pd.read_csv(d / "GSE51810_average_beta.txt.gz", sep="\t", index_col=0)
    cols = [f"SAMPLE {i}" for i in TC.values()]
    B = df[cols].to_numpy(float)
    pcols = [df.columns[df.columns.get_loc(c) + 1] for c in cols]
    P = df[pcols].to_numpy(float)
    keep = ~np.isnan(B).any(1) & (P <= 0.01).all(1)
    B = B[keep]
    print(f"probes {len(df)} ; kept after filters {keep.sum()}")
    names = list(TC)
    print("mean beta: " + " ; ".join(f"{names[i]} {B[:, i].mean():.3f}" for i in range(len(names))))
    ctrl, d5 = B[:, 0], B[:, 1]
    hi = ctrl >= 0.8
    T = hi & (d5 <= ctrl - 0.3)
    print(f"sites high in control: {hi.sum()} ; T (demethylated at day 5): {T.sum()}")
    R = (B[T] - d5[T, None]) / (ctrl[T] - d5[T])[:, None]

    print("\nCONTROLS")
    ok = True
    zc = zones(ctrl)
    c = zc["low"] + zc["high"] >= 0.70
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] data quality: control, low or high zone {100 * (zc['low'] + zc['high']):.1f} % (needs >= 70)")
    c = T.sum() >= 0.05 * hi.sum()
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] treatment effect: T is {100 * T.sum() / hi.sum():.1f} % of the sites high in control (needs >= 5)")
    rng = np.random.default_rng(2026)
    k = -np.log(0.05) / (68 - 5)
    syn = d5[T] + (ctrl[T] - d5[T]) * (1 - np.exp(-k * (68 - 5))) + rng.normal(0, 0.03, T.sum())
    Rs = (syn - d5[T]) / (ctrl[T] - d5[T])
    fs = float(np.mean(Rs <= 0.5))
    c = fs < 0.10
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] synthetic system without memory: {100 * fs:.2f} % of sites with R <= 0.5 at day 68 (must fail T1: < 10)")
    if not ok:
        print("VERDICT (time course): UNINFORMATIVE")
        return None

    print("\nRECOVERY R(t) over the sites of T (descriptive)")
    for i in range(2, len(names)):
        print(f"  {names[i]:4s}: median R {np.median(R[:, i]):.3f} ; R <= 0.5 for {100 * np.mean(R[:, i] <= 0.5):5.1f} % ; "
              f"R >= 0.9 for {100 * np.mean(R[:, i] >= 0.9):5.1f} %")
    f68 = float(np.mean(R[:, 6] <= 0.5))
    stay = R[:, 6] <= 0.5
    med = float(np.median(B[T][stay, 6] - B[T][stay, 5])) if stay.any() else float("nan")
    print("\nPREDICTIONS")
    print(f"sites of T with R <= 0.5 at day 68: {100 * f68:.1f} % ({stay.sum()} sites)")
    r = [verdict("T1 (at least 10 % of T sites with R <= 0.5 at day 68)", f68 >= 0.10)]
    print(f"for those, median of beta(D68) - beta(D54): {med:+.4f}")
    r.append(verdict("T2 (that median below 0.02)", med < 0.02))
    return r


def model_illustration():
    print("\n" + "=" * 78 + "\nMODEL ILLUSTRATION (not a test): pulse of reduced writer rates\n" + "=" * 78)
    W = {k: float(v) for k, v in json.loads((ROOT / "data" / "witness.json").read_text())["constants"].items()}

    def rhs(th):
        def f(_t, y):
            u, m = y
            h = 1 - u - m
            return [(W["k3"] + W["c"] * u) * h - th * (W["k1"] + W["a"] * m) * u,
                    th * (W["k2"] + W["b"] * m) * h - (W["k4"] + W["d"] * u) * m]
        return f

    for base in (1.0, 1.2):
        y = solve_ivp(rhs(base), (0, 0.05), [0.1, 0.5], method="LSODA", rtol=1e-10, atol=1e-12).y[:, -1]
        start = y.copy()
        y = solve_ivp(rhs(0.5), (0, 0.05), y, method="LSODA", rtol=1e-10, atol=1e-12).y[:, -1]
        pulse = y.copy()
        y = solve_ivp(rhs(base), (0, 0.05), y, method="LSODA", rtol=1e-10, atol=1e-12).y[:, -1]
        print(f"  base theta = {base}: before m = {start[1]:.4f} ; during theta = 0.5, m = {pulse[1]:.4f} ; "
              f"after return to theta = {base}, m = {y[1]:.4f}  -> {'STAYS LOW' if y[1] < 0.5 * start[1] else 'RETURNS'}")


def main() -> int:
    d = Path(sys.argv[1])
    print("G4e — PERSISTENCE OF DEMETHYLATION, TWO PUBLIC DECITABINE EXPERIMENTS (HCT116, 450K arrays)")
    for f, h in SHA.items():
        got = hashlib.sha256((d / f).read_bytes()).hexdigest()
        print(f"  {f} sha256 {'ok' if got == h else 'MISMATCH ' + got}")
        if got != h:
            return 2
    rc = clones(d)
    rt = timecourse(d)
    model_illustration()
    print("\n" + "=" * 78)
    if rc is None or rt is None:
        print("VERDICT: UNINFORMATIVE for at least one dataset (see above)")
        return 1
    allr = rc + rt
    if not rc[1] and not rt[0]:
        print("VERDICT: the data CONTRADICT persistent demethylation in this system (D2 and T1 refuted)")
    elif all(allr):
        print("VERDICT: re-analysis CONSISTENT with a memory of the demethylated state (D1, D2, D3, T1, T2 confirmed)")
    else:
        print(f"VERDICT: MIXED — confirmed {sum(allr)} of 5 (see each prediction)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
