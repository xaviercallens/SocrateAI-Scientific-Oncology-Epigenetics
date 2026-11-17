# Module 6 — Lire un chiffre médical

Rédigé par une IA, non relu. Les chiffres du projet viennent de `README.md`.
Les dix intervalles de l'exercice sont **inventés pour le cours**. Rien ici
n'est un conseil médical.

**Question de départ.** Un article annonce qu'un critère est « fortement »
lié à la survie. Comment savoir si ses propres chiffres l'autorisent à le
dire ?

## Objectifs

Tu sais ce qu'est un critère de substitution ; lire un intervalle de
confiance ; appliquer la règle de l'étude II du projet.

## 1. Critère de substitution

Dans un essai sur un traitement du cancer, ce qui compte pour le patient
est de vivre plus longtemps ou mieux. Mesurer la survie prend des années.
On mesure donc souvent autre chose, plus tôt : la tumeur a-t-elle rétréci,
combien de temps avant qu'elle ne progresse. C'est un **critère de
substitution**. Il n'est utile que si un traitement qui l'améliore améliore
aussi la survie.

Pour le savoir, on rassemble de nombreux essais et on mesure à quel point
l'effet sur le critère prédit l'effet sur la survie. Le résultat est un
nombre entre 0 et 1, noté R² : 0, aucun lien ; 1, lien parfait. L'usage est
de le ranger en catégories :

| R² | Catégorie |
|---|---|
| moins de 0,50 | faible |
| de 0,50 à moins de 0,70 | modéré |
| 0,70 et plus | fort |

## 2. Intervalle de confiance

Un R² calculé sur quinze essais n'est pas le « vrai » R² : avec quinze
autres essais, on aurait trouvé une autre valeur. L'**intervalle de
confiance à 95 %** donne la fourchette des valeurs compatibles avec les
données. Peu d'essais : fourchette large.

Écrire « R² = 0,62 » sans l'intervalle, c'est donner une mesure sans dire
sa précision.

## 3. La règle de l'étude II

On prend l'intervalle que les auteurs publient eux-mêmes, et on demande :
tient-il tout entier dans une seule catégorie ?

- Oui : la catégorie est **déterminée**.
- Non : elle est **indéterminée**. L'article peut bien écrire « modéré »,
  ses données sont aussi compatibles avec une autre catégorie.
- Pas d'intervalle du tout : **non évaluable**.

Exemple : R² = 0,62, intervalle de 0,35 à 0,82. L'intervalle traverse
« faible », « modéré » et « fort ». Indéterminé.

## 4. Ce que le projet a trouvé

Sur 40 articles : 11 déterminés, **29 indéterminés (72 %)**, dont 16
compatibles à la fois avec « faible » et « fort ». Par ailleurs, 38 à 48 %
des articles examinés ne publient aucun intervalle.

L'explication attendue était le nombre d'essais. Elle est fausse : la
médiane est de quinze essais dans les deux groupes. Ce qui compte est la
largeur de l'intervalle et la proximité d'une frontière. Par simulation, un
vrai R² de 0,55 demanderait plus de 500 essais pour être classé, alors
qu'une maladie donnée en compte rarement plus de quelques dizaines.

La conclusion pratique proposée : quand on ne peut pas trancher, publier
l'intervalle et s'abstenir d'écrire la catégorie.

## 5. La réserve, à ne jamais oublier

Les 40 valeurs ont été relevées dans les articles par une IA. **Aucune n'a
été vérifiée par une personne.** Le calcul est juste ; ce sur quoi il porte
ne l'est peut-être pas. La feuille `data/VERIFICATION-SHEET.md` attend
cette vérification : 40 lignes, environ une minute chacune.

C'est un exercice à ta portée : il s'agit de retrouver un nombre dans un
article et de le comparer. Xavier a décidé le 17 novembre 2026 que ta
vérification de dix lignes, recoupée par Henry sur quatre, compte comme la
première vérification humaine du projet. La marche à suivre est dans
[`TP-verification.md`](TP-verification.md).

## Exercices

1. Pourquoi ne mesure-t-on pas toujours directement la survie ?
2. Classe ces dix résultats (déterminé, avec sa catégorie ; indéterminé ;
   non évaluable) :

| N° | R² | Intervalle à 95 % |
|---|---|---|
| 1 | 0,83 | 0,72 – 0,91 |
| 2 | 0,62 | 0,35 – 0,82 |
| 3 | 0,25 | 0,10 – 0,42 |
| 4 | 0,60 | 0,52 – 0,68 |
| 5 | 0,56 | 0,45 – 0,66 |
| 6 | 0,77 | 0,61 – 0,88 |
| 7 | 0,71 | non publié |
| 8 | 0,65 | 0,20 – 0,95 |
| 9 | 0,90 | 0,70 – 0,99 |
| 10 | 0,40 | 0,30 – 0,49 |

3. Combien sont déterminés ? Combien sont compatibles à la fois avec
   « faible » et « fort » ?
4. Le résultat n° 6 est publié avec le mot « fort ». Est-ce faux ? Est-ce
   justifié ?
5. Ouvre `data/VERIFICATION-SHEET.md`. Sans rien vérifier encore, décris
   dans le carnet ce qu'il faudrait faire pour la première ligne.

## Corrigé

1. Il faudrait attendre des années et beaucoup plus de patients.
2. 1 : fort, déterminé. 2 : indéterminé. 3 : faible, déterminé. 4 : modéré,
   déterminé. 5 : indéterminé (faible ou modéré). 6 : indéterminé (modéré
   ou fort). 7 : non évaluable. 8 : indéterminé. 9 : fort, déterminé (0,70
   appartient à « fort »). 10 : faible, déterminé.
3. Cinq déterminés (1, 3, 4, 9, 10). Deux compatibles avec faible et fort
   (2 et 8).
4. Pas faux : 0,77 est dans « fort ». Pas justifié : l'intervalle descend à
   0,61, dans « modéré ». Les données ne tranchent pas.
5. Pas de corrigé.
