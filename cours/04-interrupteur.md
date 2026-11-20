# Module 4 — L'interrupteur : un modèle mathématique

Rédigé par une IA, non relu. L'équation de ce module est un **jouet écrit
pour le cours**, pas un résultat du projet. Elle n'est pas originale : c'est
une variante simplifiée d'un modèle publié (Micheelsen et ses collègues,
2010), où la même condition apparaît. L'IA l'avait d'abord présentée comme
inventée ; la lecture de l'article a montré que non (voir la section 5).

**Question de départ.** Comment une simple boucle de renforcement peut-elle
donner deux états stables, et que se passe-t-il quand on affaiblit l'enzyme ?

## Objectifs

Tu sais ce qu'est un état stationnaire, stable ou instable ; ce que veut
dire bistable ; lire le résultat d'une simulation ; expliquer la différence
entre un calcul exact et un calcul approché.

## 1. Mettre la boucle en équation

Soit *m* la proportion de nucléosomes marqués, entre 0 et 1.

    vitesse de variation de m  =  a·m²·(1 − m)  −  b·m

- **a·m²·(1 − m)** : gain. Il faut un nucléosome non marqué (1 − m) et
  **deux** nucléosomes marqués qui coopèrent (m²). *a* mesure la force de
  l'enzyme qui écrit.
- **b·m** : perte. Chaque marque a une chance de disparaître ; *b* en
  mesure la vitesse.

On prend a = 16 et b = 3.

## 2. États stationnaires

Un **état stationnaire** est une valeur de *m* où la vitesse est nulle. En
factorisant :

    16·m²·(1 − m) − 3·m  =  −m·(4m − 1)·(4m − 3)

La vitesse s'annule pour m = 0, m = 1/4 et m = 3/4. Ce sont des fractions
exactes : on peut le vérifier à la main, sans ordinateur.

## 3. Stable ou instable

Regarde le signe de la vitesse de part et d'autre :

| *m* | entre 0 et 1/4 | entre 1/4 et 3/4 | au-dessus de 3/4 |
|---|---|---|---|
| vitesse | négative, *m* diminue | positive, *m* augmente | négative, *m* diminue |

- Autour de 0 et de 3/4, on y revient : états **stables**.
- Autour de 1/4, on s'en éloigne : état **instable**, c'est le **seuil**.

Deux états stables : le système est **bistable**. « Éteint » à 0, « allumé »
à 3/4. Après une réplication qui divise les marques par deux, 3/4 devient
3/8, encore au-dessus du seuil de 1/4 : la mémoire est conservée.

## 4. Pourquoi la coopération

Remplace m² par m (un seul nucléosome marqué suffit). L'équation devient
a·m·(1 − m) − b·m, qui n'a que deux états stationnaires, dont un seul
stable. Plus d'interrupteur. C'est, en miniature, la conclusion de Dodd et
de ses collègues en 2007 : sans coopération, pas de mémoire robuste.

## 5. Affaiblir l'enzyme

Si *a* diminue, les états 1/4 et 3/4 se rapprochent. Ils se rejoignent à
m = 1/2 quand a = 12, puis disparaissent : il ne reste que « éteint ». Il
existe donc une **valeur critique** de l'activité de l'enzyme. Au-dessus, la
mémoire tient ; en dessous, elle est perdue, et brutalement.

Dans le jouet, la mémoire existe quand a/b dépasse 4. L'article de
Micheelsen et de ses collègues (2010) écrit, pour un modèle à deux états
très proche, qu'il y a bistabilité quand leur rapport F dépasse 4 : c'est
la même condition, déjà publiée. Le projet a donc retiré cette famille de
modèles de sa liste : on ne redécouvre pas ce qui est connu.

C'est le type d'énoncé que le projet voudrait établir pour un modèle
réaliste : pas « autour de 12 », mais « exactement 12, et en voici la
preuve vérifiée par ordinateur ».

**Ce que le projet a obtenu depuis (20 novembre 2026).** Sur le modèle à
trois états retenu ensuite (sites non méthylés, à moitié méthylés,
méthylés), on a multiplié par un même facteur θ toutes les vitesses de
méthylation. Le calcul exact donne deux seuils : la mémoire n'existe que
pour θ entre 0,957 et 1,037 environ. En dessous, il ne reste qu'un état peu
méthylé ; au-dessus, un seul état très méthylé. Et l'ordinateur a vérifié
une preuve : pour tout θ jusqu'à 2/3, un seul équilibre possible.

Deux choses à retenir. D'abord, c'est le même phénomène que dans le jouet,
avec deux seuils au lieu d'un. Ensuite, la fenêtre est très étroite : 4 %
de variation suffisent à perdre la mémoire. Cela vient sans doute de la
façon dont nous avons choisi les constantes, et le projet l'écrit tel quel,
parce qu'un résultat qui affaiblit les précédents se publie comme les
autres. Rien de cela ne parle d'un médicament ni d'un malade.

*Question pour le carnet :* pourquoi un interrupteur biologique qui ne
tiendrait qu'à 4 % près serait-il un mauvais support de mémoire pour une
cellule ? Que faudrait-il mesurer pour savoir si le vrai système est plus
robuste ?

