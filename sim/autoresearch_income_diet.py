#!/usr/bin/env python3
"""E4 — autoresearch-style loop: income, diet and death from cancer
(protocol/PREREG-E4-autoresearch-income-diet-cancer.md)

    python3 sim/autoresearch_income_diet.py --selftest
    python3 sim/autoresearch_income_diet.py DIR > results/autoresearch_income_diet_log.txt

DIR holds the NHANES public files (cycles D to H) and the public-use Linked Mortality Files (follow-up to 2019).
Fixed harness, one metric (out-of-fold concordance for cancer death), 13 hypotheses in a fixed order,
keep if the metric improved; locked control used once; null loops. Unweighted.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

SEED, FOLDS, N_NULL, N_BOOT, RIDGE = 2026, 5, 20, 500, 1e-3
YEARS = {"D": 2005, "E": 2007, "F": 2009, "G": 2011, "H": 2013}
HYP = [("H1", "tobacco: never / former / current", ["former", "current"]),
       ("H2", "serum cotinine", ["lcot"]),
       ("H3", "alcohol on the recall day", ["lalc"]),
       ("H4", "body-mass index", ["bmi", "bmi2"]),
       ("H5", "fibre per 1,000 kcal", ["fibre"]),
       ("H6", "share of energy from sugars", ["sugar"]),
       ("H7", "share of energy from saturated fat", ["sfat"]),
       ("H8", "vitamin C per 1,000 kcal", ["lvitc"]),
       ("H9", "sodium per 1,000 kcal", ["sodium"]),
       ("H10", "food security", ["foodsec"]),
       ("H11", "education", ["edu"]),
       ("H12", "health insurance", ["insured"]),
       ("H13", "blood lead", ["llead"])]
DIET = {"H5", "H6", "H7", "H8", "H9"}
BASE = ["age", "age2", "male", "cE", "cF", "cG", "cH", "pir"]


# ---------- Cox model (Breslow ties, ridge) ----------

def cox_fit(X, t, e, ridge=RIDGE, iters=30):
    """Returns (beta, covariance). X standardised by the caller."""
    n, p = X.shape
    o = np.argsort(-t, kind="stable")
    X, t, e = X[o], t[o], e[o].astype(float)
    last = np.r_[np.where(np.diff(t) != 0)[0], n - 1]           # last index of each tie group (times descending)
    grp = np.searchsorted(-t[last], -t, side="left")            # tie group of each row
    b = np.zeros(p)
    for _ in range(iters):
        w = np.exp(np.clip(X @ b, -30, 30))
        S0 = np.cumsum(w)[last][grp]                            # sum of w over time >= t_i
        S1 = np.cumsum(w[:, None] * X, 0)[last][grp]
        g = (e[:, None] * (X - S1 / S0[:, None])).sum(0) - ridge * b
        d_g = np.bincount(grp, weights=e / S0, minlength=len(last))   # events/S0 per tie group
        A = np.cumsum(d_g[::-1])[::-1][grp]                     # sum over event times <= t_j
        H = (X * (w * A)[:, None]).T @ X
        m = S1 / S0[:, None]
        H -= (m * e[:, None]).T @ m
        H += ridge * np.eye(p)
        step = np.linalg.solve(H, g)
        b = b + step
        if np.abs(step).max() < 1e-7:
            break
    return b, np.linalg.inv(H)


def concordance(score, t, e):
    """Harrell's C for the event: pairs (event i, anyone with a strictly longer time)."""
    o = np.argsort(t, kind="stable")
    s, t, e = score[o], t[o], e[o]
    num = den = 0.0
    start = np.searchsorted(t, t, side="right")
    for i in np.where(e)[0]:
        later = s[start[i]:]
        if len(later):
            num += (s[i] > later).sum() + 0.5 * (s[i] == later).sum()
            den += len(later)
    return num / den


def design(df, cols, train):
    """Median imputation and standardisation from the training rows; adds a missing indicator per column with gaps."""
    out = []
    for c in cols:
        v = df[c].to_numpy(float)
        miss = np.isnan(v)
        v = np.where(miss, np.nanmedian(v[train]), v)
        out.append(v)
        if miss[train].mean() > 0.005 and c not in ("age2", "bmi2"):
            out.append(miss.astype(float))
    X = np.column_stack(out)
    mu, sd = X[train].mean(0), X[train].std(0)
    keep = sd > 1e-9
    return (X[:, keep] - mu[keep]) / sd[keep]


