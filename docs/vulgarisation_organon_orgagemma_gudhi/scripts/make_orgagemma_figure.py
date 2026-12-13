#!/usr/bin/env python3
"""
Génère une figure pédagogique haute résolution (FR) dédiée à OrgaGemma :
Géométrie & Topologie des Organes (Betti beta_1, Simplexe 5 compartiments,
Well-Mixed vs Spatial, et Hiérarchie Inflamed / Excluded / Desert).
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch

OUT_DIR = Path(__file__).resolve().parent.parent / "images"
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.8,
    "axes.titleweight": "bold",
})

fig, axes = plt.subplots(2, 2, figsize=(15.0, 10.6), dpi=200)
fig.patch.set_facecolor("white")

rng = np.random.default_rng(42)

# ── Panneau A : Même nombre de cellules, géométries opposées (Well-Mixed aveugle !) ──
ax = axes[0, 0]
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-0.62, 0.72)
ax.axis("off")
ax.set_title("A. Pourquoi une tumeur n'est PAS une « soupe » (théorème d'indiscernabilité)", pad=8, color="#0f172a")

# Left box: Inflamed (mixed)
rect_l = FancyBboxPatch((-1.10, -0.50), 1.00, 1.08, boxstyle="round,pad=0.03",
                        facecolor="#ecfdf5", edgecolor="#059669", lw=1.6)
ax.add_patch(rect_l)
ax.text(-0.60, 0.50, "Architecture INFLAMMÉE\n(forêt ouverte : β₁ = 0)", ha="center", va="top",
        fontsize=9.2, fontweight="bold", color="#065f46")

# Tumor core left
theta = np.linspace(0, 2*np.pi, 14, endpoint=False)
tx_l = -0.60 + 0.16 * np.cos(theta) + rng.normal(0, 0.03, 14)
ty_l = -0.04 + 0.16 * np.sin(theta) + rng.normal(0, 0.03, 14)
# T-cells infiltrating deep inside
ix_l = -0.60 + 0.22 * rng.uniform(-1, 1, 14)
iy_l = -0.04 + 0.22 * rng.uniform(-1, 1, 14)
# Draw graph edges between close T-cells and tumor cells
for x1, y1 in zip(ix_l, iy_l):
    for x2, y2 in zip(tx_l, ty_l):
        if np.hypot(x1 - x2, y1 - y2) < 0.15:
            ax.plot([x1, x2], [y1, y2], color="#14b8a6", alpha=0.35, lw=0.9, zorder=1)
ax.scatter(tx_l, ty_l, s=70, c="#e11d48", edgecolors="#881337", lw=0.7, zorder=3, label="Cellules tumorales (14)")
ax.scatter(ix_l, iy_l, s=62, c="#0284c7", edgecolors="#0c4a6e", lw=0.7, marker="^", zorder=4, label="Lymphocytes T (14)")
ax.text(-0.60, -0.44, "14 tumorales + 14 T-cells\nContact direct maximal → attaque efficace",
        ha="center", va="bottom", fontsize=8.0, color="#065f46", fontweight="bold")

# Right box: Excluded (closed fibrous ring)
rect_r = FancyBboxPatch((0.10, -0.50), 1.00, 1.08, boxstyle="round,pad=0.03",
                        facecolor="#fff7ed", edgecolor="#ea580c", lw=1.6)
ax.add_patch(rect_r)
ax.text(0.60, 0.50, "Architecture EXCLUE\n(anneau fibreux fermé : β₁ ≥ 1)", ha="center", va="top",
        fontsize=9.2, fontweight="bold", color="#9a3412")

tx_r = 0.60 + 0.10 * np.cos(theta) + rng.normal(0, 0.015, 14)
ty_r = 0.05 + 0.10 * np.sin(theta) + rng.normal(0, 0.015, 14)
# Closed ring of fibroblasts
ang_f = np.linspace(0, 2*np.pi, 18, endpoint=False)
fx_r = 0.60 + 0.21 * np.cos(ang_f)
fy_r = 0.05 + 0.20 * np.sin(ang_f)
for i in range(len(ang_f)):
    j = (i + 1) % len(ang_f)
    ax.plot([fx_r[i], fx_r[j]], [fy_r[i], fy_r[j]], color="#d97706", lw=2.4, zorder=2)
ax.scatter(fx_r, fy_r, s=34, c="#f59e0b", edgecolors="#78350f", lw=0.7, marker="s", zorder=3)
# T-cells trapped OUTSIDE the ring
ang_t = np.linspace(0.2, 2*np.pi + 0.2, 14, endpoint=False)
ix_r = 0.60 + 0.30 * np.cos(ang_t)
iy_r = 0.05 + 0.28 * np.sin(ang_t)
ax.scatter(tx_r, ty_r, s=66, c="#e11d48", edgecolors="#881337", lw=0.7, zorder=3)
ax.scatter(ix_r, iy_r, s=58, c="#0284c7", edgecolors="#0c4a6e", lw=0.7, marker="^", zorder=4)
ax.text(0.60, -0.45, "14 tumorales + 14 T-cells (MÊMES COMPTES !)\nBloqués dehors → modèle « soupe » aveugle",
        ha="center", va="bottom", fontsize=7.6, color="#9a3412", fontweight="bold")

ax.text(0.0, 0.63, "Un compteur classique ne voit AUCUNE différence (14 vs 14) — OrgaGemma lit la topologie du graphe !",
        ha="center", va="center", fontsize=8.6, fontweight="bold", color="#1e293b",
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#f1f5f9", edgecolor="#64748b", lw=0.9))

# ── Panneau B : Topologie algébrique (Nombre de Betti beta_1 = E - V + b_0) ──
ax = axes[0, 1]
edges_range = np.arange(11, 22)
V = 12
b0 = 1
b1_vals = edges_range - V + b0
colors_b = ["#059669" if b == 0 else "#f59e0b" if b == 1 else "#dc2626" for b in b1_vals]
bars_b = ax.bar(edges_range, b1_vals, color=colors_b, edgecolor="#1e293b", linewidth=0.8, width=0.66)
for bar, val in zip(bars_b, b1_vals):
    ax.text(bar.get_x() + bar.get_width()/2, val + 0.22, f"β₁={val}", ha="center", va="bottom",
            fontsize=8.3, fontweight="bold", color="#0f172a")
ax.axhline(0, color="#0f172a", lw=0.9)
ax.axvline(11.5, color="#dc2626", ls="--", lw=1.2)
ax.set_xlabel("Nombre d'arêtes E du graphe stromal (pour V = 12 nœuds, b₀ = 1 composante)")
ax.set_ylabel("1er nombre de Betti  β₁ = E − V + b₀")
ax.set_ylim(-0.2, 13.4)
ax.set_title("B. Topologie des barrières : fermeture d'un cycle (β₁ = 0 → β₁ ≥ 1)", pad=8, color="#0f172a")
ax.annotate(
    "Forêt ouverte (E = 11)\nβ₁ = 0 : aucun mur fermé,\npassage libre !",
    xy=(11, 0.25), xytext=(10.7, 9.2),
    arrowprops=dict(arrowstyle="->", color="#059669", lw=1.4),
    fontsize=8.1, fontweight="bold", color="#065f46",
    bbox=dict(boxstyle="round,pad=0.32", facecolor="#ecfdf5", edgecolor="#059669", lw=0.9),
)
ax.annotate(
    "Fermeture d'un anneau (E ≥ V)\nβ₁ ≥ 1 : cycle topologique fermé !\nChaque nouvelle arête augmente β₁\n(théorèmes Lean 4 #10, #11, #12)",
    xy=(15, 4.3), xytext=(14.4, 10.1),
    arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.4),
    fontsize=8.0, fontweight="bold", color="#991b1b",
    bbox=dict(boxstyle="round,pad=0.32", facecolor="#fef2f2", edgecolor="#dc2626", lw=0.9),
)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", alpha=0.25)

# ── Panneau C : Simplexe 5 compartiments d'OrgaGemma & passage de messages borné ──
ax = axes[1, 0]
compartments = ["W : Stroma /\nVaisseaux", "N : Tissus\nsains voisins", "P : Cellules\nprolifératives", "T : Lymphocytes\nT / Immunité", "M : Macrophages\n(CXCL9 / SPP1)"]
# Illustrative archetype profiles summing strictly to 1.00 (unit simplex!)
prof_inf = [0.15, 0.15, 0.25, 0.30, 0.15]
prof_exc = [0.35, 0.10, 0.32, 0.11, 0.12]
prof_des = [0.22, 0.13, 0.55, 0.03, 0.07]
x = np.arange(len(compartments))
w = 0.25
ax.bar(x - w, prof_inf, width=w, color="#059669", edgecolor="#064e3b", lw=0.7, label="Organe Inflammé (Σ = 1,00)")
ax.bar(x,     prof_exc, width=w, color="#f59e0b", edgecolor="#78350f", lw=0.7, label="Organe Exclu (Σ = 1,00)")
ax.bar(x + w, prof_des, width=w, color="#dc2626", edgecolor="#7f1d1d", lw=0.7, label="Organe Désert (Σ = 1,00)")
ax.set_xticks(x)
ax.set_xticklabels(compartments, fontsize=8.3)
ax.set_ylim(0, 0.88)
ax.set_ylabel("Part de chaque compartiment (simplexe unité)")
ax.set_title("C. Simplexe 5-compartiments d'OrgaGemma & stabilité des messages", pad=8, color="#0f172a")
ax.legend(loc="upper left", fontsize=8.2, frameon=True, facecolor="#f8fafc")
ax.text(
    0.98, 0.96,
    "Garanties formelles OrgaGemmaGraph.lean :\n"
    "• Conservation exacte : sW + sN + sP + sT + sM = 1\n"
    "• Chaque compartiment borné dans [0, 1]\n"
    "• Passage de messages CellGemma → OrgaGemma :\n"
    "  |Σ Kᵢ · Δᵢ| ≤ 1 (zéro explosion numérique !)",
    transform=ax.transAxes, ha="right", va="top", fontsize=7.9,
    bbox=dict(boxstyle="round,pad=0.38", facecolor="#f5f3ff", edgecolor="#7c3aed", lw=0.9),
)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", alpha=0.25)

# ── Panneau D : Modificateur de risque RES (Inflammé < Exclu < Désert) & échappement PD-L1 ──
ax = axes[1, 1]
E_grid = np.linspace(0.0, 1.0, 200)
gamma = 1.5
res_base = 1.0 + gamma * (1.0 - E_grid)
res_pdl1 = 1.0 + gamma * (1.0 - E_grid * 0.55)  # PD-L1 escape q = 0.45

ax.plot(E_grid, res_base, color="#0284c7", lw=2.6, label="Modificateur RES : 1 + Γ·(1 − E)")
ax.plot(E_grid, res_pdl1, color="#dc2626", lw=2.4, ls="--", label="Avec échappement PD-L1 (E ↦ E·(1 − q))")
ax.fill_between(E_grid, res_base, res_pdl1, color="#fecaca", alpha=0.35, label="Sur-risque dû au frein PD-L1")

# Mark the 3 spatial regimes
pts = [(0.80, "Inflammé\n(E = 0,80)", "#059669"), (0.45, "Exclu\n(E = 0,45)", "#d97706"), (0.12, "Désert\n(E = 0,12)", "#dc2626")]
for ev, lbl, col in pts:
    yv = 1.0 + gamma * (1.0 - ev)
    ax.scatter([ev], [yv], s=95, c=col, edgecolors="#0f172a", lw=1.0, zorder=5)
    ax.annotate(lbl, xy=(ev, yv), xytext=(ev - 0.04, yv - 0.34),
                ha="center", fontsize=8.2, fontweight="bold", color=col,
                arrowprops=dict(arrowstyle="->", color=col, lw=1.2))

ax.set_xlabel("Efficacité de surveillance immunitaire spatiale E ∈ [0, 1]")
ax.set_ylabel("Modificateur de risque tumoral  M(Γ, E) ≥ 1")
ax.set_xlim(0.0, 1.02)
ax.set_ylim(0.85, 2.75)
ax.set_title("D. Hiérarchie spatiale (Inflammé < Exclu < Désert) & frein PD-L1", pad=8, color="#0f172a")
ax.legend(loc="lower left", fontsize=8.1, frameon=True, facecolor="#f8fafc")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(alpha=0.25)

fig.suptitle(
    "OrgaGemma — Géométrie, Topologie (β₁) et Invariants Formels des Organes (Socrate AI Lab)",
    fontsize=13.2, fontweight="bold", y=0.985, color="#0f172a",
)
fig.text(
    0.5, 0.008,
    "Illustration mathématique vulgarisée des invariants prouvés dans SocrateAI/OrgaGemmaGraph.lean (Lean 4 v4.36.0). Cadre strictement recherche fondamentale.",
    ha="center", fontsize=8.3, color="#475569", style="italic",
)
plt.tight_layout(rect=[0.0, 0.025, 1.0, 0.955], w_pad=2.2, h_pad=2.2)
fig.savefig(OUT_DIR / "fig_orgagemma_geometrie_topologie_fr.png", dpi=200)
plt.close(fig)
print("WROTE fig_orgagemma_geometrie_topologie_fr.png")