**Et dans de vraies cellules ?** Le projet a ensuite regardé deux expériences
publiées : des cellules de cancer en culture, traitées par un médicament qui
freine la méthylation, puis laissées tranquilles. Si chaque site était un
interrupteur à deux positions, certains resteraient déméthylés pour de bon.
Résultat : au 68e jour, un tiers des sites n'ont pas récupéré la moitié de
leur perte, mais ils **remontent encore**. La prédiction « ils ont cessé de
remonter », écrite à l'avance, est réfutée. C'est un retour lent, pas une
seconde position stable — du moins pour la plupart des sites.

Une suite, à prendre comme une piste : 3 % des sites ne remontent pas, et ce
sont **les mêmes** dans trois cultures et dans les clones d'un autre
laboratoire. Ils sont surtout dans des promoteurs riches en CpG (module 2),
souvent ceux de gènes du développement. L'analyse prévue à l'avance avait
échoué pour une raison technique ; celle-ci a été faite après, donc elle ne
compte pas comme preuve. Il faudra la refaire, annoncée à l'avance, sur
d'autres données.

Et c'est ce qui a été fait. Sur des données d'un autre laboratoire, avec un
autre médicament, annoncées à l'avance : dans la **même lignée** de
cellules, les mêmes sites sont de nouveau en retard (confirmé). Dans six
**autres lignées**, ils ne le sont pas (réfuté). Le retard ne tient donc pas
à la séquence d'ADN du site, puisqu'elle est presque la même d'une lignée à
l'autre. Il tient à quelque chose que cette lignée porte et transmet. Relis
la définition de l'épigénétique au module 2 : c'est exactement cela — à une
réserve près, que la question ci-dessous te fera trouver.

Dernière étape à ce jour : on a comparé ces sites aux marques des histones
(module 2) dans des cellules non traitées. Les sites qui reviennent sont
souvent dans des zones marquées H3K36me3, la marque des gènes en train
d'être lus ; les sites en retard n'y sont presque jamais (0,1 %). Mais le
test qui aurait montré que c'est bien la chromatine de la lignée qui décide
a échoué pour une des deux lignées. On sait donc avec quoi le retour va de
pair, pas encore ce qui le cause.

Puisque le modèle ne contenait pas cette marque, on la lui a ajoutée, de la
façon la plus simple : là où la marque est présente, la première étape de
méthylation va un peu plus vite (on ajoute un nombre σ à sa vitesse). Deux
résultats. Sur le papier : dès que σ dépasse environ 9 % de la vitesse de
base, la position « non méthylé » de l'interrupteur disparaît ; il ne reste
que « méthylé ». Dans les données : si c'est bien une enzyme, DNMT3B, qui
lit la marque, alors des cellules privées de cette enzyme doivent perdre
l'avantage. C'est ce qu'on observe : dans la marque, le retour au jour 68
passe de 98 % à 51 %. Il ne tombe pas à zéro — la prédiction la plus forte
est réfutée — et l'article d'origine avait déjà vu l'essentiel.

Dernière vérification, plus fine. Jusqu'ici un site était « dans la marque »
ou « dehors ». Mais la carte de la marque est faite de petits pics, et un
site peut être hors de tout pic avec des pics tout autour. Parmi ces sites
« voisins », le retour au jour 42 est de 82 % ; parmi ceux qui n'ont aucun
pic à moins de 2 500 bases, 23 %. Sans DNMT3B : 19 % et 14 %. La marque
compte donc au-delà des pics dessinés par le logiciel. Ce n'est pas une
preuve de cause : un voisinage riche en marque est aussi un gène très lu.

