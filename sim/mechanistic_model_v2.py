#!/usr/bin/env python3
"""E14 — the decline over the years, and the biological model continued
(protocol/PREREG-E14-secular-decline-model-v2.md)

    python3 sim/mechanistic_model_v2.py --selftest
    python3 sim/mechanistic_model_v2.py POOL_DIR > results/mechanistic_model_v2_log.txt

rate(a) = c_sex * (a + theta*D)^(k-1) * (1 + Cd/Cd0)^m * exp(p*I + q*M)
          * exp(-delta*(year - 2010)) * h^[first two years after examination]      (a, D in decades)
Nested models M0..M4 fitted on waves 1999-2004; read on waves 2005-2014. Unweighted.
The outcome is death from cancer, all types. Compatibility is not proof. Not a tool for a person.
"""
from __future__ import annotations

import os
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parent))
from autoresearch_income_diet import concordance  # noqa: E402

SEED, N_BOOT = 2026, 500
NAMES = ["cf", "cm", "k", "m", "p", "delta", "logh", "theta", "q"]
FREE = {"M0": [0, 1, 2, 3, 4], "M1": [0, 1, 2, 3, 4, 5], "M2": [0, 1, 2, 3, 4, 5, 6],
        "M3": [0, 1, 2, 3, 4, 5, 6, 7], "M4": [0, 1, 2, 3, 4, 5, 6, 7, 8]}
GX, GW = np.polynomial.legendre.leggauss(8)
ENTRY = 0.2                                     # two years, in decades


RERUN = os.environ.get("ELENCHUS_ZERO_FIX") == "1"      # corrected rerun, protocol/PREREG-E21-zero-fix-rerun.md


def k2tag(ok):
    return "PASS" if ok else ("NOT COMPARED (corrected rerun)" if RERUN else "FAIL")


def base(th, D):
    """Part of the log rate that does not change with age."""
    cf, cm, k, m, p, delta, logh, theta, q = th
    return np.where(D["male"] == 1, cm, cf) + m * D["dose"] + p * D["infl"] + q * D["met"] - delta * (D["y0"] - 10 * D["x0"] - 2010)


def lograte(th, x, D, eta=None):
    """log rate at age x (array broadcast over people; D = dict of person arrays)."""
    k, delta, logh, theta = th[2], th[5], th[6], th[7]
    eta = base(th, D) if eta is None else eta
    return eta + (k - 1) * np.log(np.maximum(x + theta * D["dur"], 1e-3)) - 10 * delta * x + logh * ((x - D["x0"]) < ENTRY)


def cumhaz(th, xa, xb, D):
    """Integral of the rate from xa to xb for each person (split at the end of the entry period)."""
    k, delta, logh, theta = th[2], th[5], th[6], th[7]
    eta = np.exp(base(th, D))
    xs = np.clip(D["x0"] + ENTRY, xa, xb)
    shift = theta * D["dur"]
    tot = np.zeros_like(xa)
    for lo, hi, f in ((xa, xs, np.exp(logh)), (xs, xb, 1.0)):
        half, mid = (hi - lo) / 2, (hi + lo) / 2
        acc = np.zeros_like(xa)
        for g, w in zip(GX, GW):
            x = mid + half * g
            acc += w * np.maximum(x + shift, 1e-3) ** (k - 1) * np.exp(-10 * delta * x)
        tot += f * half * acc
    return eta * tot


def contrib(th, D):
    """Per-person log-likelihood contribution."""
    xe = np.where((D["x1"] - D["x0"]) < ENTRY, D["x1"] - 1e-9, D["x1"])
    return D["e"] * lograte(th, xe, D) - cumhaz(th, D["x0"], D["x1"], D)


