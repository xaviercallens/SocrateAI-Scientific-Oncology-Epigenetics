#!/usr/bin/env python3
"""E12 — replication of the suggestive phthalate result of E11 in waves 1999-2004
(protocol/PREREG-E12-phthalate-replication.md)

    python3 sim/phthalate_replication.py POOL_DIR > results/phthalate_replication_log.txt

Unweighted. Not a cause; no marker here detects a cancer.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from disruptors_epigenome_models import hr_last  # noqa: E402

FILES = {"1999-2000": "PHPYPA", "2001-2002": "PHPYPA_B", "2003-2004": "L24PH_C", "2005-2006": "PHTHTE_D", "2007-2008": "PHTHTE_E",
         "2009-2010": "PHTHTE_F", "2011-2012": "PHTHTE_G", "2013-2014": "PHTHTE_H"}


def main() -> int:
    warnings.filterwarnings("ignore")
    from mediators_and_ml import build
    from pooled_risk_factors import WAVES
    d = Path(sys.argv[1])
    df = build(d)
    waves = [w[0] for w in WAVES]
    ph = []
    for w, f in FILES.items():
        x = pd.read_sas(d / f"{f}.xpt", format="xport").set_index("SEQN").reindex(columns=["URXMBP", "URXMEP", "URXMZP", "URXUCR"])
        ph.append(x)
    ph = pd.concat(ph)
    ph = ph[~ph.index.duplicated()]
    bp = pd.read_sas(d / "L24EPH_C.xpt", format="xport").set_index("SEQN")
    df = df.join(ph)
    df["bpa04"] = (bp["URXBPH"] / bp["URXUCR"]).reindex(df.index)
    for w in waves[1:]:
        df["w" + w] = (df["wave"] == w).astype(float)
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    t, e = df["t"].to_numpy(float), df["cancer"].to_numpy(bool)
    early = df["wave"].isin(waves[:3]).to_numpy()
    ucr = df["URXUCR"].where(df["URXUCR"] > 0)
    df["lucr"] = np.log(ucr)
    base = ["age", "age2", "male"] + ["w" + w for w in waves[1:]] + ["former", "cur", "lcot"]

    def lg(col):
        v = df[col] / ucr
        return np.log(v.where(v > 0)).to_numpy(float)

    def fit(v, cols, mask, drop=None):
        cc = [c for c in cols if c != drop]
        Z = df[cc].to_numpy(float)
        k = mask & ~np.isnan(v) & ~np.isnan(Z).any(1)
        h, lo, hi, _ = hr_last(np.column_stack([Z, v])[k], t[k], e[k])
        return h, lo, hi, int(k.sum()), int(e[k].sum())

    print("E12 — REPLICATION OF THE PHTHALATE RESULT OF E11 IN WAVES 1999-2004 (hazard ratio of death from cancer per standard deviation "
          "of the logarithm; unweighted)")
    mbp = lg("URXMBP")
    print("\nCONTROLS")
    k0 = early & ~np.isnan(mbp)
    h, lo, hi, n, dth = fit(df["lcot"].to_numpy(float), base, k0, drop="lcot")
    c1 = h > 1 and lo > 1
    print(f"[{'PASS' if c1 else 'FAIL'}] cotinine on the phthalate subsample of 1999-2004 ({n} adults, {dth} cancer deaths): {h:.3f} [{lo:.3f}, {hi:.3f}]")
    h, lo, hi, n, dth = fit(mbp, base, early)
    c2 = dth >= 100
    print(f"[{'PASS' if c2 else 'FAIL'}] cancer deaths available for R1: {dth} (needs >= 100)")
    if not (c1 and c2):
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nPREDICTIONS")
    r1 = h > 1 and lo > 1
    print(f"  MnBP, waves 1999-2004, model of E11 ({n} adults, {dth} cancer deaths): {h:.3f} [{lo:.3f}, {hi:.3f}]")
    print(f"R1 (above 1, 95 % lower bound above 1): {'CONFIRMED' if r1 else 'REFUTED'}")
    h2, lo2, hi2, n2, d2 = fit(mbp, base + ["pir", "edu", "bmi", "lucr"], early)
    print(f"  with income, education, body-mass index and urinary creatinine ({n2} adults, {d2} cancer deaths): {h2:.3f} [{lo2:.3f}, {hi2:.3f}]")
    print(f"R2: {'CONFIRMED' if h2 > 1 and lo2 > 1 else 'REFUTED'}")
    v = np.log(df["bpa04"].where(df["bpa04"] > 0)).to_numpy(float)
    h3, lo3, hi3, n3, d3 = fit(v, base, df["wave"].eq("2003-2004").to_numpy())
    print(f"  bisphenol A, 2003-2004 only ({n3} adults, {d3} cancer deaths): {h3:.3f} [{lo3:.3f}, {hi3:.3f}]")
    print(f"R3: {'UNINFORMATIVE (fewer than 80 cancer deaths)' if d3 < 80 else ('CONFIRMED' if h3 > 1 and lo3 > 1 else 'REFUTED')}")

    print("\n  descriptive (tier X)")
    for lab, col in (("MEP, another phthalate metabolite, 1999-2004", "URXMEP"), ("MBzP, another phthalate metabolite, 1999-2004", "URXMZP")):
        a = fit(lg(col), base, early)
        print(f"    {lab}: {a[0]:.3f} [{a[1]:.3f}, {a[2]:.3f}] ({a[3]} adults, {a[4]} cancer deaths)")
    a = fit(mbp, base, early & (t >= 24))
    print(f"    MnBP, 1999-2004, first two years left out: {a[0]:.3f} [{a[1]:.3f}, {a[2]:.3f}] ({a[4]} cancer deaths)")
    for w in waves[:3]:
        a = fit(mbp, [c for c in base if not c.startswith("w")], df["wave"].eq(w).to_numpy())
        print(f"    MnBP, wave {w} alone: {a[0]:.3f} [{a[1]:.3f}, {a[2]:.3f}] ({a[4]} cancer deaths)")
    a = fit(mbp, base, np.ones(len(df), bool))
    print(f"    MnBP, all eight waves together (not independent of E11): {a[0]:.3f} [{a[1]:.3f}, {a[2]:.3f}] ({a[3]} adults, {a[4]} cancer deaths)")

    print("\n" + "=" * 78)
    print("VERDICT: " + ("the association of this phthalate metabolite with later cancer death is found again in independent waves" if r1 else
                         "not found again; the E11 figure is best read as chance among ten tests"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
