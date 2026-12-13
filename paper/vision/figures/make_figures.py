#!/usr/bin/env python3
"""Figures of the vision paper (paper/vision), in English and French.

Written 2026-12-13 by a language model (Claude). Not human-checked.
Research only: no clinical claim, no medical advice.

Every plotted value is read from a file of this repository at run time
(result JSON, logs, the AureliaDB parquet snapshot). Nothing is typed in by
hand except labels. The only exception is figure 1, a diagram with no data.

Run from the repository root:

    python3 paper/vision/figures/make_figures.py

Needs matplotlib, numpy and duckdb (duckdb only reads the parquet snapshot
of the experiment database for figure 5).

Output: paper/vision/figures/fig{1..5}_*_{en,fr}.pdf (vector) and
paper/vision/figures/figure_values.json (the values that were plotted, for
the number checker in paper/vision/NUMBERS.md).

Colour rules (dataviz skill): colour by job, validated two-slot categorical
palette (blue #257de0, orange #f47230; validator: all checks pass, contrast
warning relieved by direct labels and marker shape), neutral grey for
reference distributions, one axis per panel, text in text inks only.
"""
import json
import re
from pathlib import Path

import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
RES = ROOT / "results"

BLUE = "#257de0"
ORANGE = "#f47230"
INK = "#191919"
INK2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
NULLGREY = "#b5b5b5"
WASH = "#eaf2fc"  # blue wash (about 10 % of the series hue on white)
PANEL = "#f6f6f6"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 7.5,
    "pdf.fonttype": 42,
    "axes.edgecolor": AXIS,
    "axes.linewidth": 0.6,
    "axes.labelcolor": INK2,
    "xtick.color": INK2,
    "ytick.color": INK2,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "text.color": INK,
    "svg.hashsalt": "vision",
})
W = 6.4  # inches: the text width of the paper, so nothing is rescaled

VALUES = {}


def J(name):
    return json.loads((RES / name).read_text())


def fmt(x, nd, lang, sign=False):
    s = f"{x:+.{nd}f}" if sign else f"{x:.{nd}f}"
    s = s.replace("-", "−")
    return s.replace(".", ",") if lang == "fr" else s


def save(fig, stem, lang):
    path = OUT / f"{stem}_{lang}.pdf"
    fig.savefig(path, metadata={"CreationDate": None, "ModDate": None,
                                "Producer": "matplotlib", "Creator": "make_figures.py"})
    plt.close(fig)
    print("wrote", path.relative_to(ROOT))


# --------------------------------------------------------------------------
# Figure 1: the seven layers and the agent workflow (diagram, no data)
# --------------------------------------------------------------------------
L1 = {
    "en": {
        "left": "Seven layers, seven checks",
        "right": "Who does what: the workflow of one test",
        "layers": [
            ("C0", "Data", "public data sets, pinned by hash"),
            ("C1", "Frozen bench", "tests replayable on any model"),
            ("C2", "Neural knowledge", "a model predicts and embeds"),
            ("C3", "Structure", "graphs, topology, ontology"),
            ("C4", "Dynamics", "equations stepped by a solver"),
            ("C5", "Formal", "statements proved in Lean"),
            ("C6", "Verdict", "interval, chance share, ledger"),
        ],
        "lanes": ["Writer agents\n(language models)", "Review loop\n(separate session)", "Human owner"],
        "w": ["1. Write the rule\nand its threshold", "2. Freeze the script\n(hash), commit, push",
              "3. One run,\none analysis", "4. Facts file\n+ pull request"],
        "r": ["5. Recompute the\nnumbers at source", "6. Run the two\nvalidators",
              "7. Merge, or append\n“Corrections after review”"],
        "o": ["Sets the question\nand the priorities", "Authorises held-out\ndata and long runs",
              "Reviews pull requests\nmarked “Owner Review”",
              "Decides publication\nand authorship"],
        "note": "Neural layers propose (C2). Symbolic layers check (C3, C5). C6 records the outcome, pass or fail.",
        "fail": "A failed check stops the chain;\nit is published, not hidden",
    },
    "fr": {
        "left": "Sept couches, sept contrôles",
        "right": "Qui fait quoi : le parcours d'un test",
        "layers": [
            ("C0", "Données", "jeux publics, figés par empreinte"),
            ("C1", "Banc figé", "tests rejouables sur tout modèle"),
            ("C2", "Connaissance neuronale", "un modèle prédit et représente"),
            ("C3", "Structure", "graphes, topologie, ontologie"),
            ("C4", "Dynamique", "équations avancées par un solveur"),
            ("C5", "Formel", "énoncés prouvés en Lean"),
            ("C6", "Verdict", "intervalle, part du hasard, registre"),
        ],
        "lanes": ["Agents rédacteurs\n(modèles de langage)", "Boucle de relecture\n(session séparée)",
                  "Responsable humain"],
        "w": ["1. Écrire la règle\net son seuil", "2. Figer le script par son\nempreinte, commit, push",
              "3. Un seul run,\nune seule analyse", "4. Fichier de faits\n+ pull request"],
        "r": ["5. Recalculer les\nnombres à la source", "6. Lancer les deux\nvalidateurs",
              "7. Fusionner, ou ajouter\ndes corrections écrites"],
        "o": ["Fixe la question\net les priorités", "Autorise données\nréservées et longs runs",
              "Relit les pull requests\n« Owner Review »",
              "Décide la publication\net les auteurs"],
        "note": "Les couches neuronales proposent (C2). Les couches symboliques vérifient (C3, C5). "
                "C6 consigne l'issue, réussite ou échec.",
        "fail": "Un contrôle qui échoue arrête la chaîne ;\nil est publié, pas caché",
    },
}


