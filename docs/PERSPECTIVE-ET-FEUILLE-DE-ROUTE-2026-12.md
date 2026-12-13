# Recul après trois semaines, et feuille de route pour l'ère des modèles plus capables (décembre 2026)

*Rédigé le 2026-12-12 par un modèle de langage (Claude), à la demande du propriétaire (Xavier Callens, Socrate AI Lab, que le propriétaire décrit comme une association indépendante). Non relu par un humain. Recherche uniquement : aucune recommandation diagnostique ou thérapeutique. Les chiffres renvoient à des fichiers du dépôt. **Les sections 3 à 6 sont des propositions et des paris : rien n'y est mesuré, et rien n'y est promis.***

## 1. Ce que trois semaines ont réellement produit
**Une boucle qui tourne de bout en bout**, plus que des résultats : écrire la règle, figer le code par son empreinte, lancer une fois, analyser une fois, comparer au hasard, publier l'échec comme la réussite, puis écrire la suite. Elle a survécu à des redémarrages de machine, à un calcul bloqué (diagnostiqué, corrigé par amendement, relancé), et à mes propres erreurs (corrigées par écrit).

**Des résultats petits, datés, comparables entre eux :**

| Volet | Ce qui tient | Ce qui ne tient pas |
|---|---|---|
| CellGemma (effet d'un gène éteint) | information propre au gène dans K562, HepG2, Jurkat (jusqu'à +0,047 contre un autre gène); mélange avec l'observé +0,007 à +0,009 | cellules CD4+ primaires (pas mieux que le hasard); iPSC (mieux que le hasard, sous la moyenne observée) |
| OrgaCell (coupes de tissu) | signatures **mesurées** utiles (foie) | signatures **prédites** : aucun signal dans le tissu |
| OrgaGemma (métastases) | v4 +0,042 et v5 +0,029 d'AUROC, patients tenus à l'écart | v3; et une partie des gains tient à la taille du panel |
| Topologie (D234) | indice colorectal répliqué dans deux cohortes | dans TCGA, panel indistinct de panels aléatoires (p 0,18) |
| Statistique et modèle dual (E26) | le modèle statistique confirme le modèle cellulaire (0,7956 et 0,7935) | le dual n'améliore ni l'un ni l'autre |

**La leçon de fond.** Aujourd'hui, la connaissance du modèle est **réelle mais plus faible qu'une moyenne observée** dès qu'on sort des cellules qu'il a probablement vues. Ce n'est pas un verdict sur l'approche : c'est une mesure du point de départ, prise proprement.

## 2. Pourquoi un résultat faible a de la valeur : il fixe un point sur une courbe
Un gain de +0,007 n'a pas d'usage. Mais **le test qui l'a produit** en a un : données figées par empreinte, découpage figé, règle écrite, contrôle de hasard. Ce test peut être rejoué, inchangé, sur le prochain modèle. Chaque test enregistré devient ainsi une **case d'un banc d'essai figé**, et chaque résultat faible le premier point d'une courbe de progrès.

| Résultat d'aujourd'hui | Ce qu'il deviendrait avec un meilleur modèle ou plus de données | À garder dès maintenant |
|---|---|---|
| CD4+ : pas mieux que le hasard | le test le plus exigeant du banc : le jour où il passe, le modèle sait quelque chose des cellules primaires | données, découpage et règle figés (fait) |
| iPSC : mieux que le hasard, sous l'observé | mesure directe de l'écart restant entre « savoir » et « être utile » | idem, plus les décodages bruts |
| 3 contextes valent +0,003 de plus (exploratoire) | une recette d'usage qui se transpose à tout modèle conditionné | le test en cours (#411) |
| signatures prédites sans signal dans le tissu | l'écart que les modèles suivants doivent fermer; c'est le vrai test d'utilité | les coupes, les règles, les copies de hasard |
| réplication colorectale fragile dans TCGA | à relire sur d'autres cancers; si elle ne tient que là où le panel est banal, la piste se ferme proprement | le hasard par panels aléatoires (en cours, #416) |

