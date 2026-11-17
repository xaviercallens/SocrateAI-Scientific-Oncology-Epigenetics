# Module 2 — Chromatine et épigénétique

Rédigé par une IA, non relu. Ton manuel fait foi.

**Question de départ.** Si l'état allumé-éteint n'est pas écrit dans la
séquence, où est-il écrit, et comment survit-il à la division ?

## Objectifs

Tu sais décrire un nucléosome ; citer deux types de marques ; expliquer la
boucle « lire-écrire » ; dire pourquoi la réplication met la mémoire en
danger.

## 1. L'emballage de l'ADN

Mis bout à bout, l'ADN d'une cellule humaine mesure environ deux mètres,
dans un noyau de quelques millièmes de millimètre. Il est donc enroulé.
L'unité d'enroulement est le **nucléosome** : environ 147 paires de bases
d'ADN autour d'un cœur de huit protéines, les histones (deux exemplaires de
chacune des histones H2A, H2B, H3 et H4). L'ensemble ADN et protéines
s'appelle la **chromatine**.

Une chromatine serrée rend les gènes peu accessibles, donc peu lus ; une
chromatine ouverte les laisse lire.

## 2. Les marques

Deux grandes familles, toutes deux étudiées par le projet.

**Sur l'ADN : la méthylation.** Un groupe méthyle est ajouté à une cytosine,
presque toujours quand elle est suivie d'une guanine (site noté CpG). Un
promoteur riche en CpG méthylés est en général éteint. Les enzymes qui
écrivent s'appellent DNMT ; celles qui amorcent l'effacement, TET.

**Sur les histones.** Les extrémités des histones dépassent du nucléosome
et peuvent porter des groupes chimiques. Le nom d'une marque se lit ainsi :
**H3K27me3** = histone **H3**, lysine (**K**) en position **27**, portant
trois groupes méthyle (**me3**). Cette marque est associée à des gènes
éteints. Elle est posée par un complexe appelé PRC2, dont l'enzyme active
est EZH2.

## 3. Écrire, lire, effacer

Pour chaque marque il existe des enzymes qui la posent (écrire), des
protéines qui la reconnaissent (lire) et des enzymes qui la retirent
(effacer). Le point décisif : certaines protéines **lisent et écrivent à la
fois**. PRC2 reconnaît H3K27me3 et, une fois fixé, pose la même marque sur
les nucléosomes voisins.

C'est une **boucle de renforcement** : plus il y a de marques, plus il s'en
pose. Une telle boucle peut maintenir un état sans signal extérieur.

## 4. Le problème de la réplication

À la réplication, les anciens nucléosomes sont répartis au hasard entre les
deux molécules filles et complétés par des nucléosomes neufs, sans marque.
Chaque fille hérite donc d'environ la moitié des marques. Pour l'ADN, le
brin neuf n'est pas méthylé : chaque site se retrouve méthylé d'un seul
côté.

Si rien ne se passait, les marques seraient divisées par deux à chaque
division et disparaîtraient vite. La boucle lire-écrire les reconstitue :
les marques restantes recrutent l'enzyme, qui complète. C'est le mécanisme
proposé pour la **mémoire épigénétique**.

## 5. Trois exemples classiques à chercher dans ton manuel

- L'inactivation d'un des deux chromosomes X chez les femelles de
  mammifères, visible sur le pelage des chattes tricolores.
- L'empreinte parentale : certains gènes ne sont exprimés que sur la copie
  venue du père, ou de la mère.
- La vernalisation : une plante « se souvient » de l'hiver et fleurit au
  printemps. C'est le système sur lequel l'un des modèles du projet a été
  construit (Angel et al. 2011, résumé lu par l'IA).

## Lien avec le projet

Les trois familles de modèles que le projet a examinées correspondent aux
sections ci-dessus : boucle générale sur les nucléosomes (section 3),
méthylation de l'ADN (section 2), PRC2 et H3K27me3 (sections 2 et 3). Le
premier modèle publié de la boucle (Dodd et al. 2007) concluait que la
mémoire n'est robuste que si plusieurs nucléosomes marqués coopèrent et si
l'action porte au-delà du voisin immédiat. Le module 4 te fait voir
pourquoi la coopération est nécessaire.

## Exercices

1. Décode : H3K4me3, H3K9me2, H4K20me1.
2. Un domaine compte 60 nucléosomes, tous marqués. Combien environ sont
   marqués juste après la réplication, sur chaque fille ? Et après trois
   divisions sans aucune réécriture ?
3. Dessine la boucle lire-écrire de PRC2 en quatre flèches au plus.
   Photographie le schéma et note son emplacement dans le carnet.
4. Pourquoi un site CpG méthylé d'un seul côté après la réplication
   peut-il servir de « pense-bête » à l'enzyme d'entretien ?
5. Vrai ou faux : « une marque épigénétique change la séquence d'ADN ».

## Corrigé

1. Histone H3, lysine 4, trois méthyles ; H3, lysine 9, deux méthyles ; H4,
   lysine 20, un méthyle.
2. Environ 30 ; puis environ 60 / 8, soit 7 ou 8.
3. Marque → recrute PRC2 → PRC2 marque le voisin → davantage de marques.
4. Le brin ancien porte encore le méthyle : il indique que le site était
   méthylé, et l'enzyme complète le brin neuf en face.
5. Faux. Elle s'ajoute sur l'ADN ou sur les histones, sans toucher à la
   suite des lettres.
