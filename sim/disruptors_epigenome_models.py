#!/usr/bin/env python3
"""E11 — measured disruptors and later cancer death; all epigenetic biomarkers; properly tuned models
(protocol/PREREG-E11-disruptors-epigenome-tuned-models.md)

    python3 sim/disruptors_epigenome_models.py --selftest
    python3 sim/disruptors_epigenome_models.py POOL_DIR DNAM_DIR > results/disruptors_epigenome_models_log.txt

POOL_DIR: NHANES 1999-2014 files (as sim/mediators_and_ml.py) plus the chemical files of E2 and E3.
DNAM_DIR: as sim/epigenetic_clocks.py. Unweighted. No marker here detects a cancer.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata

sys.path.insert(0, str(Path(__file__).resolve().parent))
from autoresearch_income_diet import concordance, cox_fit, folds  # noqa: E402

SEED, N_BOOT = 2026, 500
CHEM = [("bisphenol A (urine)", "bpa"), ("MnBP, a phthalate (urine)", "mbp"), ("MEHHP, DEHP metabolite (urine)", "mhh"),
        ("DMTP, organophosphates (urine)", "dmtp"), ("TCPy, chlorpyrifos (urine)", "tcpy"), ("3-PBA, pyrethroids (urine)", "pba"),
        ("2,4-D, herbicide (urine)", "d24"), ("PFOS (serum)", "pfos"), ("PFOA (serum)", "pfoa"), ("lead (blood)", "lead")]
EPI = ["HorvathAge", "HannumAge", "SkinBloodAge", "PhenoAge", "GDF15Mort", "B2MMort", "CystatinCMort", "TIMP1Mort", "ADMMort",
       "PAI1Mort", "LeptinMort", "PACKYRSMort", "CRPMort", "logA1CMort", "GrimAgeMort", "GrimAge2Mort", "HorvathTelo", "YangCell",
       "ZhangAge", "LinAge", "WeidnerAge", "VidalBraloAge", "DunedinPoAm", "CD8TPP", "CD4TPP", "Nkcell", "Bcell", "MonoPP", "NeuPP"]


def hr_last(X, t, e, z=1.96):
    sd = X.std(0)
    keep = sd > 1e-9
    keep[-1] = True
    Xs = (X[:, keep] - X[:, keep].mean(0)) / sd[keep]
    b, cov = cox_fit(Xs, t, e)
    s = np.sqrt(cov[-1, -1])
    return np.exp(b[-1]), np.exp(b[-1] - z * s), np.exp(b[-1] + z * s), s


def std_fit(Xtr, Xte):
    med = np.nanmedian(Xtr, 0)
    A, B = np.where(np.isnan(Xtr), med, Xtr), np.where(np.isnan(Xte), med, Xte)
    mu, sd = A.mean(0), A.std(0)
    k = sd > 1e-9
    return (A[:, k] - mu[k]) / sd[k], (B[:, k] - mu[k]) / sd[k]


def ridge_cox_oof(X, t, e, fold, ridges, pen_from=0, rng=None):
    """Out-of-fold scores of a Cox model; the ridge penalty is chosen by three inner folds of each training part."""
    score = np.zeros(len(t))
    for f in np.unique(fold):
        tr = fold != f
        A, B = std_fit(X[tr], X[~tr])
        best = ridges[0]
        if len(ridges) > 1:
            inner = folds(e[tr], rng)
            inner = inner % 3
            res = []
            for r in ridges:
                s = np.zeros(tr.sum())
                for g in range(3):
                    a = inner != g
                    b, _ = cox_fit(A[a], t[tr][a], e[tr][a], ridge=r)
                    s[~a] = A[~a] @ b
                res.append(concordance(s, t[tr], e[tr]))
            best = ridges[int(np.argmax(res))]
        b, _ = cox_fit(A, t[tr], e[tr], ridge=best)
        score[~tr] = B @ b
    return score


def impute_ind(Xtr, Xte):
    med = np.nanmedian(Xtr, 0)
    miss = np.isnan(Xtr).mean(0) > 0.005
    def f(X):
        return np.column_stack([np.where(np.isnan(X), med, X), np.isnan(X)[:, miss].astype(float)])
    A, B = f(Xtr), f(Xte)
    mu, sd = A.mean(0), A.std(0)
    k = sd > 1e-9
    return (A[:, k] - mu[k]) / sd[k], (B[:, k] - mu[k]) / sd[k], int(Xtr.shape[1])


def train_nn(Xtr, ytr, hidden, wd, seed, epochs=60):
    """Small network, loss weighted for the rare outcome, stopped on an inner validation sample by its area under the curve."""
    import torch
    from sklearn.metrics import roc_auc_score
    torch.manual_seed(seed)
    rs = np.random.default_rng(seed)
    val = np.zeros(len(ytr), bool)
    for v in (0, 1):
        idx = np.where(ytr == v)[0]
        val[rs.choice(idx, max(1, len(idx) // 5), replace=False)] = True
    Xt = torch.tensor(Xtr[~val], dtype=torch.float32)
    yt = torch.tensor(ytr[~val], dtype=torch.float32)
    Xv = torch.tensor(Xtr[val], dtype=torch.float32)
    layers, d = [], Xtr.shape[1]
    for h in hidden:
        layers += [torch.nn.Linear(d, h), torch.nn.ReLU(), torch.nn.Dropout(0.1)]
        d = h
    net = torch.nn.Sequential(*layers, torch.nn.Linear(d, 1))
    pw = torch.tensor(float(np.sqrt((1 - ytr.mean()) / ytr.mean())))
    lossf = torch.nn.BCEWithLogitsLoss(pos_weight=pw)
    opt = torch.optim.AdamW(net.parameters(), lr=1e-3, weight_decay=wd)
    best, state, bad = -1.0, None, 0
    n = len(yt)
    for _ in range(epochs):
        net.train()
        perm = torch.tensor(rs.permutation(n))
        for i in range(0, n, 256):
            j = perm[i:i + 256]
            opt.zero_grad()
            lossf(net(Xt[j]).squeeze(1), yt[j]).backward()
            opt.step()
        net.eval()
        with torch.no_grad():
            a = roc_auc_score(ytr[val], net(Xv).squeeze(1).numpy())
        if a > best + 1e-4:
            best, bad = a, 0
            state = {k: v.clone() for k, v in net.state_dict().items()}
        else:
            bad += 1
            if bad >= 8:
                break
    net.load_state_dict(state)
    net.eval()
    return net, best


def nn_predict(net, X):
    import torch
    with torch.no_grad():
        return torch.sigmoid(net(torch.tensor(X, dtype=torch.float32)).squeeze(1)).numpy()


def fit_predict_all(Xtr, ytr, Xte, base_idx, seed):
    """Returns out-of-sample predictions of the six models for one outer fold; all tuning inside (Xtr, ytr)."""
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_auc_score
    from sklearn.model_selection import StratifiedKFold
    from sklearn.preprocessing import SplineTransformer
    out = {}
    Atr, Ate, ncont = impute_ind(Xtr, Xte)
    Btr, Bte, _ = impute_ind(np.column_stack([Xtr[:, base_idx], Xtr[:, 0] ** 2]), np.column_stack([Xte[:, base_idx], Xte[:, 0] ** 2]))
    out["Base: age, sex, tobacco"] = LogisticRegression(C=1.0, max_iter=3000).fit(Btr, ytr).predict_proba(Bte)[:, 1]
    skf = list(StratifiedKFold(3, shuffle=True, random_state=seed).split(Atr, ytr))

    def cv(make, Z):
        return float(np.mean([roc_auc_score(ytr[b], make().fit(Z[a], ytr[a]).predict_proba(Z[b])[:, 1]) for a, b in skf]))

    c = max((0.01, 0.1, 1.0), key=lambda v: cv(lambda: LogisticRegression(C=v, max_iter=3000), Atr))
    out["L formula, tuned"] = LogisticRegression(C=c, max_iter=3000).fit(Atr, ytr).predict_proba(Ate)[:, 1]
    sp = SplineTransformer(n_knots=5, degree=3, extrapolation="linear").fit(Atr[:, :ncont])
    Str = np.column_stack([sp.transform(Atr[:, :ncont]), Atr[:, ncont:]])
    Ste = np.column_stack([sp.transform(Ate[:, :ncont]), Ate[:, ncont:]])
    c = max((0.01, 0.1), key=lambda v: cv(lambda: LogisticRegression(C=v, max_iter=3000), Str))
    out["S formula with curves, tuned"] = LogisticRegression(C=c, max_iter=3000).fit(Str, ytr).predict_proba(Ste)[:, 1]
    grid = [(lr, lf, l2) for lr in (0.03, 0.1) for lf in (4, 8, 15) for l2 in (0.0, 1.0)]

    def gb(p):
        return HistGradientBoostingClassifier(learning_rate=p[0], max_leaf_nodes=p[1], l2_regularization=p[2], max_iter=400,
                                              min_samples_leaf=40, early_stopping=True, random_state=seed)

    skx = list(StratifiedKFold(3, shuffle=True, random_state=seed).split(Xtr, ytr))
    p = max(grid, key=lambda q: float(np.mean([roc_auc_score(ytr[b], gb(q).fit(Xtr[a], ytr[a]).predict_proba(Xtr[b])[:, 1]) for a, b in skx])))
    out["G boosted trees, tuned"] = gb(p).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
    confs = [((64, 32), 1e-3), ((32, 16), 1e-2), ((128, 64), 1e-2)]
    hb = max(confs, key=lambda q: train_nn(Atr, ytr, q[0], q[1], seed)[1])
    out["N neural network, tuned"] = np.mean([nn_predict(train_nn(Atr, ytr, hb[0], hb[1], seed + 1 + k)[0], Ate) for k in range(3)], 0)
    r = [rankdata(out[k]) / len(Ate) for k in ("L formula, tuned", "G boosted trees, tuned", "N neural network, tuned")]
    out["K average of L, G, N"] = np.mean(r, 0)
    return out


def selftest() -> int:
    from sklearn.metrics import roc_auc_score
    rng = np.random.default_rng(29)
    n = 6000
    X = rng.normal(0, 1, (n, 6))
    y = (rng.random(n) < 1 / (1 + np.exp(-(2.0 * X[:, 0] * X[:, 1] + X[:, 2] - 3.5)))).astype(int)
    net, _ = train_nn(X[:4000], y[:4000], (32, 16), 1e-3, 1)
    a = roc_auc_score(y[4000:], nn_predict(net, X[4000:]))
    T = rng.exponential(1 / np.exp(0.6 * X[:, 0]))
    C = rng.exponential(1.0, n)
    t, e = np.round(np.minimum(T, C) * 20) + 1, T <= C
    fd = folds(e, np.random.default_rng(1))
    c1 = concordance(ridge_cox_oof(X[:, :1], t, e, fd, [1e-3]), t, e)
    c2 = concordance(ridge_cox_oof(X, t, e, fd, [1e-3, 1, 10, 100], rng=np.random.default_rng(2)), t, e)
    ok = [a > 0.75, y.mean() < 0.15, c1 > 0.6, abs(c2 - c1) < 0.01]
    print(f"selftest: rare outcome ({100 * y.mean():.1f} %) with a planted interaction, network area {a:.3f} (needs > 0.75) ; "
          f"penalised Cox with five noise variables added: concordance {c2:.3f} against {c1:.3f} (needs within 0.01)")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
    import torch
    from sklearn.metrics import roc_auc_score
    from sklearn.model_selection import StratifiedKFold
    torch.set_num_threads(4)
    pool, dnam = Path(sys.argv[1]), Path(sys.argv[2])
    rng = np.random.default_rng(SEED)
    print("E11 — MEASURED DISRUPTORS AND LATER CANCER DEATH; ALL EPIGENETIC BIOMARKERS; PROPERLY TUNED MODELS (NHANES; unweighted)")

    # ---------------- Part A ----------------
    from exposure_work_income import load
    from mediators_and_ml import build as build_pool
    from pesticides_organic import add
    from pooled_risk_factors import WAVES
    df = build_pool(pool)
    chem = add(load(pool), pool)
    df = df.join(chem[[k for _, k in CHEM]], rsuffix="_c")
    waves = [w[0] for w in WAVES]
    for w in waves[1:]:
        df["w" + w] = (df["wave"] == w).astype(float)
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    t, e = df["t"].to_numpy(float), df["cancer"].to_numpy(bool)
    Zb = df[["age", "age2", "male"] + ["w" + w for w in waves[1:]]].to_numpy(float)
    Zt = np.column_stack([Zb, df[["former", "cur", "lcot"]].to_numpy(float)])
    print("\nPART A — MEASURED DISRUPTORS AND LATER DEATH FROM CANCER (hazard ratio per standard deviation of the logarithm, at fixed tobacco)")
    v = np.log(df["bpa"].where(df["bpa"] > 0)).to_numpy(float)
    k = ~np.isnan(v) & ~np.isnan(Zt).any(1)
    h, lo, hi, _ = hr_last(np.column_stack([Zb, df[["former", "cur"]].to_numpy(float), df["lcot"].to_numpy(float)])[k], t[k], e[k])
    ka = h > 1 and lo > 1
    print(f"[{'PASS' if ka else 'FAIL'}] KA positive control, cotinine on the bisphenol subsample ({int(k.sum())} adults, {int(e[k].sum())} cancer deaths): "
          f"{h:.3f} [{lo:.3f}, {hi:.3f}]")
    zb = norm.ppf(1 - 0.025 / 10)
    hits = []
    if ka:
        for label, key in CHEM:
            v = np.log(df[key].where(df[key] > 0)).to_numpy(float)
            k = ~np.isnan(v) & ~np.isnan(Zt).any(1)
            d = int(e[k].sum())
            if d < 80:
                print(f"    {label.ljust(34)} {int(k.sum()):>6} adults, {d:>4} cancer deaths : UNINFORMATIVE (fewer than 80)")
                continue
            h, lo, hi, s = hr_last(np.column_stack([Zt, v])[k], t[k], e[k])
            bl, bh = np.exp(np.log(h) - zb * s), np.exp(np.log(h) + zb * s)
            if key != "lead" and bl > 1:
                hits.append(label)
            print(f"    {label.ljust(34)} {int(k.sum()):>6} adults, {d:>4} cancer deaths : {h:.3f} [{lo:.3f}, {hi:.3f}]  Bonferroni [{bl:.3f}, {bh:.3f}]"
                  f"  smallest detectable about {np.exp(zb * s):.2f}")
        print(f"A1 (a disruptor or pesticide above 1, Bonferroni): {'CONFIRMED' if hits else 'REFUTED'} {hits if hits else ''}")
    else:
        print("A1: UNINFORMATIVE (positive control failed)")

    # ---------------- Part B ----------------
    from epigenetic_clocks import build as build_dn
    dn = build_dn(dnam)
    ep = pd.read_sas(dnam / "dnmepi.sas7bdat").set_index("SEQN")
    dn = dn.join(ep[[c for c in EPI if c not in dn.columns]])
    dn = dn[dn["MCQ220"] == 2].copy()
    ever = dn["SMQ020"].where(dn["SMQ020"].isin([1, 2]))
    dn["former"] = ((ever == 1) & (dn["SMQ040"] == 3)).astype(float)
    dn["cur"] = ((ever == 1) & dn["SMQ040"].isin([1, 2])).astype(float)
    dn["lcot"] = np.log(dn["LBXCOT"].where(dn["LBXCOT"] > 0))
    dn = dn[ever.notna() & dn["lcot"].notna()].copy()
    dn["age"], dn["age2"], dn["male"] = dn["RIDAGEYR"], dn["RIDAGEYR"] ** 2, (dn["RIAGENDR"] == 1).astype(float)
    tb = dn["months"].to_numpy(float) + 0.5
    eb = ((dn["dead"] == 1) & (dn["ucod"] == 2)).to_numpy()
    BASE = ["age", "age2", "male", "cycleB", "former", "cur", "lcot"]
    print(f"\nPART B — ALL EPIGENETIC BIOMARKERS TOGETHER (1999-2002: {len(dn)} adults without a past cancer, {int(eb.sum())} cancer deaths)")
    Xb, Xe = dn[BASE].to_numpy(float), dn[BASE + EPI].to_numpy(float)
    gains, c0s, c1s, first = [], [], [], None
    for r in range(10):
        fd = folds(eb, np.random.default_rng(SEED + 200 + r))
        s0 = ridge_cox_oof(Xb, tb, eb, fd, [1e-3])
        s1 = ridge_cox_oof(Xe, tb, eb, fd, [1e-3, 1.0, 10.0, 100.0], rng=np.random.default_rng(SEED + 300 + r))
        c0s.append(concordance(s0, tb, eb))
        c1s.append(concordance(s1, tb, eb))
        if first is None:
            first = (s0, s1)
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(tb), len(tb))
        bs.append(concordance(first[1][i], tb[i], eb[i]) - concordance(first[0][i], tb[i], eb[i]))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    g = float(np.mean(c1s) - np.mean(c0s))
    b1 = g > 0 and lo > 0
    print(f"  concordance: age, sex, tobacco {np.mean(c0s):.4f} ; with the {len(EPI)} epigenetic biomarkers {np.mean(c1s):.4f} ; "
          f"gain {g:+.4f} [{lo:+.4f}, {hi:+.4f}]")
    print(f"B1 (the whole epigenetic set adds): {'CONFIRMED' if b1 else 'REFUTED'}")
    z29 = norm.ppf(1 - 0.025 / 29)
    Zp = np.column_stack([Xb, dn["PACKYRSMort"].to_numpy(float)])
    hits2, rows = [], []
    for c in EPI:
        if c == "PACKYRSMort":
            continue
        h, _, _, s = hr_last(np.column_stack([Zp, dn[c].to_numpy(float)]), tb, eb)
        bl, bh = np.exp(np.log(h) - z29 * s), np.exp(np.log(h) + z29 * s)
        rows.append((abs(np.log(h)) / s, c, h, np.exp(np.log(h) - 1.96 * s), np.exp(np.log(h) + 1.96 * s), bl, bh))
        if bl > 1 or bh < 1:
            hits2.append(c)
    print("  at fixed tobacco including the methylation estimate of pack-years, the five strongest of the 28 others:")
    for _, c, h, l95, h95, bl, bh in sorted(rows, reverse=True)[:5]:
        print(f"    {c.ljust(16)} {h:.3f} [{l95:.3f}, {h95:.3f}]  Bonferroni [{bl:.3f}, {bh:.3f}]")
    print(f"B2 (another biomarker with a Bonferroni interval excluding 1): {'CONFIRMED' if hits2 else 'REFUTED'} {hits2 if hits2 else ''}")

    # ---------------- Part C ----------------
    FEAT = ["age", "male", "former", "cur", "lcot", "bmi", "waist", "pir", "edu", "fibre", "sugar", "sfat", "lvitc", "sodium", "lalc",
            "lwbc", "lymph", "neut", "hb", "mcv", "rdw", "plt", "alb", "creat", "gluc", "lggt", "lalt", "ua", "ltg", "chol", "lcrp", "a1c",
            "lcd", "lpb"]
    early = df["wave"].isin(waves[:5]).to_numpy()
    X = df.loc[early, FEAT].to_numpy(float)
    y = (e & (t <= 120))[early].astype(int)
    print(f"\nPART C — PROPERLY TUNED MODELS (death from cancer within ten years; {len(y)} adults, {int(y.sum())} deaths; "
          f"{len(FEAT)} variables; five outer folds, all tuning inside)")
    P = {}
    for f, (tr, te) in enumerate(StratifiedKFold(5, shuffle=True, random_state=SEED).split(X, y)):
        o = fit_predict_all(X[tr], y[tr], X[te], [0, 1, 2, 3, 4], SEED + f)
        for kname, p in o.items():
            P.setdefault(kname, np.zeros(len(y)))
            # ranks within the fold so that folds can be pooled
            P[kname][te] = (rankdata(p) - 0.5) / len(te)
    A = {kname: roc_auc_score(y, p) for kname, p in P.items()}
    for kname in P:
        print(f"    {kname.ljust(30)} area under the curve {A[kname]:.4f}")
    names = list(P)
    kc = A["N neural network, tuned"] >= 0.75
    print(f"[{'PASS' if kc else 'FAIL'}] KC the neural network learned: {A['N neural network, tuned']:.4f} (needs >= 0.75)")

    def diff(a, b):
        out = []
        for _ in range(N_BOOT):
            i = rng.integers(0, len(y), len(y))
            out.append(roc_auc_score(y[i], P[a][i]) - roc_auc_score(y[i], P[b][i]))
        lo, hi = np.percentile(out, [2.5, 97.5])
        return A[a] - A[b], lo, hi

    L = "L formula, tuned"
    res = {}
    for key, a, text in (("C1", "G boosted trees, tuned", "boosted trees minus formula"), ("C2", "N neural network, tuned", "neural network minus formula"),
                         ("C3", "K average of L, G, N", "average of the three minus formula"), ("C4", "S formula with curves, tuned", "formula with curves minus formula")):
        res[key] = diff(a, L)
        print(f"  {key} {text}: {res[key][0]:+.4f} [{res[key][1]:+.4f}, {res[key][2]:+.4f}]")
    best = max(names[1:], key=lambda kname: A[kname])
    res["C5"] = diff(best, names[0])
    print(f"  C5 best full model ({best.split(',')[0]}) minus age, sex, tobacco: {res['C5'][0]:+.4f} [{res['C5'][1]:+.4f}, {res['C5'][2]:+.4f}]")
    for key, text in (("C1", "boosted trees beat the formula"), ("C2", "the neural network beats the formula"), ("C3", "the average beats the formula"),
                      ("C4", "curves beat the straight formula"), ("C5", "the best full model beats age, sex, tobacco")):
        if key == "C2" and not kc:
            print(f"{key} ({text}): UNINFORMATIVE")
            continue
        print(f"{key} ({text}): {'CONFIRMED' if res[key][1] > 0 else 'REFUTED'}")

    print("\n" + "=" * 78)
    v = ["a measured disruptor goes with later death from cancer at fixed tobacco" if hits else
         "no measured disruptor is shown to go with later death from cancer; the test could only see large effects"]
    v.append("blood methylation adds to tobacco for cancer death in this cohort" if (b1 or hits2) else "blood methylation does not add to tobacco here, with about 200 deaths")
    v.append("a properly tuned elaborate model ranks better than a tuned formula" if any(res[k][1] > 0 for k in ("C1", "C2", "C3")) else
             "properly tuned elaborate models do not rank better than a tuned formula on these measurements")
    print("VERDICT: " + " ; ".join(v))
    return 0


if __name__ == "__main__":
    sys.exit(main())
