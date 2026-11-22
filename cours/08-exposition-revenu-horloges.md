# Module 8 — Exposition, revenu et horloges épigénétiques

**Rédigé le 21 novembre 2026** par un modèle de langage (Claude, Anthropic),
à la demande de Xavier. **Non relu par une personne.** Rien ici n'est un avis
médical. Durée : 2 heures.

## La question de départ

Elle vient d'une discussion à trois, avec ton père et ton grand-père : les
cancers augmentent, chez l'enfant aussi ; est-ce dû aux perturbateurs
endocriniens, par l'épigénétique ? Et cela dépend-il du métier ou du revenu ?

## 1. Découper une affirmation en maillons

« Les perturbateurs endocriniens causent des cancers par l'épigénétique »
contient quatre affirmations :

1. les cancers deviennent plus fréquents ;
2. un produit modifie les marques épigénétiques de cellules humaines ;
3. la modification dure après l'exposition ;
4. la modification durable cause un cancer.

Une chaîne ne vaut que son maillon le plus faible. Le projet a cherché, pour
chacun, ce que des données publiques permettent de dire.

## 2. Ce qui a été trouvé

Treize tests, tous écrits avant de regarder les données (dossier `protocol/`,
fichiers `PREREG-E1` à `PREREG-E13`). Les journaux sont dans `results/`.

| Test | Question | Réponse |
|---|---|---|
| E1 | Trois produits changent-ils la méthylation de cellules en culture ? | Pas de façon distinguable du bruit (test peu puissant) |
| E2 | Les ouvriers sont-ils plus exposés ? | Au plomb, oui. Aux cinq perturbateurs dosés, non |
| E2 | Et selon le revenu ? | Oui, mais dans les deux sens selon le produit |
| E3 | Acheter bio va-t-il avec moins de pesticides ? | Non (plutôt un peu plus) |
| E4 | Bas revenu, plus de décès par cancer ? | Oui. Le tabac en explique une partie, pas tout |
| E5 | Une horloge épigénétique relie-t-elle revenu et cancer ? | Oui en apparence |
| E6 | Quelle partie de l'horloge ? | Celle qui enregistre le tabac. E5 est corrigé |
| E8 | La corpulence accélère-t-elle l'horloge, et cela mène-t-il au cancer ? | Oui pour l'horloge (avec la dose, et une trace du poids passé). Non établi pour le cancer |
| E9 | En regroupant huit vagues de l'enquête, quels facteurs restent ? | Le tabac, nettement ; trois analyses de sang courantes ; pas l'alimentation. Rien ne détecte un cancer |
| E10 | Qu'est-ce que le tabac et l'obésité dérèglent dans le sang ? Des modèles d'IA plus élaborés font-ils mieux ? | Cadmium pour le tabac (mais il mesure aussi la dose) ; inflammation pour l'obésité ; les modèles élaborés ne font pas mieux |
| E11 | Les perturbateurs dosés annoncent-ils un décès par cancer ? Des modèles bien réglés font-ils mieux ? | Aucun ne passe la correction ; un phtalate était suggestif ; les modèles réglés ne font pas mieux |
| E12 | Ce phtalate, dans d'autres vagues ? | Non retrouvé : c'était très probablement le hasard |
| E13 | Et si l'on écrit d'abord un modèle biologique, pour le tester ensuite ? | Il tient dans le temps (2005–2014 prédit à partir de 1999–2004), aussi bien qu'une formule libre |
| E7 | L'horloge annonce-t-elle mieux le décès par cancer qu'une prise de sang courante ? | Non : ni l'une ni l'autre n'ajoute à l'âge, au sexe et au tabac déclaré |

## 3. Ce qu'est une horloge épigénétique

Avec l'âge, la méthylation de certains sites de l'ADN change de façon
régulière. En combinant quelques centaines de sites, on calcule un « âge
épigénétique ». S'il dépasse l'âge réel, on parle d'**accélération**.

Certaines horloges ont été réglées pour prédire l'âge (Horvath), d'autres
pour prédire le décès (GrimAge). GrimAge est construite à partir de dix
estimations lues dans la méthylation, dont une du **tabac fumé pendant la
vie**. C'est ce détail qui compte ici.

