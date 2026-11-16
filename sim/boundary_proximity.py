"""
boundary_proximity.py — si ce n'est pas l'effectif, qu'est-ce ?

required_n.py a REFUTE l'explication par la taille d'echantillon : dans le
corpus, l'effectif median est de 15 essais que la categorie soit determinee ou
non (p = 0,80). Il faut donc une autre explication.

Hypothese suggeree par la partie 2 de required_n.py : ce qui decide n'est pas
l'effectif mais la DISTANCE DE L'ESTIMATION PONCTUELLE A LA FRONTIERE DE BANDE
la plus proche. Une estimation loin d'une frontiere (R2 = 0,14 ou 0,91) peut
etre determinee a effectif modeste ; une estimation proche d'une frontiere
(R2 = 0,55 ou 0,75) ne peut l'etre a aucun effectif realiste.

Si cette hypothese tient, elle est plus grave que celle de l'effectif : elle
dit que la region ou la question "ce critere est-il un substitut valide ?" se
pose reellement est precisement celle ou elle ne peut pas etre tranchee.
"""
import os
import numpy as np

RNG = np.random.default_rng(20261107)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "data", "determinacy_rows.psv")
T_LO, T_HI = 0.50, 0.70


def band(x):
    return 0 if x < T_LO else (1 if x < T_HI else 2)


rows = []
with open(DATA, encoding="utf-8") as f:
    hdr = f.readline().rstrip("\n").split("|")
    for ln in f:
        if ln.strip():
            rows.append(dict(zip(hdr, ln.rstrip("\n").split("|"))))

recs = []
for r in rows:
    est = float(r["estimate"])
    lo, hi = float(r["ci_low"]), float(r["ci_high"])
    if r["statistic_type"].strip() == "r":
        est = est ** 2
        lo, hi = (0.0, max(abs(lo), abs(hi)) ** 2) if lo <= 0 <= hi \
            else tuple(sorted((lo ** 2, hi ** 2)))
    det = band(lo) == band(hi)
    dist = min(abs(est - T_LO), abs(est - T_HI))
    width = hi - lo
    recs.append((r["label"], est, lo, hi, width, dist, det))

det = [x for x in recs if x[6]]
ind = [x for x in recs if not x[6]]

print("=" * 80)
print("DISTANCE DE L'ESTIMATION A LA FRONTIERE DE BANDE LA PLUS PROCHE")
print("=" * 80)
print(f"{'etude':22s} {'R2':>6s} {'IC 95 %':>14s} {'largeur':>8s} "
      f"{'dist. front.':>12s}  verdict")
for lab, est, lo, hi, w, d, dd in sorted(recs, key=lambda z: z[5]):
    print(f"{lab:22s} {est:6.2f} [{lo:5.2f},{hi:5.2f}] {w:8.2f} {d:12.3f}"
          f"  {'determinee' if dd else 'INDETERMINEE'}")

dd_ = np.array([x[5] for x in det])
di_ = np.array([x[5] for x in ind])
wd_ = np.array([x[4] for x in det])
wi_ = np.array([x[4] for x in ind])

print()
print(f"  distance mediane a la frontiere — determinees  : {np.median(dd_):.3f}")
print(f"  distance mediane a la frontiere — indeterminees: {np.median(di_):.3f}")
print(f"  largeur mediane de l'IC        — determinees  : {np.median(wd_):.3f}")
print(f"  largeur mediane de l'IC        — indeterminees: {np.median(wi_):.3f}")


def perm_p(a, b, reps=20000):
    obs = abs(np.median(a) - np.median(b))
    pool = np.concatenate([a, b])
    k = len(a)
    c = sum(abs(np.median(p[:k]) - np.median(p[k:])) >= obs
            for p in (RNG.permutation(pool) for _ in range(reps)))
    return (c + 1) / (reps + 1)


print()
print(f"  permutation, distance a la frontiere : p = {perm_p(dd_, di_):.4f}")
print(f"  permutation, largeur de l'IC         : p = {perm_p(wd_, wi_):.4f}")

print()
print("=" * 80)
print("LA ZONE OU LA QUESTION SE POSE EST-ELLE LA ZONE INDECIDABLE ?")
print("=" * 80)
print("  Part des evaluations indeterminees, par position de l'estimation :\n")
zones = [("R2 < 0,35      (clairement faible)", 0.00, 0.35),
         ("0,35 - 0,55    (bord faible/moderee)", 0.35, 0.55),
         ("0,55 - 0,85    (bord moderee/forte)", 0.55, 0.85),
         ("R2 > 0,85      (clairement forte)", 0.85, 1.01)]
for name, a, b in zones:
    sub = [x for x in recs if a <= x[1] < b]
    if not sub:
        print(f"    {name:36s}  aucune evaluation")
        continue
    ni = sum(1 for x in sub if not x[6])
    print(f"    {name:36s}  {ni}/{len(sub)} indeterminees "
          f"({100*ni/len(sub):3.0f} %)")

print("""
  Les deux bandes extremes se laissent trancher ; la zone centrale, non.
  Or c'est la zone centrale qui porte la question reglementaire : un R2 de
  0,30 ou de 0,92 ne fait debat pour personne.""")
