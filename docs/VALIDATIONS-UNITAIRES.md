# Validations unitaires du modèle général sur la biologie normale (hors cancer)

*Rédigé le 29 novembre 2026 par un modèle de langage, non relu par une personne. Aucune affirmation clinique.*

**Idée.** Un modèle de cancer assemble des mécanismes (initiation, croissance d'un clone, élimination, dérive épigénétique, renouvellement du tissu). Avant de les assembler pour un cancer, chacun est testé sur un tissu sain où il est observable, comme un test unitaire : l'observable, les données, la prédiction, une règle et le résultat qui réfute, écrits avant de lire les données (`results/unitval_plan.md`). Le registre est `layers/unit_validation/UNITS.json` ; la porte d'intégration `layers/unit_validation/GATE.md` dit, pour chaque mécanisme : testé et passé, testé et en échec, non concluant, ou non testé.

**Premier tour (29 novembre 2026).**

| Test | Organe | Question | Résultat |
|---|---|---|---|
| U0 | sang | la croissance mesurée des clones du sang remplace-t-elle celle ajustée sur les décès par cancer ? | non (C-042, C-068) |
| U2 | sang | l'équation de croissance d'un clone reproduit-elle la fréquence de l'hématopoïèse clonale selon l'âge ? | la forme oui, le paramètre non : il faut 0,10 à 0,40 par an, pas les 0,03 à 0,08 mesurés à un âge avancé (C-091) |
| U7 | côlon | la croissance ajustée du modèle colorectal est-elle de l'ordre de la fission mesurée des cryptes mutées ? | limite : même ordre de grandeur (0,02 à 0,14 par an), dix fois la crypte normale (C-092) |
| U1 | plusieurs | les mutations s'accumulent-elles à vitesse constante dans les cellules saines ? | linéaire dans 11 groupes de tissus ; deux études sur cellules différenciées ajustent une exponentielle : contredit, faiblement (X-017) |

| U2b | sang | une croissance rapide tôt puis lente tard prédit-elle les fréquences avant 60 ans d'une autre cohorte (UK Biobank, 360 000 personnes) ? | oui, et la croissance constante échoue ; mais résultat fragile : limite à l'âge de bascule 50, net à 40, échec à 60 (C-093) |

**Lecture.** La croissance d'un clone ne peut pas être une constante égale à la mesure faite à un âge avancé : elle semble plus rapide tôt et plus lente tard (les sources le disent elles-mêmes). C'est le premier mécanisme à réécrire avant un cas d'usage cancer. Conversion et délai n'ont pas d'observable en tissu sain : ils restent non testés hors cancer.

**Limites.** Données extraites par des agents, non relues ; chiffres connus dans leurs grandes lignes avant le test (lecture de cohérence, pas test à l'aveugle) ; la cohorte principale de U2 n'a pas de tranche avant 60 ans ; une seule classe de clones.

**Suite.** Tests U3 à U9 spécifiés (épithéliums normaux, dérive épigénétique, vieillissement immunitaire, cellules souches par organe, inflammation) : sources recensées sans lire les valeurs (`results/unitval_design_screen.md`), règles à figer.

## Série 3 (29 novembre 2026) : tests U3, U4, U5, U6, U9

Règles figées avant la collecte (`results/unitval_round3_plan.md`). Lecture non aveugle, valeurs extraites par des agents, non vérifiées par une personne.

| Test | Question | Résultat |
|---|---|---|
| U3 | La part de tissu muté croît-elle avec l'âge comme des clones en expansion plutôt que par simple accumulation ? | non tranché : seul l'endomètre a quatre tranches d'âge, et les deux formes décrivent les données |
| U4 | La méthylation des cibles Polycomb augmente-t-elle avec l'âge dans les tissus sains ? | hausse rapportée par 8 groupes indépendants ; contredit à la lettre de la règle par deux cas marginaux (gonades, enfants) |
| U5 | Le réservoir de lymphocytes T naïfs baisse-t-il de façon monotone avec l'âge ? | baisse d'ensemble confirmée (CD8 à 40 %, CD4 à 78 % de la valeur jeune), mais pas strictement monotone pour les CD4 : échec selon la règle |
| U6 | Les nombres de cellules souches du tableau de risque intrinsèque concordent-ils avec des mesures indépendantes ? | côlon cohérent (facteur 2,8) ; sang en désaccord d'un facteur 1 350 environ : échec |
| U9 | La protéine C-réactive augmente-t-elle avec l'âge chez les personnes en bonne santé ? | non tranché : les tableaux de référence n'ont pas pu être obtenus |

**Bilan.** Aucun mécanisme de la couche 1 n'a le statut « testé et réussi ». Les formes et les directions sont le plus souvent retrouvées ; ce sont les valeurs numériques et les règles strictes qui échouent. Ce n'est pas un résultat sur le cancer et cela ne donne aucun conseil.

## Réplication de U2b sur une deuxième cohorte (U2c, 29 novembre 2026)

Règle figée avant la recherche. Aucune cohorte de population générale hors UK Biobank ne donne de chiffres par tranche d'âge des deux côtés de 60 ans ; la règle retient donc la plus grande cohorte de patients (24 146 patients atteints de cancers solides). **Résultat : non répliqué.** La croissance dépendante de l'âge prédit trop peu de clones avant 50 ans (et beaucoup trop peu avant 40 ans) ; la croissance constante fait pire. Six des sept autres cohortes lues à titre de sensibilité échouent dans le même sens. Le calcul inverse de la UK Biobank a été refait par la machine à partir du tableau source et concorde (ce n'est pas une vérification humaine). U2b passe donc de « réussi, fragile » à « non tranché ».

## U9b : protéine C-réactive par âge dans NHANES 2005-2010 (29 novembre 2026)

Règle figée avant la lecture des fichiers (13 886 adultes). **Résultat : contredit.** La médiane double avec l'âge chez les hommes (0,9 à 1,9 mg/L) mais ne monte pas chez les femmes (1,8 mg/L à 20-29 ans comme à 80 ans et plus). Dans chaque tranche, l'écart entre personnes (facteur 4,5 à 6) dépasse l'effet de l'âge. Un terme d'inflammation qui croîtrait simplement avec l'âge pour les deux sexes n'est donc pas soutenu ; le poids et les hormones pèsent davantage. Coupe transversale, sans exclusion des maladies chroniques.