## 4. La leçon : « à tabac égal » ne veut rien dire sans mesure

E5 trouvait que l'horloge annonçait le décès par cancer « même à tabac
égal ». Mais le tabac était mesuré par ce que les personnes déclaraient.
E6 a ajouté l'estimation du tabac lue dans la méthylation : le lien a
disparu.

Deux choses à retenir :

- **Un marqueur n'est pas une cause.** L'horloge enregistre le tabac ; elle
  ne cause pas le cancer.
- **Ajuster sur une variable mal mesurée n'ajuste qu'à moitié.** C'est ce
  qu'on appelle la confusion résiduelle (voir le module 6).

## 4 bis. Le tabac et l'horloge (test E7)

Le tabac est ce qui dérègle le plus l'horloge GrimAge2 :

- un non-fumeur a en médiane 2 ans de « retard » sur son âge, un fumeur
  5,5 ans d'« avance » ;
- plus on fume, plus l'avance est grande (mesurée par la cotinine du sang) ;
- après l'arrêt, l'horloge ralentit : moins de 5 ans après, +2,4 ans ; plus
  de 30 ans après, −1,9 an, presque comme un non-fumeur (−2,1) ;
- vingt ans après l'arrêt, il reste une petite trace.

C'est un exemple de **mémoire épigénétique** chez l'humain, le sujet des
modules 2 et 4 : la marque dure bien après la cause, puis s'efface
lentement. Attention : chaque personne n'a donné qu'une prise de sang. On
compare des personnes différentes, on ne suit pas une personne dans le
temps.

**Un indicateur n'est pas un test de dépistage.** Dans E7, connaître
l'horloge n'aide pas à deviner qui mourra d'un cancer, une fois connus
l'âge, le sexe et le tabac. Onze analyses de sang courantes non plus.

## 4 ter. La corpulence et l'horloge (test E8)

Chez les personnes qui n'ont jamais fumé, l'horloge avance d'autant plus que
l'indice de masse corporelle (IMC) est élevé : −3,3 ans pour un IMC de 18,5
à 25, −2,6 de 25 à 30, −1,9 de 30 à 35, −0,4 au-delà de 35.

Comme pour le tabac, il y a une mémoire : à IMC actuel égal, l'IMC d'il y a
dix ans compte encore.

Mais le pas suivant n'est pas établi. Ni la corpulence, ni une horloge
construite sans le tabac (Horvath) n'annoncent de façon sûre le décès par
cancer : les rapports de risque vont de 1,13 à 1,26, et tous les
intervalles contiennent 1. Avec moins de 200 décès, on ne peut ni affirmer
ni exclure un effet de cette taille.

« Non montré » n'est pas « montré absent » : c'est la différence entre
*réfuté* et *non concluant* du module 5.

## 4 quater. Regrouper, et corriger pour le nombre de tests (E9)

Quand on teste 25 facteurs, on en trouve un « significatif » par hasard
plus d'une fois sur deux. D'où une barre plus haute (correction de
Bonferroni). Après correction, il reste le tabac et trois analyses de sang
courantes ; l'obésité et le revenu ne passent pas, bien que leur
intervalle ordinaire exclue 1.

Autre leçon : le test enregistré a échoué sur un contrôle mal réglé. On a
gardé l'échec, déclaré ce qu'on avait déjà vu, et refait une passe plus
faible. La synthèse complète est dans `docs/SYNTHESE-E1-E9.md`.

## 4 quinquies. Un résultat tentant, et sa réplication (E11, E12)

Sur dix produits testés, un phtalate donnait 1,21 avec un intervalle qui
excluait 1. C'est tentant : c'est précisément l'hypothèse de départ. Mais
sur dix tests, en trouver un par hasard n'a rien d'étonnant.

La seule façon d'y croire était de le **prédire** dans des données
jamais utilisées. Les vagues 1999–2004 dosaient le même produit chez
d'autres personnes. Résultat : 1,04 (0,91–1,20). Non retrouvé.

C'est la démarche la plus importante de tout ce module : un résultat
choisi après coup n'est qu'une hypothèse ; il ne devient un résultat que
s'il survit à une prédiction.

## 4 sexies. Inverser la démarche : le modèle d'abord (E13)

