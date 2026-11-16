"""
make_figures_en.py — English-labelled versions of all six figures.

Reads the same result JSON files as the French scripts, so the two language
editions are guaranteed to plot identical numbers. Output files carry an _en
suffix.
"""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ripser import ripser
from persim import bottleneck

plt.rcParams.update({
    "font.family": "serif", "font.size": 9, "axes.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False,
})
INK, ACC, BLU, GRY, GRN = "#1a1a1a", "#8c2d19", "#2a4d69", "#9a9a9a", "#3d6b45"
rng = np.random.default_rng(20260809)


# ============================================================ Figs 1 & 2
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
    C = np.nan_to_num(np.corrcoef(X), nan=0.0)
    D = 1.0 - C
    np.fill_diagonal(D, 0.0)
    return np.clip(0.5 * (D + D.T), 0.0, None)


def diagrams(D, maxdim=1):
    out = ripser(D, distance_matrix=True, maxdim=maxdim)["dgms"]
    return [d[np.isfinite(d[:, 1])] for d in out]


X = modular_expression(seed=1)
D0 = corr_to_dist(X)
dgm0 = diagrams(D0)
P = rng.uniform(-0.25, 0.25, size=D0.shape)
P = 0.5 * (P + P.T)
np.fill_diagonal(P, 0.0)
D1 = np.clip(D0 + P, 0.0, None)
eps_demo = np.abs(D0 - D1).max()
dgm1 = diagrams(D1)

eps_grid = np.linspace(0.02, 0.40, 14)
db_h0, db_h1, eps_true = [], [], []
for eps in eps_grid:
    Q = rng.uniform(-eps, eps, size=D0.shape)
    Q = 0.5 * (Q + Q.T)
    np.fill_diagonal(Q, 0.0)
    Dp = np.clip(D0 + Q, 0.0, None)
    dg = diagrams(Dp)
    eps_true.append(np.abs(D0 - Dp).max())
    db_h0.append(bottleneck(dgm0[0], dg[0]))
    db_h1.append(bottleneck(dgm0[1], dg[1]))

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))
ax = axes[0]
lim = max(dgm0[1][:, 1].max(), dgm1[1][:, 1].max()) * 1.12
ax.plot([0, lim], [0, lim], color=GRY, lw=0.6, zorder=0)
ax.scatter(dgm0[1][:, 0], dgm0[1][:, 1], s=16, facecolor="none", edgecolor=BLU,
           lw=0.9, label=r"$H_1$ — matrix $d$")
ax.scatter(dgm1[1][:, 0], dgm1[1][:, 1], s=16, marker="x", color=ACC, lw=0.9,
           label=r"$H_1$ — perturbed matrix $e$")
ax.set_xlabel("birth"); ax.set_ylabel("death")
ax.set_title(rf"(a) $H_1$ diagrams, $\|d-e\|_\infty={eps_demo:.2f}$",
             fontsize=9, loc="left")
ax.legend(frameon=False, fontsize=7.5, loc="lower right")

ax = axes[1]
mx = max(eps_true) * 1.05
ax.fill_between([0, mx], [0, 0], [0, mx], color=BLU, alpha=0.06, lw=0)
ax.plot([0, mx], [0, mx], color=INK, lw=0.9,
        label=r"stability bound $d_B \leq \|d-e\|_\infty$")
ax.scatter(eps_true, db_h0, s=18, facecolor="none", edgecolor=BLU, lw=0.9,
           label=r"observed $d_B$, $H_0$")
ax.scatter(eps_true, db_h1, s=18, marker="^", facecolor="none", edgecolor=ACC,
           lw=0.9, label=r"observed $d_B$, $H_1$")
ax.set_xlabel(r"perturbation $\|d-e\|_\infty$")
ax.set_ylabel(r"bottleneck distance $d_B$")
ax.set_xlim(0, mx); ax.set_ylim(0, mx)
ax.set_title("(b) the bound is never violated", fontsize=9, loc="left")
ax.legend(frameon=False, fontsize=7.5, loc="upper left")
fig.tight_layout(); fig.savefig("fig_stability_en.pdf", bbox_inches="tight")
plt.close(fig)
print("fig_stability_en.pdf")


