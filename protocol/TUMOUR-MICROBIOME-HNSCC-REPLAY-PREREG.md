# Rejeu d'un article récent sur le microbiome tumoral : bactéries intratumorales et chimiokines des neutrophiles dans le cancer ORL (2026-12-13)

*Rédigé par un modèle de langage (Claude), dans le cadre d'une série de rejeux demandée par le propriétaire. Non relu par un humain. Recherche uniquement ; aucune affirmation clinique, aucun conseil médical. Commité avec le script avant le run : aucune valeur d'expression n'a été lue avant ce commit (seuls les noms d'échantillons, le nombre de lignes et le format des fichiers ont été regardés).*

## Objet
Silver et al., *Nature Cancer* 2026;7(1):80-97 (PMID 41482523, PMCID PMC12823012, doi 10.1038/s43018-025-01067-1) : « Intratumoral bacteria are immunosuppressive and promote immunotherapy resistance in head and neck squamous cell carcinoma ».

Données publiques GEO **GSE307471** (33 échantillons, publique depuis le 2025-09-09) : deux tableaux de TPM (kallisto), sans connexion.
- `GSE307471_Human_Bacteria_RNAseq.xlsx` : 26 841 gènes, 24 échantillons = 4 lignées ORL humaines (FaDu, OQ01, PCI-15B, SCC-25) × 3 conditions (témoin, *Fusobacterium nucleatum*, *Prevotella scopos*, 4 h, MOI 200) × 2 réplicats. sha256 `b0ec6db4…5039f`.
- `GSE307471_Mouse_Bacteria_RNAseq.xlsx` : 23 952 gènes, 9 échantillons = lignée murine MOC1 × 3 conditions × 3 réplicats. sha256 `881e711f…30e2`.

Les deux sha256 complets sont épinglés dans le script.

**Ce qui n'est pas rejouable** : la partie clinique (la charge bactérienne totale prédit la réponse à l'immunothérapie, essai CIAO et cohortes de validation) repose sur des données à accès contrôlé (EGA) ; les corrélations avec les tumeurs TCGA, la qPCR avec bactéries tuées par la chaleur et les expériences chez la souris ne sont pas dans GEO. **Le rejeu porte donc sur le maillon mécanistique in vitro, pas sur l'énoncé du titre.**

## Énoncés testés (mots de l'article)
- **R1** (Résultats, figure 4j) : « We found that bacteria-induced gene expression changes were conserved between the two different bacteria ».
- **R2** (Résultats, même paragraphe, figure 4k) : les chimioattractants des neutrophiles et des cellules myéloïdes, « including CSF2/3, CXCL1/2/3, CXCL8, IL1A/B and TNF », « were also among the most highly induced genes following in vitro bacterial exposure ».
- **R3** (Résultats, figure étendue 6k,l) : « Proneutrophilic chemokines were induced by the infection of MOC1 cells with either Fusobacterium or Prevotella, strongly mirroring the infection of human cell lines ».

