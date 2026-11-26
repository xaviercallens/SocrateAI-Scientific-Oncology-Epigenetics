# Plantes, régimes, sophrologie : peuvent-ils agir sur le cancer par les mécanismes déjà identifiés ?

*25 novembre 2026. Synthèse, pas un résultat de test : aucun calcul nouveau sur une issue (décès, cancer)
n'est fait ici. Les nombres viennent de nos journaux (tests déjà faits) ou des trois revues de littérature
du dossier [litterature-alternatifs/](litterature-alternatifs/) (sources retrouvées avec PMID ou DOI ; chiffres
lus dans les résumés, pas dans les textes complets). Seuls des **effectifs d'exposition** ont été comptés
dans NHANES (section 5). Rédigé par un modèle de langage (Claude) à la demande de Xavier Callens ; non
relu par une personne.*

> **Aucune affirmation clinique.** Rien ici ne dit qu'une plante, un régime ou une technique traite ou
> prévient un cancer, ni qu'il faut en prendre ou en arrêter. Le résultat le plus solide de la littérature
> sur ce sujet est défavorable : les personnes qui choisissent une médecine alternative **à la place** du
> traitement ont une mortalité 2,5 fois plus élevée (intervalle 1,88 à 3,27 ; Johnson 2018).

## 1. La question, et comment on y répond

Nos tests ont retenu ou écarté des mécanismes. La question est : un « traitement alternatif » peut-il
déplacer l'un d'eux, et ce déplacement change-t-il le cancer ? Comme dans
[IMMUNITE-FACTEURS.md](IMMUNITE-FACTEURS.md), il faut quatre maillons :

- (a) un mécanisme chez l'animal ou en culture ;
- (b) chez l'humain, le traitement déplace une mesure du mécanisme ;
- (c) chez l'humain, le traitement change le cancer (incidence, récidive, survie, décès) ;
- (d) chez l'humain, c'est bien par ce mécanisme que (c) passe.

Les mécanismes, et ce que nos tests en disent déjà :

| Mécanisme | Ce que nos tests ont trouvé | Conséquence pour un traitement qui viserait ce mécanisme |
|---|---|---|
| M1. Croissance des clones g (promotion) | Le tabac multiplie g par 1,25 (E17, E21) ; g mesuré sur des clones du sang : 0,069 par an (E22) ; E47 en cours de préparation | C'est le levier le plus fort du modèle : × 1,25 sur g donne un taux de décès plus élevé à 60 ans (le chiffre « × 2,05 » écrit ici le 25 novembre 2026 n'est dans aucun journal : **non calculé**, à recalculer par simulation, voir program/TREATMENT-G-T1.md). Un traitement qui baisserait g de quelques pour cent aurait un effet visible ; un qui le monterait aussi |
| M2. Initiation r, conversion ρ | Le tour de taille placé sur l'initiation (E18) ne tient pas sur un autre échantillon (E19) ; alcool non retenu sur le décès par cancer tous types (E20 : 3,76 et 1,49 pour une barre de 3,84) | Peu de prise dans nos données |
| M3. Inflammation (globules blancs, RDW, albumine, CRP) | Entre dans le modèle (p = 0,291) mais elle est **partagée** : elle va autant avec les autres décès qu'avec le cancer (E27) ; la CRP explique 43 % du lien obésité–décès par cancer, avec des intervalles très larges (E10-b) | Baisser la CRP ne prouve rien sur le cancer : c'est un marqueur de mauvaise santé en général |
| M4. Contrôle immunitaire | Lymphopénie : décès par cancer × 1,59, effet « en queue », pas en ligne (E42) ; lymphocytes génétiquement plus hauts : pas moins de cancers (E46 réfuté) ; symptômes dépressifs : 0,015 à 0,107 écart-type sur les lymphocytes (E45) | Déplacer un peu la numération au milieu de la distribution ne devrait rien changer ; seule la sortie de la lymphopénie compterait |
| M5. Épigénétique | 29 biomarqueurs épigénétiques ensemble n'ajoutent rien à la prédiction (E11 : +0,0014) ; aucun ne passe dans le modèle des cellules (E18) | Ralentir une horloge épigénétique n'a pas de conséquence mesurée sur le décès par cancer dans nos données |
| M6. Métabolisme (tour de taille, HbA1c, gamma-GT) | Terme métabolique non montré (E14) ; durée d'obésité non retenue (E19) ; gamma-GT réfutée par la règle (E35) ; énergie d'un jour : rien (E23) | Voir la tension de la section 4 |
| M7. Toxiques (cadmium) | Cadmium : terme du modèle (m = 0,396) ; il porte 42 % du coefficient du tabac (E10-b) ; achat de bio : pas l'effet attendu (E36) | Seul un traitement qui baisse le cadmium serait concerné ; aucun n'a été trouvé |

