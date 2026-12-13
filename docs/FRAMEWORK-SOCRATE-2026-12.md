# Cadre proposé : sept couches, du prélèvement au verdict, avec la dynamique (décembre 2026)

*Rédigé le 2026-12-12 par un modèle de langage (Claude), à la demande du propriétaire (Xavier Callens, Socrate AI Lab, association loi 1901 indépendante). Non relu par un humain. Recherche uniquement : aucune recommandation diagnostique ou thérapeutique. Suite de `docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md`. La section 3 rapporte un calcul fait aujourd'hui ; le reste est une proposition.*

## 1. Le cadre
Chaque couche a une entrée, une sortie, et un contrôle qui peut la faire échouer. Une couche ne peut pas corriger en silence la précédente.

| Couche | Rôle | État aujourd'hui | Contrôle |
|---|---|---|---|
| C0 Données | prélèvements, perturbations, coupes, suivi | jeux publics seulement ; protocole de collecte proposé | empreintes, registre « vu ou non vu » |
| C1 Banc figé | cases de test rejouables sur tout modèle | 6 contextes testés, registre à créer | règle écrite avant, un run, une analyse |
| C2 Connaissance neuronale | prédictions et représentations d'un modèle (CellGemma) | gains faibles et inégaux | hasard apparié, mauvais objet, base sans modèle |
| C3 Structure | graphe de connaissance, topologie, voisinages latents | graphe en place ; topologie fragile hors SYSUCC | hasard de la statistique testée |
| C4 Dynamique | équations dans le temps, intégrées par un solveur | **premier maillon posé aujourd'hui** (section 3) | invariants prouvés, vérifiés à chaque pas de sortie |
| C5 Formel | énoncés Lean sur les modèles et sur les verdicts | 44 théorèmes sur l'interrupteur épigénétique | compilation, axiomes standards, pas de `sorry` |
| C6 Verdict | registre, intervalle, part du hasard, publication | en place | relecture par recalcul, errata |

**Ce que la dynamique ajoute.** Jusqu'ici nos tests comparent des états : avant et après, avec et sans. La couche C4 ajoute le **temps** : combien de temps une marque tient, à quel seuil elle bascule, ce qui se passe quand une enzyme est réduite de 5 %. C'est le chemin vers des simulations plus proches du vivant. Il reste une simulation : elle ne vaut que ce que valent les équations et leurs constantes, et seule une mesure peut la confirmer.

