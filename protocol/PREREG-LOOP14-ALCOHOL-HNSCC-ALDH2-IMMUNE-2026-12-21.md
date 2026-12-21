# Pré-enregistrement — Loop 14 : Alcool, acétaldéhyde (`ALDH2`), axe `CXCL12–CXCR4`, immunité cytotoxique (`CYT_8`) et survie dans les cancers ORL (HNSCC) sur deux cohortes indépendantes (`GSE65858` + `GSE117973`, $n = 347$)

*Rédigé le 2026-12-21 par un modèle de langage (Antigravity / Gemini) **avant tout téléchargement ou lecture de la matrice d'expression**. **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Recherche uniquement ; aucune revendication clinique, diagnostique, pronostique ou thérapeutique.*

## 1. Article cible récent et contexte mémoire AureliaDB / OncoGraph

- **Article cible récent (octobre 2026)** : Wu T, Liang F *et al.*, *Journal of Biological Chemistry* (21 octobre 2026), `PMID:42906687`, `DOI:10.1016/j.jbc.2026.113664` — *« Acetaldehyde dehydrogenase 2 remodels the tumor immune microenvironment via CXCR4-CXCL12 signaling in head and neck squamous cell carcinoma »*.
- **Contexte mémoire AureliaDB / OncoGraph** :
  - Dans nos analyses épidémiologiques NHANES antérieures (`C-029` E9-b sur 37 763 adultes ; `C-056` E35 sur la $\gamma$-GT chez 31 275 adultes), la consommation autodéclarée d'alcool sur la mortalité **tous cancers confondus** donnait un HR non significatif (`0,96`), largement dominé par le tabac (`HR = 2,88`).
  - En revanche, les carcinomes épidermoïdes des voies aérodigestives supérieures (**HNSCC**) constituent un site cancéreux où l'éthanol et son métabolite cancérigène de groupe 1 CIRC (**acétaldéhyde**, détoxifié par `ALDH2`) sont des facteurs étiologiques majeurs, fortement confondus par le **tabac** et le statut **HPV**.
  - `CYT_8` (`CD8A, CD8B, GZMA, GZMB, PRF1, IFNG, CXCL9, CXCL10`) et `WNT_9` (`AXIN2, LEF1, TCF7, MYC, CCND1, LGR5, ASCL2, NKD1, RNF43`) sont les deux signatures validées inter-cohortes dans AureliaDB / OncoGraph (Loops 2, 4, 6).
- **Questions ouvertes de la Loop 14** :
  1. Les trois affirmations centrales de Wu *et al.* (oct. 2026, `PMID:42906687`) — corrélation positive `ALDH2 ↔ CD8+/CYT_8`, médiation par `CXCL12–CXCR4`, et bénéfice de survie (PFS/OS) — tiennent-elles sur **deux cohortes humaines HNSCC indépendantes non-TCGA** après ajustement sur **alcool, tabac, HPV, âge, sexe, sous-site, stade et pureté tumorale**, et face à 2 000 panels aléatoires ?
  2. La **dose d'alcool** elle-même est-elle associée à une suppression immunitaire (`CYT_8`), une dérégulation de la détoxification de l'éthanol (`ALDH2`, `ETOH_DETOX_6`), une reprogrammation de la réparation des pontages acétaldéhyde (`FA_REPAIR_8`) ou du métabolisme monocarboné/épigénétique (`ONECARBON_EPI_8`), et à une dégradation de la survie (OS/PFS) **au-delà du tabac et du HPV** ?

---

## 2. Cohortes verrouillées (métadonnées vérifiées uniquement ; zéro valeur d'expression lue avant ce commit)

| Cohorte | Source | Plateforme | $n$ | Exposition alcool | Covariables disponibles | Critères de survie |
|---|---|---|---:|---|---|---|
| **Primaire : `GSE65858`** (Leipzig, `PMID:26095926`) | NCBI GEO | `GPL10558` (Illumina HT-12 v4) | **270** | Ordinale 4 niveaux : `no` (31), `1 to 30` (84), `31 to 60` (63), `>60` (92) | `smoking` (222 Yes / 48 No), `hpv16_dna_rna` (35 DNA+RNA+ actifs), `age`, `gender`, `tumor_site` (dont 48 Larynx), `uicc_stage` | `OS` (94 événements), `PFS` (133 événements) |
| **Réplication externe : `GSE117973`** (Heidelberg, `PMID:34178665`) | NCBI GEO | `GPL10558` (Illumina HT-12 v4) | **77** | Binaire : `yes` (38) vs `no` (39) | `smoker` (53 yes / 24 no), `hpv infection` (23 yes / 54 no), `age`, `Sex`, `subsite`, **`tumor cell content` (pureté)** | `PFS` (22 événements), `DSS` (16 événements) |