def betti_curve(dgm, grid):
    if len(dgm) == 0:
        return np.zeros_like(grid)
    b, d = dgm[:, 0][:, None], dgm[:, 1][:, None]
    return ((b <= grid[None, :]) & (grid[None, :] < d)).sum(axis=0).astype(float)


grid = np.linspace(0, 2.0, 220)
cm0, cm1, cr0, cr1 = [], [], [], []
for k in range(12):
    Xm = modular_expression(seed=100 + k)
    dm = diagrams(corr_to_dist(Xm))
    cm0.append(betti_curve(dm[0], grid)); cm1.append(betti_curve(dm[1], grid))
    Xr = np.array([rng.permutation(row) for row in Xm])
    dr = diagrams(corr_to_dist(Xr))
    cr0.append(betti_curve(dr[0], grid)); cr1.append(betti_curve(dr[1], grid))

fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9), sharex=True)
for ax, (cm, cr, lab) in zip(axes, [(cm0, cr0, r"$\beta_0$"), (cm1, cr1, r"$\beta_1$")]):
    cm, cr = np.array(cm), np.array(cr)
    ax.fill_between(grid, cm.mean(0) - cm.std(0), cm.mean(0) + cm.std(0),
                    color=BLU, alpha=0.15, lw=0)
    ax.plot(grid, cm.mean(0), color=BLU, lw=1.2, label="modular network")
    ax.fill_between(grid, cr.mean(0) - cr.std(0), cr.mean(0) + cr.std(0),
                    color=ACC, alpha=0.15, lw=0)
    ax.plot(grid, cr.mean(0), color=ACC, lw=1.2, ls="--", label="permuted control")
    ax.set_xlabel(r"scale $t = 1-\rho$"); ax.set_ylabel(lab)
    ax.legend(frameon=False, fontsize=7.5)
axes[0].set_title("(a) connected components", fontsize=9, loc="left")
axes[1].set_title("(b) loops", fontsize=9, loc="left")
fig.tight_layout(); fig.savefig("fig_betti_en.pdf", bbox_inches="tight")
plt.close(fig)
print("fig_betti_en.pdf")

# ================================================================= Fig 3
rob = json.load(open("robustness_betti.json"))
ratios = np.array([r["ratio"] for r in rob])
rhos = np.array([r["rho"] for r in rob])
ns = np.array([r["n_samples"] for r in rob])

fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9))
ax = axes[0]
ax.hist(ratios, bins=20, color=BLU, alpha=0.65, edgecolor="white", linewidth=0.4)
ax.axvline(1.0, color=ACC, lw=1.1, ls="--")
ax.annotate("finding reversed\n(never observed)", xy=(1.0, ax.get_ylim()[1] * 0.72),
            xytext=(6, ax.get_ylim()[1] * 0.80), fontsize=7, color=ACC,
            arrowprops=dict(arrowstyle="->", color=ACC, lw=0.6))
ax.set_xlabel(r"ratio $\beta_1^{\mathrm{noise}} / \beta_1^{\mathrm{structure}}$")
ax.set_ylabel("configurations")
ax.set_title("(a) 108 configurations swept", fontsize=9, loc="left")

ax = axes[1]
for n, mk, cl in zip([30, 80, 200], ["o", "s", "^"], [GRY, BLU, ACC]):
    m = ns == n
    j = np.random.default_rng(3).uniform(-0.012, 0.012, m.sum())
    ax.scatter(rhos[m] + j, ratios[m], s=14, marker=mk, facecolor="none",
               edgecolor=cl, lw=0.8, label=f"$n$ = {n}")
ax.axhline(1.0, color=ACC, lw=0.8, ls="--")
ax.set_xlabel(r"co-expression strength $\rho$"); ax.set_ylabel("ratio")
ax.set_yscale("log")
ax.legend(frameon=False, fontsize=7.5, title="samples", title_fontsize=7.5)
ax.set_title(r"(b) the gap widens with $\rho$", fontsize=9, loc="left")
fig.tight_layout(); fig.savefig("fig_robustness_en.pdf", bbox_inches="tight")
plt.close(fig)
print("fig_robustness_en.pdf")

