# Un modèle dual : un modèle statistique « par le haut » à côté du modèle cellulaire « par le bas », et l'auto-ajustement

*Note rédigée par un modèle de langage le 22 novembre 2026. Non relue
par un humain. Littérature [L] ; nos calculs [C]. **Aucune affirmation
clinique : rien ici n'est validé pour un patient, et la mort par cancer
toutes localisations confondues n'est pas une cible de dépistage.***

## 1. Pourquoi deux modèles

Le modèle cellulaire (M) explique : chaque nombre a un sens
biologique, on peut y placer une exposition, une période, un organe.
Mais il ne sait que ce qu'on lui a écrit. Un modèle statistique (S)
fait l'inverse : il ne suppose presque rien, apprend la forme du
risque dans les données, se recale facilement — et n'explique rien.

Les mettre ensemble donne trois choses :

1. **un contrôle croisé** — deux constructions indépendantes, mêmes
   informations : si elles classent les personnes pareil, aucune des
   deux ne doit son résultat à sa forme ;
2. **un diagnostic du modèle biologique** — le modèle dual (D) prend
   l'attendu de M comme point de départ et n'apprend que l'écart :
   chaque coefficient non nul de D désigne ce que la biologie écrite
   ne contient pas encore ;
3. **un auto-ajustement** — le niveau des prédictions est recalé au
   fil du temps sur les décès déjà connus, sans toucher à la biologie.

## 2. Revue : les familles de modèles « par le haut »

| Famille | Ce qu'elle apporte | Limite | Source lue | Retenue ? |
|---|---|---|---|---|
| Modèle de Cox | effets relatifs sans hypothèse sur le risque de base | pas de risque absolu sans estimer la base à part ; se recale mal | référence classique (non relue) | non, comme moteur |
| **Survie paramétrique flexible** (splines sur le risque ; équivalent à une régression de Poisson par intervalles de suivi) | **risques absolus**, forme libre avec l'âge, extrapolation linéaire au-delà des nœuds, facile à recaler et à écrire sans logiciel spécial | choix des nœuds | Crowther et coll. 2014 [2] | **oui : c'est S** |
| Survie paramétrique bayésienne | incertitude ; **mise à jour par la règle de Bayes équivalente à un réapprentissage complet** | lois simples (exponentielle, Weibull) | Paolucci et coll. 2023 [3] | principe retenu pour l'auto-ajustement (recalage rétréci) |
| Algorithmes de médecine générale (régression logistique multinomiale, 15 cancers, symptômes ; version avec numération sanguine et bilan hépatique) | **probabilité d'un cancer présent non encore diagnostiqué** ; 7,46 millions d'adultes, validation externe sur 5,4 millions | demande dossiers de soins et symptômes | Hippisley-Cox et coll. 2025 | modèle à suivre pour le « diagnostic à temps » ; données hors de portée |
| Arbres renforcés, réseaux de neurones, forêts de survie | interactions sans les écrire | chez nous, ne font pas mieux qu'une formule (E10-b, E11) ; peu transparents | nos tests ; Nicolò et coll. 2020 [5] (performances semblables à Cox) | non |
| Modèles conjoints, « landmarking » (prédiction dynamique à partir de mesures répétées) | le risque est recalculé à chaque nouvelle mesure | **il faut des mesures répétées** ; nous avons un examen par personne | recherche du jour (aucun article retenu) | plus tard, avec d'autres données |
| Modèles hybrides mécanistes + apprentissage | la contrainte biologique guide l'apprentissage ; « jumeau numérique » | surtout des promesses à ce stade | Eriksson et coll. 2026 [6] ; Nicolò et coll. 2020 [5] | **oui dans sa forme la plus simple : D = M en décalage + couche de Poisson** |

Deux résultats de cette revue comptent pour nous. Nicolò et coll.
trouvent qu'un modèle mécaniste de la rechute métastatique prédit
aussi bien qu'un modèle de Cox ou qu'une forêt aléatoire (indice de
concordance 0,65 contre 0,62 à 0,69) [5] : le mécaniste n'a pas à
être moins bon, et il donne en plus des grandeurs invisibles. Et la
revue d'Eriksson et coll. présente l'hybride comme la voie vers des
modèles personnels « adaptatifs et interprétables » [6] — c'est une
revue d'opinion, pas une preuve.

## 3. Revue : comment un modèle se met à jour

