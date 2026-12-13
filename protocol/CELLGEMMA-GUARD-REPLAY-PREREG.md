# Pré-enregistrement : garde de longueur et choix du décodeur, rejeu de deux runs terminés (CPU, aucun nouveau décodage)

*Rédigé le 2026-12-13 par un modèle de langage (Claude), sur la demande du propriétaire (« oui va » : garde de longueur, décodeur plus proche du type cellulaire, contextes multiples seulement avec la garde). Non relu par un humain. Écrit et commité **avant** toute lecture d'une valeur du rejeu. Script `sim/cellgemma_guard_replay.py` (sha256 donné dans l'entrée AMENDMENTS du jour du run), module `sim/cellgemma_length_guard.py`.*

**Les verdicts enregistrés des tests d'origine ne changent pas** : CD4+ (−0,0069) et iPSC trois contextes (−0,0358) restent des ÉCHECS. Ce rejeu cherche seulement si la garde et un autre décodeur auraient aidé.

## Garde
Un décodage est valide s'il contient au moins 250 gènes distincts du vocabulaire (le nombre que l'analyse garde). Un knockdown dont tous les décodages sont invalides n'est pas prédit : sa signature est la référence (gain 0), il reste dans n. Dans un run futur, un décodage invalide est redécodé au plus deux fois avec une graine dérivée (`redecode_seed`) ; les tentatives sont conservées.

## Données et comparaisons (une analyse, un seul découpage, w comme dans l'essai d'origine)
- **CD4+** : les 450 décodages stockés (150 knockdowns × 3 répétitions), w = 0,1, décodeurs `jurkat` (enregistré), `parse`, `tisch`, `vcc`.
- **iPSC trois contextes** : les 240 décodages stockés, décodeur `vcc`, w = 0,2.
- Règle de réussite, la même que celle des tests de mélange : moyenne ≥ +0,0035 et borne basse de l'intervalle de bootstrap à 95 % au-dessus de 0 (même amorce et même nombre de tirages que le test d'origine).
- **P1 (principal CD4+)** : gain avec garde moins gain sans garde, décodeur `jurkat`, par knockdown, 150 knockdowns.
- **P2 (secondaire, nommé d'avance)** : gain `parse` avec garde moins gain `jurkat` avec garde. `parse` est le seul décodeur désigné d'avance (cellules immunitaires primaires) ; `tisch` et `vcc` sont rapportés à titre descriptif et ne peuvent pas être présentés comme des réussites.
- **P3 (principal iPSC)** : gain avec garde moins gain sans garde, trois contextes, 80 knockdowns.
- Aucun P ne modifie un verdict enregistré. Un P qui échoue est rapporté tel quel. Les trois comparaisons principales sont lues sans correction de multiplicité et présentées comme trois essais ; un seul PASS isolé est un indice, pas une confirmation.
- Ce qui n'est pas testé : un redécodage réel (GPU) ; il ne sera proposé que si P1 passe.

## Ce qui peut mal tourner
- Un décodeur dont la liste de gènes diffère de celle de `jurkat` change la vérité observée : les gains ne sont comparés que par knockdown, avec la même référence interne du décodeur ; la différence entre décodeurs reste difficile à interpréter.
- La garde peut améliorer un gain parce qu'elle remplace de mauvaises signatures par la référence (gain 0), pas parce que les décodages valides sont meilleurs ; le nombre de knockdowns à décodages tous invalides est rapporté avec le résultat.