## 2. Ce que dit la littérature, par famille

### 2.1 Plantes ([revue](litterature-alternatifs/plantes.md), environ 95 sources)

| Plante ou complément | Mécanisme visé | (b) mesure humaine | (c) cancer humain | (d) | Lecture |
|---|---|---|---|---|---|
| Bêta-carotène, vitamine E à forte dose | M1, **sens néfaste** | — | essais randomisés défavorables : poumon +18 % (ATBC), RR 1,28 (CARET) ; prostate HR 1,17 (SELECT) | indirect : l'excès disparaît à l'arrêt | chaîne la plus complète de la revue, et elle va dans le mauvais sens |
| Vitamine C, 1 g par jour | M1 | **nul** sur la croissance de clones sanguins (EVITA, 109 personnes : −0,016 ; −0,096 à 0,064) | exploratoire | — | seule mesure randomisée directe de g |
| Curcumine, ail, gingembre | M3 | CRP en baisse (curcumine −3,67 mg/L, hétérogène ; ail −0,61 mg/L) | curcumine nulle (polypes, prostate) ; ail : mortalité gastrique HR 0,66 (0,43–1,00), incidence inchangée | absent ou négatif | s'arrête à (b) |
| Thé vert, resvératrol, lycopène | M3, M5 | CRP inchangée ; méthylation de quelques gènes sur quelques dizaines de personnes | deux petits essais positifs sur les adénomes, le plus grand nul | négatif | pas de voie montrée |
| PSK, lentinane, gui | M4 | faible (activité NK, quelques numérations) | PSK avec chimiothérapie : HR 0,71 à 0,88, essais anciens, certitude faible ; lentinane récent nul ; gui nul en double aveugle (HR 1,13), « positif » seulement sans aveugle | — | l'effet du gui dépend de l'aveugle |
| Sulforaphane (brocoli) | M7 | élimination de toxiques organiques +20 à 50 % ; rien sur le cadmium | PSA seulement | — | mesure solide, sans suite |
| Millepertuis | hors programme | abaisse l'exposition à des anticancéreux (−42 %, −30 %) | — | pharmacocinétique | interaction établie |
| Laetrile | aucun | — | nul, toxicité au cyanure | — | réfuté |

Aucune plante n'a les quatre maillons. Aucune étude ne mesure la lymphopénie, la réponse vaccinale, une
horloge épigénétique ou le cadmium sous l'une de ces plantes.

### 2.2 Régimes ([revue](litterature-alternatifs/regimes.md), environ 120 sources)