Jusqu'ici on cherchait dans les données. On peut faire l'inverse : écrire
d'abord ce que la biologie suggère, puis voir si les données le
contredisent. C'est ce que tu as fait au module 4 avec l'interrupteur.

Le modèle : un cancer demande plusieurs événements rares successifs dans
une lignée de cellules. S'il en faut k, le risque monte comme l'âge à la
puissance k−1. Ce qui abîme l'ADN accélère les premiers événements ; ce
qui fait se multiplier les cellules accélère la suite.

Réglé sur les années 1999–2004, il a prédit les décès de 2005–2014 à 9 %
près, et k vaut 5,7 : environ six étapes, comme on le propose depuis les
années 1950.

Deux réserves. Un modèle qui prédit bien n'est pas forcément vrai : une
simple formule sans biologie fait aussi bien avec les mêmes mesures. Et
il a été écrit en connaissant déjà les résultats précédents.

## 4 septies. Une explication qui tombe, et un terme qui tient (E14)

Le modèle prévoyait 9 % de décès en trop. Explication tentante : on
meurt de moins en moins de cancer d'année en année. Nous l'avons testée
au lieu de la croire. Elle ne tient pas dans ces données.

Ce qui explique l'écart est plus simple, et c'est un piège classique :
les personnes de l'enquête n'avaient pas de cancer connu le jour de
l'examen. Dans les deux années suivantes, elles meurent de cancer
presque deux fois moins que prévu (0,60). On appelle cela un effet
d'entrée. Les vagues récentes sont suivies moins longtemps, donc cet
effet y pèse plus.

Nous avons aussi ajouté une idée biologique : chaque année fumée fait
avancer le compte des événements comme un peu d'âge en plus. Résultat :
une année fumée compte comme un quart d'année d'âge (0,15 à 0,35). C'est
le pendant, pour le cancer, de ce que E7 montrait pour l'horloge
épigénétique.

À retenir : une explication donnée après coup est une hypothèse. Celle-ci
était de moi, elle était raisonnable, et elle était fausse ici.

## 4 octies. Corriger le piège de l'entrée (E15)

Nous avons ajouté au modèle ce que E14 avait montré : juste après
l'examen, des décès par cancer « manquent », puis ce manque s'efface en
quelques années. Avec ce terme, réglé sur les premières années
seulement, le modèle prévoit 482 décès là où il y en a eu 457 : rapport
0,95, et l'intervalle contient 1.

Deuxième façon, plus simple : ne compter le suivi qu'à partir de cinq
ans après l'examen. Même réponse (0,95). Deux méthodes différentes qui
s'accordent, c'est plus solide qu'une seule.

Réserve à garder en tête : la forme du terme a été choisie après avoir
vu les données. C'est moins fort qu'une prédiction faite à l'aveugle.

## 4 nonies. Faire évoluer un modèle avec une règle (E16)

Un modèle biologique peut grandir : on lui ajoute une idée, on regarde si
les données la soutiennent. Le danger est d'ajouter tout ce qui plaît.
Nous avons donc fixé la règle avant : une idée est gardée seulement si
les premières années la soutiennent nettement.

Quatre idées essayées, une gardée : la quantité de cigarettes par jour.
Les trois autres (le tabac qui agirait aussi tard, une courbe différente
selon le sexe, une fragilité héritée) ne sont pas montrées. Ce n'est pas
une preuve qu'elles sont fausses : les données ne suffisent pas à les
voir.

La description du modèle, terme par terme, est dans
`docs/MODELE-BIOLOGIQUE.md`.

## 4 decies. Descendre au niveau de la cellule (E17)

Jusqu'ici le modèle comptait des « événements » sans dire lesquels. On
peut l'écrire avec des cellules, comme dans ton cours :

- **initiation** : une cellule normale subit une première altération ;
- **promotion** : cette cellule se divise un peu plus qu'elle ne meurt,
  son clone grandit pendant des années ;
- **conversion** : une cellule du clone devient maligne.

On a demandé aux données laquelle de ces trois étapes le tabac modifie.
Réponse : surtout la **promotion**. Pendant qu'on fume, le clone
grandit un quart plus vite (il double en 6 ans au lieu de 8, d'après le
modèle). C'est aussi ce que la littérature trouve pour le poumon.

