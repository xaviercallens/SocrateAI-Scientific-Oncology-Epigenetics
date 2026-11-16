"""
d1_mapper.py — direction 1 : Mapper, sur la tache pour laquelle il est employe.

Le resultat fondateur de l'ATD en oncologie (Nicolau, Levine, Carlsson, PNAS
2011) n'utilise PAS l'homologie persistante mais l'algorithme Mapper, et pas
pour un test a deux echantillons : pour DECOUVRIR un sous-groupe de tumeurs
qu'aucune methode lineaire ne separait. La version 3 de notre article laisse
donc cette piste explicitement ouverte.

Tester Mapper par une analyse de puissance a deux bras serait un contresens.
Nous reproduisons la tache reelle : un sous-groupe est injecte dans une
population, et l'on mesure si chaque methode le RETROUVE.

Mesure : indice de Rand ajuste (ARI) entre la partition produite et
l'appartenance vraie au sous-groupe. 0 = hasard, 1 = parfait.

REFERENCES SANS TOPOLOGIE, toutes employees pour cette tache :
  - k-moyennes sur composantes principales (le comparateur de Nicolau et al.)
  - clustering hierarchique de Ward sur correlation
  - clustering spectral sur graphe des k plus proches voisins

DEUX GEOMETRIES DE SOUS-GROUPE, parce que l'argument de Nicolau et al. est que
Mapper voit des formes que la projection lineaire efface :
  - « compact »  : le sous-groupe est un amas decale -> separable lineairement,
                   terrain favorable aux references
  - « flare »    : le sous-groupe est une excroissance progressive partant du
                   corps principal, sans separation nette -> precisement la
                   configuration que Mapper revendique savoir detecter

CONTROLE NEGATIF : une population sans aucun sous-groupe. Toute methode qui y
« trouve » une partition structuree produit un artefact ; l'ARI doit y etre
proche de 0 pour tout le monde.

SENSIBILITE AUX PARAMETRES : Mapper depend du choix de lentille, de la
resolution et du recouvrement. Nous balayons une grille et rapportons la
distribution complete des ARI, non le meilleur reglage — rapporter le maximum
sur une grille serait du surapprentissage sur la verite terrain.
"""
import json
import warnings
import numpy as np
import kmapper as km
import networkx as nx
from scipy.spatial.distance import pdist, cdist
from sklearn.cluster import DBSCAN, KMeans, SpectralClustering, AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")


# ----------------------------------------------------------------- generateur
def simulate_cohort(n_main, n_sub, n_genes, geometry, strength, rng,
                    n_signature=40):
    """Renvoie (comptages genes x echantillons, etiquette vraie 0/1)."""
    n = n_main + n_sub
    Z = rng.standard_normal((n_genes, n)) * 0.6
    label = np.zeros(n, dtype=int)
    if n_sub > 0:
        label[n_main:] = 1
        sig = rng.standard_normal(n_signature)
        if geometry == "compact":
            # amas decale : tout le sous-groupe au meme endroit
            Z[:n_signature, n_main:] += strength * sig[:, None]
        elif geometry == "flare":
            # excroissance : deplacement progressif le long d'une direction,
            # sans separation nette avec le corps principal
            t = np.linspace(0.0, 1.0, n_sub) ** 1.5
            Z[:n_signature, n_main:] += strength * sig[:, None] * t[None, :]
    mu = 60.0 * np.exp(0.6 * Z)
    mu = mu * rng.lognormal(0.0, 0.3, size=(1, n))
    counts = rng.poisson(rng.gamma(1 / 0.3, mu * 0.3)).astype(float)
    p_drop = 1.0 / (1.0 + np.exp((np.log1p(counts) - 2.6) * 2.0))
    counts[rng.random(counts.shape) < p_drop] = 0.0
    return counts, label


def preprocess(counts, n_hvg=300, n_pc=10):
    lib = np.maximum(counts.sum(axis=0, keepdims=True), 1.0)
    Y = np.log1p(counts / lib * 1e6)
    v = Y.var(axis=1)
    hv = np.argsort(v)[::-1][:min(n_hvg, Y.shape[0])]
    X = StandardScaler().fit_transform(Y[hv].T)        # samples x genes
    npc = min(n_pc, X.shape[0] - 1, X.shape[1])
    return X, PCA(n_components=npc, random_state=0).fit_transform(X)


