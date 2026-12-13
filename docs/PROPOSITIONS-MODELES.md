# Propositions : améliorer les quatre modèles et réutiliser les anciens tests

*23 novembre 2026. Propositions, pas des résultats : rien ici n'a été lancé. Rédigé par un modèle
de langage (Claude) à la demande de Xavier Callens ; non relu par une personne. Aucune affirmation
clinique ou thérapeutique.*

Seuls des **effectifs** ont été comptés pour estimer la puissance : personnes avec peu de
lymphocytes dans NHANES, taille des bras dans I-SPY2. **Aucun décès, aucune réponse ni aucune
survie n'a été lu.** Chaque proposition retenue passera par la procédure habituelle :
pré-enregistrement poussé seul, script avec `--selftest`, audit indépendant, amendement avant le
lancement, une seule exécution.

## 1. D'où l'on part

| Modèle | Ce qui est gardé | Ce qui manque |
|---|---|---|
| M (cellules, `kal`) | trois nombres pour la mort par cancer ; tabac sur la croissance du clone ; croissance par organe (E24-b) | g est **ajusté** (0,088 par an), alors qu'E22 l'a **mesuré** sur des clones du sang (4 à 7 % par an) ; l'effet d'entrée et la fragilité d'E15 ne sont pas dans le moteur |
| R (réseau, `res`) | marge immunitaire Γ venue des greffés ; ordre de réponse à l'immunothérapie ; lien « en queue » des lymphocytes (survit) | E n'est jamais mesuré ; la topologie n'a pas été testée sur la survie ; l'immunothérapie n'a été vue que dans un essai sans groupe témoin |
| S et D (`xav`) | S et M s'accordent hors échantillon (E26) ; D ne réclame rien | D n'a jamais été lancé avec R dans la chaîne sur des données réelles |
| Niveau (`lia`) | va dans le bon sens, ne dépasse jamais | testé seulement sur une dérive simulée |

**Leçon des derniers tests.** Depuis E24, six tests se sont arrêtés en tout ou en partie sur une porte de
puissance ou un témoin : E24, E28, E29, E33, E34, et la topologie d'E39. L'amélioration de
procédure la plus utile est donc la première de la liste ci-dessous.

## 2. Amélioration de la procédure

**P0. Une étude de puissance avant d'écrire le pré-enregistrement.** On simule le plan sur les
effectifs réels (les variables d'exposition seulement, jamais l'issue). On n'enregistre le test
que si la puissance atteint 0,80 pour une taille d'effet tirée d'une source extérieure. Sinon, on
change de plan ou de données *avant* d'enregistrer. E39 l'a fait en partie (son aperçu annonçait
l'échec) ; il faut le rendre systématique et l'écrire dans `protocol/`.

## 3. Anciens tests à réutiliser, classés

| Rang | Test proposé | Modèles | Anciens tests réutilisés | Données déjà sur le disque | Ce que diraient les verdicts |
|---|---|---|---|---|---|
| 1 | **E41. Immunothérapie dans un essai randomisé.** Les tumeurs riches en lymphocytes T gagnent-elles plus au pembrolizumab que les autres ? | R (étage thérapie), S | E40 (même signature T-effecteur, même ordre), E32 (même essai, même chaîne de lecture) | I-SPY2 : 69 patientes pembrolizumab et 179 témoins paclitaxel, toutes HER2− ; expression des gènes avant traitement | Une interaction confirmée sépare enfin « marqueur de réponse au traitement » et « marqueur de pronostic », ce qu'E40 ne pouvait pas faire. Réfutée, l'étage thérapie de R perd son seul appui. |
| 2 | **E42. La queue basse des lymphocytes.** La lymphopénie va-t-elle avec plus de décès par cancer (réponse connue : Warny 2020), et seulement par cancer ? | R (étage population), S | E37 (même numération), E27 (méthode « propre au cancer ou partagé »), E38 (lien en queue) | NHANES : 67 102 numérations, dont 853 sous 1,0 × 10⁹/L (enfants compris : moins chez les adultes) | Teste directement le seul lien de R qui survit, avec une prédiction chiffrée. **Risque :** peu de décès dans la queue, la porte de puissance peut échouer ; P0 le dira d'abord. Le seuil exact de Warny reste à vérifier dans l'article. |
| 3 | **E43. M avec la croissance mesurée.** Si l'on fixe g à la valeur mesurée sur les clones du sang (E22) au lieu de l'ajuster, M reste-t-il calibré sur 2005–2014 ? | M, D | E17 et E21 (rétro-test), E22 (g mesuré) | tout est déjà là | Un pont entre biologie mesurée et modèle. Si M tient, un paramètre libre devient une mesure. S'il ne tient pas, D dira ce qui compense (r ou ρ). |
| 4 | **E44. E mesuré par la méthylation.** La part de lymphocytes T CD8 estimée par la méthylation, prise comme E, se comporte-t-elle comme R le prédit (effet petit, borné par Γ) ? | R, D | E5 et E11 (mêmes biomarqueurs ; E11 n'a vu aucun apport de l'ensemble), E38 (Γ) | NHANES 1999–2002 : estimations CD8TPP, CD4TPP, NK et B dans le fichier de méthylation | R prédit un effet petit : le test peut surtout le **réfuter** (effet trop grand) ou rester compatible. C'est un test faible, à n'écrire que si P0 montre qu'il peut réfuter. |
| 5 | **E45. La chaîne entière M → R → D sur données réelles.** On reprend E26, avec R dans le décalage et E venu d'E42 ou d'E44. D réclame-t-il encore quelque chose ? | M, R, D, lia | E26 (même découpage, mêmes vagues) | tout est déjà là | Utile seulement si E42 ou E44 garde un E mesuré ; sinon R vaut 1 partout et rien ne change. |
| 6 | **E46. La topologie avec un plan assez puissant.** Même question qu'E39, nouveau plan choisi par P0 : toutes les images d'une patiente regroupées, d'autres types de cellules, ou une autre statistique de β₁. | R (étage tissu) | E39 (outil, témoins, données METABRIC et Bâle), D2 (spécificité de H₁) | METABRIC et Bâle | Seule voie pour savoir si les nombres de Betti disent quelque chose de la survie. Ce n'est pas une retouche d'E39 : nouveau plan, nouveau pré-enregistrement. |

Écartés pour l'instant :
- **Sensibilité immunitaire par organe contre croissance par organe** (E24-b × E38) : sept organes
  seulement, aucune puissance.
- **VIH ou hépatites dans NHANES** comme déficit immunitaire : trop peu de décès par cancer
  chez les personnes concernées.

## 4. Améliorations sans nouvelles données

1. **Lean : vérifier l'arithmétique des verdicts d'E33 à E40.** On étend
   `program/VERDICTS.psv` et on régénère `lean/VerdictArithmetic.lean`. Coût faible, et les
   verdicts récents gagnent le même niveau de contrôle que les anciens.
2. **Paquet, M :** ajouter l'effet d'entrée et la fragilité d'E15 au moteur, pour que
   `kal.reference()` reproduise l'ajustement publié. Il existe une réponse connue à retrouver : le
   journal d'E21.
3. **Paquet, R :**
   - propager l'intervalle de Γ jusqu'aux prédictions ;
   - inscrire au registre les sensibilités s_k organe par organe (tableaux des greffés), avec le
     statut « non testé » ;
   - montrer dans la démonstration ce que change l'hypothèse E_d = 0 contre E_d = 0,5.
4. **Paquet, S :** donner à S le terme de R comme décalage fixe. S et D partiraient alors de la
   même information immunitaire, et la comparaison d'E26 resterait équitable.
5. **Registre :** relier chaque entrée d'`immunity.json` à sa ligne de `VERDICTS.psv`, pour que
   Lean vérifie aussi les nombres du registre de R.

## 5. Ordre recommandé

1. Faire P0 et l'amélioration 1 (Lean), qui ne demandent aucune donnée nouvelle.
2. Lancer **E41 (I-SPY2)** et **E42 (lymphopénie)**. Ce sont les deux seuls tests où R fait une
   prédiction qui peut échouer de façon visible, avec des données déjà sur le disque.
3. Lancer **E43** si l'on veut renforcer M plutôt que R.
4. Garder E44, E45 et E46 pour plus tard, quand un E mesuré ou un meilleur plan existera.

## 6. Suite donnée (23 novembre 2026)

- **P0** est adoptée (`protocol/POWER-PREFLIGHT.md`). La vérification Lean des verdicts couvre
  maintenant E33 à E40 (51 comparaisons, affirmation A-009).
- **E41 (I-SPY2) n'est pas enregistré, sur décision du propriétaire.** L'étude de puissance P0 donne
  0,495 pour l'interaction bras × signature T-effecteur (69 patientes sous pembrolizumab, 179
  témoins, rapport des rapports de cotes de 2,0 par écart-type), et les huit lignes secondaires sont
  aussi sous 0,80. Un lancement n'aurait vérifié que les réponses connues, et il aurait lu une fois
  pour toutes la réponse contre la signature dans ces données. La pré-inscription et le script
  restent prêts, hors du dépôt. Une cohorte randomisée plus grande rendrait la question testable
  (puissance 0,80 vers un rapport de 3,0).
