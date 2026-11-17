# Module 3 — Épigénétique et cancer

Rédigé par une IA, non relu. **Ce module contient des faits écrits de
mémoire, marqués [M]. Ils sont à vérifier, pas à apprendre tels quels.**
Rien ici n'est un conseil médical.

**Question de départ.** Pourquoi un projet sur le cancer s'intéresse-t-il à
des marques qui ne changent pas l'ADN ?

## Objectifs

Tu sais distinguer oncogène et gène suppresseur de tumeur ; expliquer
comment une marque mal placée peut avoir le même effet qu'une mutation ;
vérifier un fait dans une source et le citer.

## 1. Le cancer en deux idées

Un cancer naît de cellules qui se divisent sans obéir aux contrôles
habituels. Deux familles de gènes sont en cause :

- les **oncogènes** : des gènes qui poussent à la division et qui, trop
  actifs, deviennent un accélérateur bloqué ;
- les **gènes suppresseurs de tumeurs** : des freins. Il faut en général
  perdre les deux copies pour que le frein lâche.

## 2. Éteindre sans muter

Un gène suppresseur peut être perdu par mutation. Il peut aussi être
**éteint** par des marques, la séquence restant intacte : pour la cellule,
le résultat est le même. À l'inverse, un oncogène peut être allumé parce
que les marques qui le tenaient éteint ont disparu.

Différence capitale : une mutation est définitive, une marque est en
principe réversible. C'est ce qui a motivé des médicaments visant les
enzymes qui écrivent ou effacent les marques.

## 3. Les enzymes en cause — tout ce tableau est [M]

| Enzyme ou gène | Rôle normal | Ce qui est rapporté dans des cancers |
|---|---|---|
| DNMT3A | pose la méthylation de l'ADN | muté dans des leucémies aiguës myéloïdes |
| TET2 | amorce l'effacement de la méthylation | muté dans des cancers du sang |
| IDH1, IDH2 | enzymes du métabolisme | mutées, elles produisent une molécule qui bloque les TET (gliomes, leucémies) |
| EZH2 (dans PRC2) | pose H3K27me3 | mutations qui l'activent dans certains lymphomes |
| Histone H3, mutation K27M | porte la marque | l'histone mutée bloque PRC2 ; gliomes de l'enfant |
| MLH1, MGMT | réparation de l'ADN | promoteur méthylé, donc gène éteint, dans des cancers colorectaux et des glioblastomes |

Médicaments [M] : azacitidine et décitabine, qui diminuent la méthylation
de l'ADN ; tazémétostat, inhibiteur d'EZH2. Le dépôt note que ce dernier
aurait été retiré en mars 2026, d'après des articles de presse seulement.

Un point à remarquer : PRC2 est trop actif dans certains cancers et
insuffisant dans d'autres. Le même complexe peut jouer dans les deux sens
selon le tissu. [M]

## 4. Ce que le projet en fait

Le projet ne propose aucun traitement. Il pose une question plus étroite :
si la mémoire épigénétique est un interrupteur (module 4), peut-on calculer
exactement, puis prouver, le niveau d'activité de l'enzyme en dessous
duquel l'état se perd ? Aujourd'hui, aucun modèle n'est encore choisi et
aucun résultat de ce type n'existe.

## 5. Vérifier un fait : la méthode

1. Formule le fait en une phrase précise.
2. Cherche une **source de synthèse** : ton manuel, une revue publiée, un
   site institutionnel (Institut national du cancer, par exemple).
3. Note la référence complète et, si possible, la phrase exacte qui
   confirme.
4. Conclus par un seul mot : **confirmé**, **nuancé** (préciser) ou
   **non trouvé**. « Non trouvé » ne veut pas dire « faux ».

## Exercices

1. Explique à quelqu'un qui n'a pas fait de biologie pourquoi il faut en
   général perdre les deux copies d'un gène suppresseur, mais une seule
   modification d'un oncogène.
2. Un gène suppresseur a une séquence parfaitement normale dans une tumeur,
   mais sa protéine est absente. Propose une explication épigénétique.
3. **Le travail de ce module.** Choisis cinq lignes du tableau de la
   section 3 et vérifie-les par la méthode de la section 5. Reporte le
   résultat dans le carnet, puis dans `docs/ETUDE-BIOLOGIQUE-G1.md` en
   remplaçant [M] par ta référence. Montre à Henry ce dont tu doutes.
4. Pourquoi le projet écrit-il « aurait été retiré » à propos du
   tazémétostat, et non « a été retiré » ?

## Corrigé

1. Un frein en double : tant qu'une copie fonctionne, la voiture freine. Un
   accélérateur bloqué suffit seul à emballer le moteur.
2. Promoteur méthylé, ou gène couvert de H3K27me3 : le gène est intact mais
   n'est pas transcrit.
3. Pas de corrigé : c'est ta contribution. Si tu trouves une ligne fausse,
   c'est le meilleur résultat possible pour le projet.
4. Parce que la seule source consultée est la presse, pas le texte de
   l'autorité de santé ni du fabricant. Le projet ne s'autorise pas à
   affirmer ce qu'il n'a pas lu à la source.
