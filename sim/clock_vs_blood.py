#!/usr/bin/env python3
"""E7 — the epigenetic clock as an indicator of future cancer death: tobacco, and ordinary blood tests
(protocol/PREREG-E7-clock-vs-blood-tests.md)

    python3 sim/clock_vs_blood.py --selftest
    python3 sim/clock_vs_blood.py DIR > results/clock_vs_blood_log.txt

DIR as for sim/grimage_components.py, plus LAB25, L25_B (blood count), LAB18, L40_B (biochemistry). Unweighted.
NOT A SCREENING TEST: a concordance in a cohort says nothing of what happens to a person who is tested.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from autoresearch_income_diet import FOLDS, concordance, cox_fit, design, folds  # noqa: E402
from epigenetic_clocks import auc, build, resid  # noqa: E402

SEED, N_BOOT, REPEATS = 2026, 1000, 10
PANEL = [("white cells", "wbc"), ("lymphocyte %", "lymph"), ("haemoglobin", "hb"), ("mean cell volume", "mcv"),
         ("red cell distribution width", "rdw"), ("platelets", "plt"), ("albumin", "alb"), ("creatinine", "creat"),
         ("glucose", "gluc"), ("CRP (log)", "lcrp"), ("HbA1c", "a1c")]
OTHER = [("Horvath", "HorvathAge"), ("Hannum", "HannumAge"), ("PhenoAge", "PhenoAge"), ("DunedinPoAm", "DunedinPoAm")]
M0 = ["age", "age2", "male", "cycleB"]
M1 = M0 + ["former", "current", "lcot"]
P = [k for _, k in PANEL]
MODELS = {"M0 age, sex": M0, "M1 + declared tobacco, cotinine": M1, "M2 + routine panel": M1 + P, "M3 M1 + GrimAge2": M1 + ["grim"],
          "M4 M2 + GrimAge2": M1 + P + ["grim"], "M5 M1 + pack-years estimate": M1 + ["packyrs"]}


def oof(df, cols, t, e, fold):
    s = np.zeros(len(df))
    for f in range(FOLDS):
        tr = fold != f
        X = design(df, cols, tr)
        b, _ = cox_fit(X[tr], t[tr], e[tr])
        s[~tr] = X[~tr] @ b
    return s


def boot_rho(x, y, rng, n=N_BOOT):
    out = [spearmanr(x[i], y[i])[0] for i in (rng.integers(0, len(x), len(x)) for _ in range(n))]
    return np.percentile(out, [2.5, 97.5])


def boot_auc(a, b, rng, n=N_BOOT):
    out = [auc(a[rng.integers(0, len(a), len(a))], b[rng.integers(0, len(b), len(b))]) for _ in range(n)]
    return np.percentile(out, [2.5, 97.5])


def hr_last(X, t, e):
    X = (X - X.mean(0)) / X.std(0)
    b, cov = cox_fit(X, t, e)
    s = np.sqrt(cov[-1, -1])
    return np.exp(b[-1]), np.exp(b[-1] - 1.96 * s), np.exp(b[-1] + 1.96 * s)


def selftest() -> int:
    rng = np.random.default_rng(13)
    n = 3000
    df = pd.DataFrame({"a": rng.normal(0, 1, n), "b": rng.normal(0, 1, n), "noise": rng.normal(0, 1, n)})
    T = rng.exponential(1 / np.exp(0.6 * df["a"] + 0.6 * df["b"]))
    C = rng.exponential(1.0, n)
    T = np.asarray(T)
    t, e = np.round(np.minimum(T, C) * 20) + 1, T <= C
    fold = folds(e, np.random.default_rng(1))
    ca = concordance(oof(df, ["a"], t, e, fold), t, e)
    cab = concordance(oof(df, ["a", "b"], t, e, fold), t, e)
    can = concordance(oof(df, ["a", "noise"], t, e, fold), t, e)
    ok = [cab - ca > 0.03, can - ca < 0.005]
    print(f"selftest: out-of-fold concordance, one true variable {ca:.3f}; adding a second true variable {cab - ca:+.3f} (needs > +0.03); "
          f"adding noise {can - ca:+.3f} (needs < +0.005)")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    d = Path(sys.argv[1])
    df = build(d)

    def rd(*names):
        return pd.concat([pd.read_sas(d / n, format="xport").set_index("SEQN") for n in names])

    ep = pd.read_sas(d / "dnmepi.sas7bdat").set_index("SEQN")
    df = df.join(ep[["PACKYRSMort"]].rename(columns={"PACKYRSMort": "pk_raw"}))
    cbc = rd("LAB25.xpt", "L25_B.xpt")
    bio = rd("LAB18.xpt", "L40_B.xpt")
    bio["creat"] = bio["LBXSCR"].fillna(bio["LBDSCR"]) if "LBDSCR" in bio.columns else bio["LBXSCR"]
    df = df.join(cbc[["LBXWBCSI", "LBXLYPCT", "LBXHGB", "LBXMCVSI", "LBXRDW", "LBXPLTSI"]].rename(
        columns={"LBXWBCSI": "wbc", "LBXLYPCT": "lymph", "LBXHGB": "hb", "LBXMCVSI": "mcv", "LBXRDW": "rdw", "LBXPLTSI": "plt"}))
    df = df.join(bio[["LBXSAL", "creat", "LBXSGL"]].rename(columns={"LBXSAL": "alb", "LBXSGL": "gluc"}))
    df = df.join(rd("LAB11.xpt", "L11_B.xpt")[["LBXCRP"]]).join(rd("LAB10.xpt", "L10_B.xpt")[["LBXGH"]].rename(columns={"LBXGH": "a1c"}))
    df["lcrp"] = np.log(df["LBXCRP"].where(df["LBXCRP"] > 0))
    smq = rd("SMQ.xpt", "SMQ_B.xpt")[["SMQ050Q", "SMQ050U"]]
    df = df.join(smq)
    rng = np.random.default_rng(SEED)

    df["age"], df["age2"] = df["RIDAGEYR"], df["RIDAGEYR"] ** 2
    df["male"] = (df["RIAGENDR"] == 1).astype(float)
    Z0 = df[M0].to_numpy(float)
    ever = df["SMQ020"].where(df["SMQ020"].isin([1, 2]))
    df["former"] = ((ever == 1) & (df["SMQ040"] == 3)).astype(float)
    df["current"] = ((ever == 1) & df["SMQ040"].isin([1, 2])).astype(float)
    df["lcot"] = np.log(df["LBXCOT"].where(df["LBXCOT"] > 0))
    never = (ever == 2).to_numpy()
    former, current = df["former"].to_numpy() == 1, df["current"].to_numpy() == 1
    tob_ok = ever.notna().to_numpy() & df["lcot"].notna().to_numpy()
    acc = {"GrimAge2": resid(df["GrimAge2Mort"].to_numpy(float), Z0), "pack-years estimate": resid(df["pk_raw"].to_numpy(float), Z0)}
    for name, col in OTHER:
        acc[name] = resid(df[col].to_numpy(float), Z0)
    df["grim"], df["packyrs"] = acc["GrimAge2"], acc["pack-years estimate"]
    unit = df["SMQ050U"].map({1: 1 / 365.25, 2: 7 / 365.25, 3: 1 / 12, 4: 1.0})
    q = df["SMQ050Q"].where(df["SMQ050Q"] < 7000)
    yq = (q * unit).to_numpy(float)
    yq = np.where(df["SMQ050Q"].to_numpy(float) == 66666, 50.0, yq)          # coded "50 years or more"
    t = df["months"].to_numpy(float) + 0.5
    canc = ((df["dead"] == 1) & (df["ucod"] == 2)).to_numpy()
    nopast = (df["MCQ220"] == 2).to_numpy()
    lcot = df["lcot"].to_numpy(float)

    print("E7 — THE EPIGENETIC CLOCK AS AN INDICATOR OF FUTURE CANCER DEATH: TOBACCO, AND ORDINARY BLOOD TESTS "
          "(NHANES 1999-2002; unweighted). NOT A SCREENING TEST.")
    base = nopast & tob_ok
    sub = df[base].reset_index(drop=True)
    tb, eb = t[base], canc[base]
    print(f"  adults with clocks {len(df)} ; never smokers {int(never.sum())}, former {int(former.sum())}, current {int(current.sum())} ; "
          f"former smokers with years since quitting {int((former & ~np.isnan(yq)).sum())}")
    print(f"  for cancer death: {len(sub)} adults without a past cancer and with tobacco data, {int(eb.sum())} cancer deaths")

    print("\nCONTROLS")
    ok = True
    c = eb.sum() >= 150
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K1 cancer deaths: {int(eb.sum())} (needs >= 150)")
    sub["noise"] = np.random.default_rng(SEED + 7).normal(0, 1, len(sub))
    S = {name: [] for name in MODELS}
    S["noise"] = []
    for r in range(REPEATS):
        fold = folds(eb, np.random.default_rng(SEED + 100 + r))
        for name, cols in MODELS.items():
            S[name].append(oof(sub, cols, tb, eb, fold))
        S["noise"].append(oof(sub, M1 + ["noise"], tb, eb, fold))
    C = {name: float(np.mean([concordance(s, tb, eb) for s in v])) for name, v in S.items()}
    names = list(MODELS)
    c = C[names[0]] >= 0.60
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K2 concordance of M0: {C[names[0]]:.4f} (needs >= 0.60)")
    dn = C["noise"] - C[names[1]]
    c = dn < 0.005
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K3 adding pure noise to M1: {dn:+.4f} (needs < +0.005)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nPART A — TOBACCO AND THE CLOCK (GrimAge2 acceleration, in years)")
    a = acc["GrimAge2"]
    print(f"  median acceleration: never {np.median(a[never]):+.2f} ; former {np.median(a[former]):+.2f} ; current {np.median(a[current]):+.2f}")
    k = current & ~np.isnan(lcot)
    rho = spearmanr(lcot[k], a[k])[0]
    lo, hi = boot_rho(lcot[k], a[k], rng)
    a1 = rho > 0 and lo > 0
    print(f"  current smokers ({int(k.sum())}): cotinine and acceleration, Spearman {rho:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"A1 (dose): {'CONFIRMED' if a1 else 'REFUTED'}")
    k = former & ~np.isnan(yq)
    rho = spearmanr(yq[k], a[k])[0]
    lo, hi = boot_rho(yq[k], a[k], rng)
    a2 = rho < 0 and hi < 0
    print(f"  former smokers ({int(k.sum())}): years since quitting and acceleration, Spearman {rho:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"A2 (the clock slows after quitting): {'CONFIRMED' if a2 else 'REFUTED'}")
    k20 = former & (yq >= 20)
    x = auc(a[k20], a[never])
    lo, hi = boot_auc(a[k20], a[never], rng)
    a3 = x > 0.5 and lo > 0.5
    print(f"  quit 20 years ago or more ({int(k20.sum())}) against never smokers ({int(never.sum())}): AUC {x:.3f} [{lo:.3f}, {hi:.3f}] ; "
          f"medians {np.median(a[k20]):+.2f} against {np.median(a[never]):+.2f}")
    print(f"A3 (memory of tobacco 20 years on): {'CONFIRMED' if a3 else 'REFUTED'}")
    n4 = 0
    for name, _ in OTHER:
        v = acc[name]
        x = auc(v[current], v[never])
        lo, hi = boot_auc(v[current], v[never], rng)
        n4 += int(x > 0.5 and lo > 0.5)
        print(f"  {name}: current against never smokers, AUC {x:.3f} [{lo:.3f}, {hi:.3f}]")
    a4 = n4 >= 2
    print(f"A4 (at least two of the four other clocks are higher in smokers): {'CONFIRMED' if a4 else 'REFUTED'} ({n4} of 4)")
    print("  descriptive (tier X): median acceleration by years since quitting")
    for lab, m in (("under 5", yq < 5), ("5 to 9", (yq >= 5) & (yq < 10)), ("10 to 19", (yq >= 10) & (yq < 20)),
                   ("20 to 29", (yq >= 20) & (yq < 30)), ("30 or more", yq >= 30)):
        m = former & m
        print(f"    {lab.ljust(10)} {int(m.sum()):>4} people : GrimAge2 {np.median(a[m]):+.2f} ; pack-years estimate {np.median(acc['pack-years estimate'][m]):+.2f} ; "
              f"Hannum {np.median(acc['Hannum'][m]):+.2f} ; DunedinPoAm {np.median(acc['DunedinPoAm'][m]):+.4f}")
    print(f"    {'never'.ljust(10)} {int(never.sum()):>4} people : GrimAge2 {np.median(a[never]):+.2f} ; pack-years estimate "
          f"{np.median(acc['pack-years estimate'][never]):+.2f} ; Hannum {np.median(acc['Hannum'][never]):+.2f} ; DunedinPoAm {np.median(acc['DunedinPoAm'][never]):+.4f}")

    print("\nPART B — PREDICTING DEATH FROM CANCER (out-of-fold concordance, 5 folds x 10 repeats)")
    for name in names:
        print(f"    {name.ljust(34)} {C[name]:.4f}")

    def diff(x, y):
        dm = C[x] - C[y]
        sx, sy = S[x][0], S[y][0]
        out = []
        for _ in range(N_BOOT):
            i = rng.integers(0, len(sub), len(sub))
            out.append(concordance(sx[i], tb[i], eb[i]) - concordance(sy[i], tb[i], eb[i]))
        lo, hi = np.percentile(out, [2.5, 97.5])
        return dm, lo, hi

    res = {}
    for key, x, y, text in (("B1", names[3], names[1], "the clock adds to declared tobacco"), ("B2", names[2], names[1], "the routine panel adds to declared tobacco"),
                            ("B3", names[4], names[2], "the clock adds to the routine panel"), ("B4", names[3], names[5], "the whole clock against its tobacco component")):
        res[key] = diff(x, y)
        print(f"  {key} {text}: {res[key][0]:+.4f} [{res[key][1]:+.4f}, {res[key][2]:+.4f}]")
    b1, b2, b3 = (res[k][0] > 0 and res[k][1] > 0 for k in ("B1", "B2", "B3"))
    b4 = res["B4"][1] <= 0 <= res["B4"][2] or res["B4"][0] <= 0
    print(f"B1 (clock beats declared tobacco): {'CONFIRMED' if b1 else 'REFUTED'}")
    print(f"B2 (routine panel beats declared tobacco): {'CONFIRMED' if b2 else 'REFUTED'}")
    print(f"B3 (clock adds beyond the routine panel): {'CONFIRMED' if b3 else 'REFUTED'}")
    print(f"B4 (the whole clock does no better than its tobacco component): {'CONFIRMED' if b4 else 'REFUTED'}")
    k5 = base & (t >= 60)
    X = np.column_stack([df[M1].to_numpy(float), a])[k5]
    h, lo, hi = hr_last(X, t[k5], canc[k5])
    b5 = h > 1 and lo > 1
    print(f"  cancer deaths five years or more after the blood sample ({int(k5.sum())} adults, {int(canc[k5].sum())} cancer deaths), "
          f"GrimAge2 with M1 covariates: hazard ratio {h:.3f} [{lo:.3f}, {hi:.3f}]")
    print(f"B5 (still predicts five years ahead): {'CONFIRMED' if b5 else 'REFUTED'}")

    print("\n  descriptive (tier X): share of the cancer deaths found in the tenth of people with the highest score (chance: 10 %)")
    for name in (names[0], names[1], names[2], names[4]):
        s = S[name][0]
        top = s >= np.quantile(s, 0.9)
        print(f"    {name.ljust(34)} {100 * eb[top].sum() / eb.sum():.1f} % of cancer deaths ; {100 * eb[top].mean():.1f} % of that tenth died of cancer "
              f"(all: {100 * eb.mean():.1f} %)")
    print("  descriptive (tier X): each routine test alone, hazard ratio per standard deviation with M1 covariates")
    Xb = df[M1].to_numpy(float)
    for label, key in PANEL:
        v = df[key].to_numpy(float)
        k = base & ~np.isnan(v)
        h, lo, hi = hr_last(np.column_stack([Xb, v])[k], t[k], canc[k])
        print(f"    {label.ljust(30)} {h:.3f} [{lo:.3f}, {hi:.3f}]")

    print("\n" + "=" * 78)
    if b3:
        print("VERDICT: the clock adds to ordinary blood tests for predicting cancer death in this cohort")
    elif b1:
        print("VERDICT: the clock adds to a questionnaire, but not beyond an ordinary blood sample")
    else:
        print("VERDICT: the clock does not improve the prediction of cancer death here")
    return 0


if __name__ == "__main__":
    sys.exit(main())
