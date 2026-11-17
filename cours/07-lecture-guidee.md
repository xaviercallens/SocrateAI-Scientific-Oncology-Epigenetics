# Module 7 — Lire un article de recherche

Rédigé par une IA, non relu.

**Question de départ.** L'IA a classé des articles d'après leur seul
résumé. Que trouve-t-on quand une personne lit l'article ?

## Objectifs

Tu sais parcourir un article sans t'y perdre ; distinguer ce qui est
démontré, simulé, mesuré ou supposé ; rédiger une fiche de lecture.

## 1. Lire en trois passes

1. **Cinq minutes.** Titre, résumé, figures et leurs légendes, dernière
   phrase de la conclusion. Question : de quoi parle l'article, et que
   prétend-il ?
2. **Une demi-heure.** Introduction et discussion. Question : sur quoi
   repose la prétention ?
3. **Le temps qu'il faut.** Méthodes et résultats, seulement pour la partie
   qui t'intéresse. Question : est-ce que je le crois ?

Tu n'as pas à tout comprendre. Note ce que tu ne comprends pas : c'est une
information utile.

## 2. Quatre sortes d'affirmations

| Sorte | Comment on la reconnaît | Exemple |
|---|---|---|
| **Mesuré** | une expérience, des données | « la marque augmente pendant le froid » |
| **Simulé** | un programme tire au hasard et on observe | « le modèle donne deux états » |
| **Démontré** | un calcul exact ou un théorème, valable sans ordinateur | « il y a bistabilité si et seulement si a > 12 » |
| **Supposé** | « nous proposons », « pourrait », « suggère » | « ce mécanisme est sans doute général » |

Les résumés mélangent souvent les quatre. C'est pourquoi le classement de
l'IA est provisoire.

## 3. Par où commencer

Un article accessible, en biologie, pour s'entraîner :

- Angel, Song, Dean, Howard (2011), *Nature*, « A Polycomb-based switch
  underlying quantitative epigenetic memory »,
  [10.1038/nature10241](https://doi.org/10.1038/nature10241). La mémoire de
  l'hiver chez une plante. Tu y retrouveras les modules 2 et 4.

Puis, si tu veux aider au choix du modèle, un de ceux-ci (liste complète
dans `docs/ETUDE-BIOLOGIQUE-G1.md`, section 6) :

- Dodd, Micheelsen, Sneppen, Thon (2007), *Cell*,
  [10.1016/j.cell.2007.02.053](https://doi.org/10.1016/j.cell.2007.02.053).
  L'article fondateur. Plus facile que les suivants.
- Berry, Dean, Howard (2017), *Cell Systems* : transcription contre PRC2.
- Utsey et Keener (2020), *Bull Math Biol*,
  [10.1007/s11538-020-00765-4](https://doi.org/10.1007/s11538-020-00765-4) :
  méthylation de l'ADN. Mathématiques plus présentes.

Les articles très mathématiques (arXiv 2405.10184, *Physical Review E*) ne
sont pas pour un premier essai. Tu peux les ouvrir pour voir à quoi
ressemble un théorème, sans chercher à le juger.

Si un article n'est pas accessible librement, demande à Xavier ou à la
bibliothèque de ton université. N'utilise pas de site pirate.

## 4. La fiche de lecture

Recopie ce modèle dans le carnet et remplis-le.

    Article : (auteurs, année, revue, DOI)
    Lu : résumé seul / figures / en entier
    Date et nom :

    1. Question posée par les auteurs, en une phrase.
    2. Système biologique (organisme, gène, marque).
    3. Ce qui est mesuré. Ce qui est simulé. Ce qui est démontré.
    4. Le modèle : quelles variables ? Aléatoire ou non ?
    5. La bistabilité est-elle : démontrée / simulée / je ne sais pas ?
       Phrase ou figure qui le montre :
    6. Lien avec le cancer : dit par les auteurs / supposé par nous / aucun.
    7. Ce que je n'ai pas compris.
    8. Le résumé rendait-il bien compte de l'article ? Sinon, en quoi ?

La ligne 5 est celle qui sert au choix du modèle. La ligne 8 mesure la
fiabilité des lectures faites par l'IA : si le résumé trompe, le classement
de `results/g1_prior_art_screen.md` est à revoir.

## 5. Et ensuite

Tes fiches sont inscrites au dépôt avec ton nom et la mention
« étudiante ». Xavier et Henry en discutent avec toi. Si ta lecture
contredit le classement de l'IA, une personne qualifiée relit l'article
avant que le verdict ne change : ce n'est pas un doute sur ta lecture,
c'est la même règle que pour tout le monde dans ce projet, IA comprise.

## Exercices

1. Dans le résumé d'Angel et al. (reproduit dans
   `results/g1_prior_art_screen.md` par extraits, ou sur la page de
   l'article), trouve une affirmation mesurée, une simulée, une supposée.
2. Fais la première passe sur l'article d'Angel et al. et remplis les
   lignes 1, 2 et 8 de la fiche.
3. **Le travail de ce module.** Une fiche complète sur un article de ton
   choix dans la liste.

## Corrigé de l'exercice 1

Mesuré : la marque H3K27me3 augmente progressivement pendant le froid dans
une petite région du gène. Simulé : « les simulations numériques
prédisent » que cette région peut faire basculer l'état du gène. Supposé :
le mécanisme « est probablement d'une portée générale ».
