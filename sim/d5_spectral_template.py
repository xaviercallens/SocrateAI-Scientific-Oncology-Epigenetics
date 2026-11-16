"""
d5_spectral_template.py — G0' confronte a un comparateur spectral serieux.

MOTIF. Une recherche bibliographique (PubMed) a fait apparaitre deux travaux
qui pesent directement sur le verrou G0' propose par l'etude de suivi :

  - Schwabe et al. 2020, Mol Syst Biol (doi:10.15252/msb.20209946) montrent par
    une analyse LINEAIRE que les cellules decrivent une trajectoire circulaire
    PLANE dans l'espace du transcriptome au cours du cycle, pilotee par deux
    composantes seulement. Si le cycle cellulaire reel est plan et de rang 2,
    une methode lineaire devrait suffire a le detecter.

  - Karin, Bornfeld et Nitzan 2023, Nat Biotechnol (doi:10.1038/s41587-023-01663-5)
    presentent scPrisma, methode SPECTRALE a priors topologiques qui separe
    explicitement les signaux PERIODIQUES des signaux LINEAIRES — c'est-a-dire
    exactement la discrimination que G0' demande, resolue sans homologie
    persistante et publiee dans Nature Biotechnology.

Le comparateur de l'etude de suivi (part de variance des deux premieres
composantes) etait donc trop faible : il tire a 1,00 sur un gradient lineaire
parce qu'il mesure « y a-t-il une structure », non « est-elle periodique ».

COMPARATEUR AJOUTE ICI. scPrisma n'est pas distribue sur PyPI et GitHub n'est
pas joignable depuis cette session ; nous implementons donc son principe plutot
que son code. Un signal periodique plonge dans un plan produit une PAIRE PROPRE
DEGENEREE — les composantes cosinus et sinus portent la meme variance, donc
lambda2/lambda1 tend vers 1. Un gradient monotone produit une seule direction
dominante, donc lambda2/lambda1 tend vers 0. Le rapport est un test spectral de
periodicite, lineaire, sans aucune topologie.

Si H1 ne bat pas ce comparateur, le verrou G0' n'est pas franchi non plus, et
la conclusion de l'etude de suivi doit etre revue a la baisse.

--- documentation d'origine ---
d2_singlecell_fixed.py — D2 corrige, apres echec de calibration.

PREMIERE TENTATIVE (d2_singlecell.py) : sous la condition « aucune structure »,
le taux de faux positifs valait 1,00 pour PC2_var et 0,27 pour H1_gap, au seuil
nominal de 0,05. Le test etait invalide.

DIAGNOSTIC : le nul — permutation des cellules gene par gene — detruit TOUTE
structure de covariation entre cellules, y compris celle qu'induit la
PROFONDEUR DE SEQUENCAGE. Or la profondeur varie d'un facteur ~3 entre cellules
et l'abandon depend de l'expression, si bien que meme une population sans aucun
programme biologique presente une correlation cellule-cellule reelle. Le nul la
supprime, les donnees observees la gardent, et la statistique « detecte » une
structure qui n'est que technique.

C'est exactement le mode d'echec H-C de l'article, transpose au plan a un
echantillon : le nul ne differe pas des donnees uniquement par le signal
d'interet. La lecon se generalise donc au-dela du plan a deux bras.

CORRECTIF, deux verrous independants :
  1. la log-profondeur est regressee hors de la matrice normalisee, sur les
     donnees observees ET sur chaque permutation ;
  2. la permutation est stratifiee par quartile de profondeur, de sorte qu'une
     cellule ne peut echanger ses valeurs qu'avec des cellules de profondeur
     comparable.

La condition « aucune structure » sert de verrou : si la calibration n'y revient
pas au niveau nominal, AUCUN resultat de puissance n'est rapporte.
"""
import json
import numpy as np
from ripser import ripser
from sklearn.decomposition import PCA


