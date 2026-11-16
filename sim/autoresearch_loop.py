#!/usr/bin/env python3
"""Boucle de type 'autoresearch' (Karpathy, 2026) appliquee a la personnalisation.

Adaptation, pas execution, du depot karpathy/autoresearch : celui-ci entraine
un petit modele de langage sur GPU. On en reprend la structure :

  PREPARE (fixe, jamais modifie par la boucle) : donnees, decoupage, metrique.
  TRAIN   (ce que les hypotheses modifient)    : la facon d'estimer le benefice.
  REGLE   : une hypothese est gardee si la metrique de developpement s'ameliore.

Deux garde-fous absents de la boucle d'origine, imposes par les resultats du
programme (un choix a posteriori fabrique du signal sur petit effectif) :
  1. un echantillon de controle verrouille, consulte une seule fois, a la fin ;
  2. la meme boucle rejouee sur des traitements permutes (aucun effet
     differentiel possible), pour mesurer ce que la selection produit seule.

Protocole et 13 hypotheses : protocol/PREREG-autoresearch.md
Usage : python3 sim/autoresearch_loop.py [--selftest] [--null N]
"""
import sys, warnings, functools, zlib
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
print = functools.partial(print, flush=True)

from lifelines import CoxPHFitter
from sksurv.linear_model import CoxPHSurvivalAnalysis, CoxnetSurvivalAnalysis
from sksurv.ensemble import RandomSurvivalForest, GradientBoostingSurvivalAnalysis
from sksurv.util import Surv
from sklearn.linear_model import LogisticRegression

# ============================ PREPARE (fixe) ================================
SEED = 20261116
HOLDOUT = 0.40
FOLDS, REPEATS = 5, 2


def load(name):
    """Retourne X (DataFrame numerique, NaN possibles), T (0/1), temps, evenement."""
    if name == "selftest":
        rng = np.random.default_rng(1)
        n = 600
        X = pd.DataFrame(rng.standard_normal((n, 6)), columns=[f"x{i}" for i in range(6)])
        T = rng.integers(0, 2, n)
        lp = 0.5 * X["x0"] - 0.3 * T - 0.8 * T * X["x1"]     # benefice croissant avec x1
        t = rng.exponential(1.0 / np.exp(lp))
        c = rng.exponential(2.0, n)
        return X, T, np.minimum(t, c) + 1e-3, (t <= c).astype(int)
    from SurvSet.data import SurvLoader
    df = SurvLoader().load_dataset(name)["df"]
    if name == "colon":
        df = df[df["fac_rx"].isin(["Obs", "Lev+5FU"])].copy()
        T = (df["fac_rx"] == "Lev+5FU").astype(int).values
        drop = ["fac_rx"]
    elif name == "GBSG2":
        T = (df["fac_horTh"] == "yes").astype(int).values
        drop = ["fac_horTh"]
    elif name == "prostate":
        T = df["fac_rx"].isin(["1.0 mg estrogen", "5.0 mg estrogen"]).astype(int).values
        drop = ["fac_rx", "num_sdate"]
    elif name == "e1684":
        T = df["fac_trt"].astype(int).values
        drop = ["fac_trt"]
    elif name == "veteran":
        T = (df["fac_trt"].astype(int) == 2).astype(int).values
        drop = ["fac_trt"]
    else:
        raise ValueError(name)
    time = df["time"].astype(float).values + 1e-3
    event = df["event"].astype(int).values
    X = df.drop(columns=["pid", "event", "time"] + drop)
    fac = [c for c in X.columns if c.startswith("fac_")]
    X = pd.get_dummies(X, columns=fac, drop_first=True, dtype=float)
    X = X.loc[:, X.nunique(dropna=False) > 1].astype(float)
    return X.reset_index(drop=True), T, time, event


def split(T, event, name):
    """Decoupage developpement / controle, stratifie bras x evenement, graine fixe."""
    rng = np.random.default_rng(SEED + zlib.crc32(name.encode()) % 1000)
    hold = np.zeros(len(T), bool)
    for a in (0, 1):
        for e in (0, 1):
            idx = np.where((T == a) & (event == e))[0]
            rng.shuffle(idx)
            hold[idx[: int(round(HOLDOUT * len(idx)))]] = True
    return ~hold, hold


