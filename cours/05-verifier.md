# Module 5 — Comment on se trompe, et comment on le voit

Rédigé par une IA, non relu. Les chiffres viennent du dépôt
(`README.md`, `results/`, `program/CLAIMS.psv`).

**Question de départ.** Ce projet a surtout trouvé des erreurs, dont les
siennes. Qu'est-ce que cela apprend sur la manière de faire de la science ?

## Objectifs

Tu sais expliquer : hypothèse réfutable ; témoin positif et témoin négatif ;
pré-enregistrement ; pourquoi celui qui produit un résultat ne doit pas
être celui qui le contrôle.

## 1. Quatre règles

**Écrire avant de regarder.** Avant un test, on note ce qu'on attend et quel
résultat nous donnerait tort. Le texte est daté et enregistré. Sans cela,
on trouve toujours après coup une lecture qui arrange.

**Contrôler l'outil avant de lire le résultat.** Un **témoin positif** est
un cas où l'effet existe à coup sûr : l'outil doit le voir. Un **témoin
négatif** est un cas où il n'y a rien : l'outil ne doit rien voir. Tu
connais cela en travaux pratiques : le tube sans enzyme, le tube avec une
enzyme connue. Si un témoin échoue, l'expérience ne dit rien, quel que soit
le résultat principal.

**Faire examiner par un autre.** Celui qui a produit un résultat est le
plus mal placé pour y trouver l'erreur.

**Publier les échecs.** Un résultat négatif bien établi évite à d'autres de
refaire le chemin.

## 2. Cinq erreurs du projet, et ce qui les a révélées

**A. L'avantage qui venait du simulateur.** Une première version annonçait
qu'une méthode de topologie détectait un effet bien plus fin qu'une méthode
simple. En testant sur des données simulées **sans aucun effet**, l'outil
en « détectait » dans 43 % des cas. Deux explications ont été écartées ; la
troisième était la bonne : le simulateur fabriquait deux groupes différents
par construction. *Ce qui l'a révélé : un témoin négatif.*

**B. Le classement inversé dû au hasard.** Un article classait trois
sous-groupes dans un ordre, et dans l'ordre inverse avec une autre mesure.
Trouvaille séduisante. En simulant la situation réelle, cette inversion
complète apparaît par simple hasard dans 12,5 à 13,3 % des tirages. Elle a
été retirée. *Ce qui l'a révélé : demander « à quelle fréquence le hasard
seul produit-il cela ? »*

**C. La recherche automatique qui trouve toujours quelque chose.** Une
boucle de recherche d'hypothèses a été lancée sur des données sans signal :
elle dépassait le seuil habituel de « significativité » dans 38 % des
essais, au lieu d'environ 5 %. Et sur un jeu de données où un effet connu
avait été placé, elle ne le retrouvait que dans 36 % des cas, alors que
50 % étaient exigés. Verdict : outil non informatif. *Ce qui l'a révélé :
les deux témoins.*

**D. La preuve « complète » qui ne passait pas.** Le dépôt annonçait une
démonstration vérifiée par le logiciel Lean, « sans rien admettre ». Elle
n'avait jamais été soumise au logiciel sur cette machine. Soumise, elle
échouait : six erreurs dans quatre théorèmes. Quatre démonstrations ont été
réécrites sans toucher aux énoncés, et les 21 théorèmes passent désormais.
*Ce qui l'a révélé : exécuter la vérification au lieu de croire
l'étiquette.*

**E. La recherche qui ne voit pas l'article fondateur.** Pour savoir si un
modèle avait déjà été analysé, des requêtes ont été fixées à l'avance. Pour
la méthylation de l'ADN, elles n'ont pas retrouvé l'article que tout le
monde cite. Conclusion enregistrée : « sans conclusion », recherche à
refaire. *Ce qui l'a révélé : un témoin positif, encore.*

## 3. Ce que le projet a établi malgré tout

- Sur 40 articles évaluant un critère de substitution en cancérologie,
  29 publient un intervalle trop large pour décider de la catégorie qu'ils
  annoncent (module 6). Réserve : aucune des 40 valeurs n'a été vérifiée
  par une personne.
- 21 théorèmes de géométrie vérifiés par Lean.
- Un logiciel de calcul reconnu peut dépasser de 169 fois la précision
  qu'on lui demande, sur un problème de référence.

## 4. Le rôle de l'IA, et le tien

Presque tous les textes, les calculs et les lectures d'articles du dépôt
ont été produits par une IA. Elle lit vite et se trompe avec assurance : le
module 3 contient des faits qu'elle a écrits de mémoire. La règle du projet
est donc de ne rien dire « relu » tant qu'une personne nommée ne l'a pas
relu. Chaque entrée que tu signes dans le carnet est une lecture humaine de
plus.

## Exercices

1. En TP de biologie, tu doses une enzyme. Décris un témoin positif et un
   témoin négatif.
2. Dans l'erreur C, pourquoi 38 % est-il alarmant alors que l'outil
   « trouve des choses » ?
3. Dans l'erreur D, pourquoi a-t-on interdit de modifier les énoncés des
   théorèmes pendant la réparation ?
4. Un ami te dit : « mon test a détecté un effet, donc il existe ». Quelles
   deux questions lui poses-tu ?
5. **Le travail de ce module.** Choisis une des cinq erreurs. Retrouve dans
   le dépôt le fichier qui la documente (indices : `README.md`,
   `results/lean_gate_log.txt`, `results/g1_prior_art_screen.md`). Explique
   en dix lignes, avec tes mots, l'erreur, comment elle a été vue, et ce
   que tu aurais vérifié en plus. Note-le dans le carnet.

## Corrigé

1. Positif : un échantillon contenant une quantité connue d'enzyme.
   Négatif : le même tube sans enzyme, ou avec l'enzyme dénaturée.
2. Sur des données sans signal, un bon outil ne doit s'alarmer que rarement
   (environ 5 % avec le seuil usuel). À 38 %, ses alarmes ne veulent rien
   dire.
3. Parce qu'il est facile de « réparer » une preuve en affaiblissant ce
   qu'elle prouve. Énoncés gelés : on prouve la même chose, ou rien.
4. Ton test voit-il un effet quand il y en a un (témoin positif) ? Se
   tait-il quand il n'y en a pas (témoin négatif) ?
5. Pas de corrigé.
