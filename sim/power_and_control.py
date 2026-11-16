"""
power_and_control.py

(A) ANALYSE DE PUISSANCE pre-specifiee : combien d'echantillons par bras faut-il
    pour detecter un deplacement topologique d'amplitude donnee, compte tenu de la
    charge de tests multiples du protocole ?

(B) CONTROLE POSITIF : le pipeline detecte-t-il un effet CONNU qu'on lui injecte ?
    Sans cette verification, un resultat negatif sur donnees reelles est
    ininterpretable — on ne saurait pas distinguer « pas d'effet » de
    « pipeline aveugle ».

Statistique : distance de paysage de persistance en NORME SUP.
C'est la seule pour laquelle la chaine de stabilite se referme
(Bubenik 2015, Thm 5.2 : Lambda_inf(D,D') <= W_inf(D,D')). La distance L^2
n'est stable que sous une hypothese de persistance totale bornee (Thm 5.5),
non verifiable sur donnees transcriptomiques.

Modele generatif de l'effet (motive biologiquement, non supposé vrai) :
  un agent hypomethylant reactive des genes reduits au silence. Dans le bras non
  traite, un sous-ensemble de genes est decorrele (bruit seul) ; dans le bras
  traite, une fraction `reactivation` de ces genes rejoint un module de
  co-expression. L'effet est donc une RE-STRUCTURATION, pas un ajout de bruit.
"""
import json
import numpy as np
from ripser import ripser

# ---------------------------------------------------------------- generateur
def make_expression(n_genes, n_samples, n_modules, rho, n_silenced,
                    reactivation, rng):
    """reactivation = 0.0 -> bras non traite ; > 0 -> fraction reactivee."""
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
        if i < n_react:                      # gene reactive : rejoint module 0
            rows.append((rho * latents[0] + np.sqrt(1 - rho ** 2) * noise)[None, :])
        else:                                # gene silencieux : bruit pur
            rows.append(noise[None, :])
    return np.vstack(rows)


def corr_to_dist(X):
    C = np.nan_to_num(np.corrcoef(X), nan=0.0)
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


# ----------------------------------------------------- paysages de persistance
GRID = np.linspace(0.0, 2.0, 160)
K_MAX = 5


def landscape(dgm, grid=GRID, k_max=K_MAX):
    """Renvoie un tableau (k_max, len(grid)) des k premieres fonctions paysage."""
    dgm = dgm[np.isfinite(dgm[:, 1])]
    if len(dgm) == 0:
        return np.zeros((k_max, len(grid)))
    b, d = dgm[:, 0][:, None], dgm[:, 1][:, None]
    tent = np.maximum(0.0, np.minimum(grid[None, :] - b, d - grid[None, :]))
    tent = np.sort(tent, axis=0)[::-1]                    # decroissant
    out = np.zeros((k_max, len(grid)))
    out[:min(k_max, tent.shape[0])] = tent[:k_max]
    return out


def landscape_sup_dist(L1, L2):
    """Distance de paysage en norme sup — la statistique a chaine de stabilite
    intacte."""
    return float(np.max(np.abs(L1 - L2)))


def landscape_l2_dist(L1, L2):
    """Variante L^2, conservee comme statistique SECONDAIRE uniquement."""
    return float(np.sqrt(np.sum((L1 - L2) ** 2) * (GRID[1] - GRID[0])))


def group_landscape(X, maxdim=1):
    dgms = ripser(corr_to_dist(X), distance_matrix=True, maxdim=maxdim)["dgms"]
    return np.vstack([landscape(dgms[0]), landscape(dgms[1])])


# ------------------------------------------------------------ test permutation
def permutation_test(Xa, Xb, n_perm, rng, stat=landscape_sup_dist):
    """Permute les ETIQUETTES d'echantillon et recalcule la matrice de
    correlation a chaque fois — c'est le bon modele nul pour la vue gene."""
    na = Xa.shape[1]
    pooled = np.hstack([Xa, Xb])
    obs = stat(group_landscape(Xa), group_landscape(Xb))
    count = 0
    for _ in range(n_perm):
        idx = rng.permutation(pooled.shape[1])
        pa, pb = pooled[:, idx[:na]], pooled[:, idx[na:]]
        if stat(group_landscape(pa), group_landscape(pb)) >= obs:
            count += 1
    return obs, (count + 1) / (n_perm + 1)


# ----------------------------------------------------------------- parametres
N_GENES, N_MODULES, RHO, N_SILENCED = 50, 4, 0.85, 14
N_PERM = 500
N_SIM = 32

