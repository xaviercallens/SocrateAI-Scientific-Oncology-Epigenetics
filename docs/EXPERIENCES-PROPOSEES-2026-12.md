# Expériences proposées : GPU, graphe, navigation latente, solveurs (décembre 2026)

*Rédigé le 2026-12-12 par un modèle de langage (Claude), à la demande du propriétaire (Xavier Callens, Socrate AI Lab, association loi 1901 indépendante). Non relu par un humain. Recherche uniquement. **Ce sont des propositions : aucune n'est lancée, sauf S1 qui est faite.** Chacune demande une règle écrite et enregistrée avant son run, et un choix du propriétaire.*

## Règles communes
- Une règle de réussite écrite avant ; un run ; une analyse.
- Trois comparaisons : hasard apparié, mauvais objet, base sans modèle (texte seul).
- Un gain faible compte si son intervalle est au-dessus de zéro ; un échec est publié.

## 1. GPU
| N° | Question | Plan | Coût sur le T4 | Dépend de |
|---|---|---|---|---|
| G1 | Peut-on constituer une base de représentations pour tous les gènes du banc ? | extraire les états cachés (deux couches) pour toutes les cibles des cinq contextes déjà testés ; capture de données, aucun résultat lu | 1 à 2 h | fin de la sonde latente |
| G2 | Le cas le plus dur passe-t-il avec la meilleure recette ? | CD4+ primaires, 3 contextes, poids choisi sur une moitié de validation (nul permis) | environ 9 h | résultat du test iPSC à 3 contextes |
| G3 | La limite de 700 jetons nuit-elle ? (93 % des décodages la touchent) | 60 gènes Jurkat, limite doublée, même graine ; comparer le gain par gène | environ 5 h | rien |
| G4 | Le hasard de décodage masque-t-il le signal ? | 5 décodages par gène au lieu de 3 sur 60 gènes ; mesurer la variance entre décodages | environ 4 h | rien |

## 2. Navigation dans l'espace latent (CPU, une fois G1 fait)
| N° | Question | Plan | Règle esquissée |
|---|---|---|---|
| L1 | Les voisins latents d'un gène ont-ils des effets mesurés proches ? | prédire l'effet d'un gène tenu à l'écart par la moyenne des effets de ses k voisins latents | gain contre la moyenne de tous les gènes ; contre des voisins tirés au hasard ; contre les voisins du texte seul |
| L2 | Existe-t-il une direction latente par voie biologique ? | sonde linéaire : appartenance à une voie connue, gènes de test tenus à l'écart | AUROC contre le texte seul et contre des étiquettes permutées |
| L3 | Le voisinage dit-il où faire confiance au modèle ? | poids du mélange par gène selon la densité de voisins mesurés, choisi en validation | gain contre le poids unique |
| L4 | Un déplacement dans l'espace latent prédit-il un changement d'effet ? | pour des paires de gènes d'un même complexe, comparer différence latente et différence d'effet | corrélation contre paires appariées au hasard |

L1 est le plus direct : pas de génération, quelques minutes de CPU, et il teste exactement l'idée du modèle comme base de connaissance.

## 3. Graphe et topologie
| N° | Question | Plan | Coût |
|---|---|---|---|
| H1 | Le graphe de co-mutation et l'espace latent désignent-ils les mêmes voisins ? | recouvrement des k plus proches voisins dans les deux ; hasard par permutation qui conserve les degrés | CPU, minutes (après G1) |
| H2 | L'indice colorectal existe-t-il dans un autre cancer ? | P1 sur un troisième cancer, avec panels aléatoires appariés sur la fréquence **et** la longueur des gènes, dans le même run | CPU, environ 1,5 h par cohorte |
| H3 | La courbure apporte-t-elle quelque chose au-delà du degré ? | même statistique, arêtes choisies par degré seul comme base | CPU, 1 h |
| H4 | Le graphe de connaissance sait-il ce qui a été rejoué ? | y ajouter modèles, versions et cases du banc (pas une expérience) | écriture |

## 4. Solveurs et dynamique
| N° | Question | Plan | État |
|---|---|---|---|
| S1 | Pourquoi le solveur échouait-il à tolérance serrée ? | diagnostic par neuf réglages, lecture du code du solveur | **fait** : le mode de sortie raccourcit le pas à chaque temps de sortie ; avec interpolation la simulation passe à 1e-10, en dix fois moins de pas, et arrive à 6e-17 et 2,5e-14 des deux états prouvés |
| S2 | Le solveur donne-t-il la même réponse qu'un intégrateur indépendant ? | comparer aux mêmes temps de sortie ; puis une borne d'erreur calculée, avec son lemme prouvé en Lean | à faire |
| S3 | Combien de temps la mémoire tient-elle quand l'enzyme baisse ? | partir de l'état méthylé, abaisser θ à un instant donné, mesurer le temps de bascule en fonction de θ | à faire ; c'est la première grandeur dynamique qu'une expérience pourrait mesurer |
| S4 | Que devient l'interrupteur dans un tissu ? | N cellules couplées sur un graphe de voisinage, invariants vérifiés par cellule | à faire ; vérifier d'abord que le solveur gère les grands systèmes creux |
| S5 | Corriger le solveur lui-même | proposer au dépôt rusty-SUNDIALS que le mode normal interpole au lieu de raccourcir le pas | sur décision du propriétaire (autre dépôt) |

## 5. Ordre recommandé
1. **Cette nuit sur la GPU, après la sonde latente : G1** (une à deux heures). C'est une capture de données sans lecture de résultat ; elle rend possibles L1 à L4 et H1 sur CPU.
2. **Ensuite sur CPU : L1**, enregistré avant, puis H1.
3. **En parallèle sur CPU : S3** (pure simulation) et H2.
4. **G2** seulement si le test iPSC à 3 contextes est positif ; sinon G3, qui cherche une cause technique.

La fenêtre GPU actuelle se termine vers 06:40 UTC le 2026-12-13 ; G2 ne tient pas dedans avec G1.

## 6. Ce qui peut mal tourner
- G1 : les représentations peuvent n'apporter rien au-delà du texte ; la sonde en cours le dira en premier.
- L1 à L4 : plusieurs tests sur les mêmes représentations ; corriger pour la multiplicité ou n'en désigner qu'un comme principal.
- H2 : un troisième cancer peut échouer ; ce serait un résultat.
- S3, S4 : des constantes non réalistes donnent des temps sans unité biologique ; seule la forme de la courbe se compare.
