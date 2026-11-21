#!/usr/bin/env python3
"""E10 — what lies between tobacco or obesity and death from cancer; and elaborate models against a formula
(protocol/PREREG-E10-mediators-and-ml.md)

    python3 sim/mediators_and_ml.py --selftest
    python3 sim/mediators_and_ml.py DIR > results/mediators_and_ml_log.txt

DIR as for sim/pooled_risk_factors.py, plus L06BMT_C.xpt. Unweighted.
Differences of coefficients, not causal mediation. No marker here detects a cancer.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from autoresearch_income_diet import cox_fit, split  # noqa: E402

SEED, N_BOOT_A, N_BOOT_B = 2026, 300, 500
METALS = {"1999-2000": "LAB06", "2001-2002": "L06_B", "2003-2004": "L06BMT_C", "2005-2006": "PBCD_D", "2007-2008": "PBCD_E",
          "2009-2010": "PBCD_F", "2011-2012": "PBCD_G", "2013-2014": "PBCD_H"}
TOB = [("cadmium (log)", ["lcd"]), ("lead (log)", ["lpb"]), ("white cells (log)", ["lwbc"]), ("neutrophil %", ["neut"]),
       ("CRP (log)", ["lcrp"]), ("red cell distribution width", ["rdw"]), ("albumin", ["alb"]), ("GGT (log)", ["lggt"]),
       ("haemoglobin", ["hb"]), ("mean cell volume", ["mcv"])]
OBE = [("CRP (log)", ["lcrp"]), ("HbA1c", ["a1c"]), ("glucose", ["gluc"]), ("triglycerides (log)", ["ltg"]), ("uric acid", ["ua"]),
       ("GGT (log)", ["lggt"]), ("ALT (log)", ["lalt"]), ("albumin", ["alb"]), ("red cell distribution width", ["rdw"]),
       ("white cells (log)", ["lwbc"]), ("total cholesterol", ["chol"])]


def coef_first(X, t, e):
    """Coefficient of the first column (columns standardised)."""
    sd = X.std(0)
    keep = sd > 1e-9
    Xs = (X[:, keep] - X[:, keep].mean(0)) / sd[keep]
    b, cov = cox_fit(Xs, t, e)
    return b[0], np.sqrt(cov[0, 0]), sd[0]


def share(x, Z, M, t, e, rng, n_boot=N_BOOT_A):
    """1 - direct/total for exposure x, covariates Z, candidates M (2-D). Returns share, lo, hi, total HR, lo, hi."""
    A, B = np.column_stack([x, Z]), np.column_stack([x, Z, M])
    bt, st, sdx = coef_first(A, t, e)
    bd, _, _ = coef_first(B, t, e)
    s = 1 - bd / bt
    out = []
    n = len(x)
    for _ in range(n_boot):
        i = rng.integers(0, n, n)
        a, _, _ = coef_first(A[i], t[i], e[i])
        d, _, _ = coef_first(B[i], t[i], e[i])
        if abs(a) > 1e-6:
            out.append(1 - d / a)
    lo, hi = np.percentile(out, [2.5, 97.5]) if out else (np.nan, np.nan)
    return s, lo, hi, np.exp(bt / sdx), np.exp((bt - 1.96 * st) / sdx), np.exp((bt + 1.96 * st) / sdx)


def impute(Xtr, Xte):
    """Median imputation from the training rows, missing indicators, standardisation."""
    med = np.nanmedian(Xtr, 0)
    miss = np.isnan(Xtr).mean(0) > 0.005
    def f(X):
        I = np.isnan(X)[:, miss].astype(float)
        return np.column_stack([np.where(np.isnan(X), med, X), I])
    A, B = f(Xtr), f(Xte)
    mu, sd = A.mean(0), A.std(0)
    k = sd > 1e-9
    return (A[:, k] - mu[k]) / sd[k], (B[:, k] - mu[k]) / sd[k]


def models(seed=SEED):
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.neural_network import MLPClassifier
    return (LogisticRegression(C=1.0, max_iter=3000),
            HistGradientBoostingClassifier(max_iter=300, learning_rate=0.05, max_leaf_nodes=15, early_stopping=True, random_state=seed),
            MLPClassifier(hidden_layer_sizes=(32, 16), early_stopping=True, max_iter=300, random_state=seed))


def selftest() -> int:
    from sklearn.metrics import roc_auc_score
    rng = np.random.default_rng(23)
    n = 12000
    x = (rng.random(n) < 0.4).astype(float)
    m = x + rng.normal(0, 1, n)
    u = rng.normal(0, 1, n)
    T = rng.exponential(1 / (0.05 * np.exp(0.4 * x + 0.4 * m)))
    C = rng.exponential(8.0, n)
    t, e = np.round(np.minimum(T, C) * 10) + 1, T <= C
    Z = rng.normal(0, 1, (n, 1))
    s1 = share(x, Z, m[:, None], t, e, np.random.default_rng(1), 30)
    s0 = share(x, Z, u[:, None], t, e, np.random.default_rng(1), 30)
    X = rng.normal(0, 1, (6000, 4))
    y = (rng.random(6000) < 1 / (1 + np.exp(-(2.5 * X[:, 0] * X[:, 1] - 1)))).astype(int)
    lr, gb, _ = models()
    a_lr = roc_auc_score(y[4000:], lr.fit(X[:4000], y[:4000]).predict_proba(X[4000:])[:, 1])
    a_gb = roc_auc_score(y[4000:], gb.fit(X[:4000], y[:4000]).predict_proba(X[4000:])[:, 1])
    ok = [abs(s1[0] - 0.5) < 0.15, abs(s0[0]) < 0.05, a_gb > a_lr + 0.1]
    print(f"selftest: planted share one half, recovered {s1[0]:.3f} ; unrelated variable {s0[0]:+.3f} ; "
          f"planted interaction: logistic {a_lr:.3f}, boosted trees {a_gb:.3f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def build(d: Path) -> pd.DataFrame:
    from pooled_risk_factors import WAVES, build as base
    df = base(d)

    def rd(name, cols):
        return pd.read_sas(d / f"{name}.xpt", format="xport").set_index("SEQN").reindex(columns=cols)

    ex = []
    for label, suf, cot, cbc, bio, crp, ghb, mort in WAVES:
        x = rd(METALS[label], ["LBXBCD", "LBXBPB"]).join(rd(cbc, ["LBXNEPCT"]), how="outer")
        x = x.join(rd(bio, ["LBXSGTSI", "LBXSATSI", "LBXSUA", "LBXSTR", "LBXSCH", "LBXSGL"]), how="outer")
        ex.append(x)
    ex = pd.concat(ex)
    ex = ex[~ex.index.duplicated()]
    df = df.join(ex)

    def lg(c):
        return np.log(df[c].where(df[c] > 0))

    df["lcd"], df["lpb"], df["lggt"], df["lalt"], df["ltg"] = lg("LBXBCD"), lg("LBXBPB"), lg("LBXSGTSI"), lg("LBXSATSI"), lg("LBXSTR")
    df["lwbc"] = np.log(df["wbc"].where(df["wbc"] > 0))
    df["neut"], df["ua"], df["chol"], df["gluc"] = df["LBXNEPCT"], df["LBXSUA"], df["LBXSCH"], df["LBXSGL"]
    return df


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
    from sklearn.inspection import permutation_importance
    from sklearn.metrics import roc_auc_score
    from pooled_risk_factors import WAVES
    df = build(Path([x for x in sys.argv[1:] if not x.startswith("--")][0]))
    rng = np.random.default_rng(SEED)
    waves = [w[0] for w in WAVES]
    for w in waves[1:]:
        df["w" + w] = (df["wave"] == w).astype(float)
    t = df["t"].to_numpy(float)
    e = df["cancer"].to_numpy(bool)
    Z0 = df[["age", "age2", "male"] + ["w" + w for w in waves[1:]]].to_numpy(float)
    print("E10 — BETWEEN TOBACCO OR OBESITY AND DEATH FROM CANCER; ELABORATE MODELS AGAINST A FORMULA (NHANES 1999-2014; unweighted)")
    print(f"  adults without a past cancer {len(df)} ; cancer deaths {int(e.sum())}")

    # ---------- Part B data and controls first ----------
    early = df["wave"].isin(waves[:5]).to_numpy()
    y10 = (e & (t <= 120)).astype(int)
    FEAT = ["age", "male", "former", "cur", "lcot", "bmi", "waist", "pir", "edu", "fibre", "sugar", "sfat", "lvitc", "sodium", "lalc",
            "lwbc", "lymph", "neut", "hb", "mcv", "rdw", "plt", "alb", "creat", "gluc", "lggt", "lalt", "ua", "ltg", "chol", "lcrp", "a1c",
            "lcd", "lpb"]
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    sub = df[early].reset_index(drop=True)
    yb = y10[early]
    print("\nCONTROLS")
    ok = True
    bar = 500 if "--rerun-b" in sys.argv else 600          # protocol/PREREG-E10-b-rerun.md
    c = yb.sum() >= bar
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K1 cancer deaths within ten years, waves 1999-2008: {int(yb.sum())} of {len(sub)} adults (needs >= {bar}"
          f"{'; bar lowered by E10-b after the registered run failed here' if bar == 500 else ''})")
    lock = split(yb.astype(bool), np.random.default_rng(SEED))
    Xall = sub[FEAT].to_numpy(float)
    Xtr, Xte, ytr, yte = Xall[~lock], Xall[lock], yb[~lock], yb[lock]
    _, gshuf, _ = models()
    a = roc_auc_score(yte, gshuf.fit(Xtr, np.random.default_rng(SEED + 5).permutation(ytr)).predict_proba(Xte)[:, 1])
    c = 0.45 <= a <= 0.55
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] K2 boosted trees fitted on shuffled outcomes: area {a:.3f} on the locked part (needs 0.45 to 0.55)")
    print("  K3 self-test: run separately with --selftest")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    # ---------- Part A ----------
    print("\nPART A — WHAT LIES BETWEEN (share of the exposure's coefficient accounted for when the measurement enters the model)")
    resA = {}
    for title, ex_col, ref_col, extra, cands in (
            ("TOBACCO: current smoker against never", "current", "never", [], TOB),
            ("OBESITY: body-mass index 30 or more against 18.5-25, at fixed tobacco", "obese", "normal", ["former", "cur", "lcot"], OBE)):
        print(f"  {title}")
        ex, ref = df[ex_col].to_numpy(bool), df[ref_col].to_numpy(bool)
        m0 = (ex | ref)
        Z = Z0
        if extra:
            Z = np.column_stack([Z0, df[extra].to_numpy(float)])
            m0 &= ~np.isnan(Z).any(1)
        x = ex.astype(float)
        rows = list(cands)
        names_nocrp = [c for _, cs in cands for c in cs if c != "lcrp"]
        rows.append(("ALL TOGETHER, without CRP (eight waves)", names_nocrp))
        rows.append(("ALL TOGETHER, with CRP (six waves)", [c for _, cs in cands for c in cs]))
        if not extra:
            rows.append(("inflammation set: white cells, neutrophils, CRP", ["lwbc", "neut", "lcrp"]))
        for label, cols in rows:
            M = df[cols].to_numpy(float)
            k = m0 & ~np.isnan(M).any(1)
            s, lo, hi, h, hlo, hhi = share(x[k], Z[k], M[k], t[k], e[k], rng)
            resA[(ex_col, label)] = (s, lo, hi, hlo)
            print(f"    {label.ljust(48)} {100 * s:>5.0f} % [{100 * lo:>4.0f}, {100 * hi:>4.0f}]   "
                  f"(exposure {h:.2f} [{hlo:.2f}, {hhi:.2f}] on {int(k.sum())} adults, {int(e[k].sum())} cancer deaths)")

    def conf(key, bar):
        s, lo, hi, hlo = resA[key]
        if not hlo > 1:
            return "UNINFORMATIVE (the exposure's own interval includes 1 on this sample)"
        return "CONFIRMED" if (s >= bar and lo > 0) else "REFUTED"

    print("\nPREDICTIONS, PART A")
    print(f"A1 (cadmium accounts for at least 20 % of the smoking coefficient): {conf(('current', 'cadmium (log)'), 0.20)}")
    print(f"A2 (the inflammation set accounts for a share above 0): {conf(('current', 'inflammation set: white cells, neutrophils, CRP'), 1e-9)}")
    print(f"A3 (for obesity, all together at least 30 %): {conf(('obese', 'ALL TOGETHER, without CRP (eight waves)'), 0.30)}")
    print(f"A4 (for obesity, CRP alone above 0): {conf(('obese', 'CRP (log)'), 1e-9)}")

    # ---------- Part B ----------
    print("\nPART B — MORE ELABORATE MODELS (death from cancer within ten years; fitted on 60 %, read on the locked 40 %)")
    print(f"  locked part: {int(lock.sum())} adults, {int(yte.sum())} cancer deaths within ten years ; {len(FEAT)} variables")
    base_cols = ["age", "male", "former", "cur", "lcot"]
    B1tr, B1te = impute(np.column_stack([sub[base_cols].to_numpy(float), sub["age"].to_numpy(float) ** 2])[~lock],
                        np.column_stack([sub[base_cols].to_numpy(float), sub["age"].to_numpy(float) ** 2])[lock])
    Atr, Ate = impute(np.column_stack([Xall, Xall[:, 0] ** 2])[~lock], np.column_stack([Xall, Xall[:, 0] ** 2])[lock])
    l1, _, _ = models()
    l2, g, nn = models()
    P = {"L1 formula: age, sex, tobacco": l1.fit(B1tr, ytr).predict_proba(B1te)[:, 1],
         "L2 formula: all variables": l2.fit(Atr, ytr).predict_proba(Ate)[:, 1],
         "G boosted trees: all variables": g.fit(Xtr, ytr).predict_proba(Xte)[:, 1],
         "N neural network: all variables": nn.fit(Atr, ytr).predict_proba(Ate)[:, 1]}
    A = {k: roc_auc_score(yte, p) for k, p in P.items()}
    for k in P:
        print(f"    {k.ljust(34)} area under the curve {A[k]:.4f}")
    names = list(P)

    def diff(a, b):
        out = []
        for _ in range(N_BOOT_B):
            i = rng.integers(0, len(yte), len(yte))
            if yte[i].sum() == 0:
                continue
            out.append(roc_auc_score(yte[i], P[a][i]) - roc_auc_score(yte[i], P[b][i]))
        lo, hi = np.percentile(out, [2.5, 97.5])
        return A[a] - A[b], lo, hi

    d1 = diff(names[2], names[1])
    d2 = diff(names[3], names[1])
    best = max(names[1:], key=lambda k: A[k])
    d3 = diff(best, names[0])
    print(f"  boosted trees minus formula on the same variables: {d1[0]:+.4f} [{d1[1]:+.4f}, {d1[2]:+.4f}]")
    print(f"  neural network minus formula on the same variables: {d2[0]:+.4f} [{d2[1]:+.4f}, {d2[2]:+.4f}]")
    print(f"  best of the three ({best.split(':')[0]}) minus the formula with age, sex, tobacco: {d3[0]:+.4f} [{d3[1]:+.4f}, {d3[2]:+.4f}]")
    b1, b2, b3 = d1[1] > 0, d2[1] > 0, d3[1] > 0
    print("\nPREDICTIONS, PART B")
    print(f"B1 (boosted trees beat the formula on the same variables): {'CONFIRMED' if b1 else 'REFUTED'}")
    print(f"B2 (the neural network beats the formula on the same variables): {'CONFIRMED' if b2 else 'REFUTED'}")
    print(f"B3 (the best full model beats age, sex and tobacco): {'CONFIRMED' if b3 else 'REFUTED'}")

    print("\n  descriptive (tier X): what the boosted trees rely on (loss of area when one variable is shuffled, locked part)")
    pi = permutation_importance(g, Xte, yte, scoring="roc_auc", n_repeats=5, random_state=SEED)
    for j in np.argsort(-pi.importances_mean)[:10]:
        print(f"    {FEAT[j].ljust(8)} {pi.importances_mean[j]:+.4f}")
    print("  descriptive (tier X): observed against predicted, by fifth of predicted risk (boosted trees, locked part)")
    p = P[names[2]]
    edges = np.quantile(p, [0, .2, .4, .6, .8, 1])
    print("    " + " ; ".join(f"predicted {100 * p[(p >= edges[i]) & (p <= edges[i + 1])].mean():.1f} %, observed "
                              f"{100 * yte[(p >= edges[i]) & (p <= edges[i + 1])].mean():.1f} %" for i in range(5)))

    print("\n" + "=" * 78)
    v = []
    a1 = conf(("current", "cadmium (log)"), 0.20).startswith("CONF")
    a2 = conf(("current", "inflammation set: white cells, neutrophils, CRP"), 1e-9).startswith("CONF")
    a3 = conf(("obese", "ALL TOGETHER, without CRP (eight waves)"), 0.30).startswith("CONF")
    a4 = conf(("obese", "CRP (log)"), 1e-9).startswith("CONF")
    if a1 or a2:
        v.append("a blood measurement carries part of the link between smoking and cancer death (biology or better dose measurement: not separable here)")
    if a3:
        v.append("blood measurements carry a sizeable part of the link between obesity and cancer death")
    if not (a1 or a2 or a3 or a4):
        v.append("the measured blood disturbances do not carry these links")
    v.append("a more elaborate model ranks people better than a formula on the same variables" if (b1 or b2) else
             "on these data, elaborate models do no better than a formula")
    print("VERDICT: " + " ; ".join(v))
    return 0


if __name__ == "__main__":
    sys.exit(main())
