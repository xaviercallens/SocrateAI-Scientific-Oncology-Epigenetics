# Travail pratique — des données réelles : la méthylation est-elle bimodale ?

Rédigé par une IA, non relu. À faire après le module 2. Les chiffres viennent
de `results/methylation_bimodality_log.txt`. Rien ici n'est un conseil
médical.

## La question

Les modèles d'interrupteur (module 4) existent pour expliquer une
observation : un site CpG, dans un tissu, est soit presque toujours méthylé,
soit presque jamais, rarement entre les deux. Avant de bâtir quoi que ce
soit là-dessus, le projet a vérifié l'observation sur des données publiques.
C'est un fait connu ; l'intérêt est de contrôler notre propre outil.

## Les données

Un jeu de données public, déposé sur Hugging Face
(`openaging/human_methylation_bench_ver1_train`) : 7 270 échantillons
humains, presque tous de sang, issus de 65 études ; pour chacun, la valeur
bêta de 13 655 sites CpG. La **valeur bêta** d'un site est la proportion de
molécules d'ADN méthylées à cet endroit dans l'échantillon : 0, jamais ;
1, toujours.

## Ce qui a été fixé avant de regarder

Un échantillon est dit « bimodal » si ses sites s'entassent aux deux bouts
(près de 0 et près de 1) avec un creux au milieu, selon deux critères
chiffrés écrits à l'avance. Verdict prévu : **confirmé** si au moins 90 %
des échantillons sont bimodaux ; **partiel** entre 50 et 90 % ; **non
confirmé** en dessous.

Quatre témoins, sur des données fabriquées : un mélange à deux bosses doit
être reconnu ; des données uniformes, des données à une bosse centrale, et
des données entassées d'un seul côté ne doivent pas l'être. Les quatre ont
réussi (100, 0, 0 et 0 sur 100).

## Le résultat

- 6 525 échantillons sur 7 270 sont bimodaux : **89,8 %**.
- Le seuil était 90 %. Verdict : **partiel**.
- En moyenne par site : 69 % des sites sont presque jamais méthylés, 13 %
  presque toujours, 4 % seulement au milieu.

Histogramme des moyennes par site, en dix tranches de 0 à 1 :

    0,0–0,1  ████████████████████████████████████████  7345
    0,1–0,2  ███████████  2051
    0,2–0,3  ███  621
    0,3–0,4  ██  438
    0,4–0,5  ██  318
    0,5–0,6  ██  284
    0,6–0,7  ██  325
    0,7–0,8  ███  533
    0,8–0,9  ███████  1252
    0,9–1,0  ███  488

## Ce qu'il faut en penser

**Il manque 0,2 point, et le verdict reste « partiel ».** La tentation est
grande d'arrondir à 90 %, ou de trouver après coup une raison d'écarter
quelques échantillons. Le projet ne le fait pas : un seuil déplacé après
avoir vu le résultat ne vaut plus rien. On peut en revanche chercher,
en le disant, d'où vient l'écart : les puces les plus anciennes (GPL8490)
ne donnent que 72 % d'échantillons bimodaux.

**Les deux bosses ne sont pas égales.** Beaucoup plus de sites non méthylés
que de sites méthylés. Ce n'est pas le génome : ces 13 655 sites ont été
choisis par les fabricants de puces, surtout près des débuts de gènes, où
la méthylation est rare.

**Deux bosses ne prouvent pas un interrupteur.** Que les sites soient
répartis en deux groupes à un instant donné est compatible avec un
mécanisme d'interrupteur à chaque site ; cela ne le démontre pas. La
séquence d'ADN autour du site pourrait fixer son état une fois pour toutes
et donner la même image.

**Le sang est un mélange de cellules.** Une valeur de 0,5 peut vouloir dire
« à moitié méthylé dans chaque cellule » ou « méthylé dans la moitié des
cellules ». La puce ne distingue pas.

## Exercices

1. Un site a une valeur bêta de 0,9 dans un échantillon de sang. Donne deux
   situations cellulaires différentes qui produisent cette valeur.
2. Sur l'histogramme, quelle part des sites a une moyenne entre 0,4 et
   0,6 ? Vérifie avec les nombres (284 + 318, sur 13 655).
3. Pourquoi fallait-il le témoin « tout entassé d'un seul côté » ?
4. Un collègue propose d'exclure les 112 échantillons de la puce ancienne
   pour passer au-dessus de 90 %. Que lui réponds-tu ?
5. Propose une expérience ou une mesure qui distinguerait « interrupteur »
   de « état fixé par la séquence ». Note-la dans le carnet ; il n'y a pas
   de corrigé, et c'est une vraie question de recherche.

## Corrigé

1. Toutes les cellules méthylées à 90 % des copies, ce qui n'a guère de sens
   pour deux copies par cellule ; ou bien, plus plausible, 90 % des cellules
   méthylées sur leurs deux copies et 10 % non méthylées ; ou encore un
   mélange de types cellulaires aux états différents.
2. 602 sur 13 655, soit 4,4 %.
3. Parce qu'un seul tas près de 0 n'est pas « deux états ». Sans ce témoin,
   l'outil aurait pu appeler bimodal un échantillon où presque rien n'est
   méthylé.
4. Que la règle d'exclusion n'était pas écrite à l'avance. On peut publier
   l'analyse avec et sans, en la disant exploratoire ; le verdict
   enregistré reste « partiel ».
