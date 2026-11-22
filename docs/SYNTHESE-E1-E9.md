# Synthèse des tests E1 à E9 : exposition, revenu, alimentation, horloge épigénétique et décès par cancer

**21 novembre 2026. Rédigée par un modèle de langage (Claude, Anthropic) à
la demande de Xavier Callens. Non relue par une personne. Niveau C
(calculé) ; chaque chiffre renvoie à un journal du dossier `results/`.**

**Ce document n'est pas un avis médical. Aucun marqueur décrit ici ne
détecte un cancer, et rien ici ne doit orienter une prise de sang, un
régime ou une décision de soin.**

## 1. Ce qui a été fait

Neuf tests écrits avant de regarder les données (`protocol/PREREG-E1` à
`E9`), sur des données publiques : une expérience sur cellules (GEO) et
l'enquête de santé américaine NHANES, 1999–2014, reliée aux décès jusqu'en
2019. Les écarts au plan, avec leur sens, sont dans
`protocol/AMENDMENTS.md`.

Le critère suivi est le **décès par cancer**, tous cancers confondus. Ce
n'est ni la survenue d'un cancer, ni son diagnostic.

## 2. Les facteurs, classés par solidité

Regroupement de huit vagues de l'enquête (37 763 adultes sans cancer
antérieur, 1 230 décès par cancer, 11 ans de suivi médian). Rapport de
risque de décès par cancer, intervalle à 95 %. Sauf pour le tabac, tout
est calculé à tabac égal (statut déclaré et cotinine). Journal :
`results/pooled_risk_factors_b_log.txt`.

**Solides (résistent à la correction pour 25 facteurs testés)**

| Facteur | Rapport de risque |
|---|---|
| Fumeur actuel contre jamais fumé | 2,88 (2,38–3,49) |
| Ancien fumeur contre jamais fumé | 1,47 (1,23–1,77) |
| Cotinine sanguine, par écart-type | 1,49 (1,41–1,58) |
| Indice de distribution des globules rouges (IDR), par écart-type | 1,23 (1,16–1,32) |
| Albumine, par écart-type | 0,80 (0,71–0,89) |
| CRP, par écart-type | 1,17 (1,06–1,29), de justesse |

**Probables (intervalle à 95 % hors de 1, mais ne résistent pas à la
correction)**

| Facteur | Rapport de risque |
|---|---|
| Revenu bas contre revenu élevé | 1,43 (1,13–1,80) |
| Obésité (IMC ≥ 30) contre IMC 18,5–25 | 1,23 (1,04–1,45) |
| Tour de taille, par écart-type | 1,10 (1,02–1,19) |
| Hémoglobine, par écart-type | 0,88 (0,80–0,98) |
| Créatinine, par écart-type | 1,06 (1,01–1,12) |
| Vitamine C alimentaire, par écart-type | 0,94 (0,88–0,995) |

**Non montrés**

Fibres 0,92 (0,84–1,00) ; sucres 1,04 ; graisses saturées 1,03 ; sodium
1,00 ; alcool d'un ou deux jours 0,96 ; HbA1c 1,00 ; volume globulaire
moyen 1,06 ; globules blancs 1,08 ; lymphocytes 0,99 ; plaquettes 1,01 ;
surpoids (IMC 25–30) 1,05 ; niveau d'études 1,26 (0,95–1,66).

La vague 2003–2004, jamais utilisée auparavant, redonne seule le tabac
(2,36 ; 1,59–3,49), l'IDR (1,24) et l'albumine (0,82).

## 3. L'alimentation

Deux journées de rappel alimentaire au lieu d'une, sur huit vagues.
Aucun nutriment ne passe la correction. Fibres et vitamine C vont dans le
sens attendu (moins de décès) avec des intervalles qui frôlent 1 ; en
écartant les deux premières années de suivi, les fibres donnent 0,90
(0,83–0,97). C'est un indice, pas un résultat.

Les groupes d'aliments (fruits, légumes, viande rouge, charcuterie) n'ont
pas pu être analysés : les fichiers publics sont des archives exécutables
qui n'ont pas été ouvertes.

