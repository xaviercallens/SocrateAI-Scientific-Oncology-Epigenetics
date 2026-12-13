# Mémo à Henry Maurin et Aurélia Callens — modèle et envois

Mémo court, envoyé à chaque étape du programme. Rédigé par un modèle de
langage (Claude, Anthropic) sous la direction de X. Callens. Recopier le
modèle, remplir les cinq rubriques, ne rien ajouter qui ne figure pas dans le
dépôt.

Destinataire : Dr Henry Maurin (relecture médicale).
Copie : Aurélia Callens (étudiante en biologie ; elle apprend avec le
projet, parcours dans `cours/`).

---

## Modèle à réutiliser

**Objet :** Programme oncologie et épigénétique — point du [DATE]

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
[Deux ou trois lignes. Un fait par ligne, avec le fichier du dépôt.]

**2. Ce que cela établit, et ce que cela n'établit pas**
[Le verdict tel qu'il a été fixé d'avance, y compris s'il est négatif ou
« insuffisant ». Niveau de preuve : A vérifié par le noyau Lean, C calculé et
audité, L cité, X non vérifié.]

**3. Ce qui t'est demandé**
[Une seule demande, avec le temps estimé. Sinon : « Rien cette fois, pour
information. »]

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Les textes, le code et les lectures sont produits par une IA ; aucun n'est
présenté comme relu par toi tant que tu ne l'as pas relu.
[Ajouter les limites propres à l'étape.]

**5. Prochaine étape**
[Une ligne.]

Bien à toi,
Xavier

---

## Premier envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Le dépôt a été rechargé et quatre résultats ont été recalculés : les sorties
  sont identiques aux journaux enregistrés (`program/CLAIMS.psv`, lignes C-001
  à C-004).
- Un manifeste, un objectif et une boucle de travail ont été rédigés
  (`MANIFESTO.md`, `program/GOAL.md`, `program/LOOP.md`).
- Un registre des affirmations, avec un contrôle automatique qui rejette les
  registres fautifs, a été ajouté (`sim/check_ledger.py`).

**2. Ce que cela établit, et ce que cela n'établit pas**
Rien de nouveau sur le plan scientifique. L'objectif est élargi : en plus de
l'audit des critères de substitution, étudier un petit modèle mathématique de
mémoire épigénétique (commutateur bistable), avec des calculs numériques
certifiés et, là où une preuve est annoncée, une vérification formelle en
Lean. Trois familles de modèles seront d'abord confrontées à la littérature
existante : rétroaction sur les modifications des nucléosomes, maintien de la
méthylation de l'ADN, propagation de H3K27me3 par PRC2. Si le résultat existe
déjà, la piste est retirée et citée. L'étude biologique et les références
d'Aurélia serviront de base à ce choix ; elles ne figurent pas encore dans le
dépôt.
État du registre : 0 affirmation de niveau A, 4 de niveau C, 1 citée,
4 non vérifiées.

**3. Ce qui t'est demandé**
Rien d'urgent. Ton accord sur l'orientation a été noté dans le dépôt comme un
accord de principe, non comme une relecture. Si tu disposes de trente à
quarante minutes : la feuille `data/VERIFICATION-SHEET.md` (40 valeurs à
comparer aux articles, les quatre plus douteuses en premier) reste le point
qui bloque tout le reste, et elle ne peut pas être confiée à une IA.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Les textes, le code et les lectures sont produits par une IA ; aucun n'est
présenté comme relu par toi. La preuve Lean du dépôt n'a pas encore été
compilée. Les articles de 2026 cités n'ont été lus qu'au niveau du résumé.
Le programme ne prétend pas « résoudre le cancer » : il vise des énoncés
vérifiables, en petit nombre.

**5. Prochaine étape**
Compiler la preuve Lean existante sous contrôle strict, puis lancer la revue
de l'art antérieur sur la première famille de modèles.

Bien à toi,
Xavier

---

## Deuxième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — preuves Lean, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- La boucle a tourné deux fois, sur le même point : la preuve formelle
  `lean/TopoStability.lean`, jamais compilée jusqu'ici.
- Premier tour (`protocol/PREREG-G0.2-lean-gate.md`) : le fichier d'origine
  **ne compile pas** avec la version actuelle de la bibliothèque Mathlib.
  Six erreurs dans quatre théorèmes ; cinq des onze théorèmes contrôlés
  reposent alors sur un « sorry », c'est-à-dire sur rien.
- Second tour (`protocol/PREREG-G0.2b-lean-repair.md`) : quatre démonstrations
  ont été réécrites dans `lean/TopoStability_v2.lean`, sans toucher à aucun
  énoncé ni à aucune définition (vérifié par programme). Les 21 théorèmes
  passent le contrôle strict sous deux versions de Lean.

**2. Ce que cela établit, et ce que cela n'établit pas**
Établi (niveau A, première ligne de ce niveau dans le registre) : les 21
énoncés mathématiques du fichier réparé sont vérifiés par le noyau de Lean,
sans axiome ajouté.
Non établi : que le fichier d'origine ait jamais été correct ; la phrase du
README qui l'affirmait est maintenant signalée comme non étayée. Ces
théorèmes portent sur la stabilité d'une construction géométrique, pas sur
une cellule, une tumeur ou un patient. La réparation et le contrôle viennent
de la même IA ; aucune personne n'a relu les démonstrations.
État du registre : 1 affirmation de niveau A, 4 de niveau C, 1 citée,
4 non vérifiées.

**3. Ce qui t'est demandé**
Rien cette fois, pour information. La feuille `data/VERIFICATION-SHEET.md`
reste le point bloquant.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Les textes, le code et les preuves sont produits par une IA ; aucun n'est
présenté comme relu par toi. Le résultat vaut pour deux versions précises de
Lean et de Mathlib.

**5. Prochaine étape**
Revue de l'art antérieur sur la première famille de modèles (rétroaction sur
les modifications des nucléosomes), dès que l'étude biologique d'Aurélia est
dans le dépôt, ou à défaut à partir des références à vérifier.

Bien à toi,
Xavier

---

## Troisième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — choix du modèle, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Les trois familles de modèles ont été confrontées à la littérature, selon
  un protocole fixé avant toute recherche
  (`protocol/PREREG-G1-prior-art-screen.md`, résultat dans
  `results/g1_prior_art_screen.md`).
- Un dossier biologique a été rédigé par l'IA (`docs/ETUDE-BIOLOGIQUE-G1.md`),
  avec une présentation du programme sans prérequis
  (`docs/INITIATION-Aurelia.md`).
- Un parcours de sept modules a été écrit pour qu'Aurélia apprenne la
  biologie et la génétique à partir de ce que le projet a fait et trouvé
  (`cours/README.md`) : ADN et gènes, épigénétique, cancer, modèle de
  l'interrupteur avec un petit programme, méthode de vérification, lecture
  d'un chiffre médical, lecture d'un article.

**2. Ce que cela établit, et ce que cela n'établit pas**
Verdicts provisoires, tirés des seuls résumés d'articles :
- rétroaction sur les marques des nucléosomes : **retirée**, des analyses
  mathématiques existent déjà ;
- maintien de la méthylation de l'ADN : **sans conclusion**, la recherche a
  manqué l'article fondateur et doit être refaite par une personne ;
- propagation de H3K27me3 par PRC2 : **conservée**, faute d'avoir trouvé une
  analyse rigoureuse, ce qui ne prouve pas qu'il n'en existe pas.
Rien de nouveau sur le plan scientifique ; aucun modèle n'est encore choisi.
État du registre : 1 affirmation de niveau A, 4 de niveau C, 3 citées,
5 non vérifiées.

**3. Ce qui t'est demandé**
Si tu as dix minutes : dans `docs/ETUDE-BIOLOGIQUE-G1.md`, les deux
paragraphes « Lien avec le cancer » (sections 3 et 4) ont été écrits de
mémoire par l'IA. Un mot de ta part sur ce qui est faux ou daté suffirait.
Et si tu le veux bien : accompagner Aurélia sur les modules 3 (cancer) et 6
(critères de substitution), où ton regard de médecin compte le plus.
La feuille `data/VERIFICATION-SHEET.md` reste le point bloquant.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Les textes sont produits par une IA ; aucun n'est présenté comme relu par
toi ni par Aurélia. Aucun article n'a été lu en entier. Le dossier
biologique n'est pas l'étude d'Aurélia.

**5. Prochaine étape**
Aurélia commence le parcours. Les articles qui décident du choix du modèle
doivent être lus en entier par une personne ; sa lecture d'étudiante y
contribue, sans suffire à elle seule.

Bien à toi,
Xavier

---

## Quatrième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — vérification des valeurs, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Xavier a décidé que la vérification humaine des valeurs de l'étude II
  commencerait ainsi : Aurélia vérifie les lignes 1 à 10 de
  `data/VERIFICATION-SHEET.md`, et tu revérifies les lignes 1 à 4, chacun
  sans voir le travail de l'autre
  (`protocol/PREREG-G0.1-human-verification.md`).
- Deux fichiers vides attendent : `data/verification/aurelia.psv` et
  `data/verification/henry.psv`. Aucune IA n'y écrit.
- Un contrôle automatique du registre des affirmations est écrit, mais pas
  encore actif.
- Point technique : la preuve Lean ne dépend plus que de neuf modules
  précis de la bibliothèque au lieu de la bibliothèque entière ; les 21
  théorèmes passent toujours (`results/lean_gate_v3_log.txt`).

**2. Ce que cela établit, et ce que cela n'établit pas**
Rien encore : aucune valeur n'a été vérifiée. Le protocole fixe d'avance ce
qui sera publié, y compris si l'IA s'est trompée, et y compris si Aurélia
et toi n'êtes pas d'accord.
État du registre : 1 affirmation de niveau A, 4 de niveau C, 3 citées,
5 non vérifiées.

**3. Ce qui t'est demandé**
Quatre lignes, environ une demi-heure : pour les articles 1 à 4 de la
feuille, retrouver dans le résumé la corrélation au niveau des essais, son
intervalle, et dire si c'est bien un lien entre effets du traitement. Ces
quatre intervalles sont anormalement étroits ; nous n'espérons pas que tu
les confirmes. Merci de remplir ton fichier avant d'en parler avec Aurélia.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Dix lignes sur quarante seront couvertes ; les trente autres resteront non
vérifiées et seront annoncées comme telles.

**5. Prochaine étape**
Vos deux fichiers, puis le calcul du taux d'erreur de l'IA.

Bien à toi,
Xavier

---

## Cinquième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — choix du modèle après lecture des articles, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- En attendant les lectures humaines, l'IA a lu en entier quatre articles
  de mathématiques et refait la recherche sur la méthylation de l'ADN, selon
  un protocole fixé d'avance (`protocol/PREREG-G1b-fulltext-reading.md`,
  résultat dans `results/g1b_fulltext_reading.md`).
- Le petit modèle d'interrupteur du cours d'Aurélia a été démontré dans
  Lean (`lean/ToySwitch.lean`) : résultat connu, sans nouveauté, qui sert
  d'exemple et de répétition de la chaîne de preuve.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Deux des trois familles de modèles sont **retirées** : la condition exacte
  de bistabilité y est déjà publiée (trois articles, équations citées). Il
  n'y a là rien à découvrir ; seule une vérification formelle d'un résultat
  connu resterait possible, et elle serait présentée comme telle.
- La troisième, le maintien de la méthylation de l'ADN, reste une **piste
  étroite et provisoire** : aucune formule exacte trouvée, mais deux
  articles non lus en entier pourraient la contenir.
- Ces lectures sont celles d'une IA. Aucune personne ne les a confirmées.
État du registre : 2 affirmations de niveau A, 4 de niveau C, 4 citées,
4 non vérifiées.

**3. Ce qui t'est demandé**
Rien de plus que la dernière fois : les quatre lignes de la feuille de
vérification.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Une recherche trouve, elle n'exclut pas : « non trouvé » ne veut pas dire
« n'existe pas ».

**5. Prochaine étape**
Lecture, par une personne, des deux articles qui décident du sort de la
piste restante.

Bien à toi,
Xavier

---

## Sixième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — étape du choix du modèle close, premières données réelles, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Recherche bibliographique élargie : 686 résumés PubMed classés par un
  modèle de langage spécialisé en biomédecine, mis à disposition sur Hugging
  Face (`results/g1c_semantic_screen.md`).
- Première analyse de données réelles : 7 270 échantillons humains publics
  de méthylation de l'ADN, presque tous de sang
  (`results/methylation_bimodality_log.txt`).

**2. Ce que cela établit, et ce que cela n'établit pas**
- La troisième et dernière famille de modèles est **retirée, sous réserve** :
  un article de 2006 semble déjà contenir l'analyse (seul son résumé a été
  lu). Les trois familles étant retirées, l'étape du choix du modèle est
  **close par un résultat négatif, provisoire** : ce que nous voulions
  démontrer sur ces modèles l'a déjà été par d'autres.
- Données : la méthylation des sites mesurés se répartit bien en deux
  groupes, presque jamais ou presque toujours méthylés, dans 89,8 % des
  échantillons. Le seuil fixé d'avance était 90 % ; le verdict enregistré
  est donc « partiel », et il n'a pas été arrondi. C'est un fait connu,
  vérifié ici pour contrôler nos outils. Il ne démontre pas un mécanisme.
État du registre : 2 affirmations de niveau A, 5 de niveau C, 4 citées,
4 non vérifiées.

**3. Ce qui t'est demandé**
Rien de nouveau : les quatre lignes de la feuille de vérification. La suite
du programme dépend maintenant d'une décision de Xavier (certifier
formellement des résultats connus, examiner un modèle plus particulier, ou
en rester à l'audit).

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Les lectures sont celles d'une IA, non confirmées par une personne. Les
données sont du sang de personnes pour la plupart non atteintes de cancer,
sur des sites choisis par les fabricants de puces.

