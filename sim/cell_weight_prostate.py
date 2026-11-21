#!/usr/bin/env python3
"""E19 — weight in youth and greatest weight in the cell model; the cell model on prostate cancer
(protocol/PREREG-E19-weight-history-prostate.md)

    python3 sim/cell_weight_prostate.py --selftest
    python3 -P sim/cell_weight_prostate.py POOL_DIR > results/cell_weight_prostate_log.txt

Cell model of E17 (initiation r, net clonal growth g, conversion rho, lag 5 years). A term is either a lifelong
factor ("Z") or a period of life ("P", from an age to an age), on one site: r, g or rho. All rates per year.
Part A: death from cancer after the examination. Part B: prostate cancer told by the man, read backwards from birth.
Unweighted. A site with a higher likelihood is not a mechanism shown. Not a tool for a person.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as c17  # noqa: E402
from autoresearch_income_diet import concordance  # noqa: E402
from cell_level_model import EPS, GW, GX, LAG, piece, roots  # noqa: E402

SEED, N_BOOT = 2026, 500
SITES = ("r", "g", "rho")
NAME = {"r": "initiation", "g": "clonal growth", "rho": "conversion"}
INIT = {"Z": {"r": 0.1, "g": 0.02, "rho": 0.2}, "P": {"r": 0.3, "g": 0.1, "rho": 0.3}}
BASE_A = [("P", "smk", "g"), ("Z", "dose", "r"), ("Z", "infl", "r")]
# th = [lr_f, lr_m, ln g, ln rho, logit b, ln s] + one coefficient per term of spec


def lin(th, D, spec):
    eta = np.where(D["male"] == 1, th[1], th[0])
    lg = th[2] + 0 * eta
    lrho = th[3] + 0 * eta
    periods = []
    for coef, (kind, name, site) in zip(th[6:], spec):
        if kind == "P":
            periods.append((D[name + "_on"], D[name + "_off"], site, coef))
            continue
        z = coef * D["Z_" + name]
        if site == "r":
            eta = eta + z
        elif site == "g":
            lg = lg + z
        else:
            lrho = lrho + z
    return eta, lg, lrho, periods


def Hcum(th, T, D, spec, L=None):
    eta, lg, lrho, periods = lin(th, D, spec) if L is None else L
    Tl = np.maximum(T - LAG, 0.0)
    cols = [np.zeros_like(Tl), Tl]
    for on, off, _, _ in periods:
        cols += [np.minimum(on, Tl), np.minimum(off, Tl)]
    edges = np.sort(np.column_stack(cols), axis=1)
    z, tot = np.zeros_like(Tl), np.zeros_like(Tl)
    for j in range(edges.shape[1] - 2, -1, -1):
        lo, hi = edges[:, j], edges[:, j + 1]
        mid = (lo + hi) / 2
        dr, dg, drho = 0.0, 0.0, 0.0
        for on, off, site, coef in periods:
            act = coef * ((on <= mid) & (mid < off))
            if site == "r":
                dr = dr + act
            elif site == "g":
                dg = dg + act
            else:
                drho = drho + act
        p, q = roots(np.exp(lg + dg), np.exp(lrho + drho))
        i, z = piece(z, hi - lo, p, q)
        tot = tot + np.exp(dr) * i
    return np.exp(eta) * tot


def hazard(th, T, D, spec, L=None):
    L = lin(th, D, spec) if L is None else L
    return (Hcum(th, T + EPS, D, spec, L) - Hcum(th, T - EPS, D, spec, L)) / (2 * EPS)


def cumrate(th, D, spec, t1=None, L=None):
    """Part A: expected deaths between the examination and t1, with the entry effect."""
    L = lin(th, D, spec) if L is None else L
    t0 = D["t0"]
    t1 = D["t1"] if t1 is None else t1
    b, s = expit(th[4]), np.exp(th[5])
    F = t1 - t0
    H0 = Hcum(th, t0, D, spec, L)
    dH = Hcum(th, t1, D, spec, L) - H0
    J = dH * np.exp(-F / s)
    c1, c2 = np.minimum(1.0, F), np.minimum(5.0, F)
    for lo, hi in ((0 * F, c1), (c1, c2), (c2, F)):
        half, mid = (hi - lo) / 2, (hi + lo) / 2
        for x, w in zip(GX, GW):
            tau = mid + half * x
            J += w * half * (Hcum(th, t0 + tau, D, spec, L) - H0) * np.exp(-tau / s) / s
    return dH - b * J


def contrib(th, D, spec, like="follow"):
    L = lin(th, D, spec)
    h = np.maximum(hazard(th, D["t1"], D, spec, L), 1e-300)
    if like == "birth":                                   # Part B: followed backwards, from birth to diagnosis or examination
        return D["e"] * np.log(h) - Hcum(th, D["t1"], D, spec, L)
    gt = 1 - expit(th[4]) * np.exp(-(D["t1"] - D["t0"]) / np.exp(th[5]))
    return D["e"] * np.log(h * gt) - cumrate(th, D, spec, L=L)


def valid(th, D, spec):
    _, lg, lrho, periods = lin(th, D, spec)
    up = sum(max(c, 0) for _, _, s, c in periods if s == "g")
    dn = sum(min(c, 0) for _, _, s, c in periods if s == "g")
    ru = sum(max(c, 0) for _, _, s, c in periods if s == "rho")
    rd = sum(min(c, 0) for _, _, s, c in periods if s == "rho")
    return (np.min(lg) + dn > np.log(0.003) and np.max(lg) < np.log(0.6) and np.max(lg) + up < np.log(0.8) and np.min(lrho) + rd > -30
            and np.max(lrho) + ru < -1 and abs(th[4]) < 12 and np.log(0.2) < th[5] < np.log(30) and (len(th) == 6 or np.max(np.abs(th[6:])) < 4))


def negll(th, D, spec, like="follow"):
    if not valid(th, D, spec):
        return 1e12
    v = -float(np.sum(contrib(th, D, spec, like)))
    return v if np.isfinite(v) else 1e12


def fit(D, spec, start, free=None, like="follow"):
    start = np.array(start, float)
    free = list(range(len(start))) if free is None else list(free)

    def f(v):
        th = start.copy()
        th[free] = v
        return negll(th, D, spec, like)

    r = minimize(f, start[free], method="Nelder-Mead", options={"maxfev": 300 * len(free), "xatol": 1e-5, "fatol": 1e-7})
    if len(free) > 2:
        r = minimize(f, r.x, method="BFGS", options={"gtol": 1e-4, "maxiter": 300})
        r = minimize(f, r.x, method="Nelder-Mead", options={"maxfev": 300 * len(free), "xatol": 1e-6, "fatol": 1e-8})
    th = start.copy()
    th[free] = r.x
    return th, r.fun


def sub(D, mask):
    return {k: v[mask] for k, v in D.items()}


def one_factor(th, spec, D, name, like):
    """Model numbers held fixed; a level correction and one coefficient fitted, for each site."""
    D = dict(D)
    D["Z_one"] = np.ones_like(D["t1"])
    sp0 = spec + [("Z", "one", "r")]
    t0, n0 = fit(D, sp0, np.append(th, 0.0), free=[len(th)], like=like)
    out = {}
    for site in SITES:
        sp = sp0 + [("Z", name, site)]
        best = None
        for a0 in (INIT["Z"][site], -INIT["Z"][site]):
            t1, n1 = fit(D, sp, np.append(t0, a0), free=[len(th), len(th) + 1], like=like)
            if best is None or n1 < best[1]:
                best = (t1, n1, sp)
        out[site] = (best[0][-1], 2 * (n0 - best[1]), best[0], best[2])
    return out


def obesity_period(b25, bmax, bcur, amax, age):
    """Ages at which the line through (25, b25), (amax, bmax), (age, bcur) reaches 30 and falls below it."""
    bmax = np.maximum(bmax, np.maximum(b25, bcur))
    amax = np.where(np.isnan(amax), np.where(bcur >= 0.97 * bmax, age, (25 + age) / 2), amax)
    amax = np.clip(amax, 25, age)
    ever = bmax >= 30
    up = 25 + (30 - b25) / np.where(bmax > b25, bmax - b25, 1.0) * (amax - 25)
    on = np.where(b25 >= 30, 20.0, np.where(ever, np.where(amax > 25, up, 25.0), np.inf))
    down = amax + (bmax - 30) / np.where(bmax > bcur, bmax - bcur, 1.0) * (age - amax)
    off = np.where(ever & (bcur < 30), np.where(age > amax, down, age), np.inf)
    return on, np.maximum(off, on)


def selftest() -> int:
    rng = np.random.default_rng(61)
    n = 15000
    smk = rng.random(n) < 0.45
    t0 = rng.uniform(30, 80, n)
    s0 = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf)
    s1 = np.where(smk & (rng.random(n) < 0.5), np.where(smk, s0, 0) + rng.uniform(0, 1, n) * (t0 - np.where(smk, s0, 0)), np.inf)
    ob = rng.random(n) < 0.4
    D = {"male": (rng.random(n) < 0.5).astype(float), "Z_dose": np.abs(rng.normal(0.7, 0.4, n)), "Z_infl": rng.normal(0, 1, n),
         "smk_on": s0, "smk_off": s1, "ob_on": np.where(ob, rng.uniform(20, 60, n), np.inf), "ob_off": np.full(n, np.inf), "t0": t0}
    spec = BASE_A + [("P", "ob", "g")]
    true = np.array([0.4, 0.9, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.35, 0.5, 0.3, 0.25])
    tc = t0 + rng.choice([16.0, 18.0, 20.0], n)
    u = -np.log(rng.random(n))
    t1, e, prev, cum, alive = tc.copy(), np.zeros(n), t0.copy(), np.zeros(n), np.ones(n, bool)
    for k in range(1, 121):
        nxt = t0 + (tc - t0) * k / 120
        new = cumrate(true, D, spec, nxt)
        hit = alive & (new >= u)
        t1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / (new[hit] - cum[hit])
        e[hit] = 1
        alive &= ~hit
        cum, prev = new, nxt
    D["t1"], D["e"] = t1, e
    D17 = {"male": D["male"], "dose": D["Z_dose"], "infl": D["Z_infl"], "s0": s0, "s1": s1, "t0": t0, "t1": t1, "e": e}
    th17 = c17.START.copy()
    th17[[0, 1, 9]] = [0.4, 0.9, 0.35]
    conv = np.array([0.4, 0.9, th17[2], th17[3], th17[6], th17[7], 0.35, th17[4], th17[5]])
    same = abs(np.sum(contrib(conv, D, BASE_A)) - np.sum(c17.contrib(th17, D17))) < 1e-6
    st = np.array([0.4, 0.9, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.3, 0.5, 0.3, 0.1])
    tg, ng = fit(D, spec, st)
    st[-1] = 0.3
    _, nr = fit(D, BASE_A + [("P", "ob", "r")], st)
    # (c) backwards design
    m = 30000
    age = rng.uniform(40, 85, m)
    G = (rng.random(m) < 0.12).astype(float)
    B = {"male": np.zeros(m), "Z_fh": G, "t1": age.copy()}
    tb = np.array([-0.9, 0.0, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.7])
    sb = [("Z", "fh", "r")]
    u = -np.log(rng.random(m))
    grid = np.arange(30.0, 85.5, 0.5)
    Hg = np.column_stack([Hcum(tb, np.full(m, a), B, sb) for a in grid])
    Hage = Hcum(tb, age, B, sb)
    ev = Hage >= u
    idx = np.clip((Hg < u[:, None]).sum(1), 1, len(grid) - 1)
    r_ = np.arange(m)
    adx = grid[idx - 1] + 0.5 * (u - Hg[r_, idx - 1]) / np.maximum(Hg[r_, idx] - Hg[r_, idx - 1], 1e-300)
    B["t1"], B["e"] = np.where(ev, np.minimum(adx, age), age), ev.astype(float)
    t0b, _ = fit(B, [], np.array([-0.5, 0.0, np.log(0.1), np.log(2e-6), 0.0, np.log(3.0)]), free=[0, 2, 3], like="birth")
    fh = one_factor(t0b, [], B, "fh", "birth")
    ok = [same, abs(tg[-1] - 0.25) < 0.12, ng < nr, abs(fh["r"][0] - 0.7) < 0.2]
    print(f"selftest: same likelihood as the E17 code {same} ; obesity period on g {tg[-1]:.3f} (planted 0.250), log-likelihood g minus r {nr - ng:+.1f} "
          f"({int(e.sum())} events) ; backwards design, heredity on r {fh['r'][0]:.3f} (planted 0.700), likelihood ratio {fh['r'][1]:.0f} ({int(ev.sum())} events)")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def rd(d, name, cols):
    return pd.read_sas(d / f"{name}.xpt", format="xport").set_index("SEQN").reindex(columns=cols)


def weight_history(d: Path, waves) -> pd.DataFrame:
    out = []
    for label, suf, *_ in waves:
        w = rd(d, f"WHQ{suf}", ["WHD120", "WHD140", "WHQ150"]).join(rd(d, f"BMX{suf}", ["BMXHT", "BMXBMI"]))
        lb = lambda col: w[col].where((w[col] >= 50) & (w[col] <= 700)) * 0.45359237
        h2 = (w["BMXHT"] / 100) ** 2
        out.append(pd.DataFrame({"b25": lb("WHD120") / h2, "bmax": lb("WHD140") / h2, "amax": w["WHQ150"].where((w["WHQ150"] >= 10) & (w["WHQ150"] <= 85)),
                                 "bcur": w["BMXBMI"]}))
    o = pd.concat(out)
    return o[~o.index.duplicated()]


def part_a(d, rng):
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
    n_before = len(df)
    df = df.join(weight_history(d, WAVES)[["b25", "bmax", "amax"]])
    df = df[(df["age"] >= 27) & df[["b25", "bmax", "bmi"]].notna().all(axis=1)].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    male, age = df["male"].to_numpy(float), df["age"].to_numpy(float)

    def zsex(v):
        z = np.zeros(len(v))
        for s in (0, 1):
            k = male == s
            z[k] = (v[k] - v[k & early].mean()) / v[k & early].std()
        return z

    on, off = obesity_period(df["b25"].to_numpy(float), df["bmax"].to_numpy(float), df["bmi"].to_numpy(float), df["amax"].to_numpy(float), age)
    smoker = (df["dur"] > 0).to_numpy()
    start = df["start"].to_numpy(float)
    known = smoker & ~np.isnan(start)
    ongoing = known & (df["cur"].to_numpy(float) == 1)
    D = {"male": male, "Z_dose": df["dose"].to_numpy(float), "Z_infl": df["infl"].to_numpy(float), "Z_waist": zsex(df["waist"].to_numpy(float)),
         "Z_b25": zsex(df["b25"].to_numpy(float)), "smk_on": np.where(known, start, np.inf),
         "smk_off": np.where(known & ~ongoing, start + 10 * df["dur"].to_numpy(float), np.inf), "ob_on": on, "ob_off": off,
         "t0": age, "t1": age + df["t"].to_numpy(float) / 12, "e": df["cancer"].to_numpy(float), "t": df["t"].to_numpy(float)}
    De, Dl = sub(D, early), sub(D, ~early)
    el, tl = Dl["e"].astype(bool), Dl["t"]
    length = np.where(np.isfinite(on), np.minimum(off, age) - on, 0.0)
    print("\nPART A — A DURATION OF OBESITY IN THE CELL MODEL (death from cancer; fitted on 1999-2004, read on 2005-2014)")
    print(f"  sample of E14-E18: {n_before} ; aged 27 or more with the three weights known: {len(df)}")
    print(f"  fitting waves: {int(early.sum())} adults, {int(De['e'].sum())} cancer deaths ; back-test waves: {int((~early).sum())} adults, {int(Dl['e'].sum())} cancer deaths")
    print(f"  with an obesity period: {100 * np.isfinite(on).mean():.0f} % ; median length among them {np.median(length[np.isfinite(on)]):.0f} years ; "
          f"obese at 25: {100 * (df['b25'] >= 30).mean():.0f} % ; no longer obese at the examination: {100 * np.isfinite(off).mean():.0f} %")
    k3 = De["e"].sum() >= 400 and Dl["e"].sum() >= 400
    st = np.array([np.log(0.168), np.log(0.168 * 1.66), np.log(0.087), np.log(4.43e-6), 1.2, np.log(2.3), 0.227, 0.402, 0.284])
    thB, nB = fit(De, BASE_A, st)
    k2 = abs(np.exp(thB[2]) - 0.087) <= 0.015
    print(f"[{'PASS' if k2 else 'FAIL'}] K2 base model on this sample: g {np.exp(thB[2]):.3f} (0.087 in E17) ; smoking x {np.exp(thB[6]):.2f} on clonal growth ; log-likelihood {-nB:.2f}")
    print(f"[{'PASS' if k3 else 'FAIL'}] K3 at least 400 cancer deaths in each period")
    if not (k2 and k3):
        print("PART A: UNINFORMATIVE")
        return

    def read(th, spec):
        E = cumrate(th, Dl, spec)
        bs = []
        for _ in range(N_BOOT):
            i = rng.integers(0, len(E), len(E))
            bs.append(Dl["e"][i].sum() / E[i].sum())
        return dict(E=E, oe=Dl["e"].sum() / E.sum(), lo=np.percentile(bs, 2.5), hi=np.percentile(bs, 97.5), ll=contrib(th, Dl, spec),
                    c=concordance(np.log(hazard(th, Dl["t0"], Dl, spec)), tl, el))

    kept, fits = [], {}
    for kind, name, label, pred in (("P", "ob", "obesity period", "A1"), ("Z", "b25", "BMI at 25", "A3")):
        res = {}
        for site in SITES:
            th, nl = fit(De, BASE_A + [(kind, name, site)], np.append(thB, INIT[kind][site]))
            res[site] = (2 * (nB - nl), th[-1], th)
            print(f"  {label} on {NAME[site].ljust(13)} a = {th[-1]:+.3f}{' (x %.2f)' % np.exp(th[-1]) if kind == 'P' else ''}, likelihood ratio {res[site][0]:.2f}")
        best = max(res, key=lambda s: res[s][0])
        keep = res[best][0] > 5.73 and res[best][1] > 0
        print(f"{pred} ({label} kept: likelihood ratio above 5.73 on its best site, a > 0): {'CONFIRMED' if keep else 'REFUTED'}")
        if kind == "P":
            lead = (res[best][0] - max(res[s][0] for s in SITES if s != best)) / 2
            v = "not applicable (not kept)" if not keep else ("CONFIRMED" if best == "g" else "REFUTED") + f" (lead {lead:.2f} units, {'decisive' if lead >= 2 else 'not decisive'})"
            print(f"A2 (clonal growth is the best site of the obesity period): {v}")
        if keep:
            kept.append((kind, name, best))
            fits[name] = res[best][2][-1]
    thW, nW = fit(De, BASE_A + [("Z", "waist", "r")], np.append(thB, 0.1))
    print(f"  waist at the examination on initiation (E18), this sample: a = {thW[-1]:+.3f}, likelihood ratio {2 * (nB - nW):.2f}")
    print(f"A4 (waist holds on this sample, likelihood ratio above 3.84): {'CONFIRMED' if 2 * (nB - nW) > 3.84 and thW[-1] > 0 else 'REFUTED'}")
    rB, rW = read(thB, BASE_A), read(thW, BASE_A + [("Z", "waist", "r")])
    print(f"  observed/expected on 2005-2014: base {rB['oe']:.3f} [{rB['lo']:.3f}, {rB['hi']:.3f}] ; base + waist {rW['oe']:.3f} [{rW['lo']:.3f}, {rW['hi']:.3f}]")
    if kept:
        spec = BASE_A + kept
        thK, nK = fit(De, spec, np.concatenate([thB, [fits[n_] for _, n_, _ in kept]]))
        rK = read(thK, spec)
        print(f"  evolved model ({', '.join(f'{n_} on {NAME[s_]}' for _, n_, s_ in kept)}): log-likelihood {-nK:.2f} (base {-nB:.2f}) ; "
              f"observed/expected {rK['oe']:.3f} [{rK['lo']:.3f}, {rK['hi']:.3f}] ; concordance {rK['c']:.4f} (base {rB['c']:.4f}, base + waist {rW['c']:.4f})")
        print(f"A5 (ratio between 0.90 and 1.10, interval contains 1): {'CONFIRMED' if 0.90 <= rK['oe'] <= 1.10 and rK['lo'] <= 1 <= rK['hi'] else 'REFUTED'}")
        dlt = rK["ll"] - rW["ll"]
        bs = [dlt[rng.integers(0, len(dlt), len(dlt))].sum() for _ in range(N_BOOT)]
        lo, hi = np.percentile(bs, [2.5, 97.5])
        print(f"  log-likelihood on 2005-2014, evolved minus base + waist: {dlt.sum():+.2f} [{lo:+.2f}, {hi:+.2f}]")
        print(f"A6 (the evolved model predicts later waves better than base + waist): {'CONFIRMED' if lo > 0 else 'REFUTED'}")
    else:
        print("  nothing is kept: A5, A6 not applicable.")
    print("  base model on 2005-2014 by length of obesity at the examination (observed ; expected, ratio)")
    ll = length[~early]
    for label, mk in (("never obese", ll == 0), ("under 10 years", (ll > 0) & (ll < 10)), ("10 to 25 years", (ll >= 10) & (ll < 25)), ("25 years or more", ll >= 25)):
        print(f"    {label.ljust(18)} {int(Dl['e'][mk].sum()):4d} ; {rB['E'][mk].sum():6.1f}, {Dl['e'][mk].sum() / rB['E'][mk].sum():.2f}")


def part_b(d, rng):
    from mechanistic_model_v2 import years_smoked
    from pooled_risk_factors import WAVES
    parts = []
    for i, (label, suf, *_) in enumerate(WAVES):
        x = rd(d, f"DEMO{suf}", ["RIDAGEYR", "RIAGENDR"]).join(rd(d, f"MCQ{suf}", ["MCQ220", "MCQ230A", "MCQ230B", "MCQ230C", "MCQ230D", "MCQ240U", "MCQ265"]))
        x = x.join(rd(d, f"SMQ{suf}", ["SMQ020", "SMQ040"]))
        x["wave"] = i
        parts.append(x)
    m = pd.concat(parts)
    m = m[~m.index.duplicated()]
    m = m.join(weight_history(d, WAVES)[["b25"]])
    m["dur"] = years_smoked(d, WAVES).reindex(m.index)
    m["start"] = c17.age_started(d, WAVES).reindex(m.index)
    m = m[(m["RIAGENDR"] == 1) & (m["RIDAGEYR"] >= 20) & m["MCQ220"].isin([1, 2])].copy()
    age = m["RIDAGEYR"].to_numpy(float)
    pc = ((m[["MCQ230A", "MCQ230B", "MCQ230C", "MCQ230D"]] == 30).any(axis=1) & (m["MCQ220"] == 1)).to_numpy()
    adx = m["MCQ240U"].where((m["MCQ240U"] >= 20) & (m["MCQ240U"] <= 85)).to_numpy(float)
    smoker = (m["dur"] > 0).to_numpy()
    startv = m["start"].to_numpy(float)
    ok = ~(pc & (np.isnan(adx) | (adx > age))) & m["dur"].notna().to_numpy() & ~(smoker & np.isnan(startv))
    n_all, n_pc = len(m), int(pc.sum())
    m, age, pc, adx, smoker, startv = m[ok], age[ok], pc[ok], adx[ok], smoker[ok], startv[ok]
    ongoing = smoker & m["SMQ040"].isin([1, 2]).to_numpy()
    early = (m["wave"] <= 3).to_numpy()
    b25 = m["b25"].to_numpy(float)
    kb = ~np.isnan(b25) & (age >= 27)
    zb = np.where(kb, (b25 - np.nanmean(b25[kb & early])) / np.nanstd(b25[kb & early]), np.nan)
    fh = m["MCQ265"].to_numpy(float)
    G = np.where(np.isin(fh, [1, 2]) & (age >= 40) & m["wave"].isin([2, 3, 4]).to_numpy(), (fh == 1).astype(float), np.nan)
    D = {"male": np.zeros(len(m)), "smk_on": np.where(smoker, startv, np.inf), "smk_off": np.where(smoker & ~ongoing, startv + m["dur"].to_numpy(float), np.inf),
         "Z_b25": zb, "Z_fh": G, "t1": np.where(pc, np.minimum(adx + 0.5, age + 0.5), age + 0.5), "e": pc.astype(float)}
    De, Dl = sub(D, early), sub(D, ~early)
    print("\nPART B — THE CELL MODEL ON PROSTATE CANCER (told by the man; read backwards from birth; fitted on 1999-2006, read on 2007-2014)")
    print(f"  men aged 20 or more with a known answer: {n_all}, {n_pc} with a prostate cancer ; kept (age at diagnosis and smoking history known): {len(m)}, {int(pc.sum())}")
    print(f"  fitting waves: {int(early.sum())} men, {int(De['e'].sum())} prostate cancers ; later waves: {int((~early).sum())} men, {int(Dl['e'].sum())}")
    if De["e"].sum() < 200:
        print("[FAIL] K3 at least 200 prostate cancers in the fitting waves\nPART B: UNINFORMATIVE")
        return
    print("[PASS] K3 at least 200 prostate cancers in the fitting waves")
    free0 = [0, 2, 3]
    best = None
    for g0, lr0 in ((0.12, -0.9), (0.2, -4.0), (0.3, -8.0)):
        th, nl = fit(De, [], np.array([lr0, 0.0, np.log(g0), np.log(1e-6), 0.0, np.log(3.0)]), free=free0, like="birth")
        if best is None or nl < best[1]:
            best = (th, nl)
    th0, n0 = best
    print(f"  cell numbers for prostate: r = {np.exp(th0[0]):.3g} ; g = {np.exp(th0[2]):.3f} per year (all cancers, death: 0.087) ; rho = {np.exp(th0[3]):.3g} ; "
          f"clone doubling time {np.log(2) / np.exp(th0[2]):.1f} years ; log-likelihood {-n0:.2f}")
    P = 1 - np.exp(-Hcum(th0, Dl["t1"], Dl, []))
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(P), len(P))
        bs.append(Dl["e"][i].sum() / P[i].sum())
    oe, lo, hi = Dl["e"].sum() / P.sum(), *np.percentile(bs, [2.5, 97.5])
    print(f"  men with a prostate cancer in 2007-2014: {int(Dl['e'].sum())} observed, {P.sum():.1f} expected ; ratio {oe:.3f} [{lo:.3f}, {hi:.3f}]")
    print(f"B1 (ratio between 0.80 and 1.25): {'CONFIRMED' if 0.80 <= oe <= 1.25 else 'REFUTED'}")
    ag = Dl["t1"] - 0.5
    for label, mk in (("under 60", ag < 60), ("60 to 69", (ag >= 60) & (ag < 70)), ("70 to 79", (ag >= 70) & (ag < 80)), ("80 or more", ag >= 80)):
        print(f"    examined at {label.ljust(10)} {int(Dl['e'][mk].sum()):4d} observed ; {P[mk].sum():6.1f} expected")
    ths, ns = fit(De, [("P", "smk", "g")], np.append(th0, 0.1), free=free0 + [6], like="birth")
    lrs = 2 * (n0 - ns)
    print(f"  smoking on clonal growth: x {np.exp(ths[6]):.2f} (a = {ths[6]:+.3f}), likelihood ratio {lrs:.2f} (33.45 for death from all cancers)")
    print(f"B2 (negative control: smoking not supported for prostate cancer, likelihood ratio under 3.84): {'CONFIRMED' if lrs < 3.84 else 'REFUTED'}")
    kk = ~np.isnan(De["Z_b25"])
    Db = sub(De, kk)
    thb, nb = fit(Db, [], th0, free=free0, like="birth")
    top = 0.0
    for site in SITES:
        th, nl = fit(Db, [("Z", "b25", site)], np.append(thb, INIT["Z"][site]), free=free0 + [6], like="birth")
        top = max(top, 2 * (nb - nl))
        print(f"  BMI at 25 on {NAME[site].ljust(13)} a = {th[6]:+.3f}, likelihood ratio {2 * (nb - nl):.2f} ({int(kk.sum())} men, {int(Db['e'].sum())} prostate cancers)")
    print(f"B3 (BMI at 25 not supported on any site, under 5.73): {'CONFIRMED' if top < 5.73 else 'REFUTED'}")
    kf = ~np.isnan(D["Z_fh"])
    Df = sub(D, kf)
    print(f"  heredity: {int(kf.sum())} men aged 40 or more asked in 2003-2008, {int(Df['Z_fh'].sum())} with a male relative with prostate cancer ; "
          f"{int(Df['e'].sum())} prostate cancers, {int((Df['e'] * Df['Z_fh']).sum())} of them with a family history")
    out = one_factor(th0, [], Df, "fh", "birth")
    for site in SITES:
        a, lr, th, sp = out[site]
        one = lambda g_: {"male": np.zeros(1), "Z_one": np.ones(1), "Z_fh": np.array([g_])}
        rr = [float(hazard(th, np.array([x]), one(1.0), sp)[0] / hazard(th, np.array([x]), one(0.0), sp)[0]) for x in (55.0, 65.0, 75.0)]
        print(f"    on {NAME[site].ljust(13)} a = {a:+.3f}, likelihood ratio {lr:.2f} ; model rate ratio at 55, 65, 75: {rr[0]:.2f}, {rr[1]:.2f}, {rr[2]:.2f}")
    b4 = out["r"][1] > 3.84 and out["r"][0] > 0
    bs_ = max(SITES, key=lambda s: out[s][1])
    lead = (out[bs_][1] - max(out[s][1] for s in SITES if s != bs_)) / 2
    print(f"B4 (heredity supported on initiation, likelihood ratio above 3.84, a > 0): {'CONFIRMED' if b4 else 'REFUTED'} "
          f"(best site: {NAME[bs_]}, lead {lead:.2f} units, {'decisive' if lead >= 2 else 'not decisive'})")


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
    d = Path(sys.argv[1])
    rng = np.random.default_rng(SEED)
    print("E19 — WEIGHT IN YOUTH AND GREATEST WEIGHT IN THE CELL MODEL; THE CELL MODEL ON PROSTATE CANCER (NHANES 1999-2014; unweighted; rates per year)")
    part_a(d, rng)
    part_b(d, rng)
    return 0


if __name__ == "__main__":
    sys.exit(main())
