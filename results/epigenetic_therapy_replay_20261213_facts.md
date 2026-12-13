# Rejeu d'un article récent : l'expression des gènes ne prédit pas la réponse à l'azacitidine, comme l'article le dit ; « moins d'inflammation » n'atteint pas le seuil (2026-12-13)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. Recherche uniquement ; aucune affirmation clinique, aucun conseil de traitement. Règles `protocol/EPIGENETIC-THERAPY-REPLAY-PREREG.md` et entrée AMENDMENTS du 2026-12-13, commitées et poussées avant le run (`8763ec7`) ; script `sim/epigenetic_therapy_replay.py` (auto-test 22/22, quatre fichiers d'entrée épinglés par sha256) ; données GEO GSE281562. Un run, une analyse (21 min, 40 min de CPU). Article : Yang et al., J Clin Invest 2026;136(22), PMID 42809629, [doi 10.1172/JCI208317](https://doi.org/10.1172/JCI208317) (identifiants et texte lus dans PubMed et PubMed Central).*

## Ce qui est testé, et ce qui ne l'est pas
L'article dit deux choses : la méthylation de l'ADN avant traitement prédit la réponse à l'azacitidine dans les syndromes myélodysplasiques (AUC 0,82), et l'expression des gènes seule ne la prédit pas. **Seule la seconde moitié est rejouée ici.** L'archive de méthylation (GSE281610) pèse 20 Go, au-delà de la limite fixée. **Le résultat central de l'article (AUC 0,82, 0,93, 0,88 ; groupe VI à 71 % de réponse) n'est ni confirmé ni réfuté par ce rejeu.**

## Verdicts (règles écrites avant)
| N° | Énoncé de l'article | Mesure | Résultat | Verdict |
|---|---|---|---|---|
| R1 | « transcriptional profiles alone failed to distinguish responders » | AUC en validation croisée, classifieur sur l'expression seule (200 gènes, 5 plis × 5) | **0,48** ; hasard par permutation : moyenne 0,50, 95ᵉ centile 0,64 ; p = 0,58 | **CONFIRMÉ** (seuil : AUC < 0,65 ou p > 0,05) |
| R2 | « only 25 DEGs between the 2 groups » | gènes différentiels, test binomial négatif (`pydeseq2`), plan plateforme + réponse, p ajusté ≤ 0,05 et variation ≥ 1,5 fois | **18** (17 plus bas chez les répondeurs, 1 plus haut) ; 13 281 gènes testés | **CONFIRMÉ** (seuil : ≤ 125) |
| R3 | répondeurs : « a lower degree of inflammation » | score Hallmark « Inflammatory Response » (169 gènes trouvés sur 200) ; probabilité qu'un répondeur ait un score plus bas | **0,606** (0,694 et 0,560 selon la plateforme) ; permutation d'étiquettes p = **0,067** ; part de 10 000 panels appariés qui font au moins aussi bien : 0,0001 | **NON CONFIRMÉ** (seuil : p de permutation ≤ 0,05) |

