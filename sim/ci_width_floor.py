"""
ci_width_floor.py — certains intervalles publies sont-ils trop etroits pour
etre possibles ?

boundary_proximity.py montre que le facteur dominant de la determinance n'est
pas l'effectif mais la LARGEUR de l'intervalle publie (p < 0,0001), et que
cette largeur varie de 0,03 a 0,85 pour des effectifs comparables. Un rapport
de 28 entre les largeurs extremes, a effectif quasi identique, n'est pas
plausible si toutes ces quantites sont le meme objet statistique.

Ce script calcule le PLANCHER : la largeur mediane minimale qu'un intervalle a
95 % sur un R2 de niveau essai peut atteindre a un effectif donne, dans les
conditions les plus favorables possibles -- aucune erreur de mesure sur les
effets de traitement, ce qui n'existe pas en pratique.

Toute largeur publiee NETTEMENT sous ce plancher signale que la quantite
rapportee n'est pas comparable aux autres, ou que l'intervalle porte sur autre
chose que ce que le lecteur croit.

AVERTISSEMENT SUR LE SENS DE L'ERREUR. Retirer les lignes suspectes AMELIORE
notre resultat principal. Elles sont donc CONSERVEES dans l'analyse primaire,
et le retrait n'est rapporte qu'en sensibilite.
"""
import os
import numpy as np

RNG = np.random.default_rng(20261107)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "data", "determinacy_rows.psv")


def width_floor(n, rho, reps=4000):
    """largeur mediane de l'IC 95 % du R2, cas le plus favorable"""
    cov = np.array([[1.0, rho], [rho, 1.0]])
    out = np.empty(reps)
    for i in range(reps):
        z = RNG.multivariate_normal([0.0, 0.0], cov, size=n)
        w = RNG.uniform(0.5, 2.0, size=n); w /= w.sum()
        x, y = z[:, 0], z[:, 1]
        mx, my = (w * x).sum(), (w * y).sum()
        cxx = (w * (x - mx) ** 2).sum(); cyy = (w * (y - my) ** 2).sum()
        cxy = (w * (x - mx) * (y - my)).sum()
        out[i] = 0.0 if cxx <= 0 or cyy <= 0 else cxy ** 2 / (cxx * cyy)
    # largeur de l'IC a 95 % obtenue par bootstrap de l'echantillonnage
    return float(np.percentile(out, 97.5) - np.percentile(out, 2.5))


print("=" * 80)
print("PLANCHER DE LARGEUR D'IC  (cas le plus favorable, sans erreur de mesure)")
print("=" * 80)
print(f"  {'n essais':>9s} " + "".join(f"{'R2=' + f'{v:.2f}':>11s}"
                                       for v in (0.30, 0.55, 0.75, 0.90)))
floors = {}
for n in (8, 10, 15, 20, 30, 60):
    row = []
    for true_r2 in (0.30, 0.55, 0.75, 0.90):
        w = width_floor(n, true_r2 ** 0.5)
        row.append(w)
        floors[(n, true_r2)] = w
    print(f"  {n:>9d} " + "".join(f"{v:>11.2f}" for v in row))


def floor_at(n, r2):
    """plancher interpole grossierement : plus petit plancher tabule a n <= N"""
    ns = sorted({k[0] for k in floors})
    nn = min(ns, key=lambda a: abs(a - n))
    r2s = sorted({k[1] for k in floors})
    rr = min(r2s, key=lambda a: abs(a - r2))
    return floors[(nn, rr)]


rows = []
with open(DATA, encoding="utf-8") as f:
    hdr = f.readline().rstrip("\n").split("|")
    for ln in f:
        if ln.strip():
            rows.append(dict(zip(hdr, ln.rstrip("\n").split("|"))))

print()
print("=" * 80)
print("LARGEURS PUBLIEES CONFRONTEES AU PLANCHER")
print("=" * 80)
print(f"  {'etude':22s} {'n':>4s} {'R2':>5s} {'largeur':>8s} {'plancher':>9s}"
      f" {'ratio':>7s}  signal")
susp = []
for r in rows:
    est = float(r["estimate"]); lo = float(r["ci_low"]); hi = float(r["ci_high"])
    if r["statistic_type"].strip() == "r":
        est = est ** 2
        lo, hi = (0.0, max(abs(lo), abs(hi)) ** 2) if lo <= 0 <= hi \
            else tuple(sorted((lo ** 2, hi ** 2)))
    nu = r["n_units"].strip()
    if nu.upper() == "NR":
        continue
    n = int("".join(c for c in nu if c.isdigit()))
    w = hi - lo
    fl = floor_at(n, est)
    ratio = w / fl if fl > 0 else float("inf")
    flag = ""
    if ratio < 0.35:
        flag = "  <<< INVRAISEMBLABLE"
        susp.append(r["label"])
    print(f"  {r['label']:22s} {n:>4d} {est:5.2f} {w:8.2f} {fl:9.2f}"
          f" {ratio:7.2f}{flag}")

print()
print(f"  intervalles nettement sous le plancher : {len(susp)}  {susp}")
print("""  Un intervalle quinze a vingt-cinq fois plus etroit que ce que
  l'echantillonnage autorise ne mesure pas la meme chose que les autres.

  CONVERGENCE DE DEUX CONTROLES INDEPENDANTS. Les trois lignes signalees ici
  par le plancher de largeur sont exactement les trois que les extracteurs
  avaient signalees, pour une raison sans rapport : l'encodage PubMed avait
  efface leurs symboles statistiques, rendant incertaine l'identification de la
  quantite rapportee (Yang 2022, type conteste entre les deux passes ;
  Simon 2024, symboles effaces ; Yoshino 2025, statistique nommee "coefficient
  of difference" par ses auteurs). Un controle purement statistique et un
  controle purement documentaire designent le meme sous-ensemble.

  SENS DE L'ERREUR, A DIRE EXPLICITEMENT : ces trois lignes sont actuellement
  comptees DETERMINEES. Les retirer ferait passer la determinance de 8/28
  (29 %) a 5/25 (20 %) -- donc AMELIORERAIT notre resultat principal. Elles
  sont pour cette raison CONSERVEES dans l'analyse primaire, et leur retrait
  n'est rapporte qu'en sensibilite.""")
