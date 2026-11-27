# Traitements par type de cancer : synthèse des cinq revues

*Rédigé le 27 novembre 2026 par un modèle de langage, non relu par une personne. Synthèse des rapports des cinq agents de revue (`litterature-par-cancer/`), construite à partir de leurs résumés ; je n'ai pas relu chaque tableau ni vérifié les PMID un par un. Chiffres tirés de résumés PubMed, jamais de textes complets. Aucun usage clinique, aucune recommandation : à discuter avec une équipe d'oncologie.*

Revues : [conventionnels](litterature-par-cancer/conventionnels.md) · [plantes et médecines traditionnelles](litterature-par-cancer/traditionnels-plantes.md) · [inflammation et aspirine](litterature-par-cancer/inflammation-aspirine.md) · [régimes et restriction d'énergie](litterature-par-cancer/regimes-energie.md) · [jeûne](litterature-par-cancer/jeune.md). Complète [TRAITEMENTS-ALTERNATIFS.md](TRAITEMENTS-ALTERNATIFS.md).

## 1. Ce qui ressort, en une page

1. **Les traitements conventionnels sont la seule famille avec des gains de survie répétés en essais de phase 3**, cancer par cancer (hormonothérapie, anti-HER2, immunothérapie, thérapies ciblées). Les alternatives ne les remplacent dans aucune des revues.
2. **Inflammation et aspirine** : un bénéfice crédible mais étroit.
   - Colorectal : CAPP2 (Lynch) HR 0,65 ; WHS HR 0,58 après 10 ans.
   - Sous-groupe PIK3CA exon 9/20 : ALASCCA, récidive HR 0,49 ; un seul essai, survie globale immature.
   - Contre-exemple : ASPREE-XT, colorectal HR 1,01.
   - Aucun essai positif pour sein, prostate, poumon, estomac, foie, pancréas, ovaire.
   - Saignements : ASPREE HR 1,38.
3. **Restriction d'énergie** : métformine nulle en phase 3 (MA.32, MAST, STAMPEDE), régime cétogène non démontré (ERGO2 négatif). **Le seul essai positif sur critère dur est l'exercice** (CHALLENGE, côlon, survie sans maladie HR 0,72), pas un régime.
4. **Jeûne** : mécanismes surtout chez la souris. Un seul essai randomisé de taille moyenne (DIRECT, 131 patientes, sein) suggère une meilleure réponse tumorale, p proche de 0,05, non répliqué ; la méta-analyse sur la toxicité de chimiothérapie est nulle (RR 1,10). Aucune donnée de survie. Jeûne nocturne court (< 13 h) lié à plus de récidives du sein en cohorte (HR 1,36), observationnel.
5. **Plantes et médecines traditionnelles** : preuves de bon niveau rares.
   - Berbérine (adénomes colorectaux, RR 0,77) : un seul groupe, non répliquée.
   - Huaier (foie, HR 0,67) : ouvert, sans placebo.
   - Vitamine D : RR 0,84 sur la mortalité par cancer, mais pas sur l'incidence ; fragile.
   - Danger réel : acide aristolochique des préparations chinoises, DES dans PC-SPES, antioxydants à haute dose chez les fumeurs.
   - Soins de support (acupuncture contre la douleur, gingembre contre les nausées) : effets modestes.
6. **Les alternatives les mieux fondées visent le confort, la toxicité ou la prévention, rarement la survie.**

## 2. Tableau par cancer (niveau de preuve le plus haut trouvé pour chaque famille)

| Cancer | Conventionnel | Anti-inflammatoire | Énergie / régime | Jeûne | Plantes / traditionnel |
|---|---|---|---|---|---|
| Sein | essais de phase 3 (hormonal, HER2) | aspirine : pas d'essai positif ; observationnel RR 0,92 ; WHS HR 0,98 | métformine nulle (MA.32) ; perte de poids BWEL pas encore publiée (2030) | DIRECT (réponse) ; WHEL (observationnel) | acupuncture (douleur des inhibiteurs de l'aromatase) |
| Prostate | phase 3 | aucun essai | métformine nulle (STAMPEDE) ; faible glucides : post hoc | pilotes | PC-SPES contaminé ; curcumine, EGCG, soja nuls |
| Colorectal | phase 3 | **aspirine : le seul site avec signal d'essai, étroit** ; célécoxib nul | exercice CHALLENGE HR 0,72 | presque rien | berbérine (adénomes), vitamine D non significative |
| Poumon | phase 3 | canakinumab (exploratoire) ; aspirine HR 1,04 | métformine nulle ; perte de poids = pronostic défavorable | presque rien | antioxydants nuisibles chez fumeurs ; injections chinoises de qualité faible |
| Pancréas | phase 3, gains modestes | rien d'exploitable | cétogène : tendance non significative, cachexie ~45 % | – | gui : nul, HR 1,13 |
| Foie | phase 3 | observationnel (aspirine HR 0,59) | – | – | Huaier ; acide aristolochique cancérogène |
| Estomac | phase 3 | observationnel | – | – | PSK/lentinane : signal ancien |
| Ovaire | phase 3 | observationnel OR 0,87 | – | pilotes | aucune source solide |
| Glioblastome | phase 3 | – | cétogène : ERGO2 négatif | ERGO2 négatif | – |
| Endomètre | – | – | perte de poids : certitude très faible (Cochrane) | – | – |

## 3. Croisement avec le modèle (C-070 à C-082)

- Le modèle cellulaire C2 calibré sur Rothwell (OR 0,76, tous cancers) **échoue sur trois essais aveugles** (JPPP 1,24, ASCEND 1,01, WHS 1,00). La revue inflammation le confirme **de façon indépendante** : l'effet de l'aspirine, s'il existe, est **spécifique du côlon et tardif**, et il est contredit par ASPREE-XT.
- C2 est tous sites, et ne peut pas produire un effet tardif seul (C-082). Il ne peut donc pas tester l'hypothèse que la littérature suggère. Conséquence : toute poursuite sérieuse de la piste aspirine demande un **modèle colorectal**, pas des paramètres en plus dans C2.
- Séparer par cancer est justifié par les données : les effets (aspirine, exercice, jeûne) diffèrent selon le site ou le sous-groupe moléculaire (PIK3CA, Lynch).
- Pour les mécanismes d'« énergie fournie au cancer » : l'hypothèse biologique (glucose, insuline, IGF-1) est plausible, mais les essais de métformine, de régimes cétogènes et de jeûne ne l'ont pas confirmée sur des critères durs. Le seul levier avec effet net est l'exercice.

## 4. Limites

- Résumés seulement ; recherches non exhaustives ; l'agent « conventionnels » n'a pas utilisé ClinicalTrials.gov ni de recherche web ; l'agent « jeûne » n'a pas couvert Longo/Buchinger ni le 5:2 en détail.
- La partie « cible biologique » du fichier conventionnels n'est pas sourcée.
- Plusieurs chiffres sont signalés dans les revues comme tronqués ou à vérifier (par exemple une méta-analyse SGLT2 écartée car invraisemblable). Ne rien citer sans contrôle du texte.
- Associations ou essais, jamais causalité prouvée par ce dépôt. Aucune de ces données n'entre dans le registre des affirmations du modèle.

## 5. Suite possible (décision du propriétaire)

1. Modèle colorectal de l'aspirine avec une source aveugle neuve (CAPP2, ALASCCA, WHS colorectal) : nouvelle piste G-T7, à passer par la règle P0.
2. Contrôle humain des PMID et chiffres clés avant toute citation externe.
3. Reprise de la piste `logage` (GT7-SYNTHESIS §5).
