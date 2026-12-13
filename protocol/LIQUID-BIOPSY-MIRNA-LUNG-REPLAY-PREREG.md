# Rejeu d'un article de biopsie liquide : signature plasmatique de 9 microARN pour le dépistage du cancer du poumon (2026-12-13)

*Rédigé par un modèle de langage (Claude), à la demande du propriétaire (« rejouer un article récent de biopsie liquide »). Non relu par un humain. Recherche uniquement ; aucune affirmation clinique, aucun conseil médical. Commité avec le script avant le run.*

## Objet
Dama et al., *Biomarker Research* 2025;13:74 (PMID 40380218, PMC12085043, doi 10.1186/s40364-025-00787-x), lettre : « A plasma 9-microRNA signature for lung cancer early detection: a multicenter analysis ». Équipe de l'unité Cancer Biomarkers, Fondazione IRCCS Casa Sollievo della Sofferenza (San Giovanni Rotondo, Italie), avec les universités de Gdańsk, Würzburg et l'IRCCS San Raffaele (affiliations lues dans PubMed). Données publiques GEO **GSE279209** : valeurs Crt normalisées de 49 microARN dans 333 plasmas (centres MUG et HUM), étiquettes (tumeur, témoin, nodule bénin), centre, stade, dans la matrice de série. Deux fichiers épinglés par sha256 dans le script (≈ 80 ko au total).

Les neuf microARN et leurs coefficients sont publiés dans le tableau S12 du fichier supplémentaire de l'article (lu avant la règle : c'est une entrée publiée, pas un résultat à rejouer). Le tableau S6 précise que « le modèle logistique a été ajusté à chaque sous-ensemble » : l'AUC de 0,75 du centre HUM est donc, selon ce tableau, **ajustée sur HUM lui-même**, alors que le texte parle de « testing in the HUM cohort ». Les deux lectures sont calculées (R2a, R2b).

## Ce qui a été lu avant la règle
Seulement : les numéros d'identifiants, les comptes par groupe et par centre (72 tumeurs : 50 MUG et 22 HUM ; 221 témoins : 150 et 71 ; 40 bénins, tous HUM ; stade I : 37 MUG, 8 HUM selon le tableau S5 de l'article, recoupés par les étiquettes), les noms de lignes, le format des fichiers, la liste des neuf microARN et les tableaux S5 à S14 de l'article. **Aucune valeur d'expression et aucune AUC n'a été calculée sur les données avant le commit de cette règle.**

## Énoncés rejoués (dans les mots de l'article)
- **R1** (résumé ; fig. 2B ; tableau S6) : « AUC=0.78 (SE, 76 %; SP, 67 %) » pour la signature de 9 microARN, cancer contre témoins, cohorte polonaise MUG (50 contre 150).
- **R2** (résumé ; fig. 2B ; « The classification performance of the signature was stable in the two screening cohorts, with … AUC=0.75 » dans HUM) : (a) tel que le tableau S6 le calcule, modèle réajusté dans HUM (22 contre 71) ; (b) tel que le texte le dit (« testing »), modèle ajusté sur MUG appliqué à HUM.
- **R3** (résumé ; fig. 2F ; tableau S8) : stade I, AUC 0,76 (MUG, 37 contre 150) et 0,69 (HUM, 8 contre 71).
- **R4** (résumé ; fig. 2C) : « discriminated LC from benign nodules (AUC=0.71, 0.58–0.84) » dans HUM (22 contre 40).
- **R5** (tableau S6) : AUC corrigées de l'optimisme (200 rééchantillonnages) 0,73 (MUG) et 0,64 (HUM).
- **R6** (énoncé central : « robust 9-c-miR signature », sélectionnée parmi 36 + 13 candidats par régression pas à pas dans MUG, tableau S13) : cette signature est-elle meilleure que des panels de 9 microARN tirés au hasard, et son AUC apparente dépasse-t-elle ce que la sélection de 9 sur 49 donne sur du bruit ?

