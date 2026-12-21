# Synthèse scientifique — Loop 14 : Impact de l'alcool, axe `ALDH2 / CXCL12–CXCR4 / CYT_8` et survie dans les cancers ORL (HNSCC, $n = 347$)

*Rédigé le 2026-12-21 par un modèle de langage (Antigravity / Gemini) à partir des sorties vérifiées de `sim/loop14_alcohol_hnscc_replay.py` (`results/loop14_alcohol_hnscc_20261221_facts.md`, verrouillage pré-enregistré `8defad7`). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Recherche uniquement ; aucune revendication clinique, diagnostique, pronostique ou thérapeutique.*

## 1. Résumé en langage clair

Pour orienter la boucle d'amélioration sur l'impact de l'alcool sur le cancer, la **Loop 14** a rejoué à l'aveugle un article tout récent d'octobre 2026 — **Wu T, Liang F *et al.*, *J Biol Chem* 2026 (`PMID:42906687`, `DOI:10.1016/j.jbc.2026.113664`)** — affirmant que l'enzyme de détoxification de l'acétaldéhyde (**`ALDH2`**) remodèle le microenvironnement immunitaire des cancers ORL (HNSCC) via `CXCL12–CXCR4` et favorise l'infiltration en lymphocytes T CD8+ et la survie.