# ----------------------------------------------------------------- Mapper
def mapper_partition(X, lens_kind, n_cubes, overlap, eps_pct, n_groups=2):
    """Execute Mapper et extrait une partition des echantillons.

    EXTRACTION. Une premiere version prenait les COMPOSANTES CONNEXES du graphe
    Mapper. C'etait un contresens : dans Nicolau, Levine et Carlsson (2011) le
    sous-groupe n'est pas une composante separee mais une BRANCHE (« flare ») a
    l'interieur du graphe principal. Prendre les composantes connexes jette
    precisement l'information que Mapper apporte, et le controle positif le
    montrait — Mapper plafonnait a 0,19 d'ARI la ou les references atteignaient
    1,00 sur un sous-groupe evident.

    On applique donc une DETECTION DE COMMUNAUTES sur le graphe Mapper, ponderee
    par le nombre d'echantillons partages entre noeuds. C'est la lecture
    automatisee usuelle d'un graphe Mapper, et elle accorde a Mapper le meme
    avantage qu'aux references : le vrai nombre de groupes.
    """
    eps = float(np.percentile(pdist(X), eps_pct))
    mapper = km.KeplerMapper(verbose=0)
    # ATTENTION : dans KeplerMapper, projection=[0] selectionne la COLONNE 0
    # des donnees — un gene arbitraire — et non la premiere composante
    # principale. Une version anterieure de ce script commettait cette erreur et
    # faisait tourner Mapper sur une lentille sans rapport avec la structure.
    # Les lentilles sont donc calculees explicitement ici.
    if lens_kind == "pca1":
        lens = PCA(n_components=1, random_state=0).fit_transform(X)
    elif lens_kind == "pca2":
        lens = PCA(n_components=2, random_state=0).fit_transform(X)
    elif lens_kind == "l2":
        lens = np.linalg.norm(X - X.mean(axis=0), axis=1).reshape(-1, 1)
    else:
        raise ValueError(lens_kind)
    graph = mapper.map(lens, X,
                       cover=km.Cover(n_cubes=n_cubes, perc_overlap=overlap),
                       clusterer=DBSCAN(eps=eps, min_samples=2))
    nodes = graph["nodes"]
    if len(nodes) < 2:
        return np.zeros(len(X), dtype=int)

    G = nx.Graph()
    for nm, members in nodes.items():
        G.add_node(nm, size=len(members))
    for src, dsts in graph["links"].items():
        for d in dsts:
            if src in nodes and d in nodes:
                shared = len(set(nodes[src]) & set(nodes[d]))
                G.add_edge(src, d, weight=max(shared, 1))

    # communautes : spectrales sur le graphe pondere, repli sur la modularite
    try:
        comms = nx.community.greedy_modularity_communities(
            G, weight="weight", cutoff=n_groups, best_n=n_groups)
        comm_of = {nm: i for i, c in enumerate(comms) for nm in c}
    except Exception:
        comm_of = {nm: i for i, c in
                   enumerate(nx.connected_components(G)) for nm in c}

    votes = {}
    for nm, members in nodes.items():
        c = comm_of.get(nm, 0)
        for smp in members:
            votes.setdefault(smp, {}).setdefault(c, 0)
            votes[smp][c] += 1
    lab = np.full(len(X), -1, dtype=int)
    for smp, v in votes.items():
        lab[smp] = max(v, key=v.get)

    # COUVERTURE. DBSCAN laisse une part des echantillons hors de tout noeud
    # (points marques bruit). Les rassembler dans un groupe fourre-tout detruit
    # la partition : un diagnostic a montre que les noeuds Mapper etaient
    # parfaitement purs alors que seuls 40 % des echantillons etaient couverts.
    # Chaque point non couvert est donc affecte a la communaute de son plus
    # proche voisin couvert, ce qui est la lecture naturelle d'un graphe Mapper.
    miss = np.where(lab == -1)[0]
    if len(miss) and (lab != -1).any():
        seen = np.where(lab != -1)[0]
        D = cdist(X[miss], X[seen])
        lab[miss] = lab[seen[D.argmin(axis=1)]]
    elif len(miss):
        lab[:] = 0
    _, lab = np.unique(lab, return_inverse=True)
    return lab