Alors, la marque ou la lecture du gène ? On a comparé des sites dont le gène
est lu *autant* (mesure d'ARN publique), avec ou sans marque. La marque
garde un avantage, mais réduit de moitié. Et dans l'autre sens — même
marque, gène plus ou moins lu — l'avantage est plus grand encore. Notre
prédiction (« la marque compte davantage ») était fausse. On ne sait pas
séparer les deux : c'est le résultat.

*Question pour le carnet :* pourquoi ne peut-on pas trancher en comparant
seulement des cellules existantes ? Quelle expérience trancherait ?

On a trouvé une telle expérience, publiée : des cellules de rein privées de
SETD2, l'enzyme qui pose la marque. Résultat décevant et instructif. Dans
ces cellules-là, presque rien ne revient après le médicament (10 % au
jour 39), et les cellules *sans* marque reviennent plus que les autres
(32 %). Ce que nous avions vu dans le côlon ne se retrouve pas dans le
rein. Le modèle n'en sort pas renforcé.

*Question pour le carnet :* dans le modèle, la marque est une « entrée » et
non une « boucle ». Quelle observation faudrait-il pour parler de boucle ?
(Indice : dans quel sens va la flèche entre la marque et la méthylation ?)

*Question pour le carnet :* une lignée cancéreuse a aussi ses propres
mutations et ses morceaux de chromosomes en trop ou en moins. Comment cela
pourrait-il donner le même résultat sans aucune « mémoire » ? Quelle mesure
permettrait de trancher ?

*Question pour le carnet :* un retour qui prend plus de cent jours et une
« mémoire », est-ce la même chose pour une cellule qui se divise une fois
par jour ? Quelle expérience distinguerait les deux ?

## 6. Le TP

Dans un terminal, depuis le dossier `cours/tp` :

    python3 interrupteur.py

Le programme fait quatre choses : il vérifie les trois états stationnaires
en fractions exactes ; il suit le système depuis plusieurs points de
départ ; il diminue *a* ; il ajoute du hasard, avec un petit nombre de
nucléosomes.

## 7. La preuve vérifiée par ordinateur

Tout ce module a été démontré dans le logiciel Lean, qui a contrôlé chaque
étape (`lean/ToySwitch.lean`, résultat dans `results/lean_gate_toy_log.txt`).
C'est un résultat connu et élémentaire : rien de nouveau, mais un exemple
complet de ce que « vérifié par ordinateur » veut dire. Tu peux ouvrir le
fichier et lire les énoncés sans lire les démonstrations. Leur traduction :

| Nom dans le fichier | Ce que l'énoncé dit |
|---|---|
| `toy_zeros` | pour a = 16 et b = 3, la vitesse est nulle exactement en 0, 1/4 et 3/4 |
| `toy_neg_low` | entre 0 et 1/4, la vitesse est négative |
| `toy_pos_mid` | entre 1/4 et 3/4, elle est positive |
| `toy_neg_high` | au-dessus de 3/4, elle est négative |
| `no_memory_below` | si a est inférieur à 4 fois b, la vitesse est négative partout : pas de mémoire |
| `memory_above` | si a est supérieur à 4 fois b, il existe deux états stationnaires entre 0 et 1 |

Les deux derniers valent pour **toutes** les valeurs de a et b, ce qu'aucune
simulation ne peut faire : un programme n'essaie jamais qu'un nombre fini de
cas. Le TP, lui, n'a testé que huit valeurs de a.

Ce que la preuve ne dit pas : rien sur une cellule, et rien sur la version
avec hasard de la partie 4 du TP.

## Lien avec le projet

- Les parties 1 et 2 du TP illustrent la différence entre **exact** (des
  fractions, aucun arrondi) et **approché** (un calcul pas à pas). Le projet
  a mesuré, sur un problème de chimie de référence, qu'un logiciel sérieux
  pouvait se tromper jusqu'à 169 fois plus que la précision demandée.
- La partie 4 montre que le hasard peut faire basculer l'interrupteur. Les
  modèles publiés sont presque tous de ce type, aléatoires et étudiés par
  simulation. C'est pourquoi la recherche d'antériorité du projet demandait
  pour chacun : démontré, ou simulé ?

## Exercices

1. Vérifie à la main que m = 3/4 annule la vitesse pour a = 16, b = 3.
2. Calcule la vitesse en m = 1/2. Son signe est-il celui du tableau ?
3. Lance le TP. Dans la partie 2, deux départs voisins, 0,24 et 0,26,
   finissent à des endroits opposés. Explique pourquoi en une phrase.
4. Dans la partie 3, que vaut l'état « allumé » pour a = 12,1 ? Compare à
   la valeur 1/2 annoncée pour a = 12.
5. Dans la partie 4, combien de cellules restent allumées avec 10
   nucléosomes ? Avec 80 ? Qu'en déduis-tu sur la taille d'un domaine de
   chromatine capable de mémoire ?
6. Dans `lean/ToySwitch.lean`, trouve l'énoncé `no_memory_below` et
   recopie-le. À quoi correspondent `a < 4 * b` et `f a b m < 0` ?
7. Pour aller plus loin : dans le fichier `interrupteur.py`, remplace 16.0 par une autre
   valeur de `A` et relance. Que deviennent les états stationnaires de la
   partie 1 ? Pourquoi la partie 1 n'est-elle plus juste ?

## Corrigé

1. 16 × (9/16) × (1/4) − 3 × (3/4) = 9/4 − 9/4 = 0.
2. 16 × (1/4) × (1/2) − 3/2 = 2 − 1,5 = 0,5 : positive, comme attendu.
3. Le seuil est à 0,25 : l'un part en dessous, l'autre au-dessus.
4. Environ 0,545 : tout près de 1/2, et un peu au-dessus puisque *a* est un
   peu au-dessus de 12.
5. Aucune sur 200 avec 10 ; 198 sur 200 avec 80. Un domaine trop petit ne
   retient pas l'état : le hasard l'emporte. (Résultat du jouet, pas d'une
   cellule.)
6. `a < 4 * b` : l'enzyme est trop faible par rapport à la perte.
   `f a b m < 0` : la proportion de marques diminue, quelle que soit sa
   valeur de départ.
7. La partie 1 teste les valeurs 1/4 et 3/4, qui ne sont les bonnes que
   pour a = 16 et b = 3 ; la vitesse affichée n'y est plus nulle. Un
   certificat exact vaut pour des paramètres précis, pas pour d'autres.
