#!/usr/bin/env python3
"""E2 — do adults' exposures follow their work and income?
(protocol/PREREG-E2-exposure-work-income.md)

    python3 sim/exposure_work_income.py --selftest
    python3 sim/exposure_work_income.py DIR > results/exposure_work_income_log.txt

DIR holds the NHANES public files (DEMO, OCQ, EPH/EPHPP, PHTHTE, PFC, PBCD, MCQ; cycles D to H).
Unweighted: describes the people examined, not the US population.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata

SEED, N_BOOT, MIN = 2026, 1000, 10
CYCLES = "DEFGH"
MANUAL, OFFICE = {18, 19, 20, 21, 22}, set(range(1, 11)) | {16, 17}
FACTORY, OFFICE_IND = {5, 6}, {10, 11, 12, 13, 15, 16, 21}
OCC = {1: "management", 2: "business, finance", 3: "computer, mathematics", 4: "architecture, engineering", 5: "science",
       6: "community, social services", 7: "legal", 8: "education", 9: "arts, media", 10: "healthcare practitioners",
       11: "healthcare support", 12: "protective service", 13: "food preparation, serving", 14: "building and grounds cleaning",
       15: "personal care", 16: "sales", 17: "office, administrative support", 18: "farming, fishing, forestry",
       19: "construction, extraction", 20: "installation, maintenance, repair", 21: "production", 22: "transport, material moving"}
EXPO = [("lead (blood)", "lead"), ("bisphenol A (urine)", "bpa"), ("MnBP, a phthalate (urine)", "mbp"),
        ("DEHP metabolite (urine)", "mhh"), ("PFOS (serum)", "pfos"), ("PFOA (serum)", "pfoa")]
DISRUPTORS = ["bpa", "mbp", "mhh", "pfos", "pfoa"]


def auc(hi, lo):
    r = rankdata(np.concatenate([hi, lo]))
    return (r[:len(hi)].sum() - len(hi) * (len(hi) + 1) / 2) / (len(hi) * len(lo))


def strat_auc(v, a, b, strata):
    """Pair-weighted AUC of group a against group b within strata; strata with fewer than MIN in a group left out."""
    num = den = 0.0
    for s in np.unique(strata):
        k = strata == s
        x, y = v[k & a], v[k & b]
        if len(x) < MIN or len(y) < MIN:
            continue
        w = len(x) * len(y)
        num += auc(x, y) * w
        den += w
    return num / den if den else float("nan")


def boot(v, a, b, strata, unit, rng, n=N_BOOT):
    us = np.unique(unit)
    idx = {u: np.where(unit == u)[0] for u in us}
    out = []
    for _ in range(n):
        s = np.concatenate([idx[u] for u in rng.choice(us, len(us))])
        out.append(strat_auc(v[s], a[s], b[s], strata[s]))
    return np.nanpercentile(out, [2.5, 97.5])


def selftest() -> int:
    rng = np.random.default_rng(1)
    n = 4000
    strata = rng.integers(0, 8, n)
    a = rng.random(n) < 0.4
    unit = rng.integers(0, 60, n)
    base = strata * 5.0                                   # a stratum effect that must not leak
    a_conf = rng.random(n) < (0.1 + 0.1 * strata)         # membership depends on the stratum
    v0 = base + rng.normal(0, 1, n)
    v1 = v0 + 0.5 * a
    x0 = strat_auc(v0, a_conf, ~a_conf, strata)
    x1 = strat_auc(v1, a, ~a, strata)
    lo, hi = boot(v1, a, ~a, strata, unit, np.random.default_rng(2), 200)
    hand = strat_auc(np.array([1.0, 2, 3, 4] * 5), np.array([False, True, False, True] * 5), np.array([True, False, True, False] * 5),
                     np.zeros(20, int))
    ok = [abs(x0 - 0.5) < 0.03, 0.60 < x1 < 0.68, lo < x1 < hi and lo > 0.5, abs(hand - 0.75) < 1e-9]
    print(f"selftest: confounded by stratum only {x0:.3f} (needs 0.47 to 0.53); planted shift {x1:.3f} [{lo:.3f}, {hi:.3f}] "
          f"(expected about 0.64); hand case {hand:.3f} (expected 0.750)")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def load(d: Path) -> pd.DataFrame:
    def rd(name):
        return pd.read_sas(d / name, format="xport").set_index("SEQN")

    parts = []
    for c in CYCLES:
        demo = rd(f"DEMO_{c}.xpt")[["RIDAGEYR", "RIAGENDR", "INDFMPIR", "DMDEDUC2", "SDMVSTRA", "SDMVPSU"]]
        df = demo.join(rd(f"OCQ_{c}.xpt")[["OCD231", "OCD241"]]).join(rd(f"MCQ_{c}.xpt")[["MCQ220"]])
        df = df.join(rd(f"PBCD_{c}.xpt")[["LBXBPB"]].rename(columns={"LBXBPB": "lead"}))
        e = rd("EPHPP_H.xpt" if c == "H" else f"EPH_{c}.xpt")
        df["bpa"] = (e["URXBPH"] / e["URXUCR"]).reindex(df.index)
        p = rd(f"PHTHTE_{c}.xpt")
        df["mbp"] = (p["URXMBP"] / p["URXUCR"]).reindex(df.index)
        df["mhh"] = (p["URXMHH"] / p["URXUCR"]).reindex(df.index)
        if c != "H":
            f = rd(f"PFC_{c}.xpt")
            df["pfos"], df["pfoa"] = f["LBXPFOS"].reindex(df.index), f["LBXPFOA"].reindex(df.index)
        else:
            df["pfos"] = df["pfoa"] = np.nan
        df["cycle"] = c
        parts.append(df)
    return pd.concat(parts)


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    df = load(Path(sys.argv[1]))
    df = df[df["RIDAGEYR"] >= 20].copy()
    age = df["RIDAGEYR"].to_numpy()
    band = np.digitize(age, [35, 50, 65])
    strata = np.array([f"{c}{int(s)}{b}" for c, s, b in zip(df["cycle"], df["RIAGENDR"], band)])
    unit = np.array([f"{c}-{int(a)}-{int(b)}" for c, a, b in zip(df["cycle"], df["SDMVSTRA"], df["SDMVPSU"])])
    occ = df["OCD241"].to_numpy()
    ind = df["OCD231"].to_numpy()
    pir = df["INDFMPIR"].to_numpy()
    worker = (age <= 64) & np.isin(occ, list(range(1, 23)))
    G = {"manual": worker & np.isin(occ, list(MANUAL)), "office": worker & np.isin(occ, list(OFFICE)),
         "factory": worker & np.isin(ind, list(FACTORY)), "office industries": worker & np.isin(ind, list(OFFICE_IND)),
         "low income": pir < 1.3, "high income": pir >= 3.5}
    rng = np.random.default_rng(SEED)
    print("E2 — EXPOSURES OF ADULTS BY WORK AND INCOME (NHANES 2005-2014, public files; unweighted; "
          "stratified by cycle, sex and age band; 0.5 = no difference)")
    print(f"  adults aged 20 or more: {len(df)} ; with a current occupation, aged 20-64: {int(worker.sum())}")

    def contrast(key, a, b):
        v = df[key].to_numpy(float)
        k = ~np.isnan(v)
        x = strat_auc(v[k], G[a][k], G[b][k], strata[k])
        lo, hi = boot(v[k], G[a][k], G[b][k], strata[k], unit[k], rng)
        return x, lo, hi, int((G[a] & k).sum()), int((G[b] & k).sum()), float(np.median(v[G[a] & k])), float(np.median(v[G[b] & k]))

    def line(label, key, a, b):
        x, lo, hi, na, nb, ma, mb = contrast(key, a, b)
        small = "" if min(na, nb) >= 300 else "  (fewer than 300: UNINFORMATIVE)"
        print(f"    {label}: {a} {na} against {b} {nb} ; medians {ma:.3g} against {mb:.3g} ; AUC {x:.3f} [{lo:.3f}, {hi:.3f}]{small}")
        return x, lo, hi, min(na, nb) >= 300

    print("\nCONTROLS")
    ok = True
    x, lo, hi, big = line("K1 lead", "lead", "manual", "office")
    c = x >= 0.55 and lo > 0.5 and big
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K1 (AUC >= 0.55, lower bound > 0.5)")
    x, lo, hi, big = line("K2 lead", "lead", "low income", "high income")
    c2 = x > 0.5 and lo > 0.5 and big
    print(f"[{'PASS' if c2 else 'FAIL'}] K2 (AUC > 0.5, lower bound > 0.5) ; reported, does not stop the run")
    v = df["lead"].to_numpy(float)
    k = ~np.isnan(v) & (G["manual"] | G["office"])
    lab = G["manual"][k].copy()
    sk = strata[k]
    sh = np.random.default_rng(SEED + 1)
    for s in np.unique(sk):
        j = np.where(sk == s)[0]
        lab[j] = lab[sh.permutation(j)]
    xs = strat_auc(v[k], lab, ~lab, sk)
    c = 0.47 <= xs <= 0.53
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K3 labels shuffled within strata: AUC {xs:.3f} (needs 0.47 to 0.53)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nPREDICTIONS")
    res = {}
    for title, a, b in (("work: manual against office occupations", "manual", "office"),
                        ("work: factory against office industries", "factory", "office industries"),
                        ("income: low against high", "low income", "high income")):
        print(f"  {title}")
        for label, key in EXPO[1:]:
            res[(a, key)] = line(label, key, a, b)

    def above(a, key):
        x, lo, hi, big = res[(a, key)]
        return big and x > 0.5 and lo > 0.5

    def below(a, key):
        x, lo, hi, big = res[(a, key)]
        return big and x < 0.5 and hi < 0.5

    w1 = sum(above("manual", k) for k in DISRUPTORS) >= 2
    w2 = sum(above("factory", k) for k in DISRUPTORS) >= 2
    s1 = above("low income", "bpa") and above("low income", "mbp")
    s2 = below("low income", "pfos") and below("low income", "pfoa")
    print(f"W1 (manual higher for at least two of five): {'CONFIRMED' if w1 else 'REFUTED'} "
          f"({[k for k in DISRUPTORS if above('manual', k)]} higher ; {[k for k in DISRUPTORS if below('manual', k)]} lower)")
    print(f"W2 (factory higher for at least two of five): {'CONFIRMED' if w2 else 'REFUTED'} "
          f"({[k for k in DISRUPTORS if above('factory', k)]} higher ; {[k for k in DISRUPTORS if below('factory', k)]} lower)")
    print(f"S1 (bisphenol A and MnBP higher at low income): {'CONFIRMED' if s1 else 'REFUTED'}")
    print(f"S2 (PFOS and PFOA higher at high income): {'CONFIRMED' if s2 else 'REFUTED'}")

    print("\n  descriptive (tier X, no interval): each occupation group against all other workers")
    print("    " + "group".ljust(36) + "n".rjust(6) + "".join(key.rjust(7) for _, key in EXPO))
    for g, name in OCC.items():
        a = worker & (occ == g)
        b = worker & (occ != g)
        cells = []
        for _, key in EXPO:
            v = df[key].to_numpy(float)
            k = ~np.isnan(v)
            cells.append(f"{strat_auc(v[k], a[k], b[k], strata[k]):.2f}".rjust(7))
        print("    " + name.ljust(36) + str(int(a.sum())).rjust(6) + "".join(cells))
    edu = df["DMDEDUC2"].to_numpy()
    canc = df["MCQ220"].to_numpy()
    print("  descriptive (tier X): no high-school diploma against college graduates ; and past cancer reported against none")
    print("  WARNING: for cancer the exposure is measured after the diagnosis, in survivors; this cannot show a cause")
    for label, key in EXPO:
        v = df[key].to_numpy(float)
        k = ~np.isnan(v)
        e = strat_auc(v[k], (edu <= 2)[k], (edu == 5)[k], strata[k])
        cc = strat_auc(v[k], (canc == 1)[k], (canc == 2)[k], strata[k])
        lo, hi = boot(v[k], (canc == 1)[k], (canc == 2)[k], strata[k], unit[k], rng)
        print(f"    {label}: education AUC {e:.3f} ; cancer {int(((canc == 1) & k).sum())} against {int(((canc == 2) & k).sum())}, "
              f"AUC {cc:.3f} [{lo:.3f}, {hi:.3f}]")

    print("\n" + "=" * 78)
    if w1:
        print("VERDICT: in this sample, manual workers carry more of at least two disruptors")
    elif s1 and s2:
        print("VERDICT: exposure follows income but not manual work; and there is no single social direction: it depends on the chemical")
    elif s1:
        print("VERDICT: exposure follows income but not manual work")
    elif not w2:
        print("VERDICT: no social or occupational gradient seen for these chemicals by the registered predictions")
    else:
        print("VERDICT: factory work only (W2); see the lines above")
    if s1 and s2 and w1:
        print("         and there is no single social direction: it depends on the chemical")
    return 0


if __name__ == "__main__":
    sys.exit(main())