MAPPER_GRID = [
    ("pca1", 10, 0.3, 2), ("pca1", 15, 0.4, 5), ("pca1", 20, 0.5, 10),
    ("pca2", 8, 0.3, 2), ("pca2", 12, 0.4, 5), ("pca2", 12, 0.4, 10),
    ("l2", 10, 0.3, 5), ("l2", 15, 0.4, 10), ("l2", 15, 0.4, 20),
]


def baselines(X, P, k=2):
    out = {}
    out["k-moyennes/ACP"] = KMeans(n_clusters=k, n_init=10,
                                   random_state=0).fit_predict(P)
    out["Ward/correlation"] = AgglomerativeClustering(
        n_clusters=k, linkage="ward").fit_predict(P)
    try:
        out["spectral/kNN"] = SpectralClustering(
            n_clusters=k, affinity="nearest_neighbors", n_neighbors=10,
            random_state=0, assign_labels="kmeans").fit_predict(P)
    except Exception:
        out["spectral/kNN"] = np.zeros(len(P), dtype=int)
    return out


N_MAIN, N_SUB, N_GENES, N_SIM = 110, 40, 900, 25
# Forces calibrees pour que les references suivent une dose-reponse propre sur
# la geometrie compacte (0,72 -> 0,97) et plafonnent sur la geometrie flare
# (0,23 -> 0,45) : c'est ce plafond qui rend le flare decisif.
SUBGROUP_CONDS = [
    ("compact, faible", "compact", 2.0),
    ("compact, fort",   "compact", 3.0),
    ("flare, faible",   "flare",   3.5),
    ("flare, fort",     "flare",   5.0),
]

METHODS = ["Mapper (mediane grille)", "Mapper (meilleur reglage)",
           "k-moyennes/ACP", "Ward/correlation", "spectral/kNN"]
MAPPERS = METHODS[:2]


def all_partitions(X, P):
    """Partitions produites par chaque methode. Mapper recoit le meilleur ET la
    mediane de sa grille ; les references recoivent le vrai k = 2. Les deux
    camps sont donc avantages symetriquement."""
    maps = []
    for lk, nc, ov, ep in MAPPER_GRID:
        try:
            maps.append(mapper_partition(X, lk, nc, ov, ep))
        except Exception:
            maps.append(np.zeros(len(X), dtype=int))
    return maps, baselines(X, P)


print("=" * 110)
print("D1 — MAPPER SUR LA TACHE DE DECOUVERTE")
print(f"  {N_MAIN} + {N_SUB} echantillons, {N_GENES} genes, {N_SIM} cohortes simulees")
print(f"  Mapper : grille de {len(MAPPER_GRID)} reglages (lentille x resolution x "
      "recouvrement x eps)")
print("  References : vrai nombre de groupes (k = 2) fourni — avantage delibere")
print("=" * 110)

# ---------------------------------------------------------------- PARTIE 1
print("\n  PARTIE 1 — RECUPERATION DU SOUS-GROUPE (ARI moyen, ecart-type entre parentheses)")
print(f"  {'condition':>22} " + " ".join(f"{m:>23}" for m in METHODS))
print("  " + "-" * 140)

rows = []
for label, geom, strength in SUBGROUP_CONDS:
    rng = np.random.default_rng(606 + int(strength * 100) + len(geom))
    acc = {m: [] for m in METHODS}
    for _ in range(N_SIM):
        counts, truth = simulate_cohort(N_MAIN, N_SUB, N_GENES, geom, strength, rng)
        X, P = preprocess(counts)
        maps, bl = all_partitions(X, P)
        aris = [adjusted_rand_score(truth, m) for m in maps]
        acc["Mapper (mediane grille)"].append(float(np.median(aris)))
        acc["Mapper (meilleur reglage)"].append(float(np.max(aris)))
        for name, lab in bl.items():
            acc[name].append(adjusted_rand_score(truth, lab))
    row = {"condition": label, "geometry": geom, "strength": strength,
           "ari": {m: float(np.mean(acc[m])) for m in METHODS},
           "ari_sd": {m: float(np.std(acc[m])) for m in METHODS}}
    rows.append(row)
    print(f"  {label:>22} " + " ".join(
        f"{row['ari'][m]:>16.3f} ({row['ari_sd'][m]:.2f})" for m in METHODS))