# ================================================================= Fig 4
mde = json.load(open("mde_results.json"))
react = [r["reactivation"] for r in mde]
cyc = json.load(open("cyclic_results_fine.json"))
dis = [r["disruption"] for r in cyc]

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1))
ax = axes[0]
ax.axhline(0.05, color=GRY, lw=0.6, ls=":")
ax.plot(react, [r["power"]["baseline_frobenius"] for r in mde], "-o", color=INK,
        lw=1.3, ms=4, label="topology-free baseline")
ax.plot(react, [r["power"]["topo_sup_all"] for r in mde], "-^", color=GRN, lw=1.0,
        ms=4, mfc="none", label=r"sup landscape, $H_0{+}H_1$")
ax.plot(react, [r["power"]["topo_L2_H1"] for r in mde], "-s", color=BLU, lw=1.0,
        ms=4, mfc="none", label=r"$L^2$ landscape, $H_1$")
ax.plot(react, [r["power"]["topo_sup_H1"] for r in mde], "-v", color=ACC, lw=1.0,
        ms=4, mfc="none", label=r"sup landscape, $H_1$")
ax.set_xlabel("fraction of genes reactivated"); ax.set_ylabel("power")
ax.set_ylim(-0.04, 1.08)
ax.legend(frameon=False, fontsize=7, loc="upper left", bbox_to_anchor=(0.02, 0.86))
ax.set_title("(a) module-strength effect", fontsize=9, loc="left")

ax = axes[1]
ax.axhline(0.05, color=GRY, lw=0.6, ls=":")
ax.plot(dis, [r["power"]["baseline_pc2_var"] for r in cyc], "-o", color=INK,
        lw=1.3, ms=4, label="topology-free baseline")
ax.plot(dis, [r["power"]["topo_L2_H1"] for r in cyc], "-s", color=BLU, lw=1.0,
        ms=4, mfc="none", label=r"$L^2$ landscape, $H_1$")
ax.plot(dis, [r["power"]["topo_sup_H1"] for r in cyc], "-v", color=ACC, lw=1.0,
        ms=4, mfc="none", label=r"sup landscape, $H_1$")
ax.set_xlabel("fraction of samples disrupted"); ax.set_ylabel("power")
ax.set_ylim(-0.04, 1.08)
ax.legend(frameon=False, fontsize=7, loc="center right")
ax.set_title("(b) loop effect", fontsize=9, loc="left")
fig.tight_layout(); fig.savefig("fig_power_en.pdf", bbox_inches="tight")
plt.close(fig)
print("fig_power_en.pdf")

# ================================================================= Fig 5
g0c = json.load(open("g0_corrected.json"))
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1), sharey=True)
ax = axes[0]
ax.axhline(0.05, color=GRY, lw=0.6, ls=":")
ax.plot(dis, [r["power"]["baseline_pc2_var"] for r in cyc], "-o", color=INK,
        lw=1.3, ms=4, label="topology-free baseline")
ax.plot(dis, [r["power"]["topo_L2_H1"] for r in cyc], "-s", color=BLU, lw=1.0,
        ms=4, mfc="none", label=r"$L^2$ landscape, $H_1$")
ax.plot(dis, [r["power"]["topo_sup_H1"] for r in cyc], "-v", color=ACC, lw=1.0,
        ms=4, mfc="none", label=r"sup landscape, $H_1$")
ax.set_xlabel("fraction of samples disrupted"); ax.set_ylabel("power")
ax.set_ylim(-0.04, 1.08)
ax.legend(frameon=False, fontsize=7, loc="lower right")
ax.set_title("(a) v2: continuous Gaussian model", fontsize=9, loc="left")