## Données et méthode (fixées)
- Valeurs Crt normalisées telles que déposées (non transformées, plafond à 40 conservé). Étiquettes : préfixe du titre d'échantillon (TUMOR, CONTROL, BENIGN) ; centre et stade : caractéristiques GEO ; les échantillons sont appariés par identifiant TE57_n entre les deux fichiers ; les microARN par identifiant de ligne (`hsa_miR_190b` pour le « 190b-5p » de l'article), jamais par position. Tout désaccord de comptes avec ceux de l'article est rapporté, pas corrigé.
- Modèle : régression logistique non pénalisée (pénalité de 1e-6 pour la stabilité numérique), 9 microARN du tableau S12. AUC : probabilité qu'un cas ait un score plus haut qu'un témoin, égalités à 1/2.
- **R1** : AUC apparente de l'ajustement dans MUG (cancer contre témoins). **CONFIRMÉ** si elle est dans [0,75 ; 0,81], sinon NON CONFIRMÉ. Sensibilité et spécificité au seuil de Youden et accord des signes des 9 coefficients avec le tableau S12 : descriptifs.
- **R2a** : AUC apparente de l'ajustement dans HUM ; CONFIRMÉ si dans [0,72 ; 0,78]. **R2b** : AUC de HUM avec le modèle MUG ; IC à 95 % par 2 000 rééchantillonnages stratifiés ; permutation des étiquettes HUM (2 000) ; **CONFIRMÉ** si AUC ≥ 0,70 et borne basse de l'IC > 0,5 ; **RÉFUTÉ** si AUC < 0,60 ; sinon **NON CONFIRMÉ**. Les coefficients publiés (tableau S12) appliqués à HUM : une ligne secondaire.
- **R3** : AUC des modèles propres à chaque centre (comme le papier), restreinte aux stades IA et IB plus tous les témoins. CONFIRMÉ si MUG dans [0,73 ; 0,79] **et** HUM dans [0,64 ; 0,74] ; sinon NON CONFIRMÉ (huit cas dans HUM : l'IC est très large, dit).
- **R4** : modèle HUM (réajusté) appliqué aux 22 cancers et 40 bénins de HUM ; CONFIRMÉ si l'AUC est dans [0,67 ; 0,75]. Le modèle MUG sur les mêmes sujets : ligne secondaire.
- **R5** : correction d'optimisme de Harrell, 200 rééchantillonnages. CONFIRMÉ si MUG dans [0,70 ; 0,76] **et** HUM dans [0,61 ; 0,67].
- **R6a (principal pour R6)** : 10 000 panels de 9 microARN tirés au hasard, appariés un à un sur le tertile de détection (part des valeurs Crt < 35 sur l'ensemble des échantillons), hors des 9 de la signature ; chaque panel ajusté sur MUG puis évalué sur HUM (cancer contre témoins). **SPÉCIFIQUE** si la part de panels avec une AUC de transfert ≥ celle de la signature est ≤ 0,05, sinon NON SPÉCIFIQUE. L'AUC apparente dans MUG des mêmes panels : ligne descriptive.
- **R6b** : 1 000 permutations des étiquettes dans MUG ; à chaque tirage, sélection de 9 microARN sur 49 par sélection ascendante (statistique de score ; le papier a utilisé la régression pas à pas à seuils 0,3/0,35, écart dit) puis AUC apparente. **AU-DESSUS DU BRUIT DE SÉLECTION** si la part de tirages ≥ l'AUC apparente de R1 est ≤ 0,05, sinon **DANS LE BRUIT DE SÉLECTION**. La même sélection sur les vraies étiquettes est rapportée (recouvrement avec les 9 publiés).
- Graine 20261213 pour toutes les parties aléatoires, un seul flux. Aucune autre analyse ; un run.

## Contrôle de faisabilité (règle 16-13 / 18-13), fait avant de fixer les seuils
Données synthétiques de même plan (MUG 50/150, HUM 22/71, 49 microARN, 9 portant un signal), 60 réplicats ; `python3 -I -B sim/liquid_biopsy_mirna_lung_replay.py --selftest` (auto-test 11/11) :
- **Plafond de bruit** : sélectionner 9 microARN sur 49 dans 50 contre 150 donne, sur des étiquettes permutées, une AUC apparente moyenne de **0,752** (réplicats : 0,752). La valeur annoncée (0,78) est donc proche du plafond du bruit de sélection. C'est le point que R6b mesure ; un seuil de 0,78 n'aurait de sens que s'il était atteignable : avec un signal planté tel que l'AUC apparente de la signature sélectionnée soit en moyenne 0,795, R6b est dépassé dans **53 %** des réplicats seulement. **Un « DANS LE BRUIT » sur R6b est donc un verdict de faible puissance**, pas une preuve d'absence de signal ; il est écrit comme tel.
- **R1** : sur ces données plantées, l'AUC apparente tombe dans [0,75 ; 0,81] dans 58 % des réplicats (le bruit d'échantillonnage seul empêche une reproduction exacte ; la fenêtre est la même que l'IC publié ne l'exige à peu près).
- **R2b** : si le transfert vrai est ≈ 0,73-0,75 (signal planté calibré sur HUM), la règle (≥ 0,70 et borne basse > 0,5) est atteinte dans **77 %** des réplicats ; sans signal, dans **0 %**. Atteignable, et protégée contre les faux positifs.
- R3 à R5 : fenêtres de ±0,03 autour du chiffre publié (±0,05 pour HUM, 8 cas) ; elles testent la reproductibilité arithmétique du tableau, pas une hypothèse ; le bruit d'échantillonnage n'intervient pas (même données, mêmes sujets), seul compte l'écart de traitement des données (normalisation, valeurs 40).

## Ce qui ne sera pas vérifié
Les performances dans la cohorte polonaise/italienne complète (727 sujets : GEO n'en contient que 333 ; les autres plateformes ne sont pas déposées) ; les jeux GEO publics de la phase de découverte (GSE64591, GSE46729, GSE68951) ; la méta-analyse RankProd ; les sous-groupes (tableau S8) hors stade I ; le biais de sélection des sujets (cohortes de dépistage par scanner).

## Écarts connus avant le run
La sélection pas à pas des auteurs (SAS, seuils de p) n'est pas reproduite ; les valeurs normalisées déposées sont celles de l'article, mais le détail du facteur d'échelle (constante K) est dans les méthodes complémentaires ; les 9 microARN sont pris du tableau S12 et non re-sélectionnés (la re-sélection est un contrôle, R6b).

## Lecture écrite avant
CONFIRMÉ : les chiffres du tableau sont retrouvés dans les données. NON CONFIRMÉ : écart au tableau, avec cause possible (traitement des données, appariement). RÉFUTÉ seulement pour R2b < 0,60. SPÉCIFIQUE / NON SPÉCIFIQUE : la signature fait mieux (ou non) que des panels de même détectabilité. Ceci ne dit rien de l'utilité clinique d'un test. Un run, une analyse.

## Commande exacte
`python3 -I -B sim/liquid_biopsy_mirna_lung_replay.py --run DATA_DIR --out results/liquid_biopsy_mirna_lung_replay_20261213_result.json`
