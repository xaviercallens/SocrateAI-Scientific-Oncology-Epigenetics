"""
required_n.py — combien d'essais faut-il pour qu'une categorie de substitution
soit seulement determinable ?

L'etude de determinance (sim/determinacy_study.py) etablit que 71 % des
conclusions de substitution publiees annoncent une categorie que leur propre
intervalle ne distingue pas de la voisine. C'est une critique. Ce script la
convertit en quelque chose d'utilisable : l'effectif requis.

DEUX PARTIES.

1. Dans le corpus observe : la determinance suit-elle l'effectif ? Si oui, le
   mecanisme est bien la taille d'echantillon et non autre chose.

2. Par simulation : pour un R2 vrai donne et une convention de seuil donnee,
   quel est le plus petit nombre d'essais n tel que l'intervalle a 95 % tienne
   entierement dans une seule bande ?

IDEALISATION, A DIRE D'EMBLEE. La partie 2 simule une regression lineaire
ponderee sur des effets de traitement apparies tires d'une normale bivariee,
SANS erreur de mesure sur les effets estimes. Les methodes reellement
employees -- moindres carres ponderes sur log-HR estimes, modeles copules,
ajustement pour erreur de mesure -- font face a une variabilite SUPERIEURE.
Les effectifs ci-dessous sont donc des BORNES INFERIEURES : un plan reel en
exige davantage, jamais moins.
"""
import os
import numpy as np

RNG = np.random.default_rng(20261107)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "data", "determinacy_rows.psv")

CONVENTIONS = [
    ("modale        0,50 / 0,70", 0.50, 0.70),
    ("Wainberg 2023 0,50 / 0,65", 0.50, 0.65),
    ("Chia 2026     0,50 / 0,80", 0.50, 0.80),
]


def band(x, lo, hi):
    return 0 if x < lo else (1 if x < hi else 2)


# ------------------------------------------------------------------ partie 1
print("=" * 78)
print("1. DANS LE CORPUS OBSERVE : LA DETERMINANCE SUIT-ELLE L'EFFECTIF ?")
print("=" * 78)

rows = []
with open(DATA, encoding="utf-8") as f:
    hdr = f.readline().rstrip("\n").split("|")
    for ln in f:
        if ln.strip():
            rows.append(dict(zip(hdr, ln.rstrip("\n").split("|"))))

t_lo, t_hi = 0.50, 0.70
det_n, ind_n = [], []
for r in rows:
    lo, hi = float(r["ci_low"]), float(r["ci_high"])
    if r["statistic_type"].strip() == "r":
        lo, hi = (0.0, max(abs(lo), abs(hi)) ** 2) if lo <= 0 <= hi \
            else tuple(sorted((lo ** 2, hi ** 2)))
    d = band(lo, t_lo, t_hi) == band(hi, t_lo, t_hi)
    nu = r["n_units"].strip()
    if nu.upper() == "NR":
        continue
    n = int("".join(c for c in nu if c.isdigit()))
    (det_n if d else ind_n).append(n)

print(f"  determinees    : n = {len(det_n):2d} etudes, effectifs "
      f"{sorted(det_n)}")
print(f"  indeterminees  : n = {len(ind_n):2d} etudes, effectifs "
      f"{sorted(ind_n)}")
print(f"\n  effectif median  determinees  : {int(np.median(det_n))}")
print(f"  effectif median  indeterminees: {int(np.median(ind_n))}")

# test de permutation sur la difference de medianes (sans scipy)
obs = np.median(det_n) - np.median(ind_n)
pool = np.array(det_n + ind_n)
k = len(det_n)
cnt = 0
NPERM = 20000
for _ in range(NPERM):
    p = RNG.permutation(pool)
    if abs(np.median(p[:k]) - np.median(p[k:])) >= abs(obs):
        cnt += 1
print(f"\n  difference observee des medianes : {obs:+.0f} essais")
print(f"  test de permutation bilateral    : p = {(cnt + 1) / (NPERM + 1):.4f}"
      f"  ({NPERM} permutations)")

# ------------------------------------------------------------------ partie 2
print()
print("=" * 78)
print("2. EFFECTIF REQUIS POUR QU'UNE CATEGORIE SOIT DETERMINABLE")
print("   (borne inferieure : aucune erreur de mesure simulee)")
print("=" * 78)


def r2_ci(n, rho, reps=3000):
    """percentiles 2,5 / 97,5 du R2 d'une regression ponderee sur n essais"""
    cov = np.array([[1.0, rho], [rho, 1.0]])
    out = np.empty(reps)
    for i in range(reps):
        z = RNG.multivariate_normal([0.0, 0.0], cov, size=n)
        w = RNG.uniform(0.5, 2.0, size=n)
        w = w / w.sum()
        x, y = z[:, 0], z[:, 1]
        mx, my = (w * x).sum(), (w * y).sum()
        cxx = (w * (x - mx) ** 2).sum()
        cyy = (w * (y - my) ** 2).sum()
        cxy = (w * (x - mx) * (y - my)).sum()
        out[i] = 0.0 if cxx <= 0 or cyy <= 0 else cxy ** 2 / (cxx * cyy)
    return np.percentile(out, [2.5, 97.5])


GRID = [10, 15, 20, 30, 40, 60, 80, 120, 200, 300, 500]

for cname, c_lo, c_hi in CONVENTIONS:
    print(f"\n  convention : {cname}")
    print(f"    {'R2 vrai':>8s}  {'categorie':>10s}  {'n requis':>9s}   IC 95 % a ce n")
    for true_r2 in (0.30, 0.55, 0.75, 0.90):
        rho = true_r2 ** 0.5
        target = band(true_r2, c_lo, c_hi)
        found = None
        for n in GRID:
            lo, hi = r2_ci(n, rho)
            if band(lo, c_lo, c_hi) == band(hi, c_lo, c_hi) == target:
                found = (n, lo, hi)
                break
        cat = ["faible", "moderee", "forte"][target]
        if found:
            n, lo, hi = found
            print(f"    {true_r2:8.2f}  {cat:>10s}  {n:>9d}   [{lo:.2f}, {hi:.2f}]")
        else:
            lo, hi = r2_ci(GRID[-1], rho)
            print(f"    {true_r2:8.2f}  {cat:>10s}  {'> ' + str(GRID[-1]):>9s}"
                  f"   [{lo:.2f}, {hi:.2f}] a n={GRID[-1]}")

print()
print("=" * 78)
print("LECTURE")
print("=" * 78)
print("""  Les effectifs requis sont a comparer a ceux du corpus : mediane de l'ordre
  de quinze essais. Un R2 vrai proche d'une frontiere de bande demande des
  effectifs que la litterature de substitution n'atteint pratiquement jamais,
  et c'est structurel : le nombre d'essais randomises disponibles dans une
  indication donnee est borne par la pratique clinique, pas par le budget de
  l'analyste.

  Consequence constructive : lorsque l'effectif ne permet pas de determiner la
  categorie, la reponse n'est pas de choisir un seuil plus clement mais de
  rapporter l'intervalle et de s'abstenir d'etiquette -- ou de dire que la
  question reste ouverte a cet effectif.""")
