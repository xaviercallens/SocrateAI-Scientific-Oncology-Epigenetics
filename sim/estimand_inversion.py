"""
estimand_inversion.py — verification arithmetique de l'observation centrale
de la note de recadrage D1.

Source des chiffres : Leone et al. 2025, Eur J Cancer 232:116155,
doi:10.1016/j.ejca.2025.116155 (resume PubMed). Les auteurs rapportent,
pour chaque strate, DEUX mesures de substitution au niveau essai :
  - R  : coefficient de correlation de rang de Spearman
  - R2 : coefficient de determination d'une regression lineaire ponderee

Question : ces deux mesures classent-elles les strates dans le meme ordre ?
"""
from itertools import combinations

# (strate, R de Spearman, R2 de regression ponderee)
STRATA = [
    ("GEA, population globale", 0.82, 0.52),
    ("GEA, CPS >= 1",           0.81, 0.66),
    ("GEA, CPS < 1",            0.67, 0.51),
    ("GEA, CPS >= 5",           0.77, 0.85),
    ("ESCC, population globale",0.64, 0.47),
    ("ESCC, CPS >= 10",         0.33, 0.16),
    ("ESCC, TPS >= 1 %",        0.40, 0.005),
]

def ranks(vals):
    """rang 1 = plus grande valeur"""
    order = sorted(range(len(vals)), key=lambda i: -vals[i])
    r = [0] * len(vals)
    for pos, i in enumerate(order):
        r[i] = pos + 1
    return r

names = [s[0] for s in STRATA]
R  = [s[1] for s in STRATA]
R2 = [s[2] for s in STRATA]

rR, rR2 = ranks(R), ranks(R2)
n = len(STRATA)

print(f"{'strate':28s} {'R':>6s} {'rang':>5s} {'R2':>7s} {'rang':>5s} {'R^2 si carre':>13s}")
for i in range(n):
    print(f"{names[i]:28s} {R[i]:6.2f} {rR[i]:5d} {R2[i]:7.3f} {rR2[i]:5d} {R[i]**2:13.3f}")

# Spearman entre les deux classements
d2 = sum((rR[i] - rR2[i]) ** 2 for i in range(n))
rho = 1 - 6 * d2 / (n * (n * n - 1))
print(f"\nsomme des d^2 = {d2}   ->   rho(classement R, classement R2) = {rho:.3f}")

# inversions de paires
inv = [(names[i], names[j]) for i, j in combinations(range(n), 2)
       if (R[i] - R[j]) * (R2[i] - R2[j]) < 0]
print(f"\npaires inversees : {len(inv)} sur {n*(n-1)//2}")
for a, b in inv:
    print(f"  - {a}  vs  {b}")

# R2 est-il le carre de R ?
print("\necart |R2 rapporte - R^2| :")
for i in range(n):
    print(f"  {names[i]:28s} {abs(R2[i] - R[i]**2):.3f}")
mx = max(abs(R2[i] - R[i]**2) for i in range(n))
print(f"\necart maximal = {mx:.3f}  -> les deux mesures ne sont pas liees par un carre")

# le cas extreme
print(f"\ncas extreme : ESCC TPS >= 1 %  ->  R = 0.40 mais R2 = 0.005 "
      f"(variance expliquee {0.005*100:.1f} %)")
