Feedback read: REV-2026-12-13-08

# Rejeu d'un article de biopsie liquide : les chiffres du tableau sont retrouvés, mais la signature de 9 microARN ne se transporte pas d'un centre à l'autre (2026-12-13)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. Recherche uniquement ; aucune affirmation clinique, aucun conseil médical. Règle `protocol/LIQUID-BIOPSY-MIRNA-LUNG-REPLAY-PREREG.md` et entrée AMENDMENTS du 2026-12-13, commitées et poussées avant le run (`2caa7ca`) ; script `sim/liquid_biopsy_mirna_lung_replay.py` (auto-test 11/11, fichiers d'entrée épinglés par sha256). Un run, une analyse (42 s, CPU). Aucun correctif après le run.*

Article : Dama E, Colangelo T, Cuttano R, Dziadziuszko R, Dandekar T, Widlak P, Rzyman W, Veronesi G, Bianchi F. « A plasma 9-microRNA signature for lung cancer early detection: a multicenter analysis », *Biomarker Research* 2025;13:74 (lettre), PMID 40380218, PMCID PMC12085043, [doi 10.1186/s40364-025-00787-x](https://doi.org/10.1186/s40364-025-00787-x) (identifiants ouverts dans PubMed et PMC). Données : GEO **GSE279209** (valeurs Crt normalisées, 49 microARN, 333 plasmas ; fichiers épinglés). Équipe correspondante : unité Cancer Biomarkers, Fondazione IRCCS Casa Sollievo della Sofferenza, San Giovanni Rotondo (Italie), dernier auteur F. Bianchi.

## Verdicts (règle écrite avant)
| Énoncé | Publié | Nos données | Verdict |
|---|---|---|---|
| **R1** AUC MUG (50 contre 150), ajustée dans MUG | 0,78 | **0,778** (Youden : sensibilité 86 %, spécificité 60 % ; publié 76 % et 67 %) ; les 9 coefficients ont le signe du tableau S12 (écart max 1e-4) | **CONFIRMÉ** |
| **R2a** AUC HUM (22 contre 71), modèle réajusté dans HUM (lecture du tableau S6) | 0,75 | **0,754** | **CONFIRMÉ** |
| **R2b** AUC HUM avec le modèle ajusté sur MUG (lecture du texte : « testing », « stable in the two cohorts ») | 0,75 | **0,539** (IC 95 % 0,39 à 0,67 ; permutation p = 0,28) ; coefficients publiés : 0,539 | **RÉFUTÉ** (règle : < 0,60) |
| **R3** stade I (MUG 37, HUM 8), modèles propres à chaque centre | 0,76 ; 0,69 | **0,761 ; 0,692** (avec le modèle MUG sur HUM : 0,535) | **CONFIRMÉ** |
| **R4** cancer contre nodules bénins (HUM, 22 contre 40) | 0,71 | **0,710** (modèle HUM) ; 0,501 avec le modèle MUG | **CONFIRMÉ** |
| **R5** AUC corrigées de l'optimisme | 0,73 ; 0,64 | **0,725 ; 0,641** | **CONFIRMÉ** |
| **R6a** 10 000 panels de 9 microARN de même détectabilité, ajustés sur MUG, testés sur HUM | – | signature : 0,539 ; panels : moyenne **0,414**, 95ᵉ centile 0,527 ; part ≥ signature **0,034** | **SPÉCIFIQUE** (règle : ≤ 0,05), voir la mise en garde |
| **R6b** 1 000 permutations d'étiquettes dans MUG, sélection de 9 sur 49 à chaque fois | – | bruit : moyenne 0,746, 95ᵉ centile 0,793 ; part ≥ 0,778 : **0,129** ; la sélection sur les vraies étiquettes retrouve **les 9 microARN publiés** | **DANS LE BRUIT DE SÉLECTION** (faible puissance : 53 % sous signal planté) |

Les comptes de l'article sont retrouvés exactement (MUG 50 cancers, 150 témoins ; HUM 22, 71, 40 bénins ; stade I 37 et 8).

## Lecture
- **Les chiffres du tableau se retrouvent au centième** dans les données déposées (R1, R2a, R3, R4, R5) : les coefficients du tableau S12 sont reproduits à 1e-4. Les données et le papier sont cohérents.
- **Mais le tableau S6 ajuste le modèle dans chaque centre** : le 0,75 de HUM est un chiffre « dans l'échantillon » sur 22 cancers, non une validation. Le texte (« testing in the HUM cohort », « stable in the two screening cohorts ») se lit comme une validation ; appliqué à HUM, le modèle ajusté sur MUG donne **0,54, indiscernable du hasard** (IC 0,39 à 0,67). Même résultat avec les coefficients publiés. Dans l'autre sens (modèle HUM sur MUG) : 0,58 (post hoc). C'est le résultat principal : **l'énoncé de stabilité entre cohortes n'est pas soutenu par ces données**, alors que l'énoncé d'ajustement par cohorte l'est.
- **R6b** : sélectionner 9 microARN sur 49 dans 50 contre 150 donne déjà 0,746 en moyenne sur des étiquettes mélangées ; l'AUC de 0,78 n'est qu'à 0,03 de ce plafond (p = 0,13). Sa puissance est modeste, donc cela ne montre pas l'absence de signal ; cela montre que la valeur de 0,78 seule ne l'établit pas. Le tableau S6 le dit lui-même : AUC corrigée 0,73 (MUG) et 0,64 (HUM), que nous retrouvons.

## Ce qui n'a pas été vérifié
Les 727 sujets de l'article (GEO n'en contient que 333 : MUG et HUM) ; les jeux GSE64591, GSE46729, GSE68951 de la phase de découverte ; la méta-analyse RankProd ; les sous-groupes du tableau S8 hors stade I ; l'indépendance de l'âge, du sexe et du tabac (tableau S7) ; la comparaison avec le miR-Test ; la sélection pas à pas des auteurs (seuils de p, SAS) : nous utilisons une sélection ascendante par statistique de score (écart dit avant), qui retrouve néanmoins les mêmes 9.