- **E42 (lymphopénie)** passe P0 (P1 0,91 ; P2 0,86 ; P3 0,59, sous sa porte) et suit la procédure.

## 7. Suite donnée (24 novembre 2026)

Un workflow à quatre pistes a préparé deux tests et deux améliorations du paquet (rien n'a été lancé sur
des résultats réels). Bilan :

- **E47, M avec la croissance mesurée : non enregistré, mais à titre provisoire.** Le préparateur n'a
  **pas terminé** l'étude de puissance P0 : sa recommandation de ne pas enregistrer vient d'un
  raisonnement, pas d'une simulation. Raisons avancées : la croissance mesurée sur les clones du sang
  (0,069 et 0,040 par an dans E22) est une pente de ln(VAF) et non la croissance nette de M ; les autres
  paramètres de M peuvent absorber un changement de g ; avec 466 décès sur la période de contrôle, un
  écart de 2 à 3 % de observé/attendu ne se verrait pas. À refaire proprement avant de conclure.
- **E48, la chaîne M → R → D sur données réelles : non enregistré, puissance insuffisante (P0).**
  L'avantage de R sur M en vraisemblance, sur la période de contrôle, a une puissance de 0,33 à 0,40
  (0,44 à 0,57 en regroupant toutes les vagues) : environ 26 décès de lymphopéniques attendus. Deux
  limites de plus, vues sur des mondes simulés : D n'a pas de covariable lymphocytaire, donc R dans le
  décalage ne change rien pour D ; R tel que défini augmente de 2 à 4 % le total attendu alors que le
  niveau de M est déjà ajusté sur un échantillon qui inclut ces personnes, ce qui fausserait la lecture
  de « calibration ». Une lecture sans verdict (observé/attendu des lymphopéniques sous M et sous M × R)
  reste possible.
- **Paquet 1.3.0, deux patchs appliqués après revue indépendante :**
  - **moteur de M** (38 fautes plantées, 38 détectées) : effet d'entrée et fragilité d'E15 ; ne change
    aucun résultat existant bit pour bit quand ils sont éteints. Le journal d'E21 est retrouvé, mais ses
    sept nombres imprimés ne tiennent ensemble que pour g entre 0,0883 et 0,0884 (arrondi) ; la
    re-exécution complète sur NHANES n'a pas été refaite par le relecteur, qui s'appuie sur la
    sortie du préparateur ;
  - **S avec le terme de R en décalage fixe** (20 fautes plantées, 20 détectées) : fonction
    `xav.exposure` et argument optionnel `r_factor` ; avec E = 1 partout, résultats identiques.
    Fragilité signalée : la tolérance d'un test de récupération est d'environ 1,5 erreur standard.
    Vigilance de langage : certains textes disent encore « sans mécanisme » pour S.


## 8. Suite donnée (24 novembre 2026, deuxième workflow)

Numérotation réelle des tests (celle des tableaux ci-dessus est ancienne et entre en collision avec E43 à E46).

- **E50, la topologie avec un plan assez puissant : enregistré, lancé une fois, RÉFUTÉ** (C-067). Plan : cellules T,
  deux cohortes dans un seul modèle de Cox stratifié (234 décès). Rapport de risques par écart-type du score en anneau,
  au-delà des densités : 0,987 [0,870 ; 1,119] ; rapport de vraisemblance 0,04 (seuil 3,84) ; mêmes signes dans les deux
  cohortes ; toutes les sauvegardes passées. Limites : puissance 0,87 à 0,89 pour 1,25 par écart-type, 0,66 à 0,70 pour
  des effets plus petits (1,19 à 1,21), et seulement pour un effet sur le score observé ; l'anneau planté de contrôle est
  plus grand que celui d'E39 (48 cellules au lieu de 36), donc la sauvegarde était plus facile à passer. L'étage « tissu » de R
  n'a plus de composante non testée : la seule est réfutée.
