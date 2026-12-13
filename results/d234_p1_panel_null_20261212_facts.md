# D234 P1 : hasard par panels aléatoires (colorectal), résultat du 2026-12-12

*Rédigé par un modèle de langage (Claude). Non relu par un humain. Recherche uniquement. Protocole : `protocol/ORGASIM-TOPO-P1-PANEL-NULL-PREREG.md` (#416). Script `sim/run_d234_p1_panel_null.py` (sha256 `42492132…`), lancé une fois depuis une copie figée de `main`, code de sortie 0, fin 18:18 UTC. Fichier de résultat lu une fois, sha256 `48f4fa51…`. Lecture descriptive, sans réussite ni échec, écrite avant le run.*

## Question
La différence P1 du panel retenu (les 30 gènes les plus souvent mutés) dépasse-t-elle ce que donnent 200 panels aléatoires de 30 gènes appariés en fréquence ?

## Résultat
| Cohorte | Patients | P1 observé | Hasard : moyenne (écart-type) | Maximum du hasard | Panels aléatoires au moins aussi hauts | p empirique |
|---|---|---|---|---|---|---|
| SYSUCC 2022 | 1 015 | +0,343 | −0,018 (0,103) | +0,452 | 2 sur 200 | 0,015 |
| TCGA PanCancer 2018 | 534 | +0,034 | −0,090 (0,151) | +0,303 | 11 sur 200 | 0,060 |

p = (nombre + 1) / 201, recalculé depuis les 200 valeurs du fichier.

## Lecture, selon la règle écrite avant
- **SYSUCC (p 0,015, au plus 0,05)** : la différence du panel retenu dépasse celle des panels aléatoires appariés. Le signal n'y est pas une propriété générique des graphes de gènes fréquents.
- **TCGA (p 0,060, au-dessus de 0,05)** : la réplication n'y est **pas distinguable** d'une propriété générique. La règle n'est pas assouplie parce que la valeur est proche du seuil.
- Le verdict enregistré de #414 (2 cohortes sur 2 passent P1) **ne change pas** ; sa lecture est précisée : une cohorte tient contre le hasard de la statistique testée, l'autre non.
- Cohérent avec le hasard voisin P2c de #414 (SYSUCC p 0,005 ; TCGA p 0,18).

## Limites
- 200 panels : le plus petit p possible est 0,005 ; l'incertitude sur un p proche de 0,05 est large (11 sur 200).
- L'appariement porte sur la fréquence de mutation seulement, pas sur la longueur des gènes.
- Deux cohortes d'un seul cancer ; rien sur un autre cancer ; aucun lien montré avec une issue clinique.
- Un seul run, pas de correction pour deux cohortes (lecture descriptive).
