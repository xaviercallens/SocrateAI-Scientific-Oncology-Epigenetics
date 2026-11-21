#!/usr/bin/env python3
"""E6 — which part of the epigenetic clock links income to death from cancer?
(protocol/PREREG-E6-grimage-components.md)

    python3 sim/grimage_components.py --selftest
    python3 sim/grimage_components.py DIR > results/grimage_components_log.txt

DIR as for sim/epigenetic_clocks.py, plus LAB11, L11_B (CRP), LAB10, L10_B (HbA1c). Unweighted.
People reporting a past cancer at examination are left out of every analysis of cancer death.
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

SEED, N_BOOT, Z10 = 2026, 2000, 2.807          # 99.5 % two-sided
COMP = [("GDF15", "GDF15Mort"), ("B2M", "B2MMort"), ("cystatin C", "CystatinCMort"), ("TIMP1", "TIMP1Mort"),
        ("adrenomedullin", "ADMMort"), ("PAI-1", "PAI1Mort"), ("leptin", "LeptinMort"), ("pack-years", "PACKYRSMort"),
        ("CRP", "CRPMort"), ("log HbA1c", "logA1CMort")]


def hr(X, t, e, j, z=1.96):
    X = (X - X.mean(0)) / X.std(0)
    b, cov = cox_fit(X, t, e)
    s = np.sqrt(cov[j, j])
    return np.exp(b[j]), np.exp(b[j] - z * s), np.exp(b[j] + z * s), b[j]


def boot_rho(x, y, rng, q, n=N_BOOT):
    out = [spearmanr(x[i], y[i])[0] for i in (rng.integers(0, len(x), len(x)) for _ in range(n))]
    return np.percentile(out, [q, 100 - q])


def selftest() -> int:
    rng = np.random.default_rng(11)
    n = 6000
    X = rng.normal(0, 1, (n, 2))
    T = rng.exponential(1 / np.exp(0.5 * X[:, 0]))
    C = rng.exponential(1.5, n)
    t, e = np.round(np.minimum(T, C) * 20) + 1, T <= C
    h1 = hr(X, t, e, 0, Z10)
    h2 = hr(X, t, e, 1, Z10)
    ok = [h1[1] > 1, h2[1] < 1 < h2[2], h1[2] - h1[1] > hr(X, t, e, 0)[2] - hr(X, t, e, 0)[1]]
    print(f"selftest: planted effect {h1[0]:.3f} [{h1[1]:.3f}, {h1[2]:.3f}] ; no effect {h2[0]:.3f} [{h2[1]:.3f}, {h2[2]:.3f}] ; "
          f"the 99.5 % interval is wider than the 95 % one: {'yes' if ok[2] else 'NO'}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    d = Path(sys.argv[1])
    df = build(d)

    def rd(name):
        return pd.read_sas(d / name, format="xport").set_index("SEQN")

    ep = pd.read_sas(d / "dnmepi.sas7bdat").set_index("SEQN")
    df = df.join(ep[[c for _, c in COMP if c not in df.columns]])
    df = df.join(pd.concat([rd("LAB11.xpt")[["LBXCRP"]], rd("L11_B.xpt")[["LBXCRP"]]]))
    df = df.join(pd.concat([rd("LAB10.xpt")[["LBXGH"]], rd("L10_B.xpt")[["LBXGH"]]]))
    df = df.join(pd.concat([rd("LAB06.xpt")[["LBXBPB"]], rd("L06_B.xpt")[["LBXBPB"]]]))
    rng = np.random.default_rng(SEED)

    age = df["RIDAGEYR"].to_numpy(float)
    male = (df["RIAGENDR"] == 1).to_numpy(float)
    Z0 = np.column_stack([age, age ** 2, male, df["cycleB"].to_numpy(float)])
    pir = df["INDFMPIR"].to_numpy(float)
    ever = df["SMQ020"].where(df["SMQ020"].isin([1, 2]))
    former = ((ever == 1) & (df["SMQ040"] == 3)).to_numpy(float)
    current = ((ever == 1) & df["SMQ040"].isin([1, 2])).to_numpy(float)
    never = (ever == 2).to_numpy()
    lcot = np.log(df["LBXCOT"].where(df["LBXCOT"] > 0)).to_numpy(float)
    tob_ok = ever.notna().to_numpy() & ~np.isnan(lcot)
    comp = {name: resid(df[col].to_numpy(float), Z0) for name, col in COMP}
    comp = {k: v / v.std() for k, v in comp.items()}
    grim = resid(df["GrimAge2Mort"].to_numpy(float), Z0)
    ZT = np.column_stack([Z0, former, current, lcot, comp["pack-years"]])       # "at fixed tobacco"
    t = df["months"].to_numpy(float) + 0.5
    canc = ((df["dead"] == 1) & (df["ucod"] == 2)).to_numpy()
    nopast = (df["MCQ220"] == 2).to_numpy()
    base = nopast                                    # everyone has a mortality record (E5)

    print("E6 — WHICH PART OF THE EPIGENETIC CLOCK LINKS INCOME TO DEATH FROM CANCER (NHANES 1999-2002; unweighted; "
          "people with a past cancer left out of the cancer-death analyses; 99.5 % intervals for the ten components)")
    print(f"  adults with clocks: {len(df)} ; without a past cancer: {int(base.sum())} ; cancer deaths among them: {int(canc[base].sum())}")

    print("\nCONTROLS")
    ok = True
    for lab, a, b in (("K1 methylation estimate of CRP against measured CRP", df["CRPMort"], df["LBXCRP"]),
                      ("K2 methylation estimate of HbA1c against measured HbA1c", df["logA1CMort"], df["LBXGH"])):
        k = (a.notna() & b.notna()).to_numpy()
        r = spearmanr(a.to_numpy(float)[k], b.to_numpy(float)[k])[0]
        c = r >= 0.20
        ok &= c
        print(f"[{'PASS' if c else 'FAIL'}] {lab}: Spearman {r:.3f} on {int(k.sum())} adults (needs >= 0.20)")
    c = canc[base].sum() >= 150
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K3 cancer deaths without a past cancer: {int(canc[base].sum())} (needs >= 150)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nTHE TEN COMPONENTS")
    kk = base & ~np.isnan(pir)
    _, _, _, b0 = hr(np.column_stack([Z0, pir])[kk], t[kk], canc[kk], 4)
    h0 = hr(np.column_stack([Z0, pir])[kk], t[kk], canc[kk], 4)
    sdp = pir[kk].std()
    print(f"  income and cancer death, reference ({int(kk.sum())} adults, {int(canc[kk].sum())} cancer deaths): hazard ratio per unit "
          f"{np.exp(b0 / sdp):.3f} [{np.exp(np.log(h0[1]) / sdp):.3f}, {np.exp(np.log(h0[2]) / sdp):.3f}]")
    print("    " + "component".ljust(16) + "income shrinks".rjust(15) + "   income at fixed tobacco".ljust(36) + "cancer death at fixed tobacco")
    shr, hits = {}, []
    for name, _ in COMP:
        v = comp[name]
        _, _, _, b1 = hr(np.column_stack([Z0, pir, v])[kk], t[kk], canc[kk], 4)
        shr[name] = 1 - b1 / b0
        Zt = ZT if name != "pack-years" else ZT[:, :-1]
        k = tob_ok & ~np.isnan(pir)
        x, y = resid(v[k], Zt[k]), resid(pir[k], Zt[k])
        rho = spearmanr(x, y)[0]
        lo, hi = boot_rho(x, y, rng, 0.25)
        k2 = base & tob_ok
        X = np.column_stack([Zt, v])[k2]
        h, hlo, hhi, _ = hr(X, t[k2], canc[k2], X.shape[1] - 1, Z10)
        both = (rho < 0 and hi < 0) and (h > 1 and hlo > 1)
        if both and name != "pack-years":
            hits.append(name)
        print(f"    {name.ljust(16)}{100 * shr[name]:>13.0f} %   {rho:+.3f} [{lo:+.3f}, {hi:+.3f}]".ljust(67)
              + f"{h:.3f} [{hlo:.3f}, {hhi:.3f}]{'   <- both' if both else ''}")

    print("\nPREDICTIONS")
    top = max(shr, key=shr.get)
    n1 = top == "pack-years"
    print(f"N1 (the pack-years estimate shrinks the income coefficient most): {'CONFIRMED' if n1 else 'REFUTED'} "
          f"(largest: {top}, {100 * shr[top]:.0f} % ; pack-years {100 * shr['pack-years']:.0f} %)")
    n2 = bool(hits)
    print(f"N2 (another component linked to income and to cancer death at fixed tobacco): {'CONFIRMED' if n2 else 'REFUTED'} {hits if hits else ''}")
    k2 = base & tob_ok
    X = np.column_stack([ZT, grim])[k2]
    h, lo, hi, _ = hr(X, t[k2], canc[k2], X.shape[1] - 1)
    n3 = h > 1 and lo > 1
    print(f"  GrimAge2 acceleration at fixed tobacco including the pack-years estimate ({int(k2.sum())} adults, {int(canc[k2].sum())} cancer deaths): "
          f"hazard ratio {h:.3f} [{lo:.3f}, {hi:.3f}]")
    print(f"N3 (above 1, 95 % lower bound > 1): {'CONFIRMED' if n3 else 'REFUTED'}")
    res4 = []
    for lab, col, log in (("blood lead", "LBXBPB", True), ("body-mass index", "BMXBMI", False)):
        v = df[col].to_numpy(float)
        v = np.log(np.where(v > 0, v, np.nan)) if log else v
        k = tob_ok & ~np.isnan(pir) & ~np.isnan(v)
        Z = np.column_stack([ZT, pir])[k]
        x, y = resid(v[k], Z), resid(grim[k], Z)
        rho = spearmanr(x, y)[0]
        lo, hi = boot_rho(x, y, rng, 2.5)
        res4.append(rho > 0 and lo > 0)
        print(f"  {lab} and GrimAge2 acceleration at fixed tobacco and income ({int(k.sum())} adults): {rho:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"N4 (lead and body-mass index both go with more acceleration): {'CONFIRMED' if all(res4) else 'REFUTED'} "
          f"(lead {'yes' if res4[0] else 'no'}, body-mass index {'yes' if res4[1] else 'no'})")

    print("\n  descriptive (tier X, 95 % intervals): cancer death per standard deviation, age, sex and cycle only")
    print("    " + "component".ljust(16) + "never smokers".ljust(26) + "low income (below 2)".ljust(26) + "high income (2 and above)")
    for name, _ in COMP + [("GrimAge2", "")]:
        v = comp[name] if name in comp else grim / grim.std()
        cells = []
        for m in (never & tob_ok, pir < 2, pir >= 2):
            k = base & m
            X = np.column_stack([Z0, v])[k]
            h, lo, hi, _ = hr(X, t[k], canc[k], 4)
            cells.append(f"{h:.2f} [{lo:.2f}, {hi:.2f}]".ljust(26))
        print("    " + name.ljust(16) + "".join(cells))
    for lab, col in (("measured CRP (log)", "LBXCRP"), ("measured HbA1c", "LBXGH")):
        v = df[col].to_numpy(float)
        v = np.log(np.where(v > 0, v, np.nan)) if "CRP" in col else v
        k = base & tob_ok & ~np.isnan(v)
        X = np.column_stack([ZT, v])[k]
        h, lo, hi, _ = hr(X, t[k], canc[k], X.shape[1] - 1)
        print(f"    {lab}, at fixed tobacco: {h:.3f} [{lo:.3f}, {hi:.3f}] ({int(k.sum())} adults, {int(canc[k].sum())} cancer deaths)")

    print("\n" + "=" * 78)
    if n2:
        print(f"VERDICT: a part of the clock other than tobacco links income and cancer death: {hits}")
    elif n1 and not n3:
        print("VERDICT: the link seen in E5 is tobacco, recorded by methylation")
    elif n3:
        print("VERDICT: something beyond tobacco remains in the clock, but no single component carries it")
    else:
        print("VERDICT: no component other than tobacco is shown, and the pack-years estimate is not the largest carrier of the income gradient")
    return 0


if __name__ == "__main__":
    sys.exit(main())