## 4. L'horloge épigénétique

Mesurée chez 2 532 adultes de 50 ans et plus (1999–2002). Elle n'est pas
dans le regroupement ci-dessus.

| Question | Réponse | Test |
|---|---|---|
| Le tabac accélère-t-il l'horloge ? | Oui, avec la dose (+5,5 ans chez les fumeurs, −2,1 chez les non-fumeurs) | E7 |
| Ralentit-elle après l'arrêt ? | Oui, sur des dizaines d'années ; une trace reste à 20 ans | E7 |
| La corpulence l'accélère-t-elle ? | Oui, chez les non-fumeurs, palier par palier, avec une trace du poids d'il y a dix ans | E8 |
| Le bas revenu l'accélère-t-il ? | Oui (−0,20 ; −0,14 à tabac déclaré égal) | E5 |
| Annonce-t-elle le décès par cancer ? | Oui en apparence (1,48), mais ce lien est l'estimation du tabac qu'elle contient (1,07 une fois celle-ci retirée) | E5, E6 |
| Améliore-t-elle le classement des personnes ? | Non (+0,001) | E7 |
| Une horloge sans tabac annonce-t-elle le cancer ? | Non montré (1,15 ; 0,99–1,34) | E8 |

L'horloge est un bon **enregistreur** des expositions passées (tabac,
corpulence). Elle n'est pas, dans ces données, un indicateur de cancer
futur au-delà de ces expositions.

## 5. Peut-on prédire ? Ce que vaut un score combiné

Score réglé sur 60 % des personnes et lu sur les 40 % restants (15 105
adultes, 492 décès par cancer). La mesure est la capacité à classer
correctement deux personnes (0,5 = hasard, 1 = parfait).

| Ce que l'on connaît | Capacité à classer |
|---|---|
| Âge et sexe | 0,826 |
| + tabac | 0,846 |
| + corpulence, revenu, études, alimentation | 0,841 |
| + dix analyses de sang | 0,844 |

- Seul le tabac améliore le classement de façon sûre (+0,020).
- Le reste n'ajoute rien de mesurable, et la deuxième étape le dégrade
  légèrement (trop de coefficients pour le nombre de décès).
- Le dixième des personnes au score le plus élevé regroupe 35 % des
  décès par cancer, et 11,5 % de ce dixième est mort d'un cancer, contre
  3,3 % dans l'ensemble. **L'essentiel de ce pouvoir vient de l'âge.**

## 6. « Des marqueurs pour prédire et détecter en avance » : la réponse honnête

**Détecter : non.** Aucune de ces données ne contient le moment du
diagnostic. On ne peut pas y construire, ni y évaluer, un test de
détection.

**Prédire un risque : très peu au-delà de l'âge et du tabac.** Trois
analyses courantes sont associées au décès par cancer à tabac égal : IDR
élevé, albumine basse, CRP élevée. Ce sont des signes généraux
d'inflammation, de dénutrition ou de maladie déjà présente ; ils ne sont
pas propres au cancer et n'améliorent pas le classement des personnes.

Un test de dépistage se juge sur d'autres critères, qu'aucune analyse
d'ici ne fournit : un seuil, le nombre de fausses alertes, et la preuve
que tester réduit les décès.

## 6 bis. Ce que le tabac et l'obésité dérèglent, et les modèles élaborés (E10, ajouté après coup)

Le test enregistré a échoué sur un contrôle avant tout résultat ; les
chiffres viennent d'une seconde passe déclarée, restée à l'aveugle.
Journal : `results/mediators_and_ml_b_log.txt`.

- **Tabac.** Le cadmium du sang porte 42 % (25–59) du lien avec le décès
  par cancer ; le plomb 8 % ; l'inflammation 7 % ; toutes les mesures
  ensemble 59 %. Le cadmium est un cancérogène et aussi un marqueur
  durable de la quantité fumée : mécanisme ou meilleure mesure de la
  dose, ces données ne peuvent pas trancher.