La revue systématique de Binuya et coll. (70 articles de méthode,
2000–2022) distingue trois gestes, du plus léger au plus lourd :
**recalage** (le niveau, ou le risque de base, et la pente),
**révision** (ré-estimer l'effet de chaque variable), **extension**
(ajouter un marqueur). Elle recommande de juger un modèle par la
discrimination (statistique C), la calibration (« en grand » et
pente) et, pour l'usage, par le bénéfice net plutôt que par des
mesures de classement ; et note que les mises à jour continues
(« dynamiques ») manquent encore de règles.

Notre choix, du plus prudent au plus ambitieux :

| Geste | Chez nous | Quand |
|---|---|---|
| Recalage du niveau, **rétréci** : facteur = exp(ln(O/E) × O/(O + 50)) | `dual.shrunk_factor` ; testé (E26, V4) | à chaque nouvelle vague de données |
| Révision | le modèle dual D : ses coefficients sont les révisions demandées par les données | quand D bat M hors échantillon |
| Extension | la boucle d'E25 (un terme de plus, gardé s'il passe et se réplique) | quand un couplage « par le bas » est confirmé |

Le rétrécissement fait qu'avec peu de décès connus le modèle ne bouge
presque pas (8 décès : 14 % de la correction) et qu'avec beaucoup il
se recale presque entièrement (200 décès : 80 %).

## 4. Revue : prédire en avant et dépister à temps

- **« À risque égal, prise en charge égale ».** Deux études de cohorte
  fixent l'âge de début du dépistage par personne : on calcule le
  risque cumulé à dix ans par âge, et chaque profil commence à l'âge
  où il atteint le risque de la population de référence à l'âge de
  début habituel. Estomac : début à 46, 50 ou 58 ans selon le niveau
  de risque (He et coll. 2024) [8]. Poumon : seuil de 1,37 % à dix
  ans ; début un an plus tôt à quatorze ans plus tard selon le profil
  (Wang et coll. 2024) [9].
- **Dépistage selon le risque absolu à cinq ans** (sein), évalué par
  deux modèles d'histoire naturelle du réseau CISNET : autant ou plus
  de décès évités que le dépistage par âge, avec 8 à 23 % de faux
  positifs en moins (Alagoz et coll. 2026) [7]. C'est exactement un
  usage « dual » : un score statistique choisit qui dépister, un
  modèle mécaniste de la maladie évalue ce que cela change.
- **Moment d'un examen de surveillance** fixé par la valeur de
  l'information attendue (cadre PRAISE, Bansal et coll. 2022) :
  plus tard, avec des mesures répétées.
- **Qualité d'une étude de prédiction** : grille PROBAST (Wolff et
  coll. 2019) — participants, prédicteurs, critère, analyse.

Ce que nous avons construit : `dual.age_at_threshold` (l'âge où un
profil atteint un risque de référence) et, dans le test E26, le risque
à dix ans par âge sous M et sous S pour quatre profils **inventés**.
C'est la mécanique, sur un critère (mort par cancer, tous organes) qui
n'est pas une cible de dépistage. Elle prendra son sens organe par
organe (E24), sur l'incidence et non sur les décès.

## 5. Ce qu'il faudrait pour entrer « la connaissance d'un patient »

| Entrée | Dans M (par le bas) | Dans S et D (par le haut) | État |
|---|---|---|---|
| Âge, sexe | horloge du modèle ; r | spline de l'âge ; coefficient | fait |
| Tabac : début, arrêt, dose | période sur g ; dose sur r | statut, années, dose | fait |
| Inflammation, numération | composite sur r ; E25 | coefficient | fait / E25 |
| Hérédité | r (prostate, E20) | coefficient | par organe |
| Organe | r, g par organe (E24) | un modèle par organe | en cours |
| Mesures répétées (biologie, clones) | `clones.py` : taille du clone | modèle conjoint | pas de données |
| Symptômes, dossier de soins | — | modèle de type Hippisley-Cox | pas de données, et cadre réglementaire requis |

**Ce qui manque avant tout usage réel** : des données d'incidence par
organe avec dates ; une validation externe ; une évaluation du
bénéfice net ; un médecin responsable, un comité d'éthique, la CNIL et
un hébergement de données de santé pour toute donnée de patients ; et
une relecture humaine, que ce programme n'a pas encore eue.

## 6. Le test E26

Pré-enregistrement : `protocol/PREREG-E26-dual-model.md`. Trois
modèles avec les mêmes informations, ajustés sur les personnes
examinées en 1999–2004, lus sur celles de 2005–2014 ; auto-ajustement
vague par vague avec ce qui était connaissable au début de la vague.
Les résultats sont en section 7.

## 7. Résultats d'E26 (exécution unique, 22 novembre 2026)

31 275 adultes ; ajustement sur 11 490 examinés en 1999–2004 (569
décès) ; lecture sur 19 785 examinés en 2005–2014 (466 décès).

| Modèle | Observé/attendu | Vraisemblance (log) | Concordance |
|---|---|---|---|
| M, cellulaire figé | 0,937 [0,852 ; 1,022] | −3281,95 | 0,7935 |
| S, statistique | 0,929 [0,845 ; 1,013] | −3275,85 | 0,7956 |
| D, dual | 0,940 [0,854 ; 1,025] | −3283,29 | 0,7900 |

