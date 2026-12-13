# Rejeu de deux énoncés d'un article récent sur ses propres données publiques (brouillon, 2026-12-12)

*Rédigé par un modèle de langage (Claude), à la demande du propriétaire. Non relu par un humain. Recherche uniquement, données in vitro : aucune affirmation clinique. Enregistré par le commit qui contient ce fichier, avant tout calcul sur les vraies données ; la fusion par le propriétaire le confirme.*

## Objet
Birla et al., PNAS 2026, 123(34), doi 10.1073/pnas.2617943123. Les auteurs ont déposé leur RNA-seq en masse (GEO **GSE320009**, cellules de myélome U266, 6 conditions × 3 réplicats biologiques). Le texte ne dit pas combien de réplicats ont été séquencés ; le dépôt en montre 3. Deux énoncés du texte sont rejouables sans rien produire de nouveau.

Correspondance colonne-condition, lue dans les descriptions GEO (bibliothèques A1 à A18 = GSM9531719 à GSM9531736) : A1-3 sans traitement ; A4-6 5-A-RU 6,25 µM (titré « Riboflavin » dans GEO) ; A7-9 E. faecalis ; A10-12 E. faecalis + 5-A-RU ; A13-15 E. coli ; A16-18 E. coli + 5-A-RU.

## Énoncés testés
- **P1 (« l'ARNm de MR1 n'est pas affecté par E. faecalis »)** : E. faecalis + 5-A-RU contre 5-A-RU seul. Règle : confirmé si |log2 FC| < 0,585 (moins de 1,5 fois) et p de Welch > 0,05. Sinon non confirmé. L'intervalle à 90 % est rapporté ; avec 3 réplicats par groupe, ne pas rejeter n'est pas démontrer l'absence : la puissance est faible et c'est dit.
- **P2 (« par rapport à E. coli, E. faecalis augmente DEPP1, MT1G, BBS12, FICD, HILPDA »)** : log2 FC moyen des cinq gènes, E. faecalis contre E. coli, sans ligand puis avec 5-A-RU. Hasard apparié : 10 000 tirages de cinq gènes pris dans le même décile d'expression moyenne, hors des cinq gènes. Confirmé si la moyenne est positive et p unilatéral ≤ 0,05 dans les deux comparaisons ; partiel si dans une seule ; sinon non confirmé.

## Contrôles et règles
- Filtre : au moins 10 lectures dans au moins 3 échantillons. Normalisation par médiane des rapports ; log2(x + 1) ; test de Welch par gène ; Benjamini-Hochberg. Aucun échantillon exclu.
- **Contrôle de structure des étiquettes**, sur l'expression globale seulement (5 000 gènes les plus exprimés, jamais MR1 ni les cinq gènes) : corrélation entre réplicats d'une même condition contre entre conditions ; les échantillons plus proches d'une autre condition sont signalés, pas retirés.
- Descriptif seulement : nombre de gènes avec q < 0,01 et |log2 FC| > 1,5 (seuils de la figure 4 de l'article), rang de MR1 par |log2 FC|. **Pas d'enrichissement de voies** (pas de base GO/KEGG hors ligne) : les affirmations sur « transport vers le RE » et « endocytose » ne sont pas rejouées ; c'est dit.
- Graine 20261213. Un run, une analyse. Aucune règle assouplie après lecture.

## Lecture écrite avant
Un énoncé confirmé veut dire : l'article tient sur ses propres données publiques, avec ce test. Non confirmé veut dire : ces données ne soutiennent pas l'énoncé tel qu'écrit (la cause peut être la méthode de comptage, la normalisation, ou le texte). Rien ici ne teste le mécanisme, ni la reconnaissance par le TCR, ni les patients.

## Données et script
Matrice de comptage `GSE320009_gene_count_all_samples.txt.gz` sha256 `c71c5c6b397a00f94c29fd986e620a246efd9d92154d40ac98b19c5ac96cd1c3`. Script `sim/mait_enterococcus_replay.py` sha256 `cbe395576565712ae553763df1f4634d9e7598fc86dccfff8072113fcf2af03c`, auto-test 5/5 (effets plantés retrouvés, absence d'effet non confirmée, MR1 augmenté ×3 refusé).

## Hors périmètre, à enregistrer séparément
**R2** : la part de cellules MAIT chez répondeurs et non-répondeurs sans le patient MD01-005, sur le jeu public de Caushi et al. (Nature 2021, réf. 19 de l'article). Non commencé : numéro d'accès, annotation des cellules et état de la matrice non vérifiés.