def interaction_z(T, s, time, event):
    """z du terme traitement x score dans un modele de Cox. Negatif = le
    traitement protege davantage quand le score de benefice est eleve."""
    d = pd.DataFrame({"T": T, "s": s, "Ts": T * s, "time": time, "event": event})
    try:
        cph = CoxPHFitter().fit(d, "time", "event")
        return float(cph.summary.loc["Ts", "z"])
    except Exception:
        return 0.0


def arm_hr(T, time, event):
    d = pd.DataFrame({"T": T, "time": time, "event": event})
    cph = CoxPHFitter().fit(d, "time", "event")
    r = cph.summary.loc["T"]
    return (float(np.exp(r["coef"])), float(np.exp(r["coef lower 95%"])),
            float(np.exp(r["coef upper 95%"])))


def zscore(v):
    sd = v.std()
    return (v - v.mean()) / sd if sd > 0 else np.zeros_like(v)


def dev_metric(cfg, X, T, time, event, seed=SEED):
    """Metrique de developpement : -z d'interaction sur scores hors pli."""
    out = []
    n = len(T)
    for r in range(REPEATS):
        rng = np.random.default_rng(seed + r)
        strata = T * 2 + event
        fold = np.zeros(n, int)
        for sv in np.unique(strata):
            idx = np.where(strata == sv)[0]
            rng.shuffle(idx)
            fold[idx] = np.arange(len(idx)) % FOLDS
        s = np.zeros(n)
        for f in range(FOLDS):
            tr, te = fold != f, fold == f
            s[te] = zscore(benefit(cfg, X[tr], T[tr], time[tr], event[tr], X[te],
                                   seed + 100 * r + f))
        out.append(-interaction_z(T, s, time, event))
    return float(np.mean(out))


# ====================== TRAIN (modifie par les hypotheses) ==================
BASE = dict(learner="cox_s", alpha=1.0, l1=False, feats="all", bag=False)

HYPOTHESES = [
    ("H1  retrecissement x10",                    dict(alpha_mult=10.0)),
    ("H2  retrecissement /10",                    dict(alpha_mult=0.1)),
    ("H3  penalite L1 (selection d'interactions)", dict(l1=True)),
    ("H4  un modele de Cox par bras (T-learner)", dict(learner="cox_t")),
    ("H5  foret de survie par bras",              dict(learner="rsf_t")),
    ("H6  boosting de survie par bras",           dict(learner="gbs_t")),
    ("H7  benefice proportionnel au risque",      dict(learner="risk")),
    ("H8  transformations non lineaires",         dict(feats="nonlin")),
    ("H9  issue binaire a horizon fixe",          dict(learner="logit_h")),
    ("H10 covariables modifiees (Tian 2014)",     dict(learner="modcov")),
    ("H11 trois covariables les plus pronostiques", dict(feats="top3")),
    ("H12 agregation bootstrap (10 reechantillons)", dict(bag=True)),
    ("H13 foret unique, traitement en variable",  dict(learner="rsf_s")),
]


def apply(cfg, change):
    new = dict(cfg)
    for k, v in change.items():
        if k == "alpha_mult":
            new["alpha"] = cfg["alpha"] * v
        else:
            new[k] = v
    return new


def _features(cfg, Xtr, Xte, time, event):
    med = np.nanmedian(Xtr, axis=0)
    med = np.where(np.isnan(med), 0.0, med)
    Xtr = np.where(np.isnan(Xtr), med, Xtr)
    Xte = np.where(np.isnan(Xte), med, Xte)
    if cfg["feats"] == "nonlin":
        cont = [j for j in range(Xtr.shape[1]) if len(np.unique(Xtr[:, j])) > 5]
        add_tr = [Xtr[:, cont] ** 2, np.log1p(np.abs(Xtr[:, cont]))]
        add_te = [Xte[:, cont] ** 2, np.log1p(np.abs(Xte[:, cont]))]
        Xtr, Xte = np.hstack([Xtr] + add_tr), np.hstack([Xte] + add_te)
    mu, sd = Xtr.mean(0), Xtr.std(0)
    sd = np.where(sd > 0, sd, 1.0)
    Xtr, Xte = (Xtr - mu) / sd, (Xte - mu) / sd
    if cfg["feats"] == "top3" and Xtr.shape[1] > 3:
        y = Surv.from_arrays(event.astype(bool), time)
        sc = []
        for j in range(Xtr.shape[1]):
            try:
                m = CoxPHSurvivalAnalysis(alpha=1e-3).fit(Xtr[:, [j]], y)
                sc.append(abs(m.coef_[0]))
            except Exception:
                sc.append(0.0)
        keep = np.argsort(sc)[-3:]
        Xtr, Xte = Xtr[:, keep], Xte[:, keep]
    return Xtr, Xte