def box(ax, x, y, w, h, fc, ec=AXIS, lw=0.6):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
                       fc=fc, ec=ec, lw=lw, transform=ax.transAxes, clip_on=False)
    ax.add_patch(p)
    return p


def arrow(ax, p0, p1, color=INK2, rad=0.0):
    a = FancyArrowPatch(p0, p1, transform=ax.transAxes, arrowstyle="-|>", mutation_scale=7,
                        lw=0.8, color=color, shrinkA=0, shrinkB=0,
                        connectionstyle=f"arc3,rad={rad}", clip_on=False)
    ax.add_patch(a)


def fig1(lang):
    t = L1[lang]
    fig = plt.figure(figsize=(W, 4.35))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    # left panel: layers
    ax.text(0.015, 0.965, t["left"], fontsize=8.2, fontweight="bold", va="top")
    ax.text(0.345, 0.965, t["right"], fontsize=8.2, fontweight="bold", va="top")
    top, h, gap = 0.905, 0.092, 0.018
    lw_ = 0.305
    for i, (code, name, ex) in enumerate(t["layers"]):
        y = top - (i + 1) * h - i * gap
        neural = code == "C2"
        symbolic = code in ("C3", "C5")
        fc = WASH if neural else ("#fdeee6" if symbolic else PANEL)
        box(ax, 0.015, y, lw_, h, fc)
        ax.add_patch(plt.Rectangle((0.015, y), 0.006, h, transform=ax.transAxes, lw=0,
                                   fc=BLUE if neural else (ORANGE if symbolic else AXIS)))
        ax.text(0.032, y + h * 0.66, f"{code}  {name}", fontsize=7.8, fontweight="bold", va="center")
        ax.text(0.032, y + h * 0.27, ex, fontsize=6.9, color=INK2, va="center")
        if i < 6:
            arrow(ax, (0.015 + lw_ / 2, y - 0.001), (0.015 + lw_ / 2, y - gap + 0.001))
    # right panel: three lanes
    lane_x = [0.345, 0.563, 0.781]
    lane_w = [0.209, 0.209, 0.209]
    lane_top, lane_bot = 0.905, 0.145
    for x, w_, name in zip(lane_x, lane_w, t["lanes"]):
        box(ax, x, lane_bot, w_, lane_top - lane_bot, "#ffffff")
        ax.text(x + w_ / 2, lane_top - 0.012, name, ha="center", va="top", fontsize=7.4,
                fontweight="bold", linespacing=1.25)
    bh = 0.108

    def stack(x, w_, labels, fc, y0, step):
        pos = []
        for k, lab in enumerate(labels):
            y = y0 - k * step
            box(ax, x + 0.008, y, w_ - 0.016, bh, fc)
            ax.text(x + w_ / 2, y + bh / 2, lab, ha="center", va="center", fontsize=6.6,
                    linespacing=1.3)
            pos.append(y)
        return pos

    step = 0.158
    y0 = 0.905 - 0.105 - bh
    wy = stack(lane_x[0], lane_w[0], t["w"], WASH, y0, step)
    ry = stack(lane_x[1], lane_w[1], t["r"], "#fdeee6", y0 - step * 0.5, step)
    oy = stack(lane_x[2], lane_w[2], t["o"], PANEL, y0, step)
    xc0 = lane_x[0] + lane_w[0] / 2
    for k in range(3):
        arrow(ax, (xc0, wy[k] - 0.001), (xc0, wy[k + 1] + bh + 0.001))
    xc1 = lane_x[1] + lane_w[1] / 2
    for k in range(2):
        arrow(ax, (xc1, ry[k] - 0.001), (xc1, ry[k + 1] + bh + 0.001))
    # writer step 4 -> review step 5 (up and across), review -> owner review box
    arrow(ax, (lane_x[0] + lane_w[0] - 0.008, wy[3] + bh * 0.75), (lane_x[1] + 0.008, ry[0] + bh * 0.25),
          rad=-0.25)
    arrow(ax, (lane_x[1] + lane_w[1] - 0.008, ry[2] + bh / 2), (lane_x[2] + 0.008, oy[2] + bh / 2), rad=0.0)
    # owner -> writer step 1
    arrow(ax, (lane_x[2] + 0.008, oy[0] + bh * 0.8), (lane_x[0] + lane_w[0] - 0.008, wy[0] + bh * 0.8),
          rad=0.12)
    ax.text(0.015, 0.058, t["note"], fontsize=6.9, color=INK2, va="center")
    ax.text(0.015, 0.02, t["fail"].replace("\n", " "), fontsize=6.9, color=INK2, va="center")
    # legend swatches for the layer accents
    save(fig, "fig1_layers_workflow", lang)


