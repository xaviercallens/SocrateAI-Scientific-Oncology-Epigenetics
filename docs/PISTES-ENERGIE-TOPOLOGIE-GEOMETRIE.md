# Pistes : cancer et énergie, topologie (deuxième nombre de Betti), géométrie

*22 novembre 2026. Rédigé par un modèle de langage ; non relu par un
humain. Aucune de ces pistes n'est un conseil de santé.*

Ce document répond à une demande : repartir des travaux déjà validés du
programme (la topologie de la partie I, le modèle cellulaire des tests
E17 à E22) et chercher des pistes nouvelles. Il distingue ce qui a été
**testé** (test E23, enregistré avant calcul) de ce qui est seulement
**proposé**.

## 1. Ce que les travaux précédents imposent

- Partie I (topologie, simulations) : résultat négatif. Un nombre
  topologique ne vaut que s'il fait mieux qu'un nombre sans topologie.
  Le premier nombre de Betti (β₁, les boucles) n'était pas un indice de
  dérèglement. Une référence aléatoire mal construite avait donné 43 %
  de faux positifs.
- Modèle cellulaire (E17 à E22) : trois nombres par cellule
  (initiation, croissance du clone, conversion). Une piste est un seul
  coefficient ; le seuil est corrigé du nombre de pistes ; un facteur
  mesuré une seule fois ne dit pas sur quelle étape il agit.

