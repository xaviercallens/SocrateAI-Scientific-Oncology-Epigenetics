"""
make_figures_v2.py — figures nouvelles de la version 2.

Fig. 3 : robustesse du constat beta1 sur 108 configurations.
Fig. 4 : LE RESULTAT CENTRAL DE LA v2 — puissance comparee de l'homologie
         persistante et d'une reference sans topologie, sur deux classes d'effet.
"""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif", "font.size": 9, "axes.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False,
})
INK, ACC, BLU, GRY, GRN = "#1a1a1a", "#8c2d19", "#2a4d69", "#9a9a9a", "#3d6b45"

# ------------------------------------------------------------------- Fig. 3
rob = json.load(open("robustness_betti.json"))
ratios = np.array([r["ratio"] for r in rob])
rhos = np.array([r["rho"] for r in rob])
ns = np.array([r["n_samples"] for r in rob])

fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9))

ax = axes[0]
ax.hist(ratios, bins=20, color=BLU, alpha=0.65, edgecolor="white", linewidth=0.4)
ax.axvline(1.0, color=ACC, lw=1.1, ls="--")
ax.annotate("inversion du constat\n(aucune observee)", xy=(1.0, ax.get_ylim()[1] * 0.72),
            xytext=(6, ax.get_ylim()[1] * 0.80), fontsize=7, color=ACC,
            arrowprops=dict(arrowstyle="->", color=ACC, lw=0.6))
ax.set_xlabel(r"rapport $\beta_1^{\mathrm{bruit}} / \beta_1^{\mathrm{structure}}$")
ax.set_ylabel("configurations")
ax.set_title("(a) 108 configurations balayees", fontsize=9, loc="left")

ax = axes[1]
for n, mk, cl in zip([30, 80, 200], ["o", "s", "^"], [GRY, BLU, ACC]):
    m = ns == n
    jitter = (np.random.default_rng(3).uniform(-0.012, 0.012, m.sum()))
    ax.scatter(rhos[m] + jitter, ratios[m], s=14, marker=mk, facecolor="none",
               edgecolor=cl, lw=0.8, label=f"$n$ = {n}")
ax.axhline(1.0, color=ACC, lw=0.8, ls="--")
ax.set_xlabel(r"force de co-expression $\rho$")
ax.set_ylabel("rapport")
ax.set_yscale("log")
ax.legend(frameon=False, fontsize=7.5, title="echantillons", title_fontsize=7.5)
ax.set_title(r"(b) l'ecart croit avec $\rho$", fontsize=9, loc="left")

fig.tight_layout()
fig.savefig("fig_robustness.pdf", bbox_inches="tight")
plt.close(fig)
print(f"Fig3 : ratio median {np.median(ratios):.1f}, min {ratios.min():.1f}, "
      f"inversions {int((ratios <= 1).sum())}")

# ------------------------------------------------------------------- Fig. 4
mde = json.load(open("mde_results.json"))
react = [r["reactivation"] for r in mde]
p_sup = [r["power"]["topo_sup_H1"] for r in mde]
p_l2 = [r["power"]["topo_L2_H1"] for r in mde]
p_all = [r["power"]["topo_sup_all"] for r in mde]
p_base = [r["power"]["baseline_frobenius"] for r in mde]

try:
    cyc = json.load(open("cyclic_results_fine.json"))
except FileNotFoundError:
    cyc = json.load(open("cyclic_results.json"))
dis = [r["disruption"] for r in cyc]
c_sup = [r["power"]["topo_sup_H1"] for r in cyc]
c_l2 = [r["power"]["topo_L2_H1"] for r in cyc]
c_pc2 = [r["power"]["baseline_pc2_var"] for r in cyc]

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1))

ax = axes[0]
ax.axhline(0.05, color=GRY, lw=0.6, ls=":")
ax.plot(react, p_base, "-o", color=INK, lw=1.3, ms=4,
        label="reference sans topologie")
ax.plot(react, p_all, "-^", color=GRN, lw=1.0, ms=4, mfc="none",
        label=r"paysage sup, $H_0{+}H_1$")
ax.plot(react, p_l2, "-s", color=BLU, lw=1.0, ms=4, mfc="none",
        label=r"paysage $L^2$, $H_1$")
ax.plot(react, p_sup, "-v", color=ACC, lw=1.0, ms=4, mfc="none",
        label=r"paysage sup, $H_1$")
ax.set_xlabel("fraction de genes reactives")
ax.set_ylabel("puissance")
ax.set_ylim(-0.04, 1.08)
ax.legend(frameon=False, fontsize=7, loc="upper left",
          bbox_to_anchor=(0.02, 0.86))
ax.set_title("(a) effet de force de module", fontsize=9, loc="left")

ax = axes[1]
ax.axhline(0.05, color=GRY, lw=0.6, ls=":")
ax.plot(dis, c_pc2, "-o", color=INK, lw=1.3, ms=4,
        label="reference sans topologie")
ax.plot(dis, c_l2, "-s", color=BLU, lw=1.0, ms=4, mfc="none",
        label=r"paysage $L^2$, $H_1$")
ax.plot(dis, c_sup, "-v", color=ACC, lw=1.0, ms=4, mfc="none",
        label=r"paysage sup, $H_1$")
ax.set_xlabel("fraction d'echantillons dont la boucle est detruite")
ax.set_ylabel("puissance")
ax.set_ylim(-0.04, 1.08)
ax.legend(frameon=False, fontsize=7, loc="center right")
ax.set_title("(b) effet de boucle", fontsize=9, loc="left")

fig.tight_layout()
fig.savefig("fig_power.pdf", bbox_inches="tight")
plt.close(fig)
print("Fig4 : module-strength  topo max =", max(max(p_sup), max(p_l2), max(p_all)),
      "| baseline =", max(p_base))
print("       loop effect     topo max =", max(max(c_sup), max(c_l2)),
      "| baseline =", max(c_pc2))
print("Figures : fig_robustness.pdf, fig_power.pdf")