## 3. De meilleurs protocoles (version 2 proposée)
Chaque point vient d'un défaut observé, pas d'un principe abstrait.
1. **Banc d'essai figé, indépendant du modèle.** Un registre (`protocol/BENCH-REGISTRY`, à créer) : une ligne par test, avec empreintes des données, découpage, règle, commande, et la valeur obtenue par chaque modèle passé. Rejouer le banc sur un nouveau modèle devient une commande, pas un projet.
2. **Trois comparaisons obligatoires, toujours les mêmes** : contre le hasard apparié, contre le mauvais objet (spécificité), contre une base sans modèle (par exemple le texte seul : la sonde latente a montré qu'elle atteint déjà 0,094). Un résultat sans les trois ne se lit pas.
3. **Puissance avant le run** : le test CD4+ a été lancé sans savoir quel gain il pouvait détecter. La règle P0 du dépôt (simulation de la puissance) doit s'appliquer aussi aux tests GPU.
4. **Registre du « vu ou non vu »** : pour chaque jeu, date de dépôt public contre date de sortie du modèle, et mention des jeux d'entraînement déclarés. « Non vu par nous » n'est pas « non vu par le modèle ».
5. **Arrêt séquentiel écrit d'avance** : regarder à un tiers et aux deux tiers avec un seuil corrigé permettrait d'arrêter tôt un test clairement nul et d'économiser des heures de GPU. À enregistrer avant, jamais décidé en cours de route.
6. **Usage sous garde** : n'utiliser le modèle que là où une moitié de validation montre qu'il aide (poids nul sinon). C'est la forme honnête de « une connaissance faible vaut mieux que rien ».
7. **Le hasard de la statistique testée, par défaut** : pour tout résultat sur un panel de gènes, tirer des panels aléatoires appariés sur la quantité même que l'on teste.
8. **Chercher avant d'écrire « non calculé »** (erreur faite et corrigée le 2026-12-12).

## 4. Capturer les données pour l'ère qui vient
Le coût d'un run est payé une fois; ce qu'on en garde décide de ce qu'on pourra en tirer plus tard.
- **Garder tout ce qu'un run produit**, pas seulement son verdict : les textes bruts décodés, les invites et les graines, les gains par gène, les cellules de contrôle, et désormais les **représentations internes** (états cachés) : elles sont la matière des approches par espace latent, et coûtent presque rien à extraire en même temps.
- **Un schéma unique par enregistrement** : identifiant du test, empreinte du code, empreinte des données, modèle et version, précision numérique, date, résultat, contrôles. Le graphe (`ontology/`) porte déjà les cohortes, populations et liens de réplication; il lui manque les modèles et leurs versions.
- **Des données que nous n'avons pas et qui changeraient l'échelle**, par ordre de faisabilité : (a) perturbations dans des cellules primaires et des organoïdes, avec de vrais contrôles; (b) coupes de tissu appariées à des perturbations; (c) cohortes avec suivi pour relier un score GPU au modèle statistique; (d) mesures ex vivo d'un laboratoire partenaire (`docs/PROPOSITION-CARNET-ET-EX-VIVO.md`). Aucune n'est acquise.
- **Ouvert par défaut, sans données de tiers** : fichiers dérivés, scripts, protocoles et résultats dans le lac de données public; jamais de matrice brute d'autrui ni de donnée personnelle.

## 5. Projection : ce qui compterait comme un progrès, dit en nombres
Des attentes réfutables, pour que le futur puisse nous donner tort.
- **Prochaine version du modèle, même banc** : le mélange passe-t-il au-dessus de zéro sur iPSC et CD4+ (intervalle au-dessus de 0) ? Aujourd'hui : −0,009 et −0,007.
- **Utilité dans le tissu** : les signatures prédites atteignent-elles une part mesurable de l'avance des signatures mesurées ? Aujourd'hui : 4,4 % dans le foie, non distinguable du hasard.
- **Espace latent** : la géométrie interne prédit-elle la similarité des effets au-delà du texte seul (0,094) ? Premier test armé (#417).
- **Couplage haut-bas** : un paramètre du modèle cellulaire fixé de l'extérieur fait-il apparaître, dans le modèle dual, un écart que E26 ne voyait pas ?
- **Machine plus grande** : la fidélité 16 bits contre la référence n'a jamais atteint 0,95 sur le T4 (0,359); une carte plus grande lèverait cette réserve, qui pèse sur tous les résultats CellGemma.

**Ce qui ne changera pas avec la puissance** : une règle écrite avant, un seul run, un contrôle de hasard, et l'échec publié. Plus les modèles seront capables, plus il sera facile de se tromper de manière convaincante; la rigueur prend de la valeur, elle n'en perd pas.

## 6. Trois dépôts, trois rôles
| Dépôt | Ce qui y va | Exemples |
|---|---|---|
| `SocrateAI-Scientific-Oncology-Epigenetics` (privé) | tout ce qui touche au cancer : modèles, cohortes, résultats, protocoles des tests, mémos | CellGemma sur lignées, OrgaGemma, D234, E26, `ontology/` |
| `SocrateAI-Scientific-OrganonBiosymbolicum` (public) | la **méthode**, réutilisable hors oncologie : protocole, banc d'essai, règles anti-fuites, outils génériques | additif de protocole de décembre 2026, sonde de similarité générique |
| `SocrateAI-Scientific-Genetic` (public) | la **biologie formelle** : énoncés mathématiques vérifiés par Lean sur des objets biologiques généraux | interrupteur épigénétique (bistabilité, seuil, nécessité) |

Règle de partage : un fichier va là où son énoncé reste vrai sans le mot « cancer ». Rien de privé (mémos, noms de personnes, données de tiers) ne sort du dépôt privé.

## 7. Limites de ce document
Écrit par le modèle qui a fait le travail : il n'est pas un regard extérieur. Les sections 3 à 6 sont des paris raisonnés, pas des résultats. La projection suppose que des modèles et des données meilleurs existeront et nous seront accessibles; ni l'un ni l'autre n'est garanti.
