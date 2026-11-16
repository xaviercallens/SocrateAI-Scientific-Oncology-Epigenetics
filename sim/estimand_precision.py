"""
estimand_precision.py — l'inversion de classement survit-elle au bruit
d'echantillonnage ?

Contexte. Leone et al. 2025 (Eur J Cancer 232:116155) rapportent, pour trois
strates PD-L1 EMBOITEES d'adenocarcinome gastro-oesophagien, deux mesures de
substitution au niveau essai qui classent ces strates en sens inverse :

                        Spearman R   R2 regression
  population globale       0,82          0,52
  CPS >= 1                 0,81          0,66
  CPS >= 5                 0,77          0,85

Notre note de direction affirmait que cette inversion etait un fait. Avant de
le maintenir, il faut repondre a la question que la note elle-meme posait :
avec une dizaine d'essais par strate, ces trois valeurs sont-elles seulement
distinguables ?

Deux proprietes du dispositif rendent la question aigue :
  1. l'effectif est d'environ 10 essais (la cohorte AGO en compte 10) ;
  2. les strates sont EMBOITEES -- globale contient CPS>=1 qui contient
     CPS>=5 -- donc elles partagent leurs essais et ne sont pas des
     echantillons independants.

Hypothese nulle testee : la force de substitution est IDENTIQUE dans les trois
strates. Sous cette hypothese, a quelle frequence observe-t-on, par le seul
jeu de l'echantillonnage, un renversement complet des trois rangs entre les
deux mesures ?

Aucune donnee du papier n'est utilisee : seuls les effectifs le sont.
"""
import numpy as np

RNG = np.random.default_rng(20261107)


def spearman(x, y):
    """correlation de rang, sans scipy"""
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    rx -= rx.mean(); ry -= ry.mean()
    d = np.sqrt((rx * rx).sum() * (ry * ry).sum())
    return 0.0 if d == 0 else float((rx * ry).sum() / d)


def ols_r2(x, y, w):
    """R2 d'une regression lineaire ponderee de y sur x"""
    w = w / w.sum()
    mx = (w * x).sum(); my = (w * y).sum()
    cxx = (w * (x - mx) ** 2).sum()
    cxy = (w * (x - mx) * (y - my)).sum()
    cyy = (w * (y - my) ** 2).sum()
    if cxx <= 0 or cyy <= 0:
        return 0.0
    return float(cxy ** 2 / (cxx * cyy))


def draw_trials(n, rho):
    """n essais : effets de traitement apparies (log HR) sur SSP et SG"""
    cov = np.array([[1.0, rho], [rho, 1.0]])
    z = RNG.multivariate_normal([0.0, 0.0], cov, size=n)
    w = RNG.uniform(0.5, 2.0, size=n)          # poids ~ taille d'essai
    return z[:, 0], z[:, 1], w


# ---------------------------------------------------------------- partie 1
# Precision d'une seule estimation : largeur de l'intervalle a 95 %
print("=" * 74)
print("1. PRECISION D'UNE ESTIMATION UNIQUE  (10 000 repetitions)")
print("=" * 74)
print(f"{'n':>4} {'rho vrai':>9} | {'Spearman R : IC 95 %':>28} | {'R2 : IC 95 %':>22}")
for n in (10, 18):
    for rho in (0.70, 0.80, 0.90):
        S, R2 = [], []
        for _ in range(10000):
            x, y, w = draw_trials(n, rho)
            S.append(spearman(x, y))
            R2.append(ols_r2(x, y, w))
        s_lo, s_hi = np.percentile(S, [2.5, 97.5])
        r_lo, r_hi = np.percentile(R2, [2.5, 97.5])
        print(f"{n:>4} {rho:>9.2f} | {s_lo:>12.2f} a {s_hi:<13.2f} | "
              f"{r_lo:>9.2f} a {r_hi:<10.2f}")

# ---------------------------------------------------------------- partie 2
# Strates emboitees, force de substitution IDENTIQUE par construction
print()
print("=" * 74)
print("2. SOUS NUL : STRATES EMBOITEES, SUBSTITUTION IDENTIQUE")
print("   globale n=10  >  CPS>=1 n=8  >  CPS>=5 n=6, sous-ensembles emboites")
print("=" * 74)

N_GLOB, N_CPS1, N_CPS5 = 10, 8, 6
NREP = 50000

for rho in (0.75, 0.85):
    full_rev = 0          # renversement complet des 3 rangs entre les 2 mesures
    any_disagree = 0      # les deux mesures ne donnent pas le meme classement
    gaps_S, gaps_R2 = [], []
    for _ in range(NREP):
        x, y, w = draw_trials(N_GLOB, rho)
        idx1 = RNG.choice(N_GLOB, N_CPS1, replace=False)
        idx5 = RNG.choice(idx1, N_CPS5, replace=False)

        s = [spearman(x, y), spearman(x[idx1], y[idx1]), spearman(x[idx5], y[idx5])]
        r = [ols_r2(x, y, w), ols_r2(x[idx1], y[idx1], w[idx1]),
             ols_r2(x[idx5], y[idx5], w[idx5])]

        rank_s = np.argsort(np.argsort([-v for v in s]))
        rank_r = np.argsort(np.argsort([-v for v in r]))
        if list(rank_s) == list(rank_r)[::-1] and len(set(rank_s)) == 3:
            full_rev += 1
        if list(rank_s) != list(rank_r):
            any_disagree += 1
        gaps_S.append(max(s) - min(s))
        gaps_R2.append(max(r) - min(r))

    print(f"\n  rho vrai = {rho:.2f}  (identique dans les 3 strates)")
    print(f"    renversement COMPLET des 3 rangs      : {100*full_rev/NREP:5.1f} %")
    print(f"    les 2 mesures classent differemment   : {100*any_disagree/NREP:5.1f} %")
    print(f"    etendue mediane des 3 Spearman R      : {np.median(gaps_S):.2f}")
    print(f"    etendue mediane des 3 R2              : {np.median(gaps_R2):.2f}")

# ---------------------------------------------------------------- partie 3
print()
print("=" * 74)
print("3. CONFRONTATION AUX VALEURS PUBLIEES")
print("=" * 74)
obs_S = [0.82, 0.81, 0.77]
obs_R2 = [0.52, 0.66, 0.85]
print(f"  etendue observee des 3 Spearman R : {max(obs_S)-min(obs_S):.2f}")
print(f"  etendue observee des 3 R2         : {max(obs_R2)-min(obs_R2):.2f}")
print()
print("  A comparer aux etendues medianes produites par le SEUL bruit")
print("  d'echantillonnage, ci-dessus, quand la substitution est identique")
print("  dans les trois strates par construction.")
