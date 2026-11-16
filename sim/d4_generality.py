"""
d4_generality.py — le mode d'echec H-C est-il specifique a l'ATD ?

La version 3 de l'article etablit qu'un modele generatif dont les deux bras
different par construction produit une APPARENCE d'invalidite de la methode
testee. Le constat y est formule a propos de l'homologie persistante, parce que
c'est la que nous l'avons rencontre.

Question ouverte : ce mode d'echec frappe-t-il AUSSI les methodes sans
topologie ? L'enjeu n'est pas mince :
  - s'il est specifique a l'ATD -> c'est une fragilite de l'ATD ;
  - s'il est general -> c'est un avertissement de CONCEPTION DE SIMULATION, qui
    concerne toute etude de puissance par simulation, quelle que soit la
    methode, et la portee de l'avertissement change d'echelle.

On teste donc le nul non echangeable contre six statistiques, dont cinq sans
aucune topologie, choisies parmi celles qu'un praticien emploierait reellement
pour comparer deux nuages multivaries :

  1. paysage de persistance, norme sup, H1      (ATD — point de reference)
  2. image de persistance, H1                   (ATD — autre vectorisation)
  3. part de variance des 2 premieres CP        (spectral)
  4. distance d'energie entre les deux nuages   (test two-sample classique)
  5. MMD a noyau gaussien                       (test two-sample a noyau)
  6. pseudo-F de PERMANOVA                      (ecologie, tres repandu)

Ligne d'effet nul uniquement : seule la calibration est en question.
"""
import json
import numpy as np
from scipy.stats import rankdata
from scipy.spatial.distance import pdist, squareform, cdist
from ripser import ripser

GRID = np.linspace(0.0, 2.0, 160)
K_MAX = 5
_PI_X, _PI_Y = np.meshgrid(np.linspace(0, 2, 20), np.linspace(0, 1.2, 20))


# ------------------------------------------------------------ descripteurs ATD
def landscape(dgm, grid=GRID, k_max=K_MAX):
    dgm = dgm[np.isfinite(dgm[:, 1])]
    if len(dgm) == 0:
        return np.zeros((k_max, len(grid)))
    b, d = dgm[:, 0][:, None], dgm[:, 1][:, None]
    tent = np.maximum(0.0, np.minimum(grid[None, :] - b, d - grid[None, :]))
    tent = np.sort(tent, axis=0)[::-1]
    out = np.zeros((k_max, len(grid)))
    out[:min(k_max, tent.shape[0])] = tent[:k_max]
    return out


def persistence_image(dgm, sigma=0.08):
    dgm = dgm[np.isfinite(dgm[:, 1])]
    img = np.zeros_like(_PI_X)
    if len(dgm) == 0:
        return img
    for bi, li in zip(dgm[:, 0], dgm[:, 1] - dgm[:, 0]):
        img += li * np.exp(-(((_PI_X - bi) ** 2 + (_PI_Y - li) ** 2)
                             / (2 * sigma ** 2)))
    return img


def corr_dist(X):
    """X : points x features -> matrice de distance de correlation de rang."""
    C = np.nan_to_num(np.corrcoef(np.apply_along_axis(rankdata, 1, X)), nan=0.0)
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


def describe(X):
    """Renvoie tout ce dont les six statistiques ont besoin, en un passage."""
    D = corr_dist(X)
    dgms = ripser(D, distance_matrix=True, maxdim=1)["dgms"]
    C = 1.0 - D
    w = np.clip(np.linalg.eigvalsh(C)[::-1], 0, None)
    pc2 = float(w[:2].sum() / max(w.sum(), 1e-12))
    return {"L1": landscape(dgms[1]), "IMG": persistence_image(dgms[1]),
            "pc2": pc2, "X": X}


# ------------------------------------------- statistiques SANS topologie
def energy_distance(A, B):
    """Distance d'energie de Szekely-Rizzo entre deux nuages de points."""
    ab = cdist(A, B).mean()
    aa = cdist(A, A).mean()
    bb = cdist(B, B).mean()
    return float(2 * ab - aa - bb)


def mmd_gaussian(A, B, gamma=None):
    """MMD^2 non biaisee, noyau gaussien, largeur par heuristique de la mediane."""
    Z = np.vstack([A, B])
    if gamma is None:
        med = np.median(pdist(Z))
        gamma = 1.0 / (2 * max(med, 1e-9) ** 2)
    Kaa = np.exp(-gamma * cdist(A, A) ** 2)
    Kbb = np.exp(-gamma * cdist(B, B) ** 2)
    Kab = np.exp(-gamma * cdist(A, B) ** 2)
    na, nb = len(A), len(B)
    np.fill_diagonal(Kaa, 0.0)
    np.fill_diagonal(Kbb, 0.0)
    return float(Kaa.sum() / (na * (na - 1)) + Kbb.sum() / (nb * (nb - 1))
                 - 2 * Kab.mean())


def permanova_F(A, B):
    """Pseudo-F de PERMANOVA sur distances euclidiennes."""
    Z = np.vstack([A, B])
    n, na = len(Z), len(A)
    D2 = squareform(pdist(Z)) ** 2
    SST = D2.sum() / (2 * n)
    lab = np.array([0] * na + [1] * (len(B)))
    SSW = 0.0
    for g in (0, 1):
        idx = np.where(lab == g)[0]
        SSW += D2[np.ix_(idx, idx)].sum() / (2 * len(idx))
    SSA = SST - SSW
    return float((SSA / 1) / max(SSW / (n - 2), 1e-12))