def _cox(X, time, event, alpha, l1):
    y = Surv.from_arrays(event.astype(bool), time)
    if l1:
        m = CoxnetSurvivalAnalysis(l1_ratio=0.9, alphas=[alpha / 20.0],
                                   max_iter=20000).fit(X, y)
        return m.coef_[:, 0]
    return CoxPHSurvivalAnalysis(alpha=alpha).fit(X, y).coef_


def _once(cfg, Xtr, T, time, event, Xte, seed):
    L, a, l1 = cfg["learner"], cfg["alpha"], cfg["l1"]
    p = Xtr.shape[1]
    y = Surv.from_arrays(event.astype(bool), time)
    if L == "cox_s":
        Z = np.column_stack([T, Xtr, T[:, None] * Xtr])
        c = _cox(Z, time, event, a, l1)
        return -(c[0] + Xte @ c[1 + p:])
    if L == "modcov":
        c = _cox((T[:, None] - 0.5) * Xtr, time, event, a, l1)
        return -(Xte @ c)
    if L == "risk":
        c = _cox(np.column_stack([T, Xtr]), time, event, a, l1)
        return Xte @ c[1:]
    if L == "logit_h":
        tau = np.median(time[event == 1])
        ok = (time >= tau) | (event == 1)
        yb = ((time < tau) & (event == 1)).astype(int)[ok]
        Z = np.column_stack([T, Xtr, T[:, None] * Xtr])[ok]
        if yb.min() == yb.max():
            return np.zeros(len(Xte))
        m = LogisticRegression(C=1.0 / max(a, 1e-6), max_iter=3000,
                               penalty="l1" if l1 else "l2",
                               solver="liblinear").fit(Z, yb)
        c = m.coef_[0]
        return -(c[0] + Xte @ c[1 + p:])
    if L in ("cox_t", "rsf_t", "gbs_t"):
        risk = {}
        for arm in (0, 1):
            i = T == arm
            if L == "cox_t":
                risk[arm] = Xte @ _cox(Xtr[i], time[i], event[i], a, l1)
            elif L == "rsf_t":
                m = RandomSurvivalForest(n_estimators=50, min_samples_leaf=10,
                                         random_state=seed, n_jobs=1).fit(Xtr[i], y[i])
                risk[arm] = zscore(m.predict(Xte))
            else:
                m = GradientBoostingSurvivalAnalysis(n_estimators=60, max_depth=2,
                                                     learning_rate=0.05, subsample=0.8,
                                                     random_state=seed).fit(Xtr[i], y[i])
                risk[arm] = m.predict(Xte)
        return risk[0] - risk[1]
    if L == "rsf_s":
        m = RandomSurvivalForest(n_estimators=50, min_samples_leaf=10,
                                 random_state=seed, n_jobs=1)
        m.fit(np.column_stack([T, Xtr]), y)
        r0 = m.predict(np.column_stack([np.zeros(len(Xte)), Xte]))
        r1 = m.predict(np.column_stack([np.ones(len(Xte)), Xte]))
        return r0 - r1
    raise ValueError(L)


def benefit(cfg, Xtr, T, time, event, Xte, seed):
    """Score de benefice predit pour Xte : plus il est haut, plus le
    traitement est cense proteger."""
    Xtr, Xte = _features(cfg, np.asarray(Xtr, float), np.asarray(Xte, float), time, event)
    try:
        if not cfg["bag"]:
            return _once(cfg, Xtr, T, time, event, Xte, seed)
        rng = np.random.default_rng(seed)
        acc = np.zeros(len(Xte))
        for b in range(10):
            i = rng.integers(0, len(T), len(T))
            acc += zscore(_once(cfg, Xtr[i], T[i], time[i], event[i], Xte, seed + b))
        return acc / 10
    except Exception:
        return np.zeros(len(Xte))


# ================================ BOUCLE ====================================
def loop(X, T, time, event, verbose=True):
    cfg = dict(BASE)
    best = dev_metric(cfg, X, T, time, event)
    base = best
    kept = []
    if verbose:
        print(f"    H0  reference (Cox, toutes interactions, ridge)    metrique {best:+.2f}")
    for name, change in HYPOTHESES:
        cand = apply(cfg, change)
        m = dev_metric(cand, X, T, time, event)
        ok = m > best
        if verbose:
            print(f"    {name:<48s} {m:+.2f}  {'GARDEE' if ok else 'rejetee'}")
        if ok:
            cfg, best = cand, m
            kept.append(name.split()[0])
    return cfg, base, best, kept


