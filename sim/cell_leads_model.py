#!/usr/bin/env python3
"""E20 — the screening era in the prostate model; alcohol, origins, viruses
(protocol/PREREG-E20-psa-era-alcohol-origins-viruses.md)

    python3 sim/cell_leads_model.py --selftest
    python3 -P sim/cell_leads_model.py POOL_DIR > results/cell_leads_model_log.txt

Part A: prostate cancer told by the man, read backwards from birth; from 1990 on the rate of diagnosis is
multiplied by M (detection, outside the cells). Part B: death from cancer; the E17 cell model held fixed; for
each lead a level and its coefficient(s) on the rate. All rates per year. Unweighted. Not a tool for a person.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import chi2

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as c17  # noqa: E402
import cell_weight_prostate as cw  # noqa: E402
from cell_weight_prostate import BASE_A, Hcum, hazard, lin, rd, sub  # noqa: E402
from mechanistic_model_v2 import RERUN, k2tag  # noqa: E402

SEED, N_BOOT, ERA = 2026, 500, 1990.0
GROUPS = [(1, "Mexican American"), (2, "other Hispanic"), (4, "non-Hispanic Black"), (5, "other or several")]     # reference: 3, non-Hispanic white


# ---------------- Part A: backwards design with a detection factor from 1990 ----------------
def era_parts(th, D, spec, T):
    L = lin(th, D, spec)
    c = np.clip(D["c90"], 0.0, None)
    HT = Hcum(th, T, D, spec, L)
    Hc = Hcum(th, np.minimum(T, c), D, spec, L)
    return L, Hc, HT


def era_cum(full, D, spec, T):
    """Expected diagnoses by age T: cell model before 1990, times M after."""
    th, lm = full[:-1], full[-1]
    _, Hc, HT = era_parts(th, D, spec, T)
    return Hc + np.exp(lm) * (HT - Hc)


def era_contrib(full, D, spec):
    th, lm = full[:-1], full[-1]
    L, Hc, HT = era_parts(th, D, spec, D["t1"])
    h = np.maximum(hazard(th, D["t1"], D, spec, L), 1e-300)
    return D["e"] * (np.log(h) + lm * (D["t1"] >= D["c90"])) - (Hc + np.exp(lm) * (HT - Hc))


def era_fit(D, spec, start, free):
    start = np.array(start, float)
    free = list(free)

    def f(v):
        full = start.copy()
        full[free] = v
        if abs(full[-1]) > 5 or not cw.valid(full[:-1], D, spec):
            return 1e12
        val = -float(np.sum(era_contrib(full, D, spec)))
        return val if np.isfinite(val) else 1e12

    r = minimize(f, start[free], method="Nelder-Mead", options={"maxfev": 400 * len(free), "xatol": 1e-5, "fatol": 1e-7})
    if len(free) > 2:
        r = minimize(f, r.x, method="BFGS", options={"gtol": 1e-4, "maxiter": 300})
        r = minimize(f, r.x, method="Nelder-Mead", options={"maxfev": 400 * len(free), "xatol": 1e-6, "fatol": 1e-8})
    full = start.copy()
    full[free] = r.x
    return full, r.fun


def era_expected(full, D, spec=()):
    """Probability of having had a diagnosis by the age at the EXAMINATION (not the age of diagnosis)."""
    return 1 - np.exp(-era_cum(full, D, list(spec), D["exam"]))


def era_lead(full0, D, names):
    """Cell numbers and M held fixed; a level, then a level and one coefficient per name, on the rate."""
    D = dict(D)
    D["Z_one"] = np.ones_like(D["t1"])
    k = len(full0) - 1
    sp0 = [("Z", "one", "r")]
    s0 = np.concatenate([full0[:-1], [0.0], full0[-1:]])
    f0, n0 = era_fit(D, sp0, s0, [k])
    sp1 = sp0 + [("Z", n_, "r") for n_ in names]
    s1 = np.concatenate([f0[:-1], np.zeros(len(names)), f0[-1:]])
    f1, n1 = era_fit(D, sp1, s1, list(range(k, k + 1 + len(names))))
    return f1[k + 1:k + 1 + len(names)], 2 * (n0 - n1)


# ---------------- Part B: follow-up design, cell model held fixed ----------------
def follow_lead(th, D, names):
    D = dict(D)
    D["Z_one"] = np.ones_like(D["t1"])
    k = len(th)
    sp0 = BASE_A + [("Z", "one", "r")]
    t0, n0 = cw.fit(D, sp0, np.append(th, 0.0), free=[k])
    sp1 = sp0 + [("Z", n_, "r") for n_ in names]
    t1, n1 = cw.fit(D, sp1, np.concatenate([t0, np.zeros(len(names))]), free=list(range(k, k + 1 + len(names))))
    return t1[k + 1:], 2 * (n0 - n1)


def selftest() -> int:
    rng = np.random.default_rng(67)
    # (a, b) backwards design with a detection factor, and the read-out at the age at the examination
    m = 40000
    age = rng.uniform(40, 85, m)
    year = rng.choice([2000.0, 2002.0, 2004.0, 2006.0], m)
    B = {"male": np.zeros(m), "c90": age - (year - ERA), "exam": age.copy(), "t1": age.copy()}
    true = np.array([-0.9, 0.0, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), np.log(2.0)])
    grid = np.arange(30.0, 86.0, 0.5)
    Hg = np.column_stack([era_cum(true, B, [], np.full(m, a)) for a in grid])
    u = -np.log(rng.random(m))
    ev = era_cum(true, B, [], age) >= u
    idx = np.clip((Hg < u[:, None]).sum(1), 1, len(grid) - 1)
    r_ = np.arange(m)
    adx = grid[idx - 1] + 0.5 * (u - Hg[r_, idx - 1]) / np.maximum(Hg[r_, idx] - Hg[r_, idx - 1], 1e-300)
    B["t1"], B["e"] = np.where(ev, np.minimum(adx, age), age), ev.astype(float)
    full, _ = era_fit(B, [], np.array([-0.5, 0.0, np.log(0.1), np.log(2e-6), 0.0, np.log(3.0), 0.3]), [0, 2, 3, 6])
    exp_n = era_expected(full, B).sum()
    ok = [abs(full[-1] - np.log(2.0)) < 0.25, abs(ev.sum() / exp_n - 1) < 0.05]
    # (c) follow-up design with the cell model held fixed: a yes/no factor, five groups, and a null factor
    n = 12000
    smk = rng.random(n) < 0.45
    t0 = rng.uniform(30, 80, n)
    s0 = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf)
    grp = rng.integers(0, 5, n)
    D = {"male": (rng.random(n) < 0.5).astype(float), "Z_dose": np.abs(rng.normal(0.7, 0.4, n)), "Z_infl": rng.normal(0, 1, n),
         "smk_on": s0, "smk_off": np.full(n, np.inf), "t0": t0, "Z_bin": (rng.random(n) < 0.3).astype(float), "Z_null": (rng.random(n) < 0.3).astype(float)}
    planted = [0.4, -0.3, 0.2, 0.0]
    for j in range(4):
        D[f"Z_g{j}"] = (grp == j + 1).astype(float)
    th = np.array([0.4, 0.9, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.35, 0.5, 0.3])
    spec = BASE_A + [("Z", "bin", "r")] + [("Z", f"g{j}", "r") for j in range(4)]
    tt = np.concatenate([th, [0.5], planted])
    tc = t0 + rng.choice([16.0, 18.0, 20.0], n)
    u = -np.log(rng.random(n))
    t1, e, prev, cum, alive = tc.copy(), np.zeros(n), t0.copy(), np.zeros(n), np.ones(n, bool)
    for k in range(1, 121):
        nxt = t0 + (tc - t0) * k / 120
        new = cw.cumrate(tt, D, spec, nxt)
        hit = alive & (new >= u)
        t1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / (new[hit] - cum[hit])
        e[hit] = 1
        alive &= ~hit
        cum, prev = new, nxt
    D["t1"], D["e"] = t1, e
    a_bin, lr_bin = follow_lead(th, D, ["bin"])
    a_grp, lr_grp = follow_lead(th, D, [f"g{j}" for j in range(4)])
    a_null, lr_null = follow_lead(th, D, ["null"])
    ok += [abs(a_bin[0] - 0.5) < 0.15, bool(np.all(np.abs(a_grp - np.array(planted)) < 0.15)), lr_null < 6.63]
    print(f"selftest: detection factor {np.exp(full[-1]):.2f} (planted 2.00) ; read-out at the age at the examination: {int(ev.sum())} observed, {exp_n:.1f} expected ; "
          f"yes/no factor {a_bin[0]:.3f} (0.500), likelihood ratio {lr_bin:.0f} ; five groups {np.round(a_grp, 2).tolist()} (planted {planted}), {lr_grp:.0f} ; "
          f"null factor {a_null[0]:+.3f}, {lr_null:.2f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def part_a(d, rng):
    from mechanistic_model_v2 import years_smoked
    from pooled_risk_factors import WAVES
    parts = []
    for i, (label, suf, *_) in enumerate(WAVES):
        x = rd(d, f"DEMO{suf}", ["RIDAGEYR", "RIAGENDR", "RIDRETH1"]).join(rd(d, f"MCQ{suf}", ["MCQ220", "MCQ230A", "MCQ230B", "MCQ230C", "MCQ230D", "MCQ240U", "MCQ265"]))
        x["wave"] = i
        parts.append(x)
    m = pd.concat(parts)
    m = m[~m.index.duplicated()]
    m["dur"] = years_smoked(d, WAVES).reindex(m.index)
    m["start"] = c17.age_started(d, WAVES).reindex(m.index)
    m = m[(m["RIAGENDR"] == 1) & (m["RIDAGEYR"] >= 20) & m["MCQ220"].isin([1, 2])].copy()
    age = m["RIDAGEYR"].to_numpy(float)
    pc = ((m[["MCQ230A", "MCQ230B", "MCQ230C", "MCQ230D"]] == 30).any(axis=1) & (m["MCQ220"] == 1)).to_numpy()
    adx = m["MCQ240U"].where((m["MCQ240U"] >= 20) & (m["MCQ240U"] <= 85)).to_numpy(float)
    smoker = (m["dur"] > 0).to_numpy()
    ok = ~(pc & (np.isnan(adx) | (adx > age))) & m["dur"].notna().to_numpy() & ~(smoker & m["start"].isna().to_numpy())     # the men of E19
    m, age, pc, adx = m[ok], age[ok], pc[ok], adx[ok]
    wave = m["wave"].to_numpy()
    early = wave <= 3
    fh = m["MCQ265"].to_numpy(float)
    eth = m["RIDRETH1"].to_numpy(float)
    D = {"male": np.zeros(len(m)), "t1": np.where(pc, np.minimum(adx + 0.5, age + 0.5), age + 0.5), "exam": age + 0.5, "e": pc.astype(float),
         "c90": age + 0.5 - (2000.0 + 2 * wave - ERA),
         "Z_fh": np.where(np.isin(fh, [1, 2]) & (age >= 40) & np.isin(wave, [2, 3, 4]), (fh == 1).astype(float), np.nan)}
    for code, _ in GROUPS:
        D[f"Z_e{code}"] = (eth == code).astype(float)
    De, Dl = sub(D, early), sub(D, ~early)
    print("\nPART A — THE SCREENING ERA IN THE PROSTATE MODEL (told by the man; read backwards from birth; fitted on 1999-2006, read on 2007-2014)")
    print(f"  men {len(m)}, prostate cancers {int(pc.sum())} ; fitting waves {int(early.sum())} men, {int(De['e'].sum())} ; later waves {int((~early).sum())} men, {int(Dl['e'].sum())}")
    print(f"  diagnoses before 1990 in the fitting waves: {int((De['e'] * (De['t1'] < De['c90'])).sum())} of {int(De['e'].sum())}")
    best = None
    for g0, lr0 in ((0.12, -0.9), (0.2, -4.0), (0.3, -8.0)):
        r = cw.fit(De, [], np.array([lr0, 0.0, np.log(g0), np.log(1e-6), 0.0, np.log(3.0)]), free=[0, 2, 3], like="birth")     # as in E19
        if best is None or r[1] < best[1]:
            best = r
    f0, n0 = np.append(best[0], 0.0), best[1]
    k2 = f"{np.exp(f0[2]):.3f}" == "0.227" and f"{-n0:.2f}" == "-1776.74"
    print(f"[{k2tag(k2)}] K2 without the era term, E19 is reproduced: g {np.exp(f0[2]):.3f} (0.227), log-likelihood {-n0:.2f} (-1776.74)")
    if not (k2 or RERUN):
        print("PART A: UNINFORMATIVE")
        return
    best = None
    for s in (np.append(f0[:-1], 0.5), np.array([-0.9, 0.0, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 1.0]), np.array([-4.0, 0.0, np.log(0.2), np.log(1e-6), 0.0, np.log(3.0), 1.0])):
        r = era_fit(De, [], s, [0, 2, 3, 6])
        if best is None or r[1] < best[1]:
            best = r
    f1, n1 = best
    lr = 2 * (n0 - n1)
    print(f"  with detection from 1990: M = {np.exp(f1[-1]):.2f} ; g = {np.exp(f1[2]):.3f} per year (clone doubling time {np.log(2) / np.exp(f1[2]):.1f} years ; 0.227 and 3.1 without) ; "
          f"r = {np.exp(f1[0]):.3g} ; rho = {np.exp(f1[3]):.3g} ; likelihood ratio {lr:.2f}")
    print(f"A1 (detection factor above 1, likelihood ratio above 3.84): {'CONFIRMED' if lr > 3.84 and f1[-1] > 0 else 'REFUTED'}")

    def table(full, Dx, label):
        P = era_expected(full, Dx)
        bs = []
        for _ in range(N_BOOT):
            i = rng.integers(0, len(P), len(P))
            bs.append(Dx["e"][i].sum() / P[i].sum())
        lo, hi = np.percentile(bs, [2.5, 97.5])
        oe = Dx["e"].sum() / P.sum()
        print(f"  {label}: {int(Dx['e'].sum())} observed, {P.sum():.1f} expected ; ratio {oe:.3f} [{lo:.3f}, {hi:.3f}]")
        ag = Dx["exam"] - 0.5
        bands = []
        for lab, mk in (("under 60", ag < 60), ("60 to 69", (ag >= 60) & (ag < 70)), ("70 to 79", (ag >= 70) & (ag < 80)), ("80 or more", ag >= 80)):
            o, x = Dx["e"][mk].sum(), P[mk].sum()
            print(f"      examined at {lab.ljust(10)} {int(o):4d} observed ; {x:6.1f} expected ; ratio {o / x:.2f}")
            if x >= 20:
                bands.append(0.67 <= o / x <= 1.50)
        return oe, bands

    table(f0, Dl, "2007-2014, model of E19 (no era term)")
    table(f1, De, "1999-2006 (fitted), with the era term")
    oe, bands = table(f1, Dl, "2007-2014 (read), with the era term")
    print(f"A2 (ratio between 0.80 and 1.25 on 2007-2014): {'CONFIRMED' if 0.80 <= oe <= 1.25 else 'REFUTED'}")
    print(f"A3 (each age band with at least 20 expected between 0.67 and 1.50): {'CONFIRMED' if bands and all(bands) else 'REFUTED'}")
    kf = ~np.isnan(D["Z_fh"])
    a, lrf = era_lead(f1, sub(D, kf), ["fh"])
    print(f"  heredity on initiation, model with the era term ({int(kf.sum())} men, {int(D['e'][kf].sum())} prostate cancers): a = {a[0]:+.3f} (rate x {np.exp(a[0]):.2f}), "
          f"likelihood ratio {lrf:.2f} (11.25 in E19)")
    print(f"A4 (heredity stays supported, likelihood ratio above 3.84, a > 0): {'CONFIRMED' if lrf > 3.84 and a[0] > 0 else 'REFUTED'}")
    Dn = {k: v for k, v in D.items() if k != "Z_fh"}
    a, lre = era_lead(f1, Dn, [f"e{c}" for c, _ in GROUPS])
    print("  ethnic group as recorded by the survey (reference: non-Hispanic white), rate ratio: " + " ; ".join(
        f"{lab} x {np.exp(v):.2f} ({int(D[f'Z_e{c}'].sum())} men, {int((D['e'] * D[f'Z_e{c}']).sum())} cancers)" for (c, lab), v in zip(GROUPS, a)))
    print(f"  likelihood ratio, 4 degrees of freedom: {lre:.2f} (bar 9.49)")
    print(f"A5 (ethnic group supported): {'CONFIRMED' if lre > 9.49 else 'REFUTED'}")


def leads(d, index, age, male):
    from pooled_risk_factors import WAVES
    al, hb, hc, hp, dm = [], [], [], [], []
    for label, suf, *_ in WAVES:
        a = pd.read_sas(d / f"ALQ{suf}.xpt", format="xport").set_index("SEQN")
        never12 = next(a[c] for c in ("ALQ101", "ALQ100", "ALD100") if c in a.columns)
        ever = next(a[c] for c in ("ALQ150", "ALQ151") if c in a.columns)
        q = a["ALQ120Q"].where(a["ALQ120Q"] <= 365)
        per_week = q * a["ALQ120U"].map({1: 1.0, 2: 12 / 52, 3: 1 / 52})
        zero = q.abs() < 1e-6                              # the SAS transport format stores 0 as about 5e-79
        per_week = per_week.where(~zero, 0.0)
        drinks = a["ALQ130"].where(a["ALQ130"] <= 60)
        wk = (per_week * drinks).where(~zero, 0.0)
        wk = wk.where(~((never12 == 2) & wk.isna()), 0.0)
        heavy = ever.map({1: 1.0, 2: 0.0})
        heavy = heavy.where(~((never12 == 2) & heavy.isna()), 0.0)
        al.append(pd.DataFrame({"wk": wk, "heavy": heavy}))
        hbf = {"": "LAB02", "_B": "L02_B", "_C": "L02_C"}.get(suf, f"HEPBD{suf}")
        hcf = {"": "LAB02", "_B": "L02_B", "_C": "L02_C"}.get(suf, f"HEPC{suf}")
        b = pd.read_sas(d / f"{hbf}.xpt", format="xport").set_index("SEQN")
        hb.append(b["LBXHBC"].map({1: 1.0, 2: 0.0}))
        cdf = pd.read_sas(d / f"{hcf}.xpt", format="xport").set_index("SEQN")
        ab = cdf["LBDHCV"].map({1: 1.0, 2: 0.0}) if "LBDHCV" in cdf.columns else pd.Series(np.nan, index=cdf.index)
        rna = cdf["LBXHCR"].map({1: 1.0, 2: 0.0}) if "LBXHCR" in cdf.columns else pd.Series(np.nan, index=cdf.index)
        hc.append(pd.concat([ab, rna], axis=1).max(axis=1))
        hpf = {"_C": "L52SER_C", "_D": "HPVSER_D", "_E": "HPVSER_E", "_F": "HPVSER_F"}.get(suf)
        if hpf:
            h = pd.read_sas(d / f"{hpf}.xpt", format="xport").set_index("SEQN")
            c16 = next(c for c in ("LBXS16MK", "LBX16") if c in h.columns)
            c18 = next(c for c in ("LBXS18MK", "LBX18") if c in h.columns)
            v = pd.concat([h[c16].map({1: 1.0, 2: 0.0}), h[c18].map({1: 1.0, 2: 0.0})], axis=1)
            hp.append(v.max(axis=1).where(v.notna().all(axis=1) | (v.max(axis=1) == 1)))
        de = pd.read_sas(d / f"DEMO{suf}.xpt", format="xport").set_index("SEQN")
        born = next(de[c] for c in ("DMDBORN", "DMDBORN2", "DMDBORN4") if c in de.columns)
        dm.append(pd.DataFrame({"abroad": born.where(born <= 6).map(lambda x: np.nan if np.isnan(x) else float(x != 1)), "eth": de["RIDRETH1"]}))

    def cat(xs):
        x = pd.concat(xs)
        return x[~x.index.duplicated()].reindex(index)

    al, dm = cat(al), cat(dm)
    wk = np.log1p(al["wk"].to_numpy(float))
    return {"heavy": al["heavy"].to_numpy(float), "wk": wk, "hcv": cat(hc).to_numpy(float), "hbv": cat(hb).to_numpy(float),
            "hpv": cat(hp).to_numpy(float), "abroad": dm["abroad"].to_numpy(float), "eth": dm["eth"].to_numpy(float)}


def part_b(d, rng):
    from mechanistic_model_v2 import years_smoked
    from mediators_and_ml import build
    from pooled_risk_factors import WAVES
    df = build(d)
    waves = [w[0] for w in WAVES]
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    early = df["wave"].isin(waves[:3]).to_numpy()
    cd = np.exp(df["lcd"])
    cd0 = float(np.nanmedian(cd[early & df["never"].to_numpy(bool)]))
    df["dose"] = np.log1p(cd / cd0)

    def zmean(cols):
        z = []
        for col, sign in cols:
            v = df[col].to_numpy(float)
            z.append(sign * (v - np.nanmean(v[early])) / np.nanstd(v[early]))
        return np.mean(z, 0)

    df["infl"] = zmean((("lwbc", 1), ("rdw", 1), ("alb", -1)))
    df["met"] = zmean((("waist", 1), ("lggt", 1), ("a1c", 1)))
    df["dur"] = years_smoked(d, WAVES).reindex(df.index) / 10
    df["start"] = c17.age_started(d, WAVES).reindex(df.index)
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]      # the E14-E18 sample
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    male, age = df["male"].to_numpy(float), df["age"].to_numpy(float)
    smoker = (df["dur"] > 0).to_numpy()
    start = df["start"].to_numpy(float)
    known = smoker & ~np.isnan(start)
    ongoing = known & (df["cur"].to_numpy(float) == 1)
    D = {"male": male, "Z_dose": df["dose"].to_numpy(float), "Z_infl": df["infl"].to_numpy(float), "smk_on": np.where(known, start, np.inf),
         "smk_off": np.where(known & ~ongoing, start + 10 * df["dur"].to_numpy(float), np.inf),
         "t0": age, "t1": age + df["t"].to_numpy(float) / 12, "e": df["cancer"].to_numpy(float)}
    De, Dl = sub(D, early), sub(D, ~early)
    print("\nPART B — OTHER LEADS, DEATH FROM CANCER (cell model of E17 held fixed ; a level and the lead's coefficient(s) on the rate ; all waves ; not a back-test)")
    print(f"  {len(df)} adults, {int(D['e'].sum())} cancer deaths")
    D17 = {"male": De["male"], "dose": De["Z_dose"], "infl": De["Z_infl"], "s0": De["smk_on"], "s1": De["smk_off"], "t0": De["t0"], "t1": De["t1"], "e": De["e"]}
    th0, _ = c17.fit(D17, [], c17.starts_for(c17.START, []))
    t17, _ = c17.fit(D17, [9], c17.starts_for(th0, [9]))
    th = np.array([t17[0], t17[1], t17[2], t17[3], t17[6], t17[7], t17[9], t17[4], t17[5]])
    oe = Dl["e"].sum() / cw.cumrate(th, Dl, BASE_A).sum()
    k2 = f"{np.exp(th[2]):.3f}" == "0.087" and f"{oe:.3f}" == "0.946"
    print(f"[{k2tag(k2)}] K2 the base model reproduces E17: g {np.exp(th[2]):.3f} (0.087), observed/expected on 2005-2014 {oe:.3f} (0.946)")
    if not (k2 or RERUN):
        print("PART B: UNINFORMATIVE")
        return
    L = leads(d, df.index, age, male)
    bar1, bar4 = float(chi2.isf(0.05 / 7, 1)), float(chi2.isf(0.05 / 7, 4))
    print(f"  bars for seven leads: {bar1:.2f} for one coefficient, {bar4:.1f} for four (uncorrected 3.84 and 9.49)")
    verdict = {}
    for key, label, binary in (("heavy", "alcohol, lifetime: ever 5 or more a day almost daily", True), ("wk", "alcohol, now: drinks per week (log, per standard deviation)", False),
                               ("hcv", "hepatitis C, antibody or RNA positive", True), ("hbv", "hepatitis B, core antibody positive", True),
                               ("hpv", "HPV 16 or 18, antibody positive", True), ("abroad", "born outside the United States", True)):
        v = L[key]
        k = ~np.isnan(v)
        deaths, pos = int(D["e"][k].sum()), int((D["e"][k] * (v[k] == 1)).sum()) if binary else None
        head = f"    {label.ljust(60)} {int(k.sum()):>6} adults, {deaths:>4} cancer deaths" + (f", {int((v[k] == 1).sum())} positive with {pos} deaths" if binary else "")
        if deaths < 80 or (binary and pos < 10):
            print(head + " : UNINFORMATIVE")
            verdict[key] = None
            continue
        Dk = sub(D, k)
        Dk["Z_f"] = v[k] if binary else (v[k] - v[k].mean()) / v[k].std()
        a, lr = follow_lead(th, Dk, ["f"])
        verdict[key] = (lr > bar1, a[0])
        print(head + f" : a = {a[0]:+.3f} (rate x {np.exp(a[0]):.2f}), likelihood ratio {lr:.2f} : {'passes' if lr > bar1 else 'does not pass'}")
    eth = L["eth"]
    k = ~np.isnan(eth)
    Dk = sub(D, k)
    for code, _ in GROUPS:
        Dk[f"Z_e{code}"] = (eth[k] == code).astype(float)
    a, lr = follow_lead(th, Dk, [f"e{c}" for c, _ in GROUPS])
    verdict["eth"] = (lr > bar4, None)
    print("    ethnic group as recorded by the survey (reference: non-Hispanic white), rate ratio: " + " ; ".join(
        f"{lab} x {np.exp(v):.2f} ({int(Dk[f'Z_e{c}'].sum())} adults, {int((Dk['e'] * Dk[f'Z_e{c}']).sum())} deaths)" for (c, lab), v in zip(GROUPS, a)))
    print(f"      likelihood ratio, 4 degrees of freedom: {lr:.2f} : {'passes' if lr > bar4 else 'does not pass'}")

    def said(keys, sign=None):
        got = [verdict[k_] for k_ in keys if verdict.get(k_) is not None]
        if not got:
            return "UNINFORMATIVE"
        return "CONFIRMED" if any(p and (sign is None or v is None or np.sign(v) == sign[k_]) for (p, v), k_ in zip(got, [k_ for k_ in keys if verdict.get(k_) is not None])) else "REFUTED"

    print(f"B1 (at least one alcohol measure passes, a > 0): {said(['heavy', 'wk'], {'heavy': 1, 'wk': 1})}")
    print(f"B2 (hepatitis C passes, a > 0): {said(['hcv'], {'hcv': 1})}")
    print(f"B3 (country of birth or ethnic group passes): {said(['abroad', 'eth'])}")


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
    d = Path(sys.argv[1])
    rng = np.random.default_rng(SEED)
    print("E20 — THE SCREENING ERA IN THE PROSTATE MODEL; ALCOHOL, ORIGINS, VIRUSES (NHANES 1999-2014; unweighted; rates per year)")
    part_a(d, rng)
    part_b(d, rng)
    return 0


if __name__ == "__main__":
    sys.exit(main())