def fit(D, free, start):
    free = list(free)

    def f(v):
        th = np.zeros(9)
        th[2] = 6.0
        th[free] = v
        if not (1.2 < th[2] < 15) or th[7] < -0.9 or abs(th[5]) > 0.5:
            return 1e12
        return -float(np.sum(contrib(th, D)))

    best = None
    for k0 in ((start[2],) if start is not None else (4.0, 6.0, 8.0)):
        s = np.array([-10.0, -10.0, k0, 0.3, 0.2, 0.0, 0.0, 0.0, 0.0]) if start is None else np.array(start, float)
        r = minimize(f, s[free], method="BFGS", options={"gtol": 1e-4, "maxiter": 400})
        r = minimize(f, r.x, method="Nelder-Mead", options={"maxfev": 600 * len(free), "xatol": 1e-6, "fatol": 1e-8})
        r = minimize(f, r.x, method="BFGS", options={"gtol": 1e-5, "maxiter": 200})
        if best is None or r.fun < best.fun:
            best = r
    th = np.zeros(9)
    th[2] = 6.0
    th[free] = best.x
    # numerical curvature
    n = len(free)
    hs = np.array([1e-3 * max(1.0, abs(v)) if i < 3 else 2e-3 for i, v in zip(free, best.x)])
    H = np.zeros((n, n))
    for i in range(n):
        for j in range(i, n):
            def g(si, sj):
                v = best.x.copy()
                v[i] += si * hs[i]
                v[j] += sj * hs[j]
                return f(v)
            H[i, j] = H[j, i] = (g(1, 1) - g(1, -1) - g(-1, 1) + g(-1, -1)) / (4 * hs[i] * hs[j])
    se = np.full(9, np.nan)
    try:
        cov = np.linalg.inv(H)
        if np.all(np.diag(cov) > 0):
            se[free] = np.sqrt(np.diag(cov))
    except np.linalg.LinAlgError:
        pass
    return th, se, best.fun


def sub(D, mask):
    return {k: v[mask] for k, v in D.items()}


def ci(th, se, i):
    return th[i] - 1.96 * se[i], th[i] + 1.96 * se[i]