# --------------------------------------------------------------------------
# Figure 2: registered gains with intervals (forest style), pass and fail
# --------------------------------------------------------------------------
L2 = {
    "en": {
        "p1": "CellGemma blended with the observed mean: gain in Pearson r (goal +0.0035, dotted)",
        "p2": "CellGemma latent probe: Spearman rho between latent and observed similarity",
        "p3": "OrgaGemma: gain in within-primary AUROC on 4,675 held-out patients",
        "p4": "Co-mutation graph (D234): connectivity drop, curvature cut minus betweenness cut",
        "rows1": ["K562 (150 knockdowns)", "Jurkat, first run (152)", "Jurkat, 3 contexts (152)",
                  "Primary CD4+ T cells (150)", "iPSC (150)", "iPSC, 3 contexts, w = 0.2 (80)"],
        "rows2": ["Middle layer", "Last layer"],
        "text": "Text baseline, no model (reference)",
        "rows3": ["v4, subtype (over primary alone)", "v5, instability (over v4)"],
        "rows4": ["Colorectal, SYSUCC (1,015)", "Colorectal, TCGA (534)", "Breast, TCGA (965)"],
        "pass": "PASS", "fail": "FAIL",
        "lp": "passes its registered rule", "lf": "fails its registered rule",
        "ci": "bars: 95 % bootstrap interval",
    },
    "fr": {
        "p1": "CellGemma mélangé à la moyenne observée : gain en r de Pearson (but +0,0035, pointillé)",
        "p2": "Sonde latente CellGemma : rho de Spearman entre similarité latente et observée",
        "p3": "OrgaGemma : gain d'AUROC à primaire fixé, 4 675 patients tenus à l'écart",
        "p4": "Graphe de co-mutations (D234) : chute de connectivité, courbure moins centralité",
        "rows1": ["K562 (150 extinctions)", "Jurkat, premier run (152)", "Jurkat, 3 contextes (152)",
                  "Cellules T CD4+ primaires (150)", "iPSC (150)", "iPSC, 3 contextes, w = 0,2 (80)"],
        "rows2": ["Niveau du milieu", "Dernier niveau"],
        "text": "Base texte, sans modèle (référence)",
        "rows3": ["v4, sous-type (contre primaire seul)", "v5, instabilité (contre v4)"],
        "rows4": ["Côlon-rectum, SYSUCC (1 015)", "Côlon-rectum, TCGA (534)", "Sein, TCGA (965)"],
        "pass": "RÉUSSITE", "fail": "ÉCHEC",
        "lp": "réussit sa règle enregistrée", "lf": "échoue à sa règle enregistrée",
        "ci": "barres : intervalle bootstrap à 95 %",
    },
}


