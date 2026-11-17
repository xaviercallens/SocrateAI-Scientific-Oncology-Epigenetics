# Dossier biologique pour le choix du modèle (G1) — brouillon à corriger

**Rédigé le 17 novembre 2026** par un modèle de langage (Claude, Anthropic),
à la demande de Xavier, **pour Aurélia Callens et non par elle**. Non relu.
Aurélia est étudiante en biologie et apprend avec le projet : ce brouillon
est un support de travail (modules 3 et 7 de `cours/`), à vérifier avec
l'aide d'Henry et de ses enseignants. Aucune recommandation diagnostique ou thérapeutique n'en découle.

Étiquettes :
- **[R]** : article retrouvé pendant cette session ; seul le résumé a été lu.
- **[M]** : connaissance générale restituée de mémoire par le modèle, sans
  source ouverte. À confirmer ou corriger, référence à l'appui.

Données bibliographiques : PubMed, Consensus, alphaXiv.

## 1. La question

Quel petit modèle d'« interrupteur » épigénétique retenir pour la suite
(calcul certifié, puis preuve en Lean) ? Il doit avoir un lien avec une
enzyme qui compte en cancérologie, s'écrire avec peu de variables (six au
plus), et sa bistabilité ne doit pas avoir déjà été démontrée
rigoureusement.

## 2. Famille 1 — rétroaction sur les marques des nucléosomes

