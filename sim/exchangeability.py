"""
exchangeability.py — troisieme et derniere hypothese.

Chaine de diagnostic jusqu'ici :
  H-A « c'est le lot confondu »          -> REFUTEE (invalidite identique sans lot)
  H-B « c'est la normalisation par bras » -> REFUTEE (les 3 variantes, y compris
                                             l'etalon-or ou la permutation englobe
                                             tout le pretraitement, donnent 0,5-0,65)

H-C, examinee ici : ce n'est pas la methode qui est invalide, c'est MON MODELE
GENERATIF dont l'hypothese nulle n'en est pas une.

Dans signal_loop, chaque appel tire ses propres vecteurs de charge (a, b) : le
cercle du bras A vit dans un plan de l'espace des genes, celui du bras B dans un
AUTRE plan. Sous « aucun effet de traitement », les deux bras different donc
quand meme. Les echantillons ne sont pas echangeables entre bras, et le test de
permutation rejette a juste titre : il detecte une difference qui existe.

Pourquoi la version a signal continu passait-elle (0,03 / 0,07) ? Parce que la
correlation entre deux echantillons sur un cercle ne depend que de l'ecart de
phase, le plan s'annulant par invariance par rotation. La couche de comptage
(exponentielle, abandons, rangs) brise cette invariance : l'identite du bras
redevient lisible dans la geometrie.

TEST : memes vecteurs de charge pour les deux bras (plan partage) contre
vecteurs independants. Ligne d'effet nul uniquement.
  - charges partagees -> 0,05 attendu si H-C est vraie
  - charges independantes -> ~0,5, reproduisant l'anomalie
"""
import json
import numpy as np
from scipy.stats import rankdata
from ripser import ripser

GRID = np.linspace(0.0, 2.0, 160)
K_MAX = 5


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


def descriptors(X):
    C = np.nan_to_num(np.corrcoef(np.apply_along_axis(rankdata, 1, X)), nan=0.0)
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    D = np.clip(0.5 * (D + D.T), 0.0, None)
    dgms = ripser(D, distance_matrix=True, maxdim=1)["dgms"]
    return landscape(dgms[0]), landscape(dgms[1])


STATS = {
    "topo_sup_H1": lambda A, B: float(np.abs(A[1] - B[1]).max()),
    "topo_L2_H1":  lambda A, B: float(np.sqrt(((A[1] - B[1]) ** 2).sum())),
}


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
    """loadings fourni -> les deux bras partagent le meme plan d'immersion."""
    theta = rng.uniform(0, 2 * np.pi, n_samples)
    if loadings is None:
        loadings = (rng.standard_normal(n_genes), rng.standard_normal(n_genes))
    a, b = loadings
    X = amp * (np.cos(theta)[:, None] * a[None, :]
               + np.sin(theta)[:, None] * b[None, :])
    return X.T, loadings


def perm_test(Ca, Cb, n_perm, rng):
    """Etalon-or : permutation sur les comptages bruts, normalisation refaite
    a chaque permutation."""
    na = Ca.shape[1]
    pool = np.hstack([Ca, Cb])

    def pair(Pa, Pb):
        Ya, Yb = normalize(Pa), normalize(Pb)
        n = min(Ya.shape[0], Yb.shape[0])
        return descriptors(Ya[:n].T), descriptors(Yb[:n].T)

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


N_PERM, N_SIM = 200, 40
print("=" * 82)
print("H-C — l'hypothese nulle de la simulation en est-elle une ?")
print(f"  comptages, sans lot, vue echantillon, {N_SIM} etudes, {N_PERM} permutations")
print(f"  Attendu si valide : 0,05  (erreur-type ~{np.sqrt(0.05*0.95/N_SIM):.3f})")
print("=" * 82)
hdr = f"  {'plan d immersion':>34} " + " ".join(f"{k:>16}" for k in STATS)
print(hdr); print("  " + "-" * (len(hdr) - 2))

out = []
for label, shared in [("PARTAGE entre les deux bras", True),
                      ("independant par bras", False)]:
    rng = np.random.default_rng(555111 + (1 if shared else 0))
    pv = {k: [] for k in STATS}
    for _ in range(N_SIM):
        Za, load = signal_loop(60, 40, rng)
        Zb, _ = signal_loop(60, 40, rng, loadings=load if shared else None)
        p = perm_test(to_counts(Za, rng), to_counts(Zb, rng), N_PERM, rng)
        for k in STATS:
            pv[k].append(p[k])
    row = {"plan": label, "shared": shared,
           "fpr": {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS}}
    out.append(row)
    print(f"  {label:>34} " + " ".join(f"{row['fpr'][k]:>16.2f}" for k in STATS))

json.dump(out, open("exchangeability.json", "w"), indent=1)
print("=" * 82)
print("  Si 'partage' revient a 0,05, l'anomalie venait du modele generatif")
print("  et non de l'homologie persistante : le resultat de la v2 tient,")
print("  mais le protocole doit exiger un nul explicitement echangeable.")
print("=" * 82)
