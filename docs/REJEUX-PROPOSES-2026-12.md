# Rejeux proposés : vérifier notre approche sur des articles récents (décembre 2026)

*Rédigé le 2026-12-12 par un modèle de langage (Claude), à la demande du propriétaire. Non relu par un humain. Recherche uniquement. **Propositions : aucune n'est lancée.** Chacune demande un protocole et un script validés par commit avant la lecture d'une valeur.*

## Ce que le premier rejeu a appris
Le rejeu de Birla et al. (PNAS 2026, `#427`) a séparé un énoncé qui tient (cinq gènes, p 0,0001 contre des gènes appariés) d'un énoncé formulé trop fort (ARNm de MR1 « non affecté », en fait −27 %). Il a aussi montré une limite de notre propre test : plus faible que celui des auteurs. Les rejeux suivants en tirent trois règles : **un énoncé nommé, un jeu public précis, un test au moins aussi puissant que celui du papier**.

## Rejeux, du plus prêt au plus lourd
| N° | Rejeu | Données | Faisabilité vérifiée aujourd'hui | Coût | Ce que ça apporte |
|---|---|---|---|---|---|
| RP1 | **Binomial négatif sur GSE320009** : la figure 4 de Birla (gènes différentiels, E. faecalis + 5-A-RU contre 5-A-RU) se reproduit-elle avec un test de même puissance que le leur ? | matrice déjà téléchargée (sha `c71c5c6b…`) | oui ; ni R ni `pydeseq2` ni `statsmodels` dans l'environnement : à installer dans un environnement de travail | quelques minutes de CPU | tranche la limite de `#427` : test faible ou comparaison différente |
| RP2 | **Part de cellules MAIT chez répondeurs et non-répondeurs, sans le patient MD01-005** : l'écart 16,7 % contre 0,6 % survit-il ? | Caushi et al., Nature 2021 : GEO **GSE173351** (SuperSeries, archive de 4,3 Go) | accession confirmée ; **à vérifier** : les étiquettes de réponse par patient, une définition de cellule MAIT fixée d'avance (par exemple TRAV1-2 avec marqueurs), la matrice scRNA elle-même (les fichiers listés semblent liés aux tests d'antigène, sans fichier TCR repéré dans la liste) | 4,3 Go, heures | seul moyen de tester la revendication clinique sans nouvelle expérience |
| RP3 | **Rejouer les cinq gènes dans une autre lignée** : l'effet E. faecalis tient-il hors U266 ? | à chercher : RNA-seq public de cellules THP1 ou cellules dendritiques avec Enterococcus | non vérifié | inconnu | généralité de P2 |
| RP4 | **Un autre article récent d'oncologie à données publiques** | critère : un énoncé nommé, une accession GEO ou cBioPortal, moins de 2 Go, test faisable en moins d'une heure | à lancer : balayage de PubMed (`[2026]`, « GEO accession », oncologie) | une heure de recherche | tester la méthode sur un second article, sinon on a un seul point |
| RP5 | **Nos propres revendications, rejouées par la même méthode** (par exemple D234 sur un troisième cancer) | cBioPortal | oui, déjà prévu (instruction 12-5) | 1,5 h par cohorte | symétrie : appliquer à nous ce que nous appliquons aux autres |

## Ordre recommandé
1. **RP1** (minutes, matrice déjà là).
2. **RP4** : trouver un deuxième article ; c'est lui qui dira si la méthode se généralise.
3. **RP2** seulement après avoir vérifié étiquettes et matrice ; sinon le déclarer non faisable plutôt que de le bricoler.
4. **RP5** en parallèle sur CPU.

## Critères d'un bon article à rejouer
- un énoncé quantitatif nommé, déposé avec ses données ;
- un contrôle de hasard possible (panel de gènes, permutation d'étiquettes) ;
- un communiqué de presse qui dépasse le papier : c'est là que l'écart est le plus informatif ;
- jamais un article dont la revendication est un conseil de santé : nous ne rejouons que des mesures.

## Ce qui peut mal tourner
Rejouer sur les données des auteurs ne détecte pas ce que les données ne contiennent pas (biais d'échantillonnage, souches non isolées). Un test plus faible que celui du papier produit des « non confirmé » qui ne sont pas des réfutations (instruction 12-10). Une confirmation prouve que le papier est cohérent avec ses données, pas qu'il est vrai du vivant.