def forest_data():
    k = J("cellgemma_blend_prior_20261210_result.json")
    j1 = J("cellgemma_blend_secondary_jurkat_first_run_20261210.json")
    j3 = J("cellgemma_jurkat_ctx_20261211_blend_secondary.json")
    cd4 = J("cellgemma_cd4_blend_20261211_result.json")
    ips = J("cellgemma_ipsc_blend_20261212_result.json")
    ip3 = J("cellgemma_ipsc_ctx3_20261212_result.json")
    p1 = [(k["blend_gain"]["mean"], k["blend_gain"]["ci95"], k["verdict"]),
          (j1["blend_minus_loo"]["mean"], j1["blend_minus_loo"]["ci95"], j1["verdict"]),
          (j3["blend_minus_loo"]["mean"], j3["blend_minus_loo"]["ci95"], j3["verdict"]),
          (cd4["blend_gain"]["mean"], cd4["blend_gain"]["ci95"], cd4["verdict"]),
          (ips["blend_gain"]["mean"], ips["blend_gain"]["ci95"], ips["verdict"]),
          (ip3["blend_gain"]["mean"], ip3["blend_gain"]["ci95"], ip3["verdict"])]
    lp = J("cellgemma_latent_probe_20261213_result.json")
    p2 = [(lp["layers"][n]["rho"], lp["layers"][n]["boot_ci95_over_genes"], lp["layers"][n]["verdict"])
          for n in ("middle", "last")]
    text_rho = lp["baselines"]["text_hashed_3gram"]["rho"]
    v4 = J("orgagemma_v4_subtype_20261208.json")["verdict_arm_within_primary"]
    v5 = J("orgagemma_v5_holdout_d235_20261210_result.json")
    p3 = [(v4["mean_gain"], v4["ci95"], v4["verdict"]),
          (v5["Instability_Only_H20"]["delta_within_auroc"], v5["paired_bootstrap"]["delta_auroc_ci95"],
           "PASS" if v5["joint_criteria"]["joint_pass"] else "FAIL")]
    rep = J("d234_colorectal_replication_20261212_result.json")["cohorts"]
    br = J("d234_p1_third_cancer_20261213_result.json")
    p4 = []
    for c in ("crc_sysucc_2022", "coadread_tcga_pan_can_atlas_2018"):
        t = rep[c]["test_p1"]
        ok = t["ci_lo_gt_0"] and t["p_one_sided"] <= 0.05
        p4.append((t["obs_drop_diff_orc_minus_eb"], t["boot_ci95"], "PASS" if ok else "FAIL"))
    p4.append((br["test_p1"]["obs_drop_diff_orc_minus_eb"], br["test_p1"]["boot_ci95"], br["p1_verdict_by_rule"]))
    goal = j1["goal"]
    VALUES["fig2"] = {"cellgemma_blend": p1, "latent_probe": p2, "text_baseline_rho": text_rho,
                      "orgagemma": p3, "d234_p1": p4, "blend_goal": goal}
    return p1, p2, text_rho, p3, p4, goal


def fig2(lang):
    t = L2[lang]
    p1, p2, text_rho, p3, p4, goal = forest_data()
    fig = plt.figure(figsize=(W, 6.1))
    heights = [6, 3, 2, 3]
    gs = fig.add_gridspec(4, 1, height_ratios=heights, hspace=0.78, left=0.335, right=0.985,
                          top=0.925, bottom=0.05)
    panels = [(p1, t["rows1"], t["p1"], 4), (p2, t["rows2"], t["p2"], 4),
              (p3, t["rows3"], t["p3"], 3), (p4, t["rows4"], t["p4"], 3)]
    for i, (rows, names, title, nd) in enumerate(panels):
        ax = fig.add_subplot(gs[i])
        n = len(rows)
        ax.axvline(0, color=AXIS, lw=0.8, zorder=1)
        los = [r[1][0] for r in rows] + [0]
        his = [r[1][1] for r in rows] + [0]
        if i == 1:
            his.append(text_rho)
        span = max(his) - min(los)
        ax.set_xlim(min(los) - 0.06 * span, max(his) + 0.42 * span)
        for y, (m, ci, verdict) in enumerate(rows):
            ok = verdict == "PASS"
            col = BLUE if ok else ORANGE
            ax.plot(ci, [y, y], color=col, lw=2, solid_capstyle="round", zorder=2)
            ax.plot([m], [y], marker="o" if ok else "s", ms=6.5, mfc=col if ok else "#ffffff",
                    mec="#ffffff" if ok else col, mew=1.3 if ok else 1.6, zorder=3, ls="none")
            lab = f"{fmt(m, nd, lang, sign=m != 0)}  {t['pass'] if ok else t['fail']}"
            ax.text(max(ci[1], goal if i == 0 else 0) + 0.03 * span, y, lab, va="center", ha="left", fontsize=7.2)
        if i == 0:
            ax.axvline(goal, color=INK2, lw=0.8, ls=(0, (1, 2)), zorder=1)
        if i == 1:
            ax.plot([text_rho], [n], marker="D", ms=6, mfc=NULLGREY, mec="#ffffff", mew=1.0,
                    ls="none", zorder=3)
            ax.text(text_rho + 0.03 * span, n, fmt(text_rho, 4, lang, sign=True), va="center", ha="left",
                    fontsize=7.2)
            names = names + [t["text"]]
            n += 1
        ax.set_ylim(n - 0.4, -0.6)
        ax.set_yticks(range(n))
        ax.set_yticklabels(names, fontsize=7.4, color=INK)
        ax.set_title(title, loc="left", fontsize=7.8, fontweight="bold", x=-0.5, pad=5)
        ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(6))
        if lang == "fr":
            ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
                lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−")))
        ax.grid(axis="x", color=GRID, lw=0.5, zorder=0)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", pad=4)
    handles = [plt.Line2D([], [], marker="o", ms=6.5, mfc=BLUE, mec="#ffffff", color=BLUE, lw=2, label=t["lp"]),
               plt.Line2D([], [], marker="s", ms=6.5, mfc="#ffffff", mec=ORANGE, mew=1.6, color=ORANGE, lw=2,
                          label=t["lf"]),
               plt.Line2D([], [], lw=0, label=t["ci"])]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.01, 1.0), ncol=3, frameon=False,
               fontsize=7.2, handlelength=2.2, columnspacing=1.6)
    save(fig, "fig2_registered_gains", lang)


