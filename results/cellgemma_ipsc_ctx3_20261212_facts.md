# CellGemma, mélange validé sur trois contextes de contrôle, cellules iPSC humaines : résultat enregistré ÉCHEC (2026-12-12)

*Rédigé le 2026-12-12 par un modèle de langage (Claude). Non relu par un humain. Test enregistré : `protocol/CELLGEMMA-BLEND-IPSC-CTX3-PREREG.md` et l'entrée AMENDMENTS du 2026-12-12 ; script `sim/t4_cellgemma_ipsc_ctx3.py` sha256 `e7330f9f…`. Un run (240 lignes : 80 knockdowns d'évaluation × 3 contextes, 8,6 h sur le T4), une analyse, fichier de résultat sha256 `f3680aab…` lu une fois. Recherche uniquement.*

## Résultat (règle enregistrée, non assouplie)
- **Verdict : ÉCHEC.** 80 knockdowns complets. Gain du mélange à w = 0,2 : **−0,0358**, intervalle à 95 % **[−0,0488 ; −0,0219]** (réussite exigée : au moins +0,0035 avec la borne basse au-dessus de 0). Part de knockdowns à gain positif : 0,25.
- **Un seul contexte, mêmes 80 knockdowns :** −0,0424 [−0,0557 ; −0,0281]. **Trois contextes moins un :** **+0,0066 [+0,0045 ; +0,0088]**, positif pour 80 % des knockdowns.
- **Descriptif, selon le poids :** w 0,1 → −0,0070 ; 0,2 → −0,0358 ; 0,3 → −0,0692 ; 0,5 → −0,1207 ; 0,7 → −0,1518 ; modèle seul (w 1,0) → **−0,1784 [−0,2039 ; −0,1522]**, part positive 0,075.
- **Poids choisi par validation croisée (règle de garde A6) :** 0 dans les deux moitiés, donc gain 0,0000 : la garde n'a fait aucun mal, et n'a rien apporté.
- **Hasard apparié :** une signature de modèle prise pour un autre knockdown donne un gain de −0,0462 (écart-type 0,0007) ; la vraie prédiction (−0,0358) fait mieux, p empirique 0,005. La part du gain reproduite par le hasard est de 129 % ; le drapeau à 50 % ne signifie rien quand le gain est négatif.

## Lecture
- Quatrième test enregistré de suite hors K562 et Jurkat qui échoue avec le même signe : CD4+ (−0,0069), iPSC à un contexte (−0,0093, 150 knockdowns), et maintenant iPSC à trois contextes (−0,0358 à w = 0,2).
- **Ce que trois contextes apportent est réel mais petit** : +0,0066 par rapport à un seul, intervalle au-dessus de zéro, comme l'indice exploratoire de Jurkat (+0,0034). Il ne suffit pas : le modèle seul est loin sous la moyenne observée (−0,178).
- **La garde fonctionne** : choisie sur une moitié de validation, elle ramène le poids à 0 et le gain à 0 ; le mélange non gardé à w = 0,2 est nuisible. Cela soutient la règle « n'utiliser le modèle que là où une validation montre qu'il aide ».
- La prédiction du modèle contient une information propre au knockdown (meilleure que le hasard, p 0,005), comme dans l'essai à un contexte ; cette information ne vaut pas la moyenne observée sur ces cellules.
- Les 80 knockdowns de ce run sont un sous-ensemble de la même cible que le run à un contexte (étiquette de découpage conservée) : ce n'est pas une réplication indépendante.

## Limites
Décodage tronqué à 700 jetons dans 93 % des cas (comme les runs précédents) ; 16 bits sur T4 (fidélité 0,359 contre une référence CPU, réserve connue) ; un décodage par contexte ; 80 knockdowns ; gain du modèle seul mesuré contre la moyenne observée, non contre un autre modèle.

## Suite
La sonde latente (#417) n'a pas démarré : voir la PR du correctif. Après cet échec, le test CD4+ à trois contextes (G2 de `docs/EXPERIENCES-PROPOSEES-2026-12.md`) n'est **pas** recommandé : le poids garde à 0 sur iPSC indique que l'effet à espérer serait nul ou négatif ; G3 (limite de jetons) cherche une cause technique et reste plus utile.
