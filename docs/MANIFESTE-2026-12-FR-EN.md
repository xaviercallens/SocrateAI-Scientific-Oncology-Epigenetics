# Manifeste de décembre 2026 / Manifesto of December 2026

*Projet de texte, rédigé le 2026-12-12 et révisé le 2026-12-13 par un modèle de langage (Claude), à la demande du responsable du laboratoire (Socrate AI Lab, association loi 1901 indépendante). Non relu par un humain. Il énonce une intention et une discipline. Il ne rapporte aucun résultat nouveau et ne contient aucune affirmation clinique : c'est de la recherche, pas un conseil de santé. Il complète `MANIFESTO.md` (2026-11-17) sans le remplacer. Il s'accorde avec `docs/JOURNAL-SOCRATE-2026-12.md` (boucle en six étapes, sept couches C0 à C6). Chaque fait cité renvoie à un fichier, dans la partie « Sources ».*

*Draft text, written on 2026-12-12 and revised on 2026-12-13 by a language model (Claude), at the request of the head of the laboratory (Socrate AI Lab, an independent French non-profit association under the law of 1901). Not human-checked. It states an intention and a discipline. It reports no new result and makes no clinical claim: this is research, not health advice. It complements `MANIFESTO.md` (2026-11-17) and does not replace it. It agrees with `docs/JOURNAL-SOCRATE-2026-12.md` (six-step loop, seven layers C0 to C6). Each fact quoted points to a file, in the "Sources" part.*

*Note 2026-12-17 : ces onze principes (en particulier 5, 6, 7, 10 et 11) sont désormais opérationnalisés dans l'architecture globale **Neuro-Bio-Informatique (NBI)** réunissant `CellGemma`, `OrgaCell`, `OrgaGemma`, `OncoGraph`, `JEPA-BioLM` et `JEPA-LeanLM` : [`docs/NBI-ARCHITECTURE-2026-12.md`](NBI-ARCHITECTURE-2026-12.md) · [`docs/NBI-ARCHITECTURE-2026-12-EN.md`](NBI-ARCHITECTURE-2026-12-EN.md).*

---

## Français

### Les mots, définis une fois