## Définitions (fixées)
- Valeur : L = log2(TPM + 1).
- Changement par lignée et par bactérie : moyenne de L des réplicats infectés moins moyenne de L des réplicats témoins (définition des Méthodes de l'article). Changement humain par bactérie : moyenne des 4 lignées. Changement global D : moyenne des deux bactéries (comme l'article pour la figure 4k).
- Gène « exprimé » : TPM moyen ≥ 1 dans au moins une condition (lignée × traitement).
- Lignes du tableau avec une valeur manquante ou non numérique, ou un nom de gène répété : écartées et comptées.
- Panel humain (9 gènes, liste de l'article) : CSF2, CSF3, CXCL1, CXCL2, CXCL3, CXCL8, IL1A, IL1B, TNF. Panel murin (8 gènes, mêmes symboles ; CXCL8 n'a pas d'équivalent chez la souris) : Csf2, Csf3, Cxcl1, Cxcl2, Cxcl3, Il1a, Il1b, Tnf.

## Règles de décision
### R1 : corrélation à témoin séparé
Problème connu : les deux changements (Fusobacterium et Prevotella) sont calculés contre **le même témoin** ; le bruit du témoin entre dans les deux et crée une corrélation positive même sans réponse commune (l'auto-test du script le montre : r > 0,2 sans aucun effet commun). La corrélation « comme dans l'article » est donc rapportée, mais **ne décide pas**.

Statistique qui décide : pour chaque lignée, le changement Fusobacterium est calculé contre un réplicat témoin et le changement Prevotella contre l'autre (les deux affectations, moyenne des deux r) ; r de Pearson sur les gènes exprimés, sur les changements moyennés entre les 4 lignées, et lignée par lignée.
- **CONFIRMÉ** : r à témoin séparé ≥ 0,50 **et** r ≥ 0,20 dans au moins 3 lignées sur 4.
- **PARTIEL** : r à témoin séparé ≥ 0,20 sans remplir la condition ci-dessus.
- **NON CONFIRMÉ** : r < 0,20.

### R2 : panels aléatoires appariés sur l'expression
- Statistique : moyenne de D sur les 9 gènes du panel (un gène du panel non exprimé reste dans le panel, avec son changement réel).
- Contrôle : **10 000 panels aléatoires** de 9 gènes, appariés gène à gène sur le décile d'expression moyenne **dans les témoins seulement** (pour ne pas apparier sur l'effet mesuré), tirés parmi les gènes exprimés hors panel ; graine 20261213.
- Deux conditions : (a) part des panels aléatoires avec une moyenne ≥ celle du panel ≤ 0,05 ; (b) au moins 5 des 9 gènes dans le 1 % supérieur des gènes exprimés, classés par D (sens donné à « among the most highly induced »).
- **CONFIRMÉ** : (a) et (b), les 9 gènes présents. **PARTIEL** : une seule des deux. **NON CONFIRMÉ** : aucune.
- Descriptif : changement par gène, rang centile par gène, moyenne du panel par lignée et par bactérie.

### R3 : cellules murines MOC1
- R3a, « induced … with either » : même test de panels appariés (10 000 tirages, même générateur à la suite), séparément pour chaque bactérie. **CONFIRMÉ** si la part est ≤ 0,05 pour les deux bactéries et si les 8 gènes sont présents ; **PARTIEL** pour une seule ; **NON CONFIRMÉ** sinon.
- R3b, « strongly mirroring » : r de Pearson entre D humain et D murin, sur les gènes de même symbole (comparaison sans casse) exprimés dans les deux espèces. Les deux expériences ne partagent aucun témoin. **FORT** si r ≥ 0,50 ; **MODÉRÉ** si 0,20 ≤ r < 0,50 ; **FAIBLE** sinon.
- Verdict R3 : **CONFIRMÉ** si R3a CONFIRMÉ et R3b FORT ; **NON CONFIRMÉ** si R3a NON CONFIRMÉ et R3b FAIBLE ; **PARTIEL** dans tous les autres cas.

## Puissance et limites connues avant le run
- Deux réplicats par condition chez l'humain : pas de test gène par gène. Les règles portent sur des ensembles de gènes et sur des corrélations à l'échelle du génome.
- L'article ne donne aucun test statistique pour R2 et R3 : notre test n'est pas plus faible que le sien.
- Données en TPM, pas en comptages : pas de modèle binomial négatif. Le pseudo-compte de 1 TPM réduit les changements des gènes très peu exprimés, ce qui joue **contre** le panel si ses gènes partent de près de zéro.
- Les seuils (0,50, 0,20, 1 %, 5 sur 9) sont les nôtres, fixés ici ; l'article ne donne pas de seuil.
- Appariement des gènes homme-souris par symbole : approximatif, dit.
- Un rejeu sur les données des auteurs vérifie la cohérence de l'article avec ses données, pas sa vérité biologique.

## Commande exacte
```
python -I -B sim/tumour_microbiome_hnscc_replay.py --selftest
python -I -B sim/tumour_microbiome_hnscc_replay.py --run DATA_DIR --out results/tumour_microbiome_hnscc_replay_20261213_result.json
```
`DATA_DIR` contient les deux fichiers `.xlsx` téléchargés depuis `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE307nnn/GSE307471/suppl/`. Python 3 avec numpy ; lecture des `.xlsx` par la bibliothèque standard. Un run, une analyse. Si le script échoue sur un détail des données réelles, un amendement le dit avant toute correction ; aucune règle n'est modifiée après lecture d'un résultat.

## Lecture écrite avant
- R1 CONFIRMÉ : les deux bactéries déclenchent bien une réponse commune, au-delà de l'artefact du témoin partagé. R1 PARTIEL ou NON CONFIRMÉ : la conservation affichée tient en partie, ou surtout, au témoin partagé.
- R2 CONFIRMÉ : les chimioattractants sont induits plus fortement que des gènes de même niveau d'expression. Cela ne dit rien de l'accumulation de neutrophiles dans les tumeurs ni de la réponse à l'immunothérapie.
- R3 : même lecture chez la souris ; « MODÉRÉ » voudrait dire que le mot « strongly » dépasse ce que montrent les données à l'échelle du génome, même si les chimiokines elles-mêmes sont induites.

## Candidats écartés
Listés dans le fichier de faits, avec la raison.