| Régime | Mécanisme visé | (b) mesure humaine | (c) cancer humain | (d) | Lecture |
|---|---|---|---|---|---|
| Réduction de l'alcool | M2, M1 | clones mutés plus nombreux dans l'œsophage des buveurs | dose-réponse, génétique (ALDH2), risque en baisse après réduction (HR 0,91–0,92) | partiel (acétaldéhyde) | chaîne la plus complète ; pas d'essai randomisé |
| Perte de poids importante, chirurgie bariatrique | M6 (insuline) | oui | cohortes : HR 0,67 (femmes 0,58 ; hommes 0,97) ; essai randomisé non significatif (0,84 ; 0,68–1,04) | partiel : l'insuline porte 19 % de l'effet du poids sur l'endomètre | limité à quelques cancers féminins |
| Restriction calorique (essai CALERIE) | M3, M4, M5 | **randomisé** : CRP environ −40 % ; lymphocytes et globules blancs **en baisse** ; thymus en hausse ; une horloge (DunedinPACE) ralentie, deux autres non ; IGF-1 inchangé | aucun chez l'humain | — | les marqueurs bougent, rien n'est su du cancer |
| Régime pauvre en graisses (WHI, 48 835 femmes) | M6 | poids | critères principaux nuls (sein HR 0,91 ; côlon 1,08) ; décès par cancer du sein à 19,6 ans HR 0,79 (0,64–0,97), critère secondaire | effet concentré chez les femmes avec syndrome métabolique | signal fragile |
| Méditerranéen | M3 | CRP | PREDIMED sein HR 0,32 sur 35 cas ; DIANA-5 nul (0,99) | — | trop peu de cas |
| Fibres, légumes et fruits | M3 | petit | essais nuls (WHEL 0,96 ; polypes RR 1,00) ; un complément de fibres défavorable (OR 1,67) | — | réfuté en essais |
| Jeûne, cétogène | M1 (IGF-1), M6 | IGF-1 en baisse sous régime mimant le jeûne seulement | pas de bénéfice de survie montré ; pas d'effet sur la toxicité de la chimiothérapie | — | sans preuve |
| Folates | M5 | modifient la méthylation | essais nuls à défavorables | — | (b) sans (c) : un contre-exemple utile |
| Gerson, Budwig, alcalin, macrobiotique | aucun | — | aucune preuve ; dénutrition signalée | — | sans preuve |
| Végétarien, végétalien | M1 (IGF-1) | oui | mixte ; plus de cancers colorectaux chez les végétaliens (HR 1,40) dans l'analyse groupée de 2026 | — | pas de sens net |

Aucun essai randomisé d'un régime ne mesure la croissance des clones. En observation, l'obésité va avec
des clones sanguins plus fréquents, et la croissance moyenne sous soins usuels est de 7 % par an, ce qui
rejoint notre mesure d'E22 (0,069).

### 2.3 Sophrologie et techniques voisines ([revue](litterature-alternatifs/sophrologie.md))

| Technique | (b) mesure humaine | (c) cancer humain | Lecture |
|---|---|---|---|
| **Sophrologie** | **rien** : aucune étude avec un biomarqueur | **rien** : aucune étude sur la récidive ou la survie | Le rapport de l'Inserm (décembre 2020) retient trois études, aucune en cancérologie, et conclut qu'on ne peut ni affirmer ni infirmer une efficacité |
| Relaxation, hypnose, pleine conscience, yoga, tai-chi | immunité : effets négligeables sur les numérations (0,10 à 0,15 écart-type, non significatifs) ; cortisol et inflammation : petits et hétérogènes ; télomérase : 4 essais, 190 personnes | aucun essai de survie ; relaxation avec imagerie : nul sur la réponse tumorale | Effets établis sur l'anxiété, la fatigue, la douleur (petits à modérés). C'est un autre sujet que le cancer lui-même |
| Thérapie de groupe | petits effets | Spiegel 1989 non reproduit dans trois essais (HR 1,06 ; 0,92) ; mélanome non reproduit | réfuté pour la survie en maladie métastatique |
| Gestion du stress (CBSM) | cortisol, signature inflammatoire | un essai positif (HR 0,21 ; 0,05–0,93), jamais répliqué | la chaîne la plus longue, sur un seul petit essai |
| Bêta-bloquants (comparateur médicamenteux de la voie du stress) | oui | nul après correction du biais de temps immortel (HR 1,00) | la voie du stress est solide chez la souris, pas montrée chez l'humain |

## 3. Croisement avec nos tests