**5. Prochaine étape**
Décision sur la suite ; lecture, par une personne, de l'article de 2006.

Bien à toi,
Xavier

---

## Septième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — un modèle retenu et un premier résultat démontré, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Après le retrait des trois grandes familles, un modèle plus particulier a
  été examiné et retenu, provisoirement : un modèle de 2026 de la
  méthylation de l'ADN, où les sites voisins s'entraident sous l'action des
  enzymes DNMT et TET (`results/g1d_narrow_candidates.md`,
  `program/MODEL.md`).
- Pour un jeu de valeurs choisies, ce modèle simplifié possède deux états
  stables, l'un peu méthylé, l'autre très méthylé, et un état intermédiaire
  instable. C'est démontré dans Lean (`lean/MethylationSwitch.lean`) et
  recalculé indépendamment en fractions exactes
  (`results/witness_check_log.txt`).

**2. Ce que cela établit, et ce que cela n'établit pas**
Établi (niveau A) : sept énoncés mathématiques sur ces équations, vérifiés
sous deux versions de Lean. Au premier passage, la seconde version a refusé
l'une des démonstrations ; elle a été réécrite, et les deux journaux sont
conservés.
Non établi : que le modèle publié se comporte ainsi (la simplification est
la nôtre, et personne n'a vérifié la recopie des équations) ; que les
valeurs soient réalistes ; quoi que ce soit sur une cellule ou un patient.
Un seul jeu de valeurs, pas une région.
État du registre : 3 affirmations de niveau A, 6 de niveau C, 5 citées,
4 non vérifiées.

**3. Ce qui t'est demandé**
Rien de nouveau : les quatre lignes de la feuille de vérification.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Le choix du modèle repose sur des lectures faites par une IA.

**5. Prochaine étape**
Calculer des trajectoires de ce modèle avec un solveur rapide et avec un
encadrement garanti, et comparer les deux.

Bien à toi,
Xavier

---

## Huitième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — calcul rapide contre calcul garanti, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Deux évolutions du modèle de méthylation ont été calculées de deux
  façons : par un logiciel rapide (rusty-SUNDIALS) et par une méthode qui
  encadre la vraie solution entre deux bornes garanties
  (`results/enclosure_log.txt`, `results/solver_error_log.txt`).
- Le contrôle automatique du registre est maintenant actif à chaque dépôt
  de fichiers ; son premier passage a réussi.

**2. Ce que cela établit, et ce que cela n'établit pas**
- L'encadrement est très serré (moins de 1e-22). Un calcul indépendant à
  quarante chiffres tombe dedans à chaque instant contrôlé ; un calcul
  volontairement faussé tombe dehors.
- Le logiciel rapide s'écarte de la vraie solution de jusqu'à 7,8 fois la
  précision qu'on lui demande, jamais dix fois. Ce n'est pas une panne :
  la précision demandée limite l'erreur de chaque pas, pas leur cumul. Mais
  c'est la mesure qui manque d'ordinaire, et elle montre qu'on ne peut pas
  lire la précision demandée comme la précision obtenue.
- Réserve de méthode : au premier passage, l'un de mes cinq témoins a
  échoué, parce que je l'avais mal réglé ; le verdict de ce passage est
  « non informatif » et il est conservé. Le témoin a été corrigé après
  coup, ce qui est noté comme tel, et le second passage a réussi.
- Le système n'est guère « raide » pour ces valeurs : ce n'est pas un test
  difficile pour le logiciel. Le théorème qui garantit l'encadrement est
  cité, non vérifié par Lean.
État du registre : 3 affirmations de niveau A, 8 de niveau C, 5 citées,
4 non vérifiées.

**3. Ce qui t'est demandé**
Rien de nouveau : les quatre lignes de la feuille de vérification.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Ces calculs portent sur des équations, avec des valeurs choisies pour le
calcul exact, pas sur des cellules.

**5. Prochaine étape**
Une région de valeurs, et non plus un seul jeu, où le modèle a deux états
stables ; et la vérification, par une personne, de la recopie du modèle.

Bien à toi,
Xavier

---

## Neuvième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — une région de bistabilité démontrée, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Pour une version symétrique du modèle de méthylation (méthyler et
  déméthyler aux mêmes vitesses), la condition exacte pour que le modèle ait
  deux états stables a été trouvée et démontrée dans Lean
  (`lean/MethylationRegion.lean`).
- Un calcul indépendant sur 2 000 jeux de valeurs tirés au hasard retrouve
  la même frontière (`results/region_check_log.txt`).

**2. Ce que cela établit, et ce que cela n'établit pas**
Établi (niveau A) : dans ce cas symétrique, le modèle a deux états stables
séparés par un seuil si et seulement si l'entraide entre sites voisins
dépasse une valeur donnée par une formule simple ; sinon il n'a qu'un seul
état. Ce n'est plus un exemple isolé mais toute une région de valeurs.
Non établi : que les cellules soient symétriques de cette façon (rien ne le
suggère : c'est une commodité de calcul) ; que le résultat s'étende au
modèle général ; que la recopie du modèle publié soit exacte ; que ce
résultat soit nouveau (il est élémentaire, et du même type que des analyses
publiées pour des modèles voisins).
État du registre : 4 affirmations de niveau A, 9 de niveau C, 5 citées,
4 non vérifiées.

**3. Ce qui t'est demandé**
Rien de nouveau : les quatre lignes de la feuille de vérification.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Ce sont des énoncés sur des équations.

**5. Prochaine étape**
Ce qui peut encore avancer sans relecture humaine est limité : étendre la
région au-delà du cas symétrique. Le reste attend la vérification de la
recopie du modèle et vos deux fichiers.

Bien à toi,
Xavier

---

## Dixième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — une condition nécessaire pour le modèle complet, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Un balayage au hasard du modèle complet de méthylation (300 000 jeux de
  valeurs) a suggéré une règle ; elle a ensuite été démontrée dans Lean
  (`lean/MethylationNecessity.lean`).

**2. Ce que cela établit, et ce que cela n'établit pas**
Dans ce modèle, un site devient méthylé en deux étapes, chacune pouvant être
favorisée par les sites voisins déjà méthylés ; et il se déméthyle en deux
étapes, chacune pouvant être favorisée par les voisins non méthylés.
Établi (niveau A), sans hypothèse de symétrie cette fois : le modèle ne peut
avoir plus d'un état d'équilibre que si les deux étapes d'un même sens sont
favorisées par les voisins. Favoriser une seule étape dans chaque sens ne
donne jamais de mémoire. Deux exemples exacts montrent qu'un seul des deux
sens, complet, peut suffire.
Non établi : que cette condition suffise (elle est nécessaire, pas
suffisante) ; que le modèle publié soit bien recopié ; quoi que ce soit sur
une cellule. Le thème est connu (sans coopération, pas d'interrupteur) ; je
ne prétends pas que le résultat soit nouveau.
Le balayage était exploratoire et l'est resté dans le dépôt : c'est la
démonstration, non le balayage, qui fonde l'énoncé.
État du registre : 5 affirmations de niveau A, 10 de niveau C, 5 citées,
4 non vérifiées.

**3. Ce qui t'est demandé**
Rien de nouveau : les quatre lignes de la feuille de vérification.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.

**5. Prochaine étape**
Le travail possible sans relecture humaine arrive à son terme utile. La
suite dépend de la vérification de la recopie du modèle et de vos fichiers.

Bien à toi,
Xavier

---

## Onzième envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — un livre d'étudiant à relire avant publication, point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- L'ensemble du travail a été rédigé sous la forme d'un petit livre pour
  étudiants, en anglais, 34 pages
  (`paper/book/epigenetic_switch_student_book.pdf`) : la biologie expliquée
  aux informaticiens, les mathématiques et l'informatique expliquées aux
  médecins, la méthode, les résultats, douze erreurs commises en route et
  la manière dont chacune a été vue, des exercices corrigés.
- Une **édition française augmentée**, 43 pages, est faite pour Aurélia et
  toi (`paper/book/memoire_epigenetique_livre_etudiant.pdf`) : elle ajoute
  un chapitre sur la manière de raisonner (preuve, condition nécessaire ou
  suffisante, témoins), des exemples refaits à la main, la lecture d'un
  énoncé vérifié par ordinateur, les bases de l'essai clinique, et un
  parcours de lecture pour chacun de vous. C'est celle-là qu'il faut lire.
- Il est déposé sur Zenodo à l'état de **brouillon non publié**. Rien n'est
  public. Ton nom et celui d'Aurélia y figurent comme auteurs.

**2. Ce que cela établit, et ce que cela n'établit pas**
Rien de nouveau par rapport aux mémos précédents. La page de titre dit que
le texte n'a été relu par personne et qu'il a été rédigé par une IA.

**3. Ce qui t'est demandé**
Lire, dans l'édition française, au moins le chapitre 3 (médecine : cancer et
épigénétique, essai clinique, critères de substitution) et l'encadré de la
page de titre, et dire si tu acceptes que
ton nom y figure. Les énoncés cliniques du chapitre 3 sont signalés comme
non vérifiés : c'est là que ta lecture compte le plus. Une publication sur
Zenodo est définitive ; elle n'aura lieu qu'après ton accord et celui
d'Aurélia.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.

**5. Prochaine étape**
Vos lectures, les corrections, puis la publication si vous êtes d'accord.

Bien à toi,
Xavier

## Douzième envoi — 20 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Une question simple a été posée au modèle : que devient la « mémoire » si
l'on affaiblit ou renforce d'un même facteur θ toutes les vitesses de
méthylation, sans toucher à la déméthylation ? θ = 1 est le jeu de
constantes déjà étudié ; θ = 0,5 veut dire « deux fois moins vite ».
Les prédictions ont été écrites avant le calcul
(`protocol/PREREG-G3.4-writer-threshold.md`).

**2. Ce que cela établit, et ce que cela n'établit pas**
- Par calcul exact (fractions, pas de nombres à virgule) : le modèle n'a
  deux états stables que pour θ compris entre 0,957 et 1,037 environ.
  En dessous, il ne reste qu'un état, peu méthylé ; au-dessus, un seul
  état, très méthylé. Les trois prédictions écrites à l'avance sont
  confirmées.
- Vérifié par le logiciel de preuve : pour tout θ jusqu'à 2/3, il y a au
  plus un état d'équilibre.
- **Ce que cela ne dit pas.** Ce n'est pas un résultat sur un médicament
  hypométhylant, une dose ou un malade. C'est une propriété d'un jeu de
  constantes que nous avons choisi nous-mêmes pour obtenir trois points
  d'équilibre simples.
- **Un résultat qui affaiblit les précédents, et qu'il faut dire.** La
  fenêtre est étroite : 4 % de variation des vitesses de méthylation
  suffisent à faire disparaître la mémoire. Notre exemple est donc fragile.
  Nous ne savons pas si le modèle publié l'est autant avec des constantes
  mesurées.

**3. Ce qui t'est demandé**
Rien de nouveau. La lecture du chapitre 3 de l'édition française reste la
demande en cours.

**4. Limites à garder en tête**
Un seul chemin dans un espace à huit paramètres ; la constance du nombre
d'états entre deux seuils repose sur un argument rédigé, non vérifié par
la machine ; même agent pour produire et pour contrôler ; aucune relecture
humaine. Détail des écarts au protocole : `protocol/AMENDMENTS.md`.

**5. Prochaine étape**
Ce résultat a été ajouté aux deux éditions du livre (section « Quelle est
la largeur de la mémoire ? », 44 pages en français). Le dépôt Zenodo reste
un brouillon non publié, dans l'attente de ta lecture et de celle d'Aurélia.

Bien à toi,
Xavier

## Treizième envoi — 20 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Pour la première fois, le projet a confronté son idée à des expériences de
laboratoire publiées par d'autres. Deux jeux de données publics, sur une
lignée de cancer colorectal en culture (HCT116) traitée par la décitabine :
un suivi sur 68 jours après traitement, et neuf clones issus chacun d'une
seule cellule traitée. La question, écrite avant de télécharger les
mesures : après une inhibition passagère de la méthylation, les sites
reviennent-ils à leur état, ou certains restent-ils déméthylés ? Le modèle
« interrupteur » prédit que certains restent.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Suivi dans le temps : au 68e jour, 35 % des sites déméthylés ont récupéré
  moins de la moitié de leur perte (prédiction confirmée). Mais ils
  continuent de remonter : la prédiction d'un **plateau** est **réfutée**.
  85 % des sites remontent encore après le 42e jour.
- Clones : jeu **non informatif**. Deux témoins prévus ont échoué, par une
  erreur de conception de ma part (le protocole supposait que la culture
  traitée en masse indiquait quels sites avaient été touchés ; ce n'est pas
  le cas). Les prédictions correspondantes ne sont pas jugées.
- En clair : pour la plupart des sites de cette expérience, la lecture la
  plus simple est un retour lent, pas un second état stable. Cela ne
  réfute pas l'existence d'une mémoire pour certains sites ; cela ne la
  soutient pas non plus.
- Description faite après coup, donc sans valeur de preuve : les clones
  restent fortement déméthylés, mais leurs valeurs sont étalées, pas
  regroupées en « tout ou rien ».

**3. Ce qui t'est demandé**
Un avis de médecin, si tu en as un : dans ta lecture des essais des agents
hypométhylants, l'effet est-il décrit comme durable après l'arrêt, ou
comme demandant des cures répétées ? Je ne veux pas l'écrire de mémoire.

**4. Limites à garder en tête**
Une lignée cellulaire en culture, une expérience sans répétition, des
puces. La décitabine endommage aussi l'ADN : ce n'est pas un simple
« ralentissement de la méthylation ». Les résumés des auteurs laissaient
deviner le sens des résultats avant mon enregistrement. Rien de ceci ne
dit si un malade tire bénéfice d'un traitement.

