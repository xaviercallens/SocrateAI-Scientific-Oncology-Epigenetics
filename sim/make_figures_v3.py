"""
make_figures_v3.py — figures de la version 3.

Fig. 5 : LE RENVERSEMENT — l'avantage topologique etabli en v2 sur l'effet de
         boucle ne survit pas au passage aux comptages realistes.
Fig. 6 : LA CHAINE DE DIAGNOSTIC — deux hypotheses refutees avant la bonne.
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

# =========================================================== Fig. 5 : renversement
cyc = json.load(open("cyclic_results_fine.json"))      # v2, modele gaussien
g0c = json.load(open("g0_corrected.json"))             # v3, comptages realistes

fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1), sharey=True)

ax = axes[0]
d = [r["disruption"] for r in cyc]
ax.axhline(0.05, color=GRY, lw=0.6, ls=":")
ax.plot(d, [r["power"]["baseline_pc2_var"] for r in cyc], "-o", color=INK,
        lw=1.3, ms=4, label="reference sans topologie")
ax.plot(d, [r["power"]["topo_L2_H1"] for r in cyc], "-s", color=BLU, lw=1.0,
        ms=4, mfc="none", label=r"paysage $L^2$, $H_1$")
ax.plot(d, [r["power"]["topo_sup_H1"] for r in cyc], "-v", color=ACC, lw=1.0,
        ms=4, mfc="none", label=r"paysage sup, $H_1$")
ax.set_xlabel("fraction d'echantillons perturbes")
ax.set_ylabel("puissance")
ax.set_ylim(-0.04, 1.08)
ax.legend(frameon=False, fontsize=7, loc="lower right")
ax.set_title("(a) v2 : modele gaussien continu", fontsize=9, loc="left")

ax = axes[1]
d2 = [r["disruption"] for r in g0c]
ax.axhline(0.05, color=GRY, lw=0.6, ls=":")
ax.plot(d2, [r["power"]["baseline_pc2_var"] for r in g0c], "-o", color=INK,
        lw=1.3, ms=4, label="reference sans topologie")
ax.plot(d2, [r["power"]["topo_L2_H1"] for r in g0c], "-s", color=BLU, lw=1.0,
        ms=4, mfc="none", label=r"paysage $L^2$, $H_1$")
ax.plot(d2, [r["power"]["topo_sup_H1"] for r in g0c], "-v", color=ACC, lw=1.0,
        ms=4, mfc="none", label=r"paysage sup, $H_1$")
ax.plot(d2, [r["power"]["topo_image_H1"] for r in g0c], "-^", color=GRN, lw=1.0,
        ms=4, mfc="none", label="image de persistance")
ax.set_xlabel("fraction d'echantillons perturbes")
ax.set_ylim(-0.04, 1.08)
ax.legend(frameon=False, fontsize=7, loc="upper left")
ax.set_title("(b) v3 : comptages realistes", fontsize=9, loc="left")

fig.tight_layout()
fig.savefig("fig_reversal.pdf", bbox_inches="tight")
plt.close(fig)
print("Fig5 ecrite : fig_reversal.pdf")

# ====================================================== Fig. 6 : chaine de diagnostic
iso = json.load(open("isolate_batch.json"))
fix = json.load(open("fix_null.json"))
exc = json.load(open("exchangeability.json"))

fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.9), sharey=True)
BAND = dict(color=GRN, alpha=0.12, lw=0)

# (a) H-A : lot confondu
ax = axes[0]
labs = ["signal\ncontinu\nsans lot", "signal\ncontinu\nLOT", "comptages\nsans lot",
        "comptages\nLOT"]
vals = [r["fpr"]["topo_sup_H1"] for r in iso]
cols = [GRN if v < 0.15 else ACC for v in vals]
ax.axhspan(0.0, 0.12, **BAND)
ax.bar(range(4), vals, color=cols, width=0.62, edgecolor="white", linewidth=0.5)
ax.axhline(0.05, color=INK, lw=0.8, ls="--")
ax.set_xticks(range(4)); ax.set_xticklabels(labs, fontsize=6.3)
ax.set_ylabel("taux de faux positifs")
ax.set_title("(a) H-A : le lot ?  REFUTEE", fontsize=8, loc="left")

# (b) H-B : normalisation
ax = axes[1]
labs = ["par bras", "conjointe", "dans la\nboucle"]
vals = [r["fpr"]["topo_sup_H1"] for r in fix]
ax.axhspan(0.0, 0.12, **BAND)
ax.bar(range(3), vals, color=[ACC] * 3, width=0.6, edgecolor="white", linewidth=0.5)
ax.axhline(0.05, color=INK, lw=0.8, ls="--")
ax.set_xticks(range(3)); ax.set_xticklabels(labs, fontsize=6.3)
ax.set_title("(b) H-B : la normalisation ?  REFUTEE", fontsize=8, loc="left")

# (c) H-C : echangeabilite
ax = axes[2]
labs = ["plan\nPARTAGE", "plan\nindependant"]
vals = [r["fpr"]["topo_sup_H1"] for r in exc]
cols = [GRN if v < 0.15 else ACC for v in vals]
ax.axhspan(0.0, 0.12, **BAND)
ax.bar(range(2), vals, color=cols, width=0.5, edgecolor="white", linewidth=0.5)
ax.axhline(0.05, color=INK, lw=0.8, ls="--")
ax.set_xticks(range(2)); ax.set_xticklabels(labs, fontsize=6.3)
ax.set_title("(c) H-C : le nul ?  CONFIRMEE", fontsize=8, loc="left")

for a in axes:
    a.set_ylim(0, 0.78)
    for patch in a.patches:
        if 0.3 < patch.get_width() < 1.0:   # barres seulement, pas axhspan
            h = patch.get_height()
            a.text(patch.get_x() + patch.get_width() / 2, h + 0.02,
                   f"{h:.2f}".replace(".", ","), ha="center", va="bottom",
                   fontsize=6.2, color=INK)

fig.tight_layout()
fig.savefig("fig_diagnostic.pdf", bbox_inches="tight")
plt.close(fig)
print("Fig6 ecrite : fig_diagnostic.pdf")
print("  bande verte = zone de calibration acceptable (0 a 0,12)")
