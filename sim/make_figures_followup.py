"""
make_figures_followup.py — figures de l'etude de suivi (directions 1, 2, 4).

Fig. 7  : SPECIFICITE — l'ATD ne detecte pas plus, elle detecte autre chose.
Fig. 8  : MAPPER — recuperation du sous-groupe et structure fabriquee dans du bruit.
Fig. 9  : GENERALITE du mode d'echec du nul non echangeable.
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

LANG = {}
LANG["fr"] = {
    "f7a": "(a) puissance par condition", "f7b": "(b) indice de specificite",
    "cond": ["aucune\nstructure", "gradient\nlineaire", "cycle\nfaible", "cycle\nfort"],
    "power": "puissance", "spec": "puissance(cycle) - puissance(gradient)",
    "nominal": "seuil nominal 0,05",
    "f8a": "(a) recuperation du sous-groupe", "f8b": "(b) structure fabriquee dans du bruit",
    "ari": "indice de Rand ajuste", "sil": "silhouette sur cohorte sans sous-groupe",
    "f9": "taux de faux positifs sous nul non echangeable",
    "exch": "nul echangeable", "nonexch": "nul NON echangeable",
    "topo": "topologique", "nontopo": "sans topologie",
    "stats7": ["H1 (ATD)", "H1 total (ATD)", "var CP1-2", "entropie ang.", "creux central"],
}
LANG["en"] = {
    "f7a": "(a) power by condition", "f7b": "(b) specificity index",
    "cond": ["no\nstructure", "linear\ngradient", "weak\ncycle", "strong\ncycle"],
    "power": "power", "spec": "power(cycle) - power(gradient)",
    "nominal": "nominal level 0.05",
    "f8a": "(a) subgroup recovery", "f8b": "(b) structure fabricated in noise",
    "ari": "adjusted Rand index", "sil": "silhouette on a subgroup-free cohort",
    "f9": "false-positive rate under a non-exchangeable null",
    "exch": "exchangeable null", "nonexch": "NON-exchangeable null",
    "topo": "topological", "nontopo": "topology-free",
    "stats7": ["H1 (TDA)", "H1 total (TDA)", "PC1-2 var", "ang. entropy", "hollowness"],
}

d2 = json.load(open("d2_singlecell_fixed.json"))
d1 = json.load(open("d1_mapper.json"))
d4 = json.load(open("d4_generality.json"))

KEYS = ["H1_gap", "H1_total", "PC2_var", "angular_entropy", "hollowness"]
IS_TOPO = [True, True, False, False, False]


def fig7(lang):
    L = LANG[lang]
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.0),
                             gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axes[0]
    x = np.arange(len(d2))
    w = 0.15
    for i, (k, lab, topo) in enumerate(zip(KEYS, L["stats7"], IS_TOPO)):
        vals = [r["power"][k] for r in d2]
        col = ACC if topo else BLU
        ax.bar(x + (i - 2) * w, vals, width=w, color=col,
               alpha=1.0 if topo else 0.45, edgecolor="white", linewidth=0.4,
               label=lab)
    ax.axhline(0.05, color=GRY, lw=0.8, ls=":")
    ax.text(-0.42, 0.09, L["nominal"], fontsize=6, color=GRY, ha="left")
    ax.set_xticks(x); ax.set_xticklabels(L["cond"], fontsize=7)
    ax.set_ylabel(L["power"]); ax.set_ylim(0, 1.30)
    ax.set_title(L["f7a"], fontsize=9, loc="left")
    ax.legend(frameon=False, fontsize=6.5, ncol=3, loc="upper center",
              bbox_to_anchor=(0.5, 1.02), columnspacing=1.0, handlelength=1.2)

    ax = axes[1]
    spec = [d2[3]["power"][k] - d2[1]["power"][k] for k in KEYS]
    cols = [ACC if t else BLU for t in IS_TOPO]
    alphas = [1.0 if t else 0.45 for t in IS_TOPO]
    bars = ax.barh(np.arange(len(KEYS)), spec, color=cols, edgecolor="white",
                   linewidth=0.5)
    for b, a in zip(bars, alphas):
        b.set_alpha(a)
    for i, v in enumerate(spec):
        ax.text(v + 0.03 if v >= 0 else v - 0.03, i, f"{v:.2f}".replace(".", ",")
                if lang == "fr" else f"{v:.2f}",
                va="center", ha="left" if v >= 0 else "right", fontsize=6.5)
    ax.set_yticks(np.arange(len(KEYS)))
    ax.set_yticklabels(L["stats7"], fontsize=7)
    ax.invert_yaxis()
    ax.axvline(0, color=INK, lw=0.7)
    ax.set_xlim(-0.15, 1.2)
    ax.set_xlabel(L["spec"], fontsize=7.5)
    ax.set_title(L["f7b"], fontsize=9, loc="left")

    fig.tight_layout()
    fig.savefig(f"fig_specificity_{lang}.pdf", bbox_inches="tight")
    plt.close(fig)


def fig8(lang):
    L = LANG[lang]
    rows = d1["subgroup_recovery"]
    ctrl = d1["negative_control"]
    METH = ["Mapper (mediane grille)", "Mapper (meilleur reglage)",
            "k-moyennes/ACP", "Ward/correlation", "spectral/kNN"]
    SHOW = ["Mapper (median)", "Mapper (best)", "k-means/PCA", "Ward", "spectral/kNN"]
    if lang == "fr":
        SHOW = ["Mapper (mediane)", "Mapper (meilleur)", "k-moyennes/ACP",
                "Ward", "spectral/kNN"]
    conds = [r["condition"] for r in rows]
    if lang == "en":
        conds = ["compact, weak", "compact, strong", "flare, weak", "flare, strong"]

    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.0),
                             gridspec_kw={"width_ratios": [1.6, 1]})
    ax = axes[0]
    x = np.arange(len(rows)); w = 0.15
    for i, (m, lab) in enumerate(zip(METH, SHOW)):
        vals = [r["ari"][m] for r in rows]
        errs = [r["ari_sd"][m] / np.sqrt(25) for r in rows]
        is_map = i < 2
        ax.bar(x + (i - 2) * w, vals, width=w,
               color=ACC if is_map else BLU, alpha=1.0 if is_map else 0.45,
               edgecolor="white", linewidth=0.4, label=lab,
               yerr=errs, error_kw=dict(lw=0.6, ecolor=GRY))
    ax.set_xticks(x); ax.set_xticklabels(conds, fontsize=7)
    ax.set_ylabel(L["ari"]); ax.set_ylim(0, 1.30)
    ax.set_title(L["f8a"], fontsize=9, loc="left")
    ax.legend(frameon=False, fontsize=6.5, ncol=3, loc="upper center",
              bbox_to_anchor=(0.5, 1.02), columnspacing=1.0, handlelength=1.2)

    ax = axes[1]
    sils = [ctrl[m]["silhouette"] for m in METH]
    cols = [ACC, ACC, BLU, BLU, BLU]
    alphas = [1.0, 1.0, 0.45, 0.45, 0.45]
    bars = ax.barh(np.arange(len(METH)), sils, color=cols, edgecolor="white",
                   linewidth=0.5)
    for b, a in zip(bars, alphas):
        b.set_alpha(a)
    for i, v in enumerate(sils):
        ax.text(v + 0.012 if v >= 0 else v - 0.012, i,
                (f"{v:+.2f}".replace(".", ",") if lang == "fr" else f"{v:+.2f}"),
                va="center", ha="left" if v >= 0 else "right", fontsize=6.5)
    ax.set_yticks(np.arange(len(METH))); ax.set_yticklabels(SHOW, fontsize=7)
    ax.invert_yaxis(); ax.axvline(0, color=INK, lw=0.7)
    ax.set_xlim(-0.12, 0.42)
    ax.set_xlabel(L["sil"], fontsize=7)
    ax.set_title(L["f8b"], fontsize=9, loc="left")

    fig.tight_layout()
    fig.savefig(f"fig_mapper_{lang}.pdf", bbox_inches="tight")
    plt.close(fig)


def fig9(lang):
    L = LANG[lang]
    names = [r["statistique"] for r in d4]
    if lang == "en":
        names = ["TDA sup landscape H1", "TDA persistence image H1",
                 "spectral (PC1-2 var)", "energy distance",
                 "Gaussian MMD", "PERMANOVA pseudo-F"]
    exch = [r["fpr_echangeable"] for r in d4]
    non = [r["fpr_non_echangeable"] for r in d4]
    topo = [r["topologique"] for r in d4]

    fig, ax = plt.subplots(figsize=(7.0, 2.9))
    y = np.arange(len(names)); h = 0.36
    ax.barh(y - h / 2, exch, height=h, color=GRN, alpha=0.55,
            edgecolor="white", linewidth=0.4, label=L["exch"])
    ax.barh(y + h / 2, non, height=h,
            color=[ACC if t else BLU for t in topo],
            edgecolor="white", linewidth=0.4, label=L["nonexch"])
    for i, v in enumerate(non):
        ax.text(v + 0.012, i + h / 2,
                (f"{v:.2f}".replace(".", ",") if lang == "fr" else f"{v:.2f}"),
                va="center", fontsize=6.5)
    ax.axvline(0.05, color=INK, lw=0.9, ls="--")
    ax.set_yticks(y); ax.set_yticklabels(names, fontsize=7.5)
    ax.invert_yaxis()
    ax.set_xlabel(L["f9"], fontsize=8)
    ax.set_xlim(0, 0.48)
    ax.legend(frameon=False, fontsize=7, loc="lower right")
    fig.tight_layout()
    fig.savefig(f"fig_generality_{lang}.pdf", bbox_inches="tight")
    plt.close(fig)


for lang in ("fr", "en"):
    fig7(lang); fig8(lang); fig9(lang)
    print(f"  {lang}: fig_specificity_{lang}.pdf, fig_mapper_{lang}.pdf, "
          f"fig_generality_{lang}.pdf")

spec = {k: d2[3]["power"][k] - d2[1]["power"][k] for k in KEYS}
print("\nIndice de specificite :", {k: round(v, 2) for k, v in spec.items()})
fl = d1["subgroup_recovery"][-1]["ari"]
print("Flare fort — meilleur Mapper :",
      round(max(fl["Mapper (mediane grille)"], fl["Mapper (meilleur reglage)"]), 3),
      "| meilleure reference :",
      round(max(fl["k-moyennes/ACP"], fl["Ward/correlation"], fl["spectral/kNN"]), 3))
