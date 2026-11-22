# Avec quoi coupler le modèle cellulaire ? Modèles construits « par le bas », littérature, code public, et test E25

*Note rédigée par un modèle de langage le 22 novembre 2026. Non relue
par un humain. Niveau de preuve : littérature et code externe [L] ;
nos calculs [C]. Aucune affirmation clinique.*

## 1. La question

Notre modèle (initiation r, croissance du clone g, conversion ρ, cinq
ans de délai) est ajusté « par le haut » : il part des âges au décès
ou au diagnostic et remonte vers trois nombres. Les âges ne fixent que
g et le produit r·ρ (Heidenreich 1997 ; Brouwer, Meza, Eisenberg
2017). Pour aller plus loin, il faut des mesures ou des modèles
construits « par le bas » — à partir des cellules, des clones, du
système immunitaire — qui fixent un des nombres de l'extérieur.

Recherche du 22 novembre 2026 : PubMed (six requêtes), alphaXiv,
recherche web, recherche de dépôts GitHub. Douze textes complets en
accès libre ont été téléchargés (hors dépôt, non redistribués) et
quatre dépôts de code lus.

## 2. Ce qui existe, et sur quel nombre du modèle cela agit

| Modèle ou mesure « par le bas » | Source | Ce qu'il fixerait | Données qu'il faut | Chez nous |
|---|---|---|---|---|
| Surveillance immunitaire qui décline avec le thymus : la production de lymphocytes T tombe comme exp(−0,044 t) par an ; un risque montant comme exp(+0,044 t) ajuste beaucoup de cancers | Palmer et coll. 2018 | une montée de ρ (ou une baisse de l'extinction des clones) avec l'âge, à un rythme **mesuré ailleurs** | aucune mesure personnelle ; ou numération des lymphocytes | **testé (E25, H1 et H2)** |
| Inflammation qui pilote le modèle à deux étapes (I-TSCE), avec un modèle de dose en amont | Cox 2019 | g (promotion) | marqueurs d'inflammation | **testé (E25, H3)** ; composite déjà dans le modèle (E13, E18) |
| Dynamique des clones du sang : avantage sélectif par variant, 11 à 19 % par an ; environ trois clones avantagés entrent dans le réservoir de cellules souches par an et se font concurrence | Watson et coll. 2020 ; Mon Père et coll. 2026 ; Fabre et coll. 2022 | g mesuré directement ; un ralentissement de g avec l'âge | suivis de clones (nous en avons deux) | E22 ; **ralentissement testé (E25, H4)** |
| Compteurs épigénétiques de divisions (epiTOC, epiTOC2, stemTOC) : la méthylation de certains sites compte les divisions des cellules souches | Yang et coll. 2016 ; Zhu et coll. 2024 ; revue de Teschendorff 2024 | r, par personne (plus de divisions, plus d'initiations) : c'est la grandeur de Tomasetti et Vogelstein, mesurée chez l'individu | méthylation par site ; l'enquête ne publie qu'un compteur déjà calculé (`YangCell`) | **testé (E25, H6)** |
| Télomères : nombre de divisions restantes | — | g ou le plafond du clone | longueur des télomères mesurée (1999–2002) | **testé (E25, H5)** |
| Taux de mutation des tissus normaux : 47 substitutions par an dans les cryptes du côlon humain ; de 11 à 1 879 par cellule et par an selon l'organe ; multiplié par 2,4 dans le côlon inflammatoire | Cagan et coll. 2022 ; Ng et coll. 2023 ; Olafsson et coll. 2020 | r par organe (mutations × taille de la cible) | taux par tissu, à apparier à nos organes | non testé : à joindre au modèle par organe (E24) |
| Dynamique des cryptes : 5 à 7 cellules souches actives par crypte, dérive neutre, fixation en plusieurs années, fission de 0,7 % des cryptes par an ; mutations pilotes dans environ 1 % des cryptes normales à l'âge moyen | Baker et coll. 2014 ; Nicholson et coll. 2018 ; Lee-Six et coll. 2019 | r du côlon : mutation × probabilité de fixation, au lieu d'un nombre libre | aucune donnée nouvelle : des valeurs publiées | non testé : à joindre à E24 (côlon) |
| Adénomes observés en coloscopie, modèles à plusieurs étapes ajustés sur les adénomes eux-mêmes | Simonetto et coll. 2023 | g mesuré sur la lésion ; nombre d'étapes | données de coloscopie (non publiques) | non testé |
| Taille de la tumeur au diagnostic à la place d'un délai fixe | Mohammad Mirzaei et coll. 2025 | notre délai de cinq ans ; sépare détection et risque | tailles au diagnostic (registres) | non testé |
| Champ précancéreux précoce (œsophage) | Luebeck et coll. 2021 | une étape de plus, datée | tendances d'incidence sur un siècle | non testé |

Trois remarques tirées de ces lectures.

1. **Notre écart « clones visibles plus lents que g » a un précédent.**
   Simonetto et coll. écrivent que la croissance nette des petits
   adénomes reste sous 0,08 par an, quand les ajustements sur
   l'incidence donnent environ le double. Nous avions trouvé la même
   chose dans le sang (E22 : 0,069 et 0,040 mesurés, 0,088 ajusté).
   Deux lectures possibles : les clones qui mènent au cancer sont les
   plus rapides ; ou bien g absorbe autre chose que la croissance —
   par exemple un déclin de la surveillance immunitaire. C'est ce que
   teste H1.
2. **Le modèle immunitaire et le modèle à mutations ajustent les
   mêmes courbes.** Palmer et coll. le disent eux-mêmes : leurs deux
   modèles se recouvrent. Les âges seuls ne trancheront pas ; il faut
   une mesure du système immunitaire par personne.
3. **Les compteurs de divisions récents (stemTOC) demandent la
   méthylation site par site**, que l'enquête américaine ne publie
   pas. Seul l'ancien compteur est disponible chez nous.

## 3. Le code public lu

| Dépôt | Contenu | Licence | Usage chez nous |
|---|---|---|---|
| `cran/msce` (C. Simonetto, version 1.0.2) | risque et survie des modèles à expansion clonale, solution exacte à deux étapes, solveur numérique à plusieurs étapes, deux jeux de données (radon, tabac) | GPL ≥ 2 | **Vérification croisée** : notre moteur reproduit les valeurs de test publiées du modèle exact à dix chiffres (ln survie −0,01164061 ; risque 0,0006881582), en posant g = γ − ν. Le test numérique à quatre étapes du paquet a une autre structure (expansion dans une étape intermédiaire) : non comparable. |
| `blundelllab/ClonalHematopoiesis` | carnets et données de Watson et coll. 2020 : avantage sélectif par variant (DNMT3A R882H : 14,8 % par an [14,1–15,7]), taux de mutation par site | GPL 3 | valeurs de référence pour g dans le sang ; plus élevées que nos mesures longitudinales (5 à 10 % par an par gène) : l'écart est connu (ralentissement avec l'âge, Fabre 2022) |
| `aet21/EpiMitClocks` | sept compteurs épigénétiques de divisions (epiTOC1-3, stemTOC, HypoClock, RepliTali, EpiCMIT) | GPL 2 | utilisable le jour où nous aurons une méthylation par site dans un tissu |
| `lkskstlr/msce` | boîte à outils MATLAB : dépistage des lésions précancéreuses du côlon (Jeon et coll. 2008) | MIT | piste pour relier le modèle au dépistage |
| `Albluca/ImmuneModelSEER` | code du modèle immunitaire de Palmer et coll. (cité dans l'article ; non lu) | — | — |

Aucun code externe n'a été copié dans le dépôt.

## 4. Les six hypothèses testées (E25)

Boucle de type *autoresearch* (comme E4) : un banc d'essai fixe, une
seule mesure (le rapport de vraisemblance), des hypothèses essayées
dans un ordre fixé, « garder si la mesure s'améliore », un échantillon
témoin verrouillé (40 %) lu une seule fois, et des boucles nulles.
Pré-enregistrement : `protocol/PREREG-E25-couplings-from-below.md`.

| | Couplage | Changement dans le modèle | Prédit |
|---|---|---|---|
| H1 | thymus | ρ × exp(a × âge) | non gardé (indiscernable de g) |
| H2 | lymphocytes de la personne | sur ρ, a < 0 | non gardé |
| H3 | rapport neutrophiles/lymphocytes | sur g, a > 0 | gardé et répliqué |
| H4 | ralentissement des clones | g × exp(c) après 70 ans | non gardé |
| H5 | télomères mesurés (1999–2002) | sur g | ne passe pas |
| H6 | compteur épigénétique de divisions (1999–2002) | sur r | ne passe pas |

Les résultats sont en section 5.

## 5. Résultats d'E25 (exécution unique, 22 novembre 2026)

31 158 adultes avec numération, 1 032 décès par cancer ; développement
18 695 (619 décès), témoin verrouillé 12 463 (413 décès).

| | Estimation | Rapport de vraisemblance (développement) | Témoin | Verdict |
|---|---|---|---|---|
| H1 thymus | −0,0001 par an | 0,00 | 0,90 | non gardée ; le rythme 0,044 est rejeté (45,0 ; g tomberait à 0,029) |
| H2 lymphocytes | −0,026 | 0,31 | 0,94 | non gardée |
| H3 neutrophiles/lymphocytes | −0,002 | 0,03 | 0,44 | non gardée (ma prédiction est réfutée) |
| H4 ralentissement après 70 ans | +0,09 | 0,65 | 2,41 | non gardée |
| H5 télomères (6 793 adultes, 343 décès) | −0,005 | 0,15 | — | ne passe pas |
| H6 compteur de divisions (2 025 adultes, 194 décès) | +0,066 | 0,91 | — | ne passe pas |

Garde-fous : moteur conforme aux valeurs du paquet `msce` ; modèle de
base d'E21 reproduit ; 0 boucle nulle sur 20 ne garde une hypothèse.

**Lecture.** Aucun des couplages testables avec nos données n'ajoute
quoi que ce soit. Le g de 0,088 par an n'est pas, ici, un déclin
immunitaire déguisé sous la forme de Palmer et coll. Ce que cela ne
dit pas : qu'une meilleure mesure immunitaire échouerait ; qu'un effet
plus petit que −0,3 par écart-type n'existe pas ; ce qui se passe
organe par organe.

## 6. Ce qui reste à faire, par ordre d'intérêt

1. **Joindre E24** : r par organe contraint par les cellules souches
   (Tomasetti et Vogelstein), puis par le taux de mutation mesuré du
   tissu et la probabilité de fixation dans la crypte (côlon).
2. **Une mesure immunitaire par personne meilleure qu'une numération** :
   les proportions de cellules estimées par méthylation existent pour
   1999–2002 (peu de décès).
3. **Remplacer le délai fixe par la taille au diagnostic** (registres).
4. **Compteur de divisions dans le tissu**, pas dans le sang, avec
   `EpiMitClocks`, sur des données publiques de tissu normal.

## Sources

Articles obtenus par PubMed (identifiants DOI) :

- Palmer et coll. 2018, PNAS — [10.1073/pnas.1714478115](https://doi.org/10.1073/pnas.1714478115)
- Brouwer, Meza, Eisenberg 2017, PLoS Comput Biol — [10.1371/journal.pcbi.1005431](https://doi.org/10.1371/journal.pcbi.1005431)
- Watson et coll. 2020, Science — [10.1126/science.aay9333](https://doi.org/10.1126/science.aay9333)
- Mon Père et coll. 2026, Cancer Discovery — [10.1158/2159-8290.CD-25-0990](https://doi.org/10.1158/2159-8290.CD-25-0990)
- Cox 2019, Crit Rev Toxicol — [10.1080/10408444.2019.1692779](https://doi.org/10.1080/10408444.2019.1692779)
- Zhu T. et coll. 2024, Nat Commun — [10.1038/s41467-024-48649-8](https://doi.org/10.1038/s41467-024-48649-8)
- Teschendorff A. E. 2024, Phil Trans R Soc B — [10.1098/rstb.2023.0054](https://doi.org/10.1098/rstb.2023.0054)
- Cagan et coll. 2022, Nature — [10.1038/s41586-022-04618-z](https://doi.org/10.1038/s41586-022-04618-z)
- Ng et coll. 2023, Oncogene — [10.1038/s41388-023-02802-7](https://doi.org/10.1038/s41388-023-02802-7)
- Olafsson et coll. 2020, Cell — [10.1016/j.cell.2020.06.036](https://doi.org/10.1016/j.cell.2020.06.036)
- Baker et coll. 2014, Cell Reports — [10.1016/j.celrep.2014.07.019](https://doi.org/10.1016/j.celrep.2014.07.019)
- Nicholson et coll. 2018, Cell Stem Cell — [10.1016/j.stem.2018.04.020](https://doi.org/10.1016/j.stem.2018.04.020)
- Lee-Six et coll. 2019, Nature — [10.1038/s41586-019-1672-7](https://doi.org/10.1038/s41586-019-1672-7)
- Simonetto C. et coll. 2023, PLoS Comput Biol — [10.1371/journal.pcbi.1010831](https://doi.org/10.1371/journal.pcbi.1010831)
- Mohammad Mirzaei et coll. 2025, Cancer Research — [10.1158/0008-5472.CAN-25-0186](https://doi.org/10.1158/0008-5472.CAN-25-0186)
- Luebeck E. G. et coll. 2021, PLoS Comput Biol — [10.1371/journal.pcbi.1008961](https://doi.org/10.1371/journal.pcbi.1008961)

Code : [cran/msce](https://github.com/cran/msce) ·
[blundelllab/ClonalHematopoiesis](https://github.com/blundelllab/ClonalHematopoiesis) ·
[aet21/EpiMitClocks](https://github.com/aet21/EpiMitClocks) ·
[lkskstlr/msce](https://github.com/lkskstlr/msce) ·
[page CRAN de msce](https://cran.r-project.org/web/packages/msce/index.html)

Fabre et coll. 2022 et Yang et coll. 2016 sont cités d'après nos
tests antérieurs (E22, E11) et non relus aujourd'hui. Les valeurs
tirées de résumés (et non des textes complets) sont celles de Mon
Père, Mohammad Mirzaei, Ng, Olafsson, Lee-Six, Baker et Nicholson.
