# Garde de longueur et décodeurs, rejeu de CD4+ et iPSC (2026-12-13) : la garde ne change presque rien ; les autres décodeurs n'ont pas pu être évalués

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. Règles écrites et commitées avant le run : `protocol/CELLGEMMA-GUARD-REPLAY-PREREG.md` et l'entrée AMENDMENTS du 2026-12-13 ; scripts `sim/cellgemma_guard_replay.py` (`ce947fe8…`) et `sim/cellgemma_length_guard.py`. Rejeu sur CPU des décodages stockés, aucun nouveau décodage, une analyse par jeu. Les verdicts d'origine (CD4+ −0,0069, iPSC trois contextes −0,0358) restent des ÉCHECS.*

## Résultats (règle enregistrée : moyenne ≥ +0,0035 et borne basse > 0)
| Comparaison | Résultat | Verdict |
|---|---|---|
| **P1** CD4+, garde moins sans garde (décodeur `jurkat`, w 0,1, 150 knockdowns) | **−0,0006** [−0,0021 ; +0,0009] | ÉCHEC |
| Gain CD4+ sans garde / avec garde | −0,0069 / **−0,0075** [−0,0112 ; −0,0037] | descriptif |
| **P3** iPSC trois contextes, garde moins sans garde (w 0,2, 80 knockdowns) | **+0,0014** [−0,0003 ; +0,0047] | ÉCHEC |
| Gain iPSC sans garde / avec garde | −0,0358 / −0,0344 [−0,0470 ; −0,0205] | descriptif |
| **P2** décodeur `parse` (nommé d'avance), `tisch`, `vcc` | **non évalué** : erreur `KeyError` (gène `OR4F5`, `OR4F29`) | sans résultat |

## Lecture
- **La garde ne sauve pas le CD4+.** Écarter les décodages courts laisse le gain à −0,0075 : dans 22 knockdowns sur 150 tous les décodages sont invalides (signature remplacée par la référence), et la part de décodages valides est de 0,578. L'hypothèse « l'arrêt précoce explique l'échec du CD4+ » est donc **non soutenue** ; le diagnostic de longueur reste vrai (42 % de décodages courts), mais ce n'est pas la cause principale de l'échec. Le modèle seul est mauvais aussi sur les décodages longs.
- **iPSC :** la garde déplace le gain de +0,0014 (intervalle compatible avec 0). Un décodage invalide seulement dans 9 lignes sur 240, un knockdown à contextes tous invalides : le résultat était attendu petit. Les contextes multiples **avec** la garde restent à −0,0344 : le gain de +0,0066 de « trois contextes moins un » ne rattrape pas le modèle seul (−0,178).
- **Décodeurs :** la comparaison des décodeurs n'a pas pu être faite. Les trois autres décodeurs n'ont pas dans leur table `mean_delta_global` tous les gènes de la liste des cellules de contrôle CD4+ (liste de gènes du décodeur `jurkat`). Je n'ai pas corrigé après coup : c'est une erreur de mon script avant toute valeur lue pour ces décodeurs, mais la règle dit une analyse. **Proposition** : une entrée AMENDMENTS qui restreint les gènes à l'intersection des décodeurs, puis une seconde analyse, nommée comme telle.
- **Ce qu'on garde :** la garde est peu coûteuse et protège les futurs tests (elle ne nuit pas : −0,0006 et +0,0014, tous deux dans le bruit), mais elle n'est pas une amélioration mesurée. On ne la présente pas comme telle.

## Limites
Un seul découpage ; trois comparaisons principales sans correction de multiplicité ; la garde remplace des signatures par la référence plutôt que de les redécoder (le redécodage GPU n'a pas été fait : P1 n'a pas passé) ; pas de réplication indépendante.