- **Obésité.** CRP 43 %, albumine 35 %, GGT 20 %, avec des intervalles
  très larges ; glycémie, HbA1c, triglycérides, acide urique : rien.
- **Modèles élaborés.** Sur le décès par cancer à dix ans : formule âge,
  sexe, tabac 0,824 ; formule à 34 variables 0,819 ; arbres renforcés
  0,812. Un réseau de neurones mal réglé a échoué (0,553).
- Les intermédiaires supposés par la littérature (mutations, hormones
  dans les tissus) ne sont pas mesurés dans l'enquête.

## 6 ter. Perturbateurs mesurés, épigénome complet, modèles réglés (E11, E12, ajoutés après coup)

- **Perturbateurs et décès par cancer (E11).** Dix produits dosés, à tabac
  égal, 118 à 176 décès par produit. Aucun ne passe la correction pour dix
  tests. Un phtalate (MnBP) était suggestif : 1,21 (1,04–1,41).
- **Réplication (E12).** Dans les vagues 1999–2004, jamais utilisées pour
  cela (200 décès) : 1,04 (0,91–1,20). Non retrouvé. Le chiffre de E11 se
  lit comme le hasard parmi dix tests.
- **Épigénome complet (E11).** Les 29 marqueurs du fichier ensemble
  n'ajoutent rien au tabac (+0,001).
- **Modèles réglés (E11).** Formule 0,821 ; avec courbes 0,816 ; arbres
  renforcés 0,817 ; réseau de neurones 0,812 (il a appris, cette fois) ;
  moyenne des trois 0,824 ; âge, sexe, tabac seuls 0,822. Aucun gain.
- **Génétique.** Non testable : pas de données génétiques publiques dans
  l'enquête. Littérature (résumé seulement) : héritabilité du cancer de
  33 % chez les jumeaux nordiques.

## 6 quater. L'approche inversée : un modèle biologique écrit d'abord (E13, ajouté après coup)

Modèle à étapes : un cancer demande k événements rares successifs ; le
cadmium (dommages accumulés) accélère les premiers, l'inflammation
favorise la multiplication des cellules déjà touchées.

    rythme(âge) = c_sexe × âge^(k−1) × (1 + Cd/Cd0)^m × exp(p × I)

Réglé sur 1999–2004 seulement (596 décès), puis lu sur 2005–2014 (502
décès) sans rien retoucher. Journal : `results/mechanistic_backtest_log.txt`.

- k = 5,72 : dans la fourchette classique (4 à 8).
- Décès observés / attendus : 0,91 (0,83–0,98). Le modèle en prévoit 9 %
  de trop.
- Capacité à classer : 0,853, contre 0,848 pour une formule libre avec
  âge, sexe et tabac. Une formule libre avec les mêmes trois entrées fait
  exactement aussi bien : la forme biologique ne coûte rien, et ne
  rapporte rien de plus.
- Hérédité : l'enquête ne relève que le cancer de la prostate chez les
  hommes de la famille. Ceux qui en déclarent ont deux fois plus souvent
  un cancer de la prostate eux-mêmes (rapport de cotes 1,96 ; 1,36–2,72).
  Pour le décès par cancer en général : non montré.
- Un test réussi montre que le modèle est compatible avec les données,
  pas que les cellules se comportent ainsi.

## 6 quinquies. La baisse au fil des années, et le modèle continué (E14, ajouté après coup)

Le modèle E13 prévoyait 9 % de décès en trop sur 2005–2014. J'avais
avancé une explication : la mortalité par cancer baisse d'année en
année. Le test E14 la met à l'épreuve, et elle ne tient pas.
Journal : `results/mechanistic_model_v2_log.txt`.

- **Pas de baisse visible au fil du calendrier**, à âge, cadmium et
  inflammation égaux : le terme réglé va dans l'autre sens (hausse de
  1,1 % par an sur les huit vagues, intervalle d'une baisse de 0,3 % à
  une hausse de 2,5 %).