- Bilan du programme (volets I à VI, document « Oncologie,
  épigénétique et personnalisation : bilan du programme ») : trois
  enseignements, appliqués ici tels quels.
  1. *Choisir après coup fabrique du signal* (treize essais sur des
     données sans effet donnent un résultat « significatif » dans 38 %
     des cas). Donc : quatre pistes seulement, écrites d'avance, seuil
     divisé par quatre ; en topologie, un seuil principal fixé d'avance
     et la recherche rejouée sur des tables où il n'y a rien à trouver.
  2. *Sur peu de données, le savoir compte plus que l'algorithme.*
     Donc : chaque piste part d'une idée de biologie et tient en un
     seul coefficient ; aucune recherche automatique.
  3. *Le nombre d'événements borne tout.* Donc : pour chaque piste non
     montrée, dire ce que l'échantillon permettait de voir et ce qu'il
     exclut (« non prouvé » n'est pas « exclu »).

- Note de direction D1 (« The Apparatus That Judges Surrogate
  Endpoints », 7 novembre 2026, volet II) : quatre règles, appliquées
  ici.
  1. *Publier l'intervalle, retenir l'étiquette.* Dans cette note, 29
     évaluations sur 40 annonçaient une catégorie que leur propre
     intervalle ne séparait pas de la voisine. « Passe » et « ne passe
     pas » sont aussi des étiquettes : chaque résultat ci-dessous est
     donné avec son intervalle, et un résultat proche du seuil est dit
     indécis.
  2. *Un classement de sous-groupes emboîtés ne se lit pas sans
     intervalle.* Dans la note, l'inversion de trois strates
     s'obtenait une fois sur huit par le seul hasard. Ici : ne pas
     classer hommes et femmes, ni « tout le suivi » contre « sans les
     cinq premières années », si les intervalles se recouvrent.
  3. *Un avantage apparent se dissout quand on resserre le plan* (trois
     fois sur trois dans le programme). Donc : référence aléatoire par
     type de cancer, et concurrent sans topologie.
  4. *Vérifier que c'est déjà fait avant de le revendiquer.* Une seule
     recherche n'a pas trouvé d'étude du complexe de co-mutation avec
     une telle référence ; l'absence n'est pas établie.

## 2. Pistes testées (E23)

### 2.1 Géométrie du corps : la taille

Idée : dans le modèle, le taux d'initiation compte les cellules à
risque. Un corps de même forme, plus grand d'un facteur λ, a λ³ fois
plus de cellules. Si le cancer suit le nombre de cellules, le taux doit
croître comme la taille à une puissance proche de 3. La littérature
donne environ 10 % de cancers en plus par 10 cm, soit une puissance
proche de 1,7 (Nunney 2018).

Résultat (31 180 adultes, 1 026 décès par cancer) : puissance estimée
+0,8, intervalle de −0,7 à +2,3. **Non montré** : l'intervalle contient
zéro et 1,7. Il ne contredit pas la littérature et ne la confirme pas.

Ce que l'échantillon permettait (calcul fait après coup, à partir de
la largeur de l'intervalle) :

- La puissance 3 (le cancer suit exactement le nombre de cellules) est
  juste **hors** de l'intervalle. Si elle était vraie, 1 026 décès
  suffisaient pour la voir neuf fois sur dix.
- La puissance 1,7 de la littérature demande environ **2 400 décès**
  pour passer le seuil quatre fois sur cinq : 2,3 fois ce que nous
  avons. C'est le troisième enseignement du bilan : le nombre
  d'événements borne tout.

### 2.2 Énergie : l'enzyme de la fermentation lactique (LDH)

Idée : beaucoup de tumeurs fermentent le glucose en lactate même en
présence d'oxygène (effet Warburg). La lactate déshydrogénase (LDH) du
sang en est une trace possible.

Résultat (31 193 adultes, 1 033 décès) : taux de décès par cancer
multiplié par 1,13 par écart-type de LDH (1,06 à 1,20). **Passe le
seuil** corrigé pour quatre pistes. Mais en retirant les décès des cinq
premières années, l'effet baisse (×1,10) et passe juste sous le seuil.
Une tumeur déjà présente et non diagnostiquée élève la LDH : la cause
peut être à l'envers.

Lecture corrigée par la règle 2 de la note D1 : les deux estimations
(×1,13, intervalle 1,06–1,20 ; ×1,10, intervalle 1,02–1,18) se
recouvrent presque entièrement. **La baisse n'est pas établie.** Le
rapport de vraisemblance tombe de 15,3 à 6,2 surtout parce qu'il reste
753 décès au lieu de 1 033 (à effet égal, il serait tombé à 11
environ). On ne peut donc dire ni que le signal vient de tumeurs
cachées, ni qu'il n'en vient pas. Le signe, lui, est établi dans les
deux cas : l'intervalle exclut l'absence d'effet.

### 2.3 Énergie : le pouls au repos

Résultat : ×1,08 par écart-type (1,01–1,14), juste sous le seuil ;
×1,02 en retirant les cinq premières années. **Indécis** : proche du
seuil, donc ni montré ni exclu (règle 1).

### 2.4 Énergie : les calories d'une journée

Prévu d'avance : rien (une journée rappelée est surtout du bruit).
Résultat : rien. Cela ne dit pas que l'apport d'énergie est sans effet ;
cela dit que cette mesure ne permet pas de le voir.

### 2.5 Topologie : les vides du complexe des mutations (β₂)

Objet : 10 336 tumeurs séquencées (MSK-IMPACT 2017), les 30 gènes le
plus souvent mutés. Un groupe de gènes forme une « face » si au moins
cinq tumeurs les portent tous. β₂ compte les **vides** : par exemple
quatre gènes dont chaque trio se rencontre, mais jamais les quatre
ensemble — une combinaison que les tumeurs évitent alors que chacune
de ses parties est tolérée.

Résultat :

| Au seuil de 5 tumeurs | Observé | Tables aléatoires (même type de cancer) | Écart (z) |
|---|---|---|---|
| β₂ (vides) | 53 | 18 ± 9 | +3,8 |
| Trios présents | 3 899 | 4 004 ± 24 | −4,4 |
| Quatuors présents | 21 128 | 23 517 ± 478 | −5,0 |

- Il y a **trois fois plus de vides que le hasard n'en fait** (T1
  confirmé). Les tumeurs évitent des combinaisons.
- Mais le simple comptage des quatuors le voit au moins aussi bien
  (z = −5,0 contre +3,8) : **la topologie ne passe pas la barrière**
  héritée de la partie I (T2 réfuté, comme prévu). Avec 200 tables
  aléatoires, un z est connu à quelques dixièmes près : on peut dire
  que β₂ ne fait pas mieux, pas que le comptage fait nettement mieux.
- L'écart de β₂ change avec le seuil (z = +5,3 à 3 tumeurs, +3,8 à 5,
  +7,7 à 10, +0,7 à 20). Ces seuils sont emboîtés : ne pas les classer
  (règle 2).
- Le type de cancer fait une grande part de la structure : contre des
  tables aléatoires qui ignorent le type, l'écart de β₂ monte à
  z = +9,3 (contre +3,8). C'est pourquoi la référence par type de
  cancer est la bonne. Le verdict enregistré pour cette idée (T3) est
  pourtant **réfuté**, parce que sa mesure était mal choisie : les 435
  paires de gènes existent toutes, dans les données comme au hasard,
  et ne peuvent donc rien montrer. Nous gardons le verdict tel quel.
