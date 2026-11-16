"""
g0_confirm.py — confirmation a effectif renforce du verdict G0.

g0_corrected.py (40 etudes) suggere que l'avantage topologique etabli en
version 2 sur l'effet de BOUCLE ne survit pas aux comptages realistes : a
disruption 0,18, la reference sans topologie atteint 0,85 contre 0,53-0,75 pour
les descripteurs topologiques. L'inverse exact de la version 2.

Avec 40 etudes, l'erreur-type sur une puissance de 0,7 vaut ~0,07 : l'ecart
0,75 vs 0,85 n'est pas concluant. Ce script tranche a 120 etudes
(erreur-type ~0,042) sur les deux niveaux decisifs.

Enjeu : si l'avantage ne survit pas, le verrou G0 du protocole ECHOUE et
l'article doit publier ce resultat negatif, comme il s'y engage.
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


def _pc2(C):
    w = np.clip(np.linalg.eigvalsh(C)[::-1], 0, None)
    return float(w[:2].sum() / max(w.sum(), 1e-12))


def descriptors(X):
    C = np.nan_to_num(np.corrcoef(np.apply_along_axis(rankdata, 1, X)), nan=0.0)
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    D = np.clip(0.5 * (D + D.T), 0.0, None)
    dgms = ripser(D, distance_matrix=True, maxdim=1)["dgms"]
    return landscape(dgms[0]), landscape(dgms[1]), persistence_image(dgms[1]), C


STATS = {
    "topo_sup_H1":   lambda A, B: float(np.abs(A[1] - B[1]).max()),
    "topo_L2_H1":    lambda A, B: float(np.sqrt(((A[1] - B[1]) ** 2).sum())),
    "topo_image_H1": lambda A, B: float(np.abs(A[2] - B[2]).max()),
    "baseline_pc2_var": lambda A, B: float(abs(_pc2(A[3]) - _pc2(B[3]))),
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


def signal_loop(n_samples, n_genes, rng, loadings, disruption=0.0, amp=1.0):
    theta = rng.uniform(0, 2 * np.pi, n_samples)
    a, b = loadings
    X = amp * (np.cos(theta)[:, None] * a[None, :]
               + np.sin(theta)[:, None] * b[None, :])
    nd = int(round(disruption * n_samples))
    if nd > 0:
        iso = rng.standard_normal((nd, n_genes))
        iso *= (np.linalg.norm(X, axis=1).mean()
                / max(np.linalg.norm(iso, axis=1).mean(), 1e-12))
        X[:nd] = iso
    return X.T


def perm_test(Ca, Cb, n_perm, rng):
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


N_PERM, N_SIM, NS, NG = 200, 120, 60, 40
se = np.sqrt(0.5 * 0.5 / N_SIM)
print("=" * 90)
print("CONFIRMATION G0 / CLASSE 2 — effectif renforce")
print(f"  n = {NS}/bras, {NG} genes, {N_SIM} etudes, {N_PERM} permutations")
print(f"  erreur-type maximale sur une puissance : ~{se:.3f}")
print("=" * 90)
hdr = f"  {'disrupt.':>9} " + " ".join(f"{k:>17}" for k in STATS)
print(hdr); print("  " + "-" * (len(hdr) - 2))

rows = []
for dis in [0.0, 0.18]:
    rng = np.random.default_rng(242424 + int(dis * 100))
    pv = {k: [] for k in STATS}
    for _ in range(N_SIM):
        load = (rng.standard_normal(NG), rng.standard_normal(NG))
        Za = signal_loop(NS, NG, rng, load, 0.0)
        Zb = signal_loop(NS, NG, rng, load, dis)
        p = perm_test(to_counts(Za, rng), to_counts(Zb, rng), N_PERM, rng)
        for k in STATS:
            pv[k].append(p[k])
    row = {"disruption": dis,
           "power": {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS},
           "n_sim": N_SIM}
    rows.append(row)
    print(f"  {dis:>9.2f} " + " ".join(f"{row['power'][k]:>17.2f}" for k in STATS))

json.dump(rows, open("g0_confirm.json", "w"), indent=1)

r = rows[-1]["power"]
best_topo = max(r["topo_sup_H1"], r["topo_L2_H1"], r["topo_image_H1"])
base = r["baseline_pc2_var"]
diff = best_topo - base
se_diff = np.sqrt(2) * se
print("=" * 90)
print(f"  meilleur descripteur topologique : {best_topo:.2f}")
print(f"  reference sans topologie         : {base:.2f}")
print(f"  ecart : {diff:+.2f}  (erreur-type de l'ecart ~{se_diff:.3f})")
if diff > 2 * se_diff:
    print("  -> AVANTAGE TOPOLOGIQUE CONFIRME : G0 franchi.")
elif diff < -2 * se_diff:
    print("  -> LA REFERENCE DOMINE : G0 ECHOUE pour la classe 2.")
else:
    print("  -> AUCUN AVANTAGE DEMONTRABLE : G0 ECHOUE (non-superiorite).")
print("=" * 90)
