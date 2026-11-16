"""
fix_null.py — diagnostic final et correctif.

isolate_batch.py a montre que l'invalidite (faux positifs 0,48-0,58 au lieu de
0,05) suit la couche de COMPTAGE et non le lot confondu. L'hypothese du lot est
refutee.

Diagnostic propose : dans realistic_g0.py et isolate_batch.py, chaque bras est
normalise SEPAREMENT — filtrage des genes faiblement exprimes puis log-CPM,
appliques a Ya et Yb independamment. Le filtrage retient donc un ENSEMBLE DE
GENES DIFFERENT par bras, et la statistique observee compare deux matrices dont
les lignes ne se correspondent pas. Les permutations, elles, brassent la matrice
deja normalisee. Le nul ne reproduit pas le pipeline : c'est un decalage
pipeline/nul, pas un defaut de l'homologie persistante.

Trois variantes testees, ligne d'effet nul uniquement :
  (i)   normalisation PAR BRAS          -> doit reproduire l'invalidite
  (ii)  normalisation CONJOINTE         -> correctif minimal
  (iii) normalisation DANS LA BOUCLE    -> etalon-or : la permutation englobe
                                           tout le pretraitement

Si (ii) et (iii) retournent a 0,05, le diagnostic est confirme et la regle
methodologique qui en decoule entre au protocole.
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


def spearman_corr(X):
    return np.nan_to_num(np.corrcoef(np.apply_along_axis(rankdata, 1, X)), nan=0.0)


def to_dist(C):
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


def descriptors(X):
    dgms = ripser(to_dist(spearman_corr(X)), distance_matrix=True, maxdim=1)["dgms"]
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


def signal_loop(n_samples, n_genes, rng, amp=1.0):
    theta = rng.uniform(0, 2 * np.pi, n_samples)
    a, b = rng.standard_normal(n_genes), rng.standard_normal(n_genes)
    X = amp * (np.cos(theta)[:, None] * a[None, :]
               + np.sin(theta)[:, None] * b[None, :])
    return X.T


def test_per_arm(Ca, Cb, n_perm, rng):
    """(i) chaque bras normalise separement, permutation sur le resultat."""
    Ya, Yb = normalize(Ca), normalize(Cb)
    n = min(Ya.shape[0], Yb.shape[0])
    Ya, Yb = Ya[:n], Yb[:n]
    na = Ya.shape[1]
    pool = np.hstack([Ya, Yb])
    A, B = descriptors(Ya.T), descriptors(Yb.T)
    obs = {k: f(A, B) for k, f in STATS.items()}
    cnt = {k: 0 for k in STATS}
    for _ in range(n_perm):
        idx = rng.permutation(pool.shape[1])
        PA, PB = descriptors(pool[:, idx[:na]].T), descriptors(pool[:, idx[na:]].T)
        for k, f in STATS.items():
            if f(PA, PB) >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in STATS}


def test_joint(Ca, Cb, n_perm, rng):
    """(ii) comptages concatenes puis normalises UNE FOIS, ensemble."""
    na = Ca.shape[1]
    Y = normalize(np.hstack([Ca, Cb]))
    A, B = descriptors(Y[:, :na].T), descriptors(Y[:, na:].T)
    obs = {k: f(A, B) for k, f in STATS.items()}
    cnt = {k: 0 for k in STATS}
    for _ in range(n_perm):
        idx = rng.permutation(Y.shape[1])
        PA, PB = descriptors(Y[:, idx[:na]].T), descriptors(Y[:, idx[na:]].T)
        for k, f in STATS.items():
            if f(PA, PB) >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in STATS}


def test_in_loop(Ca, Cb, n_perm, rng):
    """(iii) etalon-or : la permutation porte sur les COMPTAGES BRUTS et la
    normalisation est refaite a chaque permutation, exactement comme sur les
    donnees observees."""
    na = Ca.shape[1]
    pool = np.hstack([Ca, Cb])

    def stat_from_counts(Pa, Pb):
        Ya, Yb = normalize(Pa), normalize(Pb)
        n = min(Ya.shape[0], Yb.shape[0])
        return descriptors(Ya[:n].T), descriptors(Yb[:n].T)

    A, B = stat_from_counts(Ca, Cb)
    obs = {k: f(A, B) for k, f in STATS.items()}
    cnt = {k: 0 for k in STATS}
    for _ in range(n_perm):
        idx = rng.permutation(pool.shape[1])
        PA, PB = stat_from_counts(pool[:, idx[:na]], pool[:, idx[na:]])
        for k, f in STATS.items():
            if f(PA, PB) >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in STATS}


N_PERM, N_SIM = 200, 40
VARIANTS = [("(i)   normalisation PAR BRAS", test_per_arm),
            ("(ii)  normalisation CONJOINTE", test_joint),
            ("(iii) normalisation DANS LA BOUCLE", test_in_loop)]

print("=" * 86)
print("CORRECTIF — taux de faux positifs SOUS H0, comptages, SANS lot, vue echantillon")
print(f"  n = 60/bras, 40 genes, {N_SIM} etudes, {N_PERM} permutations")
print(f"  Attendu si valide : 0,05  (erreur-type ~{np.sqrt(0.05*0.95/N_SIM):.3f})")
print("=" * 86)
hdr = f"  {'variante':>36} " + " ".join(f"{k:>16}" for k in STATS)
print(hdr); print("  " + "-" * (len(hdr) - 2))

out = []
for label, fn in VARIANTS:
    rng = np.random.default_rng(99001 + len(label))
    pv = {k: [] for k in STATS}
    for _ in range(N_SIM):
        Ca = to_counts(signal_loop(60, 40, rng), rng)
        Cb = to_counts(signal_loop(60, 40, rng), rng)
        p = fn(Ca, Cb, N_PERM, rng)
        for k in STATS:
            pv[k].append(p[k])
    row = {"variante": label,
           "fpr": {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS}}
    out.append(row)
    print(f"  {label:>36} " + " ".join(f"{row['fpr'][k]:>16.2f}" for k in STATS))

json.dump(out, open("fix_null.json", "w"), indent=1)
print("=" * 86)
print("  Si (ii) et (iii) reviennent a 0,05, la cause est le decalage")
print("  pipeline/nul et non l'homologie persistante.")
print("=" * 86)
