#!/usr/bin/env python3
"""E15 — the entry effect modelled, and the back-test redone
(protocol/PREREG-E15-entry-effect.md)

    python3 sim/entry_effect_model.py --selftest
    python3 sim/entry_effect_model.py POOL_DIR > results/entry_effect_model_log.txt

rate = c_sex * (a + theta*D)^(k-1) * (1 + Cd/Cd0)^m * exp(p*I) * g(tau),  g(tau) = 1 - b*exp(-tau/s)
(a, D in decades; tau in years since examination). Fitted on waves 1999-2004; read on 2005-2014. Unweighted.
Death from cancer, all types. Compatibility is not proof. Not a tool for a person.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from autoresearch_income_diet import concordance  # noqa: E402
from mechanistic_model_v2 import RERUN, k2tag  # noqa: E402

SEED, N_BOOT, LAND = 2026, 500, 0.5
GX, GW = np.polynomial.legendre.leggauss(8)
START = np.array([-10.0, -10.0, 5.5, 0.5, 0.3, 0.2, 0.0, np.log(3.0)])      # cf cm k m p theta logit(b) log(s)


def base(th, D):
    return np.where(D["male"] == 1, th[1], th[0]) + th[3] * D["dose"] + th[4] * D["infl"]


def gfun(th, x, D, useg):
    if not useg:
        return 1.0
    return 1 - expit(th[6]) * np.exp(-10 * (x - D["x0"]) / np.exp(th[7]))


def lograte(th, x, D, useg):
    return base(th, D) + (th[2] - 1) * np.log(np.maximum(x + th[5] * D["dur"], 1e-3)) + np.log(np.maximum(gfun(th, x, D, useg), 1e-9))


def cumhaz(th, xa, xb, D, useg):
    xm = np.clip(D["x0"] + 0.5, xa, xb)
    shift, tot = th[5] * D["dur"], np.zeros_like(xa)
    for lo, hi in ((xa, xm), (xm, xb)):
        half, mid = (hi - lo) / 2, (hi + lo) / 2
        for g, w in zip(GX, GW):
            x = mid + half * g
            tot += w * half * np.maximum(x + shift, 1e-3) ** (th[2] - 1) * gfun(th, x, D, useg)
    return np.exp(base(th, D)) * tot


def contrib(th, D, useg):
    return D["e"] * lograte(th, D["x1"], D, useg) - cumhaz(th, D["xs"], D["x1"], D, useg)


def fit(D, useg, start=START):
    free = list(range(8 if useg else 6))

    def f(v):
        th = START.copy()
        th[free] = v
        if not (1.2 < th[2] < 15) or th[5] < -0.9 or abs(th[6]) > 12 or not (np.log(0.2) < th[7] < np.log(30)):
            return 1e12
        return -float(np.sum(contrib(th, D, useg)))

    r = minimize(f, np.array(start, float)[free], method="BFGS", options={"gtol": 1e-4, "maxiter": 400})
    r = minimize(f, r.x, method="Nelder-Mead", options={"maxfev": 600 * len(free), "xatol": 1e-6, "fatol": 1e-8})
    r = minimize(f, r.x, method="BFGS", options={"gtol": 1e-5, "maxiter": 200})
    th = START.copy()
    th[free] = r.x
    n = len(free)
    hs = np.array([1e-3 * max(1.0, abs(v)) if i < 3 else 2e-3 for i, v in zip(free, r.x)])
    H = np.zeros((n, n))
    for i in range(n):
        for j in range(i, n):
            def g(si, sj):
                v = r.x.copy()
                v[i] += si * hs[i]
                v[j] += sj * hs[j]
                return f(v)
            H[i, j] = H[j, i] = (g(1, 1) - g(1, -1) - g(-1, 1) + g(-1, -1)) / (4 * hs[i] * hs[j])
    se = np.full(8, np.nan)
    try:
        cov = np.linalg.inv(H)
        if np.all(np.diag(cov) > 0):
            se[free] = np.sqrt(np.diag(cov))
    except np.linalg.LinAlgError:
        pass
    return th, se, r.fun


def sub(D, mask):
    return {k: v[mask] for k, v in D.items()}


def landmark(D):
    keep = D["x1"] > D["x0"] + LAND
    L = sub(D, keep)
    L["xs"] = L["x0"] + LAND
    return L, keep


def oe_boot(e, E, rng):
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(E), len(E))
        bs.append(e[i].sum() / E[i].sum())
    return e.sum() / E.sum(), *np.percentile(bs, [2.5, 97.5])


def selftest() -> int:
    rng = np.random.default_rng(43)
    n = 60000
    D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n),
         "dur": np.where(rng.random(n) < 0.45, rng.uniform(0.2, 4.0, n), 0.0), "x0": rng.uniform(3, 8, n)}
    D["xs"] = D["x0"]
    true = np.array([-10.3, -9.9, 6.0, 0.8, 0.3, 0.30, np.log(0.5 / 0.5), np.log(3.0)])
    xc = D["x0"] + rng.choice([1.6, 1.8, 2.0], n)
    u = -np.log(rng.random(n))
    x1, e, cum, prev, alive = xc.copy(), np.zeros(n), np.zeros(n), D["x0"].copy(), np.ones(n, bool)
    for s in range(1, 161):
        nxt = D["x0"] + (xc - D["x0"]) * s / 160
        inc = cumhaz(true, prev, nxt, D, True)
        hit = alive & (cum + inc >= u)
        x1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / inc[hit]
        e[hit] = 1
        alive &= ~hit
        cum += inc
        prev = nxt
    D["x1"], D["e"] = x1, e
    th, se, _ = fit(D, True)
    b, s = expit(th[6]), np.exp(th[7])
    L, _ = landmark(D)
    thl, _, _ = fit(L, False)
    ok = [abs(th[2] - 6) < 0.5, abs(th[5] - 0.3) < 0.15, abs(b - 0.5) < 0.15, 1.5 < s < 6, abs(thl[2] - 6) < 0.6, bool(np.all(np.isfinite(se)))]
    print(f"selftest ({int(e.sum())} events): k {th[2]:.2f} (planted 6.00) ; theta {th[5]:.3f} (0.300) ; b {b:.2f} (0.50) ; s {s:.2f} (3.00) ; "
          f"landmark version k {thl[2]:.2f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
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
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]      # the E14 sample
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    x0 = df["age"].to_numpy(float) / 10
    D = {"male": df["male"].to_numpy(float), "dose": df["dose"].to_numpy(float), "infl": df["infl"].to_numpy(float),
         "dur": df["dur"].to_numpy(float), "x0": x0, "xs": x0.copy(), "x1": x0 + df["t"].to_numpy(float) / 120,
         "e": df["cancer"].to_numpy(float), "t": df["t"].to_numpy(float)}
    De, Dl = sub(D, early), sub(D, ~early)
    counts = (int(early.sum()), int((~early).sum()), int(De["e"].sum()), int(Dl["e"].sum()))
    print("E15 — THE ENTRY EFFECT MODELLED, AND THE BACK-TEST REDONE (NHANES 1999-2014, deaths to 2019; unweighted)")
    print("  rate = c_sex * (a + theta*D)^(k-1) * (1 + Cd/Cd0)^m * exp(p*I) * g(tau) ; g(tau) = 1 - b*exp(-tau/s)")
    print("\nCONTROLS")
    k2 = counts == (11126, 19413, 551, 457)
    print(f"[{k2tag(k2)}] K2 same sample as E14: {counts[0]} and {counts[1]} adults, {counts[2]} and {counts[3]} cancer deaths (11126, 19413, 551, 457)")
    if not (k2 or RERUN):
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    th, se, nll = fit(De, True)
    b, s = expit(th[6]), np.exp(th[7])
    blo, bhi = expit(th[6] - 1.96 * se[6]), expit(th[6] + 1.96 * se[6])
    slo, shi = np.exp(th[7] - 1.96 * se[7]), np.exp(th[7] + 1.96 * se[7])
    tlo, thi = th[5] - 1.96 * se[5], th[5] + 1.96 * se[5]
    print("\nTHE MODEL WITH AN ENTRY EFFECT (fitted on 1999-2004 only)")
    print(f"  k = {th[2]:.2f} ; m (cadmium) = {th[3]:.3f} ; p (inflammation) = {th[4]:.3f} ; theta (years smoked) = {th[5]:.3f} [{tlo:.3f}, {thi:.3f}] ; "
          f"men/women {np.exp(th[1] - th[0]):.2f}")
    print(f"  b (share of cancer deaths missing on the day of examination) = {b:.2f} [{blo:.2f}, {bhi:.2f}] ; "
          f"s (years over which the deficit fades) = {s:.1f} [{slo:.1f}, {shi:.1f}] ; minus log-likelihood {nll:.2f}")
    print(f"  g at 1, 2, 5, 10 years: " + " ; ".join(f"{1 - b * np.exp(-u / s):.2f}" for u in (1, 2, 5, 10)))
    c1 = np.isfinite(se[6]) and blo > 0.02
    print("C1 (b above 0, lower bound above 0): " + ("UNINFORMATIVE (curvature not computable)" if not np.isfinite(se[6])
                                                     else ("CONFIRMED" if c1 else "REFUTED (lower bound at 0.02 or below)")))
    print("C5 (theta above 0, lower bound above 0): " + ("UNINFORMATIVE (curvature not computable)" if not np.isfinite(se[5])
                                                         else ("CONFIRMED" if tlo > 0 else "REFUTED")))

    print("\nBACK-TEST ON 2005-2014")
    E = cumhaz(th, Dl["xs"], Dl["x1"], Dl, True)
    oe, lo, hi = oe_boot(Dl["e"], E, rng)
    print(f"  cancer deaths observed {int(Dl['e'].sum())}, expected {E.sum():.1f} : ratio {oe:.3f} [{lo:.3f}, {hi:.3f}]")
    c2 = 0.90 <= oe <= 1.10 and lo <= 1 <= hi
    print(f"C2 (ratio between 0.90 and 1.10, interval contains 1): {'CONFIRMED' if c2 else 'REFUTED'}")
    fu = Dl["x1"] - Dl["x0"]
    c3, cells = True, []
    for lab, a, bb in (("0-2 years", 0, .2), ("2-5", .2, .5), ("more than 5", .5, 9)):
        xa, xb = np.clip(Dl["x0"] + a, Dl["x0"], Dl["x1"]), np.clip(Dl["x0"] + bb, Dl["x0"], Dl["x1"])
        Ec = cumhaz(th, xa, xb, Dl, True).sum()
        o = (Dl["e"] * (fu >= a) * (fu < bb)).sum()
        cells.append(f"{lab}: {int(o)}/{Ec:.1f} = {o / Ec:.2f}")
        if Ec >= 20 and not (0.7 <= o / Ec <= 1.4):
            c3 = False
    print("  by time since examination: " + " ; ".join(cells))
    print(f"C3 (each cell with at least 20 expected between 0.7 and 1.4): {'CONFIRMED' if c3 else 'REFUTED'}")
    score = base(th, Dl) + (th[2] - 1) * np.log(Dl["x0"] + th[5] * Dl["dur"])
    print(f"  concordance on 2005-2014: {concordance(score, Dl['t'], Dl['e'].astype(bool)):.4f}")

    print("\nLANDMARK VERSION (no g; follow-up counted from five years after examination, fit and back-test alike)")
    Le, _ = landmark(De)
    Ll, _ = landmark(Dl)
    thl, sel, _ = fit(Le, False)
    print(f"  fitting waves: {len(Le['e'])} adults alive at five years, {int(Le['e'].sum())} cancer deaths ; "
          f"back-test waves: {len(Ll['e'])} adults, {int(Ll['e'].sum())} cancer deaths")
    print(f"  k = {thl[2]:.2f} ; m = {thl[3]:.3f} ; p = {thl[4]:.3f} ; theta = {thl[5]:.3f} [{thl[5] - 1.96 * sel[5]:.3f}, {thl[5] + 1.96 * sel[5]:.3f}]")
    if Ll["e"].sum() >= 150:
        El = cumhaz(thl, Ll["xs"], Ll["x1"], Ll, False)
        oel, lol, hil = oe_boot(Ll["e"], El, rng)
        print(f"  cancer deaths observed {int(Ll['e'].sum())}, expected {El.sum():.1f} : ratio {oel:.3f} [{lol:.3f}, {hil:.3f}]")
        print(f"C4 (interval contains 1): {'CONFIRMED' if lol <= 1 <= hil else 'REFUTED'}")
    else:
        print("C4: UNINFORMATIVE (fewer than 150 cancer deaths after the landmark)")
    c6 = 4 <= th[2] <= 8 and 4 <= thl[2] <= 8
    print(f"C6 (k between 4 and 8 in both versions): {'CONFIRMED' if c6 else 'REFUTED'} ({th[2]:.2f}, {thl[2]:.2f})")

    print("\n" + "=" * 78)
    if c2 and c3:
        print("VERDICT: with an entry effect learnt on the early waves, the biological model is calibrated on the later ones")
    else:
        print("VERDICT: the entry effect does not account for the over-prediction; something else differs between the periods")
    return 0


if __name__ == "__main__":
    sys.exit(main())