# --------------------------------------------------------------------------
# Figure 3: a panel or signature against matched random panels
# --------------------------------------------------------------------------
L3 = {
    "en": {
        "t1": "Published 30-gene neural signature (NRTS, lung cancer): pooled AUC for response",
        "t2": "Co-mutation panel, colorectal SYSUCC: curvature minus betweenness drop",
        "t3": "Co-mutation panel, colorectal TCGA",
        "t4": "Co-mutation panel, breast TCGA",
        "obs": "published or curated panel", "null": "matched random panels",
        "share": "share of the 10,000 random panels at least as high: {s}",
        "pemp": "{k} of 200 random panels at least as high; empirical p = {p}",
        "mean": "mean", "p95": "95th centile",
    },
    "fr": {
        "t1": "Signature neurale publiée de 30 gènes (NRTS, poumon) : AUC groupée pour la réponse",
        "t2": "Panel de co-mutations, côlon-rectum SYSUCC : chute par courbure moins par centralité",
        "t3": "Panel de co-mutations, côlon-rectum TCGA",
        "t4": "Panel de co-mutations, sein TCGA",
        "obs": "panel publié ou retenu", "null": "panels aléatoires appariés",
        "share": "part des 10 000 panels aléatoires au moins aussi hauts : {s}",
        "pemp": "{k} panels aléatoires sur 200 au moins aussi hauts ; p empirique = {p}",
        "mean": "moyenne", "p95": "95ᵉ centile",
    },
}


def swarm_y(x, rng, width=0.32):
    """Deterministic vertical jitter, denser where the values pile up."""
    return rng.uniform(-width, width, size=len(x))