## Limites
- Peu de cancers (50 et 22 ; huit au stade I dans HUM) : IC larges ; le verdict R2b repose sur 22 cas (IC 0,39 à 0,67 : il exclut 0,75, sans exclure un transfert modeste jusqu'à 0,67).
- Seuils fixés par nous (fenêtres ±0,03 ; 0,70 ; 0,60) ; les fenêtres de R1 à R5 testent la reproduction arithmétique, pas une hypothèse.
- Un décalage de centre est probable (voir post hoc) : le transfert mesure aussi les différences de prélèvement, de population (les témoins de MUG et de HUM n'ont pas le même âge, tableau S5) et de plate-forme, pas seulement la signature.
- Valeurs Crt normalisées telles que déposées ; la normalisation (miR-16-5p et deux autres) n'a pas été refaite.
- Un rejeu sur les données des auteurs vérifie la cohérence de l'article avec ses données, pas l'utilité d'un test.

## Mise en garde sur R6a (écrite après le verdict)
Le verdict SPÉCIFIQUE de R6a est vrai selon la règle, mais le contrôle est mal calibré : les panels aléatoires ajustés sur MUG transfèrent **en dessous du hasard** (moyenne 0,414), signe d'un décalage de centre que la règle n'avait pas mesuré ; la signature, à 0,539, est « meilleure que ces panels » sans être meilleure que le hasard. Il ne faut pas lire R6a comme une validation. Le contrôle de faisabilité écrit avant (instruction 16-13) a mesuré le plafond de R6b mais pas celui de R6a : un manque de notre part. Un verdict R6a utile aurait exigé de vérifier d'abord que des panels plantés transfèrent au-dessus de 0,5.

## Post hoc (regardé après le verdict ; non enregistré ; ne change aucun verdict)
Script `sim/liquid_biopsy_mirna_lung_posthoc.py` (sha256 `b68c37355660f62c98758f2a65178f0493bc757c2d6a52de1c322bac09af8a4f`), sortie `results/liquid_biopsy_mirna_lung_replay_20261213_posthoc.json`.
- Les neuf microARN seuls, parmi les **témoins**, séparent le centre MUG du centre HUM avec une AUC apparente de **0,84** : le centre se lit dans la signature.
- Le sens du décalage cancer moins témoin n'est le même dans les deux centres que pour **5 microARN sur 9** (hasard ≈ 4,5) ; l'ajustement par centre (régression avec le centre en covariable, comme dans le tableau S13) n'a pas été essayé dans ce rejeu.
- Hypothèse (non testée) : la signature code en partie le centre et la population ; un test par centre avec ajustement ou une cohorte tierce trancherait.

## Réponse aux instructions 18-1 à 18-13 (reprises de 17-x et 16-13)
Les textes lus et appliqués : 12-1 à 12-8 (chaîne reprise par 13 à 17), 15-12, 16-13. Les éléments de la chaîne que je n'ai pas retrouvés mot à mot ne sont pas revendiqués.
- 18-1 : ligne « Feedback read » en tête, ronde REV-2026-12-13-08.
- 18-2 (colonnes constantes, plafonds, graphes presque déconnectés) : plafond Crt à 40 conservé tel que déposé et dit ; la standardisation protège contre un écart-type nul ; pas de graphe.
- 18-3 (étapes journalisées, résultats partiels) : run de 42 s, un seul JSON, étapes visibles dans `results/liquid_biopsy_mirna_lung_replay_20261213_log.txt`.
- 18-4 (apparier par identifiant) : échantillons par identifiant TE57_n entre deux fichiers (arrêt si désaccord), microARN par identifiant de ligne (`hsa_miR_190b` et non « 190b-5p »).
- 18-5, 18-7 (troisième type de cancer pour P1 ; intégrations numériques) : sans objet ici.
- 18-6 : fichier de résultat consulté avant d'écrire « non calculé » ; ce qui n'est pas calculé est dans « Ce qui n'a pas été vérifié ».
- 18-8 : valeurs proches des seuils rapportées du côté où elles tombent : R6a 0,034 (≤ 0,05, SPÉCIFIQUE), R6b 0,129 (> 0,05, DANS LE BRUIT), R2b 0,539 (< 0,60, RÉFUTÉ), R5 HUM 0,641 (dans [0,61 ; 0,67]).
- 18-9 à 18-12 : non retracés mot à mot ; les règles générales (aucune valeur lue avant la règle, contrôle apparié, script commité avant le run, pas de chemin machine) sont suivies.
- 18-13 (= 16-13, faisabilité avant le seuil) : faite par signal planté et par plafond de bruit, auto-test 11/11, résultats dans la règle ; le plafond du bruit de sélection (0,752) a servi à ne pas écrire R6b comme un test puissant ; **R6a n'a pas été vérifié de la même façon** (voir la mise en garde).

## Candidats écartés pendant la recherche
Recherche dans GEO (séries 2025-03 à 2026-12 : cfDNA, ADN circulant, biopsie liquide, avec article lié, au moins 20 échantillons), puis lecture des fiches.
- Smith et al., *Nature Cancer* 2026 (M-PACT, PMID 41703322, GSE292312) : les ADNcf en séquençage EM-seq ne sont pas dans la série ; le tableau déposé (589 Mo) concerne surtout les tumeurs, le classificateur est un réseau non déposé.
- Janssen et al., *Commun Med* 2026 (PMID 41998312, GSE303824/5/6) : biomarqueurs « de biopsie liquide » mais données de tissu tumoral (tableaux à 450K), pas de plasma.
- Zheng et al., *Int J Cancer* 2026 (PMID 41129333, GSE298812) : bon candidat (ADNcf, 245 sujets, AUC 0,92 à 0,97) mais tableau traité de 2,3 Go, au-delà de la limite fixée ; téléchargement interrompu.
- Puddu et al., *Commun Med* 2026 (PMID 41559405, GSE311517) : seulement 129 Go de données brutes (RAW.tar), et les régions différentielles du tissu ne sont pas déposées.
- Zhang et al., *JCO Precis Oncol* 2026 (PMID 42492029, GSE186351) : comptes de gènes de 5hmC de 321 patients de myélome (8 Mo), mais ni survie ni données cliniques déposées (seulement ascendance et diagnostic) : l'énoncé pronostique est invérifiable.
- Série GSE290667 (5hmC, métastases péritonéales) : pas d'article publié retrouvé dans PubMed ; GSE277078 (Fujimoto 2025) : 2,6 Go.
- GSE316251, GSE342177, GSE284100 : trop peu d'échantillons ou sans article lié.