# charge de tests multiples du protocole : 2 vues x 3 vectorisations x 3 valeurs de k
N_TESTS = 2 * 3 * 3
ALPHA_NOM = 0.05
ALPHA_CORR = ALPHA_NOM / N_TESTS

results = {"n_tests": N_TESTS, "alpha_nom": ALPHA_NOM,
           "alpha_corr": ALPHA_CORR, "n_perm": N_PERM, "n_sim": N_SIM,
           "power": [], "positive_control": {}, "null_calibration": {}}

print("=" * 74)
print("(A) ANALYSE DE PUISSANCE — statistique : paysage, norme sup")
print("=" * 74)
print(f"  tests du protocole = {N_TESTS}   alpha corrige = {ALPHA_CORR:.4f}")
print(f"  permutations = {N_PERM}  (p minimal atteignable = {1/(N_PERM+1):.4f})")
print(f"  {N_SIM} etudes simulees par cellule\n")
print(f"  {'n/bras':>7} {'reactiv.':>9} {'puiss.@0.05':>12} {'puiss.@corr':>12}")
print("  " + "-" * 44)

for n_arm in [20, 40, 80, 160]:
    for react in [0.35, 0.70]:
        rng = np.random.default_rng(1000 + n_arm * 10 + int(react * 100))
        pvals = []
        for s in range(N_SIM):
            Xa = make_expression(N_GENES, n_arm, N_MODULES, RHO, N_SILENCED,
                                 0.0, rng)
            Xb = make_expression(N_GENES, n_arm, N_MODULES, RHO, N_SILENCED,
                                 react, rng)
            _, p = permutation_test(Xa, Xb, N_PERM, rng)
            pvals.append(p)
        pvals = np.array(pvals)
        pw_nom = float((pvals < ALPHA_NOM).mean())
        pw_corr = float((pvals < ALPHA_CORR).mean())
        results["power"].append({"n_arm": n_arm, "reactivation": react,
                                 "power_nominal": pw_nom,
                                 "power_corrected": pw_corr,
                                 "median_p": float(np.median(pvals))})
        print(f"  {n_arm:>7} {react:>9.2f} {pw_nom:>12.2f} {pw_corr:>12.2f}")

# ------------------------------------------------------- (B) controle positif
print("\n" + "=" * 74)
print("(B) CONTROLE POSITIF — le pipeline voit-il un effet injecte massif ?")
print("=" * 74)

rng = np.random.default_rng(777)
pc_p, pc_obs = [], []
for s in range(16):
    Xa = make_expression(N_GENES, 80, N_MODULES, RHO, N_SILENCED, 0.0, rng)
    Xb = make_expression(N_GENES, 80, N_MODULES, RHO, N_SILENCED, 1.0, rng)
    o, p = permutation_test(Xa, Xb, N_PERM, rng)
    pc_p.append(p); pc_obs.append(o)
pc_p = np.array(pc_p)
results["positive_control"] = {
    "reactivation": 1.0, "n_arm": 80, "n_sim": 16,
    "detection_rate_corrected": float((pc_p < ALPHA_CORR).mean()),
    "median_p": float(np.median(pc_p)),
    "median_stat": float(np.median(pc_obs)),
}
print(f"  reactivation complete, n=80/bras, {len(pc_p)} etudes")
print(f"  taux de detection au seuil corrige : {(pc_p < ALPHA_CORR).mean():.2f}")
print(f"  p median : {np.median(pc_p):.4f}")
print(f"  statistique mediane : {np.median(pc_obs):.4f}")

# --------------------------------------------- (C) calibration sous l'hypothese nulle
print("\n" + "=" * 74)
print("(C) CALIBRATION SOUS H0 — le test est-il valide quand il n'y a RIEN ?")
print("=" * 74)

rng = np.random.default_rng(31337)
null_p = []
for s in range(40):
    Xa = make_expression(N_GENES, 80, N_MODULES, RHO, N_SILENCED, 0.0, rng)
    Xb = make_expression(N_GENES, 80, N_MODULES, RHO, N_SILENCED, 0.0, rng)
    _, p = permutation_test(Xa, Xb, N_PERM, rng)
    null_p.append(p)
null_p = np.array(null_p)
results["null_calibration"] = {
    "n_sim": 40,
    "false_positive_rate_nominal": float((null_p < ALPHA_NOM).mean()),
    "median_p": float(np.median(null_p)),
}
print(f"  taux de faux positifs au seuil nominal 0,05 : "
      f"{(null_p < ALPHA_NOM).mean():.3f}  (attendu ~0,05)")
print(f"  p median sous H0 : {np.median(null_p):.3f}  (attendu ~0,5)")

json.dump(results, open("power_results.json", "w"), indent=1)
print("\n  -> power_results.json")
print("=" * 74)
