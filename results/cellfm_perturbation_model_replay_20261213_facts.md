# Rejeu d'un article récent : CellFM contre la moyenne des perturbations d'entraînement, résultat mixte (2026-12-13)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. Règles `protocol/CELLFM-PERTURBATION-MODEL-REPLAY-PREREG.md` et entrée AMENDMENTS du 2026-12-13, commitées et poussées avant le run (`77b8bfd`) ; script `sim/cellfm_perturbation_model_replay.py` (auto-test 9/9, fichiers d'entrée et valeurs publiées épinglés) ; données GEARS sur Harvard Dataverse (Norman 6154020, Adamson 6154417). Un run, une analyse (1 min 42 s, CPU). Recherche uniquement ; aucune affirmation clinique. Article : Zeng et al., Nature Communications 2025;16:4679, PMID 40393991, [doi 10.1038/s41467-025-59926-5](https://doi.org/10.1038/s41467-025-59926-5).*

## Ce qui est testé
L'article affirme que CellFM « outperforms existing models in […] perturbation prediction » (R1) et qu'il dépasse GEARS de 4,75 % (PCC) et 7 % (MSE) en moyenne sur Adamson et Norman (R2). Il ne compare à aucune ligne de base simple. Nous n'avons pas fait tourner CellFM : nous plaçons **sa valeur publiée** dans la distribution du score d'une prédiction qui ignore le gène perturbé (la moyenne des conditions d'entraînement), sur 1 000 découpages GEARS « simulation » (graines 1 à 1000). q = part des découpages où la moyenne fait au moins aussi bien que la valeur publiée.

## Verdict (règle écrite avant)
| Jeu | Mesure | CellFM + GEARS publié | Moyenne d'entraînement : médiane [5ᵉ ; 95ᵉ centile] | q | Verdict |
|---|---|---|---|---|---|
| Adamson (86 conditions, 22 en test) | PCC_de (E1) | 0,786 | 0,800 [0,667 ; 0,898] | **0,618** | **LIGNE DE BASE NON BATTUE** |
| Norman (283 conditions, 116 en test en médiane) | PCC_de (E1) | 0,653 | 0,544 [0,451 ; 0,618] | **0,006** | **LIGNE DE BASE BATTUE** |
| Adamson | MSE_de (E2) | 0,158 | 0,162 [0,100 ; 0,235] | 0,464 | INDÉCIS |
| Norman | MSE_de (E2) | 0,196 | 0,358 [0,301 ; 0,423] | 0,000 | LIGNE DE BASE BATTUE |

**Verdict global E1 : MIXTE.** Verdict global E2 : MIXTE.

- **Sur Adamson, l'énoncé ne résiste pas à la ligne de base la plus simple** : dans 62 % des découpages, la moyenne des perturbations d'entraînement obtient un PCC_de au moins égal à la valeur publiée pour CellFM. Pour l'erreur quadratique, la moyenne fait au moins aussi bien dans 46 % des découpages.
- **Sur Norman, l'énoncé tient** : la valeur publiée dépasse la moyenne dans 99,4 % des découpages (PCC_de) et dans tous (MSE_de).

## Vérifications et valeurs descriptives (prévues)
- **E0 : l'arithmétique de l'article se retrouve** depuis son Source Data : gain moyen de PCC_de 0,0475 (« 4,75 % », en points), gain moyen de MSE_de 0,0695 (« 7 % »). Les deux « % » sont des différences absolues, pas des pourcentages relatifs.
- Mêmes parts q pour les autres modèles publiés :

| Modèle | q PCC_de Adamson | q MSE_de Adamson | q PCC_de Norman | q MSE_de Norman |
|---|---|---|---|---|
| GEARS | 0,822 | 0,898 | 0,053 | 0,014 |
| scGPT + GEARS | 0,670 | 0,519 | 0,008 | 0,000 |
| scFoundation + GEARS | 0,642 | 0,581 | 0,016 | 0,000 |

- Ligne de base aux graines nommées : Adamson graine 1 : PCC_de 0,729, MSE_de 0,149 ; graine 3 : 0,876 et 0,147. Norman graine 1 : 0,580 et 0,325 ; graine 3 : 0,614 et 0,350.
- Norman, PCC_de moyen de la ligne de base par sous-groupe de test : gène simple jamais vu 0,421 ; double, 0 gène vu 0,561 ; 1 gène vu 0,597 ; 2 gènes vus 0,624.

## Lecture
- L'énoncé général R1 (« surpasse les modèles existants » en prédiction de perturbation) **n'est ni confirmé ni réfuté en bloc** : il dépend du jeu. Sur un jeu de perturbations simples (Adamson), une prédiction constante suffit à égaler la valeur publiée ; sur un jeu avec des doubles perturbations (Norman), le modèle apporte un gain net sur cette ligne de base.
- L'article n'affirmait pas explicitement battre la moyenne : le test étend son énoncé à une comparaison qu'il n'avait pas faite. Le résultat ne dit pas que CellFM est mauvais ni que ses représentations sont inutiles.
- R2 (CellFM au-dessus de GEARS) n'est pas testé ici : nous n'avons ni les prédictions ni les modèles.

## Ce qui n'a pas été vérifié
- CellFM, GEARS, scGPT et scFoundation n'ont pas été exécutés ; leurs valeurs sont celles de l'article, sur un découpage dont la graine n'est pas publiée.
- Pas de comparaison appariée sur le même découpage ; pas d'incertitude sur les valeurs publiées (un entraînement par modèle dans la figure 3).
- Perturbation inverse (figure 3f), perturbation chimique, annotation cellulaire, fonction des gènes : non rejouées.
- Ligne de base additive pour les doubles perturbations de Norman (plus forte que la moyenne d'après Ahlmann-Eltze et al. 2025) : non calculée, non prévue.

## Limites
- Le portage du découpage GEARS n'a pas été confronté à une exécution du paquet GEARS.
- Le carnet des auteurs nomme le jeu « norman-1000 » ; si leur fichier diffère du fichier Dataverse, la comparaison Norman en est affectée. Le fichier Dataverse contient 283 conditions (152 simples, dont 48 écrites « ctrl+gène », et 131 doubles) ; l'article en décrit 236 (105 simples, 131 doubles). L'écart n'a pas été analysé.
- Adamson : 22 conditions de test par découpage ; l'écart-type du score entre découpages est de 0,070.
- Deux jeux, une lignée cellulaire chacun ; une seule ligne de base.

## Post hoc (remarqué après le verdict ; aucun calcul supplémentaire, aucune règle)
- Sur Adamson, l'écart-type de la ligne de base entre découpages (0,070 en PCC_de) est plus grand que tout l'écart entre les modèles publiés (de 0,728 à 0,786, soit 0,058). Avec un seul découpage, le classement publié des modèles sur ce jeu est dans la marge de variation due au seul choix du découpage. Observation, pas un test.
- À la graine 1 (valeur par défaut de GEARS), la ligne de base donne 0,729 sur Adamson, à côté de la valeur publiée pour GEARS (0,728). Coïncidence possible ; non interprétée.
- Sur Norman, la ligne de base est la plus faible pour les gènes simples jamais vus (0,421) : c'est le sous-groupe où un modèle a le plus à apporter. L'article ne donne pas ses scores par sous-groupe.

## Proposition (non lancée)
Une comparaison appariée demanderait les prédictions par condition de CellFM sur un découpage publié. Question à poser aux auteurs : la graine du découpage et la définition du jeu « norman-1000 ».
