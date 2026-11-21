#!/usr/bin/env python3
"""E16 — four biological ideas added to the model by a fixed rule
(protocol/PREREG-E16-biological-model-v4.md)

    python3 sim/mechanistic_model_v4.py --selftest
    python3 sim/mechanistic_model_v4.py POOL_DIR > results/mechanistic_model_v4_log.txt

h(a)  = c_sex * (a + theta*D*(c/20)^gamma)^(k_sex-1) * (1 + Cd/Cd0)^m * exp(p*I + r*current)
rate  = h(a) * g(tau) / (1 + v*H(a)),  g(tau) = 1 - b*exp(-tau/s),  H = cumulated h since birth
Each idea (r, gamma, k_men - k_women, v) is kept if its likelihood ratio on waves 1999-2004 passes; read on 2005-2014.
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

SEED, N_BOOT = 2026, 500
GX, GW = np.polynomial.legendre.leggauss(8)
#                 cf     cm     k    m    p    theta lb   ls           r    gam  dk   v
START = np.array([-10.0, -10.0, 5.5, 0.5, 0.3, 0.2, 0.0, np.log(3.0), 0.0, 0.0, 0.0, 0.0])
V3 = list(range(8))
IDEAS = [("tobacco also acts late (r)", 8, 3.84), ("intensity (gamma)", 9, 3.84),
         ("age curve by sex (k men minus k women)", 10, 3.84), ("unobserved susceptibility (v)", 11, 2.71)]


def parts(th, x, D):
    """h (without g) and H at age x."""
    eta = np.where(D["male"] == 1, th[1], th[0]) + th[3] * D["dose"] + th[4] * D["infl"] + th[8] * D["cur"]
    kk = th[2] + th[10] * D["male"]
    shift = th[5] * D["dur"] * D["c20"] ** th[9]
    eff = np.maximum(x + shift, 1e-3)
    h = np.exp(eta) * eff ** (kk - 1)
    H = np.exp(eta) * (eff ** kk - np.maximum(shift, 0) ** kk) / kk
    return h, H


def rate(th, x, D):
    h, H = parts(th, x, D)
    g = 1 - expit(th[6]) * np.exp(-10 * (x - D["x0"]) / np.exp(th[7]))
    return h * g / (1 + th[11] * H)


def cumhaz(th, xa, xb, D):
    xm = np.clip(D["x0"] + 0.5, xa, xb)
    tot = np.zeros_like(xa)
    for lo, hi in ((xa, xm), (xm, xb)):
        half, mid = (hi - lo) / 2, (hi + lo) / 2
        for g, w in zip(GX, GW):
            tot += w * half * rate(th, mid + half * g, D)
    return tot


def contrib(th, D):
    return D["e"] * np.log(np.maximum(rate(th, D["x1"], D), 1e-300)) - cumhaz(th, D["x0"], D["x1"], D)


def fit(D, free, start):
    free = list(free)

    def f(v):
        th = START.copy()
        th[free] = v
        if (not (1.2 < th[2] < 15) or not (1.2 < th[2] + th[10] < 15) or th[5] < -0.9 * 0 or abs(th[6]) > 12
                or not (np.log(0.2) < th[7] < np.log(30)) or th[11] < 0 or th[11] > 200 or abs(th[9]) > 5 or th[5] < 0):
            return 1e12
        return -float(np.sum(contrib(th, D)))

    best = None
    for s0 in start:
        r = minimize(f, np.array(s0, float)[free], method="Nelder-Mead", options={"maxfev": 500 * len(free), "xatol": 1e-5, "fatol": 1e-7})
        r = minimize(f, r.x, method="BFGS", options={"gtol": 1e-4, "maxiter": 300})
        r = minimize(f, r.x, method="Nelder-Mead", options={"maxfev": 500 * len(free), "xatol": 1e-6, "fatol": 1e-8})
        if best is None or r.fun < best.fun:
            best = r
    th = START.copy()
    th[free] = best.x
    return th, best.fun


def with_start(th, idx):
    """Starting points for a model that frees parameter idx from th."""
    out = []
    for val in {8: (0.2,), 9: (0.3,), 10: (0.3, -0.3), 11: (0.5, 5.0)}[idx]:
        s = th.copy()
        s[idx] = val
        out.append(s)
    return out


def sub(D, mask):
    return {k: v[mask] for k, v in D.items()}


def selftest() -> int:
    rng = np.random.default_rng(47)
    n = 60000
    smk = rng.random(n) < 0.45
    D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n),
         "dur": np.where(smk, rng.uniform(0.2, 4.0, n), 0.0), "cur": (smk & (rng.random(n) < 0.5)).astype(float),
         "c20": np.where(smk, np.exp(rng.normal(-0.3, 0.7, n)), 1.0), "x0": rng.uniform(3, 8, n)}
    true = np.array([-9.9, -10.3, 5.8, 0.8, 0.3, 0.30, 0.0, np.log(3.0), 0.4, 0.5, 0.5, 3.0])
    xc = D["x0"] + rng.choice([1.6, 1.8, 2.0], n)
    u = -np.log(rng.random(n))
    x1, e, cum, prev, alive = xc.copy(), np.zeros(n), np.zeros(n), D["x0"].copy(), np.ones(n, bool)
    for s in range(1, 161):
        nxt = D["x0"] + (xc - D["x0"]) * s / 160
        inc = cumhaz(true, prev, nxt, D)
        hit = alive & (cum + inc >= u)
        x1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / inc[hit]
        e[hit] = 1
        alive &= ~hit
        cum += inc
        prev = nxt
    D["x1"], D["e"] = x1, e
    s0 = START.copy()
    s0[[8, 9, 10, 11]] = [0.2, 0.3, 0.3, 1.0]
    th, _ = fit(D, range(12), [s0])
    th0, n0 = fit(D, V3, [START])
    thr, nr = fit(D, V3 + [8], with_start(th0, 8))
    ok = [abs(th[8] - 0.4) < 0.15, abs(th[9] - 0.5) < 0.25, abs(th[10] - 0.5) < 0.5, 1.0 < th[11] < 9.0, 2 * (n0 - nr) > 3.84]
    print(f"selftest ({int(e.sum())} events): r {th[8]:.3f} (planted 0.400) ; gamma {th[9]:.3f} (0.500) ; k men minus women {th[10]:.3f} (0.500) ; "
          f"v {th[11]:.2f} (3.00) ; likelihood ratio for r alone {2 * (n0 - nr):.1f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def cigs_per_day(d: Path, waves) -> pd.Series:
    out = []
    for label, suf, *_ in waves:
        s = pd.read_sas(d / f"SMQ{suf}.xpt", format="xport").set_index("SEQN").reindex(columns=["SMQ020", "SMQ040", "SMD057", "SMD070", "SMD650"])
        ok = lambda c: s[c].where((s[c] >= 1) & (s[c] <= 200))
        cur = (s["SMQ020"] == 1) & s["SMQ040"].isin([1, 2])
        frm = (s["SMQ020"] == 1) & (s["SMQ040"] == 3)
        c = pd.Series(np.nan, index=s.index)
        c[cur] = ok("SMD650").fillna(ok("SMD070"))[cur]
        c[frm] = ok("SMD057")[frm]
        out.append(c)
    return pd.concat(out)


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
    import mechanistic_backtest as e13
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
    df["cpd"] = cigs_per_day(d, WAVES).reindex(df.index)
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]      # the E14/E15 sample
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    smoker = (df["dur"] > 0).to_numpy()
    med = float(np.nanmedian(df["cpd"].to_numpy(float)[early & smoker]))
    miss = smoker & df["cpd"].isna().to_numpy()
    cpd = df["cpd"].fillna(med).to_numpy(float)
    x0 = df["age"].to_numpy(float) / 10
    D = {"male": df["male"].to_numpy(float), "dose": df["dose"].to_numpy(float), "infl": df["infl"].to_numpy(float),
         "dur": df["dur"].to_numpy(float), "cur": df["cur"].to_numpy(float), "c20": np.where(smoker, cpd / 20, 1.0),
         "x0": x0, "x1": x0 + df["t"].to_numpy(float) / 120, "e": df["cancer"].to_numpy(float), "t": df["t"].to_numpy(float)}
    De, Dl = sub(D, early), sub(D, ~early)
    el, tl = Dl["e"].astype(bool), Dl["t"]
    print("E16 — FOUR BIOLOGICAL IDEAS ADDED TO THE MODEL BY A FIXED RULE (NHANES 1999-2014, deaths to 2019; unweighted)")
    print("  h(a) = c_sex * (a + theta*D*(c/20)^gamma)^(k_sex-1) * (1 + Cd/Cd0)^m * exp(p*I + r*current) ; rate = h * g(tau) / (1 + v*H)")
    print(f"  fitting waves 1999-2004: {int(early.sum())} adults, {int(De['e'].sum())} cancer deaths ; back-test waves 2005-2014: "
          f"{int((~early).sum())} adults, {int(Dl['e'].sum())} cancer deaths")
    print(f"  cigarettes per day among ever-regular smokers: median {med:.0f} ; missing and set to the median: {100 * miss[smoker].mean():.0f} %")

    def read(th):
        E = cumhaz(th, Dl["x0"], Dl["x1"], Dl)
        bs = []
        for _ in range(N_BOOT):
            i = rng.integers(0, len(E), len(E))
            bs.append(Dl["e"][i].sum() / E[i].sum())
        h, _ = parts(th, Dl["x0"], Dl)
        return dict(oe=Dl["e"].sum() / E.sum(), lo=np.percentile(bs, 2.5), hi=np.percentile(bs, 97.5), ll=contrib(th, Dl),
                    c=concordance(np.log(h), tl, el), score=np.log(h))

    def gain(a, b):
        dlt = a["ll"] - b["ll"]
        bs = [dlt[rng.integers(0, len(dlt), len(dlt))].sum() for _ in range(N_BOOT)]
        return dlt.sum(), *np.percentile(bs, [2.5, 97.5])

    print("\nCONTROLS")
    th3, n3 = fit(De, V3, [START])
    r3 = read(th3)
    k2 = f"{th3[2]:.2f}" == "5.66" and f"{th3[5]:.3f}" == "0.250" and f"{r3['oe']:.3f}" == "0.948"
    print(f"[{k2tag(k2)}] K2 v3 reproduces E15: k {th3[2]:.2f} (5.66), theta {th3[5]:.3f} (0.250), observed/expected {r3['oe']:.3f} (0.948)")
    if not (k2 or RERUN):
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nEACH IDEA ADDED ALONE TO v3 (fitted on 1999-2004; the last column is read on 2005-2014)")
    kept = []
    for n, (label, idx, bar) in enumerate(IDEAS, 1):
        th, nl = fit(De, V3 + [idx], with_start(th3, idx))
        lr = 2 * (n3 - nl)
        sign = th[idx] > 0
        keep = lr > bar and sign
        g, lo, hi = gain(read(th), r3)
        print(f"  {label.ljust(40)} estimate {th[idx]:+.3f} ; likelihood ratio {lr:.2f} (bar {bar}) ; expected sign {'yes' if sign else 'no'} ; "
              f"held-out log-likelihood against v3 {g:+.2f} [{lo:+.2f}, {hi:+.2f}]")
        print(f"R{n} ({label} kept by the rule): {'CONFIRMED' if keep else 'REFUTED (not kept)'}")
        if keep:
            kept.append(idx)

    print("\nTHE EVOLVED MODEL v4")
    if not kept:
        print("  no idea is kept: v4 = v3. R5, R6, R7: not applicable.")
        print("\n" + "=" * 78)
        print("VERDICT: none of the four ideas passes the rule on the early waves; v3 stays the reference")
        return 0
    s4 = th3.copy()
    for idx in kept:
        s4[idx] = {8: 0.2, 9: 0.3, 10: 0.3, 11: 1.0}[idx]
    th4, n4 = fit(De, V3 + kept, [s4])
    r4 = read(th4)
    names = {8: "r", 9: "gamma", 10: "k men minus k women", 11: "v"}
    print("  kept: " + ", ".join(f"{names[i]} = {th4[i]:+.3f}" for i in kept))
    print(f"  k (women) = {th4[2]:.2f} ; m = {th4[3]:.3f} ; p = {th4[4]:.3f} ; theta = {th4[5]:.3f} ; b = {expit(th4[6]):.2f} ; s = {np.exp(th4[7]):.1f} years ; "
          f"likelihood ratio against v3 {2 * (n3 - n4):.2f} on {len(kept)} added numbers")
    print(f"  observed/expected on 2005-2014: v3 {r3['oe']:.3f} [{r3['lo']:.3f}, {r3['hi']:.3f}] ; v4 {r4['oe']:.3f} [{r4['lo']:.3f}, {r4['hi']:.3f}]")
    r5 = 0.90 <= r4["oe"] <= 1.10 and r4["lo"] <= 1 <= r4["hi"]
    print(f"R5 (v4 ratio between 0.90 and 1.10, interval contains 1): {'CONFIRMED' if r5 else 'REFUTED'}")
    g, lo, hi = gain(r4, r3)
    r6 = lo > 0
    print(f"  log-likelihood on 2005-2014, v4 minus v3: {g:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    print(f"R6 (v4 predicts later waves better than v3): {'CONFIRMED' if r6 else 'REFUTED'}")
    X = np.column_stack([df[["age", "age2", "male"]].to_numpy(float), D["dose"], D["infl"], D["dur"], D["cur"], np.log(D["c20"])])
    sF = e13.cox_scores(X[early], df["t"].to_numpy(float)[early], De["e"].astype(bool), X[~early])
    cF = concordance(sF, tl, el)
    dF, d43 = [], []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(tl), len(tl))
        c4 = concordance(r4["score"][i], tl[i], el[i])
        dF.append(concordance(sF[i], tl[i], el[i]) - c4)
        d43.append(c4 - concordance(r3["score"][i], tl[i], el[i]))
    print(f"  concordance on 2005-2014: v3 {r3['c']:.4f} ; v4 {r4['c']:.4f} (v4 minus v3 {r4['c'] - r3['c']:+.4f} [{np.percentile(d43, 2.5):+.4f}, {np.percentile(d43, 97.5):+.4f}]) ; "
          f"free model on the same inputs {cF:.4f} (free minus v4 {cF - r4['c']:+.4f} [{np.percentile(dF, 2.5):+.4f}, {np.percentile(dF, 97.5):+.4f}])")
    print(f"R7 (the biological form costs nothing): {'CONFIRMED' if np.percentile(dF, 97.5) < 0.010 else 'REFUTED'}")

    print("\nPERTURBATIONS OF v4 (tier X: model output, not a measured effect)")
    if 8 in kept:
        print(f"    stopping smoking removes the late factor: rate x {np.exp(-th4[8]):.2f} at once in the model (the added biological time stays)")
    if 10 in kept:
        print(f"    age exponent: women {th4[2]:.2f}, men {th4[2] + th4[10]:.2f} ; ten more years from 55 to 65: women x {(6.5 / 5.5) ** (th4[2] - 1):.2f}, "
              f"men x {(6.5 / 5.5) ** (th4[2] + th4[10] - 1):.2f}")
    if 9 in kept:
        print(f"    40 cigarettes a day against 10, same years smoked: added time x {4 ** th4[9]:.2f}")
    if 11 in kept:
        print(f"    susceptibility variance v = {th4[11]:.2f}")

    print("\n" + "=" * 78)
    if r5 and r6:
        print("VERDICT: the model, evolved by a fixed rule on the early waves, predicts the later ones better")
    elif r5:
        print("VERDICT: the kept ideas are compatible with the data but predict nothing more on the later waves")
    else:
        print("VERDICT: the evolved model is worse calibrated; v3 stays the reference")
    return 0


if __name__ == "__main__":
    sys.exit(main())