## 2. Comment un résultat faible alimente le cadre
| Résultat positif, même faible | Couche | Ce qu'il permet ensuite |
|---|---|---|
| information propre au gène dans trois lignées (jusqu'à +0,047) | C2 | donner à C4 une première estimation de l'effet d'une extinction, à vérifier |
| mélange +0,0067 sur Jurkat | C2 | recette d'usage sous garde, transposable au modèle suivant |
| réplication colorectale dans SYSUCC (p 0,015 contre panels aléatoires) | C3 | un premier graphe candidat sur lequel poser une dynamique |
| OrgaGemma +0,029 d'AUROC | C2, C3 | un score à relier au modèle statistique (suivi) |
| interrupteur : mémoire perdue sous un seuil, prouvé | C5 | une prédiction qualitative que C4 reproduit (section 3) et qu'une expérience pourrait tester |

## 3. Premier maillon de la couche dynamique (fait aujourd'hui)
**Objet.** Le modèle de méthylation à trois états du dépôt, avec un facteur θ sur les quatre vitesses de méthylation (θ < 1 : enzymes d'écriture réduites).

**Solveur.** `numerics/cvode_switch_dynamics` : CVODE (méthode BDF) du portage Rust rusty-SUNDIALS, version 122b6e8, comme l'exemple existant `numerics/cvode_methylation`.

**Nouveau module Lean.** `lean/MethylationInvariance.lean`, 9 théorèmes, compilé sur Lean 4.34.1 (0 erreur, axiomes standards) : sur chaque face du domaine la vitesse ne pointe pas vers l'extérieur ; pas d'état stationnaire sur deux des faces ; chaque composante de la vitesse est bornée par des sommes de constantes. Ce module **ne prouve pas** que le domaine est invariant sous le flot (théorème de tangence de Nagumo, pris dans la littérature).

**Quatre contrôles à l'exécution**, chacun adossé à un énoncé Lean :

| Contrôle | Énoncé Lean | Résultat |
|---|---|---|
| la trajectoire reste dans le domaine | `inward_u`, `inward_m`, `inward_h` | passe (plus petite coordonnée +0,00057) |
| la vitesse reste dans ses bornes | `F1_bounds`, `F2_bounds` | passe |
| à θ = 1, arrivée aux deux états prouvés | `witness_steady` | passe (écarts 1,3e-9 et 6,0e-9) |
| à θ ≤ 2/3, les deux départs arrivent au même état | `unique_low_writer` | passe (5 valeurs de θ) |

**Ce que la simulation montre de plus** : deux états d'arrivée à θ = 1,03, 1,00 et 0,97 ; un seul à 0,95 et en dessous. C'est cohérent avec le calcul exact déjà au dépôt (bascule vers θ ≈ 0,9574 et 1,0372, `results/threshold_log.txt`). Dans ce modèle, la mémoire ne tient donc que dans une fenêtre étroite de θ. C'est une propriété de ces équations avec ces constantes, choisies pour l'arithmétique exacte et non pour leur réalisme.

**Limite trouvée sur le solveur.** À tolérance relative 1e-8 et plus serrée, la même simulation s'arrête sur une erreur du solveur (`ErrTestFailure`). Seul le réglage 1e-6 va au bout, parmi ceux essayés. Cause non diagnostiquée : le portage, ou ma façon de l'appeler. Détail dans `results/switch_dynamics_20261212_log.txt`. Limite déjà connue : l'erreur réelle a atteint 7,8 fois la tolérance sur ce modèle (`results/solver_error_log.txt`).

## 4. Vers un solveur de nouvelle génération : étapes proposées
| Étape | Contenu | Critère |
|---|---|---|
| D1 (fait) | interrupteur à 2 variables, contrôles Lean à l'exécution | 4 contrôles passent, sortie identique sur deux exécutions |
| D2 (en partie fait le même jour) | échec à tolérance serrée diagnostiqué : le mode de sortie du solveur raccourcit le pas à chaque temps de sortie ; contourné par interpolation, la simulation passe à 1e-10 (`results/switch_dynamics_20261212b_log.txt`). Reste : corriger le solveur lui-même, comparer à un intégrateur indépendant | même réponse à 1e-6, 1e-8, 1e-10 |
| D3 | encadrement a posteriori : une borne d'erreur calculée, et le lemme qui la justifie prouvé en Lean (aujourd'hui utilisé en prose) | la borne contient la solution de référence |
| D4 | relier C2 à C4 : traduire l'effet prédit de l'extinction d'une enzyme d'écriture en une valeur de θ, enregistrer la prédiction, puis la comparer à une mesure publique | test enregistré avant |
| D5 | tissu : le même interrupteur sur un graphe de cellules voisines (grand système raide, jacobienne creuse) | invariants par cellule vérifiés |
| D6 | population : relier le temps de bascule au modèle cellulaire du volet statistique (r, g, rho) | un paramètre fixé de l'extérieur, test enregistré |

**Règle générale proposée (ajoutée à l'additif Organon, règle A10)** : toute simulation dynamique embarque des contrôles à l'exécution adossés à des énoncés prouvés ; un contrôle qui échoue désigne une erreur de solveur ou de transcription, jamais un résultat.

## 5. Répartition entre les dépôts
- **Oncologie** : ce document, le programme du solveur, le journal du calcul.
- **Genetic** : le module Lean `MethylationInvariance.lean`, avec les six autres.
- **Organon** : la règle A10.

## 6. Limites
Deux variables, un seul modèle, des constantes non réalistes. « Plus proche du vivant » reste un objectif : rien ici n'a été comparé à une mesure. Les étapes D2 à D6 ne sont pas commencées. Écrit par le modèle qui a fait le calcul.
