# Le modèle biologique : fiche vivante

Écrit par un modèle de langage ; non relu par un humain. Ce n'est pas un
outil pour une personne, et rien ici n'est un conseil médical.

Cette fiche décrit le modèle biologique du programme, terme par terme :
l'idée biologique, la mesure qui la porte, ce que les données en disent,
et ce qu'il faudrait pour le faire évoluer. Elle est mise à jour à
chaque test.

## Pourquoi un modèle biologique

- **Chaque terme a un sens.** On peut le discuter avec un médecin ou un
  biologiste, et le corriger par le bon sens du métier.
- **Il peut évoluer.** Une nouvelle mesure ou une expérience remplace un
  terme sans tout refaire.
- **Il dit quelque chose hors des données.** Il prévoit ce qui se passe
  quand on change une exposition ; une formule statistique ne le fait
  que dans le domaine où elle a été réglée.

Une limite à garder en tête : pour **classer** les personnes, une
formule sans biologie a fait aussi bien que le modèle à chaque test,
avec les mêmes mesures. L'avantage du modèle biologique est d'être
lisible et extensible, pas d'être plus précis.

## La règle d'évolution

1. Une idée vient de la biologie ou de la médecine, avec le sens attendu
   de son effet.
2. Elle est écrite et enregistrée avant tout calcul.
3. Elle est réglée sur les vagues 1999–2004 seulement.
4. Elle est gardée si les données la soutiennent, avec le sens attendu.
5. Le modèle obtenu est lu sur les vagues 2005–2014, sans retouche.

## Le modèle de référence

Âge a ; D années fumées ; Cd cadmium du sang ; I indice d'inflammation
(globules blancs, indice de distribution des globules rouges, albumine) ;
τ années écoulées depuis l'examen.

    rythme = c_sexe × (a + θ·D)^(k−1) × (1 + Cd/Cd0)^m × exp(p·I) × g(τ)
    g(τ) = 1 − b × exp(−τ/s)

| Terme | Idée biologique | Valeur (réglée sur 1999–2004) | Statut |
|---|---|---|---|
| a^(k−1) | Un cancer demande k événements rares successifs dans une lignée de cellules (Armitage et Doll) | k = 5,7 | Tenu (E13 à E15) : fourchette classique 4 à 8 |
| θ·D | Chaque année fumée fait avancer le compte comme un peu d'âge en plus | θ = 0,25 (0,15–0,35) | Tenu (E14, E15) |
| (1 + Cd/Cd0)^m | Dommages accumulés : le cadmium reste des dizaines d'années dans le corps. Il mesure aussi la quantité fumée | m = 0,47 | Tenu, mais partage son signal avec les années fumées |
| exp(p·I) | L'inflammation fait se multiplier les cellules déjà touchées | p = 0,29 | Tenu (E13 à E15) |
| g(τ) | Les personnes examinées n'ont pas de cancer connu : les décès par cancer manquent au début du suivi | b = 0,76 ; s = 2,7 ans | Tenu (E15) ; forme choisie après avoir vu E14 |
| c_sexe | Rythme de base, par sexe | hommes/femmes 1,7 | — |

Lu sur 2005–2014 : décès observés / attendus 0,95 (0,86–1,03) ; capacité
à classer 0,856.

## Les idées essayées et non retenues

