"""
check_statements.py — test de falsification numerique des enonces formalises
dans TopoStability.lean.

Ne remplace PAS la verification par le noyau Lean. Sert uniquement a detecter un
enonce MAL FORME (mauvaise constante, mauvais sens d'inegalite, quantificateur
inverse) avant soumission au compilateur.
"""
import itertools
import random

random.seed(20260809)

N_TRIALS = 20000
N = 6  # nombre de sommets


def rand_matrix(n, lo=-3.0, hi=3.0):
    return [[random.uniform(lo, hi) for _ in range(n)] for _ in range(n)]


def perturb(d, eps):
    n = len(d)
    return [[d[i][j] + random.uniform(-eps, eps) for j in range(n)] for i in range(n)]


def sup_dist(d, e):
    return max(abs(d[i][j] - e[i][j]) for i in range(len(d)) for j in range(len(d)))


def rips_simplex(d, t, sigma):
    return all(d[a][b] <= t for a in sigma for b in sigma)


def rips_value(d, sigma):
    return max(d[a][b] for a in sigma for b in sigma)


def all_nonempty_subsets(n):
    for k in range(1, n + 1):
        for c in itertools.combinations(range(n), k):
            yield c


results = {}

# --- Thm rips_shift : Close eps d e -> Rips(d,t) subseteq Rips(e,t+eps) -------
fails = 0
for _ in range(N_TRIALS):
    d = rand_matrix(N)
    eps = random.uniform(0.0, 1.5)
    e = perturb(d, eps)
    eps_true = sup_dist(d, e)
    t = random.uniform(-3, 3)
    for sigma in all_nonempty_subsets(N):
        if rips_simplex(d, t, sigma) and not rips_simplex(e, t + eps_true, sigma):
            fails += 1
            break
results["rips_shift"] = fails

# --- Thm ripsValue_lipschitz : |diam_d - diam_e| <= eps -----------------------
fails = 0
worst_slack = float("inf")
for _ in range(N_TRIALS):
    d = rand_matrix(N)
    eps = random.uniform(0.0, 1.5)
    e = perturb(d, eps)
    eps_true = sup_dist(d, e)
    for sigma in all_nonempty_subsets(N):
        lhs = abs(rips_value(d, sigma) - rips_value(e, sigma))
        worst_slack = min(worst_slack, eps_true - lhs)
        if lhs > eps_true + 1e-12:
            fails += 1
            break
results["ripsValue_lipschitz"] = fails

# --- Thm ripsValue_le_iff : diam <= t  <->  simplexe present a l'echelle t ----
fails = 0
for _ in range(2000):
    d = rand_matrix(N)
    t = random.uniform(-3, 3)
    for sigma in all_nonempty_subsets(N):
        if (rips_value(d, sigma) <= t) != rips_simplex(d, t, sigma):
            fails += 1
            break
results["ripsValue_le_iff"] = fails

# --- Thm ripsSimplex_of_subset et ripsSimplex_mono ---------------------------
fails = 0
for _ in range(2000):
    d = rand_matrix(N)
    t = random.uniform(-3, 3)
    dt = random.uniform(0, 2)
    for sigma in all_nonempty_subsets(N):
        if rips_simplex(d, t, sigma):
            if not rips_simplex(d, t + dt, sigma):
                fails += 1
                break
            for tau in itertools.chain.from_iterable(
                itertools.combinations(sigma, k) for k in range(1, len(sigma) + 1)
            ):
                if not rips_simplex(d, t, tau):
                    fails += 1
                    break
results["mono_and_faces"] = fails

# --- Thm corrToDist_isometry -------------------------------------------------
fails = 0
for _ in range(20000):
    r, s = random.uniform(-1, 1), random.uniform(-1, 1)
    if abs(abs((1 - r) - (1 - s)) - abs(r - s)) > 1e-12:
        fails += 1
results["corrToDist_isometry"] = fails

# --- Contre-exemple Sym2Lock (refutation du brouillon anterieur) -------------
def sym2_lock(x, y):
    return (x < y and y % x == 0) or (y < x and x % y == 0)

triangle = [1, 2, 4]
pairwise = all(sym2_lock(a, b) for a, b in itertools.combinations(triangle, 2))
# graphe complet K3 : V=3, E=3, connexe => b1 = E - V + 1
b1 = 3 - 3 + 1
results["sym2_triangle_pairwise_locked"] = pairwise
results["sym2_triangle_betti1"] = b1

# --- Recherche exhaustive : la contrainte Sym2 force-t-elle l'acyclicite ? ----
# on cherche tous les triangles a valeurs <= 40
triangles = [
    (a, b, c)
    for a, b, c in itertools.combinations(range(1, 41), 3)
    if sym2_lock(a, b) and sym2_lock(b, c) and sym2_lock(a, c)
]
results["nb_triangles_verrouilles_valeurs_1_40"] = len(triangles)
results["exemples"] = triangles[:5]

print("=" * 70)
print("TEST DE FALSIFICATION DES ENONCES — TopoStability.lean")
print("=" * 70)
for k, v in results.items():
    print(f"  {k:42s} : {v}")
print("-" * 70)
print(f"  marge minimale observee (eps - |diam_d - diam_e|) : {worst_slack:.3e}")
print("-" * 70)
ok = all(results[k] == 0 for k in
         ["rips_shift", "ripsValue_lipschitz", "ripsValue_le_iff",
          "mono_and_faces", "corrToDist_isometry"])
print("  ENONCES DE STABILITE   :", "AUCUN CONTRE-EXEMPLE" if ok else "*** FALSIFIE ***")
print("  LEMME Sym2 DU BROUILLON:",
      "REFUTE (triangles verrouilles existants)" if triangles else "non refute")
print("=" * 70)
