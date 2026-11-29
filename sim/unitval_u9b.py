#!/usr/bin/env python3
"""Unit U9b (plan and rule: results/unitval_u9b_plan.md, frozen before the files were read): median C-reactive protein by age band, NHANES 2005-2010.

    python3 -P sim/unitval_u9b.py --selftest
    PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/unitval_u9b.py POOL_DIR
Reads DEMO_x (age, sex), CRP_x (LBXCRP, mg/dL), BMX_x (BMXBMI) for x in D, E, F. No mortality or cancer variable is read.
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from unitval_round3 import monotone
BANDS = [(20, 29), (30, 39), (40, 49), (50, 59), (60, 69), (70, 79), (80, 200)]


def medians(age, crp):
    return np.array([np.median(crp[(age >= lo) & (age <= hi)]) if np.any((age >= lo) & (age <= hi)) else np.nan for lo, hi in BANDS])


def verdict(series):
    r = [monotone(y, +1) for y in series]
    if any(x == "wrong" for x in r):
        return "CONTRADICTED", r
    return ("SUPPORTED" if all(x == "ok" for x in r) else "INCONCLUSIVE"), r


def selftest():
    rng = np.random.default_rng(1)
    age = rng.uniform(20, 85, 40000)
    up = np.exp(rng.normal(np.log(0.1) + 0.01 * (age - 20), 0.9))
    flat = np.exp(rng.normal(np.log(0.2), 0.9, 40000))
    down = np.exp(rng.normal(np.log(0.3) - 0.01 * (age - 20), 0.9))
    m = medians(age, up)
    ok = [verdict([m, m])[0] == "SUPPORTED", verdict([m, medians(age, down)])[0] == "CONTRADICTED",
          verdict([m, np.array([1, 2, 1.5, 3, 2.5, 4, 5.0])])[0] == "INCONCLUSIVE", abs(m[0] / (0.1 * np.exp(0.05)) - 1) < 0.08, len(m) == 7,
          verdict([m, np.array([1, 1.2, 1.15, 1.3, 1.4, 1.5, 1.6])])[0] == "SUPPORTED"]
    print("selftest (rise supported, fall contradicted, two steps inconclusive, median recovered, 7 bands, one small step allowed):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    import pandas as pd
    d = Path(sys.argv[1])
    fr = []
    for x in "DEF":
        demo = pd.read_sas(d / f"DEMO_{x}.xpt")[["SEQN", "RIDAGEYR", "RIAGENDR"]]
        crp = pd.read_sas(d / f"CRP_{x}.xpt")[["SEQN", "LBXCRP"]]
        bmx = pd.read_sas(d / f"BMX_{x}.xpt")[["SEQN", "BMXBMI"]]
        fr.append(demo.merge(crp, on="SEQN").merge(bmx, on="SEQN", how="left"))
    df = pd.concat(fr)
    df = df[(df["RIDAGEYR"] >= 20) & df["LBXCRP"].notna()]
    print(f"U9b: NHANES 2005-2010, adults 20 and over with a CRP value: {len(df)} ; above 1.0 mg/dL: {int((df['LBXCRP'] > 1.0).sum())} (excluded in the primary read)")

    def read(sub, tag):
        out = []
        for sx, name in ((1, "men"), (2, "women")):
            s = sub[sub["RIAGENDR"] == sx]
            a, c = s["RIDAGEYR"].to_numpy(float), s["LBXCRP"].to_numpy(float) * 10
            m = medians(a, c)
            n = [int(((a >= lo) & (a <= hi)).sum()) for lo, hi in BANDS]
            iqr = [np.percentile(c[(a >= lo) & (a <= hi)], 75) / max(np.percentile(c[(a >= lo) & (a <= hi)], 25), 1e-9) for lo, hi in BANDS]
            print(f"  {tag}, {name}: median mg/L by band " + ", ".join(f"{lo}-{'+' if hi > 100 else hi}: {v:.2f} (n {k})" for (lo, hi), v, k in zip(BANDS, m, n))
                  + f" ; oldest/youngest {m[-1] / m[0]:.2f} ; interquartile ratio within band, median {np.median(iqr):.1f}")
            out.append(m)
        v, r = verdict(out)
        print(f"  {tag}: {v} (men {r[0]}, women {r[1]})")
        return v
    v = read(df[df["LBXCRP"] <= 1.0], "PRIMARY (CRP at most 10 mg/L)")
    print("SENSITIVITY (not a verdict)")
    read(df[(df["LBXCRP"] <= 1.0) & (df["BMXBMI"] >= 18.5) & (df["BMXBMI"] < 25)], "body-mass index 18.5 to 25")
    read(df, "no exclusion")
    print(f"VERDICT U9b (frozen rule): {v}")
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