## Détails
- **E0.** 83 échantillons, 76 patients étiquetés : 25 répondeurs, 51 non-répondeurs (l'article annonce 77 cas en RNA-seq ; un patient est sans étiquette dans GEO). Plateforme et réponse non liées (Fisher p = 1,0). Sexe et réponse non liés (hommes 19 répondeurs sur 51, femmes 6 sur 25 ; Fisher p = 0,30), comme l'article le dit.
- **R1b (secondaire).** Sur les 5 premières composantes principales, le plus grand écart d'AUC à 0,5 est 0,148 (composantes 4 et 5 ; les composantes 1 à 3 donnent 0,48, 0,50, 0,52) ; p par permutation 0,17. Cohérent avec la figure 4A de l'article.
- **R1, descriptif.** Avec 50 gènes : AUC 0,49 ; avec 1 000 gènes : 0,46.
- **R1, ce que le classifieur aurait vu.** Avec des étiquettes permutées et un signal ajouté à 100 gènes : un écart de **0,8 écart-type est détecté** (AUC moyenne 0,75 ; 18 tirages sur 20 au-dessus de 0,70) ; un écart de **0,4 écart-type ne l'est pas** (AUC moyenne 0,50). « CONFIRMÉ » veut donc dire : pas de signal fort. Un signal modéré, porté par une centaine de gènes, aurait échappé à ce test avec 76 patients.
- **R2.** Les 18 gènes : ALAS2, SLC25A37, HBA2, HBB, FGL2, MTND2P28 (seul plus haut chez les répondeurs), PHOSPHO1, IGHV1-69, SLC25A39, TLR8, FGR, VCAN, TYMP, CCR2, RNF182, LGALS3, SLC11A1, LRRK2. Sans le terme plateforme : 31 gènes (descriptif). La liste des 25 gènes de l'article (tableau supplémentaire 10) n'a pas été ouverte : **le recouvrement gène par gène n'est pas vérifié**, seul l'ordre de grandeur l'est.
- **R3, panels secondaires (sans verdict).** Même sens partout (répondeurs plus bas), aucun sous 0,05 en permutation : IL-6/JAK/STAT3 0,603 (p 0,077) ; Interferon Alpha 0,595 (p 0,097) ; Interferon Gamma 0,586 (p 0,12) ; TNF-alpha/NF-kB 0,526 (p 0,35).

## Lecture
- **La moitié négative de la comparaison de l'article tient dans ses propres données** : avec un classifieur fixé d'avance et différent du leur, l'expression seule ne prédit pas la réponse (AUC 0,48), et le nombre de gènes différentiels est du même ordre que le leur (18 contre 25).
- **« Moins d'inflammation chez les répondeurs » a le bon sens mais pas le seuil** : le sens est celui de l'article dans les deux plateformes, p = 0,067 pour le panel principal. Notre règle le classe NON CONFIRMÉ. Ce n'est pas une réfutation : l'article utilise un GSEA sur tous les gènes classés, test différent du nôtre et peut-être plus puissant ; les voies exactes de sa figure 4C n'ont pas pu être lues.
- **Rien ici ne dit que la méthylation prédit la réponse.** La comparaison « méthylation meilleure que l'expression » n'est rejouée que d'un côté.

## Limites
- Le résultat principal de l'article (méthylation) n'est pas testé : archive de 20 Go.
- Classifieur différent de celui des auteurs (forêt aléatoire chez eux, score linéaire sur 200 gènes ici) ; sensibilité limitée aux effets forts, mesurée ci-dessus.
- Lot : seule la plateforme de séquençage est visible dans GEO ; les auteurs disent avoir corrigé des lots sans les nommer. Trois centres ou plus ont fourni les échantillons ; le centre n'est pas dans les métadonnées.
- 76 patients, 25 répondeurs ; une seule cohorte ; réponse définie par les auteurs (critères IWG 2006), reprise telle quelle.
- Filtre de gènes et seuils choisis par nous avant le run.
- Une confirmation montre que l'article est cohérent avec ses données déposées, pas que l'énoncé est vrai chez d'autres patients.

## Post hoc (remarqué après les verdicts ; ne change aucun verdict)
- **Deux contrôles de hasard qui ne disent pas la même chose.** Pour le panel inflammatoire, la part de panels aléatoires appariés est 0,0001 alors que la permutation d'étiquettes donne 0,067. Explication probable, non testée : 169 gènes pris au hasard ne varient pas ensemble, donc leur score moyen est presque plat et leur AUC reste serrée autour de 0,51 (écart-type 0,017) ; un panel de gènes co-exprimés s'en écarte facilement. Le panel aléatoire apparié répond à « ce panel est-il plus lié que des gènes quelconques ? », pas à « le lien dépasse-t-il le bruit d'échantillonnage sur 76 patients ? ». **Pour les grands panels co-exprimés, le contrôle par panels aléatoires seul serait trop indulgent ; la permutation d'étiquettes doit rester dans la règle.** À retenir pour les prochains rejeux.
- **Nature des 18 gènes.** Plusieurs sont des gènes de globules rouges en formation (ALAS2, HBA2, HBB, SLC25A37, SLC25A39) et de monocytes (CD14 juste au-dessus du seuil, TLR8, CCR2, VCAN, FGR, LGALS3). Hypothèse, non testée : une différence de composition cellulaire des échantillons CD34+ entre répondeurs et non-répondeurs plutôt qu'un programme propre aux cellules souches. Les gènes monocytaires plus bas chez les répondeurs vont dans le sens de l'énoncé R3.
- La moyenne des panels aléatoires est un peu au-dessus de 0,5 (0,513 pour le panel principal) : léger décalage global, non expliqué.

## Fichiers
`results/epigenetic_therapy_replay_20261213_result.json` (tous les nombres, sha256 des entrées), `results/epigenetic_therapy_replay_20261213_log.txt` (sortie du run, chemins retirés).
