# Propositions : améliorer les quatre modèles et réutiliser les anciens tests

*23 novembre 2026. Propositions, pas des résultats : rien ici n'a été lancé. Rédigé par un modèle
de langage (Claude) à la demande de Xavier Callens ; non relu par une personne. Aucune affirmation
clinique ou thérapeutique.*

Seuls des **effectifs** ont été comptés pour estimer la puissance : personnes avec peu de
lymphocytes dans NHANES, taille des bras dans I-SPY2. **Aucun décès, aucune réponse ni aucune
survie n'a été lu.** Chaque proposition retenue passera par la procédure habituelle :
pré-enregistrement poussé seul, script avec `--selftest`, audit indépendant, amendement avant le
lancement, une seule exécution.

## 1. D'où l'on part

| Modèle | Ce qui est gardé | Ce qui manque |
|---|---|---|
| M (cellules, `kal`) | trois nombres pour la mort par cancer ; tabac sur la croissance du clone ; croissance par organe (E24-b) | g est **ajusté** (0,088 par an), alors qu'E22 l'a **mesuré** sur des clones du sang (4 à 7 % par an) ; l'effet d'entrée et la fragilité d'E15 ne sont pas dans le moteur |
| R (réseau, `res`) | marge immunitaire Γ venue des greffés ; ordre de réponse à l'immunothérapie ; lien « en queue » des lymphocytes (survit) | E n'est jamais mesuré ; la topologie n'a pas été testée sur la survie ; l'immunothérapie n'a été vue que dans un essai sans groupe témoin |
| S et D (`xav`) | S et M s'accordent hors échantillon (E26) ; D ne réclame rien | D n'a jamais été lancé avec R dans la chaîne sur des données réelles |
| Niveau (`lia`) | va dans le bon sens, ne dépasse jamais | testé seulement sur une dérive simulée |

**Leçon des derniers tests.** Depuis E24, six tests se sont arrêtés en tout ou en partie sur une porte de
puissance ou un témoin : E24, E28, E29, E33, E34, et la topologie d'E39. L'amélioration de
procédure la plus utile est donc la première de la liste ci-dessous.

## 2. Amélioration de la procédure

