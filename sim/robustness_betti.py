"""
robustness_betti.py — le constat de la v1 (beta1 du bruit >> beta1 de la structure)
tient-il hors du reglage unique utilise pour la figure ?

Balayage : n_genes x n_samples x rho x n_modules.
Un constat qui ne survit pas au balayage est un artefact de reglage, pas un resultat.
"""
import itertools
import json
import numpy as np
from ripser import ripser

rng_global = np.random.default_rng(20261026)


def modular_expression(n_genes, n_samples, n_modules, rho, seed):
    r = np.random.default_rng(seed)
    sizes = [n_genes // n_modules] * n_modules
    sizes[-1] += n_genes - sum(sizes)
    blocks = []
    for s in sizes:
        latent = r.standard_normal(n_samples)
        noise = r.standard_normal((s, n_samples))
        blocks.append(rho * latent[None, :] + np.sqrt(1 - rho ** 2) * noise)
    return np.vstack(blocks)


def corr_to_dist(X):
    C = np.nan_to_num(np.corrcoef(X), nan=0.0)
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


def max_betti1(D):
    dgm = ripser(D, distance_matrix=True, maxdim=1)["dgms"][1]
    dgm = dgm[np.isfinite(dgm[:, 1])]
    if len(dgm) == 0:
        return 0
    grid = np.linspace(0, 2.0, 300)
    b, d = dgm[:, 0][:, None], dgm[:, 1][:, None]
    return int(((b <= grid[None, :]) & (grid[None, :] < d)).sum(axis=0).max())


GENES = [40, 60, 100]
SAMPLES = [30, 80, 200]
RHOS = [0.5, 0.7, 0.85, 0.95]
MODULES = [2, 4, 8]
N_REP = 5

rows = []
for ng, ns, rho, nm in itertools.product(GENES, SAMPLES, RHOS, MODULES):
    if ng // nm < 3:
        continue
    mods, rnds = [], []
    for k in range(N_REP):
        seed = int(rng_global.integers(0, 2 ** 31))
        X = modular_expression(ng, ns, nm, rho, seed)
        mods.append(max_betti1(corr_to_dist(X)))
        r = np.random.default_rng(seed + 1)
        Xr = np.array([r.permutation(row) for row in X])
        rnds.append(max_betti1(corr_to_dist(Xr)))
    rows.append({
        "n_genes": ng, "n_samples": ns, "rho": rho, "n_modules": nm,
        "b1_mod": float(np.mean(mods)), "b1_mod_sd": float(np.std(mods)),
        "b1_rnd": float(np.mean(rnds)), "b1_rnd_sd": float(np.std(rnds)),
        "ratio": float(np.mean(rnds) / max(np.mean(mods), 1e-9)),
    })

json.dump(rows, open("robustness_betti.json", "w"), indent=1)

ratios = np.array([r["ratio"] for r in rows])
inverted = [r for r in rows if r["b1_rnd"] <= r["b1_mod"]]

print("=" * 72)
print("ROBUSTESSE DU CONSTAT beta1  (bruit vs structure)")
print("=" * 72)
print(f"  configurations testees            : {len(rows)}  ({N_REP} replicats chacune)")
print(f"  ratio beta1(bruit)/beta1(structure)")
print(f"    median                          : {np.median(ratios):.1f}")
print(f"    minimum                         : {ratios.min():.1f}")
print(f"    maximum                         : {ratios.max():.1f}")
print(f"  configurations ou le constat s'inverse : {len(inverted)}")
print("-" * 72)
print("  Dependance a n_samples (ratio median) :")
for ns in SAMPLES:
    sub = [r["ratio"] for r in rows if r["n_samples"] == ns]
    print(f"    n_samples = {ns:4d} : {np.median(sub):6.1f}")
print("  Dependance a rho (ratio median) :")
for rho in RHOS:
    sub = [r["ratio"] for r in rows if r["rho"] == rho]
    print(f"    rho = {rho:4.2f}      : {np.median(sub):6.1f}")
print("  Dependance a n_genes (ratio median) :")
for ng in GENES:
    sub = [r["ratio"] for r in rows if r["n_genes"] == ng]
    print(f"    n_genes = {ng:4d}   : {np.median(sub):6.1f}")
print("=" * 72)
if inverted:
    print("  *** CONSTAT NON UNIVERSEL — configurations inversees :")
    for r in inverted[:10]:
        print(f"      {r}")
else:
    print("  CONSTAT ROBUSTE sur tout le domaine balaye.")
print("=" * 72)