ax = axes[1]
d2 = [r["disruption"] for r in g0c]
ax.axhline(0.05, color=GRY, lw=0.6, ls=":")
ax.plot(d2, [r["power"]["baseline_pc2_var"] for r in g0c], "-o", color=INK,
        lw=1.3, ms=4, label="topology-free baseline")
ax.plot(d2, [r["power"]["topo_L2_H1"] for r in g0c], "-s", color=BLU, lw=1.0,
        ms=4, mfc="none", label=r"$L^2$ landscape, $H_1$")
ax.plot(d2, [r["power"]["topo_sup_H1"] for r in g0c], "-v", color=ACC, lw=1.0,
        ms=4, mfc="none", label=r"sup landscape, $H_1$")
ax.plot(d2, [r["power"]["topo_image_H1"] for r in g0c], "-^", color=GRN, lw=1.0,
        ms=4, mfc="none", label="persistence image")
ax.set_xlabel("fraction of samples disrupted")
ax.set_ylim(-0.04, 1.08)
ax.legend(frameon=False, fontsize=7, loc="upper left")
ax.set_title("(b) v3: realistic counts", fontsize=9, loc="left")
fig.tight_layout(); fig.savefig("fig_reversal_en.pdf", bbox_inches="tight")
plt.close(fig)
print("fig_reversal_en.pdf")

# ================================================================= Fig 6
iso = json.load(open("isolate_batch.json"))
fix = json.load(open("fix_null.json"))
exc = json.load(open("exchangeability.json"))

fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.9), sharey=True)
BAND = dict(color=GRN, alpha=0.12, lw=0)

ax = axes[0]
labs = ["continuous\nno batch", "continuous\nBATCH", "counts\nno batch", "counts\nBATCH"]
vals = [r["fpr"]["topo_sup_H1"] for r in iso]
ax.axhspan(0.0, 0.12, **BAND)
ax.bar(range(4), vals, color=[GRN if v < 0.15 else ACC for v in vals], width=0.62,
       edgecolor="white", linewidth=0.5)
ax.axhline(0.05, color=INK, lw=0.8, ls="--")
ax.set_xticks(range(4)); ax.set_xticklabels(labs, fontsize=6.3)
ax.set_ylabel("false-positive rate")
ax.set_title("(a) H-A: the batch?  REFUTED", fontsize=8, loc="left")

ax = axes[1]
labs = ["per arm", "joint", "inside the\nloop"]
vals = [r["fpr"]["topo_sup_H1"] for r in fix]
ax.axhspan(0.0, 0.12, **BAND)
ax.bar(range(3), vals, color=[ACC] * 3, width=0.6, edgecolor="white", linewidth=0.5)
ax.axhline(0.05, color=INK, lw=0.8, ls="--")
ax.set_xticks(range(3)); ax.set_xticklabels(labs, fontsize=6.3)
ax.set_title("(b) H-B: normalisation?  REFUTED", fontsize=8, loc="left")

ax = axes[2]
labs = ["SHARED\nplane", "independent\nplane"]
vals = [r["fpr"]["topo_sup_H1"] for r in exc]
ax.axhspan(0.0, 0.12, **BAND)
ax.bar(range(2), vals, color=[GRN if v < 0.15 else ACC for v in vals], width=0.5,
       edgecolor="white", linewidth=0.5)
ax.axhline(0.05, color=INK, lw=0.8, ls="--")
ax.set_xticks(range(2)); ax.set_xticklabels(labs, fontsize=6.3)
ax.set_title("(c) H-C: the null?  CONFIRMED", fontsize=8, loc="left")

for a in axes:
    a.set_ylim(0, 0.78)
    for patch in a.patches:
        if 0.3 < patch.get_width() < 1.0:
            h = patch.get_height()
            a.text(patch.get_x() + patch.get_width() / 2, h + 0.02, f"{h:.2f}",
                   ha="center", va="bottom", fontsize=6.2, color=INK)

fig.tight_layout(); fig.savefig("fig_diagnostic_en.pdf", bbox_inches="tight")
plt.close(fig)
print("fig_diagnostic_en.pdf")
print("all six English figures written")