- Exemples de quatuors évités (descriptif, aucun n'a été testé un par
  un) : KRAS + FAT1 + SMARCA4 + STK11 ; PIK3CA + ARID1A + CDKN2A +
  PTPRD. Chaque trio se trouve dans au moins 15 tumeurs, les quatre
  ensemble dans 4.
- À un seuil plus haut (20 tumeurs), ce sont les boucles (β₁ : 36
  contre 5 attendues, z = +13) et les quatuors (z = +9) qui s'écartent ;
  β₂ ne s'écarte plus. Lecture sans verdict.

Limites : un seul hôpital, un panel ciblé, la moitié de métastases ;
une combinaison évitée n'est pas montrée létale pour la cellule.

## 3. Pistes proposées, non testées

Aucun calcul n'a été fait sur ces pistes. Les travaux cités n'ont été
lus qu'en résumé.

1. **β₂ comme forme d'un tissu.** Une glande ou un organoïde sain est
   une coque de cellules autour d'une lumière : une cavité, donc
   β₂ = 1. Un carcinome qui comble la lumière la fait disparaître :
   β₂ = 0. C'est le sens le plus direct de β₂ en cancérologie. Il
   faudrait des images en trois dimensions d'organoïdes ; un travail
   récent applique l'inférence topologique aux organoïdes.
2. **β₁ des vaisseaux d'une tumeur.** Les réseaux de vaisseaux
   tumoraux ont plus de boucles et de tortuosité que les réseaux
   normaux ; des travaux suivent leur topologie sous traitement
   (Stolz et coll.). Lien avec l'énergie : les vaisseaux apportent
   l'oxygène.
3. **Surface ou volume.** Un clone qui croît par toute sa masse grossit
   de façon exponentielle ; un clone nourri par sa surface grossit
   comme le cube du temps. Notre modèle suppose l'exponentielle. Les
   clones du sang (E22) n'ont pas de surface ; une tumeur solide en a
   une. Des mesures répétées de nodules diraient laquelle des deux
   lois tient.
4. **Paradoxe de Peto et métabolisme.** Entre espèces, le cancer ne
   suit pas le nombre de cellules ; à l'intérieur d'une espèce, il
   semble le suivre (taille). Les grands animaux ont un métabolisme
   par cellule plus lent. Piste : remplacer « nombre de cellules » par
   « nombre de divisions par an » dans le taux d'initiation.
5. **Courbure des réseaux de gènes.** La courbure d'Ollivier-Ricci
   mesure la robustesse d'un réseau ; elle a été proposée comme marque
   des réseaux tumoraux. Soumise à la même barrière : fait-elle mieux
   que le simple nombre de liens ?
6. **Insuline à jeun et activité physique.** Présentes dans les
   données de l'enquête ; non testées ici pour ne pas multiplier les
   pistes dans un même test.

## 4. Ce qu'il faut retenir

- Une piste sur l'énergie passe le seuil (LDH), avec une réserve
  sérieuse : la cause peut être à l'envers, et ces données ne
  permettent pas de le savoir.
- La piste géométrique (taille) est plausible et non montrée ici.
- β₂ voit quelque chose de réel dans les tumeurs, mais un comptage
  simple le voit mieux. La règle de la partie I tient une seconde fois.
- Rien de tout cela ne s'applique à une personne.

## Sources

- Pré-enregistrement : `protocol/PREREG-E23-size-energy-topology.md`.
  Journaux : `results/cell_size_energy_log.txt`,
  `results/comutation_topology_log.txt`.
- Callens X, Callens A, Maurin H. The Apparatus That Judges Surrogate
  Endpoints. Rescoping direction D1. Note de direction, 7 novembre
  2026 (document du programme, volet II).
- Nunney L. Size matters: height, cell number and a person's risk of
  cancer. Proc R Soc B 2018.
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC6234890>
- Resting heart rate as a predictor of cancer mortality: a systematic
  review and meta-analysis.
  <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8037294/>
- Heart rate and risk of cancer death in healthy men.
  <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3149594/>
- Lactate déshydrogénase et mortalité (cohorte en population).
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC4815785>
- Zehir A et coll. Mutational landscape of metastatic cancer revealed
  from prospective clinical sequencing of 10,000 patients. Nat Med
  2017 (pmid 28481359). Données : cBioPortal, licence ODbL, non
  redistribuées ici.
- Multiscale topology characterises dynamic tumour vascular networks.
  <https://www.alphaxiv.org/abs/2008.08667>
- Topological inference for organoids.
  <https://www.alphaxiv.org/abs/2609.27668>
- Identifying key genes in cancer networks using persistent homology.
  <https://www.alphaxiv.org/abs/2409.19115>
