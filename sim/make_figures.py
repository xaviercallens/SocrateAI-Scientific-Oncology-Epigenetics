"""
make_figures.py — figures du manuscrit de positionnement.

Fig. 1 : validation empirique de la chaine de stabilite
         (borne prouvee en Lean sur l'entree) + (theoreme de stabilite
         algebrique, importe) => d_B(Dgm, Dgm') <= ||d - d'||_inf
Fig. 2 : ce que le descripteur voit reellement — courbes de Betti d'un reseau
         modulaire vs. son randomise a degre preserve (controle negatif).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ripser import ripser
from persim import bottleneck

rng = np.random.default_rng(20260809)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.linewidth": 0.6,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

INK = "#1a1a1a"
ACC = "#8c2d19"
BLU = "#2a4d69"
GRY = "#9a9a9a"


# ---------------------------------------------------------------------------
# Generateur : matrice d'expression a structure modulaire (pseudo co-expression)
# ---------------------------------------------------------------------------
def modular_expression(n_genes=60, n_samples=80, n_modules=4, rho=0.85, seed=None):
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
    C = np.corrcoef(X)
    C = np.nan_to_num(C, nan=0.0)
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    D = 0.5 * (D + D.T)
    return np.clip(D, 0.0, None)


def diagrams(D, maxdim=1):
    out = ripser(D, distance_matrix=True, maxdim=maxdim)["dgms"]
    return [d[np.isfinite(d[:, 1])] for d in out]


# ---------------------------------------------------------------------------
# FIGURE 1
# ---------------------------------------------------------------------------
X = modular_expression(seed=1)
D0 = corr_to_dist(X)
dgm0 = diagrams(D0)

EPS_DEMO = 0.25
P = rng.uniform(-EPS_DEMO, EPS_DEMO, size=D0.shape)
P = 0.5 * (P + P.T)
np.fill_diagonal(P, 0.0)
D1 = np.clip(D0 + P, 0.0, None)
eps_demo_true = np.abs(D0 - D1).max()
dgm1 = diagrams(D1)

# balayage : d_B empirique en fonction de epsilon
eps_grid = np.linspace(0.02, 0.40, 14)
db_h0, db_h1 = [], []
eps_true_list = []
for eps in eps_grid:
    Q = rng.uniform(-eps, eps, size=D0.shape)
    Q = 0.5 * (Q + Q.T)
    np.fill_diagonal(Q, 0.0)
    Dp = np.clip(D0 + Q, 0.0, None)
    et = np.abs(D0 - Dp).max()
    dg = diagrams(Dp)
    eps_true_list.append(et)
    db_h0.append(bottleneck(dgm0[0], dg[0]))
    db_h1.append(bottleneck(dgm0[1], dg[1]))

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))

ax = axes[0]
lim = max(dgm0[1][:, 1].max(), dgm1[1][:, 1].max()) * 1.12 if len(dgm0[1]) else 1.0
ax.plot([0, lim], [0, lim], color=GRY, lw=0.6, zorder=0)
ax.scatter(dgm0[1][:, 0], dgm0[1][:, 1], s=16, facecolor="none",
           edgecolor=BLU, lw=0.9, label=r"$H_1$ — matrice $d$")
ax.scatter(dgm1[1][:, 0], dgm1[1][:, 1], s=16, marker="x",
           color=ACC, lw=0.9, label="$H_1$ — matrice $e$ perturbée")
ax.set_xlabel("naissance")
ax.set_ylabel("mort")
ax.set_title(rf"(a) Diagrammes $H_1$, $\|d-e\|_\infty={eps_demo_true:.2f}$",
             fontsize=9, loc="left")
ax.legend(frameon=False, fontsize=7.5, loc="lower right")

ax = axes[1]
mx = max(eps_true_list) * 1.05
ax.fill_between([0, mx], [0, 0], [0, mx], color=BLU, alpha=0.06, lw=0)
ax.plot([0, mx], [0, mx], color=INK, lw=0.9,
        label=r"borne de stabilité $d_B \leq \|d-e\|_\infty$")
ax.scatter(eps_true_list, db_h0, s=18, facecolor="none", edgecolor=BLU,
           lw=0.9, label="$d_B$ observé, $H_0$")
ax.scatter(eps_true_list, db_h1, s=18, marker="^", facecolor="none",
           edgecolor=ACC, lw=0.9, label="$d_B$ observé, $H_1$")
ax.set_xlabel(r"perturbation $\|d-e\|_\infty$")
ax.set_ylabel(r"distance bottleneck $d_B$")
ax.set_xlim(0, mx)
ax.set_ylim(0, mx)
ax.set_title("(b) La borne n'est jamais violée", fontsize=9, loc="left")
ax.legend(frameon=False, fontsize=7.5, loc="upper left")

fig.tight_layout()
fig.savefig("fig_stability.pdf", bbox_inches="tight")
plt.close(fig)

viol0 = sum(1 for a, b in zip(db_h0, eps_true_list) if a > b + 1e-9)
viol1 = sum(1 for a, b in zip(db_h1, eps_true_list) if a > b + 1e-9)
print(f"Fig1 : violations H0 = {viol0}, H1 = {viol1} / {len(eps_grid)}")
print(f"       ratio median d_B/eps : H0 = {np.median(np.array(db_h0)/np.array(eps_true_list)):.3f}, "
      f"H1 = {np.median(np.array(db_h1)/np.array(eps_true_list)):.3f}")


# ---------------------------------------------------------------------------
# FIGURE 2 : courbes de Betti, reseau modulaire vs. controle randomise
# ---------------------------------------------------------------------------
def betti_curve(dgm, grid):
    if len(dgm) == 0:
        return np.zeros_like(grid)
    b = dgm[:, 0][:, None]
    d = dgm[:, 1][:, None]
    return ((b <= grid[None, :]) & (grid[None, :] < d)).sum(axis=0).astype(float)


grid = np.linspace(0, 2.0, 220)

curves_mod_h0, curves_mod_h1 = [], []
curves_rnd_h0, curves_rnd_h1 = [], []
for k in range(12):
    Xm = modular_expression(seed=100 + k)
    Dm = corr_to_dist(Xm)
    dm = diagrams(Dm)
    curves_mod_h0.append(betti_curve(dm[0], grid))
    curves_mod_h1.append(betti_curve(dm[1], grid))

    # controle : permutation independante des echantillons gene par gene
    # (detruit la co-expression, preserve la distribution marginale de chaque gene)
    Xr = np.array([rng.permutation(row) for row in Xm])
    Dr = corr_to_dist(Xr)
    dr = diagrams(Dr)
    curves_rnd_h0.append(betti_curve(dr[0], grid))
    curves_rnd_h1.append(betti_curve(dr[1], grid))

fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9), sharex=True)

for ax, (cm, cr, lab) in zip(
    axes,
    [(curves_mod_h0, curves_rnd_h0, r"$\beta_0$"),
     (curves_mod_h1, curves_rnd_h1, r"$\beta_1$")],
):
    cm = np.array(cm)
    cr = np.array(cr)
    ax.fill_between(grid, cm.mean(0) - cm.std(0), cm.mean(0) + cm.std(0),
                    color=BLU, alpha=0.15, lw=0)
    ax.plot(grid, cm.mean(0), color=BLU, lw=1.2, label="réseau modulaire")
    ax.fill_between(grid, cr.mean(0) - cr.std(0), cr.mean(0) + cr.std(0),
                    color=ACC, alpha=0.15, lw=0)
    ax.plot(grid, cr.mean(0), color=ACC, lw=1.2, ls="--",
            label="contrôle permuté")
    ax.set_xlabel("échelle $t = 1-\\rho$")
    ax.set_ylabel(lab)
    ax.legend(frameon=False, fontsize=7.5)

axes[0].set_title(r"(a) composantes connexes", fontsize=9, loc="left")
axes[1].set_title(r"(b) boucles", fontsize=9, loc="left")
fig.tight_layout()
fig.savefig("fig_betti.pdf", bbox_inches="tight")
plt.close(fig)

m1 = np.array(curves_mod_h1).max(axis=1)
r1 = np.array(curves_rnd_h1).max(axis=1)
print(f"Fig2 : beta1 max modulaire = {m1.mean():.1f} +/- {m1.std():.1f} ; "
      f"permute = {r1.mean():.1f} +/- {r1.std():.1f}")
print("Figures ecrites : fig_stability.pdf, fig_betti.pdf")
