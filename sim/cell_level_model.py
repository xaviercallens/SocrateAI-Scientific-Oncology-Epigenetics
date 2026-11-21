#!/usr/bin/env python3
"""E17 — a model written at the level of the cell: two-stage clonal expansion
(protocol/PREREG-E17-cell-level-model.md)

    python3 sim/cell_level_model.py --selftest
    python3 sim/cell_level_model.py POOL_DIR > results/cell_level_model_log.txt

Normal cells are initiated (r = X/alpha), initiated clones grow (g per year), a cell of the clone becomes
malignant (rho = alpha*mu), death follows after a fixed lag. With p, q = (-g -/+ sqrt(g^2 + 4 rho))/2 and
dz/ds = -(z-p)(z-q), z(T) = 0, the cumulative hazard is H(T) = integral of r(s) * (-z(s)) ds, closed form on
each period of life (before smoking, smoking, after). While smoking one cell property is multiplied.
Unweighted. Death from cancer, all types. Compatibility is not proof. Not a tool for a person.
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
from autoresearch_income_diet import concordance  # noqa: E402
from mechanistic_model_v2 import RERUN, k2tag  # noqa: E402

SEED, N_BOOT, LAG, EPS = 2026, 500, 5.0, 0.01
GX, GW = np.polynomial.legendre.leggauss(8)
#                 lr_f  lr_m  ln g          ln rho        m    p    lb   ln s         e1   e2   e3
START = np.array([-0.9, -0.5, np.log(0.12), np.log(1e-6), 0.5, 0.3, 0.0, np.log(3.0), 0.0, 0.0, 0.0])
BASE = list(range(8))
MODELS = {"C0": [], "C1": [8], "C2": [9], "C3": [10], "C4": [8, 9]}
SITE = {8: "initiation", 9: "promotion", 10: "conversion"}


def roots(g, rho):
    d = np.sqrt(g * g + 4 * rho)
    return (-g - d) / 2, (-g + d) / 2


def piece(z, L, p, q):
    """One period of length L read backwards from end value z: integral of (-z) and the value at its start."""
    c = q - p
    we = (z - p) / (z - q)
    w = we * np.exp(-c * L)
    return -p * L + np.log((1 - w) / (1 - we)), (p - q * w) / (1 - w)


def Hcum(th, T, D, lag=LAG):
    """Cumulative hazard at age T (years), without sex and covariates."""
    g, rho = np.exp(th[2]), np.exp(th[3])
    p0, q0 = roots(g, rho)
    ps, qs = roots(g * np.exp(th[9]), rho * np.exp(th[10]))
    Tl = np.maximum(T - lag, 0.0)
    a = np.minimum(D["s0"], Tl)
    b = np.maximum(np.minimum(D["s1"], Tl), a)
    i3, z = piece(np.zeros_like(Tl), Tl - b, p0, q0)
    i2, z = piece(z, b - a, ps, qs)
    i1, z = piece(z, a, p0, q0)
    return i3 + i1 + np.exp(th[8]) * i2


def eta(th, D):
    return np.where(D["male"] == 1, th[1], th[0]) + th[4] * D["dose"] + th[5] * D["infl"]


def hazard(th, T, D, lag=LAG):
    """Rate at age T, without the entry effect."""
    return np.exp(eta(th, D)) * (Hcum(th, T + EPS, D, lag) - Hcum(th, T - EPS, D, lag)) / (2 * EPS)


def cumrate(th, D, t1=None, lag=LAG):
    """Expected deaths between the examination and t1, with the entry effect g(tau) = 1 - b exp(-tau/s)."""
    t0 = D["t0"]
    t1 = D["t1"] if t1 is None else t1
    b, s = expit(th[6]), np.exp(th[7])
    F = t1 - t0
    H0 = Hcum(th, t0, D, lag)
    dH = Hcum(th, t1, D, lag) - H0
    J = dH * np.exp(-F / s)
    c1, c2 = np.minimum(1.0, F), np.minimum(5.0, F)
    for lo, hi in ((0 * F, c1), (c1, c2), (c2, F)):
        half, mid = (hi - lo) / 2, (hi + lo) / 2
        for x, w in zip(GX, GW):
            tau = mid + half * x
            J += w * half * (Hcum(th, t0 + tau, D, lag) - H0) * np.exp(-tau / s) / s
    return np.exp(eta(th, D)) * (dH - b * J)


def contrib(th, D, lag=LAG):
    gt = 1 - expit(th[6]) * np.exp(-(D["t1"] - D["t0"]) / np.exp(th[7]))
    return D["e"] * np.log(np.maximum(hazard(th, D["t1"], D, lag) * gt, 1e-300)) - cumrate(th, D, lag=lag)


def fit(D, free, starts, lag=LAG):
    free = BASE + list(free)

    def f(v):
        th = START.copy()
        th[free] = v
        g, gs = np.exp(th[2]), np.exp(th[2] + th[9])
        if (not (0.005 < g < 0.6) or not (0.005 < gs < 0.8) or not (-30 < th[3] < -1) or not (-30 < th[3] + th[10] < -1)
                or abs(th[6]) > 12 or not (np.log(0.2) < th[7] < np.log(30)) or np.max(np.abs(th[8:])) > 4):
            return 1e12
        v = -float(np.sum(contrib(th, D, lag)))
        return v if np.isfinite(v) else 1e12

    best = None
    for s0 in starts:
        r = minimize(f, np.array(s0, float)[free], method="Nelder-Mead", options={"maxfev": 300 * len(free), "xatol": 1e-5, "fatol": 1e-7})
        r = minimize(f, r.x, method="BFGS", options={"gtol": 1e-4, "maxiter": 300})
        r = minimize(f, r.x, method="Nelder-Mead", options={"maxfev": 300 * len(free), "xatol": 1e-6, "fatol": 1e-8})
        if best is None or r.fun < best.fun:
            best = r
    th = START.copy()
    th[free] = best.x
    return th, best.fun


def starts_for(base, free):
    """Starting points: from a fitted smaller model, and from a slower-growing clone."""
    out = []
    for g in (None, 0.08):
        s = np.array(base, float).copy()
        if g is not None:
            shift = 65 * (np.exp(s[2]) - g) + np.log(g / np.exp(s[2]))
            s[2] = np.log(g)
            s[0] += shift
            s[1] += shift
        for i in free:
            s[i] = 0.2
        out.append(s)
    return out


def sub(D, mask):
    return {k: v[mask] for k, v in D.items()}


def selftest() -> int:
    from scipy.integrate import solve_ivp
    ok = []
    th = START.copy()
    th[[8, 9, 10]] = [0.3, 0.4, 0.2]
    one = {"s0": np.array([18.0]), "s1": np.array([45.0])}
    g, rho = np.exp(th[2]), np.exp(th[3])
    per = [(70 - LAG - 45, roots(g, rho), 1.0), (45 - 18, roots(g * np.exp(0.4), rho * np.exp(0.2)), np.exp(0.3)), (18.0, roots(g, rho), 1.0)]
    z, tot = 0.0, 0.0
    for L, (p, q), r in per:
        s = solve_ivp(lambda u, y: [(y[0] - p) * (y[0] - q), -r * y[0]], (0, L), [z, 0.0], rtol=1e-11, atol=1e-14)
        z, tot = s.y[0, -1], tot + s.y[1, -1]
    closed = float(Hcum(th, np.array([70.0]), one)[0])
    ok.append(abs(closed / tot - 1) < 1e-6)
    print(f"selftest (a): closed form {closed:.9e} ; differential equation {tot:.9e} ; relative error {abs(closed / tot - 1):.1e}")

    rng = np.random.default_rng(53)
    n = 40000
    smk = rng.random(n) < 0.45
    t0 = rng.uniform(30, 80, n)
    s0 = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf)
    quit_ = smk & (rng.random(n) < 0.5)
    s1 = np.where(quit_, s0 + rng.uniform(0, 1, n) * (t0 - s0), np.inf)
    D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n),
         "s0": s0, "s1": s1, "t0": t0}
    true = START.copy()
    true[[0, 1, 9]] = [0.4, 0.9, 0.35]
    tc = t0 + rng.choice([16.0, 18.0, 20.0], n)
    u = -np.log(rng.random(n))
    t1, e, prev, cum, alive = tc.copy(), np.zeros(n), t0.copy(), np.zeros(n), np.ones(n, bool)
    for k in range(1, 121):
        nxt = t0 + (tc - t0) * k / 120
        new = cumrate(true, D, nxt)
        hit = alive & (new >= u)
        t1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / (new[hit] - cum[hit])
        e[hit] = 1
        alive &= ~hit
        cum, prev = new, nxt
    D["t1"], D["e"] = t1, e
    res = {}
    for name in ("C1", "C2", "C3"):
        res[name] = fit(D, MODELS[name], starts_for(START, MODELS[name])[:1])
    th2 = res["C2"][0]
    ok += [abs(np.exp(th2[2]) - 0.12) < 0.03, abs(th2[9] - 0.35) < 0.3, res["C2"][1] < res["C1"][1], res["C2"][1] < res["C3"][1]]
    print(f"selftest (b) ({int(e.sum())} events): g {np.exp(th2[2]):.3f} (planted 0.120) ; e2 {th2[9]:.3f} (0.350) ; "
          f"log-likelihood C2 minus C1 {res['C1'][1] - res['C2'][1]:+.1f}, C2 minus C3 {res['C3'][1] - res['C2'][1]:+.1f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def age_started(d: Path, waves) -> pd.Series:
    out = []
    for label, suf, *_ in waves:
        s = pd.read_sas(d / f"SMQ{suf}.xpt", format="xport").set_index("SEQN").reindex(columns=["SMD030"])
        out.append(s["SMD030"].where((s["SMD030"] >= 5) & (s["SMD030"] <= 85)))
    return pd.concat(out)


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
    import mechanistic_model_v4 as m4
    from mechanistic_model_v2 import years_smoked
    from mediators_and_ml import build
    from pooled_risk_factors import WAVES
    d = Path(sys.argv[1])
    df = build(d)
    rng = np.random.default_rng(SEED)
    waves = [w[0] for w in WAVES]
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    early = df["wave"].isin(waves[:3]).to_numpy()
    cd = np.exp(df["lcd"])
    cd0 = float(np.nanmedian(cd[early & df["never"].to_numpy(bool)]))
    df["dose"] = np.log1p(cd / cd0)

    def zmean(cols):
        z = []
        for c, sign in cols:
            v = df[c].to_numpy(float)
            z.append(sign * (v - np.nanmean(v[early])) / np.nanstd(v[early]))
        return np.mean(z, 0)

    df["infl"] = zmean((("lwbc", 1), ("rdw", 1), ("alb", -1)))
    df["met"] = zmean((("waist", 1), ("lggt", 1), ("a1c", 1)))
    df["dur"] = years_smoked(d, WAVES).reindex(df.index) / 10
    df["cpd"] = m4.cigs_per_day(d, WAVES).reindex(df.index)
    df["start"] = age_started(d, WAVES).reindex(df.index)
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]      # the E14-E16 sample
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    smoker = (df["dur"] > 0).to_numpy()
    med = float(np.nanmedian(df["cpd"].to_numpy(float)[early & smoker]))
    cpd = df["cpd"].fillna(med).to_numpy(float)
    age = df["age"].to_numpy(float)
    x0 = age / 10
    D4 = {"male": df["male"].to_numpy(float), "dose": df["dose"].to_numpy(float), "infl": df["infl"].to_numpy(float),
          "dur": df["dur"].to_numpy(float), "cur": df["cur"].to_numpy(float), "c20": np.where(smoker, cpd / 20, 1.0),
          "x0": x0, "x1": x0 + df["t"].to_numpy(float) / 120, "e": df["cancer"].to_numpy(float), "t": df["t"].to_numpy(float)}
    start = df["start"].to_numpy(float)
    unknown = smoker & np.isnan(start)
    ongoing = smoker & (df["cur"].to_numpy(float) == 1)
    s0 = np.where(smoker & ~unknown, start, np.inf)
    s1 = np.where(smoker & ~unknown & ~ongoing, start + 10 * df["dur"].to_numpy(float), np.inf)
    D = {"male": D4["male"], "dose": D4["dose"], "infl": D4["infl"], "s0": s0, "s1": s1, "t0": age,
         "t1": age + df["t"].to_numpy(float) / 12, "e": D4["e"], "t": D4["t"]}
    De, Dl, De4, Dl4 = sub(D, early), sub(D, ~early), sub(D4, early), sub(D4, ~early)
    el, tl = Dl["e"].astype(bool), Dl["t"]
    print("E17 — A MODEL WRITTEN AT THE LEVEL OF THE CELL: TWO-STAGE CLONAL EXPANSION (NHANES 1999-2014, deaths to 2019; unweighted)")
    print("  initiation r, net clonal growth g per year, malignant conversion rho ; death 5 years after the first malignant cell ;")
    print("  life in three periods (before, during, after smoking) ; sex, cadmium, inflammation multiply the rate ; entry effect as in v3")
    print(f"  fitting waves 1999-2004: {int(early.sum())} adults, {int(De['e'].sum())} cancer deaths ; back-test waves 2005-2014: "
          f"{int((~early).sum())} adults, {int(Dl['e'].sum())} cancer deaths")
    print(f"  ever-regular smokers {int(smoker.sum())} ; still smoking at the examination {int(ongoing.sum())}")

    print("\nCONTROLS")
    th3, _ = m4.fit(De4, m4.V3, [m4.START])
    s4 = th3.copy()
    s4[9] = 0.3
    th4, n4 = m4.fit(De4, m4.V3 + [9], [s4])
    E4 = m4.cumhaz(th4, Dl4["x0"], Dl4["x1"], Dl4)
    oe4 = Dl["e"].sum() / E4.sum()
    k2 = f"{th4[2]:.2f}" == "5.65" and f"{th4[5]:.3f}" == "0.273" and f"{oe4:.3f}" == "0.961"
    print(f"[{k2tag(k2)}] K2 v4 reproduces E16: k {th4[2]:.2f} (5.65), theta {th4[5]:.3f} (0.273), observed/expected {oe4:.3f} (0.961)")
    k3 = unknown.sum() <= 0.02 * smoker.sum()
    print(f"[{'PASS' if k3 else 'FAIL'}] K3 smokers with unknown age at starting: {int(unknown.sum())} of {int(smoker.sum())} (treated as never smokers by the cell model)")
    if not ((k2 or RERUN) and k3):
        print("\nVERDICT: UNINFORMATIVE")
        return 1
    ll4 = m4.contrib(th4, Dl4)
    sc4 = np.log(m4.parts(th4, Dl4["x0"], Dl4)[0])

    print("\nWHICH CELL PROPERTY DOES SMOKING MOVE (fitted on 1999-2004)")
    fits = {"C0": fit(De, [], starts_for(START, []))}
    for name in ("C1", "C2", "C3", "C4"):
        base = fits["C2"][0] if name == "C4" else fits["C0"][0]
        fits[name] = fit(De, MODELS[name], starts_for(base, [i for i in MODELS[name] if base[i] == 0]))
    n0 = fits["C0"][1]
    th0 = fits["C0"][0]
    print(f"  C0 no effect of smoking on cells: log-likelihood {-n0:.2f} ; g {np.exp(th0[2]):.3f} per year")
    for name in ("C1", "C2", "C3"):
        th, nl = fits[name]
        i = MODELS[name][0]
        print(f"  {name} {SITE[i].ljust(10)} x {np.exp(th[i]):.2f} while smoking (e = {th[i]:+.3f}) ; log-likelihood {-nl:.2f} ; likelihood ratio against C0 {2 * (n0 - nl):.2f}")
    th2, n2 = fits["C2"]
    s1ok = 2 * (n0 - n2) > 3.84 and th2[9] > 0
    print(f"S1 (promotion supported: likelihood ratio above 3.84, e2 > 0): {'CONFIRMED' if s1ok else 'REFUTED'}")
    lead = min(fits["C1"][1], fits["C3"][1]) - n2
    print(f"  promotion leads the better of the other two by {lead:+.2f} units of log-likelihood ({'decisive' if lead >= 2 else 'not decisive'})")
    print(f"S2 (promotion has the highest likelihood of the three): {'CONFIRMED' if lead > 0 else 'REFUTED'}")
    th4c, n4c = fits["C4"]
    lr43 = 2 * (n2 - n4c)
    s3ok = lr43 > 3.84 and th4c[8] > 0
    print(f"  C4 promotion + initiation: initiation x {np.exp(th4c[8]):.2f}, promotion x {np.exp(th4c[9]):.2f} ; likelihood ratio against C2 {lr43:.2f}")
    print(f"S3 (initiation adds to promotion): {'CONFIRMED' if s3ok else 'REFUTED'}")
    if s1ok:
        pick = "C4" if s3ok else "C2"
    else:
        pick = min(("C1", "C2", "C3"), key=lambda k: fits[k][1])
        if 2 * (n0 - fits[pick][1]) <= 3.84:
            pick = "C0"
    thS, nS = fits[pick]

    print(f"\nTHE CELL MODEL KEPT: {pick}")
    g, rho = np.exp(thS[2]), np.exp(thS[3])
    print(f"  r (women) = {np.exp(thS[0]):.3g} ; men/women {np.exp(thS[1] - thS[0]):.2f} ; g = {g:.3f} per year ; rho = {rho:.3g} ; m = {thS[4]:.3f} ; "
          f"p = {thS[5]:.3f} ; b = {expit(thS[6]):.2f} ; s = {np.exp(thS[7]):.1f} years")
    ES = cumrate(thS, Dl)
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(ES), len(ES))
        bs.append(Dl["e"][i].sum() / ES[i].sum())
    oeS, lo, hi = Dl["e"].sum() / ES.sum(), *np.percentile(bs, [2.5, 97.5])
    print(f"  observed/expected on 2005-2014: cell model {oeS:.3f} [{lo:.3f}, {hi:.3f}] ({int(Dl['e'].sum())} observed, {ES.sum():.1f} expected) ; v4 {oe4:.3f}")
    s4ok = 0.90 <= oeS <= 1.10 and lo <= 1 <= hi
    print(f"S4 (ratio between 0.90 and 1.10, interval contains 1): {'CONFIRMED' if s4ok else 'REFUTED'}")
    dlt = contrib(thS, Dl) - ll4
    bs = [dlt[rng.integers(0, len(dlt), len(dlt))].sum() for _ in range(N_BOOT)]
    glo, ghi = np.percentile(bs, [2.5, 97.5])
    s5ok = glo > 0
    print(f"  log-likelihood on 2005-2014, cell model minus v4: {dlt.sum():+.2f} [{glo:+.2f}, {ghi:+.2f}] ; on 1999-2004 (same number of fitted numbers: "
          f"{len(BASE) + len(MODELS[pick])} against 9): {-nS + n4:+.2f}")
    print(f"S5 (the cell model predicts later waves better than v4): {'CONFIRMED' if s5ok else 'REFUTED'}")
    scS = np.log(hazard(thS, Dl["t0"], Dl))
    cS, c4 = concordance(scS, tl, el), concordance(sc4, tl, el)
    dc = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(tl), len(tl))
        dc.append(concordance(scS[i], tl[i], el[i]) - concordance(sc4[i], tl[i], el[i]))
    clo, chi = np.percentile(dc, [2.5, 97.5])
    print(f"  concordance on 2005-2014: cell model {cS:.4f} ; v4 {c4:.4f} ; difference {cS - c4:+.4f} [{clo:+.4f}, {chi:+.4f}]")
    print(f"S6 (the cell-level form costs nothing for ranking): {'CONFIRMED' if clo > -0.005 else 'REFUTED'}")

    print("\nBY SMOKING HISTORY, 2005-2014 (observed ; expected by the cell model, ratio ; expected by v4, ratio)")
    sm = np.isfinite(Dl["s0"])
    since = Dl["t0"] - Dl["s1"]
    v4smoker = Dl4["dur"] > 0
    groups = [("never smokers", ~v4smoker), ("current smokers", v4smoker & (Dl4["cur"] == 1)),
              ("stopped under 10 years", sm & np.isfinite(since) & (since < 10)),
              ("stopped 10 to 25 years", sm & (since >= 10) & (since < 25)),
              ("stopped 25 years or more", sm & np.isfinite(since) & (since >= 25))]
    s7 = []
    for label, mk in groups:
        o, a, b4 = Dl["e"][mk].sum(), ES[mk].sum(), E4[mk].sum()
        print(f"    {label.ljust(26)} {int(o):4d} ; {a:6.1f}, {o / a:.2f} ; {b4:6.1f}, {o / b4:.2f}")
        if label.startswith("stopped") and a >= 20:
            s7.append(0.75 <= o / a <= 1.33)
    print(f"S7 (former smokers by time since stopping, each ratio between 0.75 and 1.33): "
          f"{'UNINFORMATIVE' if not s7 else 'CONFIRMED' if all(s7) else 'REFUTED'}")

    print("\nMODEL OUTPUT (tier X: numbers fitted to ages at death, not measured in cells)")
    gs = g * np.exp(thS[9])
    print(f"    doubling time of an initiated clone: {np.log(2) / g:.1f} years without smoking ; {np.log(2) / gs:.1f} years while smoking")
    one = lambda a, b: {"s0": np.array([a]), "s1": np.array([b]), "male": np.zeros(1), "dose": np.zeros(1), "infl": np.zeros(1)}
    never = one(np.inf, np.inf)
    h60 = float(hazard(thS, np.array([60.0]), never)[0])
    k, th_ = th4[2], th4[5]
    for label, stop, yrs in (("still smoking", np.inf, 4.2), ("stopped at 50", 50.0, 3.2), ("stopped at 40", 40.0, 2.2)):
        ratio = float(hazard(thS, np.array([60.0]), one(18.0, stop))[0]) / h60
        print(f"    at 60, smoked from 18, {label}: rate x {ratio:.2f} against a never smoker (v4, 20 cigarettes a day: x {((6 + th_ * yrs) / 6) ** (k - 1):.2f})")
    hz = lambda a: float(hazard(thS, np.array([a]), never)[0])
    print(f"    never smoker, rate at 65 against 55: cell model x {hz(65) / hz(55):.2f}, v4 x {(6.5 / 5.5) ** (k - 1):.2f} ; "
          f"at 85 against 75: cell model x {hz(85) / hz(75):.2f}, v4 x {(8.5 / 7.5) ** (k - 1):.2f}")

    print("\nSENSITIVITY OF THE KEPT MODEL (refitted on 1999-2004 ; log-likelihood there ; observed/expected on 2005-2014)")
    print(f"    as registered (lag 5 years, current smokers go on): {-nS:.2f} ; {oeS:.3f}")
    for lag in (0.0, 10.0):
        th, nl = fit(De, MODELS[pick], [thS], lag=lag)
        print(f"    lag {lag:.0f} years: {-nl:.2f} ; {Dl['e'].sum() / cumrate(th, Dl, lag=lag).sum():.3f}")
    Ds, Dls = dict(De), dict(Dl)
    Ds["s1"], Dls["s1"] = np.minimum(De["s1"], np.where(np.isfinite(De["s0"]), De["t0"], np.inf)), np.minimum(Dl["s1"], np.where(np.isfinite(Dl["s0"]), Dl["t0"], np.inf))
    th, nl = fit(Ds, MODELS[pick], [thS])
    print(f"    current smokers assumed to stop at the examination: {-nl:.2f} ; {Dl['e'].sum() / cumrate(th, Dls).sum():.3f}")

    print("\n" + "=" * 78)
    if s4ok and s5ok:
        print("VERDICT: the cell-level model predicts the later waves better than the event-count model")
    elif s4ok:
        print("VERDICT: the cell-level model is compatible with the data and predicts no better; kept beside v4 as a second reading")
    else:
        print("VERDICT: the cell-level model is worse calibrated; v4 stays alone")
    return 0


if __name__ == "__main__":
    sys.exit(main())
