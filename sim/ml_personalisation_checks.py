"""
ml_personalisation_checks.py — trois calculs pour la note sur la medecine
personnalisee par apprentissage automatique.

1. FUITE DE SELECTION. Sur des donnees de methylation qui ne contiennent AUCUN
   signal, quelle AUC obtient-on si l'on selectionne les variables sur tout
   l'echantillon avant la validation croisee, et quelle AUC si la selection est
   refaite dans chaque pli ? (Meme famille d'artefact que ceux rencontres dans
   l'etude I : un defaut de plan qui fabrique un effet.)

2. INTERACTION. Un biomarqueur PREDICTIF se prouve par une interaction
   traitement x biomarqueur. On recalcule, a partir des rapports de risque et
   intervalles PUBLIES par sous-groupe, le rapport des rapports de risque et son
   intervalle ; puis le nombre d'evenements requis pour une interaction,
   compare a celui d'un effet principal.

3. INTERVALLES. Intervalles de Wilson a 95 % sur des proportions publiees sous
   forme de comptes.

Les parties 2 et 3 sont NOTRE arithmetique sur des chiffres publies, non des
resultats des auteurs.
"""
import math
import numpy as np

RNG = np.random.default_rng(20261116)


def auc(score, y):
    order = np.argsort(score)
    r = np.empty(len(score)); r[order] = np.arange(1, len(score) + 1)
    n1 = y.sum(); n0 = len(y) - n1
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def fit_score(Xtr, ytr, Xte, k):
    """selection des k variables les plus discriminantes puis score lineaire"""
    d = Xtr[ytr == 1].mean(0) - Xtr[ytr == 0].mean(0)
    s = Xtr.std(0) + 1e-9
    idx = np.argsort(-np.abs(d / s))[:k]
    return Xte[:, idx] @ (d[idx] / s[idx] ** 2), idx


def cv_auc(X, y, k, leak, folds=5):
    n = len(y); perm = RNG.permutation(n); out = np.empty(n)
    if leak:   # selection faite UNE fois sur tout l'echantillon
        _, idx_all = fit_score(X, y, X, k)
    for f in range(folds):
        te = perm[f::folds]; tr = np.setdiff1d(perm, te)
        if leak:
            Xtr, Xte = X[np.ix_(tr, idx_all)], X[np.ix_(te, idx_all)]
            d = Xtr[y[tr] == 1].mean(0) - Xtr[y[tr] == 0].mean(0)
            out[te] = Xte @ (d / (Xtr.std(0) + 1e-9) ** 2)
        else:      # selection refaite dans chaque pli
            out[te], _ = fit_score(X[tr], y[tr], X[te], k)
    return auc(out, y)


print("=" * 76)
print("1. FUITE DE SELECTION — donnees SANS signal (bruit pur)")
print("=" * 76)
print(f"{'patients':>9s} {'sites CpG':>10s} {'retenus':>8s} | {'AUC avec fuite':>15s} {'AUC sans fuite':>15s}")
for n, p, k in ((60, 5000, 20), (100, 20000, 50), (200, 20000, 50)):
    a_leak, a_ok = [], []
    for _ in range(20):
        X = RNG.beta(2, 2, size=(n, p))            # valeurs beta, aucun lien avec y
        y = (RNG.permutation(n) < n // 2).astype(int)
        a_leak.append(cv_auc(X, y, k, True)); a_ok.append(cv_auc(X, y, k, False))
    print(f"{n:>9d} {p:>10d} {k:>8d} | {np.mean(a_leak):>15.2f} {np.mean(a_ok):>15.2f}")
print("  (20 repetitions par ligne ; la verite est 0,50 partout)")

print()
print("=" * 76)
print("2. INTERACTION TRAITEMENT x BIOMARQUEUR, sur chiffres publies")
print("=" * 76)


def se_from_ci(lo, hi):
    return math.log(hi / lo) / (2 * 1.96)


def ratio_of_hr(name, hr_pos, lo_pos, hi_pos, hr_neg, lo_neg, hi_neg):
    se = math.hypot(se_from_ci(lo_pos, hi_pos), se_from_ci(lo_neg, hi_neg))
    lr = math.log(hr_pos / hr_neg); z = lr / se
    p = math.erfc(abs(z) / math.sqrt(2))
    print(f"  {name}")
    print(f"    positifs {hr_pos} ({lo_pos}-{hi_pos}) | negatifs {hr_neg} ({lo_neg}-{hi_neg})")
    print(f"    rapport des rapports de risque = {math.exp(lr):.2f} "
          f"(IC 95 % {math.exp(lr-1.96*se):.2f}-{math.exp(lr+1.96*se):.2f}), p = {p:.3f}")
    print(f"    l'intervalle des negatifs est compatible avec une reduction de "
          f"{100*(1-lo_neg):.0f} % comme avec une hausse de {100*(hi_neg-1):.0f} %")


ratio_of_hr("Armstrong 2025 (RTOG 9202, hormonotherapie longue vs courte)",
            0.55, 0.41, 0.73, 1.06, 0.61, 1.84)
ratio_of_hr("Parker 2026 (STAMPEDE, ajout d'abiraterone)",
            0.47, 0.31, 0.70, 0.83, 0.63, 1.09)
print("  Valeurs p publiees par les auteurs : 0,04 et 0,02 -- notre recalcul concorde.")

print()
print("  Evenements requis, puissance 80 %, alpha bilateral 5 %, randomisation 1:1 :")
zs = (1.96 + 0.8416) ** 2
for hr in (0.50, 0.65, 0.75):
    d_main = 4 * zs / math.log(hr) ** 2
    # interaction de meme taille (rapport des HR = hr), biomarqueur 50/50 :
    # var = 4/(d/2) + 4/(d/2) = 16/d
    d_int = 16 * zs / math.log(hr) ** 2
    print(f"    effet de taille {hr:.2f} : effet principal {d_main:5.0f} evenements"
          f" | interaction {d_int:5.0f}  (x{d_int/d_main:.0f})")
print("  Avec un biomarqueur positif chez 25 % des patients, le facteur passe a x5,3.")

print()
print("=" * 76)
print("3. INTERVALLES DE WILSON SUR DES COMPTES PUBLIES")
print("=" * 76)


def wilson(k, n, z=1.96):
    p = k / n; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return p, c - h, c + h


for lab, k, n in (("Sturgeon, diagnostics corrects en chirurgie reelle", 18, 25),
                  ("Sturgeon, echantillons retrospectifs", 45, 50),
                  ("CUPiD, predictions coherentes (primitif inconnu)", 23, 26)):
    p, lo, hi = wilson(k, n)
    print(f"  {lab:52s} {k}/{n} = {100*p:.0f} %  (IC 95 % {100*lo:.0f}-{100*hi:.0f} %)")
