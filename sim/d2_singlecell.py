"""
d2_singlecell.py — direction 2 : le regime cellule unique.

La version 3 conclut a la non-superiorite de l'homologie persistante sur deux
classes d'effet en transcriptomique en vrac. Elle laisse ouverte la piste
cellule unique, ou la GEOMETRIE DES TRAJECTOIRES est le signal d'interet plutot
qu'un confondant : cycle cellulaire, differenciation, rythme circadien.

C'est le terrain ou l'ATD devrait etre la plus forte. Si elle n'y gagne pas, le
verdict de non-superiorite se durcit nettement.

DIFFERENCES AVEC LE REGIME EN VRAC :
  - beaucoup plus de points (cellules) : 300-800 au lieu de 60
  - abandons massifs : 60-85 % de zeros au lieu de 21 %
  - profondeur par cellule tres faible et tres variable
  - le signal cyclique est porte par un petit nombre de genes (programme du
    cycle cellulaire), noye dans des milliers de genes non informatifs

TACHE TESTEE : detecter qu'un programme cyclique est PRESENT, contre des
references sans topologie. Ce n'est pas la meme question que « deux bras
different-ils » : en cellule unique, la question pratique est « cette population
contient-elle une structure cyclique ? », soit un test a un echantillon contre
un nul de non-structure.

NUL : permutation independante des cellules gene par gene. Detruit toute
structure de co-variation entre cellules en preservant exactement la
distribution marginale de chaque gene et le profil d'abandon. C'est un nul
EXACTEMENT echangeable par construction — le controle impose par H-C.
"""
import json
import numpy as np
from ripser import ripser
from sklearn.decomposition import PCA

_PI_X, _PI_Y = np.meshgrid(np.linspace(0, 2, 18), np.linspace(0, 1.2, 18))


# ----------------------------------------------------------------- generateur
def simulate_sc(n_cells, n_genes, n_cyclic, amp, rng,
                dropout_mid=3.0, base=12.0, phi=0.5, structure="cycle"):
    """Genere une matrice de comptages cellule unique.

    structure = 'cycle'  -> les n_cyclic premiers genes suivent un programme
                            periodique de phase partagee (cycle cellulaire)
    structure = 'none'   -> aucun programme : bruit seul
    structure = 'linear' -> gradient monotone (differenciation sans boucle),
                            controle qui distingue 'structure' de 'boucle'
    """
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
    mu = mu * rng.lognormal(0.0, 0.5, size=(1, n_cells))     # profondeur
    counts = rng.poisson(rng.gamma(1.0 / phi, mu * phi)).astype(float)
    p_drop = 1.0 / (1.0 + np.exp((np.log1p(counts) - dropout_mid) * 2.0))
    counts[rng.random(counts.shape) < p_drop] = 0.0
    return counts


def sc_normalize(counts, n_hvg=200, n_pc=12):
    """Pipeline scRNA-seq standard : CPM, log, genes hypervariables, PCA."""
    lib = np.maximum(counts.sum(axis=0, keepdims=True), 1.0)
    Y = np.log1p(counts / lib * 1e4)
    v = Y.var(axis=1)
    hv = np.argsort(v)[::-1][:min(n_hvg, Y.shape[0])]
    Yh = Y[hv]
    Yh = (Yh - Yh.mean(axis=1, keepdims=True))
    sd = Yh.std(axis=1, keepdims=True)
    Yh = Yh / np.maximum(sd, 1e-9)
    npc = min(n_pc, Yh.shape[0], Yh.shape[1] - 1)
    return PCA(n_components=npc, random_state=0).fit_transform(Yh.T)   # cells x PC


# ------------------------------------------------------------- descripteurs
def landscape_max(dgm):
    """Amplitude maximale du paysage H1 : resume scalaire stable."""
    dgm = dgm[np.isfinite(dgm[:, 1])]
    if len(dgm) == 0:
        return 0.0
    return float(((dgm[:, 1] - dgm[:, 0]) / 2).max())


def h1_total_persistence(dgm):
    dgm = dgm[np.isfinite(dgm[:, 1])]
    if len(dgm) == 0:
        return 0.0
    return float((dgm[:, 1] - dgm[:, 0]).sum())


def subsample_rips(P, n_sub, rng, n_rep=3, maxdim=1):
    """Rips sur sous-echantillons : indispensable au-dela de ~300 points, et
    recommande par Chazal et al. pour stabiliser l'estimation."""
    outs = []
    for _ in range(n_rep):
        idx = rng.choice(len(P), size=min(n_sub, len(P)), replace=False)
        dg = ripser(P[idx], maxdim=maxdim)["dgms"]
        outs.append(dg)
    return outs


def topo_stats(P, rng, n_sub=120, n_rep=3):
    dgs = subsample_rips(P, n_sub, rng, n_rep)
    gap = np.mean([landscape_max(d[1]) for d in dgs])
    tot = np.mean([h1_total_persistence(d[1]) for d in dgs])
    return {"H1_gap": gap, "H1_total": tot}


