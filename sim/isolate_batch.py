"""
isolate_batch.py — isoler la cause de l'invalidite observee en G0 / classe 2.

realistic_g0.py a produit, SOUS L'HYPOTHESE NULLE (aucun effet injecte), des taux
de faux positifs de 0,43 (paysage sup) et 0,37 (paysage L2) au seuil nominal 0,05,
en vue echantillon. C'est une invalidite massive, pas une perte de puissance.

Deux causes candidates, a departager avant toute conclusion :
  (A) l'effet de LOT confondu avec le bras (add_batch applique par bras) ;
  (B) la couche de comptage elle-meme (surdispersion, abandons, taille de
      librairie), independamment du lot.

Plan factoriel 2x2 : {lot, sans lot} x {comptages, signal continu}.
On ne mesure que la ligne d'effet nul : seule la calibration est en question.

La §5.4 de la version 2 du manuscrit conclut que le test de permutation est
valide. Cette conclusion n'a ete etablie que sur le modele gaussien sans lot
confondu. Si (A) est la cause, cette section est a corriger.
"""
import json
import numpy as np
from scipy.stats import rankdata
from ripser import ripser

GRID = np.linspace(0.0, 2.0, 160)
K_MAX = 5
_PI_X, _PI_Y = np.meshgrid(np.linspace(0, 2, 20), np.linspace(0, 1.2, 20))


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


def spearman_corr(X):
    return np.nan_to_num(np.corrcoef(np.apply_along_axis(rankdata, 1, X)), nan=0.0)


def to_dist(C):
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


def descriptors(X):
    C = spearman_corr(X)
    dgms = ripser(to_dist(C), distance_matrix=True, maxdim=1)["dgms"]
    return landscape(dgms[0]), landscape(dgms[1]), persistence_image(dgms[1]), C


STATS = {
    "topo_sup_H1":   lambda A, B: float(np.abs(A[1] - B[1]).max()),
    "topo_L2_H1":    lambda A, B: float(np.sqrt(((A[1] - B[1]) ** 2).sum())),
    "topo_image_H1": lambda A, B: float(np.abs(A[2] - B[2]).max()),
    "baseline_pc2_var": lambda A, B: float(abs(_pc2(A[3]) - _pc2(B[3]))),
}


def _pc2(C):
    w = np.clip(np.linalg.eigvalsh(C)[::-1], 0, None)
    return float(w[:2].sum() / max(w.sum(), 1e-12))


def to_counts(Z, rng, phi=0.3, base=60.0, dropout_mid=3.0):
    mu = base * np.exp(0.6 * (Z - Z.mean()))
    mu = mu * rng.lognormal(0.0, 0.35, size=(1, Z.shape[1]))
    gam = rng.gamma(1.0 / phi, mu * phi)
    counts = rng.poisson(gam).astype(float)
    p_drop = 1.0 / (1.0 + np.exp((np.log1p(counts) - dropout_mid) * 2.2))
    counts[rng.random(counts.shape) < p_drop] = 0.0
    return counts


def add_batch(counts, rng, batch_sd):
    if batch_sd <= 0:
        return counts
    return counts * rng.lognormal(0.0, batch_sd, size=(counts.shape[0], 1))


def normalize(counts, min_count=10):
    keep = counts.sum(axis=1) >= min_count
    c = counts[keep] if keep.sum() >= 12 else counts
    cpm = c / np.maximum(c.sum(axis=0, keepdims=True), 1.0) * 1e6
    return np.log1p(cpm)


def signal_loop(n_samples, n_genes, rng, amp=1.0):
    theta = rng.uniform(0, 2 * np.pi, n_samples)
    a, b = rng.standard_normal(n_genes), rng.standard_normal(n_genes)
    X = amp * (np.cos(theta)[:, None] * a[None, :]
               + np.sin(theta)[:, None] * b[None, :])
    return X.T                                   # genes x samples


def perm_test(Ya, Yb, n_perm, rng):
    na = Ya.shape[1]
    pool = np.hstack([Ya, Yb])
    A, B = descriptors(Ya.T), descriptors(Yb.T)
    obs = {k: f(A, B) for k, f in STATS.items()}
    cnt = {k: 0 for k in STATS}
    for _ in range(n_perm):
        idx = rng.permutation(pool.shape[1])
        PA = descriptors(pool[:, idx[:na]].T)
        PB = descriptors(pool[:, idx[na:]].T)
        for k, f in STATS.items():
            if f(PA, PB) >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in STATS}


N_PERM, N_SIM = 200, 60
CELLS = [("signal continu, sans lot", False, 0.0),
         ("signal continu, LOT confondu", False, 0.45),
         ("comptages, sans lot", True, 0.0),
         ("comptages, LOT confondu", True, 0.45)]

print("=" * 92)
print("ISOLATION — taux de faux positifs SOUS H0, vue echantillon")
print(f"  n = 60/bras, 40 genes, {N_SIM} etudes, {N_PERM} permutations")
print("  Attendu si le test est valide : 0,05 partout "
      f"(erreur-type ~{np.sqrt(0.05*0.95/N_SIM):.3f})")
print("=" * 92)
hdr = f"  {'cellule':>32} " + " ".join(f"{k:>17}" for k in STATS)
print(hdr); print("  " + "-" * (len(hdr) - 2))

out = []
for label, counts_on, bsd in CELLS:
    rng = np.random.default_rng(246810 + int(bsd * 100) + (1 if counts_on else 0))
    pv = {k: [] for k in STATS}
    for _ in range(N_SIM):
        Za = signal_loop(60, 40, rng)
        Zb = signal_loop(60, 40, rng)
        if counts_on:
            Ya = normalize(add_batch(to_counts(Za, rng), rng, bsd))
            Yb = normalize(add_batch(to_counts(Zb, rng), rng, bsd))
        else:
            Ya = add_batch(np.exp(Za), rng, bsd)
            Yb = add_batch(np.exp(Zb), rng, bsd)
            Ya, Yb = np.log1p(Ya), np.log1p(Yb)
        n = min(Ya.shape[0], Yb.shape[0])
        p = perm_test(Ya[:n], Yb[:n], N_PERM, rng)
        for k in STATS:
            pv[k].append(p[k])
    row = {"cellule": label, "counts": counts_on, "batch_sd": bsd,
           "fpr": {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS}}
    out.append(row)
    print(f"  {label:>32} " + " ".join(f"{row['fpr'][k]:>17.2f}" for k in STATS))

json.dump(out, open("isolate_batch.json", "w"), indent=1)
print("=" * 92)
print("  Lecture : comparer les lignes 'sans lot' et 'LOT confondu' a comptages")
print("  egaux. Si l'invalidite suit le lot et non les comptages, la cause est (A).")
print("=" * 92)