Deux prudences. Ces nombres sont réglés sur des âges au décès : personne
n'a compté de cellules. Et ce modèle ne prévoit pas mieux que le
précédent : deux descriptions différentes donnent presque la même
courbe.

À côté, il existe depuis 2025 de grands modèles appris sur des millions
de cellules (« cellules virtuelles »), qui prédisent comment les gènes
d'une cellule réagissent à une perturbation. Ils regardent l'intérieur
d'une cellule pendant quelques heures ; nous regardons des personnes
pendant vingt ans. Les deux échelles ne se rejoignent pas encore.

Question pour le carnet : pourquoi un effet sur la promotion
explique-t-il que la **durée** du tabagisme compte plus que la quantité ?

## 4 undecies. Où agit chaque facteur ? (E18)

Après le tabac, on a posé la même question pour l'inflammation, le
cadmium, le tour de taille, neuf perturbateurs, trois horloges
épigénétiques et l'hérédité : initiation, promotion ou conversion ?

Réponse honnête : **on ne peut pas le dire**. Les trois lectures
s'ajustent presque aussi bien. La raison est simple. Pour le tabac, on
connaît l'âge de début et l'âge d'arrêt ; on voit donc ce qui se passe
avant, pendant, après. Pour le tour de taille ou une prise de sang, on
n'a qu'une mesure, un jour. On ne sait pas depuis quand.

Ce qu'on retient quand même : le tour de taille ajoute un peu
d'information (faiblement) ; aucun perturbateur, aucune horloge et la
seule question d'hérédité de l'enquête ne passent le seuil.

Question pour le carnet : quelle étude faudrait-il pour savoir si
l'obésité agit sur l'initiation ou sur la promotion ? Que faudrait-il
mesurer, chez qui, et combien de fois ?

## 4 duodecies. Le poids dans la vie, et un seul organe (E19)

**Le poids.** Pour placer l'obésité comme le tabac, il faut des dates.
L'enquête demande le poids à 25 ans et le poids le plus élevé. On en
tire une « période d'obésité ». Résultat : rien n'est retenu. Et le
tour de taille, qui passait de justesse au test précédent, ne passe
plus sur ce groupe de personnes. Un résultat faible qui disparaît quand
on change un peu l'échantillon : c'est exactement ce qu'un seuil sert à
repérer.

**La prostate.** On a réglé le modèle sur un seul organe, à partir de
ce que les hommes disent de leur propre diagnostic.

- Le tabac ne compte pas pour ce cancer. C'était attendu, et c'est
  rassurant : le modèle ne « trouve » pas du tabac partout.
- Un père, un frère ou un oncle atteint compte nettement. C'est la
  première fois que l'hérédité apparaît clairement dans l'étude.
- Le modèle réglé sur les premières années prévoit trop peu de cancers
  ensuite. Entre-temps, on a davantage cherché ce cancer (dosage du
  PSA). Un modèle de cellules ne sait rien du dépistage.

Question pour le carnet : pourquoi l'effet d'un antécédent familial
serait-il plus fort chez un homme de 55 ans que chez un homme de
75 ans ? Propose une explication biologique et une explication qui ne
l'est pas.

## 4 terdecies. Ce que le modèle ne peut pas savoir, et d'autres pistes (E20)

**Chercher fait trouver.** Le modèle de la prostate prévoyait trop peu
de cancers pour les années récentes. La biologie n'avait pas changé :
on s'est mis à chercher ce cancer par une prise de sang (le PSA). Avec
un seul nombre pour « après 1990 », le compte redevient juste. Leçon :
le nombre de cancers *diagnostiqués* dépend de la maladie et de
l'effort pour la trouver.

**Alcool et virus.** L'alcool et l'hépatite C vont dans le sens attendu
(un peu plus de décès par cancer), sans passer le seuil. Ce sont
pourtant des causes établies. Pourquoi ne les voit-on pas mieux ? Parce
qu'ils causent *certains* cancers (foie, œsophage, sein), et que nous
ne connaissons que « décès par cancer ». Pour le papillomavirus, les
personnes testées avaient moins de 60 ans : presque aucun décès.

