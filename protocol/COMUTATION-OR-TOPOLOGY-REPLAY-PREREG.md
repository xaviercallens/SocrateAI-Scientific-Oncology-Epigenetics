# Rejeu d'un article récent : co-mutation du promoteur de TERT et de TP53 dans le cancer de la vessie (2026-12-13)

*Rédigé par un modèle de langage (Claude), dans une étape de workflow demandée par le propriétaire (« tester de nouveaux articles »). Non relu par un humain. Recherche uniquement ; aucune affirmation clinique, aucun conseil médical. Commité avec le script avant le run.*

## Objet
Tornesello, Piccirillo, Tambaro, Simeon, *Frontiers in Immunology* 2026;17:1771897 (PMID 41878440, PMC13006593, [doi 10.3389/fimmu.2026.1771897](https://doi.org/10.3389/fimmu.2026.1771897)) ; identifiants ouverts dans PubMed et PMC le 2026-12-13, texte intégral lu.

Données, publiques et sans compte, par l'API de cBioPortal : étude principale `paired_bladder_2022` (« Bladder Cancer (MSK, Cell Reports 2022) », 1 659 échantillons, 1 244 patients) et étude de validation `blca_msk_2024` (« Bladder Urothelial Carcinoma SWOG S1314 Trial (MSK, JCO Precis Oncol 2024) », 184 échantillons). Ce sont les deux cohortes nommées par l'article. Aucune des deux n'a servi dans ce dépôt. Dix fichiers JSON bruts (36 Mo), épinglés par leur sha256 dans le script.

## Ce qui a été lu avant d'écrire la règle
- L'article entier, donc ses propres nombres (c'est ce qu'on rejoue).
- Dans les données : seulement les noms d'attributs, le format d'un enregistrement de mutation, le contenu des panels de gènes, et des comptes d'échantillons par étiquette (type de cancer, type d'échantillon, panel, nombre d'échantillons par patient). **Aucun croisement de mutations, aucune fréquence de gène, aucun tableau 2×2 n'a été calculé.**

## Écarts déjà relevés, avant tout calcul
1. **Sélection non reproductible à l'unité.** L'article annonce 1 111 patients (960 primaires, 150 métastases, 1 récidive ; panels 341/410/468/505 : 46/196/825/44). Avec son filtre déclaré (cancer type = Bladder Cancer, detailed = Bladder Urothelial Carcinoma), cBioPortal donne aujourd'hui 1 486 échantillons de 1 178 patients, dont 94 échantillons d'ADN circulant (panel ACCESS129) que l'article ne mentionne pas. Aucune règle simple essayée sur les étiquettes ne redonne 1 111. Règle fixée ici : panels de tissu seulement, un échantillon par patient, celui dont l'identifiant est le plus petit : **1 173 patients** (962 primaires, 206 métastases, 2 récidives, 3 inconnus).
2. **Incohérence interne de l'article** : le groupe double mutant compte 416 patients dans le résumé et le tableau 3, mais 441 dans l'en-tête du tableau 2.
3. Le résumé dit « primary bladder urothelial carcinoma cases », la méthode inclut 150 métastases.
4. ELF3 est absent des panels IMPACT341 et IMPACT410, alors que l'article écrit que tous les panels contiennent les gènes étudiés. Chaque paire est donc testée sur les seuls échantillons dont le panel couvre les deux gènes.

## Énoncés rejoués (mots de l'article)
- **R1** (résumé, Résultats) : « Among the 1,111 cancer cases, 416 exhibited concurrent mutations in both TERTp and TP53, 387 harboured mutations exclusively in TERTp, 132 showed mutations only in the TP53 gene, and 176 cases were double wild-type ».
- **R2** (Discussion ; tableau supplémentaire S3) : « 37% of tumours carried concurrent TERTp and TP53 mutations, reflecting a statistically significant tendency toward co-mutation » ; conclusion du résumé : « a potential cooperative interaction between mutant TERTp and TP53 ».
- **R3** (résumé, Résultats) : « The significant association between TERTp and TP53 mutations was independently validated in a separate cohort » (184 cas ; TERTp 148, TP53 120).
- **R4** (Résultats) : avec TP53, fréquences plus hautes (q < 0,05) pour RB1, ERBB2, TERTp, TSC1 ; FGFR3, CDKN1A et STAG2 « mostly mutually exclusive » avec TP53.
- **R5** (tableau 2) : RB1 muté dans 6,8 % des doubles sauvages contre 36 % des doubles mutants ; FGFR3 33 % contre 12 %.

## Question posée
Deux gènes peuvent paraître co-mutés simplement parce que certaines tumeurs portent beaucoup de mutations (ou sont mieux séquencées, ou plus pures) et d'autres peu : c'est le biais connu des tests de co-occurrence (Canisius et al. 2016 ; Mina et al. 2017). L'article lui-même rapporte une charge mutationnelle plus haute chez les doubles mutants. La question : **la co-occurrence TERTp–TP53 tient-elle à charge mutationnelle fixée ?**

## Méthode (fixée)
- **Statut.** TERTp muté = mutation de TERT sur chr5 en position 1295228 (C228T) ou 1295250 (C250T), GRCh37, G>A ; toute autre mutation de TERT = sauvage (définition de l'article). Autre gène muté = au moins une ligne de mutation dans l'échantillon.
- **Charge.** Nombre de gènes mutés parmi les 341 gènes communs aux quatre panels, hors TERT, TP53 et hors les deux gènes de la paire testée.
- **Test brut** (celui de l'article) : chi-deux de Pearson sans correction ; aussi Fisher exact unilatéral, pour ne pas être moins puissant que l'article. Brut « confirmé » si le rapport de cotes est du bon côté de 1 et si l'un des deux p est < 0,05.
- **Contrôle apparié (principal)** : 10 000 permutations du statut du premier gène **à l'intérieur de strates** (quintile de charge × primaire ou non ; pour la cohorte de validation, toute primaire et d'un seul panel : terciles de charge). Statistique : nombre de tumeurs portant les deux. p unilatéral = (1 + nombre de tirages ≥ observé) / 10 001 (≤ pour l'exclusivité). Graine 20261213. Rapport de cotes de Mantel-Haenszel sur les mêmes strates, donné à titre de taille d'effet.
- **Verdicts.**
  - R1 : EXACT si 1 111 patients et les quatre comptes ; REPRODUIT APPROXIMATIVEMENT si les quatre parts (en %) sont à 3 points au plus de celles de l'article (37,4 ; 34,8 ; 11,9 ; 15,8) ; sinon NON REPRODUIT.
  - R2 (cohorte principale) et R3 (validation), même grille : NON REPRODUIT si le brut échoue ; **CONFIRMÉ ET ROBUSTE À LA CHARGE** si le brut passe et p de permutation stratifiée ≤ 0,05 ; **CONFIRMÉ EN BRUT, NON SÉPARABLE DE LA CHARGE** si le brut passe et p > 0,05.
  - R4 : chi-deux de TP53 contre chacun des 20 partenaires (19 gènes de l'article + TERTp), q de Benjamini-Hochberg sur 20 tests. Une paire nommée est reproduite si le sens est le bon et q < 0,05. CONFIRMÉ si 6 sur 6 ; EN PARTIE si 4 ou 5 ; NON REPRODUIT sinon. La permutation stratifiée est donnée pour chacune des six paires (robuste si p ≤ 0,05 dans le sens annoncé), sans changer le verdict de R4.
  - R5 : REPRODUIT si les quatre pourcentages sont à 5 points au plus de ceux du tableau 2.
- **Descriptif, sans verdict.**
  - E5 : pour chaque gène des 341 muté dans au moins 5 % des tumeurs, rapport de cotes brut et stratifié avec TERTp ; part des gènes au log-rapport positif ; rang de TP53. Sert à voir si « tout co-occurre avec TERTp ».
  - S1 : strates quintile de charge × tercile de pureté tumorale (pureté absente = classe à part).
  - S2 : même test avec la règle « un échantillon primaire d'abord ».
- **Non rejoué, dit** : survie (rapports de risque, Kaplan-Meier ; pas de bibliothèque de survie), charge mutationnelle et instabilité des microsatellites par groupe, tableau S2 (partenaires de TERTp), annexes non lues.

## Auto-test du script (données synthétiques)
10/10 : deux gènes indépendants dont la fréquence monte avec la charge donnent une co-occurrence brute que la stratification ramène vers 1 ; une co-occurrence et une exclusivité plantées sont retrouvées dans le bon sens ; taux de faux positifs du test stratifié 0,065 dans des mondes « charge seule » (la stratification en cinq classes laisse un petit reste de confusion, dit) ; Mantel-Haenszel et Benjamini-Hochberg sur valeurs connues ; règle de sélection.

## Commande
```
python sim/comutation_or_topology_replay.py --fetch DATA_DIR     # déjà fait le 2026-12-13 ; fichiers épinglés
python -I -B sim/comutation_or_topology_replay.py --run DATA_DIR --out results/comutation_or_topology_replay_20261213_result.json
```

## Lecture écrite avant
- ROBUSTE : la co-occurrence publiée n'est pas un simple reflet de la charge mutationnelle dans ces données ; cela ne démontre aucune « coopération » biologique, seulement une association statistique qui résiste à ce contrôle.
- NON SÉPARABLE DE LA CHARGE : l'association brute existe mais ne se distingue pas de ce que donne la seule hétérogénéité de charge ; cela ne dit pas qu'elle est fausse. Stratifier sur la charge peut aussi effacer un effet réel si l'une des deux mutations augmente la charge : limite dite d'avance.
- NON REPRODUIT : notre sélection de patients diffère de celle de l'article (1 173 contre 1 111) ; un échec ne serait pas une réfutation de leurs chiffres, seulement de leur reproductibilité à partir de la description publiée.
- Puissance : la cohorte de validation est petite (184) ; l'article n'y donne ni rapport de cotes ni p (figure supplémentaire non lue).

Un run, une analyse.
