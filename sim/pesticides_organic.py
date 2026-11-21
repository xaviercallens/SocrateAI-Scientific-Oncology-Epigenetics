#!/usr/bin/env python3
"""E3 — pesticides by work and income; does buying organic food go with lower exposure?
(protocol/PREREG-E3-pesticides-organic.md)

    python3 sim/pesticides_organic.py --selftest
    python3 sim/pesticides_organic.py DIR > results/pesticides_organic_log.txt

DIR holds the NHANES public files of E2 plus OPD (D, E, G), UPHOPM (E-H), CBQPFA (E, F), ALB_CR.
Unweighted: describes the people examined, not the US population.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exposure_work_income import FACTORY, MANUAL, OFFICE, SEED, boot, load, strat_auc  # noqa: E402

PEST = [("DMTP, organophosphates", "dmtp"), ("TCPy, chlorpyrifos", "tcpy"), ("3-PBA, pyrethroids", "pba"), ("2,4-D, herbicide", "d24")]
DIS = [("bisphenol A", "bpa"), ("MnBP, a phthalate", "mbp"), ("DEHP metabolite", "mhh"), ("PFOS", "pfos"), ("PFOA", "pfoa")]


def selftest() -> int:
    rng = np.random.default_rng(3)
    n = 60000                      # 6,000 gave +0.231: sampling noise of the synthetic draw, not the formula
    strata = rng.integers(0, 6, n)
    hi = rng.random(n) < 0.5
    buy = (rng.random(n) < np.where(hi, 0.5, 0.3)).astype(float)
    x = strat_auc(buy, hi, ~hi, strata)
    diff = 2 * (x - 0.5)
    ok = abs(diff - 0.2) < 0.03
    print(f"selftest: share difference recovered from the AUC of a yes/no answer: {diff:+.3f} (planted +0.200)")
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def add(df: pd.DataFrame, d: Path) -> pd.DataFrame:
    def rd(name):
        return pd.read_sas(d / name, format="xport").set_index("SEQN")

    cr = pd.concat([rd(f"ALB_CR_{c}.xpt")["URXUCR"] for c in "DEFGH"])
    cr = cr[~cr.index.duplicated()]
    src = {"dmtp": ("URXOP3", ["OPD_D", "OPD_E", "OPD_G"]), "tcpy": ("URXTCC", [f"UPHOPM_{c}" for c in "EFGH"]),
           "pba": ("URXOPM", [f"UPHOPM_{c}" for c in "EFGH"]), "d24": ("URX24D", [f"UPHOPM_{c}" for c in "EFGH"])}
    for key, (var, files) in src.items():
        s = pd.concat([rd(f + ".xpt")[var] for f in files])
        s = s[~s.index.duplicated()]
        df[key] = (s / cr.reindex(s.index)).reindex(df.index)
    org = pd.concat([rd(f"CBQPFA_{c}.xpt")["CBD740"] for c in "EF"])
    df["organic"] = org.reindex(df.index)
    return df


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    d = Path(sys.argv[1])
    df = add(load(d), d)
    df = df[df["RIDAGEYR"] >= 20].copy()
    age = df["RIDAGEYR"].to_numpy()
    band = np.digitize(age, [35, 50, 65])
    pir = df["INDFMPIR"].to_numpy()
    inc = np.where(np.isnan(pir), -1, np.digitize(pir, [1.3, 3.5]))
    strata = np.array([f"{c}{int(s)}{b}" for c, s, b in zip(df["cycle"], df["RIAGENDR"], band)])
    strata_inc = np.array([f"{s}i{i}" for s, i in zip(strata, inc)])
    unit = np.array([f"{c}-{int(a)}-{int(b)}" for c, a, b in zip(df["cycle"], df["SDMVSTRA"], df["SDMVPSU"])])
    occ, ind = df["OCD241"].to_numpy(), df["OCD231"].to_numpy()
    worker = (age <= 64) & np.isin(occ, list(range(1, 23)))
    org = df["organic"].to_numpy()
    G = {"manual": worker & np.isin(occ, list(MANUAL)), "office": worker & np.isin(occ, list(OFFICE)),
         "farm": worker & ((occ == 18) | (ind == 1)), "factory": worker & np.isin(ind, list(FACTORY)),
         "low income": pir < 1.3, "high income": pir >= 3.5,
         "buyers": (org == 1) & (inc >= 0), "non-buyers": (org == 2) & (inc >= 0)}
    rng = np.random.default_rng(SEED)
    print("E3 — PESTICIDES BY WORK AND INCOME; ORGANIC FOOD AS A PROXY (NHANES public files; unweighted; 0.5 = no difference)")
    print(f"  adults aged 20 or more: {len(df)} ; answered the organic question yes or no: {int(np.isin(org, [1, 2]).sum())} "
          f"(yes {int((org == 1).sum())}, no {int((org == 2).sum())})")

    def line(label, key, a, b, st=strata):
        v = df[key].to_numpy(float)
        k = ~np.isnan(v)
        na, nb = int((G[a] & k).sum()), int((G[b] & k).sum())
        if min(na, nb) < 20:
            print(f"    {label}: {a} {na} against {b} {nb} : too few")
            return float("nan"), float("nan"), float("nan"), False
        x = strat_auc(v[k], G[a][k], G[b][k], st[k])
        lo, hi = boot(v[k], G[a][k], G[b][k], st[k], unit[k], rng)
        big = min(na, nb) >= 300
        print(f"    {label}: {a} {na} against {b} {nb} ; medians {np.median(v[G[a] & k]):.3g} against {np.median(v[G[b] & k]):.3g} ; "
              f"AUC {x:.3f} [{lo:.3f}, {hi:.3f}]{'' if big else '  (fewer than 300: UNINFORMATIVE)'}")
        return x, lo, hi, big

    def up(r):
        return r[3] and r[0] > 0.5 and r[1] > 0.5

    def down(r):
        return r[3] and r[0] < 0.5 and r[2] < 0.5

    print("\nCONTROLS")
    ok = True
    r = line("K1 lead", "lead", "manual", "office")
    c = r[3] and r[0] >= 0.55 and r[1] > 0.5
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K1 (AUC >= 0.55, lower bound > 0.5)")
    n_org = int((np.isin(org, [1, 2])).sum())
    c = n_org >= 3000
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K2 adults with a yes/no answer to the organic question: {n_org} (needs >= 3,000)")
    v = df["dmtp"].to_numpy(float)
    k = ~np.isnan(v) & (G["buyers"] | G["non-buyers"])
    lab, sk = G["buyers"][k].copy(), strata_inc[k]
    sh = np.random.default_rng(SEED + 1)
    for s in np.unique(sk):
        j = np.where(sk == s)[0]
        lab[j] = lab[sh.permutation(j)]
    xs = strat_auc(v[k], lab, ~lab, sk)
    c = 0.46 <= xs <= 0.54
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K3 buyer labels shuffled within strata, DMTP: AUC {xs:.3f} (needs 0.46 to 0.54)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nPREDICTIONS")
    print("  work and pesticides: manual against office occupations")
    rx = [line(label, key, "manual", "office") for label, key in PEST]
    x1 = sum(up(r) for r in rx) >= 2
    print(f"X1 (manual higher for at least two of four): {'CONFIRMED' if x1 else 'REFUTED'}")
    print("  farm work against office (expected too small)")
    for label, key in PEST:
        line(label, key, "farm", "office")
    print("  factory against office occupations (descriptive)")
    for label, key in PEST:
        line(label, key, "factory", "office")

    print("  income and pesticides: low against high")
    ri = [line(label, key, "low income", "high income") for label, key in PEST]
    i1 = sum(up(r) for r in ri) >= 2
    print(f"I1 (higher at low income for at least two of four): {'CONFIRMED' if i1 else 'REFUTED'} "
          f"({sum(up(r) for r in ri)} higher at low income, {sum(down(r) for r in ri)} higher at high income)")

    print("  O1 income and organic food")
    b = np.where(org == 1, 1.0, np.where(org == 2, 0.0, np.nan))
    k = ~np.isnan(b)
    for name, m in (("low income", G["low income"]), ("middle", (pir >= 1.3) & (pir < 3.5)), ("high income", G["high income"])):
        print(f"    {name}: {int((m & k).sum())} adults, {100 * b[m & k].mean():.1f} % bought organic food in the past 30 days")
    x = strat_auc(b[k], G["high income"][k], G["low income"][k], strata[k])
    lo, hi = boot(b[k], G["high income"][k], G["low income"][k], strata[k], unit[k], rng)
    dif, dlo, dhi = 200 * (x - 0.5), 200 * (lo - 0.5), 200 * (hi - 0.5)
    o1 = dif >= 10 and dlo > 0
    print(f"    difference high minus low, within cycle, sex and age band: {dif:+.1f} points [{dlo:+.1f}, {dhi:+.1f}]")
    print(f"O1 (at least 10 points, lower bound > 0): {'CONFIRMED' if o1 else 'REFUTED'}")

    print("  O2 organic buyers against non-buyers at similar income: pesticides")
    ro = [line(label, key, "buyers", "non-buyers", strata_inc) for label, key in PEST]
    o2 = down(ro[0])
    print(f"O2 (DMTP lower in buyers, upper bound < 0.5): {'CONFIRMED' if o2 else 'REFUTED'}")
    print("  O3 organic buyers against non-buyers at similar income: disruptors")
    rd_ = [line(label, key, "buyers", "non-buyers", strata_inc) for label, key in DIS]
    o3 = sum(down(r) for r in rd_) >= 2
    print(f"O3 (lower in buyers for at least two of five): {'CONFIRMED' if o3 else 'REFUTED'} "
          f"({sum(down(r) for r in rd_)} lower, {sum(up(r) for r in rd_)} higher)")

    print("\n  descriptive (tier X): buyers against non-buyers WITHOUT the income strata")
    for label, key in PEST + DIS:
        v = df[key].to_numpy(float)
        k = ~np.isnan(v)
        print(f"    {label}: AUC {strat_auc(v[k], G['buyers'][k], G['non-buyers'][k], strata[k]):.3f}")
    print("  descriptive (tier X): adults reporting a past cancer, by income")
    print("  WARNING: survivors who report a diagnosis; more screening and longer survival at high income raise this share by themselves")
    canc = df["MCQ220"].to_numpy()
    cb = np.where(canc == 1, 1.0, np.where(canc == 2, 0.0, np.nan))
    k = ~np.isnan(cb)
    for name, m in (("low income", G["low income"]), ("high income", G["high income"])):
        print(f"    {name}: {int((m & k).sum())} adults, {100 * cb[m & k].mean():.1f} % report a past cancer (not adjusted for age)")
    x = strat_auc(cb[k], G["high income"][k], G["low income"][k], strata[k])
    lo, hi = boot(cb[k], G["high income"][k], G["low income"][k], strata[k], unit[k], rng)
    print(f"    difference high minus low, within cycle, sex and age band: {200 * (x - 0.5):+.1f} points "
          f"[{200 * (lo - 0.5):+.1f}, {200 * (hi - 0.5):+.1f}]")

    print("\n" + "=" * 78)
    if o1 and o2 and o3:
        print("VERDICT: the chain 'income -> organic -> fewer disruptors' holds in this sample")
    elif o1 and o2:
        print("VERDICT: buying organic goes with fewer of some pesticides, not with fewer disruptors in general")
    elif o1:
        print("VERDICT: higher incomes buy more organic, without a visible difference in pesticide levels")
    else:
        print("VERDICT: the proxy does not follow income")
    return 0


if __name__ == "__main__":
    sys.exit(main())