| Idée | Test | Résultat |
|---|---|---|
| Base héréditaire mesurée (cancer de la prostate chez les hommes de la famille, seule donnée de l'enquête) | E13 | Va avec son propre cancer de la prostate (rapport de cotes 1,96 ; 1,36–2,72) ; non montré pour le décès par cancer en général |
| Baisse de la mortalité au fil du calendrier | E14 | Non vue à âge et expositions égaux |
| Promotion métabolique (tour de taille, gamma-GT, hémoglobine glyquée) | E14 | Non montrée (0,08 ; −0,05 à 0,22) |
| Un perturbateur endocrinien ajouté au score | E11 à E13 | Aucun des neuf n'a un intervalle qui exclut 1 |
| Horloges épigénétiques ajoutées au tabac | E6, E7, E11 | N'ajoutent rien pour le décès par cancer |

## Les quatre idées du test E16

Chaque idée a été ajoutée seule au modèle de référence, sur 1999–2004.

| Idée | Sens médical | Résultat | Décision |
|---|---|---|---|
| La quantité fumée | Vingt cigarettes par jour font avancer le compte plus vite que cinq | Soutenue (rapport de vraisemblance 5,4 pour un seuil de 3,84) | **Gardée** |
| Le tabac agit aussi tard | Une part du risque disparaît vite après l'arrêt | Non montrée (1,1) | Écartée pour l'instant |
| Courbe selon l'âge différente par sexe | Cancers hormonaux plus précoces chez la femme | Non montrée (0,0) | Écartée pour l'instant |
| Fragilité héritée non observée | Les plus fragiles meurent d'abord ; le risque monte moins vite aux grands âges | Non montrée (1,2 pour un seuil de 2,71) | Écartée pour l'instant |

Le modèle devient, avec c le nombre de cigarettes par jour :

    rythme = c_sexe × (a + θ·D·(c/20)^γ)^(k−1) × (1 + Cd/Cd0)^m × exp(p·I) × g(τ)

avec γ = 0,30 et θ = 0,27. À durée égale, 40 cigarettes par jour
ajoutent une fois et demie plus de temps que 10 (sortie du modèle).

Lu sur 2005–2014 : décès observés / attendus 0,96 (0,87–1,05) ; capacité
à classer 0,856, inchangée. Le terme gardé ne fait pas mieux prévoir.
Son soutien est faible : sur quatre idées, une passerait par hasard une
fois sur cinq.

« Écartée pour l'instant » veut dire : non visible avec 551 décès, tous
cancers mêlés. Ces idées se retestent dès qu'on a le type de cancer.

## Une seconde lecture, au niveau de la cellule (E17)

Le modèle de référence compte des « événements » abstraits. Le modèle à
deux étapes avec expansion clonale (Moolgavkar, Venzon, Knudson) décrit
des cellules :

1. une cellule normale devient **initiée** (premier événement) ;
2. la cellule initiée se divise : son **clone grandit** lentement ;
3. une cellule du clone devient **maligne** ;
4. le décès suit, cinq ans après (délai fixé).

La vie de chaque personne est coupée en trois périodes : avant, pendant
et après le tabac. On demande quelle propriété le tabac déplace.

| Propriété déplacée pendant qu'on fume | Soutien (rapport de vraisemblance, seuil 3,84) |
|---|---|
| L'initiation (× 3,0) | 20,8 |
| **La croissance du clone (× 1,25)** | **33,5** |
| La conversion maligne (× 1,7) | 10,7 |
| Initiation en plus de la croissance | 0,0 : n'ajoute rien |

La croissance du clone l'emporte nettement, comme dans la littérature
sur le cancer du poumon (Hazelton 2005). Je m'attendais à un écart trop
faible pour trancher ; il est de 6,3 unités.

Sorties du modèle (non mesurées dans des cellules) : un clone initié
double en 8,0 ans sans tabac et en 6,3 ans pendant qu'on fume. À 60 ans,
pour qui fume depuis 18 ans : rythme × 2,1 ; arrêt à 50 ans : × 1,9 ;
arrêt à 40 ans : × 1,5.

Lu sur 2005–2014 : décès observés / attendus 0,95 (0,86–1,03) ; capacité
à classer 0,855 contre 0,856. Chez les anciens fumeurs, selon le temps
depuis l'arrêt : 0,91, 0,93, 1,04. Avec le même nombre de réglages, il
ne prévoit pas mieux que le modèle de référence (écart de
vraisemblance −4,9 ; −11,4 à +1,0).

**Décision.** Les deux modèles sont gardés côte à côte. Ils donnent
presque les mêmes chiffres : les âges au décès ne permettent pas de les
départager. Le modèle cellulaire a un avantage pratique : ses trois
nombres sont des propriétés de cellules, qu'une expérience sur cellules
ou une mesure de clones dans un tissu pourrait un jour fixer.

## Où agit chaque facteur ? (E18)

Dans le modèle cellulaire, un facteur peut agir sur trois propriétés :
la première altération (initiation), la croissance du clone, ou le
passage à la cellule maligne. Un facteur sur l'initiation multiplie le
risque autant à tout âge ; un facteur sur la croissance du clone pèse
de plus en plus avec l'âge. C'est ce qui permet, en principe, de les
distinguer.

**Chez tout le monde** (réglé sur 1999–2004) :

| Facteur | Meilleur site | Écart avec les autres sites | Décision |
|---|---|---|---|
| Inflammation | croissance du clone | 0,3 unité : non net | reste sur l'initiation |
| Cadmium | croissance du clone | 1,5 unité, sous le seuil de 2 | reste sur l'initiation |
| Tour de taille | initiation (rapport 4,9 ; les deux autres 4,6 et 4,3) | non net | ajouté dans E18 (soutien faible), **retiré après E19** |

Avec le tour de taille, le modèle reste juste sur 2005–2014 (0,94 ;
0,85–1,02) et ne prévoit pas mieux (écart −2,7 ; −7,1 à +1,9). Je
m'attendais à ce que le tour de taille ne passe pas.

**Là où ils sont mesurés** (les nombres du modèle sont fixés ; seuil
corrigé pour 39 essais : 10,4) :

| Facteur | Personnes, décès par cancer | Plus grand rapport | Lecture |
|---|---|---|---|
| Neuf perturbateurs et pesticides | 4 040 à 5 936 ; 104 à 143 | 3,9 (bisphénol A) | aucun ne passe |
| Âge de Horvath (écart à l'âge) | 1 962 ; 190 | 4,7 | ne passe pas |
| GrimAge2 (écart à l'âge) | 1 962 ; 190 | 0,2 | rien |
| Rythme DunedinPoAm | 1 962 ; 190 | 2,0 | rien |
| Cancer de la prostate dans la famille (hommes) | 3 530 ; 254 | 0,5, sens inverse | non montré |

**Ce que cela dit.** Avec ces données, on ne sait pas dire **où**
agissent l'inflammation, le cadmium ou l'obésité : les trois lectures
s'ajustent aussi bien. Seul le tabac, dont on connaît les dates de
début et d'arrêt, a pu être placé (E17). Pour placer un facteur, il
faut savoir **quand** il a été présent dans la vie.

**Limite forte.** Chaque facteur est mesuré une seule fois, à l'âge
adulte, et appliqué à toute la vie.

## Le poids au cours de la vie, et un organe : la prostate (E19)

**Le poids.** L'enquête demande le poids à 25 ans et le poids le plus
élevé atteint. Avec le poids mesuré, cela donne trois points, donc une
« période d'obésité » avec un début et parfois une fin, comme pour le
tabac. La moitié des personnes en ont une (13 ans en médiane).

| Idée | Soutien (seuil 5,73) | Décision |
|---|---|---|
| Période d'obésité, sur l'un des trois sites | 0,4 ; 1,4 ; 1,2 | non gardée |
| Corpulence à 25 ans, toute la vie | 2,1 ; 1,8 ; 2,6 | non gardée |
| Tour de taille à l'examen (E18), sur cet échantillon | 2,2 pour un seuil de 3,84 | **ne tient pas** |

Le tour de taille, ajouté dans E18 avec un soutien faible, n'est pas
retrouvé ici. Il est retiré du modèle de référence. Les poids sont
déclarés de mémoire, des dizaines d'années après.

**La prostate.** Le même modèle, réglé sur les hommes qui disent avoir
eu un cancer de la prostate, avec l'âge du diagnostic (627 cancers).
On remonte leur vie depuis la naissance : ce n'est pas un suivi, et les
hommes décédés manquent.

- Le clone grandirait plus vite que pour l'ensemble des cancers : il
  double en 3,1 ans (sortie du modèle).
- **Le modèle ne tient pas dans le temps** : réglé sur 1999–2006, il
  attend 259 hommes atteints en 2007–2014 ; il y en a 342 (rapport
  1,32 ; 1,19–1,46). L'écart est chez les moins de 70 ans. Le dépistage
  par PSA a changé pendant ces années ; nous ne l'avons pas examiné.
- **Le tabac n'est pas associé au cancer de la prostate** (0,35 pour un
  seuil de 3,84). C'était le contrôle négatif : le résultat d'E17 sur
  le tabac n'est pas un artefact du modèle.
- **L'hérédité est nettement soutenue** : un parent masculin atteint
  (rapports 11,3 à 16,6). Le site ne se laisse pas trancher. Les deux
  lectures qui s'ajustent le mieux donnent un effet fort chez l'homme
  jeune (environ ×3 à 55 ans) et faible à 75 ans (×1,2).

Une ligne du journal calculait le nombre attendu à l'âge du diagnostic
au lieu de l'âge à l'examen ; le chiffre ci-dessus vient d'une
vérification faite après coup.

## Le dépistage, et d'autres pistes (E20)

**La prostate, avec le dépistage.** Un modèle de cellules ne sait pas
qu'on cherche un cancer. On lui ajoute donc un nombre, hors des
cellules : à partir de 1990, le rythme de *diagnostic* est multiplié
par M. L'année 1990 a été fixée d'avance.

| | Sans le terme | Avec le terme |
|---|---|---|
| Hommes atteints en 2007–2014, observés / attendus | 1,32 (1,19–1,46) | **1,05 (0,94–1,15)** |
| Examinés avant 60 ans | 3,8 | 2,0 (13 attendus) |
| Examinés entre 60 et 69 ans | 2,1 | 1,3 |
| Examinés entre 70 et 79 ans | 1,2 | 1,0 |
| Examinés à 80 ans ou plus | 0,9 | 0,8 |

Le modèle tient maintenant dans le temps pour le nombre total ; il
sous-estime encore les hommes jeunes. M vaut 5,2, mais ce n'est pas une
mesure du dépistage : il repose sur 19 diagnostics d'avant 1990, chez
des hommes qui ont ensuite vécu assez longtemps pour être interrogés.
L'hérédité tient (×1,8). Les groupes d'origine notés par l'enquête
diffèrent fortement (hommes noirs non hispaniques ×1,9 ; hommes
d'origine mexicaine ×0,5) : un groupe moins dépisté déclare aussi moins
de cancers.

**Autres pistes, pour le décès par cancer** (modèle cellulaire fixé ;
seuil corrigé 7,24) :

| Piste | Effet sur le rythme | Soutien | Lecture |
|---|---|---|---|
| Alcool, forte consommation un jour dans la vie | ×1,16 | 3,8 | sens attendu, ne passe pas |
| Alcool, verres par semaine aujourd'hui | ×0,96 | 1,5 | rien |
| Hépatite C | ×1,48 | 4,8 | sens attendu, ne passe pas (36 décès) |
| Hépatite B (contact ancien) | ×0,94 | 0,3 | rien |
| Papillomavirus 16 ou 18 (anticorps) | ×0,73 | 1,4 | rien (15 décès ; moins de 60 ans) |
| Né hors des États-Unis | ×0,73 | 14,9 | **passe** |
| Groupe d'origine noté par l'enquête | de ×0,61 à ×1,06 | 16,5 (seuil 14,0) | **passe** |

L'alcool et l'hépatite C sont des causes établies de certains cancers
(foie, œsophage, sein). Ici, tous les cancers sont mêlés et les décès
peu nombreux chez les personnes concernées : « ne passe pas » veut dire
non visible, pas absent.

**Sur les origines.** Le groupe est ce que la personne a répondu à
l'enquête. Un écart reflète le revenu, l'accès aux soins, le dépistage,
le travail, l'alimentation, autant ou plus que la biologie. Il ne dit
rien d'une personne, ni des gènes. L'écart pour les personnes nées à
l'étranger est connu sous le nom d'« effet du migrant en bonne santé ».

**Pistes non testées** (chacune demanderait son propre test) :
Helicobacter pylori (mesuré en 1999–2000 seulement), virus
d'Epstein-Barr, VIH ; vie reproductive et traitements hormonaux chez la
femme ; diabète et insuline ; activité physique ; travail de nuit ;
aspirine et anti-inflammatoires ; soleil ; radon et pollution de l'air
selon le lieu de vie (non public) ; la valeur du PSA elle-même (mesurée
de 2001 à 2010).

## Reprise après correction d'un défaut (E21)

Les fichiers de l'enquête stockent le zéro comme un nombre minuscule.
Un programme écrit pour E14 testait « n'a jamais fumé régulièrement »
par une égalité qui ne marchait donc jamais : ces personnes étaient
exclues au lieu d'être comptées avec zéro année fumée. Le défaut est
corrigé et les tests E14 à E20 ont été relancés une fois chacun.

- 736 personnes retrouvées (échantillon de réglage : 11 490 au lieu de
  11 126 ; 569 décès au lieu de 551).
- **Aucun des 56 verdicts ne change.**

| Nombre | Avant | Après correction |
|---|---|---|
| Une année fumée, en années d'âge | 0,25 | 0,24 (0,14–0,34) |
| Tabac sur la croissance du clone | ×1,25 ; soutien 33,5 | ×1,25 ; soutien 32,7 |
| Modèle cellulaire, observés / attendus 2005–2014 | 0,95 (0,86–1,03) | 0,94 (0,85–1,02) |
| Quantité de cigarettes (E16) | 5,40 | 5,36 |
| Tour de taille (E18), échantillon complet | 4,91 | 4,12 |
| Prostate avec dépistage, 2007–2014 | 1,05 (0,94–1,15) | 1,08 (0,97–1,18) |
| Hérédité, prostate (premier site) | 11,3 | 10,9 |

Les journaux d'origine ne sont pas modifiés ; les journaux corrigés
sont dans `results/zero_fix/`. Les chiffres « après correction » sont
désormais ceux de référence.

## La vitesse des clones, mesurée directement (E22)

Dans le modèle, la vitesse de croissance d'un clone (g) n'est jamais
observée : elle est déduite des âges au décès. Nous l'avons comparée à
des clones réellement suivis chez des personnes : des clones de
cellules souches du sang porteurs d'une mutation, mesurés à plusieurs
prises de sang espacées de plusieurs années, dans deux tables
publiques.

| | Croissance par an | Temps de doublement |
|---|---|---|
| Modèle (déduit des décès par cancer) | 0,088 | 7,8 ans |
| Sardaigne, 791 clones, 317 personnes (Fabre et al. 2022) | 0,069 (0,060–0,076) | 10,0 ans |
| Hôpital américain, 736 clones (Mack, Pershad et al. 2025) | 0,040 (0,033–0,048) | 17 ans |

- La fourchette fixée d'avance allait de la moitié au double de la
  valeur du modèle (0,044 à 0,176). La première table y est, la seconde
  est juste en dessous (0,046 à 0,063 avec d'autres choix de clones).
- **Même ordre de grandeur ; le modèle est un peu rapide.**
- Les clones diffèrent selon le gène muté : de 0,04 à 0,10 par an. Le
  modèle n'a qu'une seule vitesse : c'est une simplification.
- Un quart des clones rétrécissent. Le modèle ne le décrit pas.
- La vitesse ne change pas avec l'âge entre 55 et 100 ans, comme le
  modèle le suppose.

Limites : ce sont des clones du sang, pas d'un organe ; les clones
visibles sont ceux qui ont déjà grossi ; aucune des deux tables ne
donne le tabac. Ce n'est pas une preuve du modèle : c'est la
vérification qu'un de ses nombres a une taille réaliste. Aucune table
publique de clones d'organe, de polypes ou d'organoïdes suivis pendant
des années n'a été trouvée.

## Taille du corps et énergie dans le modèle (E23)

Quatre pistes, chacune un seul coefficient sur le taux des premières
altérations. Seuil corrigé pour quatre pistes.

| Piste | Effet sur le taux de décès par cancer | Verdict |
|---|---|---|
| Taille (puissance : 3 si le cancer suit le nombre de cellules) | puissance +0,8 (−0,7 à +2,3) ; ×1,05 par 10 cm | non montré |
| LDH, enzyme de la fermentation lactique | ×1,13 par écart-type (1,06–1,20) | passe |
| Pouls au repos | ×1,08 par écart-type | sous le seuil |
| Calories d'une journée | rien | rien (prévu) |

- La LDH passe le seuil. En retirant les décès des cinq premières
  années, l'effet tombe à ×1,10, juste sous le seuil : une tumeur
  cachée peut élever la LDH. La cause peut être à l'envers. Mais les
  deux valeurs (1,13 et 1,10) ont des intervalles qui se recouvrent :
  la baisse elle-même n'est pas établie.
- La taille n'est pas montrée : l'intervalle contient zéro et la valeur
  publiée (environ 1,7). L'échantillon est trop petit pour trancher.
- Le modèle ne dit pas sur quelle étape ces facteurs agiraient.

Le même test a compté les « vides » (deuxième nombre de Betti) dans les
combinaisons de gènes mutés de 10 336 tumeurs : trois fois plus que le
hasard, mais un simple comptage le voit mieux. Détail :
[`PISTES-ENERGIE-TOPOLOGIE-GEOMETRIE.md`](PISTES-ENERGIE-TOPOLOGIE-GEOMETRIE.md).

## Le modèle élargi : plus d'étapes, le clone lui-même, d'autres sujets (22 novembre 2026)

Le module libre [`cellmodel/`](../cellmodel/README.md) a été étendu à partir de travaux
publiés par d'autres équipes. Aucun nouveau résultat sur des données : ce sont des outils,
vérifiés par dix-neuf tests.

| Ajout | Ce qu'il permet | D'après |
|---|---|---|
| Plusieurs événements rares avant le clone | Poser la question « combien d'étapes ? » organe par organe. Avec une étape, on retrouve notre modèle ; sans croissance, le modèle des années 1950 | le paquet R `msce` ; Luebeck et Moolgavkar 2002 |
| Le clone lui-même | Sa chance de s'éteindre, sa taille s'il survit, le nombre de clones visibles à un âge donné : des polypes comptés, la part des personnes avec un clone du sang | Kendall 1948 ; Dewanji, Venzon, Moolgavkar 1989 ; Watson, Blundell et coll. 2020 |
| Des expositions plus riches | Une dose qui change avec l'âge ; un effet qui s'estompe après l'arrêt | — |
| Un registre de valeurs | Chaque nombre porte sa source et son niveau de preuve (mesuré, ajusté, cité, supposé). Un nombre sans source est refusé | nos tests E17 à E22 |

Trois choses que cette lecture nous apprend :

- **Les âges des cancers ne fixent que trois combinaisons.** Deux biologies différentes
  donnent exactement le même risque à tout âge (Heidenreich et coll. 1997 ; Brouwer, Meza,
  Eisenberg 2017). Pour aller plus loin, il faut un nombre venu d'ailleurs : une vitesse de
  division, un comptage de clones.
- **La vitesse des clones visibles n'est pas g.** La plupart des clones s'éteignent par
  hasard ; les survivants sont plus gros que la moyenne. Exemple avec une division par an :
  après 30 ans, un clone sur dix survit, et il compte environ 150 cellules là où la formule
  simple en annonce 14. La comparaison de E22 (0,088 contre 0,069 et 0,040) est donc à lire
  avec cette réserve.
- **Plus d'étapes ajuste toujours au moins aussi bien.** Ce n'est pas une preuve.

Le même moteur décrit d'autres sujets que le cancer : tout ce qui commence par un
événement rare suivi d'une lignée qui grandit seule (clones du sang, polypes du côlon,
œsophage de Barrett, lignée résistante d'un microbe chez un malade, cellules qui héritent
d'un état épigénétique). Aucun de ces sujets n'a été testé ici.

## Coupler le modèle « par le bas », et le doubler « par le haut » (E25, E26)

**Par le bas (E25).** Six modèles ou mesures venus de la cellule ont
été branchés sur le modèle, un par un, avec un échantillon témoin
verrouillé : la surveillance immunitaire qui décline avec le thymus
(ρ montant avec l'âge), la numération des lymphocytes, le rapport
neutrophiles/lymphocytes, le ralentissement des clones après 70 ans,
la longueur des télomères, un compteur épigénétique de divisions.
**Aucun n'est gardé** (rapports de vraisemblance tous inférieurs à 1 ;
barre 6,24). Le rythme du thymus (0,044 par an) est rejeté : si on
l'impose, g tombe à 0,029 par an et le modèle ajuste nettement moins
bien (rapport de vraisemblance 45). Le g de 0,088 n'est donc pas, dans
ces données, un déclin immunitaire déguisé — sous cette forme-là du
moins. Limites : une seule prise de sang ; 619 décès en
développement ; toutes localisations confondues.

**Par le haut (E26).** Un modèle statistique sans biologie (régression
de Poisson par année de suivi, courbe libre de l'âge) a été ajusté sur
les mêmes personnes avec les mêmes informations. Hors échantillon, il
donne presque la même chose que le modèle cellulaire : observé/attendu
0,929 contre 0,937, concordance 0,796 contre 0,794, et les mêmes
risques à dix ans pour quatre profils inventés (à 0,4 point près). Un
modèle dual, qui part du modèle cellulaire et n'apprend que l'écart, ne
trouve rien à corriger. L'auto-ajustement du niveau, vague après vague,
n'avait pas de dérive à corriger.

Ce que cela change : le modèle cellulaire n'est pas meilleur qu'une
bonne formule statistique pour prédire, mais il n'est pas moins bon, et
lui seul dit où placer une exposition. Les deux se contrôlent. Le
moteur a aussi été comparé au paquet R `msce` : mêmes valeurs à dix
chiffres. Détail : `docs/COUPLAGES-MODELES-ASCENDANTS.md`,
`docs/MODELE-DUAL.md`.

## Organe par organe : un essai non concluant (E24)

Le modèle a été ajusté organe par organe sur les cancers déclarés par
les personnes, avec les nombres de cellules souches de Tomasetti et
Vogelstein (transcription non officielle). **Le test est non
informatif** : un garde-fou a échoué (prostate, g = 0,129 par an pour
0,18 à 0,27 attendu), parce que je l'avais écrit pour un autre réglage
du modèle (ρ ajusté, alors qu'ici ρ est fixé). Quatre ajustements sur
dix butent sur une borne : le modèle à deux étapes avec ρ fixé ne suit
pas les cancers de l'adulte jeune (col de l'utérus). À garder comme
pistes seulement : un facteur de détection supérieur à 1 dans huit
organes sur dix ; une corrélation de rang de +0,55 entre divisions de
cellules souches et risque, non significative avec huit organes. Un
test corrigé (E24-b) reste à décider.

## Et les « cellules virtuelles » ?

Depuis 2025, de grands modèles appris sur des millions de cellules
(Arc Institute, Google et Yale avec C2S-Scale, Google DeepMind avec
AlphaGenome 2) prédisent comment l'activité des gènes d'une cellule
change quand on la perturbe. Ils travaillent à l'échelle des molécules,
sur des heures ou des jours. Ils ne sont pas utilisables ici : nos
données sont une prise de sang et un certificat de décès par personne,
sur vingt ans. Une étude de 2025 (Ahlmann-Eltze et coll.) a aussi
montré qu'ils ne battaient pas encore une formule linéaire simple pour
prédire l'effet d'une perturbation. Références, lues en résumé
seulement : `program/REFERENCES.md`.

Le lien possible, plus tard : ces modèles pourraient dire si un produit
fait se diviser davantage une cellule ; ce serait une valeur à mettre
dans le terme « croissance du clone » ci-dessus, à vérifier ensuite sur
des personnes.

## Organe par organe, refait (E24-b)

Refait le 22 novembre 2026 en laissant chaque organe choisir son taux
de conversion (test non aveugle : le journal d'E24 avait été lu). Les
quatre contrôles de reproduction passent (prostate 1999–2006 : 0,219
par an). Col, utérus et ovaire sont écartés par la règle des bornes.

| Question | Verdict | Chiffres |
|---|---|---|
| Les organes diffèrent en croissance clonale | CONFIRMÉ | 0,048 (mélanome) à 0,198 par an (prostate) ; rapport 196,85, barre 12,59 |
| Facteur de détection depuis 1990 | CONFIRMÉ | 6 organes sur 7 |
| Corrélation avec les divisions de cellules souches | RÉFUTÉ (prévu) | +0,55, p = 0,085, huit organes |
| Pente du risque sur les divisions | SANS RÉPONSE (prévu) | +0,26 [−0,10 ; +0,62] |
| Contraintes « cellules souches » | RÉFUTÉ | rejetées (120,94 et 247,91, barre 14,07) ; « cellules souches seules » meilleure de 63,48, contre la prévision |
| Une étape de plus | SANS RÉPONSE | garde-fou K4 en échec (mélanome) ; aucun gain au-dessus de 2,22 |

Après coup, non enregistré : l'étape supplémentaire qu'E24 affichait
pour la prostate et le sein disparaît quand la conversion est libre.

## Les remarques du Dr Maurin (22 novembre 2026) et ce qu'elles demandent au modèle

Première relecture humaine, orale, sur les mémos du 21 novembre ;
compte rendu complet dans
[`RELECTURE-Dr-Maurin-2026-11-22.md`](RELECTURE-Dr-Maurin-2026-11-22.md)
(non relu par lui ; avis d'expert, niveau X). Une remarque ne change
pas un nombre du modèle : elle devient une hypothèse à tester.

| Remarque | Où cela entrerait | État |
|---|---|---|
| Les perturbateurs n'agissent pas en proportion de la dose ; effets à faible dose ; mélanges | S : courbe libre de la dose, score de mélange | Non testé. Nos tests supposaient un effet régulier : « non montré » est donc plus faible qu'écrit |
| Tout le monde est exposé | Pas de groupe témoin non exposé | Limite à écrire dans chaque résultat sur les perturbateurs |
| La quantité fumée agit à partir de 15 cigarettes par jour environ | M : seuil au lieu d'un effet régulier (E16) | Non testé ; faisable |
| Le bas revenu, c'est aussi un diagnostic plus tardif et moins de soins | M : sur le délai entre cancer et décès, pas sur les cellules | Non testable sans diagnostics datés |
| Il existe des marqueurs sanguins (PSA, antigène carcino-embryonnaire, gamma-GT…) ; ils servent surtout au suivi | S puis M | Gamma-GT détenue, non testée ; PSA à télécharger. Notre phrase « aucun marqueur » était mal écrite : corrigée |
| L'immunité faiblit avec l'âge | M (conversion ou croissance) | Testé en E25, non gardé avec une prise de sang unique |
| Trois hérédités : génomique, fœto-maternelle, milieu partagé | Terme de fragilité | Non testable ici |
| Qui mange bio mange plus de fruits et légumes | Refaire E3 à quantité égale | Non testé ; faisable |
| L'inflammation de l'obésité mène à des mutations | M : sur l'initiation | E18 n'a pas pu séparer les sites |

## Ce qui ferait évoluer le modèle

| Ce qui manque | Ce que cela permettrait | Où le trouver |
|---|---|---|
| Les cancers des parents, grands-parents, oncles et tantes | Mettre une vraie base héréditaire à la place d'un terme non observé | Une cohorte avec antécédents familiaux et données individuelles ; aucune trouvée en accès public |
| Le type de cancer | Un k et des expositions par organe (poumon, côlon, sein, prostate) ; aujourd'hui tous les cancers sont mêlés | Les fichiers publics ne donnent que « décès par cancer » |
| Le diagnostic, et non le décès | Séparer l'apparition du cancer de sa survie | Registres reliés à l'enquête (accès restreint) |
| Des mesures répétées, avec leurs dates | Suivre l'exposition au cours de la vie au lieu d'une seule prise de sang ; c'est la condition pour dire sur quelle propriété des cellules un facteur agit (E18) | Cohortes avec plusieurs visites ; poids à 25 ans et poids maximal déclarés dans l'enquête (non utilisés jusqu'ici) |
| La méthylation chez plus de personnes | Tester si l'horloge porte de l'information au-delà du tabac | 2 532 personnes seulement aujourd'hui |
| Des expériences sur cellules | Vérifier un mécanisme (dommage, multiplication) plutôt qu'une association | Jeux de données d'exposition contrôlée, avec témoins |

## Ce que le modèle ne dit pas

- Il n'est pas démontré : beaucoup de mécanismes donnent la même courbe.
- Aucun de ses termes n'est une cause établie ; chaque mesure est prise
  une seule fois.
- Il porte sur le décès par cancer, tous types confondus, chez des
  adultes américains, sans pondération.
- Les vagues de test ont été lues plusieurs fois (E13 à E21, E23 ; E22 utilise d'autres données).
- Il ne dit rien des cancers de l'enfant.