**Les origines.** Les personnes nées hors des États-Unis meurent moins
de cancer, à âge et tabac égaux. Ce n'est pas de la génétique : ceux
qui migrent sont souvent en meilleure santé au départ, et vivent
autrement. Un écart entre groupes parle d'abord des conditions de vie
et de l'accès aux soins.

Question pour le carnet : pour quels cancers un virus est-il une cause
reconnue ? Par quel mécanisme le papillomavirus rend-il une cellule
cancéreuse, et à quelle étape (initiation, promotion, conversion) le
placerais-tu ?

## 4 quaterdecies. Corriger, puis tout refaire (E21)

Un défaut a été trouvé dans un programme : un zéro mal lu excluait
environ 700 personnes de l'étude. On l'a corrigé, puis on a relancé les
sept tests concernés, en écrivant d'abord ce qu'on s'attendait à voir.
Résultat : aucune conclusion ne change, les chiffres bougent à peine.

C'est la bonne nouvelle d'une étude solide : elle résiste à la
correction de ses propres erreurs. Et c'est une habitude à prendre :
quand tu trouves une erreur, tu ne corriges pas seulement le chiffre
qui te gêne, tu refais tout ce qui en dépend.

## 4 quindecies. Mesurer ce que le modèle ne faisait que deviner (E22)

Notre modèle contient un nombre, g : la vitesse à laquelle un clone
(une famille de cellules issues d'une même cellule altérée) grossit.
Ce nombre n'avait jamais été mesuré : le programme l'avait choisi pour
que les âges des décès tombent juste. Il vaut 0,088 par an : le clone
double en huit ans.

Peut-on voir un clone grossir chez une vraie personne ? Dans le sang,
oui. Avec l'âge, certaines cellules souches du sang portent une
mutation et leur descendance prend peu à peu plus de place
(hématopoïèse clonale). Une prise de sang donne la part des cellules
mutées. Deux prises de sang à dix ans d'écart donnent une vitesse.

Deux équipes ont publié leurs mesures. Nous avons écrit d'avance :
« la vitesse médiane sera entre la moitié et le double de 0,088 ».

- Sardaigne : 0,069 par an. Dans la fourchette.
- Hôpital américain : 0,040 par an. Juste en dessous.

Donc g a la taille d'une vraie vitesse biologique, un peu surestimée.
Mais attention à trois choses : le sang n'est pas un poumon ; on ne
voit que les clones déjà assez gros pour être détectés ; et les clones
ne vont pas tous à la même vitesse (selon le gène muté, de 0,04 à
0,10 par an ; un quart rétrécissent).

Retenir : un paramètre ajusté n'est crédible que si on peut le mesurer
autrement. Quand deux chemins indépendants donnent le même ordre de
grandeur, c'est un bon signe, pas une preuve.

## 4 sexdecies. Trois idées nouvelles : la taille, l'énergie, les vides (E23)

**La taille.** Un cancer part d'une cellule. Plus on a de cellules,
plus il y a de départs possibles. Une personne plus grande de 10 %,
de même forme, a 1,1 × 1,1 × 1,1 = 1,33 fois plus de cellules : 33 %
de plus. C'est de la géométrie. Les grandes études trouvent bien plus
de cancers chez les personnes grandes, mais moins que cette règle ne
le prédit. Dans nos données : rien de net. Trop peu de personnes pour
un effet aussi petit.

**L'énergie.** Beaucoup de cellules tumorales tirent leur énergie du
sucre par fermentation, comme la levure, même quand l'oxygène ne
manque pas (effet Warburg). L'enzyme de cette fermentation, la LDH, se
dose dans le sang. Ceux qui en ont plus meurent un peu plus de cancer
dans nos données. Mais attention au sens de la flèche : une tumeur
encore cachée fabrique de la LDH. En écartant les décès des cinq
premières années, le signal faiblit un peu — trop peu pour qu'on
puisse dire que la baisse est réelle. La LDH est peut-être un effet du
cancer, pas une cause : nos données ne tranchent pas.

**Les vides.** Prends quatre gènes A, B, C, D. Dans des milliers de
tumeurs, on trouve A, B et C mutés ensemble ; A, B et D ; A, C et D ;
B, C et D. Mais jamais les quatre. C'est une pyramide dont on a les
quatre faces et pas l'intérieur : un vide. Les mathématiciens comptent
ces vides avec le deuxième nombre de Betti (le premier compte les
boucles). Dans 10 336 tumeurs, nous en trouvons 53 ; le hasard en
donne 18. Les tumeurs évitent donc certaines combinaisons.

Mais nous avions fixé une règle après notre premier échec en
topologie : un nombre savant doit faire mieux qu'un nombre simple.
Ici, compter les groupes de quatre gènes voit l'écart mieux que le
nombre de Betti. La règle a tenu ; l'outil savant n'a pas gagné.

Retenir : une bonne idée ne suffit pas. Il faut un seuil écrit
d'avance, une référence au hasard bien construite, et un concurrent
simple à battre.

## 4 septdecies. Élargir le modèle sans le casser

Notre modèle tenait dans un fichier. Il en compte cinq maintenant, et
le premier n'a pas changé. Trois idées à retenir.

**Un clone, c'est d'abord de la chance.** Une cellule altérée se divise
ou meurt. Même si elle se divise un peu plus souvent qu'elle ne meurt,
sa petite famille a toutes les chances de s'éteindre au début. Avec une
division par an et un avantage de 9 %, un clone sur dix seulement est
encore là après trente ans. Mais celui-là compte 150 cellules, pas 14.
Ce qu'on observe, ce sont les survivants : ils donnent une image
flatteuse de la croissance.

**On ne peut pas tout savoir en regardant les âges.** Deux biologies
différentes (plus de cellules altérées qui se divisent lentement, ou
moins de cellules qui se divisent vite) donnent exactement la même
courbe de cancers selon l'âge. Pour les départager, il faut une mesure
faite au laboratoire. C'est là que ton métier entre.

**Le même schéma sert ailleurs.** Événement rare, puis lignée qui
grandit seule : c'est un clone du sang, un polype, mais aussi une
bactérie devenue résistante chez un malade.

## 4 octodecies. Brancher d'autres modèles, et se faire contrôler (E25, E26)

**Des idées séduisantes, et rien.** On a branché six idées de la
littérature sur le modèle : le thymus qui s'atrophie (moins de
lymphocytes T neufs, donc moins de surveillance), le nombre de
lymphocytes dans le sang, l'inflammation vue par le rapport
neutrophiles/lymphocytes, des clones qui ralentissent avec l'âge, les
télomères, un compteur de divisions lu dans la méthylation. Chacune
est défendue par de bons articles. Aucune n'améliore le modèle sur nos
données. Ce n'est pas la preuve qu'elles sont fausses : une prise de
sang un jour donné dit peu de chose de trente ans de surveillance
immunitaire. Mais c'est une raison de ne pas les ajouter.