**5. Prochaine étape**
Un test enregistré, sur les clones, avec un protocole corrigé — ou sur un
autre jeu de données indépendant.

Bien à toi,
Xavier

## Quatorzième envoi — 20 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Le mémo précédent disait : la plupart des sites déméthylés par la
décitabine reviennent lentement, et 3 % environ ne bougent plus. Nous avons
cherché qui sont ces 3 % (2 012 sites sur 60 142).

**2. Ce que cela établit, et ce que cela n'établit pas**
- Le test prévu à l'avance est **non informatif** : 96 % de ces sites sont
  mesurés par un seul des deux types de sondes de la puce, ce qui empêchait
  la comparaison prévue. C'est le verdict officiel.
- Ensuite, **hors protocole** (donc une piste, pas un résultat), en se
  limitant à ce type de sonde :
  - les mêmes sites sont de nouveau en retard dans deux autres cultures du
    même laboratoire, et dans neuf clones d'un autre laboratoire. Ce n'est
    donc probablement pas du bruit de mesure ;
  - ils sont trois fois plus souvent dans des « îlots CpG » et sept fois
    plus souvent dans des promoteurs que les sites qui reviennent ;
  - on y trouve beaucoup de gènes du développement (GATA3, gènes HOX, PAX7,
    NKX6-2…).
- Ce que cela suggère : une minorité de sites, reconnaissable, garde la
  trace du traitement au moins 68 jours. C'est la première observation du
  projet qui aille dans le sens d'une « mémoire », et elle est à confirmer
  sur des données que je n'ai pas encore regardées.

**3. Ce qui t'est demandé**
Rien de plus que dans le mémo précédent.

**4. Limites à garder en tête**
Analyse faite après un échec du protocole ; une seule lignée et ses
dérivées ; 68 jours ne sont pas « pour toujours » ; l'enrichissement en
promoteurs était attendu d'après la littérature ; une liste de gènes d'une
lignée cellulaire n'est pas une liste de cibles.

**5. Prochaine étape**
Enregistrer à l'avance un test de confirmation sur un jeu de données
indépendant.

Bien à toi,
Xavier

## Quinzième envoi — 20 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
La piste du mémo précédent (certains sites restent déméthylés, toujours les
mêmes) a été mise à l'épreuve sur des données que je n'avais pas encore
ouvertes : un autre laboratoire, un autre médicament (azacitidine), 63
lignées cellulaires. Les prédictions ont été écrites avant le
téléchargement.

**2. Ce que cela établit, et ce que cela n'établit pas**
- **Confirmé.** Dans la même lignée (HCT116), les mêmes sites sont de
  nouveau en retard, 21 jours après le traitement : ils ont récupéré 66 %
  de leur perte contre 91 % pour les autres. Deux laboratoires, deux
  médicaments, même liste de sites.
- **Réfuté.** Dans six autres lignées de cancer colorectal, ces mêmes
  sites ne sont pas en retard. Ce n'est donc pas la séquence d'ADN autour
  du site qui décide, ni le simple fait d'être dans un promoteur.
- En clair : le retard est propre aux sites **et** à la lignée. C'est ce
  qu'on attend d'un état porté par la cellule et transmis à ses filles —
  mais une particularité génétique de cette lignée donnerait la même
  image, et je ne l'ai pas écartée.
- C'est le premier résultat expérimental du projet obtenu dans les règles
  (prédiction écrite avant, données non vues), avec une moitié confirmée
  et une moitié réfutée.

**3. Ce qui t'est demandé**
Toujours la question du treizième mémo, sur la durée de l'effet des agents
hypométhylants après l'arrêt.

**4. Limites à garder en tête**
Des lignées en culture ; 21 jours ; une seule puce par condition ; la liste
de sites vient d'une étape exploratoire, seul son comportement dans les
nouvelles données était annoncé. Aucune conséquence pour un malade.

**5. Prochaine étape**
Chercher si la lignée HCT116 a, à ces endroits, une particularité
génétique connue ; sinon, chercher une mesure de l'état de la chromatine.

Bien à toi,
Xavier

## Seizième envoi — 20 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Restait à comprendre pourquoi certains sites reviennent et d'autres non,
dans une lignée et pas dans une autre. J'ai comparé nos listes de sites à
des cartes publiques (projet ENCODE) des marques portées par les histones
dans des cellules **non traitées**, pour deux lignées. Prédictions écrites
avant de télécharger les cartes.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Les sites qui **reviennent** se trouvent, pour 23 % d'entre eux, dans des
  zones portant la marque H3K36me3 (celle des gènes en cours de lecture).
  Les sites qui **restent** déméthylés : 0,1 %. Autrement dit, un site en
  retard n'est presque jamais dans une telle zone.
- Dans les données indépendantes, les sites situés dans cette marque
  récupèrent davantage, dans les deux lignées étudiées.
- **Le test décisif est réfuté.** Si c'était bien la chromatine de la
  lignée qui décidait, la carte d'une lignée devrait mieux prédire sa
  propre récupération que la carte de l'autre. C'est vrai pour HCT116, pas
  pour l'autre lignée (dont la carte est pauvre et où presque tout avait
  déjà récupéré : le test y avait peu de chances de conclure).
- En clair : la marque H3K36me3 accompagne le retour de la méthylation —
  ce qui correspond à un mécanisme déjà publié, que je cite de mémoire —
  mais nous n'avons pas démontré que c'est l'état de la chromatine propre
  à la lignée qui explique le retard.
- Une conséquence pour notre modèle mathématique, et elle joue contre
  lui : il suppose que les sites méthylés attirent la méthylation. Les
  données désignent plutôt une marque d'histone, que le modèle ne contient
  pas.

**3. Ce qui t'est demandé**
Rien de nouveau.

**4. Limites à garder en tête**
Une association, pas un mécanisme ; les rapports très élevés reposent sur
une poignée de sites ; des cartes issues d'autres cultures que celles qui
ont été traitées ; des lignées en culture.

**5. Prochaine étape**
Mettre à jour le modèle ou le déclarer insuffisant ; et demander une
relecture humaine de l'ensemble avant d'aller plus loin.

Bien à toi,
Xavier

## Dix-septième envoi — 20 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Le dernier mémo se terminait sur un reproche à notre modèle : il ignore la
marque d'histone H3K36me3, alors que les données la désignent. En attendant
ta relecture et celle d'Aurélia, j'ai ajouté cette marque au modèle, puis
cherché une conséquence que l'on puisse confronter à des données.