Annotation de plateforme officielle : `GPL10558.annot.gz` (NCBI GEO FTP).

---

## 3. Règles d'agrégation et panels de gènes verrouillés

- **Agrégation sonde → gène (non supervisée, aveugle aux labels)** : pour chaque symbole génique mappé à plusieurs sondes `GPL10558`, sélection de l'unique sonde présentant l'écart interquartile (IQR) maximal sur l'ensemble de la cohorte.
- **Standardisation** : z-score intra-cohorte par gène (moyenne 0, écart-type 1) ; le score d'un panel est la moyenne des z-scores des gènes présents.
- **Panels verrouillés** :
  - `ALDH2` : gène primaire (`PMID:42906687`).
  - `ETOH_DETOX_6` : `ALDH2, ADH1B, ADH1C, ADH7, ALDH1A1, ALDH1B1`.
  - `CYT_8` (signature AureliaDB Loops 2/4/6) : `CD8A, CD8B, GZMA, GZMB, PRF1, IFNG, CXCL9, CXCL10`.
  - `CXCL12_CXCR4_2` (`PMID:42906687`) : `CXCL12, CXCR4`.
  - `FA_REPAIR_8` (réparation Fanconi des pontages acétaldéhyde) : `FANCA, FANCC, FANCD2, FANCE, FANCF, FANCG, BRCA1, BRCA2`.
  - `ONECARBON_EPI_8` (voie donneur de méthyle / épigénétique sensible à l'alcool) : `MAT1A, MAT2A, MTHFR, MTR, DNMT1, DNMT3A, DNMT3B, TET2`.
  - `WNT_9` (comparateur AureliaDB Loops 4/6) : `AXIN2, LEF1, TCF7, MYC, CCND1, LGR5, ASCL2, NKD1, RNF43`.
- **Inférence statistique** :
  - `B_perm = 2 000` permutations exactes (formule de Phipson–Smyth `(b + 1) / (B + 1)`, plancher `0,0005`, jamais `0,00e+00`).
  - `B_panel = 2 000` panels aléatoires appariés en taille ($k = 8$, $k = 6$ ou $k = 2$ gènes tirés sans remise dans le transcriptome mesuré).
  - Graine RNG fixe : `20261221`.

---

## 4. Hypothèses pré-enregistrées (H1–H10) et critères de décision

| ID | Hypothèse | Cohorte(s) | Critère strict de confirmation (`CONFIRMED`) | Critère d'échec (`NOT_CONFIRMED`) |
|---|---|---|---|---|
| **H1** | **Wu 2026 — `ALDH2 ↔ CYT_8` (primaire)** : corrélation positive et pente OLS ajustée (`alcohol, smoking, hpv_active, age, sex, subsite`) de `ALDH2` sur `CYT_8` | `GSE65858` ($n=270$) | $\rho > 0$ ET $\beta_{\text{adj}} > 0$ ET $p_{\text{perm}} < 0,05$ ET $p_{\text{panel}} < 0,05$ | Toute condition manquante |
| **H2** | **Wu 2026 — Réplication externe `ALDH2 ↔ CYT_8` (ajustée sur pureté)** : même relation positive ajustée sur `alcohol, smoker, hpv, age, sex, tumor_cell_content` | `GSE117973` ($n=77$) | $\beta_{\text{adj}} > 0$ ET $p_{\text{perm,1s}} < 0,05$ ET $p_{\text{panel,1s}} < 0,05$ | Toute condition manquante |
| **H3** | **Wu 2026 — Mécanisme `ALDH2 ↔ CXCL12` / `CXCL12_CXCR4_2`** : corrélation partielle positive ajustée dans les deux cohortes (méta-analyse à effets aléatoires DerSimonian–Laird) | `GSE65858` + `GSE117973` ($n=347$) | Effet poolé `ALDH2 → CXCL12` $> 0$, $p < 0,05$, même signe dans 2/2 cohortes | Effet nul, signe discordant ou $p \ge 0,05$ |
| **H4** | **Dose d'alcool → suppression immunitaire `CYT_8` au-delà du tabac et du HPV** | `GSE65858` (répl. `GSE117973`) | $\beta_{\text{alc}} < 0$ ajusté dans `GSE65858`, $p_{\text{perm}} < 0,05$ ET $p_{\text{panel}} < 0,05$ | Non négatif ou $p \ge 0,05$ ou battu par panels aléatoires |
| **H5** | **Dose d'alcool → dérégulation `ALDH2` / `ETOH_DETOX_6` au-delà du tabac et du HPV** | `GSE65858` (répl. `GSE117973`) | Test bilatéral sur `ETOH_DETOX_6` ajusté $p_{\text{perm}} < 0,05$ ET $p_{\text{panel}} < 0,05$ (avec contrôle directionnel `ALDH2`) | $p_{\text{perm}} \ge 0,05$ ou $p_{\text{panel}} \ge 0,05$ |
| **H6** | **Dose d'alcool → réparation Fanconi (`FA_REPAIR_8`) ou axe épigénétique monocarboné (`ONECARBON_EPI_8`)** | `GSE65858` (répl. `GSE117973`) | Au moins un des deux panels ajustés atteint $p_{\text{perm}} < 0,025$ (Bonferroni /2) ET $p_{\text{panel}} < 0,025$ | Aucun des deux panels sous `0,025` |
| **H7** | **Dose d'alcool → survie (OS / PFS) au-delà de tabac, HPV, âge, sexe et stade UICC** (contraste direct avec NHANES `C-029` HR = 0,96) | `GSE65858` ($n=270$) | Cox multivariable (Breslow) : $\text{HR}_{\text{alc}} > 1$ avec $p < 0,025$ sur OS ou PFS (Bonferroni /2) | $\text{HR} \le 1$ ou $p \ge 0,025$ sur les deux critères |
| **H8** | **Wu 2026 — Valeur pronostique de `ALDH2` (et `CYT_8`) sur PFS/OS ajustée** (+ sous-groupe exploratoire Larynx $n=48$) | `GSE65858` (répl. `GSE117973`) | Cox multivariable ajusté (`alcohol, smoking, hpv_active, age, sex, stage`) : $\text{HR}_{\text{ALDH2}} < 1$ avec $p < 0,05$ sur PFS dans `GSE65858` ET même direction dans `GSE117973` | $\text{HR} \ge 1$, $p \ge 0,05$ ou signe inversé en réplication |
| **H9** | **Transfert figé inter-centres sans réajustement** (`GSE65858` → `GSE117973`) : score figé `z(ALDH2) + z(CYT_8)` ou modèle L2 figé discriminant `alcohol=yes` vs `no` | Train `GSE65858` → Test `GSE117973` | AUROC externe $> 0,60$ ET IC 95 % bootstrap bas $> 0,50$ ET $p_{\text{panel}} < 0,05$ | AUROC $\le 0,60$ ou IC95 inclut `0,50` ou $p_{\text{panel}} \ge 0,05$ |
| **H10** | **Contrôles positifs & anti-confusion (gate de validité)** : (P1) `CDKN2A` (p16) distingue `HPV+` vs `HPV-` avec AUROC $> 0,80$ dans les deux cohortes ; (P2) `alcohol` corrèle avec `smoking` ($r > 0,25, p < 0,01$ dans `GSE65858`) | `GSE65858` + `GSE117973` | P1 passe dans 2/2 cohortes ET P2 confirmé | Échec de P1 invalide l'alignement des sondes (`UNINFORMATIVE`) |

## 5. Règles anti-biais et honnêteté épistémique
- Tous les résultats — positifs, nuls ou falsifiés — seront consignés à égalité dans `results/loop14_alcohol_hnscc_20261221_{result.json,facts.md}`, `AureliaDB` et `OncoGraph`.
- Aucune modification post-hoc des seuils, panels ou covariables après ce commit de verrouillage ; toute analyse additionnelle sera explicitement étiquetée `EXPLORATORY`.