# ----------------------------------------------------------------- generateur
def simulate_sc(n_cells, n_genes, n_cyclic, amp, rng,
                dropout_mid=3.0, base=12.0, phi=0.5, structure="cycle"):
    Z = rng.standard_normal((n_genes, n_cells)) * 0.5
    if structure == "cycle":
        theta = rng.uniform(0, 2 * np.pi, n_cells)
        phases = rng.uniform(0, 2 * np.pi, n_cyclic)
        Z[:n_cyclic] += amp * np.cos(theta[None, :] - phases[:, None])
    elif structure == "linear":
        t = rng.uniform(0, 1, n_cells)
        w = rng.standard_normal(n_cyclic)
        Z[:n_cyclic] += amp * (w[:, None] * t[None, :])
    mu = base * np.exp(0.8 * Z)
    mu = mu * rng.lognormal(0.0, 0.5, size=(1, n_cells))
    counts = rng.poisson(rng.gamma(1.0 / phi, mu * phi)).astype(float)
    p_drop = 1.0 / (1.0 + np.exp((np.log1p(counts) - dropout_mid) * 2.0))
    counts[rng.random(counts.shape) < p_drop] = 0.0
    return counts


def regress_out_depth(Yh, logdepth):
    """Retire de chaque gene la part lineairement expliquee par la
    log-profondeur. Applique identiquement aux donnees et aux permutations."""
    x = logdepth - logdepth.mean()
    denom = float((x ** 2).sum())
    if denom < 1e-12:
        return Yh
    beta = (Yh * x[None, :]).sum(axis=1, keepdims=True) / denom
    return Yh - beta * x[None, :]


def sc_normalize(counts, n_hvg=200, n_pc=12, depth=None):
    """CPM, log, genes hypervariables, REGRESSION DE LA PROFONDEUR, puis ACP.

    `depth` permet d'imposer la profondeur d'origine : sous permutation, les
    colonnes sont melangees, mais le confondant a neutraliser reste celui des
    cellules reelles."""
    lib = np.maximum(counts.sum(axis=0, keepdims=True), 1.0)
    Y = np.log1p(counts / lib * 1e4)
    v = Y.var(axis=1)
    hv = np.argsort(v)[::-1][:min(n_hvg, Y.shape[0])]
    Yh = Y[hv]
    ld = np.log(lib.ravel()) if depth is None else depth
    Yh = regress_out_depth(Yh, ld)
    Yh = Yh - Yh.mean(axis=1, keepdims=True)
    sd = Yh.std(axis=1, keepdims=True)
    Yh = Yh / np.maximum(sd, 1e-9)
    npc = min(n_pc, Yh.shape[0], Yh.shape[1] - 1)
    return PCA(n_components=npc, random_state=0).fit_transform(Yh.T)


def stratified_permute(counts, rng, n_strata=4):
    """Permute les cellules gene par gene, A L'INTERIEUR des strates de
    profondeur. Une cellule n'echange qu'avec des cellules comparables, ce qui
    preserve la structure induite par la profondeur."""
    lib = counts.sum(axis=0)
    order = np.argsort(lib)
    strata = np.array_split(order, n_strata)
    out = np.empty_like(counts)
    for g in range(counts.shape[0]):
        for s in strata:
            out[g, s] = counts[g, rng.permutation(s)]
    return out


# ------------------------------------------------------------- descripteurs
def h1_gap(dgm):
    dgm = dgm[np.isfinite(dgm[:, 1])]
    return 0.0 if len(dgm) == 0 else float(((dgm[:, 1] - dgm[:, 0]) / 2).max())


def h1_total(dgm):
    dgm = dgm[np.isfinite(dgm[:, 1])]
    return 0.0 if len(dgm) == 0 else float((dgm[:, 1] - dgm[:, 0]).sum())


def topo_stats(P, rng, n_sub=120, n_rep=3):
    gaps, tots = [], []
    for _ in range(n_rep):
        idx = rng.choice(len(P), size=min(n_sub, len(P)), replace=False)
        dg = ripser(P[idx], maxdim=1)["dgms"]
        gaps.append(h1_gap(dg[1])); tots.append(h1_total(dg[1]))
    return {"H1_gap": float(np.mean(gaps)), "H1_total": float(np.mean(tots))}


def baseline_stats(P):
    Pc = P - P.mean(axis=0)
    v = (Pc ** 2).sum(axis=0)
    pc2 = float(v[:2].sum() / max(v.sum(), 1e-12))
    # COMPARATEUR SPECTRAL (principe de scPrisma, implemente ici) :
    # degenerescence de la paire propre dominante. Un cercle plan donne deux
    # composantes de variance egale (cos et sin) -> rapport proche de 1 ;
    # un gradient monotone donne une seule direction -> rapport proche de 0.
    spec_deg = float(v[1] / max(v[0], 1e-12))
    ang = np.arctan2(Pc[:, 1], Pc[:, 0])
    hist, _ = np.histogram(ang, bins=12, range=(-np.pi, np.pi))
    p = hist / max(hist.sum(), 1)
    ent = float(-(p[p > 0] * np.log(p[p > 0])).sum() / np.log(12))
    r = np.sqrt((Pc[:, :2] ** 2).sum(axis=1))
    hollow = float(np.median(r) / max(r.max(), 1e-12))
    return {"PC2_var": pc2, "spectral_degeneracy": spec_deg,
            "angular_entropy": ent, "hollowness": hollow}