J'ai d'abord vérifié la littérature (résumés seulement, lus par l'IA). Le
mécanisme est publié : la marque est posée derrière la polymérase qui lit
le gène, et elle attire DNMT3B, une des enzymes qui posent la méthylation
nouvelle (Baubec 2015, Neri 2017, *Nature*). C'est une **entrée**, pas une
boucle : rien n'indique que la méthylation de l'ADN pose en retour cette
marque. J'avais demandé à l'IA une « rétroaction » ; ce qui est construit
est plus modeste, et il faut le dire.

**2. Ce que cela établit, et ce que cela n'établit pas**
- *Mathématiques.* Dans le modèle, la marque ajoute une quantité σ à la
  vitesse de la première étape de méthylation. Avec les constantes de notre
  exemple, dès que cet ajout dépasse 9,3 % de la vitesse de base, l'état
  « non méthylé » n'existe plus : le site finit toujours méthylé. Pour tout
  ajout supérieur à un seuil légèrement plus haut, c'est démontré et
  vérifié par l'assistant de preuve.
- Juste au-dessus du seuil, le retour est très lent, sans palier. C'est ce
  que l'expérience montrait, mais on le savait déjà : le modèle l'explique
  après coup, il ne l'a pas prédit.
- *Données.* Le modèle dit : sans l'enzyme qui lit la marque, la marque ne
  sert plus à rien. Le laboratoire de l'expérience initiale avait aussi
  traité des cellules dépourvues de DNMT3B. Prédictions écrites avant de
  regarder. Parmi les sites situés dans la marque, la récupération au
  jour 68 est de 98 % dans les cellules normales, 104 % dans une lignée où
  c'est une autre enzyme (DNMT1) qui est diminuée, et **51 %** sans DNMT3B.
  Hors de la marque : 54 %, 47 %, 40 %.
- Quatre prédictions sur cinq sont confirmées. La cinquième, la plus forte
  (l'avantage disparaît complètement), est réfutée : il reste un avantage.
- Ce n'est pas une découverte. L'article d'origine dit déjà que la
  reméthylation du corps des gènes demande DNMT3B ; nous le retrouvons par
  un autre chemin, la carte de la marque.

**3. Ce qui t'est demandé**
Rien de nouveau. Si un jour tu lis l'article de Yang et collaborateurs
(*Cancer Cell*, 2014), une vérification serait utile : la nature exacte des
deux lignées modifiées, que je n'ai lue que dans la fiche publique.

**4. Limites à garder en tête**
Une seule culture par lignée, sans répétition. Une carte faite sur des
cellules normales, pas sur les cellules modifiées. Un programme corrigé
après sa première exécution, dans un sens qui nous arrange (c'est consigné,
avec les deux sorties). Un modèle étendu après avoir vu les données qu'il
explique. Des cellules en culture ; rien sur un malade.

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

---

## Dix-huitième envoi — 20 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
J'avais écrit « aucune étape avant vos relectures ». J'ai tout de même
demandé à l'IA une vérification de plus, parce qu'elle porte sur une
faiblesse du travail précédent et non sur une idée nouvelle.

Jusqu'ici, un site était compté « dans la marque H3K36me3 » ou « dehors ».
Or la carte publique de cette marque est faite de petits pics de quelques
centaines de bases, alors que la marque couvre des gènes entiers. Un site
peut donc être hors de tout pic et pourtant entouré de pics. La question,
écrite avant tout calcul : ces sites « voisins » se comportent-ils comme
ceux de la marque, ou comme les autres ?

**2. Ce que cela établit, et ce que cela n'établit pas**
- Parmi les sites hors de tout pic, ceux qui ont de la marque à moins de
  2 500 bases ont récupéré 82 % de leur méthylation au jour 42 ; ceux qui
  n'en ont pas, 23 %.
- Sans DNMT3B, ces deux groupes sont à 19 % et 14 % : l'écart a presque
  disparu.
- Le même contraste se retrouve, plus faible, dans l'autre laboratoire et
  dans la seconde lignée (Caco-2) avec sa propre carte. Il tient aussi
  quand on ne garde que les sites du corps des gènes.
- Les huit prédictions sont confirmées. Les seuils fixés étaient bas ; huit
  sur huit n'est pas en soi un gage de solidité.
- Lecture la plus simple : le logiciel qui dessine les pics ne voit qu'une
  partie de la région marquée (3,4 % des sites sont dans un pic, 18,7 % en
  ont un tout près). Notre mesure par oui ou non sous-estimait la marque.
  Ce n'est pas un mécanisme nouveau.
- Ce n'est pas une preuve de cause. Un voisinage riche en cette marque est
  aussi un gène très transcrit, et nous n'avons pas séparé les deux.

**3. Ce qui t'est demandé**
Rien de nouveau. Une question si tu as un avis : existe-t-il, à ta
connaissance, une raison biologique pour que la transcription elle-même,
sans passer par la marque, favorise la reméthylation ? C'est l'explication
concurrente que je ne sais pas écarter.

**4. Limites à garder en tête**
Un des contrôles (les pics déplacés d'un million de bases, qui ne devraient
plus rien prédire) n'est passé que de justesse. Une seule culture par
lignée dans l'expérience principale. La mesure vient des pics dessinés, non
du signal brut. Des cellules en culture ; rien sur un malade.

**5. Prochaine étape**
Aucune avant vos relectures, cette fois pour de bon, sauf demande contraire
de ma part consignée ici.

Bien à toi,
Xavier

---

## Dix-neuvième envoi — 20 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Dans le mémo précédent je te posais une question : la transcription
pourrait-elle, à elle seule, expliquer ce que nous attribuons à la marque ?
J'ai demandé à l'IA de regarder ce que les données publiques en disent, en
attendant ton avis, qui reste demandé.

Il existe des mesures publiques d'ARN pour les deux lignées. On a donc
rangé les sites selon l'expression de leur gène, en dix classes, et comparé
les sites avec et sans marque *à expression égale*. Prédictions écrites
avant le calcul.

**2. Ce que cela établit, et ce que cela n'établit pas**
- À expression égale, la marque garde un avantage, mais il est réduit de
  moitié environ (0,68 au lieu de 0,81, sur une échelle où 0,5 veut dire
  « aucun avantage »).
- Dans l'autre sens — même quantité de marque, gène plus ou moins
  exprimé — l'avantage est plus fort : 0,75.
- **Une de nos prédictions est donc réfutée.** Nous avions écrit que la
  marque compterait davantage que l'expression. C'est l'inverse.
- À expression égale, l'avantage de la marque n'existe plus sans DNMT3B
  (0,49). Il se retrouve dans l'autre laboratoire (0,61), et manque de peu
  la barre fixée dans la seconde lignée (0,548 pour 0,55).
- Conclusion enregistrée : les deux vont avec la récupération ; nous ne
  savons pas les séparer.

Deux lectures restent possibles. Soit la marque fait le travail, et notre
mesure de la marque (des pics dessinés par un logiciel) est plus grossière
que la mesure d'ARN. Soit la transcription agit par une autre voie. Une
observation, non prévue donc à prendre avec prudence : sans DNMT3B, le lien
entre expression et récupération disparaît presque lui aussi.

**3. Ce qui t'est demandé**
La même question qu'au mémo précédent, précisée : connais-tu une voie par
laquelle la transcription favoriserait la reméthylation sans la marque
H3K36me3, et qui dépendrait elle aussi de DNMT3B ?

**4. Limites à garder en tête**
L'ARN, la carte de la marque et la méthylation viennent de cultures
différentes. La quantité d'ARN d'un gène n'est pas la vitesse à laquelle il
est lu à un endroit donné. Une seule culture par lignée. Rien de causal ;
rien sur un malade.

**5. Prochaine étape**
Ces données ne peuvent pas aller plus loin sur cette question. Il faudrait
une expérience où l'on retire la marque d'un gène encore transcrit (des
cellules sans SETD2, l'enzyme qui pose la marque) ; l'IA peut chercher si
un tel jeu de données public existe. Rien d'autre avant vos relectures.

Bien à toi,
Xavier

---

## Vingtième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Le mémo précédent disait qu'il faudrait retirer la marque d'un gène encore
transcrit. L'IA a trouvé une telle expérience, publiée (Li et coll.,
*Cell Reports*, 2023) : cellules de cancer du rein 786-O avec et sans
SETD2, une seule exposition de 24 heures à la décitabine, méthylation
mesurée aux jours 0, 5, 15 et 39, avec la carte de la marque et l'ARN.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Le test enregistré s'est arrêté sur un contrôle. Les pics de la marque
  détectés sans SETD2 couvraient encore 21 % des sites contre 29 % : la
  méthode de détection ne montre pas une perte globale. Résultat : non
  concluant.
- Une seconde analyse, enregistrée *après* cet échec, s'appuie sur
  l'immunoblot de l'article pour la perte de la marque. Elle est plus
  faible et je te demande de la lire comme telle.
- Dans ces cellules de rein, presque rien ne revient : 10 % de la perte au
  jour 39 dans la lignée témoin, 32 % sans SETD2.
- La marque n'y donne qu'un petit avantage à transcription égale (0,55 sur
  une échelle où 0,5 veut dire « aucun »), qui disparaît sans SETD2.
- La transcription ne donne aucun avantage, dans aucune des deux lignées.
- Les cellules **sans** marque reviennent davantage. C'est l'inverse de ce
  qu'attendrait notre modèle. L'article le signale déjà (niveaux plus
  élevés sans SETD2).
- Conclusion : ce que nous voyions dans le côlon ne se retrouve pas dans
  ce rein. Le modèle H n'en sort pas renforcé.

**3. Ce qui t'est demandé**
Rien de nouveau. Ta question sur la transcription reste ouverte, et ces
données ne permettent pas d'y répondre.

**4. Limites à garder en tête**
Un seul échantillon par lignée et par jour, un seul clone. SETD2 a d'autres
rôles (épissage, réparation de l'ADN) ; les cellules sans SETD2 se
divisent moins après le médicament, ce qui peut à lui seul changer la
récupération. Cartes faites avant le traitement. Rien sur un malade.

**5. Prochaine étape**
Aucune. La question « marque ou transcription » ne peut pas être tranchée
avec les données publiques que j'ai trouvées. Je m'arrête jusqu'à vos
relectures.

Bien à toi,
Xavier


## Vingt et unième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Après notre discussion avec Aurélia sur les perturbateurs endocriniens,
j'ai demandé à l'IA de chercher ce que les données publiques permettent
de dire. Elle a lu des résumés d'articles (pas les textes complets) et
fait deux calculs enregistrés à l'avance : E1, sur des cellules humaines
exposées en culture ; E2, sur une enquête de santé américaine (NHANES,
2005–2014) qui dose ces produits chez des adultes dont on connaît le
revenu et le métier.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Le contrôle de E2 fonctionne : le plomb est plus élevé chez les
  ouvriers que chez les employés de bureau (0,647 ; 0,5 = aucune
  différence).
- Pour les cinq perturbateurs dosés, travailler en usine ou dans un
  métier manuel ne s'accompagne pas d'une exposition plus forte. Deux
  d'entre eux (PFOS, PFOA) sont même plus bas chez les ouvriers, à sexe
  et âge égaux.
- Le revenu compte, mais dans les deux sens : bisphénol A et un phtalate
  plus élevés chez les bas revenus (0,543 et 0,577) ; PFOS et PFOA plus
  élevés chez les hauts revenus (0,404 et 0,372).
- E1 est négatif : les écarts de méthylation attribués à trois produits
  ne dépassent pas ceux obtenus en mélangeant les étiquettes (p = 0,42).
  Le test est peu puissant ; il ne prouve pas l'absence d'effet.
- Rien ici ne relie ces expositions à un cancer. Chez les personnes
  ayant eu un cancer, les dosages ne diffèrent pas des autres, mais ils
  sont faits après le diagnostic : cela ne dit rien d'une cause.
- Données américaines, non pondérées, un seul prélèvement par personne.

**3. Ce qui reste incertain, et pourquoi**
L'hypothèse de départ n'est ni prouvée ni écartée. Aucun jeu public
trouvé ne relie, chez les mêmes personnes, une exposition mesurée avant
la maladie, l'épigénome et le cancer.

**4. Ma question pour toi**
Pour ces produits, l'exposition semble venir de la consommation
(alimentation, emballages, cosmétiques) plus que du poste de travail.
Est-ce cohérent avec ce que tu as vu en pratique, et quels métiers
aurais-tu regardés en priorité ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Vingt-deuxième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
J'ai fait ajouter les pesticides (quatre dosages urinaires) et tester une
idée : les hauts revenus achèteraient plus de bio et porteraient donc
moins de ces produits. L'enquête américaine pose justement la question
« avez-vous acheté des aliments étiquetés bio ces 30 derniers jours ? »
(8 797 adultes, 2007–2010). Test E3, enregistré à l'avance.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Les hauts revenus achètent bien plus de bio : 47,9 % contre 24,8 %.
- Mais à revenu comparable, les acheteurs de bio n'ont pas moins de
  pesticides dans l'urine. Pour les organophosphorés (DMTP) ils en ont
  même un peu plus (0,556 ; 0,5 = aucune différence).
- Ils n'ont pas non plus moins de bisphénol, de phtalates ou de
  perfluorés.
- Trois dosages de pesticides sur quatre sont plus élevés chez les hauts
  revenus, pas chez les bas.
- Les ouvriers n'ont pas plus de pesticides que les employés de bureau.
  Les agriculteurs sont trop peu nombreux (40 à 50) pour conclure.
- Descriptif seulement : 2,8 points de plus d'adultes à haut revenu
  déclarent avoir eu un cancer, à âge et sexe égaux. Dépistage plus
  fréquent et meilleure survie suffisent à produire cet écart.

**3. Ce qui reste incertain, et pourquoi**
La question posée ne dit pas quelle part de l'alimentation est bio. Et
ces métabolites se trouvent aussi sur les fruits et légumes eux-mêmes :
qui en mange plus en a plus, bio ou non. Cela n'a pas été testé.

**4. Ma question pour toi**
Un dosage urinaire isolé d'organophosphorés te paraît-il un bon reflet
de l'exposition habituelle, ou surtout du dernier repas ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Vingt-troisième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
J'ai demandé de tester plusieurs hypothèses à la fois sur le lien entre
revenu, alimentation et cancer, avec la méthode « autoresearch » déjà
employée dans le projet : treize hypothèses fixées à l'avance, une seule
mesure, 40 % des personnes mises de côté pour vérifier à la fin. Le
critère est cette fois prospectif : les décès par cancer survenus après
l'enquête (27 403 adultes américains, 876 décès par cancer, 9 ans de
suivi médian). Test E4.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Le gradient existe : à âge et sexe égaux, chaque unité de revenu en
  plus (rapport au seuil de pauvreté, de 0 à 5) va avec 9 % de décès par
  cancer en moins (rapport de risque 0,909 ; 0,845 à 0,977).
- Le tabac est trouvé, nettement, et retrouvé sur l'échantillon mis de
  côté. La cotinine sanguine ajoute encore à la déclaration des fumeurs.
- L'alimentation : fibres et graisses saturées améliorent un peu la
  prédiction sur le premier échantillon, mais pas sur le second (+0,0019,
  intervalle touchant zéro). Sucres, vitamine C, sodium : rien.
- Le gradient de revenu n'est expliqué qu'en petite partie. Sur
  l'échantillon mis de côté il fond de 62 %, mais c'est un tirage
  favorable : sur l'ensemble il ne fond que de 10 % (27 % avec le tabac
  seul). Je l'ai vérifié après coup et noté comme tel.
- Ce sont des décès, pas des cas : dépistage, stade au diagnostic et
  traitement y entrent autant que la survenue du cancer.

**3. Ce qui reste incertain, et pourquoi**
L'alimentation est mesurée par un seul rappel de 24 heures : une mesure
trop bruitée pour conclure qu'elle ne compte pas. Le cancer du poumon
domine les décès, ce qui favorise le tabac.

**4. Ma question pour toi**
À tabac égal, qu'est-ce qui, d'après ton expérience, explique le mieux
qu'on meure plus du cancer avec un bas revenu : le retard au diagnostic,
l'accès au traitement, ou la survenue elle-même ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Vingt-quatrième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
L'enquête américaine a publié des « horloges épigénétiques » : des
résumés de la méthylation de l'ADN du sang, mesurés chez 2 532 adultes
de 50 ans et plus en 1999–2002, suivis ensuite 17 ans (271 décès par
cancer). C'est le premier jeu public que nous trouvons où revenu,
épigénome et décès par cancer sont connus chez les mêmes personnes.
Test E5, enregistré à l'avance, sept prédictions.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Les sept prédictions sont confirmées.
- Bas revenu, vieillissement épigénétique plus rapide (horloge
  GrimAge2) : corrélation −0,20 ; −0,14 à tabac égal.
- Ce vieillissement accéléré va avec plus de décès par cancer ensuite :
  rapport de risque 1,48 par écart-type ; 1,34 à tabac égal. Vrai chez
  les bas comme chez les hauts revenus.
- Il porte 29 % du lien entre revenu et décès par cancer.
- Vérifié après coup : en retirant ceux qui avaient déjà eu un cancer,
  il reste 1,25 ; chez les non-fumeurs seuls, 1,32 (75 décès).
- Ce n'est pas une preuve de cause. Une horloge est un marqueur. Et
  GrimAge contient par construction une estimation du tabagisme : la
  méthylation enregistre peut-être simplement la dose de tabac d'une vie
  mieux que le questionnaire.
- Rien sur les perturbateurs endocriniens ni sur l'enfant.

**3. Ce qui reste incertain, et pourquoi**
Sang et non tissu tumoral ; décès et non survenue ; tous cancers
confondus ; adultes américains de plus de 50 ans.

**4. Ma question pour toi**
Qu'une marque dans le sang annonce un décès par cancer quinze ans plus
tard, même chez des non-fumeurs : y vois-tu l'inflammation, une maladie
déjà là, ou autre chose ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Vingt-cinquième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Le mémo précédent annonçait un résultat positif : l'horloge épigénétique
GrimAge2 reliait bas revenu et décès par cancer, « même à tabac égal ».
J'ai fait décomposer cette horloge en ses dix composantes (test E6,
enregistré à l'avance). **Ce test corrige le précédent.**

**2. Ce que cela établit, et ce que cela n'établit pas**
- L'une des dix composantes est une estimation du tabagisme cumulé lue
  dans la méthylation. C'est elle qui porte l'essentiel du lien.
- Une fois cette estimation prise en compte, en plus du tabac déclaré et
  de la cotinine, l'horloge ne prédit plus le décès par cancer (1,07 ;
  0,85 à 1,35). Aucune des neuf autres composantes ne le prédit.
- Le « à tabac égal » du mémo précédent reposait sur le questionnaire :
  il sous-estimait le tabac. La méthylation mesure mieux la dose d'une
  vie que la déclaration.
- Ce qui reste vrai : le bas revenu laisse une trace dans la méthylation
  du sang au-delà du tabac (inflammation, fonction rénale, glycémie),
  mais cette trace-là n'annonce pas le décès par cancer dans ces données.
- La corpulence va nettement avec l'accélération de l'horloge ; le plomb,
  non.
- Chez les non-fumeurs, un signal faible subsiste (1,29 ; 1,02 à 1,63),
  sur peu de décès. Je ne le tiens pas pour établi.

**3. Ce qui reste incertain, et pourquoi**
Retirer d'une horloge l'une de ses propres composantes est en partie
circulaire ; mais le tableau composante par composante donne la même
réponse.

**4. Ma question pour toi**
Que la méthylation « se souvienne » du tabac mieux que le patient : est-ce
connu en clinique, et cela te paraît-il utilisable ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Vingt-sixième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Deux questions sur l'horloge épigénétique (test E7, enregistré à
l'avance) : comment le tabac la dérègle ; et vaut-elle mieux, pour
annoncer un décès par cancer, que les analyses de sang courantes ?

**2. Ce que cela établit, et ce que cela n'établit pas**
- Le tabac accélère l'horloge : en médiane −2,1 ans chez les
  non-fumeurs, −0,2 chez les anciens fumeurs, +5,5 chez les fumeurs.
- L'effet suit la dose (cotinine : corrélation +0,37).
- Après l'arrêt, l'avance diminue : +2,4 ans moins de cinq ans après,
  −1,9 plus de trente ans après. Vingt ans après, une petite trace
  reste. Les quatre autres horloges réagissent aussi au tabac.
- Comme indicateur, c'est décevant. Une fois connus l'âge, le sexe, le
  tabac déclaré et la cotinine, ni l'horloge ni onze analyses courantes
  (numération, albumine, créatinine, glycémie, CRP, HbA1c) n'améliorent
  le classement des personnes (gain de 0,001 à 0,002).
- Le dixième des personnes au score le plus haut ne contient que 14 %
  des décès par cancer. Ce n'est pas un test de dépistage.
- Ce sont des personnes différentes comparées à un instant, non des
  personnes suivies : « l'horloge ralentit » est une lecture.

**3. Ce qui reste incertain, et pourquoi**
199 décès : un petit gain a pu échapper. Décès tous cancers confondus,
non diagnostics.