- **E49, E mesuré par la méthylation : non enregistré.** Puissance de la ligne qui réfuterait R : 0,21 à un effet de −0,10 par
  écart-type (environ 204 décès par cancer dans l'échantillon) ; la variante « toutes causes » a 0,50 mais teste le
  mauvais critère pour R.
- **E51, ajustement du niveau sur données réelles : non enregistré.** Avec 466 décès de contrôle, même un ajustement qui
  connaîtrait le vrai niveau n'aurait que 0,20 de puissance pour un écart de 6 %. Impossible avec ces données.
- **E47, M avec la croissance mesurée : enregistrable de justesse, non enregistré.** Plan regroupé 1999-2014 (1 035 décès) :
  puissance 14 mondes sur 14 (0,87 par approximation normale), mais l'erreur de type I à g = 0,069 n'est pas établie (2 mondes
  sur 11, rapport de vraisemblance moyen 1,9 au lieu de 1,0) et, avec un seuil relevé, la puissance tomberait vers 0,71.
  Un monde simulé prend 15 à 37 minutes. À décider par le propriétaire ; sinon, étudier d'abord le seuil par amorçage.

## 9. Suite donnée (25 novembre 2026) : seuil d'E47 par amorçage

Décision du propriétaire : étudier le seuil avant d'enregistrer E47. Étude P0, issues simulées seulement
(`sim/e47_threshold_preflight.py`, journal `results/e47_threshold_preflight_log.txt`). Le script de la première étude
a été perdu avec sa session ; celui-ci est une reconstruction.

- **Mondes nuls (g vrai = 0,069) :** rapport de vraisemblance moyen 0,77 ; 1 monde sur 40 au-dessus de 3,84. Le
  rapport gonflé de la première étude (1,9 ; 2 mondes sur 11) n'est pas retrouvé une fois les ajustements relancés
  l'un depuis l'optimum de l'autre.
- **Mondes alternatifs (g vrai = 0,088) :** 20 sur 20 au-dessus du seuil (intervalle 0,84 à 1,00) ; plus petit rapport 5,85.
- **Conclusion : E47 est enregistrable** sur le plan regroupé 1999-2014. Seuil par la règle : 2,97 ; seuil conseillé
  pour l'enregistrement : 3,84 (lecture défavorable, même puissance).
- **Non fait :** E47 n'est pas enregistré. Son pré-enregistrement devra fixer le seuil, les réglages de l'optimiseur
  et la règle de relance. Leçons : `LL.md`.

## 10. Suite donnée (27 novembre 2026) : piste traitements et préflight « logage »

- **Piste traitements (G-T1 à G-T7)** : l'action sur la seule croissance des clones ne reproduit ni la décroissance du risque après l'arrêt du tabac ni l'effet de l'aspirine sur la mortalité (C-069, C-070). Dix extensions testées, aucune ne
  passe la règle (C-071, C-072). Synthèse : `docs/GT7-SYNTHESIS.md`.
- **Préflight logage (règle P0)** : 100 mondes nuls et 100 mondes « logage » simulés sur le plan NHANES regroupé, résultat jamais lu. Erreur de type I 0,03 ; **puissance 0,70, sous la barre de 0,80** (C-073).
- **Décision par la règle fixée avant le calcul : pas d'enregistrement sur cet échantillon.** Aucun fichier de pré-enregistrement n'est écrit.
- **Suite possible** : voir `docs/AMELIORATIONS-VUE-GLOBALE.md` (lecture des textes complets, données par site, module de survie, échantillon neuf). Aucune affirmation clinique.

## 11. Suite donnée (27 novembre 2026) : aspirine colorectale, préflight S3c

- Le propriétaire a choisi le modèle colorectal de l'aspirine. Entrées externes : incidence colorectale SEER 2013-2017 par âge ; liste de sources établie sur le design seul.
- Seul le Physicians' Health Study est indépendant des sources déjà vues et a une phase post-essai. **Préflight P0 : 74 à 171 cas attendus dans le groupe témoin sur 12 ans, 355 nécessaires pour voir un HR de 0,80 ; puissance au plus 0,49. Non enregistrable** (C-083).
- Écart déclaré : script et règle écrits et lancés dans la même étape, sans lecture de résultat.
- **Décision du propriétaire à prendre :** (a) source groupée ou grande cohorte (NHS, CPS-II) avec lecture de cohérence seulement ; (b) arrêter ici la piste aspirine ; (c) modèle colorectal sans test tenu à l'écart, calibré sur les chiffres vus et déclaré comme tel.
- **S3c, modèle colorectal dédié (27 novembre 2026)** : moteur à deux étapes refit sur le côlon-rectum SEER (auto-tests réussis). **L'ajustement de base échoue sa tolérance** (0,25 et 0,31 au tour 1, saut du dépistage à 50-54 ans ; tour 2 sans ce groupe : hommes 0,136 accepté, femmes 0,195 refusé) : calibration aspirine non lancée (C-084). Options : tour 3 limité aux 55 ans et plus, taux d'initiation dépendant de l'âge, ou arrêt.
- **S3c tour 3, variantes a et b en parallèle (27 novembre 2026)** : les deux ajustements de base sont acceptés (âges 55+ : 0,04-0,05 ; initiation dépendant de l'âge : 0,05-0,07). L'aspirine sur la croissance des clones passe les deux lectures de cohérence dans les deux formes (WHS après 10 ans 0,77-0,79 contre 0,58 [0,42-0,80] ; ASPREE-XT 0,88-0,89), **fragile** (hors intervalle si l'on calibre sur 0,67 ou 0,97) et **non séparé** d'un effet constant de 0,80. L'initiation n'atteint pas 0,80 ; la conversion échoue. Pas d'effet tardif seul (effet précoce 0,81-0,84). Chiffres déjà vus : lecture de cohérence (C-085).
- **S3c, décompte d'événements (28 novembre 2026)** : pour la forme promotion, un test d'une période de 5 ans contre l'absence d'effet demande 192 à 704 cas témoins (5 ans d'aspirine) ou 233 à 2185 (10 ans) ; la conversion demande peu mais a échoué aux lectures. Deux formes ne se séparent pas à taille réaliste (C-086). **Décision du propriétaire :** P0 sur NHS ou CPS-II seulement après lecture des textes complets (exposition auto-déclarée, pas de fenêtre), ou arrêt de la piste aspirine.
- **Piste aspirine, principe de l'effet (28 novembre 2026)** : lecture de revue (résumés seulement, X-009) : le blocage de la PGE2 agit sur la croissance nette des clones déjà initiés, avec un délai, conditionnel à l'état du tissu (15-PGDH, PIK3CA) et limité par l'âge (ASPREE). Ce qui se transfère : un multiplicateur conditionnel sur g, pas un multiplicateur libre ; les liens observationnels de la metformine, des statines et des bêta-bloquants sont à décoter (biais de temps immortel). NHS : 219 cas chez les non-utilisatrices sur 412 064 personnes-années (X-008, non vérifié) ; CPS-II : texte payant, non lu. P0 de cohorte non lancé.
- **Autres médicaments et aspirine hors cancer (28 novembre 2026)** : prochain candidat pour le modèle : célécoxib/AINS (même créneau), puis sirolimus ; metformine, statines, bêta-bloquants et SGLT2/GLP-1 à ne pas modéliser (biais de temps immortel, incidence plate dans les essais, pas d'essai d'incidence) (X-010). Aspirine hors cancer : bénéfice net en prévention secondaire ; en prévention primaire petit gain vasculaire contre plus de saignements ; chez les 70 ans et plus en bonne santé (ASPREE), pas de gain de survie sans handicap ni sur la démence, plus de saignements ; les personnes très âgées en bonne santé qui en prennent sont un signal faible (biais de survie) (X-011). Résumés seulement ; aucune recommandation clinique. Résultats aspirine précédents conservés.
- **S3d, AINS et célécoxib, tri de sources (28 novembre 2026)** : six essais, tous sur adénomes ou récidive, environ 3 ans de traitement, aucun suivi après essai, aucun n'approche 100 cancers invasifs côté témoin (X-012). **Pas de P0 : non enregistrable sur ces sources.** Il faudrait d'abord un compartiment adénome dans le modèle. Décision du propriétaire : (a) ajouter ce compartiment, (b) arrêter la ligne AINS, (c) passer au sirolimus ou à la vitamine D. Aucune affirmation clinique.
- **S3d, compartiment adénome (28 novembre 2026)** : défini comme un clone initié établi (un paramètre q par sexe, base non réajustée). La prévalence des adénomes par âge est reproduite par la variante a (erreur log 0,05 hommes, 0,11 femmes) ; la variante b échoue chez les femmes (0,43). **La règle 3 échoue dans les deux variantes** : le modèle prédit 1 à 5 % de nouveaux clones en 3 ans contre 49 à 61 % de récidive dans les bras placebo des essais d'adénomes. **Par la règle figée, la lecture tenue à l'écart de l'aspirine sur les essais d'adénomes n'est pas lancée** (C-087). Lecture : la prévalence est reproduite, pas l'apparition de nouvelles lésions (lésions manquées ou persistantes, sous-groupe à risque élevé). Décision du propriétaire : (a) ajouter un risque propre au sujet et une probabilité de détection, règles figées d'abord ; (b) arrêter la ligne adénome ; (c) sirolimus ou vitamine D. Aucune affirmation clinique.
- **S3g et S3f (28 novembre 2026)** : le modèle de mélange répondeurs / non-répondeurs ne rapproche pas le rapport tardif de 0,58 (0,77 à 0,79) et reste non séparé d'un effet constant (C-088). Vitamine D : seuls VITAL et D-Health atteignent plausiblement le seuil d'événements, tous deux sur des personnes surtout non carencées ; revue équilibrée dans `results/s3f_vitamin_d_screen.md` (X-014, résumés seulement). Aucune affirmation clinique.

## 12. Préflight croissance dépendante de l'âge (30 novembre 2026)

- 100 mondes nuls et 60 mondes alternatifs (kappa 2,03 avant 50 ans) sur le plan NHANES regroupé, résultat jamais lu. Seuil T 4,19 ; erreur de type I 0,050 ; **puissance 0,983** ; aucun rapport négatif.
- **Décision par la règle fixée avant le calcul : enregistrable** (journal `results/agegrowth_preflight_log.txt`). Le test n'est pas encore enregistré : pré-enregistrement, script avec auto-test de fautes plantées (lacunes relevées par l'audit B3), audit indépendant, puis une seule exécution.
- Rappel : l'effet n'a pas été reproduit sur la seconde cohorte tenue à l'écart (C-098) ; ce préflight dit seulement que NHANES peut le détecter. Aucune affirmation clinique.

## 13. Préflight OrgaGemma contre une source indépendante de sites de métastases (6 décembre 2026)

- Script `sim/orgagemma_indep_preflight.py` (auto-test 8/8), journaux `results/orgagemma_indep_preflight*_20261206_log.txt`. Aucune donnée de la source indépendante lue ; mondes simulés à partir des profils MSK-MET déjà dans le dépôt.
- Règle simulée (forme du seuil fixé par le propriétaire pour CellGemma, appliquée ici par lecture du rédacteur) : par cancer primaire, Spearman(ligne du modèle, source) moins Spearman(moyenne des autres primaires de la source, source) ; réussite si l'intervalle à 95 % de la moyenne sur les 5 primaires est au-dessus de 0.
- **OrgaGemma v1 (D27) : non enregistrable.** Même quand la source égale exactement MSK-MET, la règle ne passe pas : sur le foie (péritoine omis) et l'œsophage (ordre fixé à la main, sans source citée), la ligne v1 fait moins bien que la moyenne sans modèle (0,82 contre 1,00 ; 0,33 contre 0,89). Puissance au plus 0,10.
- **Candidat v2 (ligne MSK-MET complète à 6 sites, aucun poids inventé) : enregistrable.** Faux succès au plus 0,019 ; puissance 0,92 à c = 100, 0,99 à c = 300 (c ≈ patients par primaire dans la source).
- Limite : un succès de v2 montrerait que la spécificité par primaire de MSK-MET se retrouve ailleurs ; il ne teste pas le score d'« échappement » d'OrgaGemma, qui ne changeait déjà rien au classement (audit du 4 décembre).
- Complément, même jour, avant tout téléchargement : dans la configuration réelle de la source choisie (sans ganglions, site propre de l'organe retiré), le Spearman sur 4-5 sites devient trop grossier (puissance v2 0,34 à 0,79 avec 10 primaires). Avec la distance de variation totale : v2 faux succès au plus 0,005, puissance au moins 0,93 dès c = 30 ; v1 puissance ~0. **Le test est enregistré avec la variation totale** (`protocol/ORGAGEMMA-INDEPENDENT-SITES-PREREG.md`).
- **Mise à jour 7 décembre 2026 (gain du mélange mesuré, CPU de la VM T4, GPU inutilisé)** : sur les 40 knockdowns de la banque de confirmation (≥ 3 décodages sur la cellule 0), r moyen de la moyenne observée hors-un 0,2115 ; mélange w = 0,1 : gain +0,0073 (écart-type 0,0155, 68 % positifs) ; w = 0,2 : +0,0103 (0,0265) ; w = 0,3 : +0,0110 (0,0344) ; w = 1 : +0,0039 (0,0579). Ces knockdowns étaient probablement dans l'entraînement et w est lu sur les données : gain optimiste. Avec la moitié du gain, 80 % de puissance demande environ 142 knockdowns frais à w = 0,1 (13 h de GPU, 3 décodages à 113 s), 208 à w = 0,2. **Enregistrable à w = 0,1 ou 0,2 fixé d'avance, sur des knockdowns frais (hors les 394 déjà utilisés)**, sous réserve d'un préflight refait avec ces écarts-types et de l'accord du propriétaire sur le seuil. Script `sim/cellgemma_blend_gain.py`, résultat `results/cellgemma_blend_gain_20261207.json`.

## 14. Proposition : signatures et tissus assortis, avec une boucle d'améliorations (7 décembre 2026)

Rédigé par un modèle de langage (Claude), non vérifié par un humain. Recherche seulement. Demande du propriétaire : « Fais les 3 : des données spatiales de sang et de moelle osseuse, proches de K562, et des signatures CellGemma recalculées pour des cellules du foie […] commence par CPU. Fais une proposition et une boucle d'améliorations. »

**Point de départ.** Les boucles 1 et 2 du pont OrgaCell × CellGemma ont projeté des signatures de K562 (leucémie) sur des coupes de métastase du foie : aucun transfert, ni pour les signatures prédites par CellGemma, ni pour les signatures mesurées. Le tissu ne correspondait pas à la lignée.

**Défaut trouvé dans le témoin « au hasard » des boucles 1 et 2.** Chaque signature y était mélangée séparément. Les 180 signatures réelles se ressemblent beaucoup entre elles ; mélangées une à une, elles deviennent presque indépendantes, donc plus riches comme simples variables. Le témoin était ainsi avantagé. Nouveau témoin : on échange les noms des gènes **une seule fois par ensemble**, ce qui garde les ressemblances entre signatures et n'enlève que l'identité des gènes. Les lectures des boucles 1 et 2 (« pas de preuve de transfert ») ne sont pas renversées, mais elles reposaient sur un témoin trop sévère.

**Les trois pistes, avec les données retenues.**

| piste | données | taille utile | lignée assortie |
|---|---|---|---|
| moelle osseuse | GEO GSE269875, 3 coupes saines (hHBM1 à 3), Visium FFPE | 1 157, 759 et 805 points (au moins 100 molécules) ; coupes pauvres | K562 |
| tissu sanguin | GEO GSE332563, rate : 2 myélofibroses (MPN1, MPN2, sang fabriqué dans la rate) et 2 témoins | 4 500 à 5 000 points par coupe | K562 (MPN), Jurkat (témoins) |
| foie | métastase du foie déjà sur disque (Zenodo 18306028, 2 coupes) | 1 182 et 1 814 points | HepG2 |

Il n'existe pas de données spatiales de sang liquide ni de greffe de K562 ; la rate et la moelle sont les tissus les plus proches. 7 285 des 7 631 gènes des signatures sont présents dans toutes les coupes.

**Signatures, une seule formule pour trois lignées** (`sim/perturb_signatures.py`) : K562 (Replogle 2022), HepG2 et Jurkat (Nadig 2025, copies scPerturb). 152 gènes éteints communs (au moins 25 cellules dans chaque lignée) sur 6 449 gènes communs. Pour un même gène éteint, les signatures de deux lignées ne se ressemblent que peu (corrélation moyenne 0,16 à 0,22) : il y a donc de la place pour un effet propre à la lignée. Les signatures K562 prédites par CellGemma ressemblent à peine plus aux mesures K562 (0,21) qu'aux mesures HepG2 (0,19).

**Questions, dans l'ordre.**
1. Le vrai ensemble de signatures aide-t-il plus que ses 199 copies aux gènes ré-étiquetés ? (une valeur p exacte par couple source × tissu)
2. La lignée assortie au tissu aide-t-elle plus que les lignées non assorties ? Sans cela, un succès à la question 1 peut venir de modules de gènes communs à tous les tissus.
3. Les signatures prédites par CellGemma font-elles aussi bien que les signatures mesurées ?

**Tests principaux (3), seuil 0,05 / 3 :** K562 mesuré dans la moelle ; K562 mesuré dans la rate MPN ; HepG2 mesuré dans le foie. Cibles choisies par règle : les 10 gènes les plus variables de la coupe source, dans les deux sens (6 sens pour la moelle).

**Boucle d'améliorations.**
- **Boucle 3 (processeur).** Préflight de puissance sur mondes simulés, pré-enregistrement, puis une exécution : 4 sources × 4 tissus (`sim/orgacell_tissue_match_run.py`).
- **Boucle 4 (GPU).** CellGemma avec le décodeur `hepg2`, 152 gènes × 3 tirages, environ 14 heures (`protocol/HEPG2-T4-CELLGEMMA-SIGNATURES.md`). Verdict par le seuil du propriétaire contre les mesures HepG2, puis la source « HepG2 prédit » est ajoutée au test sur le foie.
- **Boucle 5, selon les résultats, règle écrite avant :**
  - si une lignée assortie passe et bat les non assorties : refaire sur des coupes neuves (moelle GSE271150, foie fœtal CELLxGENE) ;
  - si tous les vrais ensembles passent sans différence entre lignées : comparer à des ensembles de gènes connus (modules), car l'information ne vient pas de la lignée ;
  - si rien ne passe, même pour les signatures mesurées : arrêter cette forme de pont. Deux échecs de suite sur tissu assorti ferment la piste.

**État au 7 décembre 2026, 19 h 15 UTC.**
- Données téléchargées, empreintes sha256 notées (GEO n'en fournit pas) ; tailles lues ; aucun ajustement sur coupe réelle.
- Cellule témoin HepG2 reconstruite depuis les comptes bruts (`sim/hepg2_controls.py`) : somme de 3 cellules non modifiées, 6 100 gènes détectés (témoins K562 fournis avec le modèle : 5 900).
- Contrôle préalable du calcul GPU, sans sortie du modèle : décalage moyen r = 0,330 ; moyenne mesurée des autres gènes r = 0,345 (écart +0,0147 [+0,0105 ; +0,0187]). Calcul prêt, essai à blanc réussi ; il attend le « oui marge » du propriétaire.
- Préflight du test sur tissu : premier lancement arrêté par le garde-mémoire, aucun monde terminé. Cause : 200 copies complètes des signatures par coupe, environ 5 Go par monde. Corrigé (indices au lieu de copies, 0,95 Go par monde, mêmes nombres à l'auto-test). La relance attend le mot du propriétaire.

**Licences et limites.** GEO n'affiche pas de licence explicite pour GSE269875 et GSE332563 (usage local, rien n'est redistribué). scPerturb et Zenodo : CC BY 4.0. HGNC : CC0. Les prédictions de CellGemma portent sur des données très probablement vues à l'entraînement. Les coupes de moelle sont pauvres (environ 420 à 790 gènes par point). Aucune affirmation clinique.

**Suite, 7 décembre 2026, 21 h UTC.** Le propriétaire a répondu « fait les 2 ».
- Préflight du test sur tissu relancé et terminé (20 mondes simulés) : aucun faux succès sur 5 mondes sans effet ; 5 détections sur 5 quand un programme explique 10 % de la variance d'un gène cible ; 3 sur 5 à 3 % ; 0 sur 5 à 1 %. **Décision par la règle fixée avant : enregistrable. Plus petit effet détectable : environ 10 %.** Journal `results/orgacell_tissue_match_preflight_20261207_log.txt`.
- Calcul GPU foie lancé à 19 h 54 UTC (`cellgemma_runs/hepg2_0617e66`), 456 lignes.

**Résultat de la boucle 3, 7 décembre 2026, 22 h 06 UTC** (`results/orgacell_tissue_match_20261207_facts.md`, règles `protocol/ORGACELL-TISSUE-MATCH-PREREG.md`, une seule exécution).
- Tests principaux : **1 sur 3 passe.** K562 mesuré dans la moelle : p = 0,83. K562 mesuré dans la rate MPN : p = 0,020 (échec de peu, seuil 0,0167). HepG2 mesuré dans le foie : p = 0,015 (succès de peu).
- Lecture fixée avant : **« générique », pas « propre au tissu ».** Dans le foie, K562 mesuré fait mieux (p = 0,005) que HepG2. Dans les deux rates, HepG2 passe aussi (0,010 et 0,020). La lignée assortie n'est jamais devant.
- Signatures mesurées : 7 couples source × tissu sur 12 à p ≤ 0,05 (le hasard en donnerait environ 0,6). Signatures K562 prédites par CellGemma : aucun signal (p = 0,93 ; 0,63 ; 0,95 ; 0,11).
- Tailles : dans le foie, les vraies signatures ajoutent 0,011 à 0,028 de R² de plus que leurs copies ; dans la rate, environ 0,002, négligeable en pratique ; dans la moelle, la tâche elle-même ne marche presque pas (coupes pauvres).
- Suite par la règle écrite avant : comparer à des modules de gènes connus (boucle 5), et ajouter les signatures HepG2 prédites par CellGemma quand le calcul GPU sera fini (boucle 4).

**Boucle 5, préparation, 7 décembre 2026, 23 h 55 UTC.** Branche de la règle écrite avant : « comparer à des modules de gènes connus ».
- Deux questions, dans l'ordre, sur trois coupes de rate (myélofibrose) jamais lues, MPN3, MPN5 et MPN6 :
  1. le petit signal de la boucle 3 se retrouve-t-il (les trois signatures mesurées, seuil 0,05 / 3) ?
  2. seulement pour une source qui passe : reste-t-il quand les 50 modules Hallmark (MSigDB 2023.2, CC BY 4.0) sont déjà donnés au modèle ?
- Règle de choix des coupes, fixée sur les tailles seules : les trois premières coupes neuves avec au moins 1 000 gènes par point. MPN4 est trop pauvre (636). MPN7 et CTRL3 restent en réserve, non lues.
- Préflight (20 mondes simulés, `results/orgacell_modules_preflight_20261207_log.txt`) : aucun faux succès sur 5 mondes sans effet ; aucun sur 5 mondes où l'effet suit un module déjà donné au modèle ; 5 détections sur 5 quand l'effet suit une signature. **Décision par la règle fixée avant : enregistrable.**
- En plus, à titre de description : les modules Hallmark eux-mêmes comme source (repère), les signatures K562 prédites par CellGemma, et la question des modules sur les deux coupes de foie déjà utilisées.

**Résultat de la boucle 5, 8 décembre 2026, 3 h 17 UTC** (`results/orgacell_modules_20261208_facts.md`, règles `protocol/ORGACELL-MODULES-PREREG.md`, une seule exécution).
- **Question 1, confirmation sur trois coupes de rate jamais lues : oui, 3 sources sur 3.** K562 p = 0,005 ; HepG2 p = 0,005 ; Jurkat p = 0,010 (seuil 0,0167). L'avance sur les copies a la même taille qu'à la boucle 3 (0,002 à 0,003 de R²).
- **Question 2, une fois les 50 modules Hallmark donnés au modèle : 1 source sur 3, lecture « mixte ».** K562 p = 0,12 et HepG2 p = 0,065 : les trois quarts de leur avance disparaissent. Jurkat p = 0,010 : garde 81 % de son avance, de peu.
- Tailles : très petites. Sans les modules, aucune signature mesurée n'améliore la prévision (gain légèrement négatif) ; elle abîme seulement moins que ses copies.
- Repère : les 50 modules Hallmark seuls font mieux (z = 12, avance double, gain positif).
- Description, sans valeur de test : signatures K562 prédites par CellGemma dans la rate neuve p = 0,035 (un seul test, non corrigé : un indice). Dans le foie (coupes déjà utilisées), environ la moitié de l'avance reste avec les modules, et K562 mesuré reste au plancher du test (p = 0,005).
- Suite : pour K562 et HepG2 dans la rate, les modules connus suffisent. Pour Jurkat, un dernier regard sur la coupe de réserve MPN7 avant de conclure. Le foie est le seul tissu où l'avance compte ; il faut des coupes de foie neuves. Les signatures HepG2 prédites par CellGemma (boucle 4) passeront les deux mêmes questions à la fin du calcul GPU.

**Boucles 6 et 7, préparation, 8 décembre 2026, 4 h 35 UTC.**
- **Boucle 6, dernier regard sur la rate** (proposition du rédacteur ; la règle de la boucle 5 ne prévoyait pas de suite pour une lecture « mixte »). Coupe de réserve MPN7, jamais lue, avec les trois coupes de la boucle 5 ; seuls les couples qui contiennent MPN7 (60 cellules). Deux lignes principales, seuil 0,05 / 2 : les signatures K562 prédites par CellGemma (indice p = 0,035 à la boucle 5) ; les signatures Jurkat mesurées avec les modules Hallmark déjà donnés (p = 0,010 à la boucle 5). Préflight (`results/orgacell_reserve_preflight_20261208_log.txt`) : les deux lignes sont enregistrables (0 faux succès sur 5, 5 détections sur 5). Après cette boucle, plus de nouveau regard sur la rate.
- **Boucle 7, signatures HepG2 sur du foie sain jamais utilisé** (GEO GSE240429, un donneur, coupes C73 A1, B1, C1 ; D1 en réserve ; environ 2 300 points par coupe). Partie A, tout de suite : les trois signatures mesurées, les deux questions de la boucle 5. Partie B, à la fin du calcul GPU : les signatures HepG2 prédites par CellGemma, mêmes deux questions, à côté des signatures HepG2 mesurées sur les mêmes gènes éteints.

**Résultat de la boucle 6, 8 décembre 2026, 5 h 12 UTC** (`results/orgacell_reserve_20261208_facts.md`, règles `protocol/ORGACELL-RESERVE-PREREG.md`, une seule exécution, coupe de réserve MPN7).
- **Signatures K562 prédites par CellGemma : confirmé de peu**, p = 0,020 pour un seuil de 0,025. C'est le premier résultat positif de CellGemma sur un tissu. Il est très petit (avance de 0,0009 de R²) et inégal : il vient des cellules où le modèle est ajusté sur la coupe neuve, pas de celles où la coupe neuve est prédite.
- **Jurkat au-delà des modules : non confirmé**, p = 0,225. La question 2 de la boucle 5 se lit donc « pas de preuve au-delà des modules Hallmark » pour les trois lignées.
- Jurkat mesuré, sans les modules : p = 0,005 ; l'avance des signatures mesurées a été vue trois fois dans la rate, toujours de 0,002 à 0,003 de R².
- **Bilan pour la rate :** un petit signal réel et répété, sans utilité pratique, que les modules connus donnent déjà ; la lignée assortie (K562) n'a jamais été devant. Plus de nouveau regard sur la rate. Suite : le foie sain neuf (boucle 7).

## 15. Proposition : OrgaGemma v3 et v4, cinq hypothèses pour le pont, trois ponts spécialisés (8 décembre 2026)

Écrit par un modèle de langage (Claude), non vérifié par un humain. Recherche seulement. Demande du propriétaire, 8 décembre 2026 : améliorer OrgaGemma après l'échec de peu de la v2, prévoir des boucles v3 et v4 avec un but réaliste même modeste ; garder le pont CellGemma → tissu même si le signal est faible aujourd'hui, parce que CellGemma va s'améliorer ; cinq hypothèses testées « en mode autoresearch » ; trois ponts spécialisés.

### 15.1 Idée directrice : régler l'instrument sur le mesuré, puis lire le modèle
- Un pont utile est un instrument qui **voit** l'information quand elle existe. On le règle donc sur les signatures **mesurées** (ce qu'un CellGemma parfait donnerait : le plafond).
- CellGemma est ensuite lu avec ce même instrument, en **part du plafond** : avance des signatures prédites divisée par l'avance des signatures mesurées de la même lignée.
- Aujourd'hui, dans la rate (boucles 5 et 6) : avance de 0,0009 de R² pour CellGemma contre 0,002 à 0,003 pour le mesuré, soit environ un tiers du plafond. Quand une nouvelle version de CellGemma sortira, on refait la même lecture et on voit si la part monte.
- On ne règle jamais l'instrument sur les sorties de CellGemma : sinon on fabriquerait le résultat.

### 15.2 Cinq hypothèses pour le pont, testées en mode autoresearch
Mode autoresearch (d'après la boucle « autoresearch » de Karpathy) : une seule mesure, un budget fixe par essai, un changement à la fois, on garde ou on jette selon une règle écrite avant, et tous les essais sont notés, gardés ou non. Règle : `protocol/AMENDMENTS.md`, 8 décembre 2026, « autoresearch round 1 ». Code : `sim/orgacell_autoresearch.py` (auto-test 12/12).

| | hypothèse, en mots simples | changement testé |
|---|---|---|
| H1 | 152 scores, c'est trop : l'information tient dans quelques axes | garder les 10 premiers axes des signatures (puis 30) |
| H2 | un point de tissu seul est bruité : ses voisins aident | ajouter les scores lissés sur les voisins (opérateur d'OrgaCell) |
| H3 | l'effet commun à tous les knockdowns cache la part propre à chacun | retirer la signature moyenne |
| H4 | les knockdowns faibles ajoutent du bruit | garder les 30 knockdowns les plus forts (puis 60) |
| H5 | une lignée parle de son propre type de cellule | ne garder que la moitié des points les plus riches en cellules assorties (puis le tiers) |

- Mesure : z moyen des trois jeux mesurés sur deux tissus déjà lus (moelle saine, métastase du foie), 99 copies aux gènes réétiquetés, mêmes graines à chaque essai.
- On garde un changement s'il fait monter cette mesure d'au moins 1,0 sans faire baisser le gain réel de plus de 0,0005 de R².
- **C'est de l'exploration.** Régler sur deux tissus peut suivre leur bruit. Le réglage gardé n'est pas un résultat : il gagne **un** test enregistré sur des coupes jamais lues, à côté du moteur inchangé.
- Non lus ici : la rate (fermée par la boucle 6) et le foie sain de la boucle 7.

### 15.3 Trois ponts spécialisés

| pont | lignée | tissu | cellules assorties (MSigDB C8) | signatures CellGemma |
|---|---|---|---|---|
| foie | HepG2 | foie : métastase (déjà lu), foie sain (boucle 7), cancer du foie (GSE238264, à venir) | hépatocytes | run GPU en cours |
| sang | K562 | moelle osseuse (la rate est fermée) | érythroblastes | prêtes (152 knockdowns) |
| lymphocyte T | Jurkat | ganglion ou amygdale (données à trouver, au moins deux coupes) | lymphocytes T | à calculer : un run GPU d'environ 14 h |

- Chaque pont rend trois nombres : le plafond (jeu mesuré de sa lignée), la part du plafond atteinte par CellGemma, et l'écart entre sa lignée et les deux autres (le pont est-il vraiment spécialisé ?).
- Jusqu'ici la lignée assortie n'a jamais été devant les autres. H5 est le test direct de la spécialisation : si elle ne passe pas, les trois ponts restent trois réglages du même pont générique, et on le dit.

### 15.4 OrgaGemma v3 : compter la même chose que la source
Rappel : la v2 a manqué de 0,008 (gain +0,112, intervalle de −0,008 à +0,231, 4 primaires sur 5 ; l'œsophage perd, parce que la ligne MSK-MET mélange œsophage et estomac). Deux paquets exploratoires d'une autre session (D183, D184, non enregistrés ici, non vérifiés) donnent des pistes : dans MSK-MET, compter les sites **des biopsies** ou les sites **des patients** donne des lignes très différentes (écart moyen 0,32 ; l'os est sous-compté par les biopsies) ; les sous-types fins ne font pas mieux que les grands types sur deux cohortes de biopsies (p = 0,22).

| | changement, fixé avant de voir la source | pourquoi |
|---|---|---|
| 1 | lignes comptées **par patient** (colonnes « métastase à tel site » de MSK-MET) au lieu des sites de biopsie | un registre ou une série d'autopsies compte des patients |
| 2 | œsophage sans l'estomac, foie sans les voies biliaires, quand la source les sépare | c'est la seule perte de la v2 |
| 3 | les 10 primaires de la v2 dans le test, pas 5 | intervalle plus étroit |

- **But modeste de la v3 :** sur une source neuve, être plus proche que le profil sans modèle, intervalle à 95 % au-dessus de 0. Même règle que pour la v2. But secondaire, rapporté : faire mieux que la v2 sur la même source.
- **Boucle v3 :** choisir la source neuve (recherche en cours, sans lire aucune fréquence) → préflight simulé (faux succès au plus 0,05, puissance au moins 0,80) → règles écrites avant téléchargement → un seul test → fiche de faits. En cas d'échec, pas de retouche sur cette source.

### 15.5 OrgaGemma v4 : un cran plus fin, par patient
- Une seule information de plus que le cancer primaire : un gène moteur (piste du paquet D184 : +0,03 d'AUROC, exploratoire) ou le sous-type.
- **But modeste de la v4 :** prédire « ce patient aura-t-il une métastase à tel site » un peu mieux que le primaire seul : +0,01 d'AUROC en moyenne sur les sites, intervalle au-dessus de 0, sur des patients jamais utilisés.
- **Boucle v4 :** seulement si la v3 réussit. Il faut une cohorte neuve avec les sites par patient ; MSK-CHORD a déjà été lue par D184 et ne peut servir que pour explorer.
- Plus tard seulement : un terme venant de CellGemma dans une ligne d'OrgaGemma, quand un pont aura montré un gain réel positif.

### 15.6 Ordre
1. Boucle 7 partie A (foie sain, en cours), puis autoresearch tour 1 (lancement automatique après).
2. Fin du run GPU HepG2 → analyse unique → boucle 7 partie B → pont foie complet.
3. Pont spécialisé = réglage gardé + compartiment ; un test enregistré sur coupes neuves.
4. OrgaGemma v3 : source neuve, préflight, enregistrement, test.
5. Pont lymphocyte T : données de ganglion, et run GPU Jurkat si le propriétaire donne la marge mémoire.

**Résultat de la boucle 7, partie A, 8 décembre 2026, 6 h 15 UTC** (`results/orgacell_liver_a_20261208_facts.md`, règles `protocol/ORGACELL-LIVER-PREREG.md`, une seule exécution, trois coupes neuves de foie sain d'un même donneur).
- **Question A1 : 3 sur 3.** Les trois jeux mesurés passent (p = 0,005 chacun, z de 11 à 12). Le gain réel est positif cette fois : environ 0,004 de R² ; l'avance sur les copies (0,012) est quatre à six fois celle de la rate.
- **Question A2 : 3 sur 3.** Ils passent encore avec les modules Hallmark dans la base (76 à 88 % de l'avance gardée) : « information au-delà des modules ». Dans la rate, c'était « pas de preuve au-delà ».
- **Pas de spécificité de tissu.** HepG2 n'est pas devant K562 ni Jurkat (écarts +0,0005 et +0,0014, intervalles autour de 0) : lecture « générique ».
- **CellGemma (ligne secondaire, non corrigée) :** les signatures K562 prédites passent aussi (p = 0,005, z = +7,4) et atteignent 56 % de l'avance du jeu K562 mesuré. Dans la rate, c'était environ un tiers.
- **Limite principale : un seul donneur.** Suite fixée avant : la coupe de réserve et des coupes d'autres patients, enregistrées avant tout regard.

**Résultat d'OrgaGemma v3, 8 décembre 2026, 6 h 17 UTC** (`results/orgagemma_v3_sites_20261208_facts.md`, règles `protocol/ORGAGEMMA-V3-SITES-PREREG.md`, préflight « enregistrable », une seule exécution, lecteur écrit à l'aveugle et juste du premier coup).
- **ÉCHEC.** Contre le registre japonais d'autopsies (Hara 2025, 16 primaires, 5 sites) : gain +0,003, intervalle de −0,034 à +0,040, 9 primaires sur 16. La v3 n'est pas plus proche de la source qu'un profil sans modèle.
- **La v3 est quand même bien meilleure que la v2** sur cette source : +0,12 (intervalle au-dessus de 0). La v2 y fait nettement moins bien que « sans modèle » (−0,118, 8 primaires sur 9 perdent). Rapporté, pas un seuil.
- **Lecture, après coup :** une source a ses propres niveaux par site. À l'autopsie on trouve bien plus de poumon et moins de cerveau et d'os que dans un suivi clinique. Le profil sans modèle, tiré de la source, connaît ces niveaux ; le modèle ne peut pas.
- **Suite fixée avant :** pas de retouche de la v3 sur cette source ; la v4 ne s'ouvre pas.

**Exploration après l'échec, 8 décembre 2026, 6 h 20 UTC** (`sim/orgagemma_v3_calibrated.py`, ce qui serait conclu écrit avant ; deux sources déjà utilisées ; **pas un test**).
- Idée : le modèle n'apporte que ce qui est propre à un primaire ; le niveau de chaque site est appris sur les autres primaires de la source, comme le profil sans modèle.
- Registre japonais : gain +0,058, intervalle de +0,015 à +0,096, 13 primaires sur 16 (sans étalonnage : +0,003). Facteurs appris : poumon × 1,5 ; foie × 1,2 ; os × 0,8 ; péritoine × 0,8 ; cerveau × 0,4.
- Registre suédois (celui de la v2), 12 primaires : la v3 sans étalonnage donne +0,175 (intervalle de +0,114 à +0,242, 11 sur 12) ; avec étalonnage +0,182 (12 sur 12). La v2 y avait +0,112 sur 5 primaires.
- **Boucle suivante proposée, « v3.1 » :** la v3 plus cet étalonnage, **un** test enregistré sur une troisième source jamais lue (candidat : le registre américain SEER, sites au diagnostic, quatre articles en accès libre). But modeste, inchangé : faire mieux que le profil sans modèle, intervalle au-dessus de 0. La v4 reste fermée jusqu'à un succès enregistré.

**Résultat d'OrgaGemma v3.1, 8 décembre 2026, 6 h 54 UTC** (`results/orgagemma_v31_seer_20261208_facts.md`, règles `protocol/ORGAGEMMA-V31-SEER-PREREG.md`, préflight « enregistrable » : faux positifs au plus 3,8 %, puissance 91 %, une seule exécution, lecteur écrit à l'aveugle et juste du premier coup).
- **RÉUSSI.** Contre le registre américain SEER (Hudock 2023, 13 primaires, 4 sites au diagnostic : foie, poumon, os, cerveau) : gain +0,147, intervalle de +0,105 à +0,198, 13 primaires sur 13. Deuxième condition (contre le même étalonnage sans information propre au primaire) : +0,144, intervalle de +0,096 à +0,200, 13 sur 13.
- C'est le **premier test enregistré réussi** de la couche « sites de métastase » d'OrgaGemma.
- **Dit honnêtement :** sur cette source, les lignes v3 seules font aussi bien (+0,157, rapporté, pas un seuil). L'étalonnage n'ajoute rien ici (−0,010, intervalle de −0,028 à +0,007). Il n'a servi que sur le registre d'autopsies, et c'était une exploration. Le test montre donc que les lignes v3 portent une information propre au primaire retrouvée dans un registre de population ; il ne montre pas que l'étalonnage est utile.
- **Limites :** SEER et MSK-MET sont tous deux américains et cliniques ; quatre sites, au diagnostic seulement ; rien n'est testé pour les ganglions, le péritoine ou les métastases tardives.
- **Suite fixée avant :** la v3.1 devient la couche de sites d'OrgaGemma, avec sa limite dite à chaque fois. La v2 et la v3 seule restent marquées « échec ». **La boucle v4 s'ouvre** : une information de plus par patient (un gène ou le sous-type), but modeste +0,01 d'AUROC par rapport à « primaire seul », sur des patients jamais utilisés, enregistré avant tout regard.

**Boucle v4, 8 décembre 2026, 7 h 02 à 7 h 26 UTC** (`results/orgagemma_v4_subtype_20261208_facts.md`, règles `protocol/ORGAGEMMA-V4-SUBTYPE-PREREG.md`).
- **L'information de plus par patient : le sous-type tumoral** (41 couples primaire-sous-type ; 13 primaires sur 18 en ont au moins deux). Patients : 15 330, dont 4 675 mis de côté avant tout regard et jamais utilisés pour l'ajustement.
- **Premier préflight : non enregistrable.** Avec tous les primaires mélangés, un effet de sous-type raisonnable ne déplace l'AUROC que de +0,004 ; le but « +0,01 » écrit plus tôt est hors d'atteinte par construction. Ce but n'a pas été changé ; il est resté affiché.
- **Seconde forme, la seule autre étudiée : enregistrable.** On compte les paires de patients d'un même primaire, là où « le primaire seul » vaut exactement 0,5.
- **Test enregistré : RÉUSSI.** Gain +0,042 d'AUROC à l'intérieur d'un primaire, intervalle de +0,035 à +0,049 (but +0,01). Par site : foie 0,563 ; cerveau 0,561 ; poumon 0,559 ; os 0,528 ; ganglions 0,527 ; péritoine 0,513.
- **L'ancien but n'est pas atteint :** tous primaires mélangés, +0,0088 (intervalle de +0,0067 à +0,0110). L'AUROC passe d'environ 0,756 à 0,765 : le primaire fait l'essentiel du travail, le sous-type est un petit raffinement.
- **Exemples appris, cohérents avec la clinique :** pancréas neuroendocrine, foie 0,96 contre 0,80 ; sein lobulaire, péritoine 0,32 contre 0,15 ; léiomyosarcome utérin, poumon 0,73 contre 0,43 ; poumon à petites cellules, foie 0,48 contre 0,31.
- **Limites :** un seul centre, validation interne ; ce n'est pas une découverte (l'article d'origine décrit déjà ces différences), c'est une mesure de taille sur des patients mis de côté.
- **Suite fixée avant :** les lignes v4 sont ajoutées (`results/orgagemma_v4_subtype_rows.psv`) avec l'étiquette « validé sur des patients mis de côté du même centre ; pas testé sur une autre source ». Boucle suivante : ces lignes contre une source neuve qui enregistre l'histologie.

**Pont, tour des cinq hypothèses, 8 décembre 2026, 6 h 15 à 7 h 20 UTC** (`results/orgacell_autoresearch1_20261208_facts.md` ; exploration, pas un test).
- Cinq changements essayés un par un, règle « garder » fixée avant (z moyen +1,0 au moins, sans perte de gain) : **aucun n'est gardé**. Départ : z moyen 1,29. H1 réduction à 10 composantes : 2,20 mais le gain est divisé par plus de deux ; H2 lissage : 1,46 ; H3 centrage : 1,63 ; H4 30 gènes les plus forts : 0,89 ; H5 moitié des points : 0,48.
- **Le réglage de départ reste le réglage des trois ponts**, figé pour les tests enregistrés.
- Dans la moelle saine, les signatures K562 mesurées n'ont pas de signal (z −0,95) : le pont « sang » n'a pas de base pour l'instant. Dans la métastase hépatique, CellGemma atteint 27 % du plafond mesuré.
- Seule piste à reprendre : H1 (z le plus haut et le plus régulier), avec une règle qui pèse autrement le gain brut.

**Boucle 8, les ponts spécialisés sur des coupes neuves, 8 décembre 2026, 7 h 34 à 10 h 14 UTC** (`results/orgacell_bridges_20261208_facts.md`, règles `protocol/ORGACELL-BRIDGES-PREREG.md`, une seule exécution, réglage de départ figé).
- **Pont lymphocyte T (thymus sain, 8 coupes) : passe.** Signatures Jurkat mesurées : z +12,0, p = 0,005 (0 copie sur 199 au-dessus). C'est la première fois que la lignée « du tissu » arrive en tête (HepG2 +8,4 ; K562 +6,3). Son avance sur K562 est nette (intervalle au-dessus de 0), pas celle sur HepG2. Lecture fixée avant : **« générique »**.
- **Pont foie (cancer du foie, 6 patients) : passe.** Signatures HepG2 mesurées : z +8,9, p = 0,005. Les trois lignées sont au même niveau (K562 +8,1 ; Jurkat +6,8). Lecture : **« générique »**.
- **Pont sang : non testé**, faute de coupes neuves de moelle de qualité suffisante. C'est un manque, pas un résultat.
- **CellGemma (signatures K562 prédites, ligne secondaire) :** 34 % du plafond dans le cancer du foie (z +3,5, p = 0,005) ; rien dans le thymus (z −1,5). Sur l'ensemble des boucles : foie sain 56 %, cancer du foie 34 %, métastase hépatique 27 %, rate environ un tiers, thymus et moelle rien.
- **En clair :** le plafond des ponts existe sur des donneurs jamais lus, mais il reste générique ; CellGemma en atteint entre un quart et la moitié dans le foie, et rien dans le tissu lymphoïde. Les gains restent petits (environ un point de R²).
- **Suite fixée avant :** les ponts sont gardés comme plafonds ; la partie B du pont foie (signatures HepG2 prédites) se lit sur ces mêmes coupes dès la fin du run GPU.

**CellGemma sur une lignée de foie (HepG2), 7–8 décembre 2026** (`results/hepg2_cellgemma_20261208_facts.md`, règles `protocol/HEPG2-T4-CELLGEMMA-SIGNATURES.md`, une seule analyse).
- 456 lignes décodées (152 gènes × 3 essais), malgré deux redémarrages du serveur ; reprise depuis les sauvegardes.
- **Verdict : échec par ton seuil.** Le modèle fait à peine mieux que le décalage moyen fourni : +0,0019, intervalle de −0,0011 à +0,0050 (il fallait rester au-dessus de 0). En K562 le même plan avait réussi deux fois (+0,011 et +0,009).
- Le modèle reconnaît bien quel gène est éteint (il bat nettement l'attribution au mauvais gène : +0,015) et moyenner plusieurs essais aide, mais pour HepG2 il n'apporte presque rien de plus que la moyenne.
- Les signatures prédites sont gardées et testées dans les tissus, avec l'étiquette « non validées ».

**Signatures HepG2 prédites par CellGemma, dans les tissus, 8 décembre 2026** (`results/orgacell_loop4_hepg2_20261208_facts.md`, `results/orgacell_liver_b_20261208_facts.md`).
- **Foie sain (boucle 7, partie B) : réussi.** Les signatures prédites portent un vrai signal (z +6,6, p = 0,005), même avec les modules Hallmark (z +9,4). Elles atteignent environ la moitié du plafond des signatures mesurées (45 à 56 %). C'est le premier test enregistré réussi d'un jeu prédit par CellGemma dans un tissu de son propre type.
- **Cancer du foie (pont foie, partie B) : rien** (p = 0,25, 4 % du plafond). **Métastase du foie (boucle 4) : rien** (p = 0,96).
- **Prudence :** le test de précision HepG2 a échoué ; le signal du foie sain peut venir du décalage moyen commun à toutes les prédictions plutôt que de chaque gène. Un seul donneur.


## 16. Préflight CellGemma comme a priori : mélange avec la moyenne observée (7 décembre 2026)

- Question du propriétaire : utiliser le résultat CellGemma. Test proposé : r(mélange w·CellGemma + (1−w)·moyenne observée hors-un) > r(moyenne observée hors-un) sur des knockdowns K562 frais, w fixé d'avance. Le modèle seul est sous cette moyenne (−0,0078, écart-type 0,0285 sur 64 knockdowns ; #142, non fusionnée).
- Le préflight lit seulement les r par knockdown du résultat de réplication. **Le gain du mélange n'est pas estimable avec ces r** (les vecteurs sont sur la machine GPU) : il est un scénario. Faux positif à g = 0 : 0,026. Avec w = 0,5 (écart-type 0,0143) : 80 % de puissance demande n = 64 pour g = 0,005, 178 pour 0,003, 400 pour 0,002, 1600 pour 0,001 ; avec w = 1 (prudent), le double environ à quatre fois plus.
- **Décision : pas encore enregistrable.** Étape suivante, sans GPU : calculer le r du mélange sur les vecteurs déjà stockés (64 + 40 knockdowns) pour fixer g et w, puis refaire ce préflight avec cette valeur. Si g < 0,002, le test dépasse le réservoir de knockdowns frais et ne s'enregistre pas. Aucune affirmation de généralisation : ces knockdowns étaient probablement dans l'entraînement du modèle.
- Script `sim/cellgemma_blend_preflight.py` (auto-test OK), journal `results/cellgemma_blend_preflight_20261207_log.txt`.

**G4 : cinq décodages au lieu de trois (Jurkat, 60 gènes), 13 décembre 2026** (`results/cellgemma_g4_five_decodes_20261213_facts.md`, règles `protocol/CELLGEMMA-G4-FIVE-DECODES-PREREG.md`, une seule analyse).
- **Réussi, de peu :** 5 décodages battent 3 décodages de +0,0012 (intervalle +0,0001 à +0,0022), comme prévu (+0,0016).
- Les décodages se ressemblent beaucoup (r = 0,91 entre eux) : le hasard du décodage ne cache qu'une petite part du signal. Le gain plafonne vers +0,028 au-dessus du décalage moyen, même avec une infinité de décodages.
- **Conseil :** garder 3 décodages ; en ajouter n'apporte presque rien. G3 n'a pas été lancé (fermé par l'échec de P1, PR #436).

## Clôture des expériences GPU (T4), 13 décembre 2026

Décision du propriétaire, le 13 décembre : « le résultat a réussi même de peu, considère-le comme notre direction car on pourra améliorer ». **Toutes les expériences GPU sont closes.** Une nouvelle expérience demandera un nouvel accord, un pré-enregistrement et un accord sur la marge mémoire.

| Expérience GPU | Verdict enregistré | Chiffre principal |
|---|---|---|
| K562, confirmation puis réplication | réussi, deux fois | +0,0108 puis +0,0089 au-dessus du décalage moyen |
| HepG2 (foie) | échec | +0,0019 (intervalle touchant 0) |
| Jurkat (lymphocyte T) | réussi | +0,0207 |
| Jurkat, trois contextes | échec (mélange secondaire réussi) | — |
| Mélange avec la moyenne mesurée (K562) | réussi | +0,0067 |
| Mélange CD4+ primaires, iPSC, iPSC trois contextes | échec (les trois) | −0,0069 ; … ; −0,0358 |
| Sonde latente | réussi au dernier niveau | rho +0,046 |
| G1, capture des représentations internes | fait (capture, sans verdict) | 392 gènes |
| G3, redécodage des décodages courts | non lancé, fermé par l'échec de P1 (#436) | — |
| **G4, cinq décodages au lieu de trois** | **réussi, de peu** | **+0,0012** (intervalle +0,0001 à +0,0022) |

**Direction retenue.**
- CellGemma apporte un gain petit mais réel au-dessus de son propre décalage moyen sur K562 et Jurkat. Faire la moyenne de plusieurs décodages l'augmente, et le gain plafonne vers +0,028.
- Le modèle ne bat pas encore la moyenne mesurée des autres gènes. Il échoue sur les cellules primaires et les iPSC.
- On garde **3 décodages** et le banc de tests tel quel. Chaque test pourra être rejoué sans changement sur un meilleur modèle ou un meilleur GPU.

**État du GPU à la clôture.**
- Aucun run en cours ni en attente ; verrou libre.
- HiveMind reste arrêté au démarrage du serveur, sur la consigne du 8 décembre, jusqu'à ce que le propriétaire dise de le relancer.

