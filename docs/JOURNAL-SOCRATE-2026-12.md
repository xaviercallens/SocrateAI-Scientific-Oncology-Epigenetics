# Journal du laboratoire Socrate — décembre 2026

## Cancer, épigénétique, modèles et vérification : ce que nous avons fait, ce que nous avons appris, où aller

*Version du 13 décembre 2026. Écrit par un modèle de langage (Claude), pour être lu à voix haute et discuté. Relu par le responsable du laboratoire ; pas encore relu par un second relecteur indépendant. C'est un document de recherche : il ne contient aucun conseil de santé et ne décrit aucun soin.*

---

## Comment lire ce journal

Ce texte est fait pour être écouté. Les phrases sont courtes. Les nombres sont arrondis quand le détail ne change rien. Chaque partie se termine par une idée à retenir. À la fin, vous trouverez des questions pour lancer la discussion, et un petit glossaire.

Une règle traverse tout le journal : **nous disons ce que nous avons mesuré, pas ce que nous espérions**. Quand un test a échoué, nous le disons. Quand un test a réussi de peu, nous le disons aussi, avec sa limite.

---

## Partie 1. D'où l'on part

### La question de départ

Le cancer est une maladie des cellules qui oublient leur rôle. Une cellule de foie reste une cellule de foie parce qu'elle garde en mémoire quels gènes allumer et lesquels éteindre. Cette mémoire ne tient pas dans la séquence de l'ADN elle-même. Elle tient dans des marques posées par-dessus : c'est l'**épigénétique**.

La marque la plus étudiée s'appelle la **méthylation**. Imaginez de petits drapeaux posés sur l'ADN. Là où il y a beaucoup de drapeaux, le gène est souvent éteint. Là où il y en a peu, il peut s'allumer. Quand ces drapeaux se dérèglent, une cellule peut perdre son identité. C'est l'une des portes d'entrée du cancer, à côté des mutations, qui sont des fautes dans le texte même de l'ADN.

Notre point de départ était donc simple : **peut-on mieux comprendre comment cette mémoire tient, et comment elle se perd, en combinant la biologie, les mathématiques et les nouveaux modèles d'intelligence artificielle ?**

### Le laboratoire

Le laboratoire Socrate est une association indépendante de type loi 1901. Il travaille avec trois dépôts de code :

- un dépôt privé pour l'oncologie et l'épigénétique, avec les données et les résultats ;
- un dépôt public, *Organon*, pour la méthode, réutilisable par d'autres ;
- un dépôt public pour la biologie formelle, c'est-à-dire des énoncés prouvés par ordinateur.

L'essentiel du travail de ces dernières semaines a été fait par des modèles de langage, sous la direction du responsable du laboratoire. Chaque fichier dit qui l'a écrit, y compris quand c'est une machine.

**À retenir :** nous ne cherchons pas un remède. Nous cherchons des connaissances qui restent vraies, avec la preuve de jusqu'où elles ont été vérifiées.

---

## Partie 2. La méthode, en une phrase

**On écrit la règle avant de regarder le résultat.**

C'est tout. Mais cela change tout. Voici la boucle que nous avons fait tourner, des dizaines de fois :

1. **Écrire la question et la règle de réussite**, avec un seuil chiffré. Par exemple : « le test réussit si le gain est d'au moins 0,0035, et si l'intervalle de confiance reste au-dessus de zéro ».
2. **Figer le code** par son empreinte numérique. Une empreinte, c'est une sorte de signature : si on change une seule lettre du programme, l'empreinte change. Personne ne peut donc modifier le test après coup sans que cela se voie.
3. **Lancer une seule fois. Analyser une seule fois.** Pas de « on relance parce que le résultat ne plaît pas ».
4. **Comparer au hasard.** Toujours. Si un résultat ne fait pas mieux que ce qu'on obtiendrait en tirant au sort, il ne vaut rien.
5. **Publier l'échec comme la réussite.**
6. **Écrire la suite** : ce que le résultat permet de tenter ensuite.

Pourquoi tant de précautions ? Parce que les outils modernes sont puissants. Plus un outil est puissant, plus il est facile de se tromper de façon convaincante. Un graphe joli, une courbe élégante, un modèle qui parle bien : tout cela peut donner l'illusion d'une découverte.

### Trois rivaux pour chaque résultat

Chaque fois qu'un modèle prétend savoir quelque chose, nous le comparons à trois rivaux :

