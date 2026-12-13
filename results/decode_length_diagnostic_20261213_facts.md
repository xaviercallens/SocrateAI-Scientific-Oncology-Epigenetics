# G3 : la limite de 700 jetons ne coupe pas la liste ; la vraie cause technique est l'arrêt précoce du décodage dans CD4+ (2026-12-13)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. **Descriptif, exploratoire, CPU seulement : aucun décodage nouveau, aucune donnée observée lue, aucun verdict.** Script `sim/decode_length_diagnostic.py` (sha256 `86ec35b9…`), journal `results/decode_length_diagnostic_20261213_log.txt`, lignes brutes des cinq runs terminés sur la VM T4.*

## Ce que G3 demandait
« 93 % des décodages touchent la limite de 700 jetons : la limite nuit-elle ? » Le plan de `docs/EXPERIENCES-PROPOSEES-2026-12.md` doublait la limite sur 60 gènes Jurkat (environ 5 h de GPU).

## Résultat : la limite n'est pas contraignante
Le décodage écrit une liste de gènes signés (`+GENE -GENE …`) ; l'analyse n'en garde que les **250 premiers** gènes distincts (`KEEP = 250`). À environ **2,0 à 2,1 jetons par gène**, 700 jetons donnent environ **330 à 347 gènes distincts**, soit plus que ce que l'analyse utilise :

| Run | Décodages | Touchent 700 jetons | Gènes distincts, médiane (p10 ; min) | Part avec ≥ 250 gènes |
|---|---|---|---|---|
| K562 (blend) | 450 | 0,960 | 347 (340 ; 161) | **0,993** |
| Jurkat (contexte) | 456 | 0,919 | 347 (333 ; 157) | **0,987** |
| iPSC, un contexte | 450 | 0,971 | 333 (318 ; 38) | 0,971 |
| iPSC, trois contextes | 240 | 0,954 | 331 (316 ; 26) | 0,963 |
| **CD4+ primaires** | 450 | **0,576** | **343 (10 ; 1)** | **0,578** |

« Toucher la limite » veut donc dire « avoir écrit plus de gènes que nécessaire », pas « avoir été coupé ». **Doubler la limite ne changerait pas les 250 gènes gardés** ; le test G3 tel que proposé ne vaut pas 5 h de GPU. Il est retiré au profit de ce qui suit.

## La cause technique trouvée : arrêt précoce dans CD4+
- Dans le run CD4+, **190 décodages sur 450 (42 %)** s'arrêtent avant 250 gènes, **132 avec moins de 50 gènes**. Les durées les plus fréquentes sont 21 jetons (30 décodages), 5, 23, 13, 7 jetons : le modèle émet la fin de séquence après quelques gènes (exemples : `+ARMH1` ; `+SLC36A1 +PLBD2`).
- **110 des 150 knockdowns** ont au moins un décodage court. Tous sont au contexte c0 (le seul contexte de ce run) ; trois répétitions par knockdown.
- Dans les quatre autres runs, la part de décodages courts est de **0,7 % à 4 %**.
- Pour un décodage court, la « prédiction du modèle » de ce knockdown repose sur une poignée de gènes, et le mélange à poids 0,1 y ajoute presque rien ou du bruit. **Hypothèse (non testée)** : cela contribue à l'échec enregistré du CD4+ (−0,0069) et au faible contenu du modèle seul (−0,0587). Ce n'est pas démontré : le gain par knockdown n'est pas stocké dans le fichier de résultat, et l'échec existe aussi pour iPSC où les décodages sont longs (−0,0093).

## Lecture et limites
- Cela **ne change aucun verdict enregistré** : les tests CD4+ et iPSC restent des ÉCHECS.
- Corrélation seulement : on ne sait pas encore pourquoi CD4+ s'arrête tôt (invite de contexte différente, décodeur « jurkat » appliqué à des cellules primaires, température). Les cinq runs n'ont pas le même décodeur ni la même invite.
- Les gènes comptés sont ceux écrits, pas filtrés par le vocabulaire de l'analyse : le nombre de gènes gardés peut être un peu plus bas.

## Suite proposée (brouillon : `docs/G3-ARRET-PRECOCE-BROUILLON-2026-12.md`)
1. **CPU, d'abord et gratuit** : recalculer le gain CD4+ par knockdown en séparant décodages courts et longs (règle écrite avant).
2. **GPU, seulement si 1 est positif** : redécoder les décodages courts avec fin de séquence interdite jusqu'à un minimum de jetons, même graine.
