"""
make_verification_sheet.py — produit la fiche de verification humaine.

Objet. L'item ouvert numero un du depot est qu'aucun humain n'a controle une
seule valeur extraite. Ce script fabrique l'instrument qui rend ce controle
rapide.

CHOIX METHODOLOGIQUE A NE PAS DEFAIRE. La fiche ne contient AUCUNE citation du
resume, AUCUNE phrase recopiee, AUCUNE lecture machine de la source. Elle
donne le PMID, le DOI, et ce que NOUS pretendons avoir trouve. Le verificateur
ouvre la source lui-meme et confronte.

Faire recopier les phrases sources par un agent ajouterait une couche machine
entre la source et le verificateur -- precisement ce que le controle doit
eliminer.

ORDRE DE PRIORITE. Les lignes sont triees pour que les plus suspectes viennent
en premier :
  1. intervalles sous le plancher d'echantillonnage (4 lignes) -- comptees
     DETERMINEES, donc leur infirmation AMELIORERAIT notre resultat
  2. type de statistique conteste entre les deux passes (4 lignes)
  3. le reste, par largeur d'intervalle croissante
"""
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "data", "determinacy_rows_pooled.psv")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "data", "VERIFICATION-SHEET.md")

# signalees par sim/ci_width_floor.py : largeur tres inferieure au plancher
SUSPECT_WIDTH = {"35155246", "39213466", "39992221", "30430561"}
# type conteste entre les deux passes d'extraction
DISPUTED_TYPE = {"35155246", "29055841", "30430561", "36907767"}

rows = []
with open(DATA, encoding="utf-8") as f:
    hdr = f.readline().rstrip("\n").split("|")
    for ln in f:
        if ln.strip():
            rows.append(dict(zip(hdr, ln.rstrip("\n").split("|"))))


def width(r):
    lo, hi = float(r["ci_low"]), float(r["ci_high"])
    if r["statistic_type"].strip() == "r":
        lo, hi = lo ** 2, hi ** 2
    return hi - lo


def rank(r):
    p = r["pmid"]
    return (0 if p in SUSPECT_WIDTH else 1 if p in DISPUTED_TYPE else 2, width(r))


rows.sort(key=rank)

lines = [
    "# Verification sheet — human check of extracted values",
    "",
    "**This is open item number one.** No human has checked a single value in",
    "this study. Forty rows. Each one takes about a minute.",
    "",
    "## How to use it",
    "",
    "1. Open the article by its PMID (`pubmed.ncbi.nlm.nih.gov/<PMID>/`) or DOI.",
    "2. Read the abstract. Find the trial-level association.",
    "3. Compare against the four claimed columns.",
    "4. Write what you actually find in the two right-hand columns.",
    "",
    "**Do not take our word for the statistic type.** PubMed strips",
    "superscripts, so a coefficient of determination often appears as a bare",
    "`R`. Decide from the methods wording, not from the symbol.",
    "",
    "**Check the level of association.** This is the live risk and the reason",
    "the sheet exists. The claimed association must be between *treatment",
    "effects across trials* — e.g. a correlation of log hazard ratios — not",
    "between raw outcomes, outcome rates, or arms. If it is arm-level or",
    "rate-level, the row should not be in the study at all. Mark `LEVEL`.",
    "",
    "## What a disagreement means",
    "",
    "Rows 1–4 carry intervals 15–50× narrower than sampling allows. They",
    "currently count as **determinate**. If they are wrong, our headline figure",
    "*improves* from 28 % to about 20 % determinate. **We are not hoping you",
    "confirm them.**",
    "",
    "Record every disagreement, including ones that favour us. Send the filled",
    "sheet back as-is; do not pre-filter.",
    "",
    "---",
    "",
    "| # | Study | PMID | DOI | claimed type | claimed estimate | claimed 95 % CI | **found** | **flag** |",
    "|---|---|---|---|---|---|---|---|---|",
]

for i, r in enumerate(rows, 1):
    p = r["pmid"]
    mark = ""
    if p in SUSPECT_WIDTH:
        mark = " ⚠️"
    elif p in DISPUTED_TYPE:
        mark = " ❓"
    lines.append(
        f"| {i}{mark} | {r['label']} | [{p}](https://pubmed.ncbi.nlm.nih.gov/{p}/) "
        f"| [doi](https://doi.org/{r['doi']}) | {r['statistic_type']} "
        f"| {r['estimate']} | {r['ci_low']}–{r['ci_high']} |  |  |"
    )

lines += [
    "",
    "⚠️ interval far below the sampling floor — check first, and hardest",
    "❓ statistic type disputed between our two extraction passes",
    "",
    "## Flags to use",
    "",
    "| flag | meaning |",
    "|---|---|",
    "| `OK` | matches |",
    "| `VALUE` | estimate or interval differs — write what you find |",
    "| `TYPE` | we called it R² and it is r, or the reverse |",
    "| `LEVEL` | not a trial-level treatment-effect association |",
    "| `NOCI` | no confidence interval is actually printed |",
    "| `OTHER` | anything else — describe it |",
    "",
    "## When the sheet comes back",
    "",
    "Re-run `python3 -I sim/determinacy_study.py` on the corrected file and",
    "publish whatever it prints, including if the finding weakens or fails.",
    "The pre-registered decision rule in `protocol/PREREG-determinacy.md`",
    "applies unchanged.",
    "",
    f"Generated from `data/determinacy_rows_pooled.psv` — {len(rows)} rows.",
]

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print(f"ecrit : {OUT}")
print(f"  lignes          : {len(rows)}")
n_susp = sum(1 for r in rows if r["pmid"] in SUSPECT_WIDTH)
n_disp = sum(1 for r in rows
             if r["pmid"] in DISPUTED_TYPE and r["pmid"] not in SUSPECT_WIDTH)
print(f"  prioritaires    : {n_susp} (intervalle invraisemblable)")
print(f"  type conteste   : {n_disp}")