- **V1** (D bat M et S de plus de 2) : RÉFUTÉ, comme prédit.
- **V2** (M et S s'accordent, écart de concordance 0,0021) : CONFIRMÉ.
- **V3** (la couche statistique voit un manque : 0,82 pour une barre
  de 19,68) : RÉFUTÉ, contre ma prédiction. Test peu puissant : M a
  été ajusté sur ces mêmes personnes (explication après coup, déclarée).
- **V4** (l'auto-ajustement rapproche de 1 pour les trois) : RÉFUTÉ,
  contre ma prédiction : M 0,980 → 1,027 ; S 0,971 → 1,023 ; D 0,983 →
  1,023. Il n'y avait pas de dérive à corriger.
- **V5** (tous entre 0,90 et 1,10 après ajustement) : CONFIRMÉ.

Regard en avant, profils **inventés**, risque à dix ans de mort par
cancer (M / S) : femme n'ayant jamais fumé à 60 ans 1,93 % / 2,11 % ;
homme n'ayant jamais fumé 3,22 % / 3,55 % ; homme fumant depuis 18 ans
9,18 % / 9,09 % ; homme ayant fumé de 18 à 40 ans 4,70 % / 4,56 %.
Âge où le profil atteint le risque de la femme de référence à 60 ans :
54 ans (M et S) ; 44 et 45 ans ; 49 et 51 ans. Ce ne sont pas des âges
de dépistage.

**Lecture.** Le modèle statistique confirme le modèle biologique
plutôt qu'il ne l'améliore. Le dual sert de contrôle : le jour où un
couplage « par le bas » ou un nouvel organe laissera un écart, c'est
lui qui le montrera. L'auto-ajustement est prêt, mais il n'a pas été
mis à l'épreuve par une vraie dérive.

## Sources

Articles obtenus par PubMed :

- Binuya et coll. 2022, BMC Med Res Methodol — [10.1186/s12874-022-01801-8](https://doi.org/10.1186/s12874-022-01801-8)
- Hippisley-Cox et coll. 2025, Nat Commun — [10.1038/s41467-025-57990-5](https://doi.org/10.1038/s41467-025-57990-5)
- Bansal et coll. 2022, Med Decis Making — [10.1177/0272989X211049213](https://doi.org/10.1177/0272989X211049213)
- Wolff et coll. 2019, Ann Intern Med (PROBAST) — [10.7326/M18-1376](https://doi.org/10.7326/M18-1376)

Articles obtenus par Consensus :

- [2] [A general framework for parametric survival analysis](https://consensus.app/papers/details/w:3cea7d82-1c1c-4360-90fa-e1220cae5e2d/?utm_source=claude_code) (Michael J. Crowther et al., 2014, Statistics in Medicine)
- [3] [Bayesian parametric models for survival prediction in medical applications](https://consensus.app/papers/details/w:5383d261-bda7-405b-8589-db9b98c05426/?utm_source=claude_code) (Iwan Paolucci et al., 2023, BMC Medical Research Methodology)
- [5] [Machine Learning and Mechanistic Modeling for Prediction of Metastatic Relapse in Early-Stage Breast Cancer](https://consensus.app/papers/details/w:7ee851ba-9088-4bbe-bf45-556328352dad/?utm_source=claude_code) (Chiara Nicolò et al., 2020, JCO Clinical Cancer Informatics)
- [6] [Bridging mechanism and data: Hybrid modeling approaches for cancer and aging research](https://consensus.app/papers/details/w:27a09e43-c792-4bdf-95cb-b9fa39061df6/?utm_source=claude_code) (Lotta Eriksson et al., 2026, Current Opinion in Systems Biology)
- [7] [Five-Year Absolute Risk–Based and Age-Based Breast Cancer Screening in the US](https://consensus.app/papers/details/w:c48356fb-c17c-40ef-b8e6-f7fc0470df08/?utm_source=claude_code) (O Alagoz et al., 2026, JAMA Network Open)
- [8] [Personalized starting age of gastric cancer screening based on individuals' risk profiles](https://consensus.app/papers/details/w:99561df3-e823-445c-88ee-93e9399498c6/?utm_source=claude_code) (Siyi He et al., 2024, JNCI)
- [9] [Risk-Adapted Starting Age of Personalized Lung Cancer Screening](https://consensus.app/papers/details/w:9a3e4091-0010-4704-8a82-f546a313ccc6/?utm_source=claude_code) (Chenran Wang et al., 2024, CHEST)

Toutes ces sources sont citées d'après leur résumé, non d'après le
texte complet. Les modèles de risque classiques (Gail, PLCOm2012,
Tyrer–Cuzick) ne sont pas décrits ici : ils n'ont pas été relus
aujourd'hui.
