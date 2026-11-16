#!/usr/bin/env python3
"""Que peut-on conclure d'un modele d'apprentissage sur un petit effectif ?

Quatre simulations a graines fixees, sur donnees synthetiques dont la verite
est connue. Aucune donnee de patient. Les modeles de fondation tabulaires
(TabPFN et voisins) ne sont PAS executes ici : ni PyTorch ni leurs poids ne
sont accessibles depuis cet environnement. Les parties A, B et D portent sur
l'EVALUATION, qui s'applique a tout modele, quel qu'il soit.

Usage : python3 sim/small_n_checks.py
"""
import warnings, functools
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_auc_score

warnings.filterwarnings("ignore")
print = functools.partial(print, flush=True)
LINE = "=" * 78


def make_data(rng, n, p, k, scale, null=False):
    """Signal lineaire porte par les k premieres variables parmi p."""
    X = rng.standard_normal((n, p))
    if null:
        y = rng.integers(0, 2, n)
    else:
        lin = scale * X[:, :k].sum(axis=1) / np.sqrt(k)
        y = (rng.random(n) < 1.0 / (1.0 + np.exp(-lin))).astype(int)
    if y.sum() < 5 or (n - y.sum()) < 5:      # garde-fou : classes non vides
        return make_data(rng, n, p, k, scale, null)
    return X, y


def ridge(C=1.0):
    return make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=2000))


def lasso(C=0.1):
    return make_pipeline(StandardScaler(),
                         LogisticRegression(C=C, penalty="l1", solver="liblinear"))


def forest(seed, trees=50):
    return RandomForestClassifier(n_estimators=trees, random_state=seed, n_jobs=1)


def cv_auc(make_model, X, y, seed, repeats=1, folds=5):
    """AUC en validation croisee stratifiee repetee ; tout est dans les plis."""
    out = []
    for r in range(repeats):
        skf = StratifiedKFold(folds, shuffle=True, random_state=seed + r)
        for tr, te in skf.split(X, y):
            m = make_model().fit(X[tr], y[tr])
            out.append(roc_auc_score(y[te], m.predict_proba(X[te])[:, 1]))
    return float(np.mean(out))


def true_auc(make_model, X, y, Xt, yt):
    m = make_model().fit(X, y)
    return float(roc_auc_score(yt, m.predict_proba(Xt)[:, 1]))


# ---------------------------------------------------------------------------
def part_a_b():
    print(LINE)
    print("A. PRECISION D'UNE AUC VALIDEE, ET  B. QUEL MODELE EST LE MEILLEUR ?")
    print(LINE)
    print("  50 variables dont 5 informatives ; signal lineaire ; 60 jeux par ligne.")
    print("  'vraie' = AUC du modele entraine sur n patients, mesuree sur 5 000 autres.")
    print()
    print("     n | AUC vraie (regr.)  AUC validee : 95 % des jeux entre | "
          "vraie (foret)  la foret 'gagne' en validation")
    p, k, scale, R = 50, 5, 1.0, 60
    rng_t = np.random.default_rng(1000)
    Xt, yt = make_data(rng_t, 5000, p, k, scale)
    rows = []
    for n in (40, 60, 100, 200, 500):
        rng = np.random.default_rng(2000 + n)
        cv_r, tr_r, cv_f, tr_f = [], [], [], []
        for i in range(R):
            X, y = make_data(rng, n, p, k, scale)
            cv_r.append(cv_auc(ridge, X, y, seed=i))
            tr_r.append(true_auc(ridge, X, y, Xt, yt))
            mk = lambda s=i: forest(s)
            cv_f.append(cv_auc(mk, X, y, seed=i))
            tr_f.append(true_auc(mk, X, y, Xt, yt))
        cv_r, tr_r, cv_f, tr_f = map(np.array, (cv_r, tr_r, cv_f, tr_f))
        lo, hi = np.percentile(cv_r, [2.5, 97.5])
        wrong = float(np.mean(cv_f > cv_r))
        truly = float(np.mean(tr_f > tr_r))
        rows.append((n, tr_r.mean(), lo, hi, tr_f.mean(), wrong, truly))
        print(f"  {n:4d} |       {tr_r.mean():.2f}                 "
              f"{lo:.2f} - {hi:.2f}          |     {tr_f.mean():.2f}"
              f"          {100*wrong:3.0f} % des jeux"
              f"  (reellement meilleure : {100*truly:.0f} %)")
    print()
    print("  Lecture : a n = 60, la meme methode sur la meme population rend une AUC")
    print("  validee qui varie d'un jeu a l'autre sur toute la largeur indiquee.")
    return rows


