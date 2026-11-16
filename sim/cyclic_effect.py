"""
cyclic_effect.py — equite envers le descripteur topologique.

mde_vs_baseline.py a montre que l'homologie persistante est dominee par une
reference de Frobenius sur un effet de type « un gene rejoint un module ». Mais
cet effet est precisement celui qu'une matrice de correlation capture le mieux :
le test etait defavorable par construction. Conclure que « la topologie
n'apporte rien » sur cette seule base serait malhonnete.

On teste donc l'effet symetrique : un effet GENUINEMENT TOPOLOGIQUE, c'est-a-dire
une boucle. Les echantillons sont places sur un cercle dans l'espace des genes
(processus periodique de type cycle cellulaire ou rythme circadien) ; le bras
« traite » voit cette periodicite detruite pour une fraction des echantillons.
La presence d'une boucle est invisible a une statistique de second ordre et
visible en H1 : si la topologie a un domaine de superiorite, c'est celui-la.

Issue attendue utile dans les deux sens :
  - topologie gagne  -> le protocole doit pre-specifier le TYPE d'effet attendu
                        et choisir le descripteur en consequence ;
  - topologie perd aussi -> conclusion beaucoup plus severe pour le programme.
"""
import json
import numpy as np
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


def make_cyclic(n_samples, n_genes, amp, noise, disruption, rng):
    """VUE ECHANTILLON : chaque echantillon est un point de l'espace des genes.
    disruption = 0 -> tous les echantillons sur le cercle (periodicite intacte)
    disruption = 1 -> phases remplacees par du bruit (boucle detruite),
                      variance marginale conservee."""
    theta = rng.uniform(0, 2 * np.pi, n_samples)
    a = rng.standard_normal(n_genes)
    b = rng.standard_normal(n_genes)
    X = amp * (np.cos(theta)[:, None] * a[None, :]
               + np.sin(theta)[:, None] * b[None, :])
    n_dis = int(round(disruption * n_samples))
    if n_dis > 0:
        # on remplace la contribution periodique par une contribution isotrope
        # de meme echelle pour les n_dis premiers echantillons
        iso = rng.standard_normal((n_dis, n_genes))
        iso *= (np.linalg.norm(X, axis=1).mean()
                / max(np.linalg.norm(iso, axis=1).mean(), 1e-12))
        X[:n_dis] = iso
    return X + noise * rng.standard_normal((n_samples, n_genes))


def sample_corr(X):
    """Correlation entre ECHANTILLONS (X est samples x genes)."""
    return np.nan_to_num(np.corrcoef(X), nan=0.0)


def to_dist(C):
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


def descriptors(X):
    C = sample_corr(X)
    dgms = ripser(to_dist(C), distance_matrix=True, maxdim=1)["dgms"]
    return landscape(dgms[0]), landscape(dgms[1]), C


STATS = {
    "topo_sup_H1": lambda A, B: float(np.abs(A[1] - B[1]).max()),
    "topo_L2_H1":  lambda A, B: float(np.sqrt(((A[1] - B[1]) ** 2).sum())),
    "baseline_frobenius": lambda A, B: float(np.linalg.norm(A[2] - B[2], "fro")),
    "baseline_pc2_var": lambda A, B: float(abs(_pc2(A[2]) - _pc2(B[2]))),
}


def _pc2(C):
    """Part de variance portee par les 2 premieres composantes — reference
    lineaire naturelle pour un signal periodique (un cercle est de rang 2)."""
    w = np.linalg.eigvalsh(C)[::-1]
    w = np.clip(w, 0, None)
    return float(w[:2].sum() / max(w.sum(), 1e-12))


def perm_test(Xa, Xb, n_perm, rng):
    na = Xa.shape[0]
    pooled = np.vstack([Xa, Xb])
    A, B = descriptors(Xa), descriptors(Xb)
    obs = {k: f(A, B) for k, f in STATS.items()}
    cnt = {k: 0 for k in STATS}
    for _ in range(n_perm):
        idx = rng.permutation(pooled.shape[0])
        PA = descriptors(pooled[idx[:na]])
        PB = descriptors(pooled[idx[na:]])
        for k, f in STATS.items():
            if f(PA, PB) >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in STATS}


N_SAMP, N_GENES, AMP, NOISE = 60, 40, 1.0, 0.35
N_PERM, N_SIM = 300, 40
LEVELS = [0.0, 0.04, 0.08, 0.12, 0.18]

print("=" * 86)
print("EFFET TOPOLOGIQUE (destruction d'une boucle) — vue echantillon")
print(f"  n = {N_SAMP}/bras, {N_GENES} genes, {N_SIM} etudes, {N_PERM} permutations, seuil 0,05")
print("=" * 86)
hdr = f"  {'disrupt.':>9} " + " ".join(f"{k:>19}" for k in STATS)
print(hdr)
print("  " + "-" * (len(hdr) - 2))

rows = []
for dis in LEVELS:
    rng = np.random.default_rng(13579 + int(dis * 1000))
    pv = {k: [] for k in STATS}
    for _ in range(N_SIM):
        Xa = make_cyclic(N_SAMP, N_GENES, AMP, NOISE, 0.0, rng)
        Xb = make_cyclic(N_SAMP, N_GENES, AMP, NOISE, dis, rng)
        p = perm_test(Xa, Xb, N_PERM, rng)
        for k in STATS:
            pv[k].append(p[k])
    row = {"disruption": dis,
           "power": {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS}}
    rows.append(row)
    print(f"  {dis:>9.2f} " + " ".join(f"{row['power'][k]:>19.2f}" for k in STATS))

json.dump(rows, open("cyclic_results_fine.json", "w"), indent=1)
print("=" * 86)
print("  ligne disrupt.=0,00 : taux de faux positifs (attendu ~0,05)")
print("=" * 86)