**4. Ma question pour toi**
Parmi les analyses courantes, seul le volume globulaire moyen ressort
(1,26 par écart-type, à tabac égal). Est-ce l'alcool, selon toi ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Vingt-septième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Deux questions (test E8, enregistré à l'avance) : la corpulence
accélère-t-elle l'horloge épigénétique ; et une horloge débarrassée du
tabac annonce-t-elle le décès par cancer ?

**2. Ce que cela établit, et ce que cela n'établit pas**
- Chez les 1 093 personnes n'ayant jamais fumé, l'horloge avance à chaque
  palier d'IMC : −3,3 ans (18,5 à 25), −2,6 (25 à 30), −1,9 (30 à 35),
  −0,4 (35 et plus).
- Le tour de taille donne la même chose (corrélation +0,21 à tabac égal).
- Il y a une mémoire du poids : à IMC actuel égal, l'IMC d'il y a dix ans
  compte encore (+0,13).
- Les composantes de l'horloge qui portent ce lien sont les estimations
  de leptine, CRP, PAI-1 et HbA1c.
- Le pas vers le cancer n'est pas montré. À tabac égal : IMC 1,13 ;
  horloge de Horvath (non construite sur le tabac) 1,15 ; à cinq ans et
  plus 1,15 ; chez les non-fumeurs 1,18. Tous les intervalles contiennent
  1.
- Rien ici ne peut montrer que l'horloge « induit » un cancer : une
  seule prise de sang, un marqueur.

**3. Ce qui reste incertain, et pourquoi**
Moins de 200 décès : un effet de 1,15 n'est ni montré ni exclu. Les
cancers liés à l'obésité ne peuvent pas être isolés dans le fichier
public. Les poids passés sont déclarés de mémoire.

**4. Ma question pour toi**
Les personnes ayant perdu 5 % de leur poids dans l'année ont une horloge
plus rapide. Y vois-tu une maladie débutante plutôt qu'un effet du poids ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Vingt-huitième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
J'ai demandé un regroupement de tout ce qui précède : huit vagues de
l'enquête américaine (1999–2014), 37 763 adultes sans cancer antérieur,
1 230 décès par cancer, avec cette fois deux journées d'alimentation.
Vingt-cinq facteurs, chacun estimé vague par vague puis regroupé (test
E9). Une synthèse en français est dans `docs/SYNTHESE-E1-E9.md`.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Le test enregistré a échoué sur un contrôle (trop peu de décès dans la
  dernière vague). Les chiffres viennent d'une seconde passe, déclarée
  après coup, plus faible.
- Tabac : fumeur 2,88 (2,38–3,49), ancien fumeur 1,47, cotinine 1,49.
- À tabac égal, trois analyses courantes résistent à la correction pour
  25 tests : indice de distribution des globules rouges 1,23, albumine
  0,80, CRP 1,17.
- Probables, sans résister à la correction : bas revenu 1,43, obésité
  1,23, tour de taille 1,10.
- Alimentation : aucun nutriment ne passe. Fibres (0,92) et vitamine C
  (0,94) vont dans le sens attendu, sans plus.
- Pour classer les personnes, seul le tabac ajoute à l'âge et au sexe.
  Ni la corpulence, ni l'alimentation, ni dix analyses de sang.
- Aucun de ces marqueurs ne détecte un cancer : ce sont des décès, des
  années après une seule prise de sang.

**3. Ce qui reste incertain, et pourquoi**
Huit vagues d'une même enquête ne sont pas huit études indépendantes.
Les groupes d'aliments n'ont pas pu être analysés.

**4. Ma question pour toi**
IDR élevé, albumine basse, CRP élevée : y lis-tu un cancer déjà là et
non diagnostiqué, ou un terrain général ? Ces trois signes restent
présents quand on écarte les deux premières années de suivi.

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Vingt-neuvième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Nous sommes partis de ton idée : tabac et obésité ne sont que des
habitudes de vie ; ce qui compte, c'est ce qu'ils dérèglent dans le
corps. Test E10, en deux parties : quelles mesures sanguines « portent »
le lien entre tabac ou obésité et décès par cancer ; et des modèles
d'intelligence artificielle plus élaborés font-ils mieux qu'une formule.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Comme pour E9, le test enregistré a échoué sur un contrôle (563 décès
  pour une barre de 600). Il s'est arrêté avant tout résultat ; la
  seconde passe reste donc à l'aveugle.
- Tabac : le cadmium du sang porte 42 % du lien (25 à 59) ; le plomb
  8 % ; l'inflammation 7 % ; le reste presque rien. Toutes les mesures
  ensemble : 59 %.
- Attention : le cadmium est un cancérogène, mais il s'accumule aussi à
  chaque cigarette et reste des dizaines d'années. Il mesure donc la
  dose mieux que « fumeur ». Biologie ou meilleure mesure : ces données
  ne peuvent pas trancher. C'est la leçon de l'horloge, encore.
- Obésité : la CRP porte 43 %, l'albumine 35 %, la GGT 20 %, avec des
  intervalles très larges. La glycémie, l'HbA1c, les triglycérides et
  l'acide urique : rien. L'inflammation plutôt que le sucre.
- Modèles : des arbres renforcés ne font pas mieux qu'une formule sur
  les mêmes 34 variables, et ces 34 variables ne font pas mieux que
  l'âge, le sexe et le tabac. Le réseau de neurones a échoué à
  apprendre : c'est mon réglage qui est en cause, pas la méthode.
- Les vrais intermédiaires supposés — mutations, hormones dans les
  tissus, inflammation locale — ne sont pas mesurés dans l'enquête.

**3. Ce qui reste incertain, et pourquoi**
Une prise de sang faite en même temps que la mesure de l'exposition ne
dit pas ce qui précède quoi. Et le lien obésité-cancer est faible
(1,24), ce qui rend les parts instables.

**4. Ma question pour toi**
Inflammation et foie (CRP, albumine, GGT) plutôt que glycémie pour
l'obésité : est-ce ce que tu attendais ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Trentième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Deux tests. E11 : les perturbateurs dosés annoncent-ils un décès par
cancer ensuite ; tous les marqueurs épigénétiques ensemble ajoutent-ils
au tabac ; des modèles d'IA bien réglés font-ils mieux. E12 : la
réplication d'un résultat tentant de E11.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Sur dix produits (bisphénol A, deux phtalates, quatre pesticides, deux
  perfluorés, plomb), aucun ne passe la correction pour dix tests. Avec
  120 à 180 décès par produit, seul un effet fort était visible.
- Un phtalate (MnBP) donnait 1,21 (1,04–1,41), et résistait aux
  ajustements. C'était exactement notre hypothèse de départ.
- Je l'ai donc fait prédire dans les vagues 1999–2004, jamais utilisées
  pour cela (200 décès) : 1,04 (0,91–1,20). Non retrouvé. Le premier
  chiffre était très probablement le hasard parmi dix tests.
- Les 29 marqueurs épigénétiques ensemble n'ajoutent rien au tabac.
- Arbres renforcés, réseau de neurones (qui apprend, cette fois),
  formule avec courbes, moyenne des trois : aucun ne fait mieux qu'une
  formule simple, et 34 variables ne font pas mieux que l'âge, le sexe
  et le tabac.
- La génétique ne peut pas être testée : l'enquête ne publie pas de
  données génétiques. D'après une étude de jumeaux nordiques (résumé
  seulement), l'hérédité expliquerait un tiers des écarts de risque.

**3. Ce qui reste incertain, et pourquoi**
Un effet faible d'un perturbateur (rapport de 1,1) ne peut pas être
exclu. Un prélèvement d'urine reflète un jour ou deux.

**4. Ma question pour toi**
Un tiers d'hérédité, et un tabac qui domine le reste : la part laissée
aux expositions diffuses te paraît-elle forcément petite, ou seulement
mal mesurée ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Trente et unième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Nous avons inversé la démarche, comme tu le suggérais : au lieu de
chercher dans les données, écrire d'abord un modèle biologique, puis le
confronter aux données. Modèle à étapes (Armitage et Doll) : un cancer
demande k événements rares successifs ; le cadmium, qui s'accumule,
accélère les premiers ; l'inflammation favorise la suite. Test E13 :
réglé sur 1999–2004, lu sur 2005–2014 sans rien retoucher.

**2. Ce que cela établit, et ce que cela n'établit pas**
- k = 5,7 : environ six étapes, dans la fourchette classique.
- Sur 2005–2014 : 502 décès par cancer observés pour 553 attendus
  (rapport 0,91). Le modèle en prévoit 9 % de trop.
- Il classe les personnes un peu mieux qu'une formule avec âge, sexe et
  tabac déclaré (0,853 contre 0,848).
- Mais une formule sans aucune biologie, avec les mêmes trois mesures,
  fait exactement aussi bien. Le gain vient des mesures (cadmium,
  inflammation), pas de la forme du modèle.
- Hérédité : l'enquête ne demande pas les cancers des parents,
  grands-parents, oncles et tantes. Elle ne relève que le cancer de la
  prostate chez les hommes de la famille. Ceux qui en déclarent ont deux
  fois plus souvent un cancer de la prostate eux-mêmes (1,96 ; 1,36 à
  2,72). Pour le décès par cancer en général, rien n'est montré.
- Un modèle qui prédit bien n'est pas pour autant vrai, et il a été
  écrit en connaissant les résultats précédents.

**3. Ce qui reste incertain, et pourquoi**
Le cadmium mesure aussi la quantité fumée. Les 9 % de trop viennent
peut-être de la baisse de la mortalité par cancer avec le temps ; ce
n'est pas testé.

**4. Ma question pour toi**
Six étapes pour un cancer : est-ce une image que tu utilises encore, ou
la biologie des tumeurs l'a-t-elle remplacée ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Trente-deuxième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Dans le dernier mémo, je supposais que les 9 % de décès prévus en trop
venaient de la baisse de la mortalité par cancer au fil des années. Nous
l'avons testé (E14), et nous avons continué le modèle biologique : les
années fumées y comptent comme du temps biologique ajouté.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Mon explication ne tient pas. À âge, cadmium et inflammation égaux,
  aucune baisse au fil du calendrier n'apparaît (le terme va même dans
  l'autre sens, intervalle passant par zéro).
- L'écart suit le temps écoulé depuis l'examen. Les deux premières
  années, il y a 0,60 décès par cancer observé pour 1 attendu ; de deux
  à cinq ans 0,82 ; ensuite 1,11 et 1,04. Les personnes examinées
  n'avaient pas de cancer connu et étaient assez bien pour venir.
- La correction que j'avais enregistrée (une marche de deux ans) était
  trop grossière et n'a pas amélioré la prévision. Prédiction réfutée.
- Chaque année fumée compte comme 0,25 année d'âge de plus (0,15 à
  0,35). Trente ans de tabac à 60 ans : un « âge effectif » de 67 ans
  dans le modèle. C'est une sortie de modèle, pas une mesure.
- Le classement s'améliore un peu (0,857 contre 0,851). Une formule sans
  biologie, avec les mêmes mesures, fait pareil.
- Le terme métabolique (tour de taille, gamma-GT, hémoglobine glyquée)
  n'est pas montré.

**3. Ce qui reste incertain, et pourquoi**
Dans ces données, l'année du calendrier et le temps depuis l'examen
avancent ensemble ; ils sont mal séparés. « Pas de baisse visible » ne
veut pas dire que la mortalité par cancer n'a pas baissé : la baisse
nationale vient en grande partie du recul du tabac, que le modèle porte
déjà dans ses mesures. Et il s'agit de décès, pas de diagnostics.

**4. Ma question pour toi**
Un cancer qui tue dans les deux ans après un examen était-il, en
général, déjà là et décelable ce jour-là ? Et combien d'années de suivi
écarterais-tu au début pour ne pas compter ces cas ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Trente-troisième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Nous avons ajouté au modèle biologique l'effet d'entrée vu la dernière
fois : juste après l'examen, des décès par cancer manquent, puis ce
manque s'efface. Test E15 : réglé sur 1999–2004, lu sur 2005–2014.

**2. Ce que cela établit, et ce que cela n'établit pas**
- À un an de l'examen, le modèle compte 47 % des décès par cancer
  attendus pour l'âge ; à deux ans 63 % ; à cinq ans 88 %.
- Sur 2005–2014 : 457 décès observés pour 482 attendus, rapport 0,95
  (0,86 à 1,03). L'excès de 9 % est ramené à 5 %, et n'est plus
  distinguable de zéro.
- En écartant simplement les cinq premières années de suivi, sans terme
  d'entrée : même rapport, 0,95 (0,85 à 1,06).
- Les années fumées gardent le même poids : un quart d'année d'âge par
  année fumée (0,15 à 0,35).
- Cela ne montre pas que le modèle est vrai, ni une cause.

**3. Ce qui reste incertain, et pourquoi**
La forme de ce terme a été choisie après avoir vu les données du test
précédent ; seuls ses nombres sont appris à l'avance. Le délai de 2,7
ans est très imprécis (1 à 7 ans) et n'est pas une durée de maladie.

**4. Ma question pour toi**
Un délai de deux à trois ans entre un examen sans cancer connu et le
retour à une mortalité par cancer « normale pour l'âge » : est-ce
l'ordre de grandeur que tu attendrais ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Trente-quatrième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Nous avons essayé d'enrichir le modèle biologique avec quatre idées de
bon sens médical, selon une règle fixée à l'avance (test E16). Un mémo
de vulgarisation séparé te demande aussi ton avis d'ensemble.

**2. Ce que cela établit, et ce que cela n'établit pas**
- La quantité de cigarettes par jour : gardée. À durée égale, 40
  cigarettes par jour ajoutent une fois et demie plus de « temps » que
  10. Le soutien est faible.
- Un effet tardif du tabac, qui disparaîtrait vite à l'arrêt : non
  montré. Je m'y attendais pourtant.
