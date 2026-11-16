"""
mde_vs_baseline.py — la question decisive.

Les diagnostics ont montre qu'AUCUNE des quatre statistiques topologiques ne
detecte un effet de reactivation a 50 %, a aucun n teste, alors que le controle
positif (100 %) est detecte avec certitude. Deux explications possibles :

  (a) l'effet injecte est reellement trop petit pour tout test  -> rien a conclure
      sur la topologie ;
  (b) l'effet est present et detectable, mais le descripteur topologique est
      aveugle -> la topologie est STRICTEMENT MOINS BONNE qu'une reference
      triviale, ce qui est un resultat methodologique majeur et defavorable.

On tranche en ajoutant une REFERENCE TRIVIALE : la norme de Frobenius de la
difference des matrices de correlation, testee par la MEME permutation. Si la
reference a de la puissance la ou la topologie n'en a pas, c'est (b).

Produit aussi l'EFFET MINIMAL DETECTABLE (EMD) du pipeline, grandeur que le
pre-enregistrement doit declarer.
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


def corr_mat(X):
    return np.nan_to_num(np.corrcoef(X), nan=0.0)


def corr_to_dist_from_C(C):
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


def descriptors(X):
    """Renvoie (paysage H0, paysage H1, matrice de correlation) en un passage."""
    C = corr_mat(X)
    dgms = ripser(corr_to_dist_from_C(C), distance_matrix=True, maxdim=1)["dgms"]
    return landscape(dgms[0]), landscape(dgms[1]), C


STATS = {
    "topo_sup_H1": lambda A, B: float(np.abs(A[1] - B[1]).max()),
    "topo_L2_H1":  lambda A, B: float(np.sqrt(((A[1] - B[1]) ** 2).sum())),
    "topo_sup_all": lambda A, B: float(max(np.abs(A[0] - B[0]).max(),
                                           np.abs(A[1] - B[1]).max())),
    # reference triviale : aucune topologie, juste la matrice de correlation
    "baseline_frobenius": lambda A, B: float(np.linalg.norm(A[2] - B[2], "fro")),
}


def make_expression(n_genes, n_samples, n_modules, rho, n_silenced,
                    reactivation, rng):
    sizes = [(n_genes - n_silenced) // n_modules] * n_modules
    sizes[-1] += (n_genes - n_silenced) - sum(sizes)
    latents = [rng.standard_normal(n_samples) for _ in range(n_modules)]
    rows = []
    for m, s in enumerate(sizes):
        noise = rng.standard_normal((s, n_samples))
        rows.append(rho * latents[m][None, :] + np.sqrt(1 - rho ** 2) * noise)
    n_react = int(round(reactivation * n_silenced))
    for i in range(n_silenced):
        noise = rng.standard_normal(n_samples)
        if i < n_react:
            rows.append((rho * latents[0] + np.sqrt(1 - rho ** 2) * noise)[None, :])
        else:
            rows.append(noise[None, :])
    return np.vstack(rows)


def perm_test(Xa, Xb, n_perm, rng):
    na = Xa.shape[1]
    pooled = np.hstack([Xa, Xb])
    A, B = descriptors(Xa), descriptors(Xb)
    obs = {k: f(A, B) for k, f in STATS.items()}
    cnt = {k: 0 for k in STATS}
    for _ in range(n_perm):
        idx = rng.permutation(pooled.shape[1])
        PA = descriptors(pooled[:, idx[:na]])
        PB = descriptors(pooled[:, idx[na:]])
        for k, f in STATS.items():
            if f(PA, PB) >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in STATS}, obs


NG, NM, RHO, NSIL = 50, 4, 0.85, 14
N_ARM, N_PERM, N_SIM = 80, 300, 40
LEVELS = [0.0, 0.3, 0.5, 0.7, 0.85, 1.0]

print("=" * 86)
print("EFFET MINIMAL DETECTABLE — topologie contre reference triviale")
print(f"  n = {N_ARM}/bras, {N_SIM} etudes simulees, {N_PERM} permutations, seuil nominal 0,05")
print("=" * 86)
hdr = f"  {'reactiv.':>9} {'|dC| moyen':>11} " + " ".join(f"{k:>19}" for k in STATS)
print(hdr)
print("  " + "-" * (len(hdr) - 2))

rows = []
for react in LEVELS:
    rng = np.random.default_rng(424242 + int(react * 1000))
    pv = {k: [] for k in STATS}
    dC = []
    for _ in range(N_SIM):
        Xa = make_expression(NG, N_ARM, NM, RHO, NSIL, 0.0, rng)
        Xb = make_expression(NG, N_ARM, NM, RHO, NSIL, react, rng)
        p, _ = perm_test(Xa, Xb, N_PERM, rng)
        for k in STATS:
            pv[k].append(p[k])
        dC.append(float(np.abs(corr_mat(Xa) - corr_mat(Xb)).mean()))
    row = {"reactivation": react, "mean_abs_dC": float(np.mean(dC)),
           "power": {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS}}
    rows.append(row)
    print(f"  {react:>9.2f} {np.mean(dC):>11.4f} "
          + " ".join(f"{row['power'][k]:>19.2f}" for k in STATS))

json.dump(rows, open("mde_results.json", "w"), indent=1)

print("=" * 86)
print("  Lecture :")
print("   - ligne reactiv.=0,00 : taux de faux positifs, doit valoir ~0,05 partout")
print("   - la reference de Frobenius n'utilise AUCUNE topologie")
print("   - si la reference domine, le descripteur topologique n'apporte rien ici")
print("=" * 86)
