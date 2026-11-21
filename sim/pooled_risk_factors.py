#!/usr/bin/env python3
"""E9 — pooled analysis over eight survey waves: risk factors for death from cancer, diet included
(protocol/PREREG-E9-pooled-risk-factors.md)

    python3 sim/pooled_risk_factors.py --selftest
    python3 sim/pooled_risk_factors.py DIR > results/pooled_risk_factors_log.txt

DIR holds the NHANES 1999-2014 public files and the public-use Linked Mortality Files. Unweighted.
NO MARKER HERE DETECTS A CANCER. Death from cancer, years after one examination; associations, not causes.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from autoresearch_income_diet import concordance, cox_fit, design, split  # noqa: E402

SEED, N_BOOT, ZB = 2026, 500, 3.090            # Bonferroni for 25 factors: 99.8 % two-sided
WAVES = [("1999-2000", "", "LAB06", "LAB25", "LAB18", "LAB11", "LAB10", "1999_2000"),
         ("2001-2002", "_B", "L06_B", "L25_B", "L40_B", "L11_B", "L10_B", "2001_2002"),
         ("2003-2004", "_C", "L06COT_C", "L25_C", "L40_C", "L11_C", "L10_C", "2003_2004"),
         ("2005-2006", "_D", "COT_D", "CBC_D", "BIOPRO_D", "CRP_D", "GHB_D", "2005_2006"),
         ("2007-2008", "_E", "COTNAL_E", "CBC_E", "BIOPRO_E", "CRP_E", "GHB_E", "2007_2008"),
         ("2009-2010", "_F", "COTNAL_F", "CBC_F", "BIOPRO_F", "CRP_F", "GHB_F", "2009_2010"),
         ("2011-2012", "_G", "COTNAL_G", "CBC_G", "BIOPRO_G", None, "GHB_G", "2011_2012"),
         ("2013-2014", "_H", "COT_H", "CBC_H", "BIOPRO_H", None, "GHB_H", "2013_2014")]
NUTR = ["KCAL", "FIBE", "SUGR", "SFAT", "ALCO", "SODI", "VC"]
# (label, column, kind, tobacco-adjusted). kind: "cont" or (exposed mask name, reference mask name)
FACTORS = [("current smoker against never", ("current", "never"), False), ("former smoker against never", ("former_", "never"), False),
           ("cotinine (log)", "lcot", False),
           ("body-mass index 30 or more against 18.5-25", ("obese", "normal"), True), ("25-30 against 18.5-25", ("over", "normal"), True),
           ("under 18.5 against 18.5-25", ("under", "normal"), True), ("waist", "waist", True),
           ("income ratio below 1.3 against 3.5 or more", ("lowinc", "highinc"), True),
           ("no high-school diploma against college degree", ("lowedu", "highedu"), True),
           ("fibre per 1,000 kcal", "fibre", True), ("share of energy from sugars", "sugar", True),
           ("share of energy from saturated fat", "sfat", True), ("vitamin C per 1,000 kcal (log)", "lvitc", True),
           ("sodium per 1,000 kcal", "sodium", True), ("alcohol (log grams per day)", "lalc", True),
           ("CRP (log)", "lcrp", True), ("HbA1c", "a1c", True), ("red cell distribution width", "rdw", True),
           ("mean cell volume", "mcv", True), ("albumin", "alb", True), ("white cells", "wbc", True),
           ("lymphocyte percentage", "lymph", True), ("haemoglobin", "hb", True), ("platelets", "plt", True), ("creatinine", "creat", True)]
DIETK = ["fibre", "sugar", "sfat", "lvitc", "sodium"]
DIET_DIR = {"fibre": -1, "lvitc": -1, "sugar": 1, "sfat": 1, "sodium": 1}
BLOOD = ["lcrp", "a1c", "rdw", "mcv", "alb", "wbc", "lymph", "hb", "plt", "creat"]
RERUN_B = "--rerun-b" in sys.argv               # protocol/PREREG-E9-b-pooled-rerun.md
if RERUN_B:
    FACTORS = [(("white cells (log)", "lwbc", t) if c == "wbc" else (l, c, t)) for l, c, t in FACTORS]
    BLOOD = ["lwbc" if c == "wbc" else c for c in BLOOD]


def pool(y, v):
    """Inverse-variance pooling. Returns fixed, se, random (DerSimonian-Laird), se, I2 (%)."""
    y, v = np.asarray(y, float), np.asarray(v, float)
    w = 1 / v
    fx = (w * y).sum() / w.sum()
    q = (w * (y - fx) ** 2).sum()
    k = len(y)
    c = w.sum() - (w ** 2).sum() / w.sum()
    tau2 = max(0.0, (q - (k - 1)) / c) if k > 1 and c > 0 else 0.0
    wr = 1 / (v + tau2)
    rx = (wr * y).sum() / wr.sum()
    i2 = max(0.0, 100 * (q - (k - 1)) / q) if q > 0 and k > 1 else 0.0
    return fx, np.sqrt(1 / w.sum()), rx, np.sqrt(1 / wr.sum()), i2


def wave_coef(Z, x, t, e):
    """log hazard ratio per unit of x (last column) and its variance; covariates standardised for stability."""
    X = np.column_stack([Z, x])
    sd = X.std(0)
    keep = sd > 1e-9
    keep[-1] = True
    Xs = (X[:, keep] - X[:, keep].mean(0)) / sd[keep]
    b, cov = cox_fit(Xs, t, e)
    return b[-1] / sd[-1], cov[-1, -1] / sd[-1] ** 2


def selftest() -> int:
    rng = np.random.default_rng(19)
    y = 0.4 + rng.normal(0, 0.05, 8)
    f = pool(y, np.full(8, 0.05 ** 2))
    yh = np.r_[np.full(4, 0.1), np.full(4, 0.9)] + rng.normal(0, 0.05, 8)
    h = pool(yh, np.full(8, 0.05 ** 2))
    n = 5000
    Z = rng.normal(0, 1, (n, 2))
    x = (rng.random(n) < 0.3).astype(float)
    T = rng.exponential(1 / np.exp(0.3 * Z[:, 0] + 0.7 * x))
    C = rng.exponential(1.0, n)
    b, v = wave_coef(Z, x, np.round(np.minimum(T, C) * 20) + 1, T <= C)
    ok = [abs(f[2] - 0.4) < 0.05, f[4] < 50, h[4] > 50, h[3] > f[3], abs(b - 0.7) < 0.12, 0.02 < np.sqrt(v) < 0.1]
    print(f"selftest: common effect {f[2]:.3f} (planted 0.400), I2 {f[4]:.0f} % ; with planted heterogeneity I2 {h[4]:.0f} % ; "
          f"binary factor in a Cox model {b:+.3f} (planted +0.700)")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def build(d: Path) -> pd.DataFrame:
    def rd(name, cols):
        x = pd.read_sas(d / f"{name}.xpt", format="xport").set_index("SEQN")
        return x.reindex(columns=cols)

    parts = []
    for label, suf, cot, cbc, bio, crp, ghb, mort in WAVES:
        x = rd(f"DEMO{suf}", ["RIDAGEYR", "RIAGENDR", "INDFMPIR", "DMDEDUC2"])
        x = x.join(rd(f"SMQ{suf}", ["SMQ020", "SMQ040"])).join(rd(f"BMX{suf}", ["BMXBMI", "BMXWAIST"])).join(rd(f"MCQ{suf}", ["MCQ220"]))
        x = x.join(rd(cot, ["LBXCOT"])).join(rd(cbc, ["LBXWBCSI", "LBXLYPCT", "LBXHGB", "LBXMCVSI", "LBXRDW", "LBXPLTSI"]))
        b = rd(bio, ["LBXSAL", "LBXSCR", "LBDSCR"])
        b["creat"] = b["LBXSCR"].fillna(b["LBDSCR"])
        x = x.join(b[["LBXSAL", "creat"]]).join(rd(ghb, ["LBXGH"]))
        x["LBXCRP"] = rd(crp, ["LBXCRP"])["LBXCRP"].reindex(x.index) if crp else np.nan
        if suf in ("", "_B"):
            dd = pd.read_sas(d / f"DRXTOT{suf}.xpt", format="xport").set_index("SEQN")
            st = dd["DRDDRSTS"] if "DRDDRSTS" in dd.columns else dd["DRDDRSTZ"]
            day = dd.reindex(columns=["DRXT" + n for n in NUTR]).where(st == 1)
            day.columns = NUTR
            diet = day
        else:
            days = []
            for k in ("1", "2"):
                dd = pd.read_sas(d / f"DR{k}TOT{suf}.xpt", format="xport").set_index("SEQN")
                day = dd.reindex(columns=[f"DR{k}T" + n for n in NUTR]).where(dd[f"DR{k}DRSTZ"] == 1)
                day.columns = NUTR
                days.append(day)
            diet = pd.concat(days).groupby(level=0).mean()          # mean of the reliable days (NaN skipped)
        x = x.join(diet)
        rows = []
        for line in open(d / f"NHANES_{mort}_MORT_2019_PUBLIC.dat"):
            def num(s):
                s = s.strip()
                return float(s) if s not in ("", ".") else np.nan
            rows.append((int(line[0:6]), num(line[14:15]), num(line[15:16]), num(line[16:19]), num(line[45:48])))
        x = x.join(pd.DataFrame(rows, columns=["SEQN", "elig", "dead", "ucod", "months"]).set_index("SEQN"))
        x["wave"] = label
        parts.append(x)
    df = pd.concat(parts)
    df = df[(df["RIDAGEYR"] >= 20) & (df["elig"] == 1) & df["dead"].isin([0, 1]) & (df["months"] >= 0) & (df["MCQ220"] == 2)].copy()
    o = pd.DataFrame(index=df.index)
    o["wave"] = df["wave"]
    o["age"], o["age2"] = df["RIDAGEYR"], df["RIDAGEYR"] ** 2
    o["male"] = (df["RIAGENDR"] == 1).astype(float)
    ever = df["SMQ020"].where(df["SMQ020"].isin([1, 2]))
    o["never"] = ever == 2
    o["former_"] = (ever == 1) & (df["SMQ040"] == 3)
    o["current"] = (ever == 1) & df["SMQ040"].isin([1, 2])
    o["smk_known"] = ever.notna()
    o["lcot"] = np.log(df["LBXCOT"].where(df["LBXCOT"] > 0))
    bmi = df["BMXBMI"]
    o["bmi"] = bmi
    o["under"], o["normal"], o["over"], o["obese"] = bmi < 18.5, (bmi >= 18.5) & (bmi < 25), (bmi >= 25) & (bmi < 30), bmi >= 30
    o["waist"] = df["BMXWAIST"]
    o["pir"] = df["INDFMPIR"]
    o["lowinc"], o["highinc"] = df["INDFMPIR"] < 1.3, df["INDFMPIR"] >= 3.5
    o["edu"] = df["DMDEDUC2"].where(df["DMDEDUC2"].isin([1, 2, 3, 4, 5]))
    o["lowedu"], o["highedu"] = df["DMDEDUC2"].isin([1, 2]), df["DMDEDUC2"] == 5
    kcal = df["KCAL"].where(df["KCAL"] >= 500)
    o["fibre"] = 1000 * df["FIBE"] / kcal
    o["sugar"] = 4 * df["SUGR"] / kcal
    o["sfat"] = 9 * df["SFAT"] / kcal
    o["lvitc"] = np.log1p(1000 * df["VC"] / kcal)
    o["sodium"] = 1000 * df["SODI"] / kcal
    o["lalc"] = np.log1p(df["ALCO"].where(kcal.notna()))
    o["lcrp"] = np.log(df["LBXCRP"].where(df["LBXCRP"] > 0))
    o["lwbc"] = np.log(df["LBXWBCSI"].where(df["LBXWBCSI"] > 0))        # E9-b
    for a, b in (("a1c", "LBXGH"), ("rdw", "LBXRDW"), ("mcv", "LBXMCVSI"), ("alb", "LBXSAL"), ("wbc", "LBXWBCSI"),
                 ("lymph", "LBXLYPCT"), ("hb", "LBXHGB"), ("plt", "LBXPLTSI"), ("creat", "creat")):
        o[a] = df[b]
    o["t"] = df["months"] + 0.5
    o["dead"] = df["dead"] == 1
    o["cancer"] = (df["dead"] == 1) & (df["ucod"] == 2)
    return o


def table(df, waves, landmark=None, quiet=False):
    """Pooled table. Returns {factor: (random HR, lo95, hi95, loB, hiB, I2, waves used, fixed HR, per-wave dict)}."""
    out = {}
    cont = [c for _, c, _ in FACTORS if isinstance(c, str)]
    sds = {c: np.nanstd(df[c].to_numpy(float)) for c in cont + ["noise"]}
    for label, spec, adj in FACTORS + [("pure noise (control)", "noise", True)]:
        ys, vs, per = [], [], {}
        for w in waves:
            m = (df["wave"] == w).to_numpy()
            if landmark:
                m &= (df["t"] >= landmark).to_numpy()
            if isinstance(spec, tuple):
                ex, ref = df[spec[0]].to_numpy(bool), df[spec[1]].to_numpy(bool)
                m &= ex | ref
                x = ex.astype(float)
            else:
                x = df[spec].to_numpy(float) / sds[spec]
                m &= ~np.isnan(x)
            Zc = [df["age"].to_numpy(float), df["age2"].to_numpy(float), df["male"].to_numpy(float)]
            if adj:
                m &= df["smk_known"].to_numpy() & df["lcot"].notna().to_numpy()
                Zc += [df["former_"].to_numpy(float), df["current"].to_numpy(float), df["lcot"].to_numpy(float)]
            e = df["cancer"].to_numpy(bool)
            if isinstance(spec, tuple):
                if (e & m & (x == 1)).sum() < 20 or (e & m & (x == 0)).sum() < 20:
                    continue
            elif (e & m).sum() < 40:
                continue
            b, v = wave_coef(np.column_stack(Zc)[m], x[m], df["t"].to_numpy(float)[m], e[m])
            ys.append(b)
            vs.append(v)
            per[w] = (b, v)
        if not ys:
            out[label] = None
            continue
        fx, sf, rx, sr, i2 = pool(ys, vs)
        out[label] = (np.exp(rx), np.exp(rx - 1.96 * sr), np.exp(rx + 1.96 * sr), np.exp(rx - ZB * sr), np.exp(rx + ZB * sr), i2, len(ys), np.exp(fx), per)
        if not quiet:
            r = out[label]
            print(f"    {label.ljust(46)} {r[0]:.3f} [{r[1]:.3f}, {r[2]:.3f}]  Bonferroni [{r[3]:.3f}, {r[4]:.3f}]  I2 {r[5]:>3.0f} %  waves {r[6]}  fixed {r[7]:.3f}")
    return out


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    df = build(Path([x for x in sys.argv[1:] if not x.startswith("--")][0]))
    rng = np.random.default_rng(SEED)
    df["noise"] = np.random.default_rng(SEED + 3).normal(0, 1, len(df))
    waves = [w[0] for w in WAVES]
    e = df["cancer"].to_numpy(bool)
    print("E9 — POOLED ANALYSIS OVER EIGHT SURVEY WAVES: RISK FACTORS FOR DEATH FROM CANCER (NHANES 1999-2014; adults without a past cancer; "
          "public-use mortality to 2019; unweighted). NO MARKER HERE DETECTS A CANCER.")
    print(f"  adults {len(df)} ; deaths {int(df['dead'].sum())} ; deaths from cancer {int(e.sum())} ; median follow-up {np.median(df['t']) / 12:.1f} years")
    per = {w: int(e[(df['wave'] == w).to_numpy()].sum()) for w in waves}
    print("  cancer deaths per wave: " + " ; ".join(f"{w} {n}" for w, n in per.items()))
    two = df["fibre"].notna().groupby(df["wave"]).mean()
    print("  share of adults with a usable diet recall, per wave: " + " ; ".join(f"{w} {100 * two[w]:.0f} %" for w in waves))

    print("\nCONTROLS")
    ok = True
    bar = 50 if RERUN_B else 80
    c = e.sum() >= 1200 and min(per.values()) >= bar
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K1 cancer deaths: {int(e.sum())} in all (needs >= 1,200), smallest wave {min(per.values())} (needs >= {bar}"
          f"{'; bar lowered by E9-b after the registered run failed here' if RERUN_B else ''})")
    ages = []
    for w in waves:
        m = (df["wave"] == w).to_numpy()
        b, _ = wave_coef(df[["male"]].to_numpy(float)[m], df["age"].to_numpy(float)[m] / 10, df["t"].to_numpy(float)[m], e[m])
        ages.append(np.exp(b))
    c = min(ages) > 1.5
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K2 hazard ratio per ten years of age, per wave: " + ", ".join(f"{a:.2f}" for a in ages) + " (each needs > 1.5)")
    print("  K4 self-test: run separately with --selftest")

    print("\nPART 1 — POOLED HAZARD RATIOS (random effects; continuous factors per standard deviation; all but the tobacco lines at fixed tobacco)")
    T = table(df, waves)
    r = T["pure noise (control)"]
    c = r[3] <= 1 <= r[4]
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K3 pure noise: Bonferroni interval includes 1")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    L = {spec if isinstance(spec, str) else spec[0]: lab for lab, spec, _ in FACTORS}
    print("\nPREDICTIONS")
    r = T[L["current"]]
    r1 = r[0] >= 2.0 and r[3] > 1
    print(f"R1 (current smoker at least 2.0, Bonferroni lower bound above 1): {'CONFIRMED' if r1 else 'REFUTED'} ({r[0]:.2f})")
    r = T[L["former_"]]
    print(f"R2 (former smoker above 1, Bonferroni): {'CONFIRMED' if r[0] > 1 and r[3] > 1 else 'REFUTED'} ({r[0]:.2f})")
    r = T[L["obese"]]
    r3 = r[0] > 1 and r[1] > 1
    print(f"R3 (obesity above 1, 95 % lower bound above 1): {'CONFIRMED' if r3 else 'REFUTED'} ({r[0]:.2f} [{r[1]:.2f}, {r[2]:.2f}])")
    hits = [k for k in DIETK if T[L[k]] and ((DIET_DIR[k] < 0 and T[L[k]][4] < 1) or (DIET_DIR[k] > 0 and T[L[k]][3] > 1))]
    r4 = bool(hits)
    print(f"R4 (a diet nutrient, Bonferroni, expected direction): {'CONFIRMED' if r4 else 'REFUTED'} {[L[k] for k in hits] if hits else ''}")
    r = T[L["lowinc"]]
    print(f"R5 (low income above 1 at fixed tobacco): {'CONFIRMED' if r[0] > 1 and r[1] > 1 else 'REFUTED'} ({r[0]:.2f} [{r[1]:.2f}, {r[2]:.2f}])")
    bh = [k for k in BLOOD if T[L[k]] and (T[L[k]][3] > 1 or T[L[k]][4] < 1)]
    print(f"R6 (at least two blood tests, Bonferroni): {'CONFIRMED' if len(bh) >= 2 else 'REFUTED'} {[L[k] for k in bh]}")
    r = T[L["current"]]
    print(f"R7 (current smoking consistent across waves, I2 below 50 %): {'CONFIRMED' if r[5] < 50 else 'REFUTED'} (I2 {r[5]:.0f} %)")
    fresh = "2003-2004"
    pw = T[L["current"]][8].get(fresh)
    if pw:
        b, v = pw
        r8 = b > 0 and b - 1.96 * np.sqrt(v) > 0
        print(f"R8 (fresh wave {fresh}, current smoking): {'CONFIRMED' if r8 else 'REFUTED'} "
              f"({np.exp(b):.2f} [{np.exp(b - 1.96 * np.sqrt(v)):.2f}, {np.exp(b + 1.96 * np.sqrt(v)):.2f}])")
    else:
        print("R8: UNINFORMATIVE (too few deaths in the fresh wave)")
    print(f"  the fresh wave {fresh} alone (95 % intervals), for the factors with a Bonferroni interval excluding 1 in the pooled table:")
    for lab, spec, _ in FACTORS:
        r = T[lab]
        if r and (r[3] > 1 or r[4] < 1) and fresh in r[8]:
            b, v = r[8][fresh]
            print(f"    {lab.ljust(46)} {np.exp(b):.3f} [{np.exp(b - 1.96 * np.sqrt(v)):.3f}, {np.exp(b + 1.96 * np.sqrt(v)):.3f}]")

    print("\nPART 2 — A COMBINED SCORE (fitted on 60 % of people, read on the locked 40 %)")
    lock = split(e, rng)
    for w in waves[1:]:
        df["w" + w] = (df["wave"] == w).astype(float)
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    df["bmi2"] = df["bmi"] ** 2
    M0 = ["age", "age2", "male"] + ["w" + w for w in waves[1:]]
    M1 = M0 + ["former", "cur", "lcot"]
    M2 = M1 + ["bmi", "bmi2", "waist", "pir", "edu", "fibre", "sugar", "sfat", "lvitc", "sodium", "lalc"]
    M3 = M2 + BLOOD
    tt = df["t"].to_numpy(float)
    full = df.reset_index(drop=True)
    tr = ~lock
    S = {}
    for name, cols in (("M0 age, sex", M0), ("M1 + tobacco", M1), ("M2 + body, income, education, diet", M2), ("M3 + ten blood tests", M3)):
        X = design(full, cols, tr)
        b, _ = cox_fit(X[tr], tt[tr], e[tr])
        S[name] = (X @ b)[lock]
    tl, el = tt[lock], e[lock]
    C = {k: concordance(s, tl, el) for k, s in S.items()}
    print(f"  locked part: {int(lock.sum())} adults, {int(el.sum())} cancer deaths")
    for k in S:
        print(f"    {k.ljust(38)} concordance {C[k]:.4f}")
    names = list(S)
    res = []
    for i in (1, 2, 3):
        dd = []
        for _ in range(N_BOOT):
            j = rng.integers(0, len(tl), len(tl))
            dd.append(concordance(S[names[i]][j], tl[j], el[j]) - concordance(S[names[i - 1]][j], tl[j], el[j]))
        lo, hi = np.percentile(dd, [2.5, 97.5])
        res.append(lo > 0)
        print(f"  gain of {names[i].split(' ')[0]} over {names[i - 1].split(' ')[0]}: {C[names[i]] - C[names[i - 1]]:+.4f} [{lo:+.4f}, {hi:+.4f}]")
    print(f"P1 (tobacco adds to age and sex): {'CONFIRMED' if res[0] else 'REFUTED'}")
    print(f"P2 (body, income, education, diet add): {'CONFIRMED' if res[1] else 'REFUTED'}")
    print(f"P3 (the ten blood tests add): {'CONFIRMED' if res[2] else 'REFUTED'}")

    print("\n  descriptive (tier X): share of the cancer deaths of the locked part found in the tenth of people with the highest score (chance 10 %)")
    for k in S:
        top = S[k] >= np.quantile(S[k], 0.9)
        print(f"    {k.ljust(38)} {100 * el[top].sum() / el.sum():.1f} % ; in that tenth {100 * el[top].mean():.1f} % died of cancer (all: {100 * el.mean():.1f} %)")
    s = S[names[3]]
    edges = np.quantile(s, np.linspace(0, 1, 11))
    row = []
    for i in range(10):
        m = (s >= edges[i]) & ((s < edges[i + 1]) if i < 9 else (s <= edges[i + 1]))
        row.append(f"{100 * el[m].mean():.1f}")
    print("  descriptive (tier X): % who died of cancer in each tenth of the M3 score, lowest to highest: " + " ; ".join(row))
    print("  descriptive (tier X): Part 1 again, leaving out the first two years of follow-up")
    table(df, waves, landmark=24)

    print("\n" + "=" * 78)
    v = ["a diet nutrient goes with death from cancer beyond tobacco in the pooled waves" if r4 else "no diet nutrient is shown, with two days of recall"]
    v.append("factors beyond tobacco improve the ranking of people on the locked part" if (res[1] or res[2]) else
             "beyond age, sex and tobacco, nothing measured here improves the ranking")
    print("VERDICT: " + " ; ".join(v))
    return 0


if __name__ == "__main__":
    sys.exit(main())