def fig3(lang):
    t = L3[lang]
    nr = J("nrts_replay_20261213_result.json")
    pn = J("d234_p1_panel_null_20261212_result.json")["cohorts"]
    br = J("d234_p1_third_cancer_20261213_result.json")["matched_null"]
    VALUES["fig3"] = {
        "nrts": {"observed": nr["E1_pooled_auc_low"], **{k: nr["E1_random_panel_null"][k]
                                                         for k in ("mean", "sd", "p95", "share_ge_observed")}},
        "sysucc": {k: pn["crc_sysucc_2022"][k] for k in ("observed_p1_difference", "null_mean",
                                                         "empirical_p_one_sided")},
        "tcga": {k: pn["coadread_tcga_pan_can_atlas_2018"][k] for k in ("observed_p1_difference", "null_mean",
                                                                      "empirical_p_one_sided")},
        "breast": {k: br[k] for k in ("observed_p1_difference", "null_mean", "empirical_p_one_sided",
                                      "n_null_at_least_observed")},
    }
    fig = plt.figure(figsize=(W, 5.3))
    gs = fig.add_gridspec(4, 1, hspace=1.25, left=0.03, right=0.97, top=0.885, bottom=0.115)
    rng = np.random.default_rng(20261213)

    def style(ax, title):
        ax.set_yticks([])
        ax.set_ylim(-0.75, 0.75)
        ax.set_title(title, loc="left", fontsize=7.8, fontweight="bold", pad=4)
        ax.grid(axis="x", color=GRID, lw=0.5, zorder=0)
        ax.set_axisbelow(True)
        if lang == "fr":
            ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
                lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−")))

    def observed(ax, x):
        ax.plot([x], [0], marker="o", ms=8, mfc=BLUE, mec="#ffffff", mew=1.5, ls="none", zorder=5)

    # NRTS: only the summary of the null is stored
    ax = fig.add_subplot(gs[0])
    n = nr["E1_random_panel_null"]
    ax.plot([n["mean"] - n["sd"], n["mean"] + n["sd"]], [0, 0], color=NULLGREY, lw=5, solid_capstyle="butt",
            zorder=2)
    for xv, lab in ((n["mean"], t["mean"]), (n["p95"], t["p95"])):
        ax.plot([xv, xv], [-0.38, 0.38], color=INK2, lw=1.0, zorder=3)
        ax.text(xv, 0.48, lab, ha="center", va="bottom", fontsize=6.6, color=INK2)
    observed(ax, nr["E1_pooled_auc_low"])
    ax.text(nr["E1_pooled_auc_low"] + 0.008, 0, fmt(nr["E1_pooled_auc_low"], 3, lang), va="center", fontsize=7.4)
    ax.text(1.0, -0.62, t["share"].format(s=fmt(n["share_ge_observed"], 4, lang)), transform=ax.transAxes,
            ha="right", va="top", fontsize=6.8, color=INK2)
    ax.set_xlim(0.40, 0.93)
    style(ax, t["t1"])

    def cohort(slot, null, obs, k, p, title, xlim):
        ax = fig.add_subplot(gs[slot])
        null = np.asarray(null)
        ax.scatter(null, swarm_y(null, rng), s=9, color=NULLGREY, lw=0, alpha=0.8, zorder=2)
        observed(ax, obs)
        ax.annotate(fmt(obs, 3, lang, sign=obs != 0), (obs, 0), xytext=(0, 9), textcoords="offset points",
                    ha="center", fontsize=7.4,
                    bbox=dict(fc="#ffffff", ec="none", pad=0.6, alpha=0.85))
        ax.text(1.0, -0.62, t["pemp"].format(k=k, p=fmt(p, 3, lang)), transform=ax.transAxes, ha="right",
                va="top", fontsize=6.8, color=INK2)
        ax.set_xlim(*xlim)
        style(ax, title)

    # One x range for the three cohorts, taken from the data: every random panel must be visible.
    every = (list(pn["crc_sysucc_2022"]["null_values"]) + list(pn["coadread_tcga_pan_can_atlas_2018"]["null_values"])
             + list(br["null_values"]) + [pn["crc_sysucc_2022"]["observed_p1_difference"],
                                          pn["coadread_tcga_pan_can_atlas_2018"]["observed_p1_difference"],
                                          br["observed_p1_difference"]])
    xlim = (np.floor(min(every) * 10 - 0.5) / 10, np.ceil(max(every) * 10 + 0.5) / 10)
    assert xlim[0] < min(every) and max(every) < xlim[1]
    VALUES["fig3"]["cohort_x_range"] = [float(xlim[0]), float(xlim[1])]
    s = pn["crc_sysucc_2022"]
    cohort(1, s["null_values"], s["observed_p1_difference"],
           int(sum(v >= s["observed_p1_difference"] for v in s["null_values"])), s["empirical_p_one_sided"],
           t["t2"], xlim)
    s = pn["coadread_tcga_pan_can_atlas_2018"]
    cohort(2, s["null_values"], s["observed_p1_difference"],
           int(sum(v >= s["observed_p1_difference"] for v in s["null_values"])), s["empirical_p_one_sided"],
           t["t3"], xlim)
    cohort(3, br["null_values"], br["observed_p1_difference"], br["n_null_at_least_observed"],
           br["empirical_p_one_sided"], t["t4"], xlim)
    handles = [plt.Line2D([], [], marker="o", ms=8, mfc=BLUE, mec="#ffffff", mew=1.5, ls="none", label=t["obs"]),
               plt.Line2D([], [], marker="o", ms=4.5, mfc=NULLGREY, mec="none", ls="none", label=t["null"])]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 1.0), ncol=2, frameon=False, fontsize=7.2)
    save(fig, "fig3_matched_random_panels", lang)