- **Règle** : la question, le seuil chiffré et la manière de conclure, écrits et déposés avant le calcul.
- **Empreinte** : la signature numérique (sha256) d'un fichier. Une lettre changée, l'empreinte change.
- **Hasard apparié** : la même mesure, refaite avec un objet tiré au sort qui ressemble au vrai (même taille, même niveau d'expression, même fréquence).
- **Mauvais objet** : la prédiction faite pour un autre gène, donnée à la place de la bonne.
- **Base sans modèle** : une méthode simple, sans modèle neuronal (une moyenne observée, le texte seul).
- **Banc figé** : l'ensemble des tests dont les données, le découpage et la règle ne changent plus.
- **Garde** : n'utiliser un modèle que si une moitié de validation montre qu'il aide ; sinon son poids est nul.

### Les onze principes

**1. Nous ne promettons rien sur le cancer.** Nous ajoutons des connaissances qui restent vraies : un énoncé, sa preuve ou son calcul, et jusqu'où il a été vérifié.

**2. La règle avant le résultat.** La règle est écrite. Le code est figé par son empreinte. Le calcul est lancé une fois et analysé une fois. Une règle écrite n'est jamais assouplie après avoir vu le résultat.

**3. L'échec est publié comme la réussite.** Un résultat nul, mesuré proprement, ferme une piste ou fixe un point de départ. Nos tests sur des cellules primaires et sur des cellules souches ont échoué. Notre test de géométrie sur le cancer du sein a échoué. Ils sont dans le dépôt, avec leurs nombres [S1, S2, S3].

**4. Un gain faible compte, s'il bat le hasard.** Nous le comparons toujours à trois rivaux : le hasard apparié, le mauvais objet, la base sans modèle. Une connaissance faible vaut mieux qu'aucune, à condition de n'être utilisée que sous garde [S4, S2].

**5. Chaque test est une case d'un banc figé.** Les modèles changeront ; nos tests ne changeront pas. Rejoués à l'identique sur chaque nouveau modèle, ils transforment « le prochain sera meilleur » en mesure.

**6. Neuro-symbolique.** Le modèle neuronal propose : une prédiction, une représentation, une hypothèse. Le symbolique vérifie. Lean vérifie les énoncés mathématiques et l'arithmétique des verdicts. Le graphe de connaissance dit ce qui a été testé, sur quoi et par qui. Aucun des deux ne remplace une expérience [S5].

**7. La géométrie sous contrôle.** Topologie, graphes et espace latent sont des instruments puissants, donc faciles à surinterpréter. Leur hasard de référence est celui de la statistique même que l'on teste. Et le texte seul est un rival obligatoire de l'espace latent [S3, S6, S7].

**8. Garder plus que le verdict.** Invites, graines, sorties brutes, représentations internes : le coût d'un calcul est payé une fois ; ce qu'on en garde décide de l'avenir.

**9. De meilleures données, obtenues correctement.** Nous proposons des protocoles de collecte. Leur mise en œuvre appartient aux médecins, aux comités d'éthique et aux patients qui consentent. Nous ne décrivons aucun soin.

**10. Ouvert et indépendant.** La méthode, les résultats et la biologie formelle sont publics. Les données brutes de tiers et les données personnelles ne sont jamais publiées. Le laboratoire est indépendant. Il dit qui a écrit quoi, y compris quand c'est une machine, et ce qu'aucun humain n'a encore relu.

**11. La rigueur prend de la valeur avec la puissance.** Plus les modèles seront capables, plus il sera facile de se tromper de façon convaincante.

### Où vit chaque principe (sept couches du journal)

| Couche | Principes qui s'y appliquent d'abord |
|---|---|
| C0 Données | 8, 9, 10 |
| C1 Banc figé | 2, 5 |
| C2 Connaissance neuronale | 4, 6 |
| C3 Structure (graphe, topologie, géométrie, espace latent) | 6, 7 |
| C4 Dynamique (équations, solveur) | 6 |
| C5 Formel (Lean) | 6 |
| C6 Verdict | 1, 2, 3, 11 |

### Sources (une ligne par fait cité)

- **S1** Cellules T CD4+ primaires : mélange −0,0069 [−0,0110 ; −0,0027], ÉCHEC. `results/cellgemma_cd4_blend_20261211_facts.md`
- **S2** Cellules souches iPSC : un contexte −0,0093, ÉCHEC (`results/cellgemma_ipsc_blend_20261212_facts.md`) ; trois contextes −0,0358 [−0,0488 ; −0,0219], ÉCHEC, et la garde choisit un poids nul (`results/cellgemma_ipsc_ctx3_20261212_facts.md`).
- **S3** Géométrie des co-mutations : réussite dans deux cohortes colorectales (`results/d234_colorectal_replication_20261212_facts.md`), contre panels au hasard p 0,015 et p 0,060 (`results/d234_p1_panel_null_20261212_facts.md`), ÉCHEC sur le sein, différence 0,000 (`results/d234_p1_third_cancer_20261213_facts.md`).
- **S4** Gain faible qui bat le hasard : K562 +0,0067 [+0,0039 ; +0,0095], le hasard apparié en reproduit 25 % (`results/cellgemma_blend_prior_20261210_facts.md`) ; Jurkat +0,0086 [+0,0056 ; +0,0118] (`results/cellgemma_blend_secondary_jurkat_first_run_20261210_facts.md`).
- **S5** Lean : 289 déclarations `theorem` dans 19 fichiers sous `lean/` (compte fait le 2026-12-13 par `git grep`), dont 79 comparaisons de verdicts dans `lean/VerdictArithmetic.lean`. Lean vérifie la comparaison, pas que les nombres sont justes (en-tête de ce fichier).
- **S6** Espace latent : rho +0,046 au dernier niveau (réussite enregistrée), texte seul 0,094. `results/cellgemma_latent_probe_20261213_facts.md`
- **S7** Part du gain reproduite par des panels au hasard, sur douze paquets : environ 60 % en moyenne, de 5 % à plus de 100 % selon le paquet. `results/random_panel_share_synthesis_20261210_facts.md`

---

## English

### The words, defined once

- **Rule**: the question, the numerical threshold and the way to conclude, written and committed before the computation.
- **Hash**: the digital signature (sha256) of a file. Change one letter and the hash changes.
- **Matched chance**: the same measurement, redone with a randomly drawn object that resembles the real one (same size, same expression level, same frequency).
- **Wrong object**: the prediction made for another gene, given in place of the right one.
- **Baseline without the model**: a simple method with no neural model (an observed mean, the text alone).
- **Frozen bench**: the set of tests whose data, split and rule no longer change.
- **Guard**: use a model only if a validation half shows that it helps; otherwise its weight is zero.

### The eleven principles

**1. We promise nothing about cancer.** We add knowledge that stays true: a statement, its proof or computation, and how far it has been checked.

**2. The rule before the result.** The rule is written. The code is frozen by its hash. The computation is run once and analysed once. A written rule is never loosened after the result is seen.

**3. Failure is published like success.** A null result, cleanly measured, closes a path or fixes a starting point. Our tests on primary cells and on stem cells failed. Our geometry test on breast cancer failed. They are in the repository, with their numbers [S1, S2, S3].

**4. A small gain counts, if it beats chance.** We always compare it with three rivals: matched chance, the wrong object, the baseline without the model. Weak knowledge is better than none, provided it is used only under guard [S4, S2].

**5. Every test is a slot of a frozen bench.** Models will change; our tests will not. Replayed unchanged on each new model, they turn "the next one will be better" into a measurement.

**6. Neuro-symbolic.** The neural model proposes: a prediction, a representation, a hypothesis. The symbolic side checks. Lean checks mathematical statements and the arithmetic of verdicts. The knowledge graph says what was tested, on what and by whom. Neither replaces an experiment [S5].

**7. Geometry under control.** Topology, graphs and latent space are powerful instruments, hence easy to over-read. Their reference null is that of the very statistic under test. And the text alone is a mandatory rival of the latent space [S3, S6, S7].

**8. Keep more than the verdict.** Prompts, seeds, raw outputs, internal representations: the cost of a run is paid once; what is kept decides the future.

**9. Better data, obtained properly.** We propose collection protocols. Carrying them out belongs to physicians, ethics committees and consenting patients. We describe no care.

**10. Open and independent.** The method, the results and the formal biology are public. Third-party raw data and personal data are never published. The laboratory is independent. It says who wrote what, including when it was a machine, and what no human has yet reviewed.

**11. Rigour gains value with power.** The more capable the models, the easier it becomes to be convincingly wrong.

### Where each principle lives (the seven layers of the journal)

| Layer | Principles that apply there first |
|---|---|
| C0 Data | 8, 9, 10 |
| C1 Frozen bench | 2, 5 |
| C2 Neural knowledge | 4, 6 |
| C3 Structure (graph, topology, geometry, latent space) | 6, 7 |
| C4 Dynamics (equations, solver) | 6 |
| C5 Formal (Lean) | 6 |
| C6 Verdict | 1, 2, 3, 11 |

### Sources (one line per fact quoted)

- **S1** Primary CD4+ T cells: blend −0.0069 [−0.0110, −0.0027], FAIL. `results/cellgemma_cd4_blend_20261211_facts.md`
- **S2** iPSC stem cells: one context −0.0093, FAIL (`results/cellgemma_ipsc_blend_20261212_facts.md`); three contexts −0.0358 [−0.0488, −0.0219], FAIL, and the guard picks a zero weight (`results/cellgemma_ipsc_ctx3_20261212_facts.md`).
- **S3** Co-mutation geometry: pass in two colorectal cohorts (`results/d234_colorectal_replication_20261212_facts.md`), against random panels p 0.015 and p 0.060 (`results/d234_p1_panel_null_20261212_facts.md`), FAIL on breast, difference 0.000 (`results/d234_p1_third_cancer_20261213_facts.md`).
- **S4** A small gain that beats chance: K562 +0.0067 [+0.0039, +0.0095], matched chance reproduces 25 % of it (`results/cellgemma_blend_prior_20261210_facts.md`); Jurkat +0.0086 [+0.0056, +0.0118] (`results/cellgemma_blend_secondary_jurkat_first_run_20261210_facts.md`).
- **S5** Lean: 289 `theorem` declarations in 19 files under `lean/` (counted on 2026-12-13 with `git grep`), of which 79 verdict comparisons in `lean/VerdictArithmetic.lean`. Lean checks the comparison, not that the numbers are right (header of that file).
- **S6** Latent space: rho +0.046 at the last layer (registered pass), text alone 0.094. `results/cellgemma_latent_probe_20261213_facts.md`
- **S7** Share of the gain reproduced by random panels, over twelve packages: about 60 % on average, from 5 % to over 100 % depending on the package. `results/random_panel_share_synthesis_20261210_facts.md`
