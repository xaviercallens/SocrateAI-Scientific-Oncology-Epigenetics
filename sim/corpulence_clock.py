#!/usr/bin/env python3
"""E8 — corpulence and the epigenetic clock; the clock without tobacco and death from cancer
(protocol/PREREG-E8-corpulence-clock-cancer.md)

    python3 sim/corpulence_clock.py --selftest
    python3 sim/corpulence_clock.py DIR > results/corpulence_clock_log.txt

DIR as for sim/clock_vs_blood.py, plus WHQ.xpt and WHQ_B.xpt (weight history). Unweighted.
A marker, not a cause; not a test; not advice about weight.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from autoresearch_income_diet import cox_fit  # noqa: E402
from epigenetic_clocks import build, resid  # noqa: E402

SEED, N_BOOT, LB = 2026, 1000, 0.45359237
OTHER = [("Horvath", "HorvathAge"), ("Hannum", "HannumAge"), ("PhenoAge", "PhenoAge"), ("DunedinPoAm", "DunedinPoAm")]
PARTS = [("leptin", "LeptinMort"), ("CRP", "CRPMort"), ("PAI-1", "PAI1Mort"), ("log HbA1c", "logA1CMort")]
CLASSES = [("under 18.5", 0, 18.5), ("18.5 to 25", 18.5, 25), ("25 to 30", 25, 30), ("30 to 35", 30, 35), ("35 and above", 35, 99)]


def prho(x, y, Z, rng, q=2.5):
    """Partial Spearman: residualise both on Z, then Spearman, with a bootstrap interval."""
    a, b = (resid(x, Z), resid(y, Z)) if Z is not None else (x, y)
    r = spearmanr(a, b)[0]
    out = [spearmanr(a[i], b[i])[0] for i in (rng.integers(0, len(a), len(a)) for _ in range(N_BOOT))]
    lo, hi = np.percentile(out, [q, 100 - q])
    return r, lo, hi


def hr_last(X, t, e):
    X = (X - X.mean(0)) / X.std(0)
    b, cov = cox_fit(X, t, e)
    s = np.sqrt(cov[-1, -1])
    return np.exp(b[-1]), np.exp(b[-1] - 1.96 * s), np.exp(b[-1] + 1.96 * s)


def selftest() -> int:
    rng = np.random.default_rng(17)
    n = 4000
    past = rng.normal(0, 1, n)
    now = 0.8 * past + rng.normal(0, 0.6, n)
    y_mem = 0.5 * now + 0.3 * past + rng.normal(0, 1, n)       # depends on the past beyond the present
    y_no = 0.5 * now + rng.normal(0, 1, n)                      # depends on the present only
    r1 = prho(past, y_mem, now[:, None], np.random.default_rng(1))
    r2 = prho(past, y_no, now[:, None], np.random.default_rng(1))
    ok = [r1[1] > 0, r2[1] < 0 < r2[2]]
    print(f"selftest: past value at fixed present value, when the past matters {r1[0]:+.3f} [{r1[1]:+.3f}, {r1[2]:+.3f}] ; "
          f"when it does not {r2[0]:+.3f} [{r2[1]:+.3f}, {r2[2]:+.3f}]")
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
    df = df.join(ep[[c for c in ["PACKYRSMort"] + [c for _, c in PARTS] if c not in df.columns]])
    df = df.join(rd("BMX.xpt", "BMX_B.xpt")[["BMXWAIST", "BMXHT", "BMXWT"]])
    df = df.join(rd("WHQ.xpt", "WHQ_B.xpt")[["WHD020", "WHD050", "WHD110", "WHD120", "WHD140"]])
    rng = np.random.default_rng(SEED)

    age = df["RIDAGEYR"].to_numpy(float)
    Z0 = np.column_stack([age, age ** 2, (df["RIAGENDR"] == 1).to_numpy(float), df["cycleB"].to_numpy(float)])
    ever = df["SMQ020"].where(df["SMQ020"].isin([1, 2]))
    former = ((ever == 1) & (df["SMQ040"] == 3)).to_numpy(float)
    current = ((ever == 1) & df["SMQ040"].isin([1, 2])).to_numpy(float)
    never = (ever == 2).to_numpy()
    lcot = np.log(df["LBXCOT"].where(df["LBXCOT"] > 0)).to_numpy(float)
    tob_ok = ever.notna().to_numpy() & ~np.isnan(lcot)
    pk = resid(df["PACKYRSMort"].to_numpy(float), Z0)
    ZT = np.column_stack([Z0, former, current, lcot, pk])
    grim = resid(df["GrimAge2Mort"].to_numpy(float), Z0)
    acc = {n: resid(df[c].to_numpy(float), Z0) for n, c in OTHER}
    bmi = df["BMXBMI"].to_numpy(float)
    waist = df["BMXWAIST"].to_numpy(float)
    h2 = (df["BMXHT"].to_numpy(float) / 100) ** 2

    def lbs(col):
        v = df[col].to_numpy(float)
        return np.where(v < 1000, v, np.nan) * LB

    w_now, w_1, w_10, w_25, w_max = (lbs(c) for c in ("WHD020", "WHD050", "WHD110", "WHD120", "WHD140"))
    bmi10, bmi25, bmimax = w_10 / h2, w_25 / h2, w_max / h2
    t = df["months"].to_numpy(float) + 0.5
    canc = ((df["dead"] == 1) & (df["ucod"] == 2)).to_numpy()
    nopast = (df["MCQ220"] == 2).to_numpy()

    print("E8 — CORPULENCE AND THE EPIGENETIC CLOCK; THE CLOCK WITHOUT TOBACCO AND DEATH FROM CANCER (NHANES 1999-2002; unweighted)")
    print(f"  adults with clocks {len(df)} ; with body-mass index {int((~np.isnan(bmi)).sum())}, waist {int((~np.isnan(waist)).sum())}, "
          f"weight ten years ago {int((~np.isnan(bmi10)).sum())}")

    print("\nCONTROLS")
    ok = True
    k = ~np.isnan(w_now) & df["BMXWT"].notna().to_numpy()
    r = spearmanr(w_now[k], df["BMXWT"].to_numpy(float)[k])[0]
    c = r >= 0.90
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K1 reported against measured weight: Spearman {r:.3f} on {int(k.sum())} adults (needs >= 0.90)")
    base = nopast & tob_ok
    c = canc[base].sum() >= 150
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K2 cancer deaths without a past cancer, with tobacco data: {int(canc[base].sum())} (needs >= 150)")
    nb = never & tob_ok & ~np.isnan(bmi)
    c = nb.sum() >= 800
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K3 never smokers with a body-mass index: {int(nb.sum())} (needs >= 800)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nPART F — CORPULENCE AND THE CLOCK (GrimAge2 acceleration)")
    k = tob_ok & ~np.isnan(waist)
    r, lo, hi = prho(waist[k], grim[k], ZT[k], rng)
    f1 = r > 0 and lo > 0
    print(f"  waist at fixed tobacco ({int(k.sum())} adults): {r:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"F1: {'CONFIRMED' if f1 else 'REFUTED'}")
    r, lo, hi = prho(bmi[nb], grim[nb], np.column_stack([Z0, lcot])[nb], rng)
    f2 = r > 0 and lo > 0
    print(f"  body-mass index in never smokers ({int(nb.sum())} adults): {r:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"F2: {'CONFIRMED' if f2 else 'REFUTED'}")
    med = []
    print("  never smokers, median acceleration (years) by body-mass class:")
    for lab, a, b in CLASSES:
        m = nb & (bmi >= a) & (bmi < b)
        med.append(np.median(grim[m]) if m.sum() else np.nan)
        print(f"    {lab.ljust(13)} {int(m.sum()):>4} people : {med[-1]:+.2f}")
    f3 = bool(med[1] < med[2] < med[3] < med[4])
    print(f"F3 (rises at each step from 18.5-25 to 35 and above): {'CONFIRMED' if f3 else 'REFUTED'}")
    k = tob_ok & ~np.isnan(bmi) & ~np.isnan(bmi10)
    r, lo, hi = prho(bmi10[k], grim[k], np.column_stack([ZT, bmi])[k], rng)
    f4 = r > 0 and lo > 0
    print(f"  body-mass index ten years earlier, at fixed tobacco and fixed current body-mass index ({int(k.sum())} adults): {r:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"F4 (memory of past weight): {'CONFIRMED' if f4 else 'REFUTED'}")
    n5 = 0
    k = tob_ok & ~np.isnan(bmi)
    for name, col in PARTS:
        v = resid(df[col].to_numpy(float), Z0)
        r, lo, hi = prho(bmi[k], v[k], ZT[k], rng, q=0.625)
        n5 += int(r > 0 and lo > 0)
        print(f"  methylation estimate of {name} and body-mass index at fixed tobacco: {r:+.3f} [{lo:+.3f}, {hi:+.3f}] (98.75 %)")
    f5 = n5 >= 3
    print(f"F5 (at least three of four): {'CONFIRMED' if f5 else 'REFUTED'} ({n5} of 4)")
    n6 = 0
    for name, _ in OTHER:
        r, lo, hi = prho(bmi[k], acc[name][k], ZT[k], rng)
        n6 += int(r > 0 and lo > 0)
        print(f"  {name} acceleration and body-mass index at fixed tobacco: {r:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    f6 = n6 >= 2
    print(f"F6 (at least two of four other clocks): {'CONFIRMED' if f6 else 'REFUTED'} ({n6} of 4)")

    print("\nPART G — WITHOUT TOBACCO, AND DEATH FROM CANCER (hazard ratio per standard deviation; people with a past cancer left out)")

    def cancer(v, Z, mask, label):
        kk = base & mask & ~np.isnan(v) & ~np.isnan(Z).any(1)
        h, lo, hi = hr_last(np.column_stack([Z, v])[kk], t[kk], canc[kk])
        print(f"  {label} ({int(kk.sum())} adults, {int(canc[kk].sum())} cancer deaths): {h:.3f} [{lo:.3f}, {hi:.3f}]")
        return h > 1 and lo > 1

    allp = np.ones(len(df), bool)
    g1 = cancer(bmi, ZT, allp, "body-mass index at fixed tobacco")
    print(f"G1: {'CONFIRMED' if g1 else 'REFUTED'}")
    g2 = cancer(grim, ZT, bmi >= 30, "GrimAge2 acceleration at fixed tobacco, body-mass index 30 or more")
    cancer(grim, ZT, bmi < 30, "  descriptive: the same, body-mass index below 30")
    print(f"G2: {'CONFIRMED' if g2 else 'REFUTED'}")
    ZC = np.column_stack([ZT, bmi, waist])
    g3 = cancer(acc["Horvath"], ZC, allp, "Horvath acceleration at fixed tobacco, body-mass index and waist")
    print(f"G3 (a clock not built on tobacco): {'CONFIRMED' if g3 else 'REFUTED'}")
    g4 = cancer(acc["Horvath"], ZC, t >= 60, "the same, deaths five years or more after the blood sample")
    print(f"G4: {'CONFIRMED' if g4 else 'REFUTED'}")
    g5 = cancer(acc["Horvath"], np.column_stack([Z0, lcot, pk, bmi, waist]), never, "the same, never smokers alone")
    print(f"G5: {'CONFIRMED' if g5 else 'REFUTED'}")

    print("\n  descriptive (tier X): the other clocks at fixed tobacco, body-mass index and waist")
    for name in ("Hannum", "PhenoAge", "DunedinPoAm"):
        cancer(acc[name], ZC, allp, f"  {name}")
    print("  descriptive (tier X): median GrimAge2 acceleration in never smokers, by class of past body-mass index")
    for title, v in (("at 25 years", bmi25), ("greatest ever", bmimax)):
        cells = []
        for lab, a, b in CLASSES[1:]:
            m = nb & (v >= a) & (v < b)
            cells.append(f"{lab}: {np.median(grim[m]):+.2f} ({int(m.sum())})" if m.sum() >= 20 else f"{lab}: too few ({int(m.sum())})")
        print(f"    {title}: " + " ; ".join(cells))
    lost = (w_1 > 0) & (w_now <= 0.95 * w_1)
    kept = (w_1 > 0) & (w_now > 0.95 * w_1)
    for lab, m in (("lost 5 % of weight or more in the last year", lost), ("did not", kept)):
        m = base & m
        print(f"  descriptive (tier X): {lab}: {int(m.sum())} adults, {100 * canc[m].mean():.1f} % died of cancer, "
              f"median GrimAge2 acceleration {np.median(grim[m]):+.2f}")

    print("\n" + "=" * 78)
    out = []
    if f2 and f3:
        out.append("corpulence goes with a faster clock, without tobacco and with dose")
    if f4:
        out.append("the clock keeps a trace of past weight beyond present weight")
    if g3 and g4:
        out.append("a clock not built on tobacco goes with later cancer death beyond measured tobacco and corpulence; a marker, not a cause")
    if not (g1 or g2 or g3):
        out.append("no path from corpulence or from a tobacco-free clock to cancer death is seen here")
    print("VERDICT: " + (" ; ".join(out) if out else "none of the registered verdict rows applies; see the lines above"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