**Vérifier que le test saurait voir.** Avant de regarder les données,
on a fabriqué des personnes simulées avec un effet connu : le test l'a
retrouvé. Sans cela, « on n'a rien vu » ne voudrait rien dire.

**Deux modèles valent mieux qu'un.** Le modèle cellulaire part de la
biologie. Un modèle statistique part des données, sans biologie. Avec
les mêmes informations, ils prédisent presque la même chose sur des
personnes qu'ils n'avaient jamais vues. Quand deux chemins différents
mènent au même endroit, on a moins de raisons de soupçonner le chemin.

**Un piège de tri.** Pour vérifier la calibration, on range les
personnes par risque prédit. Si la grandeur qui sert à ranger dépend
de la durée de suivi, ceux qui meurent tôt se retrouvent classés « à
bas risque », et un modèle exact a l'air faux. On l'a vu sur des
données simulées, avant le vrai calcul.

## 4 novodecies. Un test qui s'annule lui-même (E24)

Avant de lancer le calcul organe par organe, on avait écrit un
garde-fou : « pour la prostate, on doit retrouver à peu près le nombre
du test précédent ». On ne l'a pas retrouvé. La règle est alors
simple : le test ne compte pas, même si ses autres lignes sont
tentantes. En cherchant pourquoi, on a vu que le garde-fou lui-même
était mal écrit : il comparait deux réglages différents du modèle.
Deux leçons. Un garde-fou se vérifie comme le reste. Et quand un
ajustement « bute sur une borne » (ici, une vitesse de croissance
collée au maximum autorisé pour le cancer du col), ce n'est pas un
résultat : c'est le modèle qui dit qu'il ne convient pas.