| Idée | Ce que la littérature apporte | Ce que nos tests disent | Verdict du croisement |
|---|---|---|---|
| « Un traitement doux renforce l'immunité, donc protège du cancer » | Les techniques corps-esprit déplacent les numérations de 0,10 à 0,15 écart-type au plus ; la restriction calorique les **baisse** | E45 : même ordre de grandeur pour la détresse (0,015 à 0,107) ; E42 : seul le bas de la distribution compte ; E46 : plus de lymphocytes ne donne pas moins de cancers | **Ne tient pas.** L'effet est trop petit et n'agit pas là où l'immunité compte (la queue basse) |
| « Baisser l'inflammation protège du cancer » | Curcumine, ail, restriction calorique baissent la CRP ; la CRP génétique n'est pas liée au cancer colorectal | E27 : l'inflammation est partagée avec les autres décès ; E43 : CRP liée à la lymphopénie | **Non montré.** La CRP se comporte comme un marqueur, dans la littérature comme chez nous |
| « Les antioxydants freinent la promotion » | Essais randomisés : ils l'**accélèrent** chez les fumeurs, effet réversible ; vitamine C nulle sur g | E17 : la promotion (g) est le site d'action du tabac, et l'effet du tabac est aussi en partie réversible à l'arrêt (chiffres « × 2,05, puis 1,84 dix ans après l'arrêt » **non calculés** : absents de tout journal, à recalculer, voir program/TREATMENT-G-T1.md) | **Compatible avec notre modèle, dans le sens néfaste.** Lecture nôtre, non publiée : un agent qui agit sur g agit vite et s'efface à l'arrêt. Les tailles ne sont pas comparables telles quelles (RR 1,18 à 1,28 sur le poumon ; × 1,25 sur g donne × 2 sur le taux) |
| « Changer l'épigénétique change le cancer » | Folates : méthylation modifiée, cancer inchangé ou pire ; restriction calorique : une horloge sur trois | E11, E18 : aucun apport des mesures épigénétiques au décès par cancer | **Concordant, négatif** |
| « Le métabolisme (sucre, insuline) nourrit le cancer » | Voie de l'insuline étayée pour quelques cancers féminins ; régimes sans sucre, cétogène, jeûne : sans preuve sur la survie | E14, E19, E35, E23 : rien de retenu sur le décès par cancer tous types | **Tension apparente**, voir section 4 |
| « L'alcool » | chaîne la plus complète de la revue des régimes | E20 : non retenu (3,76 pour une barre de 3,84) sur le décès par cancer tous types | **Pas contradictoire** : l'effet publié porte sur quelques sites ; notre test mélange tous les cancers et frôle la barre |
| « Le bio, moins de toxiques » | cohortes contradictoires | E36 : l'excès des acheteurs ne s'inverse pas ; cadmium dans le modèle | **Non montré** ; aucun traitement ne baisse le cadmium |
| « La sophrologie » | aucune donnée | aucune variable dans nos données | **Indécidable** : ni preuve, ni réfutation, et rien à tester |

Ce qui ressort : **aucun des traitements examinés n'a la chaîne complète pour un mécanisme que nos tests
ont retenu.** Les deux chaînes les plus longues vont dans le sens d'un risque (antioxydants à forte dose,
alcool). Le maillon (d) manque presque partout. Le seul exemple chiffré de médiation est comportemental :
l'excès de décès des utilisateurs de médecines complémentaires (HR 2,08) s'explique par le refus de
traitements (HR 1,39 ; 0,83–2,33 après ajustement).

## 4. Une tension à garder

La littérature soutient une voie métabolique (insuline) pour quelques cancers féminins liés à l'obésité.
Nos tests n'ont retenu aucune promotion métabolique. Les deux sont compatibles si l'effet est limité à peu
de sites : notre issue est le décès par cancer **tous types**, dominé par le poumon. Ce n'est pas montré.
Un test par site demanderait des cancers par organe, que NHANES ne donne que déclarés par la personne et en petit nombre (E24, sur ces données, s'est arrêté sur un témoin).

## 5. Ce que nos données permettent, et ce qu'elles ne permettent pas

Effectifs d'exposition comptés dans les fichiers du disque (tous âges, avant toute sélection ; **aucune
issue lue**) :
les types de régime sont lus d'après l'ordre des colonnes du fichier ; leurs libellés restent à vérifier dans
le dictionnaire du CDC.