- **L'écart suit le temps écoulé depuis l'examen.** Décès observés /
  attendus : 0,60 les deux premières années, 0,82 de deux à cinq ans,
  puis 1,11 et 1,04. Les personnes retenues n'ont pas de cancer connu et
  sont assez bien pour venir à l'examen : elles meurent peu de cancer
  dans les premières années. Les vagues récentes, suivies moins
  longtemps, comptent plus de ces années-là.
- La correction enregistrée (une marche de deux ans) était trop
  grossière : elle n'a pas rapproché le rapport de 1 (0,87 au lieu de
  0,91). Prédiction réfutée.
- **Les années fumées comme du temps biologique ajouté** : chaque année
  fumée compte comme 0,25 année d'âge de plus (0,15–0,35). Avec ce
  terme, la part attribuée au cadmium baisse (exposant 0,80 → 0,47).
- Capacité à classer : 0,857 contre 0,851 pour le modèle E13 (gain
  +0,005 ; 0,002–0,009). C'est le premier gain enregistré de la série.
  Il est petit, et une formule libre avec les mêmes mesures fait pareil
  (0,856).
- Le terme métabolique (tour de taille, gamma-GT, hémoglobine glyquée)
  n'est pas montré (0,08 ; −0,05 à 0,22).
- La baisse nationale (environ 1,3 % par an aux États-Unis depuis 1991,
  Siegel 2020, résumé seul) vient en grande partie du recul du tabac,
  que le modèle porte déjà dans ses mesures. Non testé.

## 6 sexies. L'effet d'entrée modélisé (E15, ajouté après coup)

Le modèle reçoit un terme de plus : juste après l'examen, une part b des
décès par cancer manque, et ce manque s'efface en s années. Réglé sur
1999–2004, lu sur 2005–2014. Journal : `results/entry_effect_model_log.txt`.

- b = 0,76 (0,37–0,95) ; s = 2,7 ans (1,0–7,3). À un an de l'examen, le
  modèle compte 47 % des décès attendus ; à cinq ans, 88 %.
- Décès observés / attendus sur 2005–2014 : 0,95 (0,86–1,03).
  L'intervalle contient 1 ; il reste 5 % de trop en valeur centrale.
- En écartant simplement les cinq premières années de suivi, sans aucun
  terme d'entrée : 0,95 (0,85–1,06). Le résultat ne dépend donc pas de
  la forme choisie.
- Les années fumées : 0,25 année d'âge par année fumée (0,15–0,35),
  inchangé.
- Réserve : la forme du terme a été choisie après avoir vu E14, y
  compris sur les vagues de test. Seuls ses nombres sont appris sur les
  premières vagues.

## 6 septies. Quatre idées biologiques, une retenue (E16, ajouté après coup)

Règle fixée à l'avance : une idée est gardée si les données de 1999–2004
la soutiennent, avec le sens attendu. Journal :
`results/mechanistic_model_v4_log.txt`. Fiche du modèle :
`docs/MODELE-BIOLOGIQUE.md`.

- **La quantité fumée : retenue.** Plus on fume de cigarettes par jour,
  plus chaque année fumée ajoute de temps (40 par jour contre 10 : une
  fois et demie plus). Soutien faible : une idée sur quatre passe, et
  une sur cinq passerait par hasard.
- **Le tabac agissant aussi tard : non montré.** Je m'attendais à ce
  qu'il passe.
- **Une courbe différente chez l'homme et la femme : non montrée.**
- **Une fragilité héritée non observée : non montrée.**
- Le modèle obtenu reste juste sur 2005–2014 (0,96 ; 0,87–1,05), mais
  ne prévoit pas mieux qu'avant.
- « Non montré » ne veut pas dire « absent » : avec tous les cancers
  mêlés et 551 décès, ces effets sont difficiles à voir.

## 6 octies. Un modèle écrit au niveau de la cellule (E17, ajouté après coup)

Modèle à deux étapes avec expansion clonale : cellule initiée, clone
qui grandit, cellule maligne. Journal :
`results/cell_level_model_log.txt`.

- **Le tabac déplace surtout la croissance du clone** (× 1,25 pendant
  qu'on fume ; soutien 33,5 contre 20,8 pour l'initiation et 10,7 pour
  la conversion). L'écart est net (6,3 unités) ; je l'attendais faible.
