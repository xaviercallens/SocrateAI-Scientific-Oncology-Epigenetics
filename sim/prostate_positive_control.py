#!/usr/bin/env python3
"""Cas de verification positive : essai prostate (Byar & Green).

Protocole : protocol/PREREG-prostate-positive-control.md
Code gele AVANT toute execution sur les donnees reelles ; --selftest
n'utilise que des donnees synthetiques.

Usage : python3 sim/prostate_positive_control.py [--selftest]
"""
import sys, functools, warnings
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
sys.path.insert(0, "sim")
import autoresearch_loop as A

print = functools.partial(print, flush=True)
SEED = 20261117
N_NULL, N_SPIKE, N_PERM = 300, 100, 1000
SPIKES = (0.3, 0.6, 1.0)          # log du facteur multiplicatif sur le temps


def synthetic():
    rng = np.random.default_rng(3)
    n = 500
    X = pd.DataFrame({"num_age": rng.normal(71, 7, n),
                      "fac_bm_1": rng.integers(0, 2, n).astype(float),
                      "num_ap": np.exp(rng.normal(0, 1, n)),
                      "num_x3": rng.standard_normal(n),
                      "num_x4": rng.standard_normal(n)})
    T = rng.integers(0, 2, n)
    lit = lit_score(X)
    lp = 0.3 * X["num_x3"] - 0.2 * T - 0.5 * T * lit
    t = rng.exponential(30.0 / np.exp(lp))
    c = rng.exponential(80.0, n)
    return X, T, np.minimum(t, c) + 1e-3, (t <= c).astype(int)


def z(v):
    v = np.asarray(v, float)
    v = np.where(np.isnan(v), np.nanmedian(v), v)
    return (v - v.mean()) / v.std()


def lit_score(X):
    """Score fixe d'avance, sans aucun ajustement : plus il est haut, plus
    l'oestrogene est cense proteger. Trois variables nommees par la
    litterature ; poids egaux ; sens declares de memoire dans le protocole."""
    bm = [c for c in X.columns if c.startswith("fac_bm")][0]
    return z(z(X[bm]) + z(np.log(np.maximum(X["num_ap"].astype(float), 1e-3)))
             - z(X["num_age"]))


def full_metric(Xv, T, time, event):
    return A.dev_metric(A.BASE, Xv, T, time, event, seed=SEED)


def run(selftest):
    if selftest:
        X, T, time, event = synthetic()
        n_null, n_spike, n_perm = 40, 20, 100
        print("AUTOTEST — donnees synthetiques, interaction connue sur le score")
    else:
        X, T, time, event = A.load("prostate")
        n_null, n_spike, n_perm = N_NULL, N_SPIKE, N_PERM
    Xv = X.values
    rng = np.random.default_rng(SEED)
    print(f"{len(T)} patients, {int(event.sum())} evenements, {Xv.shape[1]} covariables")

    # --- P3 : sensibilite du harnais, signal injecte (non contamine) --------
    null = []
    for _ in range(n_null):
        Tp = T.copy(); rng.shuffle(Tp)
        null.append(full_metric(Xv, Tp, time, event))
    null = np.array(null)
    thr = float(np.percentile(null, 95))
    print()
    print("P3. SENSIBILITE DU HARNAIS (traitement permute, puis signal injecte)")
    print(f"    nul : moyenne {null.mean():+.2f}, 95e centile {thr:+.2f} ({n_null} permutations)")
    cont = [j for j in range(Xv.shape[1]) if len(np.unique(Xv[~np.isnan(Xv[:, j]), j])) > 5]
    best = 0.0
    for d in SPIKES:
        hit = 0
        for _ in range(n_spike):
            Tp = T.copy(); rng.shuffle(Tp)
            j = cont[rng.integers(len(cont))]
            col = np.where(np.isnan(Xv[:, j]), np.nanmedian(Xv[:, j]), Xv[:, j])
            sel = (Tp == 1) & (col > np.median(col))
            t2 = time.copy(); t2[sel] *= np.exp(d)
            hit += full_metric(Xv, Tp, t2, event) > thr
        rate = hit / n_spike
        best = max(best, rate)
        print(f"    temps multiplie par {np.exp(d):.2f} chez la moitie des traites : "
              f"detecte dans {100 * rate:.0f} % des {n_spike} repliques")
    informative = best >= 0.50

    # --- P2 : score de la litterature, test unique (principal) -------------
    s = lit_score(X)
    z2 = A.interaction_z(T, s, time, event)
    hi = s >= np.median(s)
    print()
    print("P2. SCORE FIXE D'APRES LA LITTERATURE (aucun ajustement) — test principal")
    print(f"    z d'interaction = {z2:+.2f}   (attendu negatif ; seuil -1,96)")
    for lab, m in (("eleve", hi), ("faible", ~hi)):
        a, lo, up = A.arm_hr(T[m], time[m], event[m])
        print(f"    benefice attendu {lab:6s} (n={int(m.sum())}) : effet du traitement "
              f"{a:.2f} ({lo:.2f}-{up:.2f})")
    # signes des trois interactions, une a une (descriptif)
    bm = [c for c in X.columns if c.startswith("fac_bm")][0]
    for name, v, exp_sign in (("age", z(X["num_age"]), "+"),
                              ("metastases osseuses", z(X[bm]), "-"),
                              ("log phosphatase acide",
                               z(np.log(np.maximum(X["num_ap"].astype(float), 1e-3))), "-")):
        zi = A.interaction_z(T, v, time, event)
        print(f"    traitement x {name:22s} : z = {zi:+.2f}  (signe attendu {exp_sign})")

    # --- P1 : modele ajuste H0, tout l'echantillon (contamine, hors verdict)
    obs = full_metric(Xv, T, time, event)
    perm = []
    for _ in range(n_perm):
        Tp = T.copy(); rng.shuffle(Tp)
        perm.append(full_metric(Xv, Tp, time, event))
    p1 = (1 + np.sum(np.array(perm) >= obs)) / (1 + n_perm)
    print()
    print("P1. MODELE AJUSTE H0, hors pli, tout l'echantillon — CONTAMINE, hors verdict")
    print(f"    metrique = {obs:+.2f} ; valeur p par permutation = {p1:.3f} ({n_perm} permutations)")

    print()
    print("VERDICT PRE-ENREGISTRE")
    if not informative:
        print("    P3 : detection < 50 % au signal le plus fort -> harnais trop peu")
        print("    sensible ; NON INFORMATIF, quel que soit P2.")
    elif z2 <= -1.96:
        print("    P3 informatif et P2 franchi -> VERIFICATION POSITIVE REUSSIE :")
        print("    le harnais retrouve une heterogeneite deja decrite dans ces donnees.")
    else:
        print("    P3 informatif et P2 non franchi -> VERIFICATION POSITIVE ECHOUEE.")


if __name__ == "__main__":
    run("--selftest" in sys.argv)
