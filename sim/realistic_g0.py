"""
realistic_g0.py — le verrou G0 que le manuscrit exige de lui-meme.

La v2 a etabli le contraste « force de module vs boucle » sur un modele a
variables latentes gaussiennes. Le manuscrit pose en G0 que ce contraste doit
etre confirme sur un modele generatif realiste AVANT tout acces aux donnees.
Ce script est cette confirmation.

Modele de comptage realiste :
  - comptages binomiaux negatifs (surdispersion phi = 0,3)
  - taille de librairie log-normale (variation technique x2 a x3)
  - inflation en zero dependante de l'expression (abandons, « dropouts »)
  - effet de LOT multiplicatif specifique au gene, CROISE AVEC LES BRAS :
    c'est un confondant deliberement introduit, pas un bruit neutre
  - pipeline standard ensuite : filtrage, log-CPM, correlation de Spearman

Le contraste doit survivre a tout cela. S'il ne survit pas, G0 echoue et le
programme s'arrete — issue que le protocole engage a publier.

Ajoute aussi l'IMAGE DE PERSISTANCE, troisieme vectorisation annoncee au
protocole et absente de l'analyse de puissance de la v2.
"""
import json
import numpy as np
from scipy.stats import rankdata
from ripser import ripser

GRID = np.linspace(0.0, 2.0, 160)
K_MAX = 5


# --------------------------------------------------------------- descripteurs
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


_PI_X, _PI_Y = np.meshgrid(np.linspace(0, 2, 20), np.linspace(0, 1.2, 20))


def persistence_image(dgm, sigma=0.08):
    """Image de persistance : diagramme en coordonnees (naissance, duree de vie),
    lisse par un noyau gaussien, pondere par la duree de vie. Stable au sens de
    Adams et al. 2017."""
    dgm = dgm[np.isfinite(dgm[:, 1])]
    img = np.zeros_like(_PI_X)
    if len(dgm) == 0:
        return img
    b = dgm[:, 0]
    life = dgm[:, 1] - dgm[:, 0]
    for bi, li in zip(b, life):
        img += li * np.exp(-(((_PI_X - bi) ** 2 + (_PI_Y - li) ** 2)
                             / (2 * sigma ** 2)))
    return img


def spearman_corr(X):
    R = np.apply_along_axis(rankdata, 1, X)
    return np.nan_to_num(np.corrcoef(R), nan=0.0)


def to_dist(C):
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


def descriptors(X):
    C = spearman_corr(X)
    dgms = ripser(to_dist(C), distance_matrix=True, maxdim=1)["dgms"]
    return (landscape(dgms[0]), landscape(dgms[1]),
            persistence_image(dgms[1]), C)


STATS = {
    "topo_sup_H1":  lambda A, B: float(np.abs(A[1] - B[1]).max()),
    "topo_L2_H1":   lambda A, B: float(np.sqrt(((A[1] - B[1]) ** 2).sum())),
    "topo_image_H1": lambda A, B: float(np.abs(A[2] - B[2]).max()),
    "baseline_frobenius": lambda A, B: float(np.linalg.norm(A[3] - B[3], "fro")),
    "baseline_pc2_var":   lambda A, B: float(abs(_pc2(A[3]) - _pc2(B[3]))),
}


def _pc2(C):
    w = np.clip(np.linalg.eigvalsh(C)[::-1], 0, None)
    return float(w[:2].sum() / max(w.sum(), 1e-12))


# ------------------------------------------------- couche de comptage realiste
def to_counts(Z, rng, phi=0.3, base=60.0, dropout_mid=3.0):
    """Z : matrice de signal continu (features x samples) -> comptages bruts.
    Surdispersion NB + taille de librairie log-normale + abandons."""
    mu = base * np.exp(0.6 * (Z - Z.mean()))
    libs = rng.lognormal(0.0, 0.35, size=(1, Z.shape[1]))
    mu = mu * libs
    # binomiale negative via melange gamma-Poisson
    shape = 1.0 / phi
    gam = rng.gamma(shape, mu / shape)
    counts = rng.poisson(gam).astype(float)
    # abandons : probabilite de zero decroissante avec l'expression
    p_drop = 1.0 / (1.0 + np.exp((np.log1p(counts) - dropout_mid) * 2.2))
    counts[rng.random(counts.shape) < p_drop] = 0.0
    return counts


def add_batch(counts, rng, batch_sd=0.45):
    """Effet de lot multiplicatif specifique au gene. Applique PAR BRAS, donc
    totalement confondu avec le traitement : le pire cas realiste."""
    f = rng.lognormal(0.0, batch_sd, size=(counts.shape[0], 1))
    return counts * f


def normalize(counts, min_count=10):
    """Pipeline standard : filtrage des genes faiblement exprimes, log-CPM."""
    keep = counts.sum(axis=1) >= min_count
    c = counts[keep]
    if c.shape[0] < 12:
        c = counts
    cpm = c / np.maximum(c.sum(axis=0, keepdims=True), 1.0) * 1e6
    return np.log1p(cpm)