- Une montée avec l'âge différente chez l'homme et chez la femme : non
  montrée.
- Une fragilité héritée que nous ne mesurons pas : non montrée.
- Le modèle reste juste (96 décès observés pour 100 prévus) mais ne
  prévoit pas mieux qu'avant.

**3. Ce qui reste incertain, et pourquoi**
« Non montré » n'est pas « absent ». Tous les cancers sont mêlés : un
effet propre au sein ou au poumon se dilue.

**4. Ma question pour toi**
Après l'arrêt du tabac, en combien d'années vois-tu le risque de cancer
baisser en pratique, et pour quels cancers ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier


## Trente-cinquième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
J'ai regardé les travaux récents sur la modélisation des cellules, puis
écrit notre modèle au niveau de la cellule (test E17) : une cellule
« initiée », son clone qui grandit lentement, puis une cellule maligne.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Dans ce modèle, le tabac agit surtout en faisant grandir plus vite le
  clone de cellules déjà altérées (un quart plus vite), plutôt qu'en
  créant la première altération. L'écart entre les deux lectures est net.
- Le modèle prévoit correctement les années suivantes (95 décès
  observés pour 100 prévus), y compris chez les anciens fumeurs, quel
  que soit le temps depuis l'arrêt.
- Il ne prévoit pas mieux que le modèle précédent. Les deux sont gardés.
- Rien n'a été mesuré dans des cellules : ce sont des nombres réglés sur
  des âges au décès.

**3. Ce qui reste incertain, et pourquoi**
Tous les cancers sont mêlés. Le résultat sur le tabac vient
probablement du poumon, sans que je puisse le vérifier. Les grands
modèles de « cellule virtuelle » publiés depuis 2025 ne sont pas
utilisables avec nos données ; je ne les ai lus qu'en résumé. J'ai aussi
corrigé après coup une ligne de comparaison fausse dans le journal (une
erreur d'unité de ma part) ; la conclusion ne change pas.

**4. Ma question pour toi**
L'idée qu'un cancérogène agit surtout en faisant proliférer des
cellules déjà altérées, plutôt qu'en les créant, correspond-elle à ce
que tu as vu et appris, pour le tabac et pour d'autres expositions
(alcool, hormones, inflammation chronique) ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier


## Trente-sixième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Dans le modèle écrit au niveau de la cellule, j'ai demandé où agit
chaque facteur (test E18) : sur la première altération, sur la
croissance du clone, ou sur le passage à la cellule maligne.
Inflammation, cadmium et tour de taille chez tous ; perturbateurs,
horloges épigénétiques et hérédité là où ils sont mesurés.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Pour l'inflammation, le cadmium et le tour de taille, les données ne
  permettent pas de dire sur quelle étape ils agissent.
- Le tour de taille est ajouté au modèle, avec un soutien faible. Je ne
  m'y attendais pas. Le modèle reste juste (94 décès observés pour 100
  prévus) et ne prévoit pas mieux.
- Aucun des neuf perturbateurs ou pesticides ne passe le seuil.
- Aucune des trois mesures épigénétiques ne passe le seuil.
- Un cancer de la prostate dans la famille ne va pas avec plus de décès
  par cancer en général (254 décès chez les hommes interrogés).

**3. Ce qui reste incertain, et pourquoi**
Chaque facteur est mesuré une seule fois, à l'âge adulte. Pour le
tabac, les dates de début et d'arrêt ont permis de le placer ; pour le
reste, il faudrait savoir depuis quand la personne est exposée.
« Aucun ne passe » veut dire non montré avec 100 à 250 décès, pas
absent.

**4. Ma question pour toi**
L'enquête demande aussi le poids à 25 ans et le poids le plus élevé
atteint. Pour le cancer, qu'est-ce qui compte le plus à ton avis : le
poids actuel, la durée de l'obésité, ou la prise de poids à l'âge
adulte ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier


## Trente-septième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Deux ajouts au modèle cellulaire (test E19) : le poids à 25 ans et le
poids le plus élevé atteint, pour dater l'obésité ; et le même modèle
réglé sur un seul organe, la prostate, avec l'hérédité.

**2. Ce que cela établit, et ce que cela n'établit pas**
- La durée d'obésité et le poids à 25 ans ne sont pas retenus.
- Le tour de taille, ajouté au mémo précédent, ne tient pas sur ce
  nouvel échantillon. Je le retire.
- Prostate : le tabac n'y est pas associé (c'était le contrôle
  attendu). Un parent masculin atteint l'est nettement.
- Le modèle réglé sur 1999–2006 attend 259 hommes atteints en
  2007–2014 ; il y en a 342. Il ne tient pas dans le temps pour cet
  organe.

**3. Ce qui reste incertain, et pourquoi**
Les diagnostics sont ceux que les hommes déclarent ; les hommes décédés
manquent ; un homme atteint connaît peut-être mieux les cancers de sa
famille. J'ai encore corrigé après coup une ligne fausse du journal (le
nombre attendu était calculé à l'âge du diagnostic) ; la conclusion ne
change pas. C'est la deuxième erreur de ce type en trois tests : je
renforce les contrôles.

**4. Ma question pour toi**
Entre 1999 et 2014, comment le dépistage du cancer de la prostate par
le PSA a-t-il évolué dans ta pratique ? Et l'effet d'un antécédent
familial te paraît-il plus fort chez l'homme jeune ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier


## Trente-huitième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
J'ai tenu compte du dépistage par PSA dans le modèle de la prostate, et
essayé d'autres pistes pour le décès par cancer : alcool, hépatites B
et C, papillomavirus, origines (test E20).

**2. Ce que cela établit, et ce que cela n'établit pas**
- Prostate : avec un seul nombre pour « diagnostiqué après 1990 », le
  modèle retrouve le nombre d'hommes atteints en 2007–2014 (342
  observés pour 324 prévus, contre 259 avant). Il sous-estime encore
  les hommes de moins de 70 ans.
- L'antécédent familial tient (×1,8).
- Alcool (forte consommation dans la vie, ×1,16) et hépatite C (×1,48) :
  dans le sens attendu, mais sous le seuil fixé. Non montrés.
- Hépatite B ancienne, anticorps contre le papillomavirus : rien.
- Les personnes nées hors des États-Unis meurent moins de cancer à âge
  et tabac égaux (×0,73).

**3. Ce qui reste incertain, et pourquoi**
Le nombre trouvé pour le dépistage (×5) n'en est pas une mesure : il
repose sur 19 diagnostics d'avant 1990, chez des hommes encore en vie
dix ans après. Tous les cancers restent mêlés pour l'alcool et les
virus. J'ai aussi trouvé un défaut dans un programme antérieur : environ
mille personnes « jamais fumeur régulier » avaient été écartées des
échantillons par erreur. Aucun chiffre n'est faux, mais je le signale.

**4. Ma question pour toi**
Quelles autres pistes te paraissent les plus sérieuses parmi : la vie
reproductive et les traitements hormonaux chez la femme, le diabète,
Helicobacter pylori, l'aspirine, le travail de nuit ? Et laquelle
écarterais-tu d'emblée ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier


## Trente-neuvième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
J'ai corrigé le défaut signalé au mémo précédent (environ 700 personnes
écartées par erreur) et relancé les sept tests concernés, de E14 à E20.
J'ai aussi préparé une maquette de questionnaire et une liste
d'expériences de laboratoire (voir question).

**2. Ce que cela établit, et ce que cela n'établit pas**
- Aucune des 56 conclusions ne change.
- Les chiffres bougent à peine : une année fumée compte pour 0,24 année
  d'âge au lieu de 0,25 ; le modèle cellulaire donne 94 décès observés
  pour 100 prévus au lieu de 95.
- Ce n'est pas une preuve de plus : ce sont les mêmes décès, relus.

**3. Ce qui reste incertain, et pourquoi**
Je n'ai pas relu pour ce même piège les programmes des tout premiers
tests (E1 à E9).

**4. Ma question pour toi**
J'ai rédigé une proposition (`docs/PROPOSITION-CARNET-ET-EX-VIVO.md`) :
un carnet de vie rempli par la personne, où chaque exposition est
datée. Si tu devais poser cinq questions datées à un patient pour
comprendre son risque de cancer, lesquelles choisirais-tu ? Et
lesquelles un patient ne saurait-il pas dater ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Quarantième envoi — 21 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Le modèle cellulaire suppose qu'un clone de cellules altérées grossit
de 9 % par an environ. Ce nombre était déduit des âges au décès, jamais
mesuré. J'ai cherché des données publiques où des clones sont suivis
chez les mêmes personnes. Je n'en ai trouvé que pour le sang :
l'hématopoïèse clonale, mesurée sur des prises de sang espacées de
plusieurs années (une cohorte sarde, Fabre et al., Nature 2022 ; une
biobanque hospitalière américaine, Mack, Pershad et al., Haematologica
2025).

**2. Ce que cela établit, et ce que cela n'établit pas**
- La vitesse médiane mesurée est de 7 % par an en Sardaigne (6 à 8 %)
  et de 4 % par an dans la biobanque (3 à 5 %). J'avais écrit d'avance
  « entre 4,4 et 17,6 % » : la première y est, la seconde est juste en
  dessous.
- Le nombre du modèle a donc la taille d'une vitesse réelle, un peu
  trop élevée.
- La vitesse dépend du gène muté (DNMT3A : 5 % ; TET2 : 8 % ; ASXL1,
  SF3B1, PPM1D : 10 %). Le modèle n'a qu'une vitesse.
- Un quart des clones rétrécissent.
- Cela n'établit pas que le modèle est juste : ce sont des clones du
  sang, pas d'un épithélium.

**3. Ce qui reste incertain, et pourquoi**
Je n'ai trouvé aucune table publique de clones d'organe, de polypes ou
d'organoïdes mesurés un par un pendant des années. Aucune des deux
tables ne donne le tabac : l'effet du tabac sur la croissance des
clones (un quart plus vite, selon le modèle) reste non vérifié.

**4. Ma question pour toi**
En pratique clinique, quelles lésions précancéreuses sont mesurées
plusieurs fois chez le même patient sans être retirées (polypes
surveillés, nodules pulmonaires, PSA répété, œsophage de Barrett) ?
Lesquelles donneraient, à ton avis, une vitesse de croissance fiable ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Quarante et unième envoi — 22 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
(Test E23.) J'ai cherché des pistes nouvelles à partir des travaux précédents, sur
l'énergie, la géométrie et la topologie. Dans le modèle cellulaire,
quatre facteurs : la taille (un corps plus grand a plus de cellules),
le pouls au repos, la LDH (lactate déshydrogénase, l'enzyme de la
fermentation lactique des tumeurs) et les calories d'une journée. Puis,
sur 10 336 tumeurs séquencées (MSK-IMPACT, Zehir et al., Nat Med 2017),
j'ai compté les combinaisons de gènes mutés que les tumeurs évitent,
avec un outil de topologie.

**2. Ce que cela établit, et ce que cela n'établit pas**
- La LDH va avec plus de décès par cancer : taux multiplié par 1,13
  par écart-type (1,06 à 1,20). C'est la seule piste qui passe le
  seuil.
- En retirant les décès des cinq premières années, l'effet est de
  1,10 (1,02 à 1,18) et passe juste sous le seuil. Les deux intervalles
  se recouvrent : je ne peux dire ni que la LDH précède le cancer, ni
  qu'elle vient de tumeurs déjà là.
- Taille : non montré. L'intervalle va de zéro à plus que la valeur
  publiée.
- Pouls : sous le seuil, et plus rien après cinq ans. Calories d'un
  jour : rien, comme prévu.
- Tumeurs : il existe trois fois plus de « vides » que le hasard n'en
  produit (un vide : par exemple quatre gènes dont chaque trio se
  rencontre, jamais les quatre). Mais un simple comptage le montre
  mieux que l'outil de topologie.
- Rien de cela ne s'applique à un patient.

**3. Ce qui reste incertain, et pourquoi**
La LDH et le pouls sont mesurés une seule fois. Une tumeur occulte les
élève tous les deux ; cinq ans d'écart ne suffisent peut-être pas à
l'exclure. Une combinaison de mutations absente peut être seulement
rare, et non létale pour la cellule. Les tumeurs viennent d'un seul
hôpital, avec un panel ciblé.

**4. Ma question pour toi**
Chez une personne sans cancer connu, une LDH un peu haute a beaucoup
de causes (hémolyse, foie, muscle, effort). Lesquelles faudrait-il
écarter, avec quelles autres analyses courantes, pour que ce signal
garde un sens ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Quarante-deuxième envoi — 22 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Pas de nouveau calcul sur des données. J'ai élargi l'outil qui porte le
modèle cellulaire, en m'appuyant sur ce que d'autres équipes ont publié
(Moolgavkar, Luebeck, Meza ; Blundell pour le sang). Il sait
maintenant : compter plusieurs événements rares avant que le clone ne
démarre ; décrire le clone lui-même (sa chance de s'éteindre, sa
taille, combien sont visibles à un âge donné) ; prendre une dose qui
change ou un effet qui s'estompe après l'arrêt. Chaque nombre y porte
sa source.

**2. Ce que cela établit, et ce que cela n'établit pas**
- L'outil est vérifié par dix-neuf tests de calcul. Ce n'est pas une
  vérification biologique.
- Les âges des cancers ne fixent que trois combinaisons de nombres.
  Deux biologies différentes donnent le même risque à tout âge. C'est
  connu des spécialistes depuis 1997 ; je l'ai maintenant sous les
  yeux.
- La plupart des clones s'éteignent par hasard. Ceux qu'on voit sont
  les survivants, plus gros que la moyenne. Ma comparaison du mémo 40
  (9 % par an contre 7 % et 4 % mesurés) est donc moins directe que je
  ne l'avais écrit.