# --------------------------------------------------------------------------
# Figure 4: the epigenetic switch, end states against the writer factor theta
# --------------------------------------------------------------------------
L4 = {
    "en": {
        "top": "Number of distinct end states reached from two opposite starts",
        "bot": "Methylated fraction m at the end of the simulation",
        "x": "writer-rate factor θ (θ < 1: writing enzymes weakened)",
        "low": "start near the unmethylated state", "high": "start near the methylated state",
        "win": "memory window\n(exact: {a} to {b})",
        "one": "one state: memory lost", "two": "two states",
    },
    "fr": {
        "top": "Nombre d'états finaux distincts atteints depuis deux départs opposés",
        "bot": "Fraction méthylée m à la fin de la simulation",
        "x": "facteur θ sur les vitesses d'écriture (θ < 1 : enzymes d'écriture affaiblies)",
        "low": "départ près de l'état non méthylé", "high": "départ près de l'état méthylé",
        "win": "fenêtre de mémoire\n(exact : {a} à {b})",
        "one": "un seul état : mémoire perdue", "two": "deux états",
    },
}


def switch_data():
    rows = []
    pat = re.compile(r"^(\d\.\d+)\s+\(([\d.]+), ([\d.]+)\)\s+\(([\d.]+), ([\d.]+)\)\s+\S+\s+(\d)\s")
    for line in (RES / "switch_dynamics_20261212_log.txt").read_text().splitlines():
        m = pat.match(line)
        if m:
            rows.append(tuple(float(g) for g in m.groups()))
    thr = [float(x) for x in re.findall(r"threshold in \[[^\]]+\] ~ ([\d.]+)", (RES / "threshold_log.txt").read_text())]
    rows.sort()
    VALUES["fig4"] = {"rows_theta_ulow_mlow_uhigh_mhigh_states": rows, "exact_thresholds": thr[:2]}
    return rows, thr[:2]


def fig4(lang):
    t = L4[lang]
    rows, thr = switch_data()
    th = np.array([r[0] for r in rows])
    m_lo = np.array([r[2] for r in rows])
    m_hi = np.array([r[4] for r in rows])
    ns = np.array([int(r[5]) for r in rows])
    fig = plt.figure(figsize=(W, 4.0))
    gs = fig.add_gridspec(2, 1, height_ratios=[1, 2.1], hspace=0.42, left=0.075, right=0.985, top=0.93,
                          bottom=0.115)
    a0 = fig.add_subplot(gs[0])
    a1 = fig.add_subplot(gs[1], sharex=a0)
    for ax in (a0, a1):
        ax.axvspan(thr[0], thr[1], color=WASH, lw=0, zorder=0)
        ax.grid(axis="y", color=GRID, lw=0.5, zorder=0)
        ax.set_axisbelow(True)
        if lang == "fr":
            ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))
            ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))
    a0.plot(th, ns, marker="o", ms=6.5, mfc=INK2, mec="#ffffff", mew=1.2, ls="none", zorder=3)
    a0.set_ylim(0, 2.75)
    a0.set_yticks([0, 1, 2])
    a0.set_title(t["top"], loc="left", fontsize=7.8, fontweight="bold", pad=4)
    a0.text(0.56, 1.32, t["one"], fontsize=7.2, color=INK2, ha="center")
    a0.text(thr[0] - 0.012, 2.0, t["two"], fontsize=7.2, color=INK2, ha="right", va="center")
    a0.tick_params(labelbottom=False)
    a1.plot(th, m_lo, color=BLUE, lw=2, marker="o", ms=6, mec="#ffffff", mew=1.2, zorder=3, label=t["low"])
    a1.plot(th, m_hi, color=ORANGE, lw=2, marker="s", ms=5.5, mec="#ffffff", mew=1.2, zorder=4, label=t["high"])
    a1.set_ylim(-0.03, 0.62)
    a1.set_title(t["bot"], loc="left", fontsize=7.8, fontweight="bold", pad=4)
    a1.set_xlabel(t["x"], fontsize=7.6)
    a1.set_xlim(0.15, 1.09)
    a1.legend(loc="upper left", frameon=False, fontsize=7.2, bbox_to_anchor=(0.0, 0.98))
    a1.annotate(t["win"].format(a=fmt(thr[0], 4, lang), b=fmt(thr[1], 4, lang)), (thr[0], 0.27),
                xytext=(-8, 0), textcoords="offset points", ha="right", va="center", fontsize=7.0, color=INK2)
    save(fig, "fig4_epigenetic_switch", lang)