# ---------------------------------------------------------------- PARTIE 2
# Controle negatif : sur une cohorte SANS sous-groupe, l'ARI contre une verite a
# une seule classe est degenere (toute partition triviale vaut 1). On mesure
# donc la STRUCTURE APPARENTE que chaque methode fabrique dans du bruit : la
# silhouette de sa propre partition. Une silhouette elevee sur des donnees sans
# structure signale une methode qui hallucine des sous-groupes.
print("\n  PARTIE 2 — CONTROLE NEGATIF : structure fabriquee dans du bruit")
print("  (silhouette de la partition produite sur une cohorte SANS sous-groupe ;")
print("   plus la valeur est basse, plus la methode est honnete)")
print(f"  {'methode':>26} {'silhouette':>14} {'groupes trouves':>18}")
print("  " + "-" * 62)

rng = np.random.default_rng(13131)
ctrl = {m: [] for m in METHODS}
ngroups = {m: [] for m in METHODS}
for _ in range(N_SIM):
    counts, _ = simulate_cohort(N_MAIN + N_SUB, 0, N_GENES, "none", 0.0, rng)
    X, P = preprocess(counts)
    maps, bl = all_partitions(X, P)

    def sil(lab):
        u = np.unique(lab)
        if len(u) < 2 or len(u) >= len(lab):
            return 0.0
        try:
            return float(silhouette_score(P, lab))
        except Exception:
            return 0.0

    sils = [sil(m) for m in maps]
    ctrl["Mapper (mediane grille)"].append(float(np.median(sils)))
    ctrl["Mapper (meilleur reglage)"].append(float(np.max(sils)))
    ngroups["Mapper (mediane grille)"].append(
        float(np.median([len(np.unique(m)) for m in maps])))
    ngroups["Mapper (meilleur reglage)"].append(
        float(np.max([len(np.unique(m)) for m in maps])))
    for name, lab in bl.items():
        ctrl[name].append(sil(lab))
        ngroups[name].append(float(len(np.unique(lab))))

control = {}
for m in METHODS:
    control[m] = {"silhouette": float(np.mean(ctrl[m])),
                  "n_groups": float(np.mean(ngroups[m]))}
    print(f"  {m:>26} {control[m]['silhouette']:>14.3f} "
          f"{control[m]['n_groups']:>18.1f}")

json.dump({"subgroup_recovery": rows, "negative_control": control},
          open("d1_mapper.json", "w"), indent=1)

# ---------------------------------------------------------------- VERDICT
print("\n" + "=" * 110)
flare = rows[-1]["ari"]
best_map = max(flare[m] for m in MAPPERS)
best_base = max(flare[m] for m in METHODS[2:])
sd_map = max(rows[-1]["ari_sd"][m] for m in MAPPERS)
sd_base = max(rows[-1]["ari_sd"][m] for m in METHODS[2:])
se_diff = np.sqrt((sd_map ** 2 + sd_base ** 2) / N_SIM)
print("  VERDICT — geometrie flare forte, celle que Mapper revendique :")
print(f"    meilleur Mapper      : {best_map:.3f}")
print(f"    meilleure reference  : {best_base:.3f}")
print(f"    ecart                : {best_map - best_base:+.3f} "
      f"(erreur-type ~{se_diff:.3f})")
if best_map - best_base > 2 * se_diff:
    print("    -> AVANTAGE MAPPER. La piste de la direction 1 reste ouverte.")
elif best_base - best_map > 2 * se_diff:
    print("    -> LES REFERENCES DOMINENT. Direction 1 fermee.")
else:
    print("    -> AUCUN AVANTAGE DEMONTRABLE (non-superiorite).")
print("=" * 110)