**3. Ce qui reste incertain, et pourquoi**
Pour passer d'un risque à un nombre de lésions visibles, il manque un
nombre que les âges ne donnent pas : la fréquence de division des
cellules du clone. Je n'ai pas trouvé de table vérifiée par organe.

**4. Ma question pour toi**
L'outil peut maintenant prédire un nombre de polypes à un âge donné,
ou la part des personnes porteuses d'un clone. Quelles observations
faites avant tout cancer te paraissent les plus fiables pour le mettre
à l'épreuve : le nombre d'adénomes à la coloscopie selon l'âge, les
nævus, les nodules thyroïdiens, autre chose ?

**5. Prochaine étape**
Aucune avant vos relectures.

Bien à toi,
Xavier

## Quarante-troisième envoi — 22 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Deux tests, annoncés à l'avance. Le premier (E25) branche sur le
modèle cellulaire six idées tirées de la littérature : la surveillance
immunitaire qui décline avec le thymus, le nombre de lymphocytes, le
rapport neutrophiles/lymphocytes, le ralentissement des clones après
70 ans, la longueur des télomères, un compteur de divisions lu dans la
méthylation. Le second (E26) construit, à côté du modèle biologique,
un modèle purement statistique avec les mêmes informations, puis un
modèle « dual » qui part du premier et n'apprend que l'écart. Un
troisième test, organe par organe, calcule encore.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Aucune des six idées n'améliore le modèle (31 158 adultes, 1 032
  décès par cancer). L'hypothèse d'un risque qui monterait au rythme
  de l'atrophie du thymus est rejetée sous la forme testée.
- Le modèle statistique et le modèle biologique prédisent presque la
  même chose sur des personnes non vues : observé/attendu 0,93 et
  0,94, même classement des personnes.
- Le modèle dual ne trouve rien à corriger.
- Cela n'établit pas que le système immunitaire ne compte pas : une
  numération un jour donné est une mesure pauvre. Et rien ici ne vaut
  pour un patient : il s'agit de la mort par cancer, tous organes
  confondus.

**3. Ce qui reste incertain, et pourquoi**
Je m'attendais à ce que le rapport neutrophiles/lymphocytes passe : il
est décrit partout comme un marqueur pronostique. Il ne passe pas. Je
ne sais pas si c'est parce que les globules blancs sont déjà dans le
modèle, ou parce que ce marqueur vaut surtout chez des malades déjà
diagnostiqués.

**4. Ma question pour toi**
Chez une personne sans cancer connu, une lymphopénie ou un rapport
neutrophiles/lymphocytes élevé te disent-ils quelque chose sur un
cancer à venir, ou seulement sur un cancer déjà là ?

**5. Prochaine étape**
Consigner le test par organe quand il sera fini. Rien d'autre avant
vos relectures.

Bien à toi,
Xavier

## Quarante-quatrième envoi — 22 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
Le test organe par organe (E24) a fini de calculer. Il ajustait le
modèle cellulaire sur dix cancers déclarés par les personnes, puis le
confrontait aux nombres de cellules souches de Tomasetti et
Vogelstein, lus dans une transcription non officielle.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Rien : le test est non informatif. Un contrôle prévu à l'avance a
  échoué (pour la prostate, je ne retrouve pas le nombre du test
  précédent). J'avais mal écrit ce contrôle : il comparait deux
  réglages différents du modèle.
- Pour le col de l'utérus et l'ovaire, l'ajustement bute sur la limite
  autorisée : ce modèle, tel que réglé, ne convient pas aux cancers de
  l'adulte jeune.
- À titre de pistes seulement : dans huit organes sur dix, les
  diagnostics sont plus fréquents à partir de 1990 à âge égal, ce qui
  ressemble à un effet de dépistage ; et le risque suit à peu près le
  nombre de divisions des cellules souches (corrélation de rang 0,55
  sur huit organes, non significative).

**3. Ce qui reste incertain, et pourquoi**
Tout l'organe par organe. Les cancers sont déclarés par les personnes
vivantes : ceux qui tuent vite manquent.

**4. Ma question pour toi**
Pour le cancer du col, déclaré surtout par des femmes jeunes, les
personnes distinguent-elles un cancer invasif d'une lésion
précancéreuse traitée ? Si non, cette ligne de l'enquête n'est pas un
cancer au sens du modèle.

**5. Prochaine étape**
Décider si je refais ce test proprement. Rien avant vos relectures.

Bien à toi,
Xavier

## Quarante-cinquième envoi — 22 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Merci pour ta lecture de vive voix. C'est la première relecture
  humaine du programme. Je l'ai fait mettre par écrit, point par point,
  dans `docs/RELECTURE-Dr-Maurin-2026-11-22.md`. Tu ne l'as pas relu :
  tant que tu ne l'as pas corrigé, c'est « ce que j'ai compris ».
- L'organe par organe a été refait proprement (E24-b), en laissant
  chaque organe choisir son taux de conversion.
- Le livre a un nouveau chapitre qui explique le modèle dual pas à
  pas, avec des dessins et de petits programmes.

**2. Ce que cela établit, et ce que cela n'établit pas**
- Tu m'as corrigé sur les marqueurs. J'avais écrit « aucun marqueur ne
  détecte un cancer ». Je n'avais testé aucun marqueur tumoral (PSA,
  antigène carcino-embryonnaire) : je ne pouvais donc rien en dire.
  La phrase est réécrite.
- Tu m'as corrigé sur les perturbateurs. Tout le monde est exposé, et
  l'effet ne suit pas forcément la dose. Mes tests comparaient des
  doses et supposaient un effet régulier. « Non montré » reste vrai,
  mais c'est plus faible que je ne l'avais écrit : la forme que tu
  décris n'a pas été cherchée.
- Tu m'as donné une lecture du revenu que le modèle n'avait pas : les
  personnes à bas revenu sont prises plus tard et moins soignées. Mon
  critère est le décès ; cet écart peut donc ne rien devoir aux
  cellules.
- Tes avis rejoignent les données sur le bio, la durée du tabac,
  l'horloge épigénétique, le cadmium et l'inflammation de l'obésité.
- E24-b : les organes diffèrent nettement par la vitesse des clones
  (de 0,048 par an pour le mélanome à 0,198 pour la prostate), et un
  effet de détection depuis 1990 se voit dans six organes sur sept. Le
  lien avec les cellules souches n'est pas établi (huit organes).
  Trois organes ne suivent pas le modèle : col, utérus, ovaire.

**3. Ce qui reste incertain, et pourquoi**
- Tu dis que le lien entre perturbateurs et cancers hormonodépendants
  est prouvé. Mes données ne le montrent pas, mais elles mêlent tous
  les cancers et ne comptent que les décès. Je n'ai lu aucune source à
  l'appui : je ne l'écrirai pas dans un livre avant de l'avoir fait.
- Tu tiens pour vrais l'effet tardif du tabac, la fragilité héritée et
  l'immunité qui faiblit. Mes tests ne les ont pas retenus, avec une
  seule prise de sang par personne et sans antécédents familiaux.
- La transcription s'arrête au milieu de ta phrase sur les marqueurs.

**4. Ma question pour toi**
1. Quelle était la fin de ta phrase : quelqu'un qui a un marqueur
   élevé fera-t-il un cancer ?
2. Le seuil de 15 cigarettes par jour : d'où vient-il, et pour quels
   cancers ?
3. Pour quels perturbateurs et quels cancers dis-tu « prouvé » ? Une
   ou deux références, et je les lis.
4. Veux-tu relire le compte rendu et le corriger à la main ?

**5. Prochaine étape**
Quatre tests tirés de tes remarques sont proposés, aucun lancé : un
seuil à 15 cigarettes ; un effet des perturbateurs qui ne suit pas la
dose, et les mélanges ; la gamma-GT ; le bio à quantité de fruits et
légumes égale. Ils viendront après les six tests déjà préparés.

Bien à toi,
Xavier

## Quarante-sixième envoi — 22 novembre 2026

Cher Henry, chère Aurélia,

Ce mémo est pour vous deux. Il dit une chose que vous devez savoir
avant tout le reste, puis il résume le week-end en mots simples.

**1. Ce qui a été fait depuis le dernier mémo**
- **Le travail est publié, avec vos deux noms.** Depuis ce dimanche
  22 novembre 2026, les quatre livres et une copie du dépôt sont sur
  Zenodo, une archive scientifique publique :
  https://doi.org/10.5281/zenodo.24307467. Les auteurs sont, dans cet
  ordre : Xavier Callens, Aurélia Callens, Henry Maurin.
- C'est moi qui ai décidé de publier, et de publier sous nos trois
  noms. Une publication sur Zenodo ne se retire pas : vos noms y
  resteront. Je vous le dis donc clairement, et tout de suite.
- La page de publication et la première page de chaque livre disent
  exactement où nous en sommes : texte rédigé par une intelligence
  artificielle sous ma direction ; non évalué par des pairs ; Henry a
  commenté les mémos de vive voix ; personne n'a encore lu les livres,
  les calculs ni les démonstrations.
- Les remarques d'Henry sont dans les livres, dans une section à son
  nom, avec ce qu'elles ont corrigé.
- Une dernière série de six tests a été préparée ; quatre ont tourné.

**2. Ce que cela établit, et ce que cela n'établit pas**

*Ce qui tient, en mots simples.*
- **Le tabac.** Dans ces données, un fumeur meurt d'un cancer environ
  trois fois plus qu'une personne qui n'a jamais fumé, un ancien fumeur
  une fois et demie. C'est la durée qui pèse.
- **Un modèle du cancer écrit avec des cellules.** Trois nombres : une
  cellule est touchée une première fois ; sa descendance grandit
  lentement, en doublant à peu près tous les huit ans ; un jour une
  cellule devient maligne. Réglé sur des personnes examinées avant
  2005, il annonce le bon nombre de décès chez d'autres personnes, dix
  ans plus tard (94 pour 100 attendus).
- **Deux chemins, même réponse.** Un second modèle, purement
  statistique, qui ne sait rien des cellules, arrive au même nombre et
  au même classement. Nous les avons mis ensemble : c'est le « modèle
  dual ». Le second sert à surveiller le premier.
- **Les organes ne vont pas à la même vitesse.** Les descendances de
  cellules grandissent lentement pour le mélanome, vite pour la
  prostate. Et depuis 1990, à âge égal, on trouve plus de cancers dans
  six organes sur sept : c'est en bonne partie parce qu'on les cherche
  mieux.
- **Le tabac pèse plus sur le cancer que sur les autres causes de
  décès**, alors que l'inflammation et deux mesures du sang pèsent
  autant sur les autres décès : elles disent l'état général, pas le
  cancer en particulier. Ce dernier résultat est fragile.

*Ce qui n'a pas marché, et qu'il faut dire aussi.*
- **La question de départ.** Nous n'avons pas vu de lien entre les
  perturbateurs endocriniens mesurés et le décès par cancer. Henry
  nous a montré pourquoi ce « non » est faible : tout le monde est
  exposé, et l'effet ne suit pas forcément la dose. La question reste
  ouverte.
- **L'horloge épigénétique** enregistre surtout le tabac.
- **Acheter bio** ne va pas avec moins de pesticides dans les urines.
- **Les modèles compliqués** ne font pas mieux qu'une formule simple.
- **Six idées de biologie** ajoutées au modèle n'ont rien amélioré, et
  deux tests de la dernière série se sont arrêtés d'eux-mêmes : les
  données ne suffisaient pas pour répondre.
- **Rien ici ne dépiste un cancer**, et rien n'est un conseil de santé.

**3. Ce qui reste incertain, et pourquoi**
- Tout repose sur une enquête américaine, avec une seule prise de sang
  par personne, et sur le décès, pas sur le diagnostic.
- Aucun de vous n'a lu les livres. S'il y a une erreur de médecine ou
  de biologie, elle est maintenant publique. Une version 2 peut la
  corriger ; la version 1 restera visible.
- Henry tient pour prouvé le lien entre perturbateurs et cancers
  hormonodépendants. Je n'ai lu aucune source ; le livre dit que nos
  données ne le montrent pas, et pourquoi elles ne peuvent pas
  trancher.

**4. Ma question pour toi**
- *À tous les deux :* êtes-vous d'accord pour que votre nom reste sur
  la version 2 ? Si l'un de vous préfère être remercié plutôt
  qu'auteur, je le ferai dans la version suivante ; je ne peux pas
  l'enlever de la première.
- *Henry :* veux-tu relire la section qui porte ton nom, et le compte
  rendu de tes remarques ? C'est une page et demie.
- *Aurélia :* le chapitre « Le modèle dual, pas à pas » est fait pour
  toi : des images, cinq expériences de pensée, sept petits programmes
  à copier. Dis-moi où tu décroches.

**5. Prochaine étape**
Quatre tests tirés des remarques d'Henry sont en préparation : un
seuil vers quinze cigarettes par jour ; un effet des perturbateurs qui
ne suit pas la dose, et les mélanges ; la gamma-GT ; le bio à quantité
de fruits et légumes égale. Leurs résultats, avec vos corrections,
feront la version 2.

Merci à tous les deux. Ce travail porte vos noms parce qu'il vient
d'une conversation avec vous.

Bien à vous,
Xavier

## Quarante-septième envoi — 22 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- J'ai transformé quatre de tes remarques en tests écrits à l'avance,
  lancés une seule fois chacun.
- J'ai corrigé le compte rendu sur un point : les marqueurs sanguins
  que tu citais étaient des exemples, et la gamma-GT un signe indirect
  d'un foie qui fonctionne moins bien, pas un marqueur de cancer.
- Un test plus large, sur toutes les mesures d'une prise de sang
  courante, est en préparation.