Nous avons évalué **10 hypothèses pré-enregistrées avant tout téléchargement d'expression** (`commit 8defad7`) sur **deux cohortes humaines indépendantes hors TCGA** issues de deux centres allemands sur la même plateforme (`GPL10558`, `16 951` gènes communs) :
- **`GSE65858`** (Leipzig, Wichmann *et al.*, *Int J Cancer* 2015, `PMID:26095926`, **$n = 270$**, dose d'alcool en 4 niveaux `0 / 1–30 / 31–60 / >60 g/j`, tabac, HPV16 DNA+RNA, stade UICC, OS/PFS).
- **`GSE117973`** (Heidelberg, Mock *et al.*, *Front Oncol* 2021, `PMID:34178665`, **$n = 77$**, alcool binaire `oui/non`, tabac, HPV, **pureté tumorale histologique**, PFS/DSS).

Verdict global : **MIXED (`4/10 CONFIRMED`, `6/10 NOT_CONFIRMED`)**.

---

## 2. Ce qui résiste aux filtres stricts (`4/10 CONFIRMED`)

1. **Contrôles positifs et confusion alcool–tabac (`H10` — `CONFIRMED`)** : `CDKN2A` (p16) sépare les tumeurs HPV+ des HPV− avec une AUROC de **`0,8911`** (`GSE65858`) et **`0,9412`** (`GSE117973`), validant l'alignement sonde-gène. La consommation d'alcool corrèle fortement avec le tabagisme ($r = +0,2991$, $p_{\text{perm}} = 0,0005$), confirmant qu'une analyse alcool non ajustée est systématiquement biaisée par le tabac.
2. **Lien `ALDH2 ↔ CYT_8` répliqué dans 2 centres indépendants (`H1` et `H2` — `CONFIRMED 2/2`)** :
   - Après ajustement sur alcool, tabac, HPV, âge, sexe, sous-site (et **pureté tumorale + sous-site** dans `GSE117973`), `ALDH2` reste positivement associé à notre signature cytotoxique inter-cohortes **`CYT_8`** (issue d'AureliaDB Loops 2/4/6) avec une corrélation partielle quasi identique dans les deux centres :
     - **`GSE65858` ($n = 270$)** : Spearman $r = +0,3535$ (`CD8A` $+0,3551$), partiel **$r = +0,3080$**, $\beta = +0,2966$, $p_{\text{perm}} = 0,0005$, $p_{\text{panel}} = 0,0115$ (test bilatéral contre 2 000 panels aléatoires de 8 gènes).
     - **`GSE117973` ($n = 77$, ajusté pureté + sous-site)** : Spearman $r = +0,4548$ (`CD8A` $+0,3989$), partiel **$r = +0,3084$**, $\beta = +0,2614$, $p_{\text{perm,1s}} = 0,0050$, $p_{\text{panel,1s}} = 0,0310$.
3. **Dose d'alcool → baisse de la détoxification éthanol/acétaldéhyde (`H5` — `CONFIRMED` sur `GSE65858`)** :
   - Sur la cohorte dosée en 4 niveaux (`GSE65858`, $n = 270$), une exposition plus élevée à l'alcool est associée à une **diminution** du panel `ETOH_DETOX_6` ($r_{\text{part}} = -0,1623$, $p_{\text{perm}} = 0,0060$, $p_{\text{panel}} = 0,0155$) et de `ALDH2` seul ($r_{\text{part}} = -0,1353$) au-delà du tabac et du HPV.
   - *Limite honnête* : ce signal ne se retrouve pas dans `GSE117973` ($n = 77$, $r_{\text{part}} = +0,0581$), probablement en raison du faible effectif et du codage binaire (`oui/non`) qui perd le contraste fort buveur (`>60 g/j`) vs abstinent.

---

## 3. Ce qui ne tient pas — et les nuances scientifiques majeures (`6/10 NOT_CONFIRMED`)

1. **Dissociation mécanistique `CXCL12` vs `CXCR4` (`H3` — `NOT_CONFIRMED`)** :
   - Dans l'ARN tumoral global ($n = 347$), `ALDH2` n'est **pas** significativement corrélé au ligand **`CXCL12`** (méta-analyse DerSimonian–Laird $r_{\text{pool}} = +0,0848$, $p = 0,1255$, $I^2 = 0,0\ \%$ ; $+0,0964$ à Leipzig et $+0,0390$ à Heidelberg).
   - En revanche, `ALDH2` corrèle fortement avec le récepteur lymphocytaire **`CXCR4`** dans les deux centres ($r_{\text{part}} = +0,2352, p_{\text{perm}} = 0,0005$ et $+0,2921, p_{\text{perm}} = 0,0150$).
   - **Interprétation** : le signal `CXCL12` rapporté *in vitro* par Wu *et al.* n'apparaît pas à l'échelle du transcriptome global des tumeurs humaines ; il pourrait être strictement micro-localisé (stromal/spatial) plutôt que mesurable en bulk.
2. **Alcool → `CYT_8`, réparation Fanconi et métabolisme monocarboné (`H4`, `H6` — `NOT_CONFIRMED`)** :
   - Une fois le tabac et le statut HPV contrôlés, la dose d'alcool n'exerce pas d'effet direct détectable en bulk sur `CYT_8` ($r_{\text{part}} = -0,0334$, $p_{\text{perm,1s}} = 0,2844$ ; les deux tiers de l'effet brut $-0,0974$ disparaissent à l'ajustement), ni sur `FA_REPAIR_8` ($+0,0112$, $p_{\text{perm}} = 0,8536$) ni sur `ONECARBON_EPI_8` ($+0,1027$, $p_{\text{perm}} = 0,1034$).
3. **Survie OS / PFS (`H7`, `H8` — `NOT_CONFIRMED` sur le HNSCC global, nuance sur le larynx)** :
   - **Alcool → survie (`H7`)** : dans `GSE65858` (Cox ajusté sur tabac, HPV, âge, sexe, stade UICC), la dose d'alcool présente une tendance nominale défavorable en PFS ($\text{HR} = 1,218\ [1,008 ; 1,473]$, $p = 0,0416$) qui échoue au seuil Bonferroni pré-enregistré ($\alpha = 0,025$), et reste non significative en OS ($\text{HR} = 1,142$, $p = 0,2348$). À titre de comparaison avec notre résultat NHANES antérieur (`C-029`, mortalité tous cancers $\text{HR} = 0,96$), l'effet défavorable est ici orienté dans le sens attendu pour un cancer alcoolo-dépendant mais reste dominé par le stade ($\text{HR} = 2,552$, $p = 0,0057$) et le statut HPV16 actif ($\text{HR} = 0,350$, $p = 0,0147$).
   - **`ALDH2` → survie (`H8`)** : **non confirmé** en pan-HNSCC (`GSE65858` PFS $\text{HR} = 0,884, p = 0,164$ ; `GSE117973` $\text{HR} = 1,009, p = 0,967$). Toutefois, dans le **sous-groupe exploratoire Larynx (LSCC, $n = 48$)** spécifiquement ciblé par Wu *et al.* 2026, `ALDH2` montre un signal favorable en PFS ($\text{HR} = 0,589\ [0,386 ; 0,900]$, $p = 0,0145$) avec tendance non significative en OS ($\text{HR} = 0,660$, $p = 0,115$) — reproduisant exactement la portée restreinte au larynx de l'article d'origine, sans généralisation pan-HNSCC en bulk.
4. **Transfert figé inter-centres pour prédire l'exposition alcool (`H9` — `NOT_CONFIRMED`)** :
   - Le score de suppression pré-enregistré `-(z(ALDH2) + z(CYT_8))` (et le modèle L2 figé entraîné sur Leipzig) ne transfère pas pour prédire le statut alcool binaire à Heidelberg : AUROC `0,3354` (`[0,2139 ; 0,4571]`) pour `-(z(ALDH2) + z(CYT_8))` et `0,3772` (`[0,2537 ; 0,5122]`, `p_panel = 0,9195` contre 2 000 panels aléatoires, moyenne nulle `0,4626`) pour le modèle L2 figé. Cette valeur inférieure à `0,50` reflète une **inversion de signe** entre Leipzig (association négative alcool ↔ `ALDH2`/`CYT_8`) et Heidelberg (association brute positive, soit AUROC `0,6646` sans négation). Ce résultat négatif motive directement la poursuite vers des **scores épigénétiques de méthylation sanguine de l'alcool** (Yuan *et al.*, *Int J Cancer* déc. 2025 `PMID:40827617` ; Beach *et al.*, *Genes* janv. 2026 `PMID:41595490`) et vers les **carcinomes hépatocellulaires alcooliques (A-HCC vs NA-HCC, Huang *et al.*, *Front Immunol* 2026 `PMID:42682632`)** pour les prochaines boucles (Loop 15–16).
