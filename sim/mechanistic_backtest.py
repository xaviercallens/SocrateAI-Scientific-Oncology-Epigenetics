#!/usr/bin/env python3
"""E13 — a multistage biological model written first, then back-tested in time
(protocol/PREREG-E13-mechanistic-model-backtest.md)

    python3 sim/mechanistic_backtest.py --selftest
    python3 sim/mechanistic_backtest.py POOL_DIR > results/mechanistic_backtest_log.txt

rate(a) = c_sex * a^(k-1) * (1 + Cd/Cd0)^m * exp(p * I) * phi^G      (a = age in decades)
Fitted on waves 1999-2004; read on waves 2005-2014. Unweighted.
A back-test shows compatibility with the data, not that cells behave this way. Not a tool for a person.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize, minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parent))
from autoresearch_income_diet import concordance, cox_fit  # noqa: E402

SEED, N_BOOT = 2026, 500


def negll(th, x0, x1, e, male, d, infl):
    cf, cm, k, m, p = th
    if k < 1.2 or k > 15:
        return 1e12
    eta = np.where(male == 1, cm, cf) + m * d + p * infl
    return -(np.sum(e * (eta + (k - 1) * np.log(x1))) - np.sum(np.exp(eta) * (x1 ** k - x0 ** k) / k))


def fit(x0, x1, e, male, d, infl):
    best = None
    for k0 in (4.0, 6.0, 8.0):
        r = minimize(negll, np.array([-10.0, -10.0, k0, 0.3, 0.2]), args=(x0, x1, e, male, d, infl), method="Nelder-Mead",
                     options={"maxiter": 20000, "maxfev": 20000, "xatol": 1e-6, "fatol": 1e-8})
        r = minimize(negll, r.x, args=(x0, x1, e, male, d, infl), method="BFGS")
        if best is None or r.fun < best.fun:
            best = r
    return best


def expected(th, x0, x1, male, d, infl):
    cf, cm, k, m, p = th
    eta = np.where(male == 1, cm, cf) + m * d + p * infl
    return np.exp(eta) * (x1 ** k - x0 ** k) / k, eta + (k - 1) * np.log(x0)


def selftest() -> int:
    rng = np.random.default_rng(31)
    n = 40000
    male = (rng.random(n) < 0.5).astype(float)
    d, infl = np.abs(rng.normal(0.7, 0.4, n)), rng.normal(0, 1, n)
    th = np.array([-11.0, -10.7, 6.0, 0.8, 0.3])
    x0 = rng.uniform(2, 8, n)
    eta = np.where(male == 1, th[1], th[0]) + th[3] * d + th[4] * infl
    xe = (x0 ** th[2] + (-np.log(rng.random(n))) * th[2] / np.exp(eta)) ** (1 / th[2])
    xc = x0 + rng.uniform(0.5, 1.8, n)
    x1, e = np.minimum(xe, xc), (xe <= xc).astype(float)
    r = fit(x0, x1, e, male, d, infl)
    E, _ = expected(r.x, x0, x1, male, d, infl)
    ok = [abs(r.x[2] - 6.0) < 0.5, abs(r.x[3] - 0.8) < 0.1, abs(r.x[4] - 0.3) < 0.1, abs(e.sum() / E.sum() - 1) < 0.02]
    print(f"selftest ({int(e.sum())} events): k {r.x[2]:.2f} (planted 6.00) ; m {r.x[3]:.3f} (0.800) ; p {r.x[4]:.3f} (0.300) ; "
          f"observed/expected {e.sum() / E.sum():.3f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def cox_scores(Xtr, ttr, etr, Xte):
    mu, sd = Xtr.mean(0), Xtr.std(0)
    k = sd > 1e-9
    b, _ = cox_fit((Xtr[:, k] - mu[k]) / sd[k], ttr, etr)
    return ((Xte[:, k] - mu[k]) / sd[k]) @ b


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
    from disruptors_epigenome_models import CHEM, hr_last
    from exposure_work_income import load
    from mediators_and_ml import build
    from pesticides_organic import add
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
    z = {}
    for c, sign in (("lwbc", 1), ("rdw", 1), ("alb", -1)):
        v = df[c].to_numpy(float)
        z[c] = sign * (v - np.nanmean(v[early])) / np.nanstd(v[early])
    df["infl"] = np.mean([z["lwbc"], z["rdw"], z["alb"]], 0)
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t"]
    ok_rows = ~df[need].isna().any(axis=1).to_numpy()
    df = df[ok_rows].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    late = ~early
    x0 = df["age"].to_numpy(float) / 10
    x1 = x0 + df["t"].to_numpy(float) / 120
    e = df["cancer"].to_numpy(float)
    male, dose, infl = df["male"].to_numpy(float), df["dose"].to_numpy(float), df["infl"].to_numpy(float)
    t = df["t"].to_numpy(float)
    print("E13 — A MULTISTAGE BIOLOGICAL MODEL WRITTEN FIRST, THEN BACK-TESTED IN TIME (NHANES; unweighted)")
    print("  rate(a) = c_sex * a^(k-1) * (1 + Cd/Cd0)^m * exp(p * I) * phi^G")
    print(f"  fitting waves 1999-2004: {int(early.sum())} adults, {int(e[early].sum())} cancer deaths ; "
          f"back-test waves 2005-2014: {int(late.sum())} adults, {int(e[late].sum())} cancer deaths ; Cd0 = {cd0:.3f} ug/L")

    print("\nCONTROLS")
    r = fit(x0[early], x1[early], e[early], male[early], dose[early], infl[early])
    th = r.x
    k2 = bool(r.success or r.fun < 1e11)
    k3 = e[early].sum() >= 400 and e[late].sum() >= 400
    print(f"[{'PASS' if k2 else 'FAIL'}] K2 the optimiser converged (minus log-likelihood {r.fun:.2f})")
    print(f"[{'PASS' if k3 else 'FAIL'}] K3 cancer deaths: {int(e[early].sum())} and {int(e[late].sum())} (each needs >= 400)")
    if not (k2 and k3):
        print("\nVERDICT: UNINFORMATIVE")
        return 1
    cf, cm, k, m, p = th
    print(f"\nTHE FITTED MODEL (1999-2004 only): k = {k:.2f} ; m (cadmium) = {m:.3f} ; p (inflammation) = {p:.3f} ; "
          f"men/women rate ratio at equal exposures = {np.exp(cm - cf):.2f}")

    print("\nBACK-TEST ON 2005-2014")
    t1 = 4 <= k <= 8
    print(f"T1 (k between 4 and 8): {'CONFIRMED' if t1 else 'REFUTED'} ({k:.2f})")
    E, risk = expected(th, x0[late], x1[late], male[late], dose[late], infl[late])
    el, tl = e[late].astype(bool), t[late]
    oe = el.sum() / E.sum()
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(E), len(E))
        bs.append(el[i].sum() / E[i].sum())
    lo, hi = np.percentile(bs, [2.5, 97.5])
    t2 = 0.80 <= oe <= 1.25
    print(f"  cancer deaths observed {int(el.sum())}, expected by the model {E.sum():.1f} : ratio {oe:.3f} [{lo:.3f}, {hi:.3f}]")
    print(f"T2 (ratio between 0.80 and 1.25): {'CONFIRMED' if t2 else 'REFUTED'}")
    edges = np.quantile(risk, [0, .2, .4, .6, .8, 1])
    t3, cells = True, []
    for i in range(5):
        mk = (risk >= edges[i]) & ((risk < edges[i + 1]) if i < 4 else (risk <= edges[i + 1]))
        ro = el[mk].sum() / E[mk].sum()
        cells.append(f"{int(el[mk].sum())}/{E[mk].sum():.1f} = {ro:.2f}")
        if E[mk].sum() >= 20 and not (0.6 <= ro <= 1.6):
            t3 = False
    print("  observed/expected by fifth of predicted risk, lowest to highest: " + " ; ".join(cells))
    print(f"T3 (each fifth with at least 20 expected between 0.6 and 1.6): {'CONFIRMED' if t3 else 'REFUTED'}")

    A = df[["age", "age2", "male", "former", "cur", "lcot"]].to_numpy(float)
    B = np.column_stack([df[["age", "age2", "male"]].to_numpy(float), dose, infl])
    sA = cox_scores(A[early], t[early], e[early].astype(bool), A[late])
    sB = cox_scores(B[early], t[early], e[early].astype(bool), B[late])
    cM, cA, cB = concordance(risk, tl, el), concordance(sA, tl, el), concordance(sB, tl, el)
    dA, dB = [], []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(tl), len(tl))
        c = concordance(risk[i], tl[i], el[i])
        dA.append(concordance(sA[i], tl[i], el[i]) - c)
        dB.append(concordance(sB[i], tl[i], el[i]) - c)
    uA, uB = np.percentile(dA, 97.5), np.percentile(dB, 97.5)
    print(f"  concordance on 2005-2014: biological model {cM:.4f} ; free model with age, sex, smoking status, cotinine {cA:.4f} ; "
          f"free model with the same three inputs {cB:.4f}")
    print(f"  free (age, sex, tobacco) minus model: {cA - cM:+.4f} [{np.percentile(dA, 2.5):+.4f}, {uA:+.4f}] ; "
          f"free (same inputs) minus model: {cB - cM:+.4f} [{np.percentile(dB, 2.5):+.4f}, {uB:+.4f}]")
    t4, t5 = uA < 0.010, uB < 0.010
    print(f"T4 (not worse than the free tobacco model by more than 0.010): {'CONFIRMED' if t4 else 'REFUTED'}")
    print(f"T5 (the biological form costs nothing against a free model on the same inputs): {'CONFIRMED' if t5 else 'REFUTED'}")

    # ---------- heredity ----------
    print("\nHEREDITY, WHERE IT IS MEASURED (prostate cancer in a male blood relative; men aged 40 or more, 2003-2008)")
    from sklearn.linear_model import LogisticRegression
    fam = []
    for suf in ("_C", "_D", "_E"):
        mq = pd.read_sas(d / f"MCQ{suf}.xpt", format="xport").set_index("SEQN")
        dm = pd.read_sas(d / f"DEMO{suf}.xpt", format="xport").set_index("SEQN")[["RIDAGEYR", "RIAGENDR"]]
        own = (mq["MCQ220"] == 1) & (mq[["MCQ230A", "MCQ230B", "MCQ230C", "MCQ230D"]] == 30).any(axis=1)
        fam.append(dm.join(pd.DataFrame({"fh": mq["MCQ265"], "own": own.astype(float)})))
    fam = pd.concat(fam)
    fam = fam[(fam["RIAGENDR"] == 1) & (fam["RIDAGEYR"] >= 40) & fam["fh"].isin([1, 2])]
    g, own, ag = (fam["fh"] == 1).to_numpy(float), fam["own"].to_numpy(float), fam["RIDAGEYR"].to_numpy(float)
    print(f"  men asked: {len(fam)} ; with a family history: {int(g.sum())} ({100 * g.mean():.1f} %) ; reporting their own prostate cancer: {int(own.sum())}")

    def orr(i):
        X = np.column_stack([g[i], (ag[i] - 60) / 10])
        return float(np.exp(LogisticRegression(C=1e6, max_iter=2000).fit(X, own[i]).coef_[0, 0]))

    o = orr(np.arange(len(g)))
    bo = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(g), len(g))
        if own[i].sum() > 5 and g[i].sum() > 5:
            bo.append(orr(i))
    lo, hi = np.percentile(bo, [2.5, 97.5])
    print(f"  own prostate cancer by family history, adjusted for age: {100 * own[g == 1].mean():.1f} % against {100 * own[g == 0].mean():.1f} % ; "
          f"odds ratio {o:.2f} [{lo:.2f}, {hi:.2f}]")
    print(f"T6 (odds ratio above 1, lower bound above 1; cross-sectional): {'CONFIRMED' if o > 1 and lo > 1 else 'REFUTED'}")
    df["G"] = (fam["fh"] == 1).astype(float).reindex(df.index)
    asked = df["G"].notna().to_numpy()
    G = df["G"].fillna(0).to_numpy(float)
    kc = asked & early
    Ec, _ = expected(th, x0[kc], x1[kc], male[kc], dose[kc], infl[kc])

    def nl(lp):
        return -(np.sum(e[kc] * G[kc] * lp) - np.sum(Ec * np.exp(lp * G[kc])))

    phi = float(np.exp(minimize_scalar(nl, bounds=(-3, 3), method="bounded").x))
    print(f"  phi fitted on the men asked in 2003-2004 ({int(kc.sum())} men, {int(e[kc].sum())} cancer deaths, {int((e[kc] * G[kc]).sum())} with a family history): {phi:.2f}")
    kl = asked & late
    if e[kl].sum() >= 30 and (e[kl] * G[kl]).sum() >= 5:
        h, lo, hi, _ = hr_last(np.column_stack([df[["age", "age2", "former", "cur", "lcot"]].to_numpy(float), G])[kl], t[kl], e[kl].astype(bool))
        print(f"  family history and death from any cancer, men asked in 2005-2008 ({int(kl.sum())} men, {int(e[kl].sum())} cancer deaths): {h:.2f} [{lo:.2f}, {hi:.2f}]")
        print(f"T7: {'UNINFORMATIVE (interval includes 1)' if lo <= 1 <= hi else ('CONFIRMED' if lo > 1 else 'REFUTED')}")
    else:
        print(f"T7: UNINFORMATIVE ({int(e[kl].sum())} cancer deaths among the men asked in 2005-2008)")

    # ---------- perturbations ----------
    print("\nPERTURBATIONS OF THE FITTED MODEL (tier X: model output, not a measured effect)")
    q = lambda v, a: float(np.quantile(v[late], a))
    rc = np.exp(m * (q(dose, 0.9) - q(dose, 0.1)))
    ri = np.exp(p * (q(infl, 0.9) - q(infl, 0.1)))
    print(f"    cadmium, 90th against 10th percentile: rate x {rc:.2f}")
    print(f"    inflammation index, 90th against 10th percentile: rate x {ri:.2f}")
    print(f"    hereditary base (prostate cancer in a male relative; fitted on one wave): rate x {phi:.2f}")
    print(f"    cadmium and inflammation together: x {rc * ri:.2f} ; with the hereditary base as well: x {rc * ri * phi:.2f}")
    print(f"    ten more years of age: x {((6.5 / 5.5) ** (k - 1)):.2f} (from 55 to 65)")
    chem = add(load(d), d)
    print("    each disruptor added to the model's own risk score, 2005-2014 (hazard ratio per standard deviation of the logarithm):")
    sc = pd.Series(risk, index=df.index[late])
    for label, key in CHEM:
        if key == "lead":
            continue
        v = np.log(chem[key].where(chem[key] > 0)).reindex(sc.index).to_numpy(float)
        kk = ~np.isnan(v)
        if el[kk].sum() < 80:
            continue
        h, lo, hi, _ = hr_last(np.column_stack([sc.to_numpy()[kk], v[kk]]), tl[kk], el[kk])
        print(f"      {label.ljust(34)} {h:.3f} [{lo:.3f}, {hi:.3f}] ({int(el[kk].sum())} cancer deaths)")

    print("\n" + "=" * 78)
    if t2 and t3 and t4:
        print("VERDICT: a biological model with five fitted numbers, written in advance, predicts later waves as well as a free statistical model")
    elif not (t2 and t3):
        print("VERDICT: the model does not hold in time; see the calibration lines")
    else:
        print("VERDICT: the biological form loses information that a free model keeps")
    return 0


if __name__ == "__main__":
    sys.exit(main())