- Ajouter l'initiation à la croissance n'apporte rien.
- Le modèle tient sur 2005–2014 (0,95 ; 0,86–1,03), y compris chez les
  anciens fumeurs selon le temps depuis l'arrêt (0,91, 0,93, 1,04).
- Il ne prévoit pas mieux que le modèle de référence, avec le même
  nombre de réglages (écart −4,9 ; −11,4 à +1,0). Il classe aussi bien
  (0,855 contre 0,856).
- Une ligne du journal compare des taux par an à des taux par
  décennie ; le chiffre corrigé vient d'une vérification faite après
  coup (`results/cell_level_unit_check_log.txt`).
- Les grands modèles de « cellule virtuelle » (2025–2026) ont été lus
  en résumé ; aucun n'est utilisable sur ces données.

## 6 nonies. Où agit chaque facteur dans le modèle cellulaire (E18, ajouté après coup)

Journal : `results/cell_factors_model_log.txt`.

- **Inflammation, cadmium, tour de taille** : les données ne disent pas
  sur quelle propriété des cellules ils agissent (écart le plus grand :
  1,5 unité, sous le seuil fixé de 2).
- **Le tour de taille est ajouté au modèle** (rapport 4,9 pour un seuil
  de 3,84). Soutien faible ; je m'attendais à ce qu'il ne passe pas.
  Le modèle reste juste (0,94 ; 0,85–1,02) et ne prévoit pas mieux.
- **Perturbateurs et pesticides** : aucun des neuf ne passe (plus grand
  rapport 3,9 pour un seuil corrigé de 10,4).
- **Épigénétique** : aucune des trois mesures ne passe ; l'écart d'âge
  de Horvath s'en approche le plus (4,7).
- **Hérédité** (cancer de la prostate dans la famille) : non montrée
  pour le décès par cancer en général, sens inverse.
- Chaque facteur est mesuré une fois et appliqué à toute la vie : c'est
  la limite principale.

## 6 decies. Le poids au cours de la vie ; la prostate (E19, ajouté après coup)

Journal : `results/cell_weight_prostate_log.txt` ; vérification après
coup : `results/cell_prostate_b1_check_log.txt`.

- **Durée d'obésité** (poids à 25 ans, poids maximal, poids mesuré) :
  non gardée, sur aucun des trois sites. **Corpulence à 25 ans** : non
  gardée.
- **Le tour de taille d'E18 ne tient pas** sur cet échantillon (2,2
  pour un seuil de 3,84). Il est retiré du modèle de référence.
- **Prostate** (627 cancers déclarés par les hommes) : le modèle réglé
  sur 1999–2006 attend trop peu de cancers en 2007–2014 (rapport 1,32 ;
  1,19–1,46). Il ne tient pas dans le temps pour cet organe.
- **Tabac et prostate** : pas d'association (contrôle négatif réussi).
- **Hérédité** : nettement soutenue (11,3 à 16,6), sans que le site
  soit tranché ; effet plus fort chez l'homme jeune dans les lectures
  les mieux ajustées.
- Une ligne du journal avait un défaut (âge du diagnostic au lieu de
  l'âge à l'examen), corrigé par une vérification déclarée.

## 6 undecies. Dépistage, alcool, origines, virus (E20, ajouté après coup)

Journal : `results/cell_leads_model_log.txt`.

- **Prostate et dépistage** : avec un seul nombre pour « diagnostiqué
  après 1990 », le modèle réglé sur 1999–2006 retrouve le nombre
  d'hommes atteints en 2007–2014 (1,05 ; 0,94–1,15, contre 1,32 sans).
  Il sous-estime encore les hommes de moins de 70 ans. L'hérédité tient.
- **Alcool** (×1,16) et **hépatite C** (×1,48) : sens attendu, sous le
  seuil corrigé. Non montrés, non absents.
