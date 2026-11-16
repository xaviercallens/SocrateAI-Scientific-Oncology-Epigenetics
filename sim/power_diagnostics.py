"""
power_diagnostics.py — deux anomalies de power_and_control.py a elucider.

ANOMALIE 1 : la puissance n'augmente pas avec n (0,06 a n=20 ; 0,09 a n=160),
  alors que le controle positif est detecte a 100 %. Hypothese : la statistique
  en NORME SUP est un maximum, donc dominee par la plus grande caracteristique
  (la structure modulaire globale, inchangee par le traitement). Elle serait
  stable mais peu sensible. Test : comparer sup-norme / L^2 / H1 seul.

ANOMALIE 2 : p median sous H0 = 0,31 au lieu de 0,5. Hypothese : les deux bras
  sont engendres avec des variables latentes INDEPENDANTES — un effet de cohorte.
  La permutation des etiquettes d'echantillon ne protege pas contre une
  variabilite de niveau cohorte. Test : comparer un nul echangeable (latentes
  partagees) et un nul de cohorte (latentes independantes).

Si l'anomalie 2 se confirme, le plan de permutation du protocole est invalide
pour des donnees multi-cohortes, ce qui doit figurer dans le manuscrit.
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


def corr_to_dist(X):
    C = np.nan_to_num(np.corrcoef(X), nan=0.0)
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


def landscapes_by_degree(X):
    dgms = ripser(corr_to_dist(X), distance_matrix=True, maxdim=1)["dgms"]
    return landscape(dgms[0]), landscape(dgms[1])


STATS = {
    "sup_H0H1": lambda a, b: max(np.abs(a[0] - b[0]).max(), np.abs(a[1] - b[1]).max()),
    "sup_H1":   lambda a, b: float(np.abs(a[1] - b[1]).max()),
    "L2_H0H1":  lambda a, b: float(np.sqrt(((a[0] - b[0]) ** 2).sum()
                                           + ((a[1] - b[1]) ** 2).sum())),
    "L2_H1":    lambda a, b: float(np.sqrt(((a[1] - b[1]) ** 2).sum())),
}


def make_expression(n_genes, n_samples, n_modules, rho, n_silenced,
                    reactivation, rng, latents=None):
    """latents fourni -> bras partageant la meme realisation latente."""
    sizes = [(n_genes - n_silenced) // n_modules] * n_modules
    sizes[-1] += (n_genes - n_silenced) - sum(sizes)
    if latents is None:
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
    return np.vstack(rows), latents


def perm_test_multi(Xa, Xb, n_perm, rng):
    """Un seul passage de permutations, p-valeur pour CHAQUE statistique."""
    na = Xa.shape[1]
    pooled = np.hstack([Xa, Xb])
    La, Lb = landscapes_by_degree(Xa), landscapes_by_degree(Xb)
    obs = {k: f(La, Lb) for k, f in STATS.items()}
    cnt = {k: 0 for k in STATS}
    for _ in range(n_perm):
        idx = rng.permutation(pooled.shape[1])
        Pa, Pb = pooled[:, idx[:na]], pooled[:, idx[na:]]
        LPa, LPb = landscapes_by_degree(Pa), landscapes_by_degree(Pb)
        for k, f in STATS.items():
            if f(LPa, LPb) >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in STATS}


NG, NM, RHO, NSIL = 50, 4, 0.85, 14
N_PERM, N_SIM = 400, 40
out = {}

# ---------------------------------------------- ANOMALIE 1 : sensibilite
print("=" * 78)
print("ANOMALIE 1 — sensibilite comparee des statistiques (effet reel present)")
print("=" * 78)
print(f"  {'n/bras':>7} {'react':>6} " + " ".join(f"{k:>10}" for k in STATS))
print("  " + "-" * 62)
anom1 = []
for n_arm in [40, 160]:
    for react in [0.5]:
        rng = np.random.default_rng(5000 + n_arm)
        pv = {k: [] for k in STATS}
        for _ in range(N_SIM):
            Xa, _ = make_expression(NG, n_arm, NM, RHO, NSIL, 0.0, rng)
            Xb, _ = make_expression(NG, n_arm, NM, RHO, NSIL, react, rng)
            p = perm_test_multi(Xa, Xb, N_PERM, rng)
            for k in STATS:
                pv[k].append(p[k])
        row = {k: float((np.array(pv[k]) < 0.05).mean()) for k in STATS}
        anom1.append({"n_arm": n_arm, "react": react, "power_nominal": row})
        print(f"  {n_arm:>7} {react:>6.2f} " + " ".join(f"{row[k]:>10.2f}" for k in STATS))
out["anomalie1_sensibilite"] = anom1

# ---------------------------------------------- ANOMALIE 2 : validite du nul
print("\n" + "=" * 78)
print("ANOMALIE 2 — validite du test de permutation selon le modele nul")
print("=" * 78)
anom2 = {}
for label, shared in [("nul echangeable (latentes partagees)", True),
                      ("nul de cohorte (latentes independantes)", False)]:
    rng = np.random.default_rng(90210)
    pv = {k: [] for k in STATS}
    for _ in range(N_SIM):
        Xa, lat = make_expression(NG, 80, NM, RHO, NSIL, 0.0, rng)
        Xb, _ = make_expression(NG, 80, NM, RHO, NSIL, 0.0, rng,
                                latents=lat if shared else None)
        p = perm_test_multi(Xa, Xb, N_PERM, rng)
        for k in STATS:
            pv[k].append(p[k])
    anom2[label] = {k: {"fpr_0.05": float((np.array(pv[k]) < 0.05).mean()),
                        "median_p": float(np.median(pv[k]))} for k in STATS}
    print(f"\n  {label}  ({N_SIM} etudes, n=80/bras)")
    print(f"    {'statistique':>10} {'FPR@0.05':>10} {'p median':>10}  (attendu : 0,05 et 0,50)")
    for k in STATS:
        v = anom2[label][k]
        print(f"    {k:>10} {v['fpr_0.05']:>10.3f} {v['median_p']:>10.3f}")
out["anomalie2_validite_nul"] = anom2

json.dump(out, open("power_diagnostics.json", "w"), indent=1)
print("\n  -> power_diagnostics.json")
print("=" * 78)