**2. Ce que cela établit, et ce que cela n'établit pas**
- **Le bio, à quantité de fruits et légumes égale.** Tu avais raison
  sur le mécanisme. Les acheteurs de bio mangent plus de fruits et
  légumes, et plus on en mange, plus on porte de résidu de pesticide.
  Quand on compare à quantité égale, leur excès passe de +25 % à
  +14 %. La correction va dans ton sens ; elle ne suffit pas à montrer
  qu'ils en portent moins. Attention : je n'ai pas la quantité de
  fruits et légumes, seulement un substitut (fibres, vitamine C,
  potassium d'une journée).
- **La gamma-GT.** Elle va avec plus de décès par cancer (risque
  multiplié par 1,13 pour un écart habituel entre deux personnes),
  même en tenant compte de l'alcool. Mais elle va encore plus avec les
  autres décès. Elle dit donc l'état général, pas le cancer. Mon test
  ne l'a pas « gardée » : le lien est absent chez les personnes
  examinées avant 2005 et net après, et je ne sais pas pourquoi.
- **Le seuil de quinze cigarettes par jour.** Sans réponse. Un seuil
  et un effet qui monte régulièrement décrivent ces données aussi bien
  l'un que l'autre. Ce n'est ni pour ni contre toi.
- **Les perturbateurs à faible dose, et les mélanges.** Sans réponse.
  Avec 118 à 176 décès par produit, on ne peut lire que quatre produits
  sur neuf, et aucun ne montre de forme particulière. Le mélange n'a
  pas pu être testé du tout.

**3. Ce qui reste incertain, et pourquoi**
- Deux tests sur quatre n'ont rien pu dire. Ce n'est pas que tu aies
  tort : ces données sont trop petites pour ces questions.
- Pour les perturbateurs, il faudrait des cancers par organe et
  beaucoup plus de personnes. Je ne les ai pas.
- Pour la gamma-GT, la différence entre les deux périodes peut venir
  du hasard, d'un changement de dosage au laboratoire, ou des
  personnes examinées.

**4. Ma question pour toi**
1. Quelles autres mesures d'une prise de sang courante regarderais-tu
   en premier chez quelqu'un qui n'a pas encore de cancer connu ?
2. La gamma-GT change-t-elle beaucoup d'un laboratoire à l'autre, ou
   d'une époque à l'autre ?
3. Pour le seuil de quinze cigarettes : parlais-tu du cancer du poumon
   ou de tous les cancers ?

**5. Prochaine étape**
Le test sur le panel de biomarqueurs, puis une version 2 de la
publication avec ces résultats.

Bien à toi,
Xavier


## Quarante-huitième envoi — 23 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Le test sur une prise de sang courante est fait : 32 mesures, dont
  14 jamais regardées dans ce travail.
- J'ai ajouté un troisième modèle, entre le modèle statistique et le
  modèle des cellules : l'organe vu comme un réseau de cellules, avec
  le système immunitaire qui en élimine une partie.
- Trois tests de ce modèle, écrits à l'avance et lancés une seule fois
  chacun : sur les greffés et les personnes vivant avec le VIH, sur des
  images de tumeurs du sein, et sur des patients traités par
  immunothérapie pour un cancer de la vessie.

**2. Ce que cela établit, et ce que cela n'établit pas**
- **La prise de sang.** Aucune nouvelle mesure n'est gardée. Seule la
  largeur de distribution des globules rouges (RDW) va avec plus de
  décès par cancer, mais aussi avec les autres décès : elle dit l'état
  général. Les phosphatases alcalines ne tiennent pas.
- **Greffés et VIH.** Les cancers en excès chez les greffés prédisent
  bien ceux en excès chez les personnes vivant avec le VIH, à un facteur
  commun près. Mais la forme la plus simple du modèle est rejetée, et
  je ne vois pas que les cancers liés à un virus suivent une autre
  règle. Si le modèle est juste, l'effet des lymphocytes sur la mort
  par cancer est très petit, trop petit pour nos données : cela
  expliquerait nos résultats nuls. Cette partie découle surtout du
  calcul, ce n'est pas une preuve.
- **Tumeurs du sein.** La question de la « forme » de l'arrangement des
  lymphocytes dans la tumeur n'a pas pu être posée : le contrôle de mon
  outil a échoué, comme je l'avais annoncé avant de lancer le test. En
  revanche, les marqueurs propres au sein (récepteurs aux œstrogènes,
  HER2, sous-types) apportent de l'information sur la survie ; les
  marqueurs généraux (part de cellules immunitaires, lymphocytes CD8,
  Ki-67) n'ajoutent rien au-delà.
- **Immunothérapie (vessie).** Les répondeurs sont plus nombreux quand
  les lymphocytes entrent dans la tumeur (31 %) que quand ils restent
  au bord (25 %) ou sont absents (20 %). L'ordre prévu est là, mais
  l'écart est bien plus petit que prévu et peut venir du hasard. La
  charge en mutations de la tumeur, elle, compte nettement.

**3. Ce qui reste incertain, et pourquoi**
- Un seul essai, sans groupe témoin, pour l'immunothérapie : on ne
  sait pas si ces marqueurs disent la réponse au traitement ou
  seulement le pronostic.
- Les chiffres des greffés et du VIH sont recopiés d'articles ; je ne
  sais pas encore si j'ai le droit de publier ce tableau.
- Rien de tout cela ne dit quoi que ce soit pour un patient : ce sont
  des associations dans des groupes.

**4. Ma question pour toi**
1. Quand tu regardes une biopsie, la place des lymphocytes (dans la
   tumeur, au bord, absents) change-t-elle ce que tu en penses ?
2. Le RDW est-il, pour toi, un signe d'état général plutôt qu'un
   signe d'un organe en particulier ?
3. Chez les greffés que tu as suivis, quels cancers voyais-tu le plus ?

**5. Prochaine étape**
Mettre ces résultats dans les livres d'Aurélia, puis une version 2 de
la publication, quand j'aurai un nouvel accès à Zenodo.

Bien à toi,
Xavier

## Quarante-neuvième envoi — 23 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- J'ai voulu examiner l'idée que le stress, l'inflammation, les virus et les
  perturbateurs abîment le système immunitaire qui détruit les cellules mal
  mutées. J'ai cherché ce que dit la littérature (chaque référence est
  vérifiée) et j'ai relu nos anciens tests avec cette idée.
- Deux nouveaux tests, écrits à l'avance et lancés une seule fois.

**2. Ce que cela établit, et ce que cela n'établit pas**
- **Les virus.** C'est le seul cas où l'on tient toute la chaîne : le virus
  cause lui-même le cancer, et l'immunité le contrôle. Chez les greffés et
  les personnes vivant avec le VIH, les cancers dus à des virus augmentent ;
  ceux du sein, de la prostate et du côlon n'augmentent pas.
- **Le stress.** Chez la souris le mécanisme est solide. Chez l'humain,
  l'étude la plus rigoureuse (18 groupes de personnes) ne trouve rien une fois
  le tabac pris en compte.
- **L'inflammation.** La protéine C-réactive va avec plus de décès par
  cancer, mais elle va davantage encore avec les autres décès, et pour le
  côlon l'effet n'augmente pas avec la dose. Une tumeur cachée peut elle-même
  la faire monter.
- **Les perturbateurs.** Pour les PFAS, la baisse de la réponse aux vaccins
  est bien mesurée chez l'enfant, mais personne n'a montré que cette baisse
  prédit un cancer.
- **Notre test sur les lymphocytes.** Les personnes qui en ont peu (moins de
  1,1 milliard par litre) meurent plus souvent d'un cancer : 1,59 fois, ce qui
  retrouve le chiffre publié. L'excès est dans la queue basse. Mais elles
  meurent autant des autres causes : c'est un signe d'état général.
- **Notre test des facteurs.** Ni les PFAS, ni le cadmium, ni le plomb, ni
  la protéine C-réactive, ni l'hépatite C n'abaissent le nombre de
  lymphocytes dans cette enquête ; chacun va avec un peu plus. Cela ne dit rien
  de leur **fonction**, que je n'ai pas pu tester.

**3. Ce qui reste incertain, et pourquoi**
- Le fichier public ne dit pas de quel organe est le cancer : je ne peux pas
  isoler les cancers que l'immunité contrôle, où l'effet pourrait exister.
- Je compte des cellules, pas ce qu'elles font.
- Pour le stress, je n'ai pas de données où tester le lien avec les
  lymphocytes ici.

**4. Ma question pour toi**
1. Une numération de lymphocytes basse chez un patient âgé : y vois-tu plutôt
   un signe d'état général ou un signe de moindre défense contre les tumeurs ?
2. Les infections virales chroniques (hépatites, HPV) : lesquelles te
   semblent mériter qu'on les regarde en premier ?
3. Pour l'immunité, quelles mesures de **fonction** disponibles dans une
   étude de population te sembleraient les plus utiles ?

**5. Prochaine étape**
Mettre ces résultats dans les documents d'Aurélia, puis une version 2 de la
publication, quand j'aurai un nouvel accès à Zenodo.

Bien à toi,
Xavier

### Complément au mémo 49 — deux tests de plus sur la fonction immunitaire

**1. Ce qui a été fait.** Deux tests écrits à l'avance et lancés une seule fois, qui portent sur la
fonction immunitaire et non sur le nombre de cellules.

**2. Ce que cela établit, et ce que cela n'établit pas**
- **Les PFAS et les vaccins.** Chez les 12 à 49 ans, l'anticorps contre la rubéole est plus bas de
  8,8 % à chaque doublement de la somme des PFAS (13 % chez les adolescents, comme dans la
  publication de référence). L'anticorps contre l'hépatite B n'est pas plus bas. Un anticorps baisse,
  l'autre non.
- **La dépression.** Un score plus élevé au questionnaire PHQ-9 va avec un peu moins de lymphocytes et
  un rapport neutrophiles/lymphocytes un peu plus haut. L'effet est petit : aucun lien avec le cancer
  n'est établi, aucun décès n'a été lu.

**3. Ce qui reste incertain.** Un titre d'anticorps mêle réponse au vaccin, déclin dans le temps,
infection passée et génération de naissance. Je ne sais pas si ces petits écarts changent quoi que ce
soit à la surveillance des tumeurs.

**4. Mes questions pour toi**
1. Une baisse de 9 % du titre de la rubéole a-t-elle un sens clinique pour toi, ou est-ce dans la
   variation normale ?
2. Quel marqueur de la fonction immunitaire lierais-tu au cancer, parmi ceux qu'une enquête de
   population peut mesurer ?

Bien à toi,
Xavier

### Second complément au mémo 49 — un test génétique (E46)

**1. Ce qui a été fait.** Un test avec des données génétiques publiques et libres, écrit à l'avance et
lancé une seule fois : les personnes dont les gènes élèvent durablement le nombre de lymphocytes
ont-elles moins de cancers contrôlés par l'immunité (mélanome, lymphome) que de cancers peu contrôlés
(poumon, sein, côlon, prostate) ?

**2. Ce que cela établit, et ce que cela n'établit pas**
- **Résultat : non.** Le contraste n'est pas négatif, et un effet aussi grand que celui de la
  littérature (rapport 0,84) est exclu. Le côlon (0,90) et le sein (0,93) ont un risque un peu plus bas par
  écart-type, comme dans d'autres études.
- **Portée.** Il s'agit de différences génétiques à vie dans la zone normale, pas d'une lymphopénie
  acquise : cela ne contredit pas l'excès de mortalité par cancer chez les lymphocytes bas (E42).
- **Limite.** Un effet plus petit qu'un rapport d'environ 0,92 reste possible ; l'hypothèse sur les
  variantes qui agissent ailleurs que sur les lymphocytes a été fixée après avoir vu les puissances.

**3. Ma question pour toi.** Pour toi, un lymphocyte bas chez un patient âgé est-il plutôt la
conséquence d'une maladie ou d'un traitement, ou une faiblesse constitutionnelle ?

Bien à toi,
Xavier

---

## Cinquantième envoi — 12 décembre 2026

**Objet :** Programme oncologie et épigénétique — le volet statistique et le volet GPU réunis dans un même plan, point du 12 décembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Les modèles sur GPU (CellGemma, OrgaCell, OrgaGemma) ont été testés sous règles écrites d'avance : `docs/MODELES-T4-ETAT-2026-12-12.md`.
- Un indice de structure dans les co-mutations du cancer colorectal a été répliqué dans deux cohortes : `results/d234_colorectal_replication_20261212_facts.md`.
- Un document relie ce volet « par le bas » au modèle statistique et au modèle dual : `docs/INTEGRATION-HAUT-BAS-2026-12-12.md`.

**2. Ce que cela établit, et ce que cela n'établit pas**
Niveau C (calculé, non audité par un humain). Les gains des modèles GPU sont petits quand ils existent (par exemple +0,007 à +0,009 de corrélation), et deux tests sur des cellules plus éloignées ont échoué. La réplication colorectale tient sous sa règle, mais dans une des deux cohortes le panel de gènes choisi ne se distingue pas de panels tirés au hasard. Aucun lien entre le modèle statistique (E26) et les modèles GPU n'a encore été mesuré : le document propose trois étapes, aucune n'est faite.

**3. Ce qui t'est demandé**
Une question, dix minutes : le panel de la réplication est dominé par de très grands gènes (TTN, MUC16, SYNE1, RYR2), dont les mutations reflètent surtout la charge mutationnelle. Lirais-tu ce résultat comme un effet de charge mutationnelle plutôt que comme de la biologie du cancer colorectal ?

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Les textes, le code et les lectures sont produits par une IA ; aucun n'est
présenté comme relu par toi tant que tu ne l'as pas relu.
Les modèles GPU ont probablement vu à l'entraînement une partie des lignées testées. La base « AureliaDB » et le serveur « lia » ne sont pas encore branchés.

**5. Prochaine étape**
Entrer les résultats des deux volets dans le graphe des affirmations et vérifier qu'aucune réplication ne repose sur une population partagée.

Bien à toi,
Xavier