def selftest() -> int:
    rng = np.random.default_rng(41)
    n = 60000
    D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n),
         "met": rng.normal(0, 1, n), "dur": np.where(rng.random(n) < 0.45, rng.uniform(0.2, 4.0, n), 0.0),
         "x0": rng.uniform(3, 8, n), "y0": rng.choice([2000.0, 2002.0, 2004.0], n)}
    true = np.array([-10.6, -10.2, 6.0, 0.8, 0.3, 0.015, -0.3, 0.30, 0.15])
    xc = D["x0"] + (2020 - D["y0"]) / 10
    steps = 160
    u = -np.log(rng.random(n))
    x1, e = xc.copy(), np.zeros(n)
    cum, prev = np.zeros(n), D["x0"].copy()
    alive = np.ones(n, bool)
    for s in range(1, steps + 1):
        nxt = D["x0"] + (xc - D["x0"]) * s / steps
        inc = cumhaz(true, prev, nxt, D)
        hit = alive & (cum + inc >= u)
        x1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / inc[hit]
        e[hit] = 1
        alive &= ~hit
        cum += inc
        prev = nxt
    D["x1"], D["e"] = x1, e
    th, se, _ = fit(D, FREE["M4"], np.array([-10.0, -10.0, 5.0, 0.3, 0.2, 0.0, 0.0, 0.0, 0.0]))
    tol = {"k": 0.5, "m": 0.1, "p": 0.1, "delta": 0.010, "theta": 0.15, "q": 0.1}
    ok = []
    out = []
    for nm, t in tol.items():
        i = NAMES.index(nm)
        ok.append(abs(th[i] - true[i]) < t)
        out.append(f"{nm} {th[i]:.3f} (planted {true[i]:.3f})")
    E = cumhaz(th, D["x0"], D["x1"], D).sum()
    ok += [abs(e.sum() / E - 1) < 0.02, bool(np.all(np.isfinite(se)))]
    print(f"selftest ({int(e.sum())} events): " + " ; ".join(out) + f" ; h {np.exp(th[6]):.2f} (planted {np.exp(true[6]):.2f}) ; observed/expected {e.sum() / E:.3f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def years_smoked(d: Path, waves) -> pd.Series:
    out = []
    for label, suf, *_ in waves:
        s = pd.read_sas(d / f"SMQ{suf}.xpt", format="xport").set_index("SEQN").reindex(
            columns=["SMQ020", "SMD030", "SMQ040", "SMQ050Q", "SMQ050U", "SMD055"])
        a = pd.read_sas(d / f"DEMO{suf}.xpt", format="xport").set_index("SEQN")["RIDAGEYR"].reindex(s.index)
        start = s["SMD030"].where((s["SMD030"] >= 5) & (s["SMD030"] <= 85))
        stop = s["SMD055"].where((s["SMD055"] >= 5) & (s["SMD055"] <= 85))
        q = s["SMQ050Q"].where(s["SMQ050Q"] < 1000)
        since = q * s["SMQ050U"].map({1: 1 / 365, 2: 1 / 52, 3: 1 / 12, 4: 1.0})
        since = since.where(s["SMQ050Q"] != 66666, 50.0)
        dur = pd.Series(np.nan, index=s.index)
        cur = (s["SMQ020"] == 1) & s["SMQ040"].isin([1, 2])
        frm = (s["SMQ020"] == 1) & (s["SMQ040"] == 3)
        dur[cur] = (a - start)[cur]
        dur[frm] = (stop - start).fillna(a - since - start)[frm]
        zero = (s["SMD030"].abs() < 1e-6) if RERUN else (s["SMD030"] == 0)     # the files store 0 as about 5e-79: the equality never holds (E21)
        dur[(s["SMQ020"] == 1) & zero] = 0.0          # never smoked regularly
        dur[s["SMQ020"] == 2] = 0.0
        out.append(dur.clip(lower=0))
    return pd.concat(out)


def oe_boot(e, E, rng):
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(E), len(E))
        bs.append(e[i].sum() / E[i].sum())
    return e.sum() / E.sum(), *np.percentile(bs, [2.5, 97.5])


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
    import mechanistic_backtest as e13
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
    df["y0"] = df["wave"].str[:4].astype(float) + 1.0
    need13 = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t"]
    s13 = df[~df[need13].isna().any(axis=1).to_numpy()]

    print("E14 — THE DECLINE OVER THE YEARS, AND THE BIOLOGICAL MODEL CONTINUED (NHANES 1999-2014, deaths to 2019; unweighted)")
    print("  rate(a) = c_sex * (a + theta*D)^(k-1) * (1 + Cd/Cd0)^m * exp(p*I + q*M) * exp(-delta*(year - 2010)) * h^[first two years]")

    print("\nCONTROLS")
    e13_early = s13["wave"].isin(waves[:3]).to_numpy()
    a0, a1 = s13["age"].to_numpy(float) / 10, s13["age"].to_numpy(float) / 10 + s13["t"].to_numpy(float) / 120
    ee, mm, dd, ii = s13["cancer"].to_numpy(float), s13["male"].to_numpy(float), s13["dose"].to_numpy(float), s13["infl"].to_numpy(float)
    r = e13.fit(a0[e13_early], a1[e13_early], ee[e13_early], mm[e13_early], dd[e13_early], ii[e13_early])
    E13, _ = e13.expected(r.x, a0[~e13_early], a1[~e13_early], mm[~e13_early], dd[~e13_early], ii[~e13_early])
    oe13 = ee[~e13_early].sum() / E13.sum()
    k2 = f"{r.x[2]:.2f}" == "5.72" and f"{oe13:.3f}" == "0.908"
    print(f"[{k2tag(k2)}] K2 M0 on the E13 sample reproduces E13: k {r.x[2]:.2f} (5.72), observed/expected {oe13:.3f} (0.908)")
    df = df[~df[need13 + ["dur", "met"]].isna().any(axis=1).to_numpy()].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    late = ~early
    x0 = df["age"].to_numpy(float) / 10
    D = {"male": df["male"].to_numpy(float), "dose": df["dose"].to_numpy(float), "infl": df["infl"].to_numpy(float),
         "met": df["met"].to_numpy(float), "dur": df["dur"].to_numpy(float), "x0": x0,
         "x1": x0 + df["t"].to_numpy(float) / 120, "y0": df["y0"].to_numpy(float), "e": df["cancer"].to_numpy(float)}
    De, Dl = sub(D, early), sub(D, late)
    k3 = De["e"].sum() >= 400 and Dl["e"].sum() >= 400
    print(f"[{'PASS' if k3 else 'FAIL'}] K3 common sample (years smoked and metabolic index known): fitting waves {int(early.sum())} adults, "
          f"{int(De['e'].sum())} cancer deaths ; back-test waves {int(late.sum())} adults, {int(Dl['e'].sum())} cancer deaths (each needs >= 400)")
    if not ((k2 or RERUN) and k3):
        print("\nVERDICT: UNINFORMATIVE")
        return 1
    smk = De["dur"] > 0
    print(f"  years smoked among ever-regular smokers of the fitting waves: median {10 * np.median(De['dur'][smk]):.0f} "
          f"({100 * smk.mean():.0f} % of adults)")

    # ---------- nested fits on the early waves ----------
    fits, start = {}, None
    for name in ("M0", "M1", "M2", "M3", "M4"):
        th, se, nll = fit(De, FREE[name], start)
        fits[name] = (th, se, nll)
        start = th
    print("\nNESTED MODELS FITTED ON 1999-2004 ONLY, READ ON 2005-2014")
    print("  model  k      m      p      delta/yr  h      theta  q      -logL(fit)  obs/exp 2005-2014        logL per person (2005-2014)  concordance")
    tl, el = df["t"].to_numpy(float)[late], Dl["e"].astype(bool)
    res = {}
    for name, (th, se, nll) in fits.items():
        E = cumhaz(th, Dl["x0"], Dl["x1"], Dl)
        oe, lo, hi = oe_boot(Dl["e"], E, rng)
        ll = contrib(th, Dl)
        score = lograte(th, Dl["x0"], Dl) - th[6]
        cc = concordance(score, tl, el)
        res[name] = dict(E=E, oe=oe, lo=lo, hi=hi, ll=ll, score=score, c=cc)
        print(f"  {name}     {th[2]:.2f}   {th[3]:.3f}  {th[4]:.3f}  {th[5]:+.4f}   {np.exp(th[6]):.2f}   {th[7]:.3f}  {th[8]:.3f}  {nll:.2f}     "
              f"{oe:.3f} [{lo:.3f}, {hi:.3f}]   {ll.mean():+.5f}                    {cc:.4f}")

    def verdict(val, lo, hi, cond_conf, cond_ref=None):
        if not (np.isfinite(lo) and np.isfinite(hi)):
            return "UNINFORMATIVE (curvature not computable)"
        return "CONFIRMED" if cond_conf else "REFUTED"

    print("\nPART A — THE DECLINE")
    th2, se2, _ = fits["M2"]
    lo, hi = ci(th2, se2, 5)
    print(f"  delta in M2 (1999-2004 fit): {100 * th2[5]:+.2f} % a year [{100 * lo:+.2f}, {100 * hi:+.2f}]")
    if np.isfinite(lo):
        print("A1 (delta above 0, lower bound above 0): " + ("CONFIRMED" if lo > 0 else ("REFUTED (interval below 0)" if hi < 0 else "UNINFORMATIVE (interval includes 0)")))
    else:
        print("A1: UNINFORMATIVE (curvature not computable)")
    lo, hi = ci(th2, se2, 6)
    print(f"  entry effect h in M2: {np.exp(th2[6]):.2f} [{np.exp(lo):.2f}, {np.exp(hi):.2f}] (rate in the first two years after examination, against later)")
    print("A2 (h below 1, upper bound below 1): " + verdict(0, lo, hi, np.exp(hi) < 1))
    a3 = abs(res["M2"]["oe"] - 1) < abs(res["M0"]["oe"] - 1) and res["M2"]["lo"] <= 1 <= res["M2"]["hi"]
    print(f"  observed/expected on 2005-2014: M0 {res['M0']['oe']:.3f} ; M1 (calendar only) {res['M1']['oe']:.3f} ; M2 (calendar and entry) {res['M2']['oe']:.3f} "
          f"[{res['M2']['lo']:.3f}, {res['M2']['hi']:.3f}]")
    print(f"A3 (M2 closer to 1 than M0, interval contains 1): {'CONFIRMED' if a3 else 'REFUTED'}")
    tha, sea, _ = fit(D, FREE["M2"], fits["M2"][0])
    lo, hi = ci(tha, sea, 5)
    print(f"  all eight waves together (description): delta {100 * tha[5]:+.2f} % a year [{100 * lo:+.2f}, {100 * hi:+.2f}] ; "
          f"h {np.exp(tha[6]):.2f} [{np.exp(ci(tha, sea, 6)[0]):.2f}, {np.exp(ci(tha, sea, 6)[1]):.2f}] ; k {tha[2]:.2f}")
    print("A4 (all waves: delta above 0, lower bound above 0): " + verdict(0, lo, hi, lo > 0))
    print("A5 (all waves: delta between 0.5 % and 3 % a year): " + ("CONFIRMED" if 0.005 <= tha[5] <= 0.03 else "REFUTED"))
    th0 = fits["M0"][0]
    y_end = D["y0"] + 10 * (D["x1"] - D["x0"])
    cells = []
    for lab, c0, c1 in (("to 2009", 1990, 2010), ("2010-2014", 2010, 2015), ("2015-2019", 2015, 2021)):
        xa = np.clip(D["x0"] + (c0 - D["y0"]) / 10, D["x0"], D["x1"])
        xb = np.clip(D["x0"] + (c1 - D["y0"]) / 10, D["x0"], D["x1"])
        E = cumhaz(th0, xa, xb, D).sum()
        o = (D["e"] * (y_end >= c0) * (y_end < c1)).sum()
        cells.append(f"{lab}: {int(o)}/{E:.1f} = {o / E:.2f}")
    print("  M0, observed/expected by calendar period, all waves: " + " ; ".join(cells))
    cells = []
    fu = D["x1"] - D["x0"]
    for lab, c0, c1 in (("0-2 years", 0, .2), ("2-5", .2, .5), ("5-10", .5, 1.0), ("more than 10", 1.0, 9)):
        xa, xb = np.clip(D["x0"] + c0, D["x0"], D["x1"]), np.clip(D["x0"] + c1, D["x0"], D["x1"])
        E = cumhaz(th0, xa, xb, D).sum()
        o = (D["e"] * (fu >= c0) * (fu < c1)).sum()
        cells.append(f"{lab}: {int(o)}/{E:.1f} = {o / E:.2f}")
    print("  M0, observed/expected by time since examination, all waves: " + " ; ".join(cells))
    print("  (M0 is fitted on 1999-2004, so its overall ratio there is 1 by construction; the pattern across cells is what is read)")

    print("\nPART B — THE MODEL CONTINUED")

    def gain(a, b):
        dlt = res[a]["ll"] - res[b]["ll"]
        bs = [dlt[rng.integers(0, len(dlt), len(dlt))].sum() for _ in range(N_BOOT)]
        return dlt.sum(), *np.percentile(bs, [2.5, 97.5])

    th3, se3, _ = fits["M3"]
    lo, hi = ci(th3, se3, 7)
    print(f"  theta in M3: {th3[7]:.3f} [{lo:.3f}, {hi:.3f}] (years of effective age per year smoked) ; cadmium exponent m falls from {th2[3]:.3f} to {th3[3]:.3f}")
    print("B1 (theta above 0, lower bound above 0): " + verdict(0, lo, hi, lo > 0))
    g, lo, hi = gain("M3", "M2")
    print(f"  log-likelihood on 2005-2014, M3 minus M2: {g:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    print(f"B2 (M3 predicts later waves better than M2): {'CONFIRMED' if lo > 0 else 'REFUTED'}")
    th4, se4, _ = fits["M4"]
    lo, hi = ci(th4, se4, 8)
    print(f"  q in M4: {th4[8]:.3f} [{lo:.3f}, {hi:.3f}] (per unit of the metabolic index)")
    print("B3 (q above 0, lower bound above 0): " + verdict(0, lo, hi, lo > 0))
    g, lo, hi = gain("M4", "M3")
    print(f"  log-likelihood on 2005-2014, M4 minus M3: {g:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    print(f"B4 (M4 predicts later waves better than M3): {'CONFIRMED' if lo > 0 else 'REFUTED'}")
    X = np.column_stack([df[["age", "age2", "male"]].to_numpy(float), D["dose"], D["infl"], D["dur"], D["met"]])
    sF = e13.cox_scores(X[early], df["t"].to_numpy(float)[early], De["e"].astype(bool), X[late])
    cF = concordance(sF, tl, el)
    d40, dF4 = [], []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(tl), len(tl))
        c4 = concordance(res["M4"]["score"][i], tl[i], el[i])
        d40.append(c4 - concordance(res["M0"]["score"][i], tl[i], el[i]))
        dF4.append(concordance(sF[i], tl[i], el[i]) - c4)
    lo, hi = np.percentile(d40, [2.5, 97.5])
    print(f"  concordance on 2005-2014: M0 {res['M0']['c']:.4f} ; M3 {res['M3']['c']:.4f} ; M4 {res['M4']['c']:.4f} ; free model on the same inputs {cF:.4f}")
    print(f"  M4 minus M0: {res['M4']['c'] - res['M0']['c']:+.4f} [{lo:+.4f}, {hi:+.4f}]")
    print(f"B5 (M4 ranks better than M0): {'CONFIRMED' if lo > 0 else 'REFUTED'}")
    lo, hi = np.percentile(dF4, [2.5, 97.5])
    print(f"  free (same inputs) minus M4: {cF - res['M4']['c']:+.4f} [{lo:+.4f}, {hi:+.4f}]")
    print(f"B6 (the biological form costs nothing): {'CONFIRMED' if hi < 0.010 else 'REFUTED'}")
    E, risk = res["M4"]["E"], res["M4"]["score"]
    edges = np.quantile(risk, [0, .2, .4, .6, .8, 1])
    b7, cells = True, []
    for i in range(5):
        mk = (risk >= edges[i]) & ((risk < edges[i + 1]) if i < 4 else (risk <= edges[i + 1]))
        ro = el[mk].sum() / E[mk].sum()
        cells.append(f"{int(el[mk].sum())}/{E[mk].sum():.1f} = {ro:.2f}")
        if E[mk].sum() >= 20 and not (0.7 <= ro <= 1.4):
            b7 = False
    print(f"  M4, observed/expected on 2005-2014: {res['M4']['oe']:.3f} [{res['M4']['lo']:.3f}, {res['M4']['hi']:.3f}] ; by fifth of predicted risk: " + " ; ".join(cells))
    print(f"B7 (each fifth with at least 20 expected between 0.7 and 1.4): {'CONFIRMED' if b7 else 'REFUTED'}")

    print("\nPERTURBATIONS OF THE FITTED MODEL M4 (tier X: model output, not a measured effect)")
    k, theta, q, delta = th4[2], th4[7], th4[8], th4[5]
    print(f"    30 years smoked, at age 60 (effective age {60 + 30 * theta:.0f}): rate x {((6 + 3 * theta) / 6) ** (k - 1):.2f}, before the cadmium term")
    qm = np.quantile(Dl["met"], [0.1, 0.9])
    print(f"    metabolic index, 90th against 10th percentile: rate x {np.exp(q * (qm[1] - qm[0])):.2f}")
    print(f"    ten calendar years later, at equal age and exposures: rate x {np.exp(-10 * delta):.2f}")
    print(f"    first two years after examination against later: rate x {np.exp(th4[6]):.2f}")

    print("\n" + "=" * 78)
    v = ["the over-prediction of E13 is accounted for by calendar time and time since examination, learnt on the early waves alone" if a3
         else "the over-prediction of E13 is not accounted for by calendar time and time since examination learnt on the early waves"]
    print("VERDICT: " + v[0] + " ; for the added biological terms see B2 and B4")
    return 0


if __name__ == "__main__":
    sys.exit(main())