- **Hépatite B, papillomavirus** (anticorps) : rien.
- **Origines** : les personnes nées hors des États-Unis meurent moins de
  cancer à âge et tabac égaux (×0,73) ; les groupes notés par l'enquête
  diffèrent. Cela reflète les conditions de vie et de soins autant que
  la biologie.
- **Défaut trouvé dans un script antérieur** : le zéro est stocké comme
  un nombre minuscule dans les fichiers ; jusqu'à 995 personnes « jamais
  fumeur régulier » ont été exclues des échantillons de E14 à E19.
  Aucune valeur fausse ; recalculé dans E21 (ci-dessous).

## 6 duodecies. Reprise après correction (E21, ajouté après coup)

Le défaut du zéro (voir 6 undecies) est corrigé ; E14 à E20 ont été
relancés. 736 personnes retrouvées ; **aucun des 56 verdicts ne
change** ; les chiffres bougent à la deuxième ou troisième décimale
(une année fumée vaut 0,24 année d'âge au lieu de 0,25 ; le modèle
cellulaire donne 0,94 au lieu de 0,95 sur 2005–2014). Comparaison :
`results/zero_fix/comparison_log.txt`.

## 6 terdecies. La vitesse des clones mesurée directement (E22, ajouté après coup)

Le modèle cellulaire déduit des âges au décès qu'un clone grossit de
0,088 par an. Deux tables publiques suivent des clones du sang chez les
mêmes personnes pendant des années : la vitesse médiane y est de 0,069
par an (0,060–0,076 ; Sardaigne, 791 clones) et de 0,040 (0,033–0,048 ;
hôpital américain, 736 clones). La fourchette fixée d'avance (0,044 à
0,176) contient la première valeur, pas la seconde. Les clones
diffèrent selon le gène muté (0,04 à 0,10 par an) ; un quart
rétrécissent ; pas de changement avec l'âge. Même ordre de grandeur,
dans un autre tissu : une vérification de taille, pas une preuve.
Journal : `results/clone_growth_measured_log.txt`.

## 6 quaterdecies. Taille, énergie, et vides topologiques (E23, ajouté après coup)

Deux parties. Dans le modèle cellulaire : la LDH (enzyme de la
fermentation lactique) va avec plus de décès par cancer (×1,13 par
écart-type ; 1,06–1,20), mais l'effet faiblit sans les cinq premières
années (×1,10, juste sous le seuil) : une tumeur cachée peut l'élever,
mais les deux intervalles se recouvrent et la baisse n'est pas établie.
La taille n'est pas montrée (puissance +0,8 ; −0,7 à +2,3 ; le nombre
de cellules prédit 3, la littérature 1,7). Pouls : sous le seuil.
Calories d'un jour : rien, comme prévu. En topologie : dans 10 336
tumeurs, le complexe des 30 gènes le plus souvent mutés a 53 vides
(deuxième nombre de Betti) contre 18 ± 9 dans des tables aléatoires de
même type de cancer (z = +3,8). Mais le comptage simple des groupes de
quatre gènes s'écarte davantage (z = −5,0) : la topologie ne fait pas
mieux, comme dans la partie I. Journaux :
`results/cell_size_energy_log.txt`,
`results/comutation_topology_log.txt`. Pistes :
`docs/PISTES-ENERGIE-TOPOLOGIE-GEOMETRIE.md`.

## 6 quindecies. Coupler le modèle avec des modèles « par le bas » (E25, ajouté après coup)

Six couplages tirés de la littérature, essayés dans une boucle à règle
fixe (garder si le rapport de vraisemblance dépasse 6,24 avec le signe
annoncé), sur 31 158 adultes et 1 032 décès par cancer, 40 % mis de
côté et lus une fois.

| Hypothèse | Estimation | Rapport de vraisemblance | Verdict |
|---|---|---|---|
| H1 conversion montant avec l'âge (thymus) | −0,0001 par an | 0,00 | non gardée ; 0,044 par an rejeté (45,0) |
| H2 lymphocytes sur la conversion | −0,026 par écart-type | 0,31 | non gardée |
| H3 rapport neutrophiles/lymphocytes sur g | −0,002 | 0,03 | non gardée (prédite gardée) |
| H4 g après 70 ans | +0,09 | 0,65 | non gardée |
| H5 télomères mesurés (1999–2002, 343 décès) | −0,005 | 0,15 | ne passe pas |
| H6 compteur épigénétique de divisions (194 décès) | +0,066 | 0,91 | ne passe pas |