- **le hasard apparié** : on remplace la vraie réponse par une réponse tirée au sort, mais qui ressemble à la vraie (même taille, même niveau d'expression) ;
- **le mauvais objet** : on donne au modèle la prédiction d'un autre gène, pour voir s'il fait mieux avec la bonne ;
- **une base sans modèle** : une méthode simple, sans intelligence artificielle, qui sert de plancher.

**À retenir :** la méthode compte plus que chaque résultat. Un test bien construit garde sa valeur, même quand il échoue.

---

## Partie 3. Les outils, expliqués simplement

### CellGemma : un modèle qui « imagine » une cellule

CellGemma est un modèle d'intelligence artificielle publié par Google, entraîné sur des millions de cellules. On lui décrit une cellule et une perturbation, par exemple « on éteint le gène X ». Il répond par une liste de gènes qui montent et de gènes qui descendent. C'est une prédiction de ce que la cellule va faire.

Nous l'avons fait tourner sur une carte graphique, un T4, pendant de longues nuits de calcul.

### Les expériences de référence : éteindre un gène et regarder

Pour juger le modèle, il faut de vraies mesures. Des équipes dans le monde ont publié des expériences où l'on éteint un gène à la fois dans des milliers de cellules, puis où l'on mesure tous les autres gènes. Cela s'appelle le **Perturb-seq**. Nous avons utilisé plusieurs de ces jeux publics : des cellules de leucémie (K562), des cellules T de lignée (Jurkat), des cellules de foie (HepG2), des cellules souches (iPSC), et des cellules T humaines primaires, prélevées chez des donneurs (CD4+).

### OrgaCell : les cellules dans leur tissu

OrgaCell regarde des coupes de tissu, où l'on mesure l'expression des gènes à chaque endroit. La question est : ce que l'on sait d'une cellule isolée se retrouve-t-il dans le tissu ?

### OrgaGemma : les métastases

OrgaGemma cherche à prévoir où un cancer va s'étendre, à partir des mutations de la tumeur, chez des milliers de patients de bases publiques.

### La topologie : la forme des données

La topologie étudie la forme : les trous, les boucles, les composants connectés. L'**homologie persistante** est une manière de compter ces formes dans un nuage de points. L'idée est séduisante : peut-être que la forme d'un réseau de gènes change quand une cellule devient cancéreuse.

### La géométrie et les graphes : qui est lié à qui

Un **graphe**, c'est un ensemble de points reliés par des traits. Les points peuvent être des gènes ; un trait peut dire « ces deux gènes sont souvent mutés ensemble chez les mêmes patients ».

La **courbure** d'un trait dit s'il est un pont entre deux régions ou s'il vit dans un quartier dense. Couper un pont sépare le graphe ; couper un trait au milieu d'un quartier ne change presque rien.

### L'espace latent : la carte intérieure du modèle

Quand un modèle lit une phrase, il la transforme en une longue liste de nombres. Cette liste est une position dans un espace à des milliers de dimensions : c'est l'**espace latent**. Deux choses que le modèle juge proches se retrouvent proches sur cette carte. La question est : cette carte intérieure reflète-t-elle la biologie réelle ?

### Le graphe de connaissance : la mémoire du laboratoire

Nous avons construit *OncoGraph*. C'est un graphe où chaque résultat est un point, relié à ses données, à ses patients, à ses concepts. Il dit qui a testé quoi, sur quelles données, et avec quel résultat. Une règle importante y est inscrite : une **réplication** n'est appelée ainsi que si elle utilise des patients différents. Refaire le calcul sur les mêmes données, c'est seulement une **reproduction**.

### Lean : des preuves vérifiées par ordinateur

Lean est un logiciel qui vérifie des démonstrations mathématiques, ligne par ligne. Si une preuve passe Lean, elle est juste, sans discussion. Nous l'utilisons pour les énoncés mathématiques de nos modèles, par exemple sur l'interrupteur épigénétique.

### Le solveur : faire avancer le temps

Un solveur d'équations différentielles fait avancer un système dans le temps. Nous avons utilisé une version moderne, écrite en Rust, de la bibliothèque SUNDIALS. Elle permet de simuler comment une marque épigénétique évolue jour après jour.

**À retenir :** chaque outil répond à une question différente. Le modèle propose. La statistique tranche. Lean garantit les mathématiques. Le graphe se souvient.

---

## Partie 4. Les mécanismes biologiques, sans jargon

### 4.1 La mémoire épigénétique est un interrupteur

Nous avons étudié un modèle mathématique simple de la méthylation. Chaque petit morceau d'ADN peut être dans trois états : marqué, non marqué, ou entre les deux. Des enzymes posent des marques ; d'autres les retirent. Les marques existantes attirent de nouvelles marques : c'est un effet d'entraînement, comme une rumeur qui se renforce.

Ce que montrent les mathématiques est frappant. Tant que le recrutement est assez fort, le système a **deux états stables** : tout marqué, ou presque rien. C'est un interrupteur avec une mémoire. Une cellule peut rester dans l'un ou l'autre état pendant des générations.

Mais si le recrutement passe **sous un seuil**, l'un des deux états disparaît. La mémoire est perdue. La cellule ne peut plus tenir son identité.

Nous avons prouvé des énoncés sur ce modèle avec Lean : 44 théorèmes, sans aucun trou dans les preuves. Puis le solveur a montré la même chose dans le temps : deux états finaux quand le paramètre vaut 1,03, 1,00 ou 0,97 ; un seul à partir de 0,95.

**Ce que cela suggère, prudemment :** une petite baisse d'efficacité d'une enzyme pourrait suffire à faire basculer une cellule, sans aucune mutation. C'est une prédiction qualitative. Elle reste à tester par une expérience. Ce n'est pas une découverte sur des patients.

### 4.2 Les mutations ne voyagent pas seules

Chez les patients atteints de cancer colorectal, certains gènes sont souvent mutés ensemble : TP53, APC, KRAS, et d'autres. Nous avons construit le graphe de ces co-mutations, avec les trente gènes les plus fréquents.

Puis nous avons coupé des traits de deux manières : selon la courbure, ou selon une mesure classique, la centralité. La question : laquelle des deux coupes fragmente le plus le réseau ?

Réponse : **couper selon la courbure fragmente davantage**. C'était un indice dans une première cohorte. Puis la règle a été écrite, et le test refait sur deux nouvelles cohortes indépendantes : 1 015 patients d'un hôpital chinois, et 534 patients de la base américaine TCGA. Il a réussi dans les deux.

Mais nous avons ajouté un contrôle : comparer notre panel de trente gènes à des panels de trente gènes tirés au hasard, de même fréquence de mutation. Dans la grande cohorte chinoise, notre panel fait nettement mieux que le hasard. Dans TCGA, il ne s'en distingue pas. L'effet est donc réel mais inégal. Un troisième type de cancer a été testé depuis : sur le cancer du sein (TCGA, 965 patientes), le test a échoué. La différence vaut 0, et le panel ne se distingue pas du hasard (p = 0,70). Les liens choisis sur une moitié des patientes n'existent presque pas dans l'autre moitié, car ces gènes sont rarement mutés hors de TP53 et PIK3CA. Ce n'est pas un effet inversé : le graphe du sein est trop clairsemé pour que le test ait une prise. La propriété reste donc, pour l'instant, propre au côlon.

**Ce que cela suggère :** la structure des co-mutations a une géométrie. Elle pourrait aider à comprendre quelles combinaisons de mutations comptent. Mais à ce stade, c'est une propriété d'un graphe, pas une information sur la survie ni sur un traitement.

### 4.3 Ce que le modèle sait d'une cellule

Quand on éteint un gène dans une cellule, CellGemma sait-il prévoir ce qui se passe ? Réponse nuancée.

- Dans les cellules qu'il a probablement vues pendant son apprentissage (K562, Jurkat, HepG2), **oui, un peu** : sa prédiction contient une information propre au gène éteint.
- Mélangée à la moyenne observée, sa prédiction améliore légèrement le résultat : environ +0,007 dans K562 et +0,009 dans Jurkat.
- Dans des cellules qu'il n'a probablement pas vues (cellules T primaires, cellules souches), **le mélange fait moins bien que la moyenne seule**. Quatre tests de suite ont échoué.

Nous avons cherché une cause technique. La limite de 700 mots de réponse ? Non : en 700 mots, le modèle cite environ 330 gènes, et l'analyse n'en garde que 250. Des réponses trop courtes ? Dans les cellules T primaires, 42 % des réponses s'arrêtaient après quelques gènes. Mais les écarter n'a rien changé. Un décodeur mieux adapté aux cellules immunitaires ? Il a fait pire.

**Ce que cela dit :** la connaissance du modèle est réelle, mais plus faible qu'une simple moyenne observée dès qu'on sort de son terrain d'apprentissage. Ce n'est pas un échec de l'approche. C'est une mesure propre du point de départ.

### 4.4 La carte intérieure du modèle

Nous avons extrait la carte intérieure du modèle pour 392 gènes : la position de chaque gène dans l'espace latent, à partir de la phrase qui le décrit. Puis nous avons posé la question : deux gènes proches sur cette carte ont-ils des effets proches quand on les éteint ?

Réponse : **oui, mieux que le hasard**, au dernier niveau du modèle. Mais une méthode toute simple, qui compare seulement les lettres des deux phrases, fait **deux fois mieux**. Autrement dit, le modèle n'ajoute rien à la phrase sur ce jeu de données. Il en perd même un peu.

Exemple concret : pour le gène MED17, une pièce du complexe « Médiateur » qui aide à lire les gènes, les huit plus proches voisins sur la carte sont presque tous d'autres pièces du Médiateur. C'est juste. Mais le texte seul trouve les mêmes.

### 4.5 Des bactéries dans les tumeurs et des cellules de défense

Un article récent, publié dans la revue PNAS en 2026, propose un mécanisme surprenant. Certaines bactéries du genre *Enterococcus*, trouvées dans des tumeurs du poumon, ne stimulent pas directement certaines cellules de défense, les cellules **MAIT**. Mais elles augmentent la présence d'une molécule, **MR1**, à la surface des cellules voisines. MR1 présente aux cellules MAIT de petites molécules venues des bactéries, liées à la fabrication de la vitamine B2. Plus de MR1 en surface, plus d'activation des cellules MAIT.

Un communiqué de presse a présenté ce travail comme « un composé de la vitamine B2 qui pourrait débloquer une défense cachée contre le cancer ». Ce raccourci va plus loin que l'article. Le composé n'est pas la vitamine B2 ; c'est un intermédiaire bactérien de sa fabrication. Les auteurs eux-mêmes disent que leurs données ne permettent aucune conclusion sur un bénéfice thérapeutique.

**Ce que nous avons fait :** nous avons rejoué l'article sur ses propres données publiques. Nous y revenons dans la partie 6.

**À retenir :** la biologie nous a donné trois mécanismes à tester : un interrupteur de mémoire, une géométrie des mutations, et un dialogue entre bactéries et cellules de défense. Les modèles d'IA nous ont donné une connaissance réelle mais faible.

---

## Partie 5. Ce que nous avons appris, en dix leçons

1. **Un résultat faible fixe un point sur une courbe.** Un gain de +0,007 n'a pas d'usage médical. Mais le test qui l'a produit peut être rejoué, inchangé, sur le prochain modèle. Chaque test devient une case d'un banc d'essai figé.

2. **Le hasard est le premier juge.** Plusieurs résultats séduisants ont disparu quand on les a comparés à des panels de gènes tirés au sort.

3. **La topologie seule ne suffit pas.** Notre première étude, en simulation, a montré qu'un descripteur de forme ne bat pas une méthode simple sans topologie. Un avantage annoncé dans une version précédente venait d'un défaut du simulateur. Nous l'avons publié.

4. **Le terrain d'apprentissage compte.** Un modèle sait des choses sur ce qu'il a vu. Hors de ce terrain, sa connaissance devient plus faible qu'une moyenne.

5. **Les causes techniques doivent être éliminées une par une.** La limite de longueur, les réponses courtes, le choix du décodeur : chacun a été testé, avec une règle écrite avant. Aucun n'expliquait l'échec.

6. **Le texte est un rival sérieux.** Une représentation toute simple des mots d'une phrase bat la carte intérieure du modèle. Tout test sur l'espace latent doit désormais comparer au texte, pas seulement au hasard.

7. **La puissance du test change la conclusion.** Notre premier rejeu de l'article sur MAIT utilisait un test simple : il ne trouvait aucun gène changé. Un test plus puissant, du type de celui des auteurs, en trouve 98. Nous avions écrit « nous ne pouvons pas conclure que leur figure est fausse ». C'était juste.

8. **Rejouer les articles sur leurs propres données est possible et instructif.** Deux articles récents, deux rejeux, des réponses nettes, en quelques heures.

9. **Les erreurs se corrigent par écrit.** Nous avons fait des erreurs : un lancement mal configuré, une commande mal enchaînée, un calcul qui manquait des gènes. Chacune est documentée, avec sa correction, sans réécrire l'histoire.

10. **La machine écrit vite ; la vérification doit suivre.** Tout ce travail a été produit par des modèles. Il doit être relu par des humains avant toute publication.

---

## Partie 6. Rejouer les articles des autres

### Pourquoi le faire

Chaque semaine, des articles annoncent des découvertes sur le cancer. Les communiqués de presse amplifient souvent les résultats. Nous avons voulu vérifier notre méthode sur des articles récents, à la mode, avec leurs propres données publiques. Si l'article tient, notre connaissance s'enrichit. S'il ne tient pas, nous l'apprenons proprement.

### Premier rejeu : les bactéries et MR1 (PNAS 2026)

L'article dit trois choses que l'on peut vérifier sur ses données de séquençage :

- **Cinq gènes liés à l'autophagie montent avec *Enterococcus* et pas avec *E. coli*.** Nous avons comparé ces cinq gènes à des milliers de groupes de cinq gènes tirés au hasard. Résultat : **confirmé**, très nettement.
- **La figure principale de gènes changés se reproduit-elle ?** Avec un test simple, non. Avec un test plus puissant, du type de celui des auteurs : **oui, 98 gènes**. Beaucoup sont toutefois des gènes peu exprimés ou non codants.
- **« L'ARN messager de MR1 n'est pas affecté. »** Faux, à la lettre. Il **baisse d'environ 27 %**, et le test plus puissant rend cette baisse très nette. Fait intéressant : cela ne contredit pas l'idée centrale de l'article. Si la molécule monte à la surface alors que son ARN baisse, le mécanisme passe bien par autre chose que la lecture du gène. L'argument en sort même renforcé, mais la phrase de l'article doit être corrigée.

### Second rejeu : une signature « neurale » dans le cancer du poumon (Cancer Communications 2026)

Un agent a cherché des candidats parmi les articles de 2026. Il en a vérifié cinq. Le premier retenu étudie 129 patients atteints d'un cancer du poumon traités par chimiothérapie et immunothérapie avant la chirurgie. Les auteurs proposent une liste de trente gènes liés aux nerfs. Quand cette signature est haute, les patients répondent moins bien au traitement.

Le piège classique, connu depuis 2011 : presque n'importe quelle liste de gènes peut sembler prédire l'évolution d'un cancer. Nous avons donc comparé la signature à dix mille listes de trente gènes tirées au hasard, de même niveau d'expression.

Résultat : **la signature fait nettement mieux que le hasard**. Son score de séparation vaut 0,74, contre 0,53 en moyenne pour les listes au hasard. Seules 4 listes sur 10 000 font aussi bien. Les nombres de l'article se retrouvent exactement.

Une incohérence a été relevée : l'article parle de prélèvements faits **après** le traitement, alors que la base publique parle de biopsies faites **avant**. Cela change le sens de l'énoncé. Si la mesure est faite avant, la signature pourrait prédire. Si elle est faite après, elle décrit ce qui reste de la tumeur. Il faudrait poser la question aux auteurs.

**À retenir :** deux rejeux, deux enseignements différents. Un article dont la conclusion principale tient mais dont une phrase est inexacte. Un autre dont la signature résiste au contrôle le plus classique de la discipline.

---

## Partie 7. L'intérêt médical, avec prudence

Rien de ce journal ne change un soin. Voici, honnêtement, ce que ce travail pourrait apporter à terme.

**Mieux trier les promesses.** Les rejeux d'articles sont utiles dès maintenant. Un médecin, un comité ou un patient qui lit un communiqué pourrait savoir si l'énoncé tient sur les données déposées. C'est peut-être l'apport le plus concret.

**Comprendre la perte d'identité des cellules.** L'interrupteur épigénétique donne une prédiction testable : une petite baisse d'efficacité d'une enzyme peut suffire à faire perdre la mémoire d'une cellule. Si une expérience le confirme, cela éclairerait certains cancers sans mutation dominante, et l'intérêt des médicaments qui agissent sur la méthylation.

**Lire les combinaisons de mutations.** La géométrie des co-mutations pourrait, un jour, aider à repérer les combinaisons qui structurent une tumeur. Aujourd'hui, ce n'est qu'une propriété de graphe.

**Anticiper la réponse aux immunothérapies.** La signature neurale et le dialogue entre bactéries et cellules MAIT touchent la même question : pourquoi certains patients répondent-ils et d'autres non ? Ce sont des hypothèses à tester dans des études cliniques, pas des outils de décision.

**De meilleures données.** Nous avons proposé un protocole de collecte : prélèvements datés, perturbations bien décrites, suivi des patients, consentement explicite. Sa mise en œuvre appartient aux médecins, aux comités d'éthique et aux patients qui consentent.

---

## Partie 8. Combiner les approches : OrgaCell, topologie, géométrie, graphes et espace latent

Chaque outil voit une partie du problème. Voici comment ils pourraient s'assembler, en sept couches.

- **Couche 0, les données** : expériences publiques, et plus tard des données collectées selon notre protocole.
- **Couche 1, le banc figé** : des tests rejouables à l'identique sur tout nouveau modèle.
- **Couche 2, la connaissance neuronale** : CellGemma et ses successeurs, qui proposent des prédictions et des cartes intérieures.
- **Couche 3, la structure** : le graphe de connaissance, la topologie, la géométrie des graphes de mutations, les voisinages dans l'espace latent.
- **Couche 4, la dynamique** : des équations qui avancent dans le temps, intégrées par le solveur.
- **Couche 5, le formel** : des énoncés prouvés par Lean.
- **Couche 6, le verdict** : registre, intervalle, comparaison au hasard, publication.

Un exemple de chaîne complète, à construire :

1. **OrgaCell** repère, dans une coupe de tissu, une région où des cellules perdent leur identité.
2. **CellGemma** propose quels gènes éteints pourraient produire ce profil.
3. **Le graphe des mutations** et sa **géométrie** disent si ces gènes forment un pont dans le réseau des co-mutations du cancer concerné.
4. **L'espace latent** et le **texte** proposent des gènes voisins à vérifier. Le texte sert de rival obligatoire.
5. **Le solveur** simule, avec le modèle d'interrupteur, si une petite baisse d'enzyme suffit à faire basculer la région.
6. **Lean** garantit que les seuils utilisés dans la simulation sont mathématiquement corrects.
7. **Le verdict** compare tout cela au hasard et le range dans le graphe de connaissance.

Chaque maillon peut échouer, et doit pouvoir échouer. C'est ce qui rend l'ensemble digne de confiance.

---

## Partie 8 bis. Deux entrées dans le même problème

**Du haut vers le bas (statistiques).** On part des données de patients et d'expériences publiques. On écrit une règle, on compare au hasard, on fige le résultat. C'est la voie des tests enregistrés, des rejeux d'articles et du graphe des co-mutations.

**Du bas vers le haut (mécanismes).** On part de la biologie d'une cellule. OrgaCell regarde les coupes de tissu, CellGemma prédit ce qui change quand un gène s'éteint, le solveur fait évoluer un interrupteur épigénétique dans le temps, et Lean vérifie les énoncés mathématiques.

**Là où les deux se rejoignent.** Une hypothèse née d'un mécanisme (par exemple une baisse d'enzyme qui fait basculer l'interrupteur) doit être testée par la voie statistique, avec un témoin au hasard. Une régularité trouvée dans les données (par exemple un graphe de co-mutations) doit pouvoir être expliquée par un mécanisme. Aucune des deux voies ne suffit seule. Les résultats actuels montrent surtout que la voie statistique peut dire non (le sein, la sonde latente), et que la voie mécaniste reste à confronter aux mesures.

---

## Partie 9. Pistes de recherche

### Pistes à court terme, faisables avec ce que nous avons

1. **Un test de la géométrie des co-mutations sur un cancer à forte charge de mutations** (poumon, mélanome). Le sein a échoué, faute de liens stables. Il faudrait un nouveau test enregistré.
2. **Prédire par les voisins.** Pour un gène, prédire l'effet de son extinction par la moyenne des effets de ses voisins, sur la carte du modèle et dans le texte. Simple, rapide, et cela dira si la carte intérieure sert à quelque chose.
3. **D'autres articles à rejouer.** Un seul candidat a été rejoué : la signature neurale. Deux autres sont repérés mais pas vérifiés : une étude de méthylation dans les syndromes myélodysplasiques et l'azacitidine, très proche de notre thème ; et une étude de phase 1 dans le cancer de l'ovaire, dont le résumé dit plus que les résultats.

---

*Note : cette version ne contient pas encore la projection sur les futures améliorations, la méthode et le manifeste détaillés, ni les questions de discussion et le glossaire. Ils sont décrits dans `docs/MANIFESTE-2026-12-FR-EN.md` et `docs/FRAMEWORK-SOCRATE-2026-12.md`.*
