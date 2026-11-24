# Données conservées pour reproduire les tests

*23 novembre 2026. Décision du propriétaire (Xavier Callens) : les données téléchargées sont **conservées**,
pour pouvoir reproduire les tests et en tirer d'autres modèles ou améliorations. Note rédigée par un
modèle de langage (Claude) ; non relue par une personne. Aucune affirmation clinique.*

## Où et combien

Les données sont sur le disque de données du propriétaire (`/mnt/data/xdev-cache/elenchus-geo/`, environ
11 Go au total), **hors du dépôt** : le dépôt est public et la plupart des fichiers n'ont pas de licence de
redistribution claire. Rien ici n'est copié dans le dépôt.

| Dossier | Contenu | Tests concernés | Taille |
|---|---|---|---|
| `nhanes` | fichiers NHANES (numérations, questionnaires, mortalité liée, méthylation) | tests NHANES (dont E42, E43) | 692 Mo |
| `nhanes_e44` | PFAS, anticorps de la rubéole et de l'hépatite B | E44 | 3,6 Mo |
| `nhanes_e45` | questionnaire de dépression PHQ-9 (DPQ_D à DPQ_H) | E45 | 2,5 Mo |
| `mr_e46` | statistiques GWAS libres (CC0) : 4 d'exposition, 9 de résultats cancer | E46 | 5,9 Go |
| `ispy2` | essai I-SPY2 | E32 ; E41 (préparé, non lancé, non lu) | 48 Mo |
| `e38` | tableau recopié des SIR de greffés | E38 | 28 Ko |
| autres (`tissue`, `setd2`, `edc`, `encode`, `comut`, `rna`, `clones`, `tomasetti`, `lit25`, `crossreactive`, fichiers `GSE…`) | données de tests antérieurs | voir le pré-enregistrement de chaque test | ~4,5 Go |

Le nom de chaque dossier ne dit pas tout : l'adresse d'origine, la taille et l'empreinte de chaque
fichier sont dans le `README.txt` du dossier (présent pour `mr_e46`, `nhanes_e44`, `nhanes_e45`) ou
dans le pré-enregistrement du test (pour les autres).

## Ce qu'il faut savoir avant de reproduire

1. **Empreintes à comparer.** Un fichier retéléchargé doit avoir la même empreinte que celle notée ; si
   la source a changé, le résultat peut changer, et il faut le dire.
2. **Ne pas lire les données d'un test non lancé** (E41 : I-SPY2) avant décision explicite : elles sont
   gardées vierges pour cette raison (règle P0).
3. **Le tableau d'E38** a été recopié à la main depuis des articles ; ses droits de réutilisation ne sont
   pas établis, et il n'est pas dans le dépôt. Son empreinte est citée dans le pré-enregistrement d'E38.
4. **Licences** : les fichiers du catalogue GWAS d'E46 sont indiqués CC0 par le catalogue ; les autres
   ont leurs propres conditions, à relire avant tout partage. Ne pas redistribuer ces fichiers.
5. **Un seul lancement** : pour reproduire un test, travailler sur une copie du dépôt, journal retiré
   (voir `docs/TRANSCRIPTS-ET-REPRODUCTIBILITE.md`).
6. **Espace** : le disque système est presque plein ; garder les données et les copies de travail sur
   le disque de données.

## Pour d'autres modèles ou améliorations

Les propositions suivantes réutilisent ces données sans nouveau téléchargement (voir aussi
`docs/PROPOSITIONS-MODELES.md`) :

- **Chaîne complète M → R → D sur données réelles** (reprise d'E26 avec l'immunité dans le décalage) :
  utile seulement si une mesure de l'immunité a un effet : E42 (queue basse des lymphocytes) en est une.
- **M avec la croissance mesurée** au lieu d'ajustée (E22) : tous les journaux sont déjà là.
- **Paquet** : ajouter à M l'effet d'entrée et la fragilité d'E15 ; donner à S le terme de R comme
  décalage fixe (comparaison équitable). La version 1.2.0 du paquet propage l'intervalle de Γ jusqu'aux
  prédictions et inscrit les 36 SIR par organe (statut « non testé »).
- **Randomisation mendélienne** : les fichiers d'exposition d'E46 permettent d'autres facteurs ou d'autres
  cancers sous la même règle P0, avec de nouveaux fichiers de résultats seulement si nécessaire.