**P0. Une étude de puissance avant d'écrire le pré-enregistrement.** On simule le plan sur les
effectifs réels (les variables d'exposition seulement, jamais l'issue). On n'enregistre le test
que si la puissance atteint 0,80 pour une taille d'effet tirée d'une source extérieure. Sinon, on
change de plan ou de données *avant* d'enregistrer. E39 l'a fait en partie (son aperçu annonçait
l'échec) ; il faut le rendre systématique et l'écrire dans `protocol/`.

## 3. Anciens tests à réutiliser, classés

| Rang | Test proposé | Modèles | Anciens tests réutilisés | Données déjà sur le disque | Ce que diraient les verdicts |
|---|---|---|---|---|---|
| 1 | **E41. Immunothérapie dans un essai randomisé.** Les tumeurs riches en lymphocytes T gagnent-elles plus au pembrolizumab que les autres ? | R (étage thérapie), S | E40 (même signature T-effecteur, même ordre), E32 (même essai, même chaîne de lecture) | I-SPY2 : 69 patientes pembrolizumab et 179 témoins paclitaxel, toutes HER2− ; expression des gènes avant traitement | Une interaction confirmée sépare enfin « marqueur de réponse au traitement » et « marqueur de pronostic », ce qu'E40 ne pouvait pas faire. Réfutée, l'étage thérapie de R perd son seul appui. |
| 2 | **E42. La queue basse des lymphocytes.** La lymphopénie va-t-elle avec plus de décès par cancer (réponse connue : Warny 2020), et seulement par cancer ? | R (étage population), S | E37 (même numération), E27 (méthode « propre au cancer ou partagé »), E38 (lien en queue) | NHANES : 67 102 numérations, dont 853 sous 1,0 × 10⁹/L (enfants compris : moins chez les adultes) | Teste directement le seul lien de R qui survit, avec une prédiction chiffrée. **Risque :** peu de décès dans la queue, la porte de puissance peut échouer ; P0 le dira d'abord. Le seuil exact de Warny reste à vérifier dans l'article. |
| 3 | **E43. M avec la croissance mesurée.** Si l'on fixe g à la valeur mesurée sur les clones du sang (E22) au lieu de l'ajuster, M reste-t-il calibré sur 2005–2014 ? | M, D | E17 et E21 (rétro-test), E22 (g mesuré) | tout est déjà là | Un pont entre biologie mesurée et modèle. Si M tient, un paramètre libre devient une mesure. S'il ne tient pas, D dira ce qui compense (r ou ρ). |
| 4 | **E44. E mesuré par la méthylation.** La part de lymphocytes T CD8 estimée par la méthylation, prise comme E, se comporte-t-elle comme R le prédit (effet petit, borné par Γ) ? | R, D | E5 et E11 (mêmes biomarqueurs ; E11 n'a vu aucun apport de l'ensemble), E38 (Γ) | NHANES 1999–2002 : estimations CD8TPP, CD4TPP, NK et B dans le fichier de méthylation | R prédit un effet petit : le test peut surtout le **réfuter** (effet trop grand) ou rester compatible. C'est un test faible, à n'écrire que si P0 montre qu'il peut réfuter. |
| 5 | **E45. La chaîne entière M → R → D sur données réelles.** On reprend E26, avec R dans le décalage et E venu d'E42 ou d'E44. D réclame-t-il encore quelque chose ? | M, R, D, lia | E26 (même découpage, mêmes vagues) | tout est déjà là | Utile seulement si E42 ou E44 garde un E mesuré ; sinon R vaut 1 partout et rien ne change. |
| 6 | **E46. La topologie avec un plan assez puissant.** Même question qu'E39, nouveau plan choisi par P0 : toutes les images d'une patiente regroupées, d'autres types de cellules, ou une autre statistique de β₁. | R (étage tissu) | E39 (outil, témoins, données METABRIC et Bâle), D2 (spécificité de H₁) | METABRIC et Bâle | Seule voie pour savoir si les nombres de Betti disent quelque chose de la survie. Ce n'est pas une retouche d'E39 : nouveau plan, nouveau pré-enregistrement. |

Écartés pour l'instant :
- **Sensibilité immunitaire par organe contre croissance par organe** (E24-b × E38) : sept organes
  seulement, aucune puissance.
- **VIH ou hépatites dans NHANES** comme déficit immunitaire : trop peu de décès par cancer
  chez les personnes concernées.

## 4. Améliorations sans nouvelles données

1. **Lean : vérifier l'arithmétique des verdicts d'E33 à E40.** On étend
   `program/VERDICTS.psv` et on régénère `lean/VerdictArithmetic.lean`. Coût faible, et les
   verdicts récents gagnent le même niveau de contrôle que les anciens.
2. **Paquet, M :** ajouter l'effet d'entrée et la fragilité d'E15 au moteur, pour que
   `kal.reference()` reproduise l'ajustement publié. Il existe une réponse connue à retrouver : le
   journal d'E21.
3. **Paquet, R :**
   - propager l'intervalle de Γ jusqu'aux prédictions ;
   - inscrire au registre les sensibilités s_k organe par organe (tableaux des greffés), avec le
     statut « non testé » ;
   - montrer dans la démonstration ce que change l'hypothèse E_d = 0 contre E_d = 0,5.
4. **Paquet, S :** donner à S le terme de R comme décalage fixe. S et D partiraient alors de la
   même information immunitaire, et la comparaison d'E26 resterait équitable.
5. **Registre :** relier chaque entrée d'`immunity.json` à sa ligne de `VERDICTS.psv`, pour que
   Lean vérifie aussi les nombres du registre de R.

## 5. Ordre recommandé

1. Faire P0 et l'amélioration 1 (Lean), qui ne demandent aucune donnée nouvelle.
2. Lancer **E41 (I-SPY2)** et **E42 (lymphopénie)**. Ce sont les deux seuls tests où R fait une
   prédiction qui peut échouer de façon visible, avec des données déjà sur le disque.
3. Lancer **E43** si l'on veut renforcer M plutôt que R.
4. Garder E44, E45 et E46 pour plus tard, quand un E mesuré ou un meilleur plan existera.

## 6. Suite donnée (23 novembre 2026)

- **P0** est adoptée (`protocol/POWER-PREFLIGHT.md`). La vérification Lean des verdicts couvre
  maintenant E33 à E40 (51 comparaisons, affirmation A-009).
- **E41 (I-SPY2) n'est pas enregistré, sur décision du propriétaire.** L'étude de puissance P0 donne
  0,495 pour l'interaction bras × signature T-effecteur (69 patientes sous pembrolizumab, 179
  témoins, rapport des rapports de cotes de 2,0 par écart-type), et les huit lignes secondaires sont
  aussi sous 0,80. Un lancement n'aurait vérifié que les réponses connues, et il aurait lu une fois
  pour toutes la réponse contre la signature dans ces données. La pré-inscription et le script
  restent prêts, hors du dépôt. Une cohorte randomisée plus grande rendrait la question testable
  (puissance 0,80 vers un rapport de 3,0).
- **E42 (lymphopénie)** passe P0 (P1 0,91 ; P2 0,86 ; P3 0,59, sous sa porte) et suit la procédure.