STATS = {
    "ATD paysage sup H1":   lambda a, b: float(np.abs(a["L1"] - b["L1"]).max()),
    "ATD image H1":         lambda a, b: float(np.abs(a["IMG"] - b["IMG"]).max()),
    "spectral (var CP1-2)": lambda a, b: float(abs(a["pc2"] - b["pc2"])),
    "distance d'energie":   lambda a, b: energy_distance(a["X"], b["X"]),
    "MMD gaussien":         lambda a, b: mmd_gaussian(a["X"], b["X"]),
    "PERMANOVA pseudo-F":   lambda a, b: permanova_F(a["X"], b["X"]),
}


# ------------------------------------------------------------- generateur
def to_counts(Z, rng, phi=0.3, base=60.0, dropout_mid=3.0):
    mu = base * np.exp(0.6 * (Z - Z.mean()))
    mu = mu * rng.lognormal(0.0, 0.35, size=(1, Z.shape[1]))
    counts = rng.poisson(rng.gamma(1.0 / phi, mu * phi)).astype(float)
    p_drop = 1.0 / (1.0 + np.exp((np.log1p(counts) - dropout_mid) * 2.2))
    counts[rng.random(counts.shape) < p_drop] = 0.0
    return counts


def normalize(counts, min_count=10):
    keep = counts.sum(axis=1) >= min_count
    c = counts[keep] if keep.sum() >= 12 else counts
    cpm = c / np.maximum(c.sum(axis=0, keepdims=True), 1.0) * 1e6
    return np.log1p(cpm)


def signal_loop(n_samples, n_genes, rng, loadings=None, amp=1.0):
    theta = rng.uniform(0, 2 * np.pi, n_samples)
    if loadings is None:
        loadings = (rng.standard_normal(n_genes), rng.standard_normal(n_genes))
    a, b = loadings
    X = amp * (np.cos(theta)[:, None] * a[None, :]
               + np.sin(theta)[:, None] * b[None, :])
    return X.T, loadings           # genes x samples


def perm_test(Ca, Cb, n_perm, rng):
    na = Ca.shape[1]
    pool = np.hstack([Ca, Cb])

    def pair(Pa, Pb):
        Ya, Yb = normalize(Pa), normalize(Pb)
        n = min(Ya.shape[0], Yb.shape[0])
        return describe(Ya[:n].T), describe(Yb[:n].T)

    A, B = pair(Ca, Cb)
    obs = {k: f(A, B) for k, f in STATS.items()}
    cnt = {k: 0 for k in STATS}
    for _ in range(n_perm):
        idx = rng.permutation(pool.shape[1])
        PA, PB = pair(pool[:, idx[:na]], pool[:, idx[na:]])
        for k, f in STATS.items():
            if f(PA, PB) >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in STATS}


N_PERM, N_SIM, NS, NG = 150, 50, 60, 40
se = np.sqrt(0.05 * 0.95 / N_SIM)

print("=" * 100)
print("D4 — LE MODE D'ECHEC H-C EST-IL SPECIFIQUE A L'ATD ?")
print(f"  comptages realistes, vue echantillon, {N_SIM} etudes, {N_PERM} permutations")
print(f"  taux de faux positifs attendu si valide : 0,05  (erreur-type ~{se:.3f})")
print("=" * 100)
print(f"  {'statistique':>22} {'nul ECHANGEABLE':>18} {'nul NON echangeable':>22}")
print("  " + "-" * 64)

out = []
res = {}
for label, shared in [("echangeable", True), ("non echangeable", False)]:
    rng = np.random.default_rng(31415 + (1 if shared else 0))
    pv = {k: [] for k in STATS}
    for _ in range(N_SIM):
        Za, load = signal_loop(NS, NG, rng)
        Zb, _ = signal_loop(NS, NG, rng, loadings=load if shared else None)
        p = perm_test(to_counts(Za, rng), to_counts(Zb, rng), N_PERM, rng)
        for k in STATS:
            pv[k].append(p[k])
    res[label] = {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS}

for k in STATS:
    print(f"  {k:>22} {res['echangeable'][k]:>18.2f} {res['non echangeable'][k]:>22.2f}")
    out.append({"statistique": k,
                "fpr_echangeable": res["echangeable"][k],
                "fpr_non_echangeable": res["non echangeable"][k],
                "topologique": k.startswith("ATD")})

json.dump(out, open("d4_generality.json", "w"), indent=1)

topo = [r for r in out if r["topologique"]]
nontopo = [r for r in out if not r["topologique"]]
broken_topo = sum(1 for r in topo if r["fpr_non_echangeable"] > 0.15)
broken_non = sum(1 for r in nontopo if r["fpr_non_echangeable"] > 0.15)

print("=" * 100)
print(f"  statistiques topologiques cassees par le nul non echangeable : "
      f"{broken_topo}/{len(topo)}")
print(f"  statistiques SANS topologie cassees                          : "
      f"{broken_non}/{len(nontopo)}")
print("-" * 100)
if broken_non >= 2:
    print("  -> MODE D'ECHEC GENERAL. Ce n'est pas une fragilite de l'ATD mais un")
    print("     avertissement de CONCEPTION DE SIMULATION, valable pour toute")
    print("     etude de puissance, quelle que soit la methode testee.")
elif broken_non == 0:
    print("  -> SPECIFIQUE A L'ATD. Les methodes sans topologie resistent ;")
    print("     c'est une fragilite propre aux descripteurs topologiques.")
else:
    print("  -> RESULTAT MIXTE : certaines methodes resistent, d'autres non.")
    print("     Examiner lesquelles et pourquoi avant de generaliser.")
print("=" * 100)
