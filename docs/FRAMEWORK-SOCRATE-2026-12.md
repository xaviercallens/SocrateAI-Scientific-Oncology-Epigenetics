# Cadre Socrate : la méthode en une page, et sept couches du prélèvement au verdict (décembre 2026)

*Rédigé le 2026-12-12 et révisé le 2026-12-13 par un modèle de langage (Claude), à la demande du responsable du laboratoire (Socrate AI Lab, association loi 1901 indépendante). Non relu par un humain. Recherche uniquement : aucune recommandation diagnostique ou thérapeutique, aucun conseil de santé. Ce document s'accorde avec `docs/JOURNAL-SOCRATE-2026-12.md` (boucle en six étapes, sept couches C0 à C6) et suit `docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md`. La section 4 rapporte un calcul fait le 2026-12-12 ; les sections 5 et 6 sont des propositions. Version anglaise : `docs/FRAMEWORK-SOCRATE-2026-12-EN.md`.*

## 1. La méthode en une page

**En une phrase : on écrit la règle avant de regarder le résultat.**

### 1.1 La boucle

| Étape | Ce que l'on fait | Ce que cela empêche |
|---|---|---|
| 1. Règle | On écrit la question, le seuil chiffré et la manière de conclure. On les dépose avant le calcul. | choisir le critère après coup |
| 2. Empreinte | On fige le script par son empreinte (sha256 : une lettre changée, l'empreinte change). | modifier le test sans que cela se voie |
| 3. Un run, une analyse | On lance une fois. On lit le fichier de résultat une fois. | relancer jusqu'à obtenir ce qui plaît |
| 4. Trois rivaux | On compare au **hasard apparié** (un objet tiré au sort qui ressemble au vrai), au **mauvais objet** (la prédiction d'un autre gène) et à une **base sans modèle** (une moyenne observée, le texte seul). | prendre un effet générique pour une connaissance |
| 5. Publier | On publie l'échec comme la réussite, avec ses nombres et ses limites. | ne garder que ce qui marche |
| 6. Suite | On écrit ce que le résultat permet de tenter, ou ce qu'il ferme. | refaire deux fois la même erreur |

### 1.2 Un exemple complet, pris dans le dépôt

**Question.** Un modèle de cellule (CellGemma) aide-t-il à prévoir l'effet de l'extinction d'un gène dans des cellules souches humaines (iPSC), si on lui donne trois cellules de contrôle au lieu d'une ?

| Étape | Dans cet exemple | Fichier |
|---|---|---|
| 1. Règle | Prédiction = 0,8 × moyenne observée d'une banque de 180 extinctions + 0,2 × modèle. Réussite si le gain moyen de corrélation, sur 80 extinctions, vaut au moins +0,0035 et si la borne basse de l'intervalle à 95 % est au-dessus de 0. | `protocol/CELLGEMMA-BLEND-IPSC-CTX3-PREREG.md` |
| 2. Empreinte | Script figé, sha256 `e7330f9f…` (recalculée le 2026-12-13 sur le fichier du dépôt : identique). | `sim/t4_cellgemma_ipsc_ctx3.py` |
| 3. Un run, une analyse | 240 lignes (80 extinctions × 3 contextes), 8,6 h sur une carte T4. Fichier de résultat lu une fois. | `results/cellgemma_ipsc_ctx3_20261212_facts.md` |
| 4. Rivaux | **Base sans modèle** : la moyenne observée seule ; le gain est mesuré contre elle. **Mauvais objet** : la prédiction faite pour une autre extinction donne −0,0462 ; la vraie fait mieux (−0,0358, p 0,005). Dans ce test, ce tirage sert aussi de **hasard apparié** : les deux rivaux n'en font qu'un. | même fichier |
| 5. Verdict publié | **ÉCHEC** : gain −0,0358, intervalle [−0,0488 ; −0,0219]. Le modèle seul fait −0,1784. La garde (poids choisi sur une moitié de validation) choisit un poids nul. | même fichier |
| 6. Suite | Trois contextes valent +0,0066 [+0,0045 ; +0,0088] de plus qu'un seul : réel, petit, insuffisant. Le même essai sur cellules T primaires n'est pas recommandé. On cherche d'abord une cause technique (longueur des réponses, décodeur) : aucune n'explique l'échec. | `results/decode_length_diagnostic_20261213_facts.md`, `results/guard_replay_20261213_facts.md` |

**Ce que l'exemple montre.** Le test a échoué, et il garde sa valeur : la règle, les données et le script sont figés, donc le prochain modèle pourra être mesuré sur la même case. Dans un test voisin de la même famille (lignée K562), le hasard apparié est un vrai tirage : 200 priors de gènes tirés au sort donnent +0,0017 contre +0,0067 pour le modèle, soit 25 % du gain (`results/cellgemma_blend_prior_20261210_facts.md`).

### 1.3 La même page, lue par quatre métiers

- **Informaticien.** C'est un test d'acceptation dont le critère est écrit avant le code, dont le binaire est épinglé par son empreinte, et que l'on n'a pas le droit de relancer jusqu'au vert. Le journal garde les exécutions ratées.
- **Généticien.** C'est une expérience avec ses témoins. Le hasard apparié joue le rôle du guide non ciblant. Le mauvais objet vérifie que le signal est propre au gène. La base sans modèle est ce que l'on savait déjà sans la machine.
- **Médecin.** C'est l'esprit d'un essai dont le critère principal est déposé avant l'inclusion. La différence est de taille : tout ici porte sur des données publiques et des cellules en culture. Rien n'est un outil de décision, rien ne s'applique à un patient.
- **Spécialiste de l'IA.** C'est une évaluation tenue à l'écart, sans réglage sur le jeu de test, avec trois lignes de base obligatoires. La garde est un poids appris en validation, nul permis. Le modèle est jugé contre une moyenne observée, pas contre lui-même.

## 2. Le cadre en sept couches

Chaque couche a une entrée, une sortie, et un contrôle qui peut la faire échouer. Une couche ne peut pas corriger en silence la précédente. Les noms des couches sont ceux du journal (partie 8).

| Couche | Rôle | État au 2026-12-13 | Contrôle | Fichier |
|---|---|---|---|---|
| C0 Données | prélèvements, perturbations, coupes, suivi | jeux publics seulement ; protocole de collecte proposé, non mis en œuvre | empreintes, registre « vu ou non vu » | `docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md` (section 5) |
| C1 Banc figé | cases de test rejouables sur tout modèle | 6 contextes testés (K562, HepG2, Jurkat, CD4+, iPSC, foie) ; le registre du banc n'existe pas encore | règle écrite avant, un run, une analyse | `protocol/` (un fichier de règle par test) |
| C2 Connaissance neuronale | prédictions et représentations d'un modèle (CellGemma) | gains faibles dans K562 et Jurkat ; quatre échecs de suite hors de ces lignées | hasard apparié, mauvais objet, base sans modèle | `results/cellgemma_ipsc_ctx3_20261212_facts.md` |
| C3 Structure | graphe de connaissance, topologie, géométrie des graphes, voisinages latents | graphe en place ; géométrie des co-mutations : tient dans deux cohortes colorectales, échoue sur le sein ; espace latent : mieux que le hasard, moins bien que le texte | hasard de la statistique testée ; texte comme rival | `ontology/`, `results/d234_p1_third_cancer_20261213_facts.md`, `results/cellgemma_latent_probe_20261213_facts.md` |
| C4 Dynamique | équations dans le temps, intégrées par un solveur | premier maillon posé le 2026-12-12 (section 4) | invariants prouvés, vérifiés à chaque pas de sortie | `results/switch_dynamics_20261212b_log.txt` |
| C5 Formel | énoncés Lean sur les modèles et sur les verdicts | 44 théorèmes sur l'interrupteur épigénétique ; 289 déclarations `theorem` en tout sous `lean/` (détail ci-dessous) | compilation, axiomes standards, pas de `sorry` | `lean/`, `results/lean_gate_*` |
| C6 Verdict | registre, intervalle, part du hasard, publication | en place ; base AureliaDB : 326 expériences, réussites, nuls et réfutations rangés de la même façon | relecture par recalcul, errata | `aureliadb/README.md`, `protocol/AMENDMENTS.md` |

**Le compte Lean, fait le 2026-12-13.** Commande : `git grep -c -E '^\s*theorem ' -- '*.lean'` sur `main`. Résultat : 289 déclarations dans 19 fichiers. Aucune déclaration `lemma`, aucun `axiom`, aucun `sorry` hors commentaires.

| Groupe | Fichiers | Déclarations |
|---|---|---|
| Interrupteur épigénétique | `MethylationSwitch` 7, `MethylationThreshold` 3, `MethylationNecessity` 7, `MethylationRegion` 7, `MethylationHistone` 5, `MethylationInvariance` 9, `ToySwitch` 6 | 44 |
| Arithmétique des verdicts | `VerdictArithmetic` | 79 |
| Stabilité topologique | `TopoStability`, `TopoStability_v2`, `TopoStability_v3` (21 chacun, mêmes énoncés) | 63 |
| Modèles dual et réseau | `DualModel` 26, `NetworkModel` 8 | 34 |
| Graphe de connaissance | `OncoDSL/Core` 2, `OncoDSL/Data` 9, `OncoDSL/Examples` 6 | 17 |
| Courbure de Ricci discrète et énergie de Hodge | `Geometry/DiscreteRicciAndHodgePrimitives` | 12 |
| Modules de compatibilité v4.34.1 | `compat_v4341/PersistentHomologyAndPACBayes` 20, `compat_v4341/RademacherHoeffdingAndStability` 20 | 40 |

Trois précisions. (a) C'est un compte de déclarations, pas d'énoncés distincts : les trois versions de `TopoStability` portent les mêmes 21 énoncés. (b) `TopoStability.lean` (version 1) ne compilait pas sous Lean v4.34.1 ; six erreurs de preuve ont été réparées le 2026-12-13 sans changer les énoncés (commit `5a365ab`, PR #448). Le module Ricci et Hodge a été ajouté le même jour (commit `0f356a1`). Pour ces deux fichiers, la compilation est celle que rapportent les messages de commit : il n'y a pas de journal de porte dans `results/`, et cette révision ne les a pas recompilés. (c) `VerdictArithmetic` vérifie une comparaison de nombres ; il ne vérifie ni que les nombres sont justes, ni que la comparaison est bien la règle enregistrée (en-tête du fichier).

**Ce que la dynamique ajoute.** Les tests des couches C1 à C3 comparent des états : avant et après, avec et sans. La couche C4 ajoute le **temps** : combien de temps une marque tient, à quel seuil elle bascule. C'est une simulation. Elle ne vaut que ce que valent les équations et leurs constantes. Seule une mesure peut la confirmer.

### 2.1 Un outil des agents : JEPA-X BioLM (intégré le 2026-12-13)

BioLM n'est pas une huitième couche. C'est un **outil des agents** qui écrit du code. Il traverse les couches de la même façon que les autres outils : le modèle propose (côté neuronal), un contrôle vérifie (côté symbolique).

| Où | Rôle de BioLM | Contrôle qui peut le faire échouer |
|---|---|---|
| Écriture du code des tests (agents, avant C1) | propose une fonction d'analyse à partir de sa signature et de sa description | les auto-tests du projet ; relecture ; jamais compté comme un résultat |
| C1 Banc figé | devient un « modèle testé » comme CellGemma : il écrit des fonctions du projet qu'il n'a jamais vues | pré-enregistrement, fonctions tenues à l'écart, une seule analyse |
| C6 Verdict | ses résultats enregistrés entrent dans AureliaDB comme expériences externes, avec leur propre verdict | recalcul, étiquette de la session qui l'a produit |

- **Ce qu'il est.** Qwen2.5-Coder-7B en 4 bits, avec un adaptateur LoRA. Il est entraîné et noté par la session HiveMind (dépôt HiveMind, pré-enregistrement E-JEPAX-BQ).
- **Ce qu'il n'est pas.** Un modèle de biologie : il ne prédit aucun effet et ne peut pas améliorer CellGemma (C2).
- **La précaution.** Son entraînement B1 contient déjà 11 fonctions de ce dépôt, prises à `d3e0aeb`. On ne l'évalue que sur des fonctions ajoutées après, hors de ces 11 et hors de leurs quasi-doublons.
- **État au 2026-12-13.**
  - L'entraînement B1 est terminé. Son unique notation enregistrée est un **échec** : 78,3 pour un seuil de 89, sous le modèle de départ (85,5). Le choix du modèle sur 3 tâches de validation a sur-appris. Le modèle n'est pas promu (`results/jepa_biolm_b1_external_20261213_facts.md`, dans AureliaDB comme réfutation).
  - L'évaluation sur les fonctions de ce projet est acceptée par le propriétaire. Elle sera pré-enregistrée après un préflight, puis lancée par la session HiveMind.
- **Détail.** `docs/JEPA-BIOLM-INTEGRATION-2026-12.md`.

### 2.2 Un second outil des agents : JEPA-LeanLM, et vue d'ensemble NBI (ajouté le 2026-12-17)

Comme `JEPA-BioLM`, `JEPA-LeanLM` (`HiveMind`, `jepa-leanlm:v3` `1.54B Q8_0` et `jepa-leanlm-7b:v3` `7.6B Q4_K_M`, inférence **CPU pure `0 MiB` VRAM** via Ollama `:11434` / FastAPI `:8094`) n'est pas une couche supplémentaire mais un **outil neuronal des agents** (**Plan C**). Il propose des tactiques de preuve Lean 4 et classe des pièges formels ; il ne certifie rien seul et ne prouve rien sur la biologie (règle de pare-feu NBI **`F2`** : seul `lake env lean` + `#print axioms` + *statement-lock* SHA-256 + relecture humaine autorisent Tier A).

- **Reçus `HiveMind` (`bdcf84ec`) :** Trap v3 AUROC global `0,638` `[0,582 ; 0,693]` (`192` pièges non vus ; `tactic_reverse` `0,493` au niveau du hasard, correctif Run 4 en cours) ; MiniF2F-Test `pass@1` `12,5 %` (`6/48`, `0 sorry`) ; aucun banc exécuté encore sur les `19` fichiers `lean/` de ce dépôt (`289` théorèmes, `247` énoncés uniques).
- **Pont & spécification :** [`docs/JEPA-LEANLM-INTEGRATION-2026-12.md`](JEPA-LEANLM-INTEGRATION-2026-12.md), [`sim/jepa_leanlm_bridge.py`](../sim/jepa_leanlm_bridge.py), et l'architecture unifiée à trois plans **Neuro-Bio-Informatique (NBI)** dans [`docs/NBI-ARCHITECTURE-2026-12.md`](NBI-ARCHITECTURE-2026-12.md) (avec audit mécanique `sim/nbi_architecture.py --audit`).

### 2.3 Une sous-couche biologique ADN/épigénétique : `JEPA-Gene` (`C2-DNA`, ajouté le 2026-12-26)

Contrairement à `JEPA-BioLM` (section 2.1, code Python) et `JEPA-LeanLM` (section 2.2, tactiques Lean 4) qui restent strictement dans le **Plan C**, **`JEPA-Gene`** s'inscrit dans la **couche biologique `C2` (sous-couche `C2-DNA`, Plan A)**. Adossé aux poids ouverts Apache-2.0 de `JEPA-DNA` (Larey et coll., `arXiv:2602.17162v4`, `NVIDIA-BioNeMo/JEPA-DNA`), il lit des **séquences ADN et des contextes CpG/chromatiniens** (`< 500 MiB` FP16 en embeddings gelés ; `<= 4–6 Gio` en LoRA `NTv3_8M`). Il est soumis à la garde **`F3b`** : poids aval obligatoirement nul s'il ne bat pas la base sans modèle `GC + CpG O/E + k-mers` sur les chromosomes tenus à l'écart (`chr20–22`), et exclusion explicite du scoring clinique de variants (`ClinVar`/`BRCA1`, règle `F5`). Détails : [`docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`](JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md), [`protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`](../protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md), [`sim/jepa_gene_scaffold.py`](../sim/jepa_gene_scaffold.py), [`lean/JepaGeneInvariants.lean`](../lean/JepaGeneInvariants.lean).

## 3. Comment un résultat faible alimente le cadre

| Résultat positif, même faible | Couche | Ce qu'il permet ensuite | Fichier |
|---|---|---|---|
| information propre au gène dans trois lignées : +0,021 (K562), +0,015 (HepG2), +0,047 (Jurkat) contre le mauvais gène | C2 | donner à C4 une première estimation de l'effet d'une extinction, à vérifier | `results/t4_confirm_k562_20261207_facts.md`, `results/hepg2_cellgemma_20261208_facts.md`, `results/jurkat_cellgemma_20261209_facts.md` |
| mélange +0,0067 sur K562, +0,0086 sur Jurkat | C2 | recette d'usage sous garde, transposable au modèle suivant | `results/cellgemma_blend_prior_20261210_facts.md`, `results/cellgemma_blend_secondary_jurkat_first_run_20261210_facts.md` |
| trois contextes valent +0,0066 de plus qu'un seul (iPSC), dans un test qui échoue | C2 | un réglage d'usage à garder, sans le présenter comme une réussite | `results/cellgemma_ipsc_ctx3_20261212_facts.md` |
| espace latent : rho +0,046, mieux que le hasard, sous le texte (0,094) | C3 | le texte devient le rival à battre de tout test latent | `results/cellgemma_latent_probe_20261213_facts.md` |
| réplication colorectale dans SYSUCC (p 0,015 contre panels aléatoires) | C3 | un premier graphe candidat sur lequel poser une dynamique | `results/d234_p1_panel_null_20261212_facts.md` |
| OrgaGemma v5 : +0,029 d'AUROC sur patients tenus à l'écart | C2, C3 | un score à relier au modèle statistique (suivi) | `results/orgagemma_v5_holdout_d235_20261210_facts.md` |
| interrupteur : au plus un état stationnaire pour θ ≤ 2/3, prouvé | C5 | une prédiction qualitative que C4 reproduit (section 4) et qu'une expérience pourrait tester | `lean/MethylationThreshold.lean` |

**Les résultats négatifs alimentent le cadre de la même façon.** Le sein fixe une limite de la géométrie des co-mutations : différence 0,000, p 1,0, car aucun des liens choisis sur une moitié des patientes n'existe dans l'autre (`results/d234_p1_third_cancer_20261213_facts.md`). Les cellules primaires fixent la limite du modèle (`results/cellgemma_cd4_blend_20261211_facts.md`). Chacun reste une case du banc.

**Rejouer les articles des autres passe par la même boucle.** Deux articles de 2026 ont été rejoués sur leurs données publiques. Premier article (bactéries et MR1) : cinq gènes confirmés contre le hasard (p 0,0001) ; figure reproduite avec un test binomial négatif (98 gènes) ; l'énoncé « l'ARN de MR1 n'est pas affecté » n'est pas confirmé (log2 −0,454, environ 27 % de moins) (`results/mait_enterococcus_replay_20261212_facts.md`, `results/mait_nb_replay_20261213_facts.md`). Second article (signature neurale, cancer du poumon) : score 0,741 contre 0,530 pour 10 000 panels au hasard, part 0,0004 (`results/nrts_replay_20261213_facts.md`). Ce sont des énoncés sur des jeux de données, pas sur des soins.

## 4. Premier maillon de la couche dynamique (calcul du 2026-12-12)

**Objet.** Le modèle de méthylation à trois états du dépôt, avec un facteur θ sur les quatre vitesses de méthylation (θ < 1 : enzymes d'écriture réduites).

**Solveur.** `numerics/cvode_switch_dynamics` : CVODE (méthode BDF) du portage Rust rusty-SUNDIALS, version `122b6e8`, comme l'exemple `numerics/cvode_methylation`.

**Module Lean.** `lean/MethylationInvariance.lean`, 9 théorèmes, compilé sur Lean 4.34.1 (0 erreur, axiomes standards). Sur chaque face du domaine, la vitesse ne pointe pas vers l'extérieur. Il n'y a pas d'état stationnaire sur deux des faces. Chaque composante de la vitesse est bornée. Ce module **ne prouve pas** que le domaine est invariant sous le flot (théorème de tangence de Nagumo, pris dans la littérature).

**Quatre contrôles à l'exécution**, chacun adossé à un énoncé Lean :

| Contrôle | Énoncé Lean | Résultat |
|---|---|---|
| la trajectoire reste dans le domaine | `inward_u`, `inward_m`, `inward_h` | passe (plus petite coordonnée +0,00057) |
| la vitesse reste dans ses bornes | `F1_bounds`, `F2_bounds` | passe |
| à θ = 1, arrivée aux deux états prouvés | `witness_steady` | passe (écarts 1,3e-9 et 6,0e-9) |
| à θ ≤ 2/3, les deux départs arrivent au même état | `unique_low_writer` | passe (5 valeurs de θ) |

**Ce que la simulation montre de plus.** Deux états d'arrivée à θ = 1,03, 1,00 et 0,97 ; un seul à 0,95 et en dessous. C'est cohérent avec le calcul exact du dépôt : bascule vers θ ≈ 0,9574 et 1,0372 (`results/threshold_log.txt`). Dans ce modèle, la mémoire ne tient que dans une fenêtre étroite de θ. C'est une propriété de ces équations avec ces constantes, choisies pour l'arithmétique exacte et non pour leur réalisme.

**Limite trouvée sur le solveur.** À tolérance relative 1e-8 et plus serrée, la première simulation s'arrêtait sur une erreur du solveur (`ErrTestFailure`, `results/switch_dynamics_20261212_log.txt`). Diagnostic du même jour : le mode de sortie du solveur raccourcit le pas à chaque temps de sortie. Avec une sortie par interpolation, la simulation passe à 1e-10 et les quatre contrôles passent (`results/switch_dynamics_20261212b_log.txt`). Le solveur lui-même n'est pas corrigé. Limite déjà connue : l'erreur réelle a atteint 7,8 fois la tolérance sur ce modèle (`results/solver_error_log.txt`).

## 5. Vers un solveur de nouvelle génération : étapes proposées

| Étape | Contenu | Critère | État |
|---|---|---|---|
| D1 | interrupteur à 2 variables, contrôles Lean à l'exécution | 4 contrôles passent, sortie identique sur deux exécutions | fait |
| D2 | diagnostiquer l'échec à tolérance serrée ; corriger le solveur ; comparer à un intégrateur indépendant | même réponse à 1e-6, 1e-8, 1e-10 | en partie : diagnostic et contournement faits ; correction du solveur et intégrateur indépendant à faire |
| D3 | encadrement a posteriori : une borne d'erreur calculée, et le lemme qui la justifie prouvé en Lean (aujourd'hui utilisé en prose) | la borne contient la solution de référence | à faire |
| D4 | relier C2 à C4 : traduire l'effet prédit de l'extinction d'une enzyme d'écriture en une valeur de θ, enregistrer la prédiction, puis la comparer à une mesure publique | test enregistré avant | à faire |
| D5 | tissu : le même interrupteur sur un graphe de cellules voisines (grand système raide, jacobienne creuse) | invariants par cellule vérifiés | à faire |
| D6 | population : relier le temps de bascule au modèle cellulaire du volet statistique (r, g, rho) | un paramètre fixé de l'extérieur, test enregistré | à faire |

**Règle générale (règle A10 de l'additif du dépôt Organon, `protocol/ORGANON_PROTOCOL_ADDENDUM_2026-12.md` dans ce dépôt-là).** Toute simulation dynamique embarque des contrôles à l'exécution adossés à des énoncés prouvés. Un contrôle qui échoue désigne une erreur de solveur ou de transcription, jamais un résultat.

## 6. Répartition entre les trois dépôts (tous publics au 2026-12-13)

- **Oncologie et épigénétique** (ce dépôt) : ce document, le programme du solveur, le journal du calcul, les résultats.
- **Genetic** : les sept modules Lean de l'interrupteur, dont `MethylationInvariance.lean` (dossier `formal/Epigenetics/` de ce dépôt-là).
- **Organon** : la règle A10 et les règles A1 à A9.

## 7. Limites

Deux variables, un seul modèle, des constantes non réalistes. « Plus proche du vivant » reste un objectif : rien dans la couche C4 n'a été comparé à une mesure. Les étapes D3 à D6 ne sont pas commencées ; D2 n'est faite qu'en partie. Le registre du banc (C1) n'existe pas. L'exemple de la section 1 est un seul test. On ne sait pas si le modèle a vu ce jeu iPSC pendant son apprentissage : il a été déposé avant la sortie du modèle, et les fichiers du dépôt ne s'accordent pas sur ce point (`results/cellgemma_ipsc_blend_20261212_facts.md` : « non vu par nous », pas prouvé non vu par le modèle ; `results/cellgemma_latent_probe_20261213_facts.md` : « probablement vu »). Les preuves Lean n'ont été lues par aucun humain. Écrit par le modèle qui a fait une partie des calculs : ce n'est pas un regard extérieur.