def oof_metric(df, cols, t, e, fold):
    score = np.zeros(len(df))
    for f in range(FOLDS):
        tr = fold != f
        X = design(df, cols, tr)
        b, _ = cox_fit(X[tr], t[tr], e[tr])
        score[~tr] = X[~tr] @ b
    return concordance(score, t, e)


def loop(df, t, e, fold, verbose=False):
    cols = list(BASE)
    best = oof_metric(df, cols, t, e, fold)
    h0 = best
    kept = []
    if verbose:
        print(f"    H0 reference (age, sex, cycle, income): {best:.4f}")
    for name, label, add in HYP:
        m = oof_metric(df, cols + add, t, e, fold)
        k = m > best
        if verbose:
            print(f"    {name} {label}: {m:.4f} ({m - best:+.4f}) -> {'KEPT' if k else 'discarded'}")
        if k:
            cols, best = cols + add, m
            kept.append(name)
    return h0, best, kept, cols


def selftest() -> int:
    rng = np.random.default_rng(5)
    n = 8000
    X = rng.normal(0, 1, (n, 3))
    T = rng.exponential(1 / np.exp(0.7 * X[:, 0] - 0.4 * X[:, 1]))
    C = rng.exponential(1.5, n)
    t, e = np.round(np.minimum(T, C) * 20) + 1, T <= C
    b, cov = cox_fit(X, t, e)
    c_true = concordance(X @ np.array([0.7, -0.4, 0.0]), t, e)
    c_noise = concordance(rng.normal(0, 1, n), t, e)
    hand = concordance(np.array([3.0, 2.0, 1.0, 0.0]), np.array([1.0, 2.0, 3.0, 4.0]), np.array([True, True, False, False]))
    ok = [abs(b[0] - 0.7) < 0.1, abs(b[1] + 0.4) < 0.1, abs(b[2]) < 0.1, c_true > 0.65, 0.45 < c_noise < 0.55, hand == 1.0,
          0.005 < np.sqrt(cov[0, 0]) < 0.05]
    print(f"selftest: coefficients {b[0]:+.3f}, {b[1]:+.3f}, {b[2]:+.3f} (planted +0.700, -0.400, 0) ; "
          f"concordance true score {c_true:.3f}, noise {c_noise:.3f}, hand case {hand:.3f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


# ---------- data ----------

def build(d: Path) -> pd.DataFrame:
    from exposure_work_income import load

    def rd(name):
        return pd.read_sas(d / name, format="xport").set_index("SEQN")

    df = load(d)
    extra = []
    for c in YEARS:
        x = rd(f"SMQ_{c}.xpt")[["SMQ020", "SMQ040"]]
        x = x.join(rd(f"BMX_{c}.xpt")[["BMXBMI"]], how="outer").join(rd(f"COTNAL_{c}.xpt" if c in "EFG" else f"COT_{c}.xpt")[["LBXCOT"]], how="outer")
        x = x.join(rd(f"DR1TOT_{c}.xpt")[["DR1DRSTZ", "DR1TKCAL", "DR1TFIBE", "DR1TSUGR", "DR1TSFAT", "DR1TALCO", "DR1TSODI", "DR1TVC"]], how="outer")
        x = x.join(rd(f"FSQ_{c}.xpt")[["FSDAD"]], how="outer").join(rd(f"HIQ_{c}.xpt")[["HIQ011"]], how="outer")
        rows = []
        for line in open(d / f"NHANES_{YEARS[c]}_{YEARS[c] + 1}_MORT_2019_PUBLIC.dat"):
            def num(s):
                s = s.strip()
                return float(s) if s not in ("", ".") else np.nan
            rows.append((int(line[0:6]), num(line[14:15]), num(line[15:16]), num(line[16:19]), num(line[45:48])))
        m = pd.DataFrame(rows, columns=["SEQN", "elig", "dead", "ucod", "months"]).set_index("SEQN")
        extra.append(x.join(m, how="outer"))
    df = df.join(pd.concat(extra))
    df = df[(df["RIDAGEYR"] >= 20) & (df["elig"] == 1) & df["dead"].isin([0, 1]) & (df["months"] >= 0)].copy()
    out = pd.DataFrame(index=df.index)
    out["agey"] = df["RIDAGEYR"]
    out["age"], out["age2"] = df["RIDAGEYR"], df["RIDAGEYR"] ** 2
    out["male"] = (df["RIAGENDR"] == 1).astype(float)
    for c in "EFGH":
        out["c" + c] = (df["cycle"] == c).astype(float)
    out["cycle"] = df["cycle"]
    out["pir"] = df["INDFMPIR"]
    ever = df["SMQ020"].where(df["SMQ020"].isin([1, 2]))
    out["former"] = np.where(ever.isna(), np.nan, ((ever == 1) & (df["SMQ040"] == 3)).astype(float))
    out["current"] = np.where(ever.isna(), np.nan, ((ever == 1) & df["SMQ040"].isin([1, 2])).astype(float))
    out["lcot"] = np.log(df["LBXCOT"].where(df["LBXCOT"] > 0))
    okd = (df["DR1DRSTZ"] == 1) & (df["DR1TKCAL"] >= 500)
    kcal = df["DR1TKCAL"].where(okd)
    out["lalc"] = np.log1p(df["DR1TALCO"].where(okd))
    out["bmi"], out["bmi2"] = df["BMXBMI"], df["BMXBMI"] ** 2
    out["fibre"] = 1000 * df["DR1TFIBE"] / kcal
    out["sugar"] = 4 * df["DR1TSUGR"] / kcal
    out["sfat"] = 9 * df["DR1TSFAT"] / kcal
    out["lvitc"] = np.log1p(1000 * df["DR1TVC"] / kcal)
    out["sodium"] = 1000 * df["DR1TSODI"] / kcal
    out["foodsec"] = df["FSDAD"].where(df["FSDAD"].isin([1, 2, 3, 4]))
    out["edu"] = df["DMDEDUC2"].where(df["DMDEDUC2"].isin([1, 2, 3, 4, 5]))
    out["insured"] = np.where(df["HIQ011"].isin([1, 2]), (df["HIQ011"] == 1).astype(float), np.nan)
    out["llead"] = np.log(df["lead"].where(df["lead"] > 0))
    out["t"] = df["months"] + 0.5
    out["dead"] = df["dead"] == 1
    out["cancer"] = (df["dead"] == 1) & (df["ucod"] == 2)
    return out


def split(event, rng, frac=0.4):
    lock = np.zeros(len(event), bool)
    for v in (True, False):
        idx = np.where(event == v)[0]
        lock[rng.choice(idx, int(round(frac * len(idx))), replace=False)] = True
    return lock


def folds(event, rng):
    f = np.zeros(len(event), int)
    for v in (True, False):
        idx = rng.permutation(np.where(event == v)[0])
        f[idx] = np.arange(len(idx)) % FOLDS
    return f


def raw_coef(df, cols, t, e, name="pir"):
    """Coefficient of one column per raw unit, fitted on the rows given, with its standard error."""
    allrows = np.ones(len(df), bool)
    v = df[name].to_numpy(float)
    sd = np.where(np.isnan(v), np.nanmedian(v), v).std()
    X = design(df, cols, allrows)
    b, cov = cox_fit(X, t, e)
    j = cols.index(name) + sum(1 for c in cols[:cols.index(name)] if df[c].isna().mean() > 0.005 and c not in ("age2", "bmi2"))
    return b[j] / sd, np.sqrt(cov[j, j]) / sd


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    df = build(Path(sys.argv[1]))
    t, e = df["t"].to_numpy(float), df["cancer"].to_numpy(bool)
    print("E4 — AUTORESEARCH-STYLE LOOP: INCOME, DIET AND DEATH FROM CANCER (NHANES 2005-2014, public-use linked mortality to 2019; unweighted)")
    print(f"  adults eligible for linkage: {len(df)} ; deaths {int(df['dead'].sum())} ; deaths from cancer {int(e.sum())} ; "
          f"median follow-up {np.median(t) / 12:.1f} years")

    print("\nCONTROLS")
    ok = True
    old, young = df["dead"][df["agey"] >= 70].mean(), df["dead"][df["agey"] < 50].mean()
    c = old >= 5 * young and 300 <= e.sum() <= 3000
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K1 layout: died within follow-up, aged 70 or more {100 * old:.1f} %, under 50 {100 * young:.1f} % "
          f"(needs five times) ; cancer deaths {int(e.sum())} (needs 300 to 3,000)")
    print("  K2 self-test: run separately with --selftest")
    rng = np.random.default_rng(SEED)
    lock = split(e, rng)
    dev = df[~lock].reset_index(drop=True)
    loc = df[lock].reset_index(drop=True)
    td, ed, tl, el = t[~lock], e[~lock], t[lock], e[lock]
    fold = folds(ed, rng)
    h0 = oof_metric(dev, BASE, td, ed, fold)
    c = h0 >= 0.70
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K3 reference concordance on the development sample: {h0:.4f} (needs >= 0.70)")
    print(f"  development sample {len(dev)} ({int(ed.sum())} cancer deaths) ; locked control {len(loc)} ({int(el.sum())} cancer deaths)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nTHE LOOP (development sample, out-of-fold concordance; kept if higher than the best so far)")
    h0, best, kept, cols = loop(dev, td, ed, fold, verbose=True)
    print(f"  kept: {kept} ; final metric {best:.4f} (reference {h0:.4f}, gain {best - h0:+.4f})")

    print(f"\nNULL LOOPS ({N_NULL} replays; the 13 candidate blocks moved to another person of the same sex, age band and cycle)")
    cand = [c for _, _, add in HYP for c in add]
    strata = (dev["male"].astype(int).astype(str) + (dev["agey"] // 10).astype(int).astype(str) + dev["cycle"]).to_numpy()
    nulls, nk = [], []
    for k in range(N_NULL):
        perm = np.arange(len(dev))
        for s in np.unique(strata):
            j = np.where(strata == s)[0]
            perm[j] = rng.permutation(j)
        nd = dev.copy()
        nd[cand] = dev[cand].to_numpy()[perm]
        n0, nb, nkept, _ = loop(nd, td, ed, fold)
        nulls.append(nb - n0)
        nk.append(len(nkept))
    nulls = np.array(nulls)
    print(f"  gain over the reference in the null loops: median {np.median(nulls):+.4f}, largest {nulls.max():+.4f} ; "
          f"hypotheses kept per null loop: median {int(np.median(nk))}, largest {max(nk)}")
    above = (best - h0) > nulls.max()
    print(f"  real gain {best - h0:+.4f} is {'above all' if above else 'NOT above all'} {N_NULL} null loops")

    print("\nLOCKED CONTROL (used once)")
    both = pd.concat([dev, loc], ignore_index=True)
    trn = np.r_[np.ones(len(dev), bool), np.zeros(len(loc), bool)]

    def locked_score(columns):
        X = design(both, columns, trn)
        b, _ = cox_fit(X[trn], td, ed)
        return X[~trn] @ b

    nodiet = [c for c in cols if c not in {x for n_, _, add in HYP if n_ in DIET for x in add}]
    s0, s1, s2 = locked_score(BASE), locked_score(cols), locked_score(nodiet)
    c0, c1, c2 = concordance(s0, tl, el), concordance(s1, tl, el), concordance(s2, tl, el)
    d10, d12 = [], []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(loc), len(loc))
        a0, a1, a2 = concordance(s0[i], tl[i], el[i]), concordance(s1[i], tl[i], el[i]), concordance(s2[i], tl[i], el[i])
        d10.append(a1 - a0)
        d12.append(a1 - a2)
    lo10, hi10 = np.percentile(d10, [2.5, 97.5])
    lo12, hi12 = np.percentile(d12, [2.5, 97.5])
    print(f"  concordance: reference {c0:.4f} ; final model {c1:.4f} ; difference {c1 - c0:+.4f} [{lo10:+.4f}, {hi10:+.4f}]")
    kept_diet = [k for k in kept if k in DIET]
    print(f"  kept diet hypotheses: {kept_diet} ; final model against the same without them: {c1 - c2:+.4f} [{lo12:+.4f}, {hi12:+.4f}]")

    b0, se0 = raw_coef(loc, BASE, tl, el)
    b1, se1 = raw_coef(loc, cols, tl, el)
    print(f"  income, hazard ratio of cancer death per unit of income-to-poverty ratio (fitted on the locked control):")
    print(f"    reference: {np.exp(b0):.3f} [{np.exp(b0 - 1.96 * se0):.3f}, {np.exp(b0 + 1.96 * se0):.3f}] ; "
          f"final model: {np.exp(b1):.3f} [{np.exp(b1 - 1.96 * se1):.3f}, {np.exp(b1 + 1.96 * se1):.3f}]")
    shrink = 1 - b1 / b0 if b0 != 0 else float("nan")
    print(f"    the income coefficient shrinks by {100 * shrink:.0f} %")

    print("\nPREDICTIONS")
    a1 = b0 < 0 and np.exp(b0 + 1.96 * se0) < 1
    a2 = bool(above) and lo10 > 0
    a3 = "H1" in kept
    a4 = bool(kept_diet) and lo12 > 0
    a5 = a1 and shrink >= 0.30
    print(f"A1 (income gradient: hazard ratio below 1, upper bound below 1): {'CONFIRMED' if a1 else 'REFUTED'}")
    print(f"A2 (gain above all null loops, and found again on the locked control): {'CONFIRMED' if a2 else 'REFUTED'}")
    print(f"A3 (tobacco kept): {'CONFIRMED' if a3 else 'REFUTED'}")
    print(f"A4 (a diet hypothesis kept and adding on the locked control): {'CONFIRMED' if a4 else 'REFUTED'}")
    print(f"A5 (income coefficient shrinks by at least 30 %): {'CONFIRMED' if a5 else 'REFUTED'}")

    print("\n  descriptive (tier X), locked control: each block added alone to the reference")
    for name, label, add in HYP:
        bb, _ = raw_coef(loc, BASE + add, tl, el)
        cc = concordance(locked_score(BASE + add), tl, el)
        print(f"    {name} {label}: income coefficient shrinks by {100 * (1 - bb / b0):+.0f} % ; concordance {cc:.4f} ({cc - c0:+.4f})")
    print("  descriptive (tier X), all adults: cancer deaths per 1,000 people by income class (not adjusted for age)")
    pir, age = df["pir"].to_numpy(), df["agey"].to_numpy()
    for name, m in (("below 1.3", pir < 1.3), ("1.3 to 3.5", (pir >= 1.3) & (pir < 3.5)), ("3.5 and above", pir >= 3.5)):
        row = " ; ".join(f"{lab} {1000 * e[m & a].mean():.1f}" for lab, a in (("all ages", age >= 20), ("50-69", (age >= 50) & (age < 70)), ("70 and over", age >= 70)))
        print(f"    income ratio {name}: {int(m.sum())} adults ; {row}")
    print("  descriptive (tier X), final model fitted on all adults: hazard ratio per standard deviation")
    allrows = np.ones(len(df), bool)
    full = df.reset_index(drop=True)
    names = []
    for c in cols:
        names.append(c)
        if full[c].isna().mean() > 0.005 and c not in ("age2", "bmi2"):
            names.append(c + " missing")
    X = design(full, cols, allrows)
    b, cov = cox_fit(X, t, e)
    if len(names) == len(b):
        for nme, bj, sj in zip(names, b, np.sqrt(np.diag(cov))):
            if nme.startswith("c") and len(nme) == 2 or nme in ("age", "age2"):
                continue
            print(f"    {nme}: {np.exp(bj):.3f} [{np.exp(bj - 1.96 * sj):.3f}, {np.exp(bj + 1.96 * sj):.3f}]")

    print("\n" + "=" * 78)
    if not a1:
        print("VERDICT: no income gradient in cancer death in this sample; the question falls")
    elif a4:
        print("VERDICT: lower income goes with more cancer death, and the diet measures add to its prediction")
    elif a3:
        print("VERDICT: lower income goes with more cancer death; tobacco is found, the diet measures are not")
    else:
        print("VERDICT: a gradient that none of these measures accounts for")
    return 0


if __name__ == "__main__":
    sys.exit(main())
