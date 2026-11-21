#!/usr/bin/env python3
"""E5 — income, epigenetic ageing and death from cancer
(protocol/PREREG-E5-epigenetic-clocks-income-cancer.md)

    python3 sim/epigenetic_clocks.py --selftest
    python3 sim/epigenetic_clocks.py DIR > results/epigenetic_clocks_log.txt

DIR holds dnmepi.sas7bdat (NHANES 1999-2002 epigenetic biomarkers), the 1999-2002 survey files
and the public-use Linked Mortality Files. Unweighted.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from autoresearch_income_diet import cox_fit  # noqa: E402

SEED, N_BOOT = 2026, 1000
CLOCKS = [("GrimAge2", "GrimAge2Mort"), ("Horvath", "HorvathAge"), ("Hannum", "HannumAge"), ("PhenoAge", "PhenoAge"),
          ("DunedinPoAm (pace)", "DunedinPoAm"), ("methylation estimate of pack-years", "PACKYRSMort")]


def resid(y, Z):
    Z = np.column_stack([np.ones(len(y)), Z])
    return y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]


def auc(hi, lo):
    r = rankdata(np.concatenate([hi, lo]))
    return (r[:len(hi)].sum() - len(hi) * (len(hi) + 1) / 2) / (len(hi) * len(lo))


def boot_rho(x, y, rng, n=N_BOOT):
    out = []
    for _ in range(n):
        i = rng.integers(0, len(x), len(x))
        out.append(spearmanr(x[i], y[i])[0])
    return np.percentile(out, [2.5, 97.5])


def hr(X, t, e, j):
    """Hazard ratio and 95 % interval for column j of X (columns standardised here)."""
    X = (X - X.mean(0)) / X.std(0)
    b, cov = cox_fit(X, t, e)
    s = np.sqrt(cov[j, j])
    return np.exp(b[j]), np.exp(b[j] - 1.96 * s), np.exp(b[j] + 1.96 * s), b[j]


def selftest() -> int:
    rng = np.random.default_rng(7)
    n = 5000
    z = rng.normal(0, 1, n)
    x, y = z + rng.normal(0, 1, n), z + rng.normal(0, 1, n)        # related only through z
    raw = spearmanr(x, y)[0]
    part = spearmanr(resid(x, z), resid(y, z))[0]
    r = resid(3 + 2 * z + rng.normal(0, 0.1, n), z)
    ok = [raw > 0.3, abs(part) < 0.05, abs(np.corrcoef(r, z)[0, 1]) < 1e-8, abs(auc(np.array([2.0, 3]), np.array([1.0, 2.5])) - 0.75) < 1e-9]
    print(f"selftest: correlation through a common cause {raw:+.3f}, after residualising on it {part:+.3f} (expected 0); "
          f"residual uncorrelated with the regressor: {'yes' if ok[2] else 'NO'}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def build(d: Path) -> pd.DataFrame:
    def rd(name):
        return pd.read_sas(d / name, format="xport").set_index("SEQN")

    parts = []
    for suf, lab, cot, yrs, dst in (("", "A", "LAB06", "1999_2000", "DRDDRSTS"), ("_B", "B", "L06_B", "2001_2002", "DRDDRSTZ")):
        x = rd(f"DEMO{suf}.xpt")[["RIDAGEYR", "RIAGENDR", "INDFMPIR"]]
        x = x.join(rd(f"SMQ{suf}.xpt")[["SMQ020", "SMQ040"]]).join(rd(f"BMX{suf}.xpt")[["BMXBMI"]]).join(rd(f"{cot}.xpt")[["LBXCOT"]])
        x = x.join(rd(f"DRXTOT{suf}.xpt")[[dst, "DRXTKCAL", "DRXTFIBE"]].rename(columns={dst: "drst"})).join(rd(f"MCQ{suf}.xpt")[["MCQ220"]])
        rows = []
        for line in open(d / f"NHANES_{yrs}_MORT_2019_PUBLIC.dat"):
            def num(s):
                s = s.strip()
                return float(s) if s not in ("", ".") else np.nan
            rows.append((int(line[0:6]), num(line[14:15]), num(line[15:16]), num(line[16:19]), num(line[45:48])))
        x = x.join(pd.DataFrame(rows, columns=["SEQN", "elig", "dead", "ucod", "months"]).set_index("SEQN"))
        x["cycleB"] = float(lab == "B")
        parts.append(x)
    df = pd.concat(parts)
    ep = pd.read_sas(d / "dnmepi.sas7bdat").set_index("SEQN")
    df = df.join(ep[[c for _, c in CLOCKS]], how="inner")
    return df[df["GrimAge2Mort"].notna()].copy()


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    df = build(Path(sys.argv[1]))
    rng = np.random.default_rng(SEED)
    age = df["RIDAGEYR"].to_numpy(float)
    male = (df["RIAGENDR"] == 1).to_numpy(float)
    cyc = df["cycleB"].to_numpy(float)
    Z0 = np.column_stack([age, age ** 2, male, cyc])
    pir = df["INDFMPIR"].to_numpy(float)
    ever = df["SMQ020"].where(df["SMQ020"].isin([1, 2]))
    former = ((ever == 1) & (df["SMQ040"] == 3)).to_numpy(float)
    current = ((ever == 1) & df["SMQ040"].isin([1, 2])).to_numpy(float)
    never = (ever == 2).to_numpy()
    lcot = np.log(df["LBXCOT"].where(df["LBXCOT"] > 0)).to_numpy(float)
    tob_ok = ever.notna().to_numpy() & ~np.isnan(lcot)
    ZT = np.column_stack([Z0, former, current, lcot])
    linked = ((df["elig"] == 1) & df["dead"].isin([0, 1]) & (df["months"] >= 0)).to_numpy()
    t = df["months"].to_numpy(float) + 0.5
    dead = (df["dead"] == 1).to_numpy()
    canc = dead & (df["ucod"] == 2).to_numpy()
    acc = {name: resid(df[col].to_numpy(float), Z0) for name, col in CLOCKS}
    a = acc["GrimAge2"]

    print("E5 — INCOME, EPIGENETIC AGEING AND DEATH FROM CANCER (NHANES 1999-2002 epigenetic biomarkers, adults aged 50 or more; "
          "public-use linked mortality to 2019; unweighted)")
    print(f"  adults with clocks: {len(df)} ; with a mortality record: {int(linked.sum())} ; deaths {int((dead & linked).sum())} ; "
          f"deaths from cancer {int((canc & linked).sum())} ; median follow-up {np.median(t[linked]) / 12:.1f} years")
    print(f"  with income: {int((~np.isnan(pir)).sum())} ; with tobacco status and cotinine: {int(tob_ok.sum())} ; "
          f"current smokers {int(current[tob_ok].sum())}, former {int(former[tob_ok].sum())}")

    print("\nCONTROLS")
    ok = True
    r = np.corrcoef(df["HorvathAge"].to_numpy(float), age)[0, 1]
    c = r >= 0.70
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K1 Horvath clock against age: Pearson {r:.3f} (needs >= 0.70)")
    c = linked.sum() >= 2000
    ok &= c
    enough = (canc & linked).sum() >= 100
    print(f"[{'PASS' if c else 'FAIL'}] K2 adults with a clock and a mortality record: {int(linked.sum())} (needs >= 2,000) ; "
          f"cancer deaths {int((canc & linked).sum())} ({'enough' if enough else 'fewer than 100: M3 to M6 UNINFORMATIVE'})")
    x = auc(a[(current == 1) & tob_ok], a[never & tob_ok])
    c = x >= 0.60
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K3 GrimAge2 acceleration, current against never smokers: AUC {x:.3f} (needs >= 0.60)")
    h, lo, hi, _ = hr(np.column_stack([Z0, a])[linked], t[linked], dead[linked], 4)
    c = h > 1 and lo > 1
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K4 death from any cause, hazard ratio per standard deviation of acceleration: {h:.3f} [{lo:.3f}, {hi:.3f}]")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    def income_rho(v, tobacco):
        k = ~np.isnan(pir) & (tob_ok if tobacco else True)
        Z = ZT[k] if tobacco else Z0[k]
        x, y = resid(v[k], Z), resid(pir[k], Z)
        rho = spearmanr(x, y)[0]
        lo, hi = boot_rho(x, y, rng)
        return rho, lo, hi, int(k.sum())

    def cancer_hr(v, tobacco, mask=None):
        k = linked & (tob_ok if tobacco else True)
        if mask is not None:
            k = k & mask
        X = np.column_stack([ZT if tobacco else Z0, v])[k]
        return hr(X, t[k], canc[k], X.shape[1] - 1)[:3] + (int(k.sum()), int(canc[k].sum()))

    print("\nPREDICTIONS (GrimAge2 acceleration)")
    rho, lo, hi, n = income_rho(a, False)
    m1 = rho < 0 and hi < 0
    print(f"  income and acceleration ({n} adults): Spearman {rho:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"M1 (negative, upper bound < 0): {'CONFIRMED' if m1 else 'REFUTED'}")
    rho, lo, hi, n = income_rho(a, True)
    m2 = rho < 0 and hi < 0
    print(f"  the same at fixed tobacco status and cotinine ({n} adults): {rho:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"M2 (beyond tobacco): {'CONFIRMED' if m2 else 'REFUTED'}")
    h, lo, hi, n, ne = cancer_hr(a, False)
    m3 = enough and h > 1 and lo > 1
    print(f"  cancer death per standard deviation of acceleration ({n} adults, {ne} cancer deaths): hazard ratio {h:.3f} [{lo:.3f}, {hi:.3f}]")
    print(f"M3 (above 1, lower bound > 1): {'CONFIRMED' if m3 else ('REFUTED' if enough else 'UNINFORMATIVE')}")
    h, lo, hi, n, ne = cancer_hr(a, True)
    m4 = enough and h > 1 and lo > 1
    print(f"  the same with tobacco status and cotinine in the model ({n} adults, {ne} cancer deaths): {h:.3f} [{lo:.3f}, {hi:.3f}]")
    print(f"M4 (beyond tobacco): {'CONFIRMED' if m4 else ('REFUTED' if enough else 'UNINFORMATIVE')}")

    k = linked & ~np.isnan(pir)
    h0, lo0, hi0, b0 = hr(np.column_stack([Z0, pir])[k], t[k], canc[k], 4)
    h1, lo1, hi1, b1 = hr(np.column_stack([Z0, pir, a])[k], t[k], canc[k], 4)
    sdp = pir[k].std()
    print(f"  income and cancer death ({int(k.sum())} adults, {int(canc[k].sum())} cancer deaths), hazard ratio per unit of income ratio: "
          f"{np.exp(b0 / sdp):.3f} [{np.exp(np.log(lo0) / sdp):.3f}, {np.exp(np.log(hi0) / sdp):.3f}] ; "
          f"with acceleration in the model: {np.exp(b1 / sdp):.3f} [{np.exp(np.log(lo1) / sdp):.3f}, {np.exp(np.log(hi1) / sdp):.3f}]")
    if h0 < 1 and hi0 < 1:
        m5 = (1 - b1 / b0) >= 0.20
        print(f"    the income coefficient shrinks by {100 * (1 - b1 / b0):.0f} %")
        print(f"M5 (shrinks by at least 20 %): {'CONFIRMED' if m5 else 'REFUTED'}")
    else:
        print("M5: UNINFORMATIVE (no income gradient with an upper bound below 1 in this sample)")
    res6 = []
    for name, m in (("low income (ratio below 2)", pir < 2), ("high income (2 and above)", pir >= 2)):
        h, lo, hi, n, ne = cancer_hr(a, False, m)
        res6.append(h > 1 and lo > 1)
        print(f"  {name}: {n} adults, {ne} cancer deaths ; hazard ratio per standard deviation {h:.3f} [{lo:.3f}, {hi:.3f}]")
    print(f"M6 (holds on both sides): {'CONFIRMED' if all(res6) and enough else 'REFUTED'}")
    okd = ((df["drst"] == 1) & (df["DRXTKCAL"] >= 500)).to_numpy()
    fibre = (1000 * df["DRXTFIBE"] / df["DRXTKCAL"]).to_numpy(float)
    bmi = df["BMXBMI"].to_numpy(float)
    k = okd & tob_ok & ~np.isnan(pir) & ~np.isnan(bmi) & ~np.isnan(fibre)
    Z = np.column_stack([ZT, pir, bmi])[k]
    x, y = resid(fibre[k], Z), resid(a[k], Z)
    rho = spearmanr(x, y)[0]
    lo, hi = boot_rho(x, y, rng)
    m7 = rho < 0 and hi < 0
    print(f"  fibre per 1,000 kcal and acceleration at fixed tobacco, cotinine, income and body-mass index ({int(k.sum())} adults): "
          f"{rho:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"M7 (negative, upper bound < 0): {'CONFIRMED' if m7 else 'REFUTED'}")

    print("\n  descriptive (tier X): the other clocks (acceleration = residual on age, sex, cycle)")
    for name, _ in CLOCKS:
        v = acc[name]
        r1 = income_rho(v, False)
        r2 = income_rho(v, True)
        c1 = cancer_hr(v, False)
        c2 = cancer_hr(v, True)
        print(f"    {name}: income {r1[0]:+.3f} [{r1[1]:+.3f}, {r1[2]:+.3f}], beyond tobacco {r2[0]:+.3f} [{r2[1]:+.3f}, {r2[2]:+.3f}] ; "
              f"cancer death {c1[0]:.3f} [{c1[1]:.3f}, {c1[2]:.3f}], beyond tobacco {c2[0]:.3f} [{c2[1]:.3f}, {c2[2]:.3f}]")
    past = (df["MCQ220"] == 1).to_numpy()
    nop = (df["MCQ220"] == 2).to_numpy()
    print(f"  descriptive (tier X): acceleration in people reporting a past cancer at examination ({int(past.sum())}) against the others "
          f"({int(nop.sum())}): AUC {auc(a[past], a[nop]):.3f}")

    print("\n" + "=" * 78)
    if m2 and m4:
        print("VERDICT: lower income goes with faster epigenetic ageing, and that ageing goes with later death from cancer, beyond measured tobacco")
    elif m1 and m3:
        print("VERDICT: the links are there but not shown beyond tobacco")
    else:
        print("VERDICT: the chain income -> epigenetic ageing -> cancer death is not supported here")
    return 0


if __name__ == "__main__":
    sys.exit(main())