**Mécanisme.** Un nucléosome marqué recrute l'enzyme qui pose la même marque
sur d'autres nucléosomes. Le modèle fondateur a été construit sur la région
silencieuse du type sexuel de la levure *S. pombe*. Il obtient une
bistabilité robuste, qui résiste au bruit et au partage aléatoire des
nucléosomes à la réplication, à deux conditions : une coopérativité (plus
d'un nucléosome marqué intervient) et une action à distance, au-delà du
voisin immédiat [R : Dodd et al. 2007, *Cell*,
[10.1016/j.cell.2007.02.053](https://doi.org/10.1016/j.cell.2007.02.053)].

**Travaux théoriques postérieurs.** Paysage épigénétique et apparition de la
bistabilité par calcul analytique [R : Sood et Zhang 2020, *Phys Rev E*] ;
taux de basculement dû à la réplication, obtenu analytiquement [R : Movilla
Miangolarra et Howard 2024, *Phys Biol*,
[10.1088/1478-3975/ad942c](https://doi.org/10.1088/1478-3975/ad942c)] ;
analyse mathématique d'un circuit de modification de la chromatine [R, titre
et début du résumé seulement : arXiv 2405.10184].

**Lien avec le cancer.** Indirect : c'est le schéma général dont les deux
autres familles sont des cas particuliers. [M]

**Verdict de la recherche d'antériorité : retirée.** Mise à jour après
lecture des textes entiers par l'IA (`results/g1b_fulltext_reading.md`) :
la condition de bistabilité est publiée sous forme exacte dans trois
articles (Micheelsen et al. 2010, équation 3 ; Jost 2014, équations 5 et
6 ; Movilla Miangolarra et Howard 2024, équations 3 à 7 et annexe A).
Confirmation par une personne encore due.

## 3. Famille 2 — maintien de la méthylation de l'ADN

**Mécanisme.** Après la réplication, chaque site CpG méthylé se retrouve
méthylé sur un seul brin. Le modèle classique traite les sites comme
indépendants. Des simulations sur plusieurs cycles cellulaires montrent que
ce modèle ne reproduit pas les observations, alors qu'une collaboration
entre sites voisins (les sites méthylés recrutent les enzymes de
méthylation, les sites non méthylés celles de déméthylation) donne deux
états hérités stables, îlot hyperméthylé ou hypométhylé [R : Haerter et al.,
*Nucleic Acids Res*, paru en ligne en 2013]. Un modèle stochastique avec
recrutement des Dnmt et interaction Dnmt1–PCNA prédit aussi une bistabilité
[R : Utsey et Keener 2020, *Bull Math Biol*,
[10.1007/s11538-020-00765-4](https://doi.org/10.1007/s11538-020-00765-4)].
Autres modèles : [R : Zagkos et al. 2018, *J Theor Biol*] ; couplage avec un
réseau de gènes [R : Chen, Al-Radhawi, Sontag 2020, *Epigenetics*,
[10.1080/15592294.2020.1805686](https://doi.org/10.1080/15592294.2020.1805686)].

**Lien avec le cancer.** [M], tout ce paragraphe est à vérifier :
- DNMT1 entretient la méthylation, DNMT3A et DNMT3B l'établissent ; les
  enzymes TET l'effacent par oxydation.
- Mutations de *DNMT3A* et de *TET2* fréquentes dans les leucémies aiguës
  myéloïdes et l'hématopoïèse clonale.
- Mutations d'*IDH1* et *IDH2* : production de 2-hydroxyglutarate, qui
  inhibe les TET, d'où une hyperméthylation (gliomes, leucémies).
- Hyperméthylation de promoteurs de gènes suppresseurs de tumeurs ;
  exemples : *MLH1* dans le cancer colorectal, *MGMT* dans le glioblastome.
- Agents hypométhylants (azacitidine, décitabine) utilisés dans les
  syndromes myélodysplasiques et certaines leucémies.

**Mise à jour (recherche sémantique, `results/g1c_semantic_screen.md`) :
retirée, sous réserve.** Un article de 2006 (Sontag, Lorincz et Luebeck,
*J Theor Biol*) décrit un modèle de méthylation des CpG avec bifurcations
et coexistence de deux états stables ; seul son résumé a été lu.

**Verdict précédent : conservée comme piste étroite (provisoire).** La première
recherche avait manqué l'article fondateur ; refaite, elle le retrouve.
Aucune formule exacte ni preuve de la région de bistabilité d'un modèle
déterministe de collaboration entre CpG n'a été trouvée. Deux articles non
lus en entier pourraient en contenir une : Utsey et Keener 2020 ; Chen,
Al-Radhawi et Sontag 2020. Des résultats rigoureux existent sur une autre
question, le comportement aléatoire d'un circuit incluant la méthylation
(arXiv 2405.10184).

## 4. Famille 3 — propagation de H3K27me3 par PRC2

**Mécanisme.** PRC2 pose la marque H3K27me3, associée à une extinction
stable des gènes. La marque recrute et active PRC2, qui la pose sur les
histones voisines : un mécanisme de lecture-écriture qui permet la
transmission à travers la réplication [R : Lövkvist et al. 2021, *eLife*].
Le cas le mieux étudié est végétal : la vernalisation chez *Arabidopsis*, où
le gène *FLC* est éteint après le froid. La marque s'accumule d'abord dans
une petite région de nucléation ; les simulations prédisent un basculement
tout ou rien de chaque copie du gène, ce que l'expérience confirme [R : Angel
et al. 2011, *Nature*,
[10.1038/nature10241](https://doi.org/10.1038/nature10241)]. Une phase
supplémentaire de maintien à long terme a été décrite [R : Qüesta et al.
2020, *Genes Dev*,
[10.1101/gad.333245.119](https://doi.org/10.1101/gad.333245.119)]. Un modèle
où la transcription s'oppose à l'extinction par PRC2 donne des états actif
et réprimé bistables, et la lenteur de la dynamique filtre les fluctuations
passagères [R : Berry et al. 2017, *Cell Systems*]. Un modèle à 144 états
conclut que la chromatine dite « en attente » serait bistable plutôt que
bivalente [R : Sneppen et Ringrose 2019, *Nat Commun*]. Revue et guide de
simulation : [R : Lövkvist et Howard 2021, *Biochem Soc Trans* ; Menon et
Howard 2022, *Methods Mol Biol*,
[10.1007/978-1-0716-2481-4_19](https://doi.org/10.1007/978-1-0716-2481-4_19)].

**Lien avec le cancer.** [M], tout ce paragraphe est à vérifier :
- EZH2 est la sous-unité catalytique de PRC2.
- Mutations activatrices d'*EZH2* (tyrosine 641) dans des lymphomes
  folliculaires et diffus à grandes cellules B.
- Mutation H3K27M des gliomes diffus de la ligne médiane : l'histone mutée
  inhibe PRC2 et fait chuter H3K27me3.
- Pertes de fonction de PRC2 dans d'autres tumeurs : le même complexe peut
  jouer dans les deux sens selon le tissu.
- Le tazémétostat, inhibiteur d'EZH2 ; le dépôt note un retrait en mars
  2026, connu par des articles de presse seulement (`program/REFERENCES.md`).
- Dialogue entre EZH2 et méthylation de l'ADN [R, résumé :
  10.1038/s41467-026-69308-0].

**Verdict : retirée pour sa forme générale.** Jost (2014) traite le modèle
à trois états sous forme exacte et cite la méthylation de H3K27 de type
Polycomb comme cas d'application. Les variantes propres à PRC2 (niveaux
me0 à me3, transcription qui s'oppose à l'extinction, Berry et al. 2017)
n'ont pas été examinées.

## 5. Comparaison

| Critère | Famille 1 | Famille 2 | Famille 3 |
|---|---|---|---|
| Enzyme d'intérêt en cancérologie | générique | DNMT, TET, IDH [M] | EZH2 / PRC2 [M] |
| Bistabilité annoncée dans la littérature | oui [R] | oui [R] | oui [R] |
| Analyse exacte déjà publiée | oui, trois articles | non trouvée ; deux articles à lire | oui pour la forme générale |
| Données expérimentales quantitatives | levure [R] | cellules de mammifères [R] | surtout la plante [R] |
| Verdict | retirée | retirée, sous réserve | retirée (forme générale) |

Limite de la famille 3 à garder en tête : les mesures les plus fines
viennent d'une plante. Passer à une cellule tumorale humaine est une
extrapolation que le modèle ne justifie pas à lui seul.

## 6. Lectures demandées, par ordre de priorité

Pour chacune, la question est la même : la bistabilité y est-elle
**démontrée** (théorème, calcul exact) ou **simulée** ?

Liste mise à jour après la lecture des textes entiers par l'IA.

0. **En premier :** Sontag, Lorincz, Luebeck 2006, *J Theor Biol* 242:890
   (PMID 16806276) — les états d'équilibre et la bifurcation y sont-ils
   calculés exactement ? Décide du sort de la famille 2.
1. Utsey et Keener 2020, *Bull Math Biol* — l'approximation de champ moyen
   y donne-t-elle les états stationnaires sous forme exacte ? Décide du
   sort de la famille 2.
2. Chen, Al-Radhawi, Sontag 2020, *Epigenetics* — même question.
3. Pour confirmer les retraits, trois vérifications courtes : Micheelsen et
   al. 2010 (arXiv 1002.1600), équation 3 ; Jost 2014 (arXiv 1401.2749),
   équations 5 et 6 et page 2 ; Movilla Miangolarra et Howard 2024 (arXiv
   2407.06019), annexe A.
4. Berry et al. 2017, *Cell Systems* — existe-t-il une version déterministe
   du modèle, et comment est-elle analysée ?

## 7. Questions ouvertes

Pour Aurélia, Henry, et toute personne compétente qui lira ce dossier.

- Les paragraphes [M] des sections 3 et 4 sont-ils exacts ? Par quelles
  références de synthèse les remplacer ?
- Entre méthylation de l'ADN et H3K27me3, laquelle offre les mesures
  cinétiques les plus fiables dans des cellules humaines ?
- Un modèle à une seule marque a-t-il un sens biologique, ou faut-il au
  moins le couplage entre les deux ?
- Y a-t-il une famille de modèles que cette liste oublie ?

## 8. Limites de ce dossier

Résumés seulement, aucun texte intégral ouvert. Sept requêtes PubMed fixées à
l'avance, trop étroites (0 à 6 résultats chacune). Les revues de
mathématiques sont mal couvertes par PubMed. Une recherche trouve, elle
n'exclut pas : « non trouvé » ne veut pas dire « n'existe pas ».