## 4 vicies. Refaire proprement, et s'arrêter quand on ne peut pas voir (E24-b, E27 à E32)

**Refaire.** E24 avait échoué à son propre contrôle. E24-b corrige la
cause (chaque organe choisit son taux de conversion) et dit d'avance
qu'il n'est plus « à l'aveugle ». Résultat : les clones ne vont pas à
la même vitesse selon l'organe (doublement en 3,5 ans pour la prostate,
14 ans pour le mélanome) ; le lien avec les cellules souches n'est pas
établi.

**S'arrêter.** Avant de lire un résultat réel, chaque test de la
dernière série fabrique des données où l'effet existe, et vérifie qu'il
le retrouverait. Deux tests ont répondu « non, je ne le verrais pas » :
ils se sont arrêtés sans rien lire. Ce n'est pas un échec : c'est
savoir ce que les données ne peuvent pas dire.

**Mesurer le bruit.** Sur un essai clinique dont la réponse est connue,
la règle naïve « je garde ce qui prédit un peu mieux » garde quelque
chose dans 17 % des essais faits sur du hasard pur. Avec une barre
fixée à l'avance : 1,7 %.

**Écouter le clinicien.** Henry a lu les mémos et corrigé trois
choses (les marqueurs sanguins existent ; tout le monde est exposé et
l'effet ne suit pas forcément la dose ; le revenu, c'est aussi les
soins). Un modèle ne remplace pas quelqu'un qui a vu des malades.

**Pour toi.** Le chapitre « Le modèle dual, pas à pas » du second
livre reprend tout cela avec des images, cinq expériences de pensée et
sept petits programmes Python (`paper/figdual/fr/`).

## 5. Ce qui n'est pas établi

- Aucun lien entre perturbateurs endocriniens et cancer.
- Rien sur l'enfant : aucune donnée publique trouvée ne suit, chez les mêmes
  enfants, l'exposition avant la naissance, la méthylation et le cancer.
- Aucune cause. Ce sont des associations, chez des adultes américains, avec
  un seul prélèvement d'urine et une seule journée d'alimentation.

## Exercices pour le carnet

1. Pour chacun des quatre maillons, écris quelle expérience ou quelle étude
   le prouverait. Laquelle est faisable chez l'humain ?
2. Dans E3, les acheteurs de bio ont un peu *plus* de pesticides
   organophosphorés dans l'urine. Propose deux explications qui ne
   contredisent pas l'idée que le bio contient moins de pesticides.
3. Dans E4, les hauts revenus déclarent plus souvent avoir eu un cancer,
   mais en meurent moins. Comment les deux peuvent-ils être vrais ?
4. Pourquoi E6 a-t-il été écrit *avant* d'ouvrir les neuf autres
   composantes de l'horloge ? Qu'aurait-on risqué en regardant d'abord ?
5. Trouve dans `protocol/AMENDMENTS.md` la vérification faite « après coup »
   sur E4. Va-t-elle dans le sens de la conclusion enregistrée, ou contre ?
6. E5 trouve un rapport de risque de 1,48 ; E7 ne trouve aucun gain de
   prédiction. Pourquoi les deux ne se contredisent-ils pas ? (Indice : un
   risque multiplié par 1,5 sépare-t-il bien deux personnes prises au hasard ?)
7. Lance `python3 paper/figdual/fr/fig2.py`. Combien de clones sur 300
   s'éteignent ? Change `b` et `d` en gardant leur différence : que
   devient cette part ? Qu'est-ce que cela dit d'un tissu qui se
   renouvelle vite ?
8. E28 et E29 se sont arrêtés avant de lire le résultat réel. Explique
   à quelqu'un pourquoi c'est plus honnête que de regarder « pour voir ».
9. Henry dit que l'effet des perturbateurs ne suit pas forcément la
   dose. Dessine trois formes possibles de courbe dose-effet. Laquelle
   nos tests pouvaient-ils voir ?
