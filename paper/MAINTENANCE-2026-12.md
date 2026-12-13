# LaTeX maintenance pass, December 2026

*Written on 2026-12-13 by a language model (Claude). Not human-checked. Research documents only: no clinical advice, no treatment claim.*

Scope: the root documents under `paper/` and `docs/vulgarisation_organon_orgagemma_gudhi/`. No result, number, verdict or author list was changed. Deposited texts were not rewritten: statements that are stale against `main` received a dated footnote ("Update 2026-12" / "Mise à jour 2026-12").

The `tda_*.tex` files are the concatenation of a preamble and a `body_*.tex` file. Every edit below was made in the body (or preamble) file and the `tda_*.tex` file was regenerated; line numbers refer to the body file before the edit. The `body_*.tex` files are fragments and are not root documents.

## 1. Compile table

Build: `latexmk -pdf` (pdfLaTeX) for `paper/`, `latexmk -xelatex` for the outreach documents (they load `fontspec`), TeX Live 2025, in a scratch folder. Warnings column: undefined references / undefined citations / multiply defined labels / overfull boxes, read from the final log.

| Document | Before | Warnings before | After | Warnings after |
|---|---|---|---|---|
| `docs/vulgarisation_organon_orgagemma_gudhi/architecture_cellgemma_orgagemma_inria.tex` | compiles | 0 / 0 / 0 / 2 | compiles | 0 / 0 / 0 / 2 |
| `docs/vulgarisation_organon_orgagemma_gudhi/dedicace_a_ma_fille.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `docs/vulgarisation_organon_orgagemma_gudhi/organon_biosymbolicum_vulgarisation.tex` | compiles | 0 / 0 / 0 / 10 | compiles | 0 / 0 / 0 / 10 |
| `docs/vulgarisation_organon_orgagemma_gudhi/poster_cellgemma_orgagemma_gudhi_a0.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `docs/vulgarisation_organon_orgagemma_gudhi/poster_organon_orgagemma_a0.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/addendum/en/tda_addendum_en.tex` | FAILS: tda_addendum_en.tex:232: Package pdftex.def Error: File `fig_auc_en.pdf' not  | - | compiles | 0 / 0 / 0 / 0 |
| `paper/addendum/fr/tda_addendum_fr.tex` | FAILS: tda_addendum_fr.tex:242: Package pdftex.def Error: File `fig_auc_fr.pdf' not  | - | compiles | 0 / 0 / 0 / 1 |
| `paper/book/epigenetic_switch_student_book.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/book/memoire_epigenetique_livre_etudiant.tex` | compiles | 0 / 0 / 0 / 1 | compiles | 0 / 0 / 0 / 1 |
| `paper/book2/cancer_risk_data_models.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/book2/risque_cancer_donnees_modeles.tex` | compiles | 0 / 0 / 0 / 1 | compiles | 0 / 0 / 0 / 1 |
| `paper/direction-d1/en/tda_d1_en.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/direction-d1/fr/tda_d1_fr.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/en/tda_oncogenomics_v3_en.tex` | FAILS: tda_oncogenomics_v3_en.tex:317: Package pdftex.def Error: File `fig_stability | - | compiles | 0 / 0 / 0 / 5 |
| `paper/epigenetics/en/tda_epi_en.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/epigenetics/fr/tda_epi_fr.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/followup/en/tda_followup_en.tex` | FAILS: tda_followup_en.tex:203: Package pdftex.def Error: File `fig_generality_en.pd | - | compiles | 0 / 0 / 0 / 1 |
| `paper/followup/fr/tda_followup_fr.tex` | FAILS: tda_followup_fr.tex:215: Package pdftex.def Error: File `fig_generality_fr.pd | - | compiles | 0 / 0 / 0 / 4 |
| `paper/foundation/en/foundation_en.tex` | compiles | 0 / 0 / 2 / 8 | compiles | 0 / 0 / 0 / 8 |
| `paper/foundation/fr/foundation_fr.tex` | compiles | 0 / 0 / 0 / 3 | compiles | 0 / 0 / 0 / 3 |
| `paper/fr/tda_hma_positioning_v3.tex` | FAILS: tda_hma_positioning_v3.tex:328: Package pdftex.def Error: File `fig_stability | - | compiles | 0 / 0 / 0 / 4 |
| `paper/ml-personalisation/en/tda_ml_en.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/ml-personalisation/fr/tda_ml_fr.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/review/en/tda_review_en.tex` | compiles | 0 / 0 / 0 / 2 | compiles | 0 / 0 / 0 / 2 |
| `paper/review/fr/tda_review_fr.tex` | compiles | 0 / 0 / 0 / 1 | compiles | 0 / 0 / 0 / 1 |
| `paper/small-samples/en/tda_small_en.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |
| `paper/small-samples/fr/tda_small_fr.tex` | compiles | 0 / 0 / 0 / 0 | compiles | 0 / 0 / 0 / 0 |

Before: 21 of 27 root documents compile. After: 27 of 27.

## 2. Changes by kind

| Kind | Count |
|---|---|
| abbreviation | 12 |
| compile-error | 6 |
| compile-warning | 6 |
| cross-reference | 6 |
| dated-update | 6 |
| fr-en-mismatch | 1 |
| layout | 4 |
| total | 41 |

## 3. Every change

| # | File | Line | Old | New | Kind | Reason |
|---|---|---|---|---|---|---|
| 1 | `paper/en/preamble_en.tex` | 12 | `(no \graphicspath)` | `\graphicspath{{./}{../../figures/}}` | compile-error | figures are in figures/ at the repository root; the document stopped at the first \includegraphics (file not found) |
| 2 | `paper/fr/preamble_v2.tex` | 12 | `(no \graphicspath)` | `\graphicspath{{./}{../../figures/}}` | compile-error | figures are in figures/ at the repository root; the document stopped at the first \includegraphics (file not found) |
| 3 | `paper/addendum/en/tda_addendum_en.tex` | 12 | `(no \graphicspath)` | `\graphicspath{{./}{../../../figures/}}` | compile-error | figures are in figures/ at the repository root; the document stopped at the first \includegraphics (file not found) |
| 4 | `paper/addendum/fr/tda_addendum_fr.tex` | 12 | `(no \graphicspath)` | `\graphicspath{{./}{../../../figures/}}` | compile-error | figures are in figures/ at the repository root; the document stopped at the first \includegraphics (file not found) |
| 5 | `paper/followup/en/tda_followup_en.tex` | 12 | `(no \graphicspath)` | `\graphicspath{{./}{../../../figures/}}` | compile-error | figures are in figures/ at the repository root; the document stopped at the first \includegraphics (file not found) |
| 6 | `paper/followup/fr/tda_followup_fr.tex` | 12 | `(no \graphicspath)` | `\graphicspath{{./}{../../../figures/}}` | compile-error | figures are in figures/ at the repository root; the document stopped at the first \includegraphics (file not found) |
| 7 | `paper/en/body_en.tex` | 231 | `\emph{The Lean proofs were not compiled by the kernel at the time of writing.} ` | `\emph{The Lean proofs were not compiled by the kernel at the time of writing.}% \footnote{\textbf{Update 2026-12.} Dated note added to the repository copy on 13~December 2026 by a language model (Claude); not human-checked. The...` | dated-update | stale against main: TopoStability v1 compiles on Lean v4.34.1 after PR #448 (re-checked in this session, exit 0) |
| 8 | `paper/fr/body_v3.tex` | 243 | `rédaction.} Chaque énoncé a été soumis` | `rédaction.}% \footnote{\textbf{Mise à jour 2026-12.} Note datée, ajoutée à la copie du dépôt le 13~décembre 2026 par un modèle de langage (Claude) ; non relue par un humain. Le texte déposé est inchangé. Sur la branche principa...` | dated-update | same note as the English version |
| 9 | `paper/en/body_en.tex` | 696 | `\begin{tabular}{@{}llp{9.2cm}@{}}` | `\begin{tabular}{@{}lp{4.6cm}p{9.2cm}@{}}` | layout | version-log table ran off the page (overfull by more than 300pt, third column cut in the PDF); second column now wraps; text unchanged |
| 10 | `paper/fr/body_v3.tex` | 721 | `\begin{tabular}{@{}llp{9.2cm}@{}}` | `\begin{tabular}{@{}lp{4.6cm}p{9.2cm}@{}}` | layout | version-log table ran off the page (overfull by more than 300pt, third column cut in the PDF); second column now wraps; text unchanged |
| 11 | `paper/addendum/en/body_addendum_en.tex` | 180 | `\begin{tabular}{@{}llp{6.4cm}@{}}` | `\begin{tabular}{@{}lp{6.4cm}p{6.4cm}@{}}` | layout | pattern table ran off the page (overfull by 80-120pt, third column cut in the PDF); second column now wraps; text unchanged |
| 12 | `paper/addendum/fr/body_addendum_fr.tex` | 190 | `\begin{tabular}{@{}llp{6.4cm}@{}}` | `\begin{tabular}{@{}lp{6.4cm}p{6.4cm}@{}}` | layout | pattern table ran off the page (overfull by 80-120pt, third column cut in the PDF); second column now wraps; text unchanged |
| 13 | `paper/followup/en/body_followup_en.tex` | 147 | `\section{D2 --- the single-cell regime}  \subsection{A first invalid protocol, and why} ` | `\section{D2 --- the single-cell regime}\label{sec:d2}  \subsection{A first invalid protocol, and why}\label{sec:d2-invalid} ` | cross-reference | labels added so that the two hard-coded section numbers below can be computed |
| 14 | `paper/followup/en/body_followup_en.tex` | 385 | `Section~4 supplies` | `Section~\ref{sec:d2} supplies` | cross-reference | hard-coded "Section 4" pointed to the Mapper section; the loop-against-gradient regime is in the D2 section, numbered 3 |
| 15 | `paper/followup/en/body_followup_en.tex` | 413 | `described in \S4.1.` | `described in \S\ref{sec:d2-invalid}.` | cross-reference | hard-coded "4.1" is "Why a different experimental design" (Mapper); the invalid D2 protocol is subsection 3.1 |
| 16 | `paper/followup/fr/body_followup_fr.tex` | 159 | `\section{D2 --- le régime cellule unique}  \subsection{Un premier protocole invalide, et pourquoi} ` | `\section{D2 --- le régime cellule unique}\label{sec:d2}  \subsection{Un premier protocole invalide, et pourquoi}\label{sec:d2-invalid} ` | cross-reference | same as the English version |
| 17 | `paper/followup/fr/body_followup_fr.tex` | 405 | `La §4 fournit` | `La §\ref{sec:d2} fournit` | cross-reference | same as the English version (4 -> 3) |
| 18 | `paper/followup/fr/body_followup_fr.tex` | 435 | `décrit en \S4.1.` | `décrit en \S\ref{sec:d2-invalid}.` | cross-reference | same as the English version (4.1 -> 3.1) |
| 19 | `paper/foundation/en/foundation_en.tex` | 188 | `\toprule Test & Question & Result\\ \midrule \endhead` | `\toprule Test & Question & Result\\ \midrule \endfirsthead \toprule Test & Question & Result\\ \midrule \endhead` | compile-warning | the caption and its label sat in the repeated head of a longtable: label defined once per page ("multiply defined" in the English build); caption now only in the first head |
| 20 | `paper/foundation/en/foundation_en.tex` | 351 | `\toprule Observation & Numbers & Caveat\\ \midrule \endhead` | `\toprule Observation & Numbers & Caveat\\ \midrule \endfirsthead \toprule Observation & Numbers & Caveat\\ \midrule \endhead` | compile-warning | the caption and its label sat in the repeated head of a longtable: label defined once per page ("multiply defined" in the English build); caption now only in the first head |
| 21 | `paper/foundation/en/foundation_en.tex` | 482 | `\toprule Level & Instrument today & Status\\ \midrule \endhead` | `\toprule Level & Instrument today & Status\\ \midrule \endfirsthead \toprule Level & Instrument today & Status\\ \midrule \endhead` | compile-warning | the caption and its label sat in the repeated head of a longtable: label defined once per page ("multiply defined" in the English build); caption now only in the first head |
| 22 | `paper/foundation/fr/foundation_fr.tex` | 198 | `\toprule Test & Question & Résultat\\ \midrule \endhead` | `\toprule Test & Question & Résultat\\ \midrule \endfirsthead \toprule Test & Question & Résultat\\ \midrule \endhead` | compile-warning | the caption and its label sat in the repeated head of a longtable: label defined once per page ("multiply defined" in the English build); caption now only in the first head |
| 23 | `paper/foundation/fr/foundation_fr.tex` | 372 | `\toprule Observation & Nombres & Réserve\\ \midrule \endhead` | `\toprule Observation & Nombres & Réserve\\ \midrule \endfirsthead \toprule Observation & Nombres & Réserve\\ \midrule \endhead` | compile-warning | the caption and its label sat in the repeated head of a longtable: label defined once per page ("multiply defined" in the English build); caption now only in the first head |
| 24 | `paper/foundation/fr/foundation_fr.tex` | 512 | `\toprule Niveau & Instrument aujourd'hui & Statut\\ \midrule \endhead` | `\toprule Niveau & Instrument aujourd'hui & Statut\\ \midrule \endfirsthead \toprule Niveau & Instrument aujourd'hui & Statut\\ \midrule \endhead` | compile-warning | the caption and its label sat in the repeated head of a longtable: label defined once per page ("multiply defined" in the English build); caption now only in the first head |
| 25 | `paper/foundation/en/foundation_en.tex` | 139 | `the original file failed to compile (X-002)\\` | `the original file failed to compile (X-002)\footnote{\textbf{Update 2026-12} (note of 13~December 2026 by a language model, Claude; not human-checked; the text of 3~December is unchanged): on the main branch the original file \...` | dated-update | stale against main after PR #448 |
| 26 | `paper/foundation/fr/foundation_fr.tex` | 147 | `le fichier d'origine ne compilait pas (X-002)\\` | `le fichier d'origine ne compilait pas (X-002)\footnote{\textbf{Mise à jour 2026-12} (note du 13~décembre 2026 par un modèle de langage, Claude ; non relue par un humain ; le texte du 3~décembre est inchangé) : sur la branche pr...` | dated-update | same note as the English version |
| 27 | `paper/foundation/en/foundation_en.tex` | 508 | `level. Nothing has been run. The preparation` | `level. Nothing has been run.\footnote{\textbf{Update 2026-12} (note of 13~December 2026 by a language model, Claude; not human-checked; the text of 3~December is unchanged): since this draft, runs of this model on a 16~GB GPU h...` | dated-update | stale against main: GPU runs of the model exist in results/ since 2026-12-07 |
| 28 | `paper/foundation/fr/foundation_fr.tex` | 541 | `moléculaire. Rien n'a été lancé. La préparation` | `moléculaire. Rien n'a été lancé.\footnote{\textbf{Mise à jour 2026-12} (note du 13~décembre 2026 par un modèle de langage, Claude ; non relue par un humain ; le texte du 3~décembre est inchangé) : depuis cette version de travai...` | dated-update | same note as the English version |
| 29 | `paper/foundation/fr/foundation_fr.tex` | 500 | `la réponse à l'immunothérapie, et la formulation` | `la réponse à l'immunothérapie par inhibiteurs de points de contrôle, et la formulation` | fr-en-mismatch | EN says "response to checkpoint therapy"; FR said only "immunothérapie" (broader) |
| 30 | `paper/en/body_en.tex` | 89 | `Topological data analysis is expanding rapidly` | `Topological data analysis (TDA) is expanding rapidly` | abbreviation | abbreviation defined at first use; meaning untouched |
| 31 | `paper/fr/body_v3.tex` | 98 | `L'analyse topologique des données est en expansion rapide` | `L'analyse topologique des données (ATD) est en expansion rapide` | abbreviation | abbreviation defined at first use; meaning untouched |
| 32 | `paper/followup/en/body_followup_en.tex` | 35 | `reaches an ARI of 0.295` | `reaches an adjusted Rand index (ARI) of 0.295` | abbreviation | abbreviation defined at first use; meaning untouched |
| 33 | `paper/followup/fr/body_followup_fr.tex` | 44 | `atteint un ARI de 0,295` | `atteint un indice de Rand ajusté (ARI) de 0,295` | abbreviation | abbreviation defined at first use; meaning untouched |
| 34 | `paper/followup/en/body_followup_en.tex` | 45 | `and Gaussian MMD. It is not a fragility of TDA but` | `and Gaussian maximum mean discrepancy (MMD). It is not a fragility of topological data analysis (TDA) but` | abbreviation | abbreviation defined at first use; meaning untouched |
| 35 | `paper/followup/fr/body_followup_fr.tex` | 54 | `d'énergie et le MMD gaussien. Ce n'est pas une fragilité de l'ATD mais` | `d'énergie et l'écart moyen maximal (MMD) gaussien. Ce n'est pas une fragilité de l'analyse topologique des données (ATD) mais` | abbreviation | abbreviation defined at first use; meaning untouched |
| 36 | `paper/direction-d1/en/body_d1_en.tex` | 35 | `$>$ overall population (0.52). ` | `$>$ overall population (0.52).\footnote{CPS: combined positive score; TPS, used below: tumour proportion score. Both are PD-L1 immunohistochemistry scores. (Definition added 2026-12.)} ` | abbreviation | abbreviation defined at first use; meaning untouched |
| 37 | `paper/direction-d1/fr/body_d1_fr.tex` | 53 | `$>$ population globale (0,52). ` | `$>$ population globale (0,52).\footnote{CPS : \emph{combined positive score} ; TPS, utilisé plus bas : \emph{tumour proportion score}. Ce sont deux scores d'immunohistochimie de PD-L1. (Définition ajoutée en 2026-12.)} ` | abbreviation | abbreviation defined at first use; meaning untouched |
| 38 | `paper/direction-d1/en/body_d1_en.tex` | 160 | `Biliary tract & ORR & $R^2 = 0.01$ & \cite{castet2025} \\ \bottomrule \end{tabular} ` | `Biliary tract & ORR & $R^2 = 0.01$ & \cite{castet2025} \\ \bottomrule \end{tabular}  \smallskip {\footnotesize Abbreviations (line added 2026-12): MRD, minimal residual disease; ORR, objective response rate; PFS, progression-fr...` | abbreviation | abbreviations of the prior-art table were not defined; meaning untouched |
| 39 | `paper/direction-d1/fr/body_d1_fr.tex` | 184 | `Voies biliaires & RRO & $R^2 = 0{,}01$ & \cite{castet2025} \\ \bottomrule \end{tabular} ` | `Voies biliaires & RRO & $R^2 = 0{,}01$ & \cite{castet2025} \\ \bottomrule \end{tabular}  \smallskip {\footnotesize Abréviations (ligne ajoutée en 2026-12) : MRD, maladie résiduelle minimale ; RRO, taux de réponse objective ; SS...` | abbreviation | same as the English version |
| 40 | `paper/foundation/en/foundation_en.tex` | 184 | `Table~\ref{tab:e} lists the tests that carry the answer. ` | `Table~\ref{tab:e} lists the tests that carry the answer. In the table, HR is a hazard ratio (interval in brackets), LR a likelihood-ratio statistic and O/E the ratio of observed to expected events. ` | abbreviation | HR, LR and O/E were used in the table without definition; meaning untouched |
| 41 | `paper/foundation/fr/foundation_fr.tex` | 193 | `Le tableau~\ref{tab:e} liste les tests qui portent cette réponse. ` | `Le tableau~\ref{tab:e} liste les tests qui portent cette réponse. Dans le tableau, HR désigne un rapport de risques instantanés (intervalle entre crochets), LR une statistique du rapport de vraisemblance et O/E le rapport des é...` | abbreviation | same as the English version |

Notes on the table. Changes 1 to 6 are one added preamble line each; for `paper/en` and `paper/fr` the line is in the preamble file and in the regenerated `tda_*.tex`. Changes of kind `cross-reference` in the follow-up note change two printed section numbers (4 to 3, and 4.1 to 3.1): these are pointers inside the document, not results. The English version 3 article goes from 11 to 12 pages (one footnote, one table that now wraps); all other page counts are unchanged.

The ten tracked PDFs whose source changed were rebuilt and replaced: `paper/en`, `paper/fr`, `paper/addendum/{en,fr}`, `paper/followup/{en,fr}`, `paper/direction-d1/{en,fr}`, `paper/foundation/{en,fr}`. The copies deposited on Zenodo are not affected by this pass.

## 4. Checks made, with their limits

- **French and English versions.** For the nine article pairs, three scripts compared the two languages: every number (decimal comma and thousands separators normalised), paragraph by paragraph; the citations, tier marks and file names of each paragraph; the counts of sections, tables, figures, footnotes, labels and bibliography entries. Paragraph counts are equal in all nine pairs and no number differs. One wording mismatch was found by reading and is fixed (change 29 in the table). The comparison is mechanical: a sentence translated with a different meaning and the same numbers would not be detected. The texts were not re-read in full, line by line.
- **Spelling.** English: `aspell`. French: a hunspell dictionary read by a script. Doubled words in both. No spelling error was found; the words flagged were proper names, technical terms and code.
- **Stale statements.** Searched with patterns ("not compiled", "not run", "not yet", and their French forms). Two were stale against `main` and received dated notes: the Lean compilation status (version 3 article and foundation paper) and "Nothing has been run" on the GPU (foundation paper). The compilation of `lean/TopoStability.lean` was re-run in this session in one environment (Lean v4.34.1, Mathlib v4.34.1): exit code 0, no error, no `sorry` warning. The pre-registered two-environment gate was not re-run. Test E51 is still not run on `main`, so that statement stays.
- **Ledger and layers.** `sim/check_ledger.py`: ACCEPTED. `layers/core/validate.py`: ACCEPTED.

## 5. Not fixed

1. **Follow-up note, both languages: a count that does not agree with its own table.** The design paragraph says "six statistics, five of them using no topology"; the table lists two topological and four topology-free statistics, and the result says "three topology-free statistics out of four". The two languages agree with each other. Not changed, because it is a number in a deposited text: the owner decides.
2. **The four books.** Their sources carry three placeholders filled at build time (`AUTHORBLOCK`, `STATUSLINE`, `COMMITHASH`), whose values are not in the repository. The sources compile as they are, but the tracked PDFs cannot be reproduced from them here, so the books were left untouched. The French edition of the first book is not a translation of the English one (108 sections against 29) and the two were not aligned; in the second book the French edition repeats one table.
3. **Message "Infinite glue shrinkage found in box being split".** Printed by `longtable` (v4.24) where a table breaks across pages: three times in `foundation_en` and once in the English first book before this pass, and now once in `foundation_fr` (the footnote added in a table moved a page break). The PDF is produced and the pages look correct. Cause not resolved.
4. **Remaining overfull boxes above 20 pt.** Follow-up note: file names in typewriter type that do not break (36 pt English, 24 and 48 pt French). Outreach documents: 23 and 77 pt (`architecture_cellgemma_orgagemma_inria`), 45 and 68 pt (`organon_biosymbolicum_vulgarisation`). The "466 pt" warnings of the foundation paper come from `longtable` captions and are not visible in the PDF.
5. **Outreach documents.** They compile (XeLaTeX) and were not changed. Their tracked PDFs have other file names than the sources and were not rebuilt. Two font warnings (small capitals not available in the DejaVu fonts) and 59 `hyperref` bookmark warnings remain.
6. **Bibliography entries never cited** (they still print): `chazal2015` (version 3), `hernandez2025` (addendum), `adams2017`, `bubenik2015`, `chazal2015` (follow-up), `mahumud2025` (D1), in both languages. Left as they are.
7. **Abbreviations.** Only those listed in the table were defined. Gene names, trial names and status words of the registry were left as they are.
