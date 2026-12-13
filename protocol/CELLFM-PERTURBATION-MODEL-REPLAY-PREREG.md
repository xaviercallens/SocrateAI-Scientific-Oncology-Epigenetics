# Rejeu d'un article récent : le modèle de fondation CellFM prédit-il l'effet d'une perturbation mieux que la moyenne des perturbations d'entraînement ? (2026-12-13)

*Rédigé par un modèle de langage (Claude). Non relu par un humain. Recherche uniquement ; aucune affirmation clinique. Commité avec le script avant le run. Avant ce commit, seuls ont été regardés : les nombres de cellules et de conditions, les étiquettes, les formats de fichier, le code publié par les auteurs et les valeurs publiées par l'article. Aucune valeur d'expression, aucun score de la ligne de base.*

## Objet
Zeng et al., « CellFM: a large-scale foundation model pre-trained on transcriptomics of 100 million human cells », *Nature Communications* 2025;16:4679 (PMID 40393991, [doi 10.1038/s41467-025-59926-5](https://doi.org/10.1038/s41467-025-59926-5)). Identifiants ouverts à la source (PubMed, page de l'éditeur, texte intégral Europe PMC PMC12092794).

Énoncés testés, dans les mots de l'article :
- **R1** (résumé) : « Extensive experiments have shown that CellFM outperforms existing models in cell annotation, perturbation prediction, gene function prediction, and gene-gene relationship capturing. »
- **R2** (Résultats, section « CellFM enables predicting perturbation responses », figure 3b-c) : « CellFM consistently surpassed GEARS with 4.75% and 7% improvement regarding average PCC and MSE values, respectively. » Mesure : « the Pearson correlation metric on the top 20 differentially expressed genes », sur la variation par rapport au contrôle ; jeux Adamson et Norman.

Valeurs publiées (fichier Source Data de l'article, feuilles « fig 3b » et « fig 3c »), copiées dans le script avant le run :

| Modèle | PCC_de Norman | PCC_de Adamson | MSE_de Norman | MSE_de Adamson |
|---|---|---|---|---|
| CellFM + GEARS | 0,653 | 0,786 | 0,196 | 0,158 |
| GEARS | 0,616 | 0,728 | 0,274 | 0,219 |
| scGPT + GEARS | 0,646 | 0,775 | 0,221 | 0,165 |
| scFoundation + GEARS | 0,638 | 0,781 | 0,212 | 0,171 |

L'article ne compare CellFM à **aucune ligne de base simple** (moyenne, « pas de changement », modèle linéaire). Depuis, plusieurs travaux ont montré que la moyenne des perturbations d'entraînement est difficile à battre sur ces jeux (Ahlmann-Eltze et al., Nature Methods 2025, PMID 40759747).

## Question posée
« Surpasse les modèles existants » tient-il encore quand on ajoute le modèle existant le plus simple ? **Le score publié pour CellFM dépasse-t-il celui de la moyenne des perturbations d'entraînement, sur les mêmes données, la même mesure et le même type de découpage ?** L'article n'affirme pas explicitement battre la moyenne ; le test étend son énoncé à une comparaison qu'il n'a pas faite, et ce sera dit dans le résultat.

## Données (publiques, sans compte)
Fichiers GEARS sur Harvard Dataverse, ceux que télécharge le code des auteurs (`tutorials/Perturbation/gears/pertdata.py` du dépôt biomed-AI/CellFM) : Norman `datafile/6154020` (91 205 cellules, 5 045 gènes, 283 conditions hors contrôle : 152 simples, 131 doubles), Adamson `datafile/6154417` (68 603 cellules, 5 060 gènes, 86 conditions simples). Fichiers `perturb_processed.h5ad` épinglés par sha256 dans le script.

## Méthode (fixée)
- **Ligne de base** : pour chaque condition de test, la prédiction est la moyenne non pondérée des profils moyens des conditions d'entraînement (une condition = une voix ; conditions de validation et contrôle exclus). Aucune information sur le gène perturbé.
- **Mesure**, reprise du code des auteurs (`compute_metrics`) : pour chaque condition de test, les 20 premiers gènes de `rank_genes_groups_cov_all` ; **PCC_de** = corrélation de Pearson entre (prédiction − contrôle) et (observé − contrôle) sur ces 20 gènes, 0 si indéfinie ; **MSE_de** = erreur quadratique moyenne entre prédiction et observé sur ces 20 gènes ; moyenne sur les conditions de test. Contrôle = moyenne de toutes les cellules contrôle.
- **Découpage** : portage du découpage « simulation » de GEARS livré avec le code des auteurs (75 % des gènes perturbés à l'entraînement, 75 % des doubles à deux gènes vus à l'entraînement, puis 10 % retirés pour la validation), même générateur aléatoire.
- **Contrôle par le hasard** : la graine exacte des auteurs n'est pas donnée dans l'article (le tutoriel utilise 3, GEARS 1 par défaut). On calcule donc la ligne de base sur **1 000 découpages, graines 1 à 1000**, et on place la valeur publiée dans cette distribution.
- **E1 (principal, PCC_de)** : q = part des 1 000 découpages où la ligne de base a un PCC_de ≥ la valeur publiée pour CellFM + GEARS. Par jeu : **LIGNE DE BASE BATTUE** si q ≤ 0,05 ; **LIGNE DE BASE NON BATTUE** si q ≥ 0,50 ; sinon INDÉCIS. Verdict global : **TIENT** si battue dans les deux jeux ; **NE TIENT PAS** si non battue dans les deux ; sinon **MIXTE**.
- **E2 (secondaire, MSE_de)** : même règle, q = part des découpages où la ligne de base a un MSE_de ≤ la valeur publiée.
- **E0 (descriptif)** : l'arithmétique de l'article (4,75 % et 7 %) se retrouve-t-elle depuis son Source Data ? Mêmes parts q pour GEARS, scGPT + GEARS et scFoundation + GEARS ; valeurs aux graines 1 et 3 ; PCC_de par sous-groupe de test pour Norman.

## Commande
```
python3 -I -B sim/cellfm_perturbation_model_replay.py --selftest
python3 -I -B sim/cellfm_perturbation_model_replay.py --run <dossier des deux h5ad> --out results/cellfm_perturbation_model_replay_20261213_result.json
```
Environnement : numpy, scipy, h5py. CPU, quelques minutes. Un run, une analyse.

## Lecture écrite avant
- **NE TIENT PAS** : sur cette mesure et ces jeux, une prédiction qui ignore le gène perturbé fait au moins aussi bien que la valeur publiée pour le modèle de fondation. Cela ne dit pas que CellFM est mauvais ni que ses représentations sont inutiles ; cela dit que la comparaison publiée ne montre pas un gain sur le modèle le plus simple, et que la mesure récompense le signal commun à toutes les perturbations.
- **TIENT** : l'énoncé résiste à une ligne de base que l'article n'avait pas incluse.
- **MIXTE ou INDÉCIS** : rapporté tel quel, par jeu.

## Limites connues avant le run
- Nous ne faisons pas tourner CellFM (GPU, 800 millions de paramètres) : sa valeur est celle publiée, sur un découpage dont la graine n'est pas connue. D'où la distribution sur 1 000 découpages plutôt qu'une comparaison appariée.
- Le portage du découpage GEARS n'a pas été confronté à une exécution du paquet GEARS.
- Le carnet des auteurs nomme le jeu « norman-1000 » ; si leur version de Norman diffère du fichier Dataverse, la comparaison sur Norman en est affectée.
- La valeur publiée vient d'un seul entraînement par modèle dans la figure 3 ; son incertitude n'est pas connue.
- Deux jeux, une mesure principale ; la tâche de perturbation inverse (figure 3f) et la perturbation chimique ne sont pas rejouées.