def holdout_eval(cfg, X, T, time, event, dev, hold):
    s = zscore(benefit(cfg, X[dev], T[dev], time[dev], event[dev], X[hold], SEED))
    z = interaction_z(T[hold], s, time[hold], event[hold])
    out = {"z": z}
    if s.std() == 0:
        out["constant"] = True
        return out
    hi = s >= np.median(s)
    for lab, m in (("haut", hi), ("bas", ~hi)):
        try:
            out[lab] = arm_hr(T[hold][m], time[hold][m], event[hold][m]) + (int(m.sum()),)
        except Exception:
            out[lab] = (float("nan"),) * 3 + (int(m.sum()),)
    return out


def run(name, n_null):
    X, T, time, event = load(name)
    Xv = X.values
    dev, hold = split(T, event, name)
    print("=" * 78)
    print(f"{name} : {len(T)} patients, {int(event.sum())} evenements, "
          f"{Xv.shape[1]} covariables ; developpement {int(dev.sum())} "
          f"({int(event[dev].sum())} evt), controle {int(hold.sum())} "
          f"({int(event[hold].sum())} evt)")
    hr = arm_hr(T, time, event)
    print(f"  effet moyen du traitement (tous patients) : {hr[0]:.2f} ({hr[1]:.2f}-{hr[2]:.2f})")
    print("  BOUCLE (metrique = -z d'interaction, hors pli ; plus haut = mieux)")
    cfg, base, best, kept = loop(Xv[dev], T[dev], time[dev], event[dev])
    print(f"  gardees : {', '.join(kept) if kept else 'aucune'} ; "
          f"metrique {base:+.2f} -> {best:+.2f}")
    for lab, c in (("reference H0", BASE), ("modele final", cfg)):
        h = holdout_eval(c, Xv, T, time, event, dev, hold)
        print(f"  CONTROLE VERROUILLE, {lab} : z d'interaction = {h['z']:+.2f} "
              f"(attendu negatif ; seuil -1,96)")
        if h.get("constant"):
            print("      score constant : ce modele ne distingue aucun patient "
                  "(pas de personnalisation)")
            continue
        for g in ("haut", "bas"):
            a, lo, hi_, n = h[g]
            print(f"      benefice predit {g:4s} (n={n}) : effet du traitement "
                  f"{a:.2f} ({lo:.2f}-{hi_:.2f})")
    res = dict(name=name, base=base, best=best, kept=kept)
    if n_null:
        rng = np.random.default_rng(SEED + 7)
        nb, n0, nk = [], [], []
        for i in range(n_null):
            Tp = T[dev].copy()
            rng.shuffle(Tp)
            _, b0, b1, k = loop(Xv[dev], Tp, time[dev], event[dev], verbose=False)
            nb.append(b1); n0.append(b0); nk.append(len(k))
            if (i + 1) % 10 == 0:
                print(f"    ... {i + 1} boucles nulles")
        nb, n0 = np.array(nb), np.array(n0)
        p = (1 + np.sum(nb >= best)) / (1 + n_null)
        print(f"  BOUCLES NULLES ({n_null}, traitement permute — verite : aucune interaction)")
        print(f"      modele unique H0   : metrique moyenne {n0.mean():+.2f} "
              f"(95e centile {np.percentile(n0, 95):+.2f})")
        print(f"      apres 13 hypotheses : metrique moyenne {nb.mean():+.2f} "
              f"(95e centile {np.percentile(nb, 95):+.2f}) ; "
              f"{np.mean(nk):.1f} hypotheses 'gardees' en moyenne")
        print(f"      part des boucles nulles depassant +1,96 : "
              f"{100 * np.mean(nb > 1.96):.0f} %")
        print(f"      valeur p de la boucle reelle, corrigee de la selection : {p:.3f}")
        res.update(null_mean=float(nb.mean()), p=float(p))
    return res


if __name__ == "__main__":
    n_null = 0
    if "--null" in sys.argv:
        n_null = int(sys.argv[sys.argv.index("--null") + 1])
    if "--selftest" in sys.argv:
        run("selftest", n_null)
    else:
        run("colon", n_null)
        for ds in ("GBSG2", "prostate", "e1684", "veteran"):
            run(ds, 0)