# ----------------------------------------------------------- signaux generatifs
def signal_module(n_genes, n_samples, n_modules, rho, n_silenced, react, rng):
    sizes = [(n_genes - n_silenced) // n_modules] * n_modules
    sizes[-1] += (n_genes - n_silenced) - sum(sizes)
    lat = [rng.standard_normal(n_samples) for _ in range(n_modules)]
    rows = []
    for m, s in enumerate(sizes):
        noise = rng.standard_normal((s, n_samples))
        rows.append(rho * lat[m][None, :] + np.sqrt(1 - rho ** 2) * noise)
    nr = int(round(react * n_silenced))
    for i in range(n_silenced):
        noise = rng.standard_normal(n_samples)
        rows.append(((rho * lat[0] + np.sqrt(1 - rho ** 2) * noise)
                     if i < nr else noise)[None, :])
    return np.vstack(rows)                       # genes x samples


def signal_loop(n_samples, n_genes, disruption, rng, amp=1.0):
    theta = rng.uniform(0, 2 * np.pi, n_samples)
    a, b = rng.standard_normal(n_genes), rng.standard_normal(n_genes)
    X = amp * (np.cos(theta)[:, None] * a[None, :]
               + np.sin(theta)[:, None] * b[None, :])
    nd = int(round(disruption * n_samples))
    if nd > 0:
        iso = rng.standard_normal((nd, n_genes))
        iso *= (np.linalg.norm(X, axis=1).mean()
                / max(np.linalg.norm(iso, axis=1).mean(), 1e-12))
        X[:nd] = iso
    return X.T                                   # genes x samples


def perm_test(Ya, Yb, n_perm, rng, axis):
    """axis='samples' -> vue gene (colonnes permutees)
       axis='points'  -> vue echantillon (lignes de la matrice transposee)"""
    if axis == "samples":
        get = lambda M: M
        na = Ya.shape[1]
        pool = np.hstack([Ya, Yb])
        take = lambda P, idx: P[:, idx]
        ncol = pool.shape[1]
    else:
        get = lambda M: M.T          # points = echantillons
        na = Ya.shape[1]
        pool = np.hstack([Ya, Yb])
        take = lambda P, idx: P[:, idx]
        ncol = pool.shape[1]
    A, B = descriptors(get(Ya)), descriptors(get(Yb))
    obs = {k: f(A, B) for k, f in STATS.items()}
    cnt = {k: 0 for k in STATS}
    for _ in range(n_perm):
        idx = rng.permutation(ncol)
        PA = descriptors(get(take(pool, idx[:na])))
        PB = descriptors(get(take(pool, idx[na:])))
        for k, f in STATS.items():
            if f(PA, PB) >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in STATS}


N_PERM, N_SIM = 200, 60
results = {}

# ====================================================== CLASSE 1 (vue gene)
print("=" * 94)
print("G0 / CLASSE 1 — force de module, COMPTAGES REALISTES (NB + abandons + lot confondu)")
print(f"  n = 80/bras, 50 genes, {N_SIM} etudes, {N_PERM} permutations, seuil 0,05")
print("=" * 94)
hdr = f"  {'react':>7} " + " ".join(f"{k:>19}" for k in STATS)
print(hdr); print("  " + "-" * (len(hdr) - 2))
rows1 = []
for react in [0.0, 0.3, 0.7]:
    rng = np.random.default_rng(606060 + int(react * 100))
    pv = {k: [] for k in STATS}
    for _ in range(N_SIM):
        Za = signal_module(50, 80, 4, 0.85, 14, 0.0, rng)
        Zb = signal_module(50, 80, 4, 0.85, 14, react, rng)
        Ya = normalize(add_batch(to_counts(Za, rng), rng))
        Yb = normalize(add_batch(to_counts(Zb, rng), rng))
        n = min(Ya.shape[0], Yb.shape[0])
        p = perm_test(Ya[:n], Yb[:n], N_PERM, rng, axis="samples")
        for k in STATS:
            pv[k].append(p[k])
    row = {"react": react,
           "power": {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS}}
    rows1.append(row)
    print(f"  {react:>7.2f} " + " ".join(f"{row['power'][k]:>19.2f}" for k in STATS))
results["classe1_module"] = rows1

# ================================================== CLASSE 2 (vue echantillon)
print("\n" + "=" * 94)
print("G0 / CLASSE 2 — boucle, COMPTAGES REALISTES")
print(f"  n = 60/bras, 40 genes, {N_SIM} etudes, {N_PERM} permutations, seuil 0,05")
print("=" * 94)
print(hdr); print("  " + "-" * (len(hdr) - 2))
rows2 = []
for dis in [0.0, 0.08, 0.18, 0.35]:
    rng = np.random.default_rng(707070 + int(dis * 100))
    pv = {k: [] for k in STATS}
    for _ in range(N_SIM):
        Za = signal_loop(60, 40, 0.0, rng)
        Zb = signal_loop(60, 40, dis, rng)
        Ya = normalize(add_batch(to_counts(Za, rng), rng))
        Yb = normalize(add_batch(to_counts(Zb, rng), rng))
        n = min(Ya.shape[0], Yb.shape[0])
        p = perm_test(Ya[:n], Yb[:n], N_PERM, rng, axis="points")
        for k in STATS:
            pv[k].append(p[k])
    row = {"disruption": dis,
           "power": {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS}}
    rows2.append(row)
    print(f"  {dis:>7.2f} " + " ".join(f"{row['power'][k]:>19.2f}" for k in STATS))
results["classe2_boucle"] = rows2

json.dump(results, open("realistic_g0.json", "w"), indent=1)
print("\n" + "=" * 94)
print("  VERDICT G0 : le contraste survit-il aux comptages realistes ?")
print("  - classe 1 : la reference doit dominer la topologie")
print("  - classe 2 : la topologie doit dominer la reference")
print("  La ligne d'effet nul verifie la calibration MALGRE le lot confondu.")
print("=" * 94)