def part_c():
    print()
    print(LINE)
    print("C. CE QUE VAUT UNE INFORMATION A PRIORI QUAND n EST PETIT")
    print(LINE)
    print("  2 000 variables dont 10 informatives ; 30 jeux par ligne ; AUC vraie.")
    print("  'oracle' = regression sur les 10 bonnes variables, connues d'avance.")
    print()
    print("      n |  ridge   lasso   foret   oracle | ecart oracle - meilleur des trois")
    p, k, scale, R = 2000, 10, 1.5, 30
    rng_t = np.random.default_rng(3000)
    Xt, yt = make_data(rng_t, 5000, p, k, scale)
    rows = []
    for n in (40, 60, 100, 200, 500, 1000):
        rng = np.random.default_rng(4000 + n)
        acc = {"ridge": [], "lasso": [], "foret": [], "oracle": []}
        for i in range(R):
            X, y = make_data(rng, n, p, k, scale)
            acc["ridge"].append(true_auc(ridge, X, y, Xt, yt))
            acc["lasso"].append(true_auc(lasso, X, y, Xt, yt))
            acc["foret"].append(true_auc(lambda s=i: forest(s), X, y, Xt, yt))
            acc["oracle"].append(true_auc(ridge, X[:, :k], y, Xt[:, :k], yt))
        m = {a: float(np.mean(v)) for a, v in acc.items()}
        best = max(m["ridge"], m["lasso"], m["foret"])
        rows.append((n, m["ridge"], m["lasso"], m["foret"], m["oracle"]))
        print(f"  {n:5d} |  {m['ridge']:.2f}    {m['lasso']:.2f}    {m['foret']:.2f}"
              f"    {m['oracle']:.2f}  |  {m['oracle'] - best:+.2f}")
    print()
    print("  L'oracle n'est pas un algorithme plus puissant : c'est le meme modele")
    print("  lineaire, avec une connaissance prealable. A petit n, c'est elle qui compte.")
    return rows


def part_d():
    print()
    print(LINE)
    print("D. ESSAYER HUIT MODELES ET GARDER LE MEILLEUR — donnees SANS signal")
    print(LINE)
    p, R = 50, 100
    cands = [lambda: ridge(0.01), lambda: ridge(0.1), lambda: ridge(1.0),
             lambda: ridge(10.0),
             lambda: make_pipeline(StandardScaler(), KNeighborsClassifier(3)),
             lambda: make_pipeline(StandardScaler(), KNeighborsClassifier(7)),
             lambda: GaussianNB(),
             lambda: forest(0, trees=30)]
    print("  Validation croisee correcte pour chacun (aucune fuite) ; 100 jeux par ligne.")
    print()
    print("     n | un seul modele (moyenne) | meilleur des 8 : moyenne   97,5e centile"
          "   part > 0,60   part > 0,65")
    rows = []
    for n in (40, 60, 100, 200):
        rng = np.random.default_rng(5000 + n)
        single, best = [], []
        for i in range(R):
            X, y = make_data(rng, n, p, 0, 0.0, null=True)
            a = [cv_auc(c, X, y, seed=i, repeats=1) for c in cands]
            single.append(a[2])
            best.append(max(a))
        best = np.array(best)
        rows.append((n, float(np.mean(single)), float(best.mean()),
                     float(np.percentile(best, 97.5)),
                     float(np.mean(best > 0.60)), float(np.mean(best > 0.65))))
        print(f"  {n:4d} |          {np.mean(single):.2f}            |"
              f"            {best.mean():.2f}         {np.percentile(best, 97.5):.2f}"
              f"          {100*np.mean(best > 0.60):3.0f} %         "
              f"{100*np.mean(best > 0.65):3.0f} %")
    print()
    print("  La verite est 0,50. Aucune fuite ici : le biais vient du seul fait de")
    print("  choisir, apres coup, le modele qui a le mieux reussi sur ces patients-la.")
    return rows


if __name__ == "__main__":
    part_a_b()
    part_c()
    part_d()