def baseline_stats(P):
    """Trois references sans aucune topologie, toutes employees en pratique
    pour detecter une structure cyclique ou de trajectoire."""
    Pc = P - P.mean(axis=0)
    # 1. part de variance des 2 premieres CP (un cercle est de rang 2)
    v = (Pc ** 2).sum(axis=0)
    pc2 = float(v[:2].sum() / max(v.sum(), 1e-12))
    # 2. uniformite angulaire dans le plan CP1-CP2 : un cercle remplit
    #    uniformement les angles, un nuage gaussien non
    ang = np.arctan2(Pc[:, 1], Pc[:, 0])
    hist, _ = np.histogram(ang, bins=12, range=(-np.pi, np.pi))
    p = hist / max(hist.sum(), 1)
    ent = float(-(p[p > 0] * np.log(p[p > 0])).sum() / np.log(12))
    # 3. creux central : sur un cercle, peu de points pres du centre
    r = np.sqrt((Pc[:, :2] ** 2).sum(axis=1))
    hollow = float(np.median(r) / max(r.max(), 1e-12))
    return {"PC2_var": pc2, "angular_entropy": ent, "hollowness": hollow}


ALL = ["H1_gap", "H1_total", "PC2_var", "angular_entropy", "hollowness"]
TOPO = {"H1_gap", "H1_total"}


def one_sample_test(counts, n_perm, rng):
    """Test a un echantillon : la statistique observee depasse-t-elle celle d'un
    nul obtenu en permutant les cellules gene par gene ?

    Le nul preserve exactement la distribution marginale de chaque gene et le
    profil d'abandon ; il ne detruit que la co-variation entre cellules. Il est
    echangeable par construction (controle H-C)."""
    P = sc_normalize(counts)
    obs = {**topo_stats(P, rng), **baseline_stats(P)}
    cnt = {k: 0 for k in ALL}
    for _ in range(n_perm):
        Cp = np.array([rng.permutation(row) for row in counts])
        Pp = sc_normalize(Cp)
        s = {**topo_stats(Pp, rng), **baseline_stats(Pp)}
        for k in ALL:
            if s[k] >= obs[k]:
                cnt[k] += 1
    return {k: (cnt[k] + 1) / (n_perm + 1) for k in ALL}


N_CELLS, N_GENES, N_CYC = 400, 1500, 120
N_PERM, N_SIM = 60, 30

print("=" * 104)
print("D2 — REGIME CELLULE UNIQUE : l'ATD gagne-t-elle ou la geometrie EST le signal ?")
print(f"  {N_CELLS} cellules, {N_GENES} genes dont {N_CYC} cycliques, "
      f"{N_SIM} etudes, {N_PERM} permutations")
print("  Nul : permutation des cellules gene par gene (echangeable par construction)")
print("=" * 104)
hdr = f"  {'condition':>26} " + " ".join(f"{k:>17}" for k in ALL)
print(hdr); print("  " + "-" * (len(hdr) - 2))

rows = []
CONDS = [("aucune structure (H0)", "none", 0.0),
         ("gradient lineaire", "linear", 1.2),
         ("cycle, amplitude 0,6", "cycle", 0.6),
         ("cycle, amplitude 1,2", "cycle", 1.2)]

for label, struct, amp in CONDS:
    rng = np.random.default_rng(90210 + int(amp * 100) + len(struct))
    pv = {k: [] for k in ALL}
    zeros = []
    for _ in range(N_SIM):
        C = simulate_sc(N_CELLS, N_GENES, N_CYC, amp, rng, structure=struct)
        zeros.append(float((C == 0).mean()))
        p = one_sample_test(C, N_PERM, rng)
        for k in ALL:
            pv[k].append(p[k])
    row = {"condition": label, "structure": struct, "amp": amp,
           "zero_fraction": float(np.mean(zeros)),
           "power": {k: float((np.array(pv[k]) < 0.05).mean()) for k in ALL}}
    rows.append(row)
    print(f"  {label:>26} " + " ".join(f"{row['power'][k]:>17.2f}" for k in ALL))

json.dump(rows, open("d2_singlecell.json", "w"), indent=1)

print("=" * 104)
print(f"  fraction de zeros observee : {rows[0]['zero_fraction']:.2f} "
      "(regime scRNA-seq realiste)")
print("-" * 104)
h0 = rows[0]["power"]
bad = [k for k in ALL if h0[k] > 0.15]
print(f"  calibration sous H0 : {'OK' if not bad else 'PROBLEME sur ' + ', '.join(bad)}")

cyc = rows[-1]["power"]
lin = rows[1]["power"]
best_topo = max(cyc[k] for k in TOPO)
best_base = max(cyc[k] for k in ALL if k not in TOPO)
print(f"  cycle fort — meilleure ATD : {best_topo:.2f} | meilleure reference : {best_base:.2f}")
print(f"  SPECIFICITE (gradient lineaire, PAS de boucle — faux positif souhaite bas) :")
for k in ALL:
    tag = "ATD" if k in TOPO else "ref"
    print(f"    {k:>18} ({tag}) : {lin[k]:.2f}")
print("=" * 104)
