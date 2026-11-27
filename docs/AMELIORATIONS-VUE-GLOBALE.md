# Améliorations proposées, avec la vue d'ensemble (E1–E50, piste traitements G-T1 à G-T7)

Rédigé le 2026-11-27 par un modèle de langage, non relu par un humain. Ce sont des propositions, pas des résultats.
Aucune affirmation clinique, aucun conseil de traitement. Chaque proposition demande une décision du propriétaire.

## 1. Ce que la vue d'ensemble montre

1. **Le modèle cellulaire C2 décrit bien l'incidence en fonction de l'âge et de l'exposition en cours**, mais pas ce qui
   se passe *après un changement d'exposition* : arrêt du tabac (C-069), aspirine (C-070). Dix extensions simples ont
   échoué ou ne sont que descriptives (C-071, C-072).
2. **La limite vient surtout des données, pas des calculs.** NHANES donne la mort par cancer tous sites confondus, la
   cause principale seulement, et peu de décès (environ 1 050 attendus sur 31 275 adultes). Les courbes publiées
   portent sur le poumon ou sur des essais d'aspirine. On compare donc des objets différents.
3. **Les cibles « tenues à l'écart » de G-T7 sont peu nombreuses et fragiles** : trois nombres, dont deux avec une
   tolérance de ± 30 % choisie par nous, lus au niveau du résumé des articles seulement.
4. **La forme des mécanismes a été choisie après avoir vu les échecs précédents.** La valeur des paramètres est
   aveugle, pas le choix de la famille. C'est dit dans les journaux, mais cela affaiblit toute réussite.
5. **La méthode fonctionne** : préflight P0, pré-enregistrement, auto-tests, critique indépendante, registre. Elle a
   évité au moins trois faux succès (seuil E47, cible G-T2 inatteignable, logage « réussi » mais descriptif).

## 2. Améliorations scientifiques (par ordre de priorité)

| # | Proposition | Pourquoi | Coût | Risque principal |
|---|---|---|---|---|
| S1 | **Lire les textes complets** des trois articles-cibles (PMID 32603182, 23764305, 22440946) et remplacer la tolérance ± 30 % par les intervalles publiés ; noter le site (poumon) et la population | Les cibles actuelles viennent des résumés | faible | les intervalles publiés peuvent être plus larges et rendre le test non informatif |
| S2 | **Modèle par site** : ajuster C2 au poumon seul avec des données qui donnent le site (SEER, ou cohorte avec gouvernance propre) | Supprime la dilution « tous cancers » qui brouille G-T2 et le test logage | moyen à fort (accès aux données) | accès, licence |
| S3 | **Séparer incidence et mortalité** : ajouter un module explicite « temps entre cancer et décès » (survie par stade), au lieu du délai fixe de 5 ans | L'effet aspirine sur la mort (0,63) contre l'incidence (0,76) et la dépendance à la fenêtre montrent que le délai fixe est le maillon faible | moyen | paramètres en plus : exiger des données de survie externes, pas un ajustement libre |
| S4 | **Tester logage contre une donnée vraiment neuve** : cycles NHANES 2015–2018 avec mortalité liée, ou une cohorte publiée par âge à l'arrêt non encore lue | L'échantillon 1999–2014 a déjà été vu (E17 S7) | faible à moyen | peu de décès dans les cycles récents : passer par P0 |
| S5 | **Donner une base cellulaire à logage** : chercher quel processus donne une décroissance en (A/T)^β (par exemple compétition clonale dépendant de l'âge) et la tester sur des données de clones (les jeux déjà utilisés pour g mesuré, E47) | Aujourd'hui c'est une courbe, pas un mécanisme | moyen | sur-interprétation : garder le rival « relaxation à taux constant » |
| S6 | **Débloquer G-T4 et G-T5** : suivis longs ATBC/CARET et variables d'exposition | Seul test « négatif » disponible (un traitement qui augmente le risque) | faible (lecture) | textes complets non accessibles |

## 3. Améliorations de méthode

1. **Geler aussi la famille, pas seulement les paramètres.** Avant chaque tour : déposer (commit) la liste des formes
   candidates *avant* tout calcul côté modèle des quantités tenues à l'écart. Ajouter au flux de travail une étape
   « dépôt du plan » et interdire les calculs d'essai non sauvegardés (cause de la contamination de logage).
2. **Plus de cibles tenues à l'écart, et de nature différente** : au moins une cible par exposition qui ne vienne pas
   des mêmes essais que la calibration (aujourd'hui l'aspirine calibre et teste sur les mêmes essais).
3. **Rival obligatoire dans le code.** La règle de passage exige un rival à un nombre ; au tour 3 il n'a pas toujours
   été exécuté. Le juge mécanique du flux doit refuser un résultat sans la ligne du rival.
4. **Auto-tests avec faute plantée automatique.** Le critique a trouvé des auto-tests qui passent même quand on
   déplace un paramètre clé. Ajouter un script commun qui modifie une constante et vérifie que l'auto-test échoue.
5. **Analyse de sensibilité standard** (fenêtre, délai, âge de début) imprimée dans chaque journal, avec la règle :
   un résultat qui change de côté dans la plage déclarée est « fragile ».
6. **Relecture humaine.** Aucun script ni journal n'a été relu ligne à ligne par une personne. Proposer une relecture
   ciblée de trois pièces : `sim/cell_level_model.py`, `sim/cell_fast_fit.py`, `sim/check_ledger.py`.

## 4. Améliorations techniques

1. **Tester `sim/run_resilient.sh`** (jamais exécuté) ou le retirer ; en attendant, les longs calculs sont lancés en
   arrière-plan avec point de reprise (`sim/checkpoint.py`), ce qui suffit pour reprendre.
2. **Un seul module pour les cibles publiées** (`sim/targets.py`) : aujourd'hui chaque script `gt7_*.py` recopie les
   valeurs et les intervalles. Une seule source évite les écarts.
3. **Un seul simulateur de mondes** : `e47_threshold_preflight.simulate`, `gt2_power_preflight.simulate` et
   `logage_preflight.simulate_alt` font presque la même chose.
4. **Intégration continue légère** : une commande qui lance tous les `--selftest` rapides et `check_ledger.py`.
5. **Empreintes des données** vérifiées au début de chaque script qui lit NHANES.

## 5. Ce qu'il vaut mieux ne pas faire

- Ajouter des paramètres à C2 jusqu'à ce que les courbes passent : dix essais montrent que cela mène à des
  descriptions non identifiables.
- Présenter logage comme un mécanisme, ou en tirer un conseil sur l'arrêt du tabac ou l'aspirine.
- Relancer un test sur un échantillon déjà vu en le présentant comme une confirmation.

## 6. Ordre conseillé

S1 (lecture des textes) → méthode 1 à 3 (gel de la famille, rival obligatoire) → S4 ou S2 selon l'accès aux données →
S3 (module de survie). 
**Résultat du préflight logage (C-073) :** sur NHANES 1999–2014, puissance 0,70 (barre 0,80), erreur de type I 0,03.
Le test n'est donc **pas enregistrable** sur cet échantillon, et l'effet de l'âge à l'arrêt y est invisible. Cela
renforce S2 (données par site) et S4 (échantillon neuf, avec plus de décès) ; un nouveau plan devra repasser par P0.