# --------------------------------------------------------------------------
# Figure 5: outcome balance of the experiment database (AureliaDB)
# --------------------------------------------------------------------------
L5 = {
    "en": {
        "title": "Outcome class of the {n} experiments in the database",
        "old": "{n} experiments of release v1.0.0",
        "new": "{n} later rows ({a} labelled automatically, not human-checked)",
        "names": {"NULL": "Null (incl. audits with no verdict)", "FORMAL_PROOF": "Formal proof",
                  "FALSIFIED": "Falsified", "MIXED": "Mixed", "POSITIVE": "Positive",
                  "PROPOSAL_UNRUN": "Proposal, not run", "RECOVERY": "Recovery of a known result"},
        "x": "number of experiments",
    },
    "fr": {
        "title": "Classe d'issue des {n} expériences de la base",
        "old": "{n} expériences de la version v1.0.0",
        "new": "{n} lignes ultérieures ({a} étiquetées automatiquement, non relues)",
        "names": {"NULL": "Nul (dont audits sans verdict net)", "FORMAL_PROOF": "Preuve formelle",
                  "FALSIFIED": "Réfuté", "MIXED": "Mixte", "POSITIVE": "Positif",
                  "PROPOSAL_UNRUN": "Proposition non lancée", "RECOVERY": "Résultat connu retrouvé"},
        "x": "nombre d'expériences",
    },
}


def balance_data():
    import duckdb

    pq = (ROOT / "aureliadb/data/parquet/experiments.parquet").as_posix()
    con = duckdb.connect()
    rows = con.execute(
        "select outcome_class, sum((exp_id not like 'R\\_%' escape '\\')::int), "
        "sum((exp_id like 'R\\_%' escape '\\')::int), "
        "sum((exp_id like 'R\\_%' escape '\\' and headline like '[auto:%')::int) "
        f"from '{pq}' group by 1 order by count(*) desc, 1").fetchall()
    man = json.loads((ROOT / "aureliadb/data/manifest.json").read_text())["oreo_outcome_balance"]
    man = {m["outcome_class"]: m["n_experiments"] for m in man}
    for oc, a, b, _ in rows:
        assert man[oc] == a + b, (oc, man[oc], a, b)  # the parquet agrees with the manifest
    VALUES["fig5"] = {"rows_class_v1_recent_auto": rows, "manifest": man}
    return rows


def fig5(lang):
    t = L5[lang]
    rows = balance_data()
    n_old = sum(r[1] for r in rows)
    n_new = sum(r[2] for r in rows)
    n_auto = sum(r[3] for r in rows)
    fig, ax = plt.subplots(figsize=(W, 2.75))
    fig.subplots_adjust(left=0.345, right=0.97, top=0.76, bottom=0.15)
    y = np.arange(len(rows))
    gap = 1.2  # a surface gap between the two segments, in data units
    for i, (oc, a, b, _) in enumerate(rows):
        ax.barh(i, a, height=0.52, color=BLUE, lw=0, zorder=2)
        if b:
            ax.barh(i, b, left=a + (gap if a else 0), height=0.52, color=ORANGE, lw=0, zorder=2)
        tot = a + b
        ax.text(tot + (gap if a and b else 0) + 3, i, f"{tot}  ({a} + {b})", va="center", fontsize=7.2)
    ax.set_yticks(y)
    ax.set_yticklabels([t["names"][r[0]] for r in rows], fontsize=7.4, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 250)
    ax.set_xlabel(t["x"], fontsize=7.6)
    ax.grid(axis="x", color=GRID, lw=0.5, zorder=0)
    ax.set_axisbelow(True)
    fig.suptitle(t["title"].format(n=n_old + n_new), x=0.012, y=0.975, ha="left", fontsize=7.8, fontweight="bold")
    handles = [plt.Rectangle((0, 0), 1, 1, fc=BLUE, lw=0, label=t["old"].format(n=n_old)),
               plt.Rectangle((0, 0), 1, 1, fc=ORANGE, lw=0, label=t["new"].format(n=n_new, a=n_auto))]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.005, 0.925), ncol=2, frameon=False,
               fontsize=7.2, handlelength=1.2, columnspacing=1.6)
    save(fig, "fig5_outcome_balance", lang)


def main():
    for lang in ("en", "fr"):
        fig1(lang)
        fig2(lang)
        fig3(lang)
        fig4(lang)
        fig5(lang)
    (OUT / "figure_values.json").write_text(json.dumps(
        {"written_by": "a language model (Claude), not human-checked", "values": VALUES}, indent=1) + "\n")
    print("wrote", (OUT / "figure_values.json").relative_to(ROOT))


if __name__ == "__main__":
    main()