Aucune boucle nulle sur vingt ne garde quoi que ce soit. En
simulation, la méthode retrouve un effet personnel de −0,30 par
écart-type et une montée de 0,044 par an ; des effets plus petits ne
sont pas exclus.

## 6 sexdecies. Un modèle dual (E26, ajouté après coup)

| Modèle (ajusté sur 1999–2004, lu sur 2005–2014 : 466 décès) | Observé/attendu | Concordance |
|---|---|---|
| M, cellulaire, figé | 0,937 [0,852 ; 1,022] | 0,7935 |
| S, statistique | 0,929 [0,845 ; 1,013] | 0,7956 |
| D, dual (M en point de départ) | 0,940 [0,854 ; 1,025] | 0,7900 |

V1 (D bat les deux) réfuté comme prédit ; V2 (M et S s'accordent)
confirmé ; V3 (la couche statistique voit un manque) réfuté, test peu
puissant ; V4 (l'auto-ajustement rapproche de 1) réfuté : 0,98 avant,
1,03 après, il n'y avait pas de dérive ; V5 (calibration entre 0,90 et
1,10) confirmé.

## 6 septdecies. Organe par organe, cellules souches (E24, ajouté après coup) : non informatif

Garde-fou K2 en échec : prostate g = 0,129 par an (attendu 0,18 à
0,27). Le garde-fou venait d'E20 (ρ ajusté, vagues 1999–2006) ; E24
fixe ρ et suit les personnes à partir de 20 ans : deux réglages
différents. Quatre ajustements sur une borne (col de l'utérus et
ovaire à 0,800 ; utérus et thyroïde à 0,003). Lectures sans verdict :
facteur de détection supérieur à 1 dans 8 organes sur 10 ; corrélation
de rang entre divisions de cellules souches sur la vie et risque à
80 ans +0,55 sur huit organes (p = 0,085) ; pente +0,26 ; les deux
contraintes liant l'initiation aux cellules souches sont rejetées ; une
étape de plus suggérée pour la prostate et le sein. Cinq heures de
calcul. Rien n'est refait.

## 6 octodecies. Organe par organe, refait (E24-b, ajouté après coup)

Le même test, en laissant chaque organe choisir son taux de conversion
(test non aveugle : le journal d'E24 avait été lu). Les quatre
contrôles de reproduction passent. Col, utérus et ovaire sont écartés
par une règle écrite à l'avance.

- **Confirmé :** les sept organes gardés diffèrent en croissance
  clonale, de 0,048 par an (mélanome) à 0,198 (prostate) ; rapport de
  vraisemblance 196,85 pour une barre de 12,59.
- **Confirmé :** un facteur de détection depuis 1990 dans 6 organes
  sur 7.
- **Non établi :** le lien avec les divisions de cellules souches
  (corrélation +0,55, p = 0,085 ; pente +0,26 [−0,10 ; +0,62] ; huit
  organes).
- **Rejetées :** les deux contraintes tirées des cellules souches.
- **Sans réponse :** une étape de plus avant le clone (la recherche a
  échoué pour le mélanome).

## 6 novodecies. La boucle sur le modèle dual (E27 à E32, ajouté après coup)

Six tests préparés pour chercher ce qui manque au modèle dual. Chacun
calcule d'abord, sur des données simulées, s'il pourrait voir l'effet
cherché ; sinon il s'arrête sans lire le résultat réel.

| Test | Question | Résultat |
|---|---|---|
| E27 | Chaque facteur est-il propre au décès par cancer ? | Inflammation, largeur des globules rouges et dose de tabac : partagés avec les autres décès. Score de tabac : plus fort pour le cancer (+0,368 contre +0,241), contre la prévision, et de façon fragile. Revenu, albumine : illisibles |
| E28 | Les clones sanguins se freinent-ils entre eux ? | Sans réponse (puissance 0,41 pour 0,80) |
| E29 | Les sites de méthylation « à deux états » reviennent-ils moins ? | Sans réponse (0 monde simulé sur 20) |
| E30, E31 | Taille de niche ; combinaisons de gènes évitées | Non lancés : deux tests de suite sans réponse arrêtent la boucle |
| E32 | Sur un essai publié (987 patientes), retrouve-t-on le résultat connu ? | Retrouvé (19,07 pour 3,84) ; un score de prolifération n'ajoute rien à la classe de la tumeur (4,70 pour 5,73), comme prévu |

Rien n'entre dans le modèle dual, comme le plan le prédisait. La mesure
utile : sur des données sans signal, « garder ce qui prédit un peu
mieux » garde quelque chose dans 17 % des boucles ; avec des barres
fixées à l'avance, 1,7 %.

## 6 vicies. La première relecture humaine (22 novembre 2026)

Le Dr Maurin a commenté de vive voix les mémos du 21 novembre
(`docs/RELECTURE-Dr-Maurin-2026-11-22.md` ; compte rendu qu'il n'a pas
relu ; avis d'expert, niveau X). Trois corrections :

- des marqueurs sanguins de cancer existent ; nous n'en avions testé
  aucun et ne pouvions rien en dire ;
- tout le monde est exposé aux perturbateurs, et l'effet ne suit pas
  forcément la dose : notre « non montré » est plus faible qu'écrit ;
- l'écart de revenu peut venir des soins (diagnostic plus tardif), pas
  des cellules.

Quatre tests en sont tirés (E33 à E36).

## 6 unvicies. Ce qui est vérifié par ordinateur, et la reproduction

- `lean/DualModel.lean` : 26 propriétés des formules du modèle dual,
  vérifiées par le noyau de Lean (l'auto-ajustement va dans le bon
  sens et ne dépasse jamais ; les âges ne voient que le produit
  initiation × conversion). Ce sont des propriétés de formules, pas de
  données.
- `lean/VerdictArithmetic.lean` : 26 comparaisons sur lesquelles
  reposent des verdicts, engendrées à partir des journaux. Le noyau
  vérifie la comparaison, pas les nombres.
- `REPRODUCE.md` : cinq niveaux de reproduction ; un manifeste de 331
  fichiers de données avec leurs empreintes ; trois tests relancés
  dans une copie jetable du dépôt, journaux identiques.
- Le paquet `callens_maurin` rend le modèle utilisable par d'autres.

## 7. Ce que tout cela ne dit pas

- Aucune cause n'est démontrée : ce sont des associations.
- Rien sur les perturbateurs endocriniens et le cancer (E1 à E3 : non
  montré, avec des tests qui supposaient un effet régulier avec la
  dose), ni sur l'enfant.
- Les huit vagues viennent d'une même enquête ; leur accord vaut moins
  que celui d'équipes indépendantes.
- Données américaines, non pondérées, une seule prise de sang.
- Le test E9 enregistré a échoué sur un contrôle ; les chiffres viennent
  d'une seconde passe déclarée après cet échec, dont la première partie
  avait été vue.

## 8. Où trouver le détail

| Test | Journal |
|---|---|
| E1 cellules exposées | `results/exposure_methylation_log.txt` |
| E2 travail et revenu | `results/exposure_work_income_log.txt` |
| E3 pesticides, bio | `results/pesticides_organic_log.txt` |
| E4 revenu, alimentation, cancer | `results/autoresearch_income_diet_log.txt` |
| E5 horloges, revenu, cancer | `results/epigenetic_clocks_log.txt` |
| E6 composantes de l'horloge | `results/grimage_components_log.txt` |
| E7 horloge, tabac, prises de sang | `results/clock_vs_blood_log.txt` |
| E8 corpulence et horloge | `results/corpulence_clock_log.txt` |
| E9 regroupement de huit vagues | `results/pooled_risk_factors_b_log.txt` |