| Variable | Fichier | Effectif |
|---|---|---|
| Suit un régime particulier | rappel alimentaire 2003–2014 | 5 553 personnes, dont perte de poids 2 916, pauvre en graisses 813, pauvre en sel 602, pour le diabète 850 |
| Perte de poids voulue / non voulue (sur un an) | historique de poids 2001–2014 | 4 792 / 3 220 |
| A essayé de perdre du poids | historique de poids 1999–2014 | 14 567 |
| Fibres, alcool, lycopène d'un jour | rappel alimentaire | environ 8 400 à 9 600 par vague (lycopène à partir de 2003) |
| Compléments à base de plantes | — | **fichier absent du disque** (il existe au CDC) |
| Relaxation, méditation, sophrologie | — | **aucune variable dans NHANES** ; yoga : 240 pratiquants en 1999–2006, fichier absent du disque |

Tests possibles, classés. Chacun passerait par la procédure habituelle : étude de puissance (règle P0),
pré-enregistrement seul, script audité, un seul lancement.

| Rang | Test | Mécanisme | Ce qu'il dirait | Principal défaut |
|---|---|---|---|---|
| 1 | Perte de poids voulue contre non voulue → score d'inflammation, lymphocytes, RDW ; puis décès par cancer | M3, M4, M6 | Si la perte voulue va avec de meilleurs marqueurs mais pas moins de décès, la chaîne s'arrête à (b), comme dans CALERIE | la perte non voulue signale une maladie : à lire comme témoin, pas comme comparaison |
| 2 | Compléments antioxydants × tabac (cotinine) → décès par cancer, dans le modèle des cellules, placés sur g | M1 | Test direct de la lecture « antioxydants = promotion » ; réponse connue (ATBC, CARET) | fichier des compléments à télécharger ; utilisateurs très différents des autres ; puissance à établir |
| 3 | Alcool actuel, ancien, jamais → décès par cancers liés à l'alcool | M2 | Reprend E20 avec une issue ciblée | peu de décès par site ; anciens buveurs malades |
| 4 | Fibres et lycopène → score d'inflammation, lymphocytes | M3, M4 | Maillon (b) seulement | un rappel d'un jour est bruité ; essais randomisés déjà nuls sur le cancer |
| 5 | Pratiques corps-esprit (relaxation, imagerie guidée, méditation, yoga) → décès par cancer, enquête NHIS 2002–2012 | comportements | Avec un témoin négatif (décès par accident) pour mesurer la sélection | autre base, à télécharger ; aucune prise de sang ; quelques dizaines de décès par cancer chez les pratiquants |
| — | Sophrologie ; gui, PSK, curcumine ; Gerson, Budwig, alcalin, cétose ; croissance des clones sous régime | — | **non testable** dans des données publiques connues de nous | pas de variable |

Hors NHANES, une piste signalée par la revue : les données génomiques de l'essai CALERIE seraient
publiques. Ce serait le seul test **randomisé** de M3, M4 et M5 à notre portée. Non vérifié.

## 6. Limites

- Revues ouvertes, non systématiques, faites par des modèles de langage en une session. Les chiffres
  viennent des résumés. Chaque revue liste ses points non vérifiés ; une personne qualifiée doit les
  relire avant tout usage.
- « Aucun maillon retrouvé » veut dire « non retrouvé dans cette recherche », pas « inexistant ». C'est
  vrai surtout pour la sophrologie hors PubMed et pour la littérature en espagnol.
- Nos tests portent sur le décès par cancer tous types dans une enquête américaine. Ils disent peu sur un
  site précis, sur la récidive, ou sur les personnes déjà malades.
- Les effets établis des techniques corps-esprit sur l'anxiété, la fatigue ou la douleur ne sont pas
  discutés ici. Ils ne sont ni confirmés ni contredits par ce document.
- La lecture « antioxydants et promotion » de la section 3 est une interprétation de notre part.