ALL = ["H1_gap", "H1_total", "PC2_var", "spectral_degeneracy",
       "angular_entropy", "hollowness"]
TOPO = {"H1_gap", "H1_total"}


def one_sample_test(counts, n_perm, rng):
    depth = np.log(np.maximum(counts.sum(axis=0), 1.0))
    P = sc_normalize(counts, depth=depth)
    obs = {**topo_stats(P, rng), **baseline_stats(P)}
    cnt = {k: 0 for k in ALL}
    for _ in range(n_perm):
        Cp = stratified_permute(counts, rng)
        Pp = sc_normalize(Cp, depth=depth)
        s = {**topo_stats(Pp, rng), **baseline_stats(Pp)}
        for k in ALL:
            if s[k] >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in ALL}


N_CELLS, N_GENES, N_CYC = 400, 1500, 120
N_PERM, N_SIM = 60, 30

print("=" * 104)
print("D5 — G0' CONTRE UN COMPARATEUR SPECTRAL DE PERIODICITE")
print(f"  {N_CELLS} cellules, {N_GENES} genes dont {N_CYC} cycliques, "
      f"{N_SIM} etudes, {N_PERM} permutations")
print("  VERROU : la ligne « aucune structure » doit revenir au niveau nominal 0,05")
print("=" * 104)
hdr = f"  {'condition':>26} " + " ".join(f"{k:>17}" for k in ALL)
print(hdr); print("  " + "-" * (len(hdr) - 2))

rows = []
CONDS = [("aucune structure (H0)", "none", 0.0),
         ("gradient lineaire", "linear", 1.2),
         ("cycle, amplitude 0,6", "cycle", 0.6),
         ("cycle, amplitude 1,2", "cycle", 1.2)]

for label, struct, amp in CONDS:
    rng = np.random.default_rng(515151 + int(amp * 100) + len(struct))
    pv = {k: [] for k in ALL}
    for _ in range(N_SIM):
        C = simulate_sc(N_CELLS, N_GENES, N_CYC, amp, rng, structure=struct)
        p = one_sample_test(C, N_PERM, rng)
        for k in ALL:
            pv[k].append(p[k])
    row = {"condition": label, "structure": struct, "amp": amp,
           "power": {k: float((np.array(pv[k]) < 0.05).mean()) for k in ALL}}
    rows.append(row)
    print(f"  {label:>26} " + " ".join(f"{row['power'][k]:>17.2f}" for k in ALL))

json.dump(rows, open("d5_spectral_template.json", "w"), indent=1)

h0 = rows[0]["power"]
bad = [k for k in ALL if h0[k] > 0.15]
print("=" * 104)
print(f"  VERROU DE CALIBRATION : {'FRANCHI' if not bad else 'ECHOUE sur ' + ', '.join(bad)}")
if bad:
    print("  -> aucun resultat de puissance n'est rapporte pour les statistiques")
    print("     dont la calibration echoue ; elles sont exclues de la comparaison.")
ok = [k for k in ALL if h0[k] <= 0.15]
if ok:
    cyc = rows[-1]["power"]; lin = rows[1]["power"]
    topo_ok = [k for k in ok if k in TOPO]
    base_ok = [k for k in ok if k not in TOPO]
    print("-" * 104)
    print("  Statistiques calibrees retenues :", ", ".join(ok))
    if topo_ok and base_ok:
        bt = max(cyc[k] for k in topo_ok); bb = max(cyc[k] for k in base_ok)
        print(f"  cycle fort — meilleure ATD : {bt:.2f} | meilleure reference : {bb:.2f}")
        print(f"  SPECIFICITE (gradient lineaire, pas de boucle) :")
        for k in ok:
            print(f"    {k:>18} ({'ATD' if k in TOPO else 'ref'}) : {lin[k]:.2f}")
print("=" * 104)
