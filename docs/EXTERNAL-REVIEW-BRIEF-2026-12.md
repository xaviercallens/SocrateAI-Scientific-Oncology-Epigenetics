# Executive External Review Brief & Structured Critique Form — Pre-Registered Oncology Replay & Cross-Cohort Synthesis (Loops 1–10, December 2026)

*Written 2026-12-16 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. No email address is stored in this repository; nothing has been sent.*

> **Purpose (Breaking the AI Echo Chamber / « Sortir du vase clos »)**:  
> Automated pipelines can enforce pre-registration, dual-null statistics (`2,000` permutations + `2,000` expression-matched random gene panels), and anti-leakage checks — **but only human oncologists, immuno-oncologists, and bioinformaticians can judge biological plausibility, clinical confounders, and whether a surviving signal merits prospective translational work.** This concise brief summarizes 10 pre-registered loops (`Loops 1–7` merged on `main` at commit `31891a3`; `Loops 8–10` in the current review branch) and provides a 5-minute critique form.

---

## 1. Résumé exécutif (Français — 1 minute)

En 10 boucles strictement pré-enregistrées (code et règles de décision verrouillés par commit *avant* exécution), nous avons répliqué 4 articles récents fin-2026 (`Qian`, `Lusky`, `Mahmood`, `Requesens`), conservé uniquement les programmes ayant survécu aux doubles témoins nuls (`AureliaDB` + `OncoGraph`), puis testé ces programmes **sans réajustement** à travers **4 800+ tumeurs humaines**, **368 biopsies sous immunothérapie (ICB)** et **107 394 cellules uniques** sur **4 localisations cancéreuses** (côlon/rectum, poumon `LUAD`, sein `BRCA`, mélanome `SKCM`) :

| Axe testé | Ce qui **résiste** (verdict `CONFIRMED`) | Ce qui **échoue ou est nuancé** (`NOT CONFIRMED` / `REFUTED`) |
|---|---|---|
| **Transfert inter-cohortes & inter-plateformes CRC** (Loops 5 & 7, `main` `31891a3`) | `WNT_9` (pMMR/MSS) + `CYT_8` (dMMR/MSI) : score sans apprentissage `S_cross` **AUROC `0,848–0,905`** et modèle L2 figé **`0,879–0,996`** sur 5 cohortes (microarray → RNA-seq : France, DK/AU, DE, TCGA, CPTAC), résistant à `STROMA_6` / CMS4 et à la latéralité (`0,848` proximal / `0,807` distal). | `BRD9 → CDK4/CDKN1B` échoue en CRC humain bulk (`0/3`) ; protéomique DDA CPTAC échoue sur `CD8A/CD3E` (`0,474`, valeurs manquantes de batch TMT) alors que `STROMA_6` protéine-ARN passe (`+0,550`). |
| **Patients traités par immunothérapie ICB** (Loop 8, `4` cohortes, `368` biopsies) | **`I2b` CONFIRMED** (`GSE91061` mélanome anti-PD-1) : induction appariée `LICENSE_4` (`CD4/CD40/CD40LG/HLA-DRA`, `+0,287`, `p_panel=0,002`) et séparation sous traitement **`AUROC 0,716`** (`p_panel=0,0015`). Dans le tiers **`B2M`-bas** (`n=14`), poussée encore plus forte **`CYT_8 +0,951` + `LICENSE_4 +0,767`** (`p_panel=0,0005`), miroir humain de Requesens 2026. | Prédicteurs bulk **avant traitement** faibles (`0/3`, `AUROC 0,53–0,66`) ; CRC MSS réfractaire sous cICB (`GSE179351`) n'allume pas `LICENSE_4` (`-0,733`) ; **`I4b` (`STROMA_6` nocif sous ICB) REFUTED** (`HR 0,820` mélanome, `0,967` urothélial). |
| **Résolution cellule par cellule** (Loop 9, `107 394` cellules : SMC Corée, KUL3 Belgique, `GSE120575`) | **`SC3` CONFIRMED** : même en retirant 100 % des cellules immunitaires, le `B2M` purement épithélial malin corrèle au `CYT_8` des `CD8+` (`rho=+0,427`, `p_panel=0,015`, déconvoluant ~40 % de mélange bulk depuis `+0,728`). Localisation cellulaire exacte (`SC1b` 3/3 `p=0,0005`). Poussée appariée `LICENSE_4` répliquée sur `CD45+` (`+0,591`, `p_panel=0,001`). | **`SC2` écarte définitivement le masquage bulk pour `BRD9`** : dans les cellules épithéliales malignes pures (`n=28`), `rho(BRD9, CDK4) = -0,567` (signe opposé !). **`SC4` (`GSE120575` brut) REFUTED** (`AUROC 0,131`), mais le témoin de 2 000 panels aléatoires (`moyenne 0,211–0,253`) révèle un biais global de complexité/détection Smart-seq2 (`11,7 %` vs `14,7 %` de gènes détectés). |
| **Contexte clinique/mutations complet & pan-cancer** (Loop 10, `3 071` patients, `4` organes) | **4/6 CONFIRMED** : en CRC pMMR/MSS groupé (`n=1 135, 365` événements, ajusté `Stade+Âge+Sexe+Latéralité+Chimio+KRAS+BRAF+TP53+STROMA_6`), **`CYT_8` `HR = 0,829`** (`I²=0 %`, `p_panel=0,0005`) et **`LICENSE_4` `HR = 0,844`** (`p_panel=0,0125`). En pan-cancer (`n=1 936`), **`LICENSE_4` passe `3/3` organes individuellement sur `OS` et `PFS`** (`HR OS = 0,720`, `I²=0 %`, `p_panel=0,0015` : poumon `0,756`, sein `0,760`, mélanome `0,662`) ; `CYT_8` passe `2/3` (`HR 0,761`, sein `0,728`, mélanome `0,669`). | `STROMA_6` n'est **pas** un marqueur de risque universel (`C2b`/`C4` `NOT CONFIRMED` : poumon `1,076`, mélanome `1,044`, CRC groupé `1,071`), mais est **spécifiquement péjoratif dans le cancer du sein** (`TCGA-BRCA` : `OS HR 1,220`, `p_panel=0,028` ; `PFS HR 1,243`, `p_panel=0,017`), en lien direct avec la Loop 3 (`Mahmood 2026` / `POSTN`). |

---

## 2. Executive Summary (English — 1 Minute)

Across 10 pre-registered loops (`Loops 1–7` merged on `main` at `31891a3`; `Loops 8–10` in the current review PR), we replayed 4 late-2026 oncology studies (`Qian`, `Lusky`, `Mahmood`, `Requesens`), retained only gene programs that passed dual-null controls (`2,000` permutations + `2,000` expression-matched random panels) in `AureliaDB` / `OncoGraph`, and tested them **zero-refit** across **>4,800 primary human tumors**, **368 ICB-treated biopsies**, and **107,394 single cells** across **4 cancer types** (CRC, Lung `LUAD`, Breast `BRCA`, Melanoma `SKCM`):

1. **Cross-cohort & cross-platform CRC transfer (`Loops 5 & 7`, `main` `31891a3`)**: Fixed `S_cross = z(CYT_8) − z(WNT_9)` achieves `AUROC 0.848–0.905` (frozen L2 `0.879–0.996`) across 5 independent cohorts (Microarray → Bulk RNA-seq), surviving `STROMA_6`/CMS4 residualization (`0.847–0.854`) and colon sidedness (`0.848` proximal / `0.807` distal). Honest failures: `BRD9 → CDK4/CDKN1B` fails in human CRC (`0/3`), and DDA mass-spec proteomics (`CPTAC`) fails on sparse `CD8A/CD3E` (`0.474`).
2. **Real ICB-treated human patients (`Loop 8`, `4` cohorts, `368` biopsies)**: Pre-treatment bulk `CYT_8`/`LICENSE_4` RECIST prediction is weak (`0/3`, `AUROC 0.53–0.66`), and `STROMA_6` adverse OS under ICB is **`REFUTED`** (`HR 0.820` melanoma, `0.967` urothelial). In contrast, **`I2b` is `CONFIRMED`** in paired melanoma anti-PD-1 (`GSE91061`): on-treatment `LICENSE_4` (`CD4, CD40, CD40LG, HLA-DRA`) surges (`+0.287`, `p_panel=0.002`) and on-treatment `CYT_8 + LICENSE_4` sharpens response separation (`AUROC 0.716`, `p_panel=0.0015`). Inside bottom-third **`B2M`-low melanoma (`n = 14` paired)**, anti-PD-1 ignites an even stronger `CYT_8` (`+0.951`) + `LICENSE_4` (`+0.767`) surge (both `p_panel = 0.0005`), directly paralleling Requesens *et al.* 2026 in humans — whereas ICB-refractory MSS CRC (`GSE179351`, `n = 11`) drops `LICENSE_4` (`-0.733`).
3. **Single-cell compartment dissection (`Loop 9`, `107,394` cells: `GSE132465`, `GSE144735`, `GSE120575`)**:
   - **`SC3` `CONFIRMED`**: Removing 100% of immune cells deconvolves ~40% bulk immune-mixing inflation (`rho +0.728 → +0.427`) while preserving genuine malignant-epithelial `B2M` ↔ `CD8+` T-cell `CYT_8` coupling (`p_perm=0.0205`, `p_panel_2000=0.0150`, `p_panel_200=0.0348`).
   - **`SC2` rules out bulk masking for `BRD9`**: Inside pure malignant epithelial cells (`n = 28` CRC tumors), `rho(BRD9, CDK4)` flips strongly *negative* (`-0.567`, `D_BRD9 = -0.577`).
   - **`SC4` `REFUTED` with a textbook matched-panel diagnostic**: Raw `GSE120575` `CD45+` pseudobulk `CYT_8 + LICENSE_4` yields `AUROC 0.131` (Post) / `0.133` (Pre), because **`2,000` random expression-matched panels average `AUROC 0.211–0.253`** due to a global Smart-seq2 gene-detection difference (`11.7%` in Responders vs `14.7%` in Non-Responders). Yet within the `11` paired `Pre → Post` patients, single-cell `CD45+` `LICENSE_4` again surges (`+0.591`, `p_panel=0.0010`).
4. **Full clinical/mutation adjustment, pooled CRC power, & pan-cancer survival (`Loop 10`, `3,071` patients, `4` organ sites)**:
   - **Pooled pMMR/MSS CRC (`n = 1,135`, `365` events, adj `Stage + Age + Sex + Sidedness + Adjuvant Chemo + KRAS + BRAF + TP53 + STROMA_6`)**: **`C1` `CYT_8` `CONFIRMED`** (`HR_FE = HR_RE = 0.829`, `I² = 0%`, `p_perm = 0.0020`, `p_panel = 0.0005`, strengthening monotonically over Stage-only `0.855`); **`C2a` `LICENSE_4` `CONFIRMED`** (`HR_FE = 0.844`, `p_panel = 0.0125`).
   - **Pan-cancer (`n = 1,936`, `515` OS / `618` PFS events, adj `Stage + Age + Sex/PAM50 + KRAS/EGFR/BRAF/TP53 + STROMA_6`)**: **`C3b` `LICENSE_4` `CONFIRMED` in `3/3` organ sites individually on BOTH `OS` and `PFS`** (`OS HR_FE = HR_RE = 0.720`, `I² = 0%`, `p_panel = 0.0015`: Lung `LUAD` `0.756`, Breast `BRCA` `0.760`, Melanoma `SKCM` `0.662`; `PFS HR = 0.783`, `I² = 0%`, `p_panel = 0.0015`; clearly beating `CYT_8` in `LUAD` `0.897`). **`C3a` `CYT_8` `CONFIRMED`** (`OS HR = 0.761`, `p_panel = 0.0135`, passing `BRCA 0.728` and `SKCM 0.669`).
   - **Organ-specific stromal risk (`C2b`/`C4` `NOT CONFIRMED`)**: `STROMA_6` fails as a universal hazard (`LUAD 1.076`, `SKCM 1.044`, pooled CRC `1.071`) yet specifically predicts adverse survival in **Breast Cancer (`TCGA-BRCA`: `OS HR 1.220, p_panel=0.028`; `PFS HR 1.243, p_panel=0.017`)**.

---

## 3. Structured 5-Question Critique Form for External Reviewers (FR / EN)

*Please reply in 5–10 lines (even one harsh critique helps enormously):*

1. **Biological novelty vs known oncology / *Apport biologique vs acquis***:  
   Is the divergence between `LICENSE_4` (`CD4/CD40/CD40LG/HLA-DRA`, `3/3` pan-cancer OS/PFS `I²=0%`, superior to `CYT_8` in `LUAD`, and paired on-treatment surge inside `B2M`-low human melanoma) and `CYT_8` worth deeper mechanistic/clinical follow-up, or is it largely explained by known TLS / tertiary lymphoid structure or dendritic-cell infiltration signatures?
2. **Missing clinical confounders / *Facteurs confondants manquants***:  
   In Loop 10 we adjusted for Stage, Age, Sex, Sidedness, Adjuvant Chemo, PAM50, and `KRAS`/`BRAF`/`EGFR`/`TP53`. Which critical unmeasured clinical variable (e.g., exact chemo/anti-EGFR/anti-HER2 regimen, resection margin, smoking history in `LUAD`, ulceration/Breslow in `SKCM`, lymphovascular invasion) could still explain `C1`/`C2a`/`C3b`?
3. **Single-cell & ICB assay trap / *Pièges single-cell et ICB***:  
   In `GSE120575`, our matched-panel null caught a global Responder-vs-Non-Responder library-detection shift (`AUROC 0.21–0.25` for 2,000 random genes). Do you recommend scran/SCT/cell-wise relative-rank normalization or cell-proportion-first modeling (`TCF7+` memory vs exhausted `CD8+`) for future single-cell ICB audits?
4. **Methodology & statistical bars / *Rigueur méthodologique***:  
   Are our dual-null bars (`2,000` within-stage permutations + `2,000` shared expression-matched random panels + pre-committed scripts + `OncoGraph` population non-overlap checks) addressing real reproducibility failures you see in published oncology biomarker papers, or is any part overly rigid / missing a key check?
5. **Highest-impact next validation cohort / *Prochaine cohorte prioritaire***:  
   Which single open or controlled-access prospective trial (e.g., IMvigor210, OAK/POPLAR, CheckMate, NICHE-2, IDEA/PETACC-8) would provide the cleanest real-world clinical test of **`LICENSE_4` (`CD4/CD40/CD40LG/HLA-DRA`) + `B2M`-low on-treatment licensing**?

---

## 4. Targeted Outreach Drafts for Loop 8 & Loop 9 Study Teams (Drafts Only — Nothing Sent)

*Note: Zero email addresses are stored in git. Corresponding-author contacts are kept exclusively in the owner's private local directory after human verification.*

### Draft 8A — Paired Melanoma anti-PD-1 (`GSE91061`, Riaz / Chan team) & DFCI anti-PD-1 (`mel_dfci_2019`, Liu / Van Allen team)
- **Subject**: Re-using `GSE91061` / `mel_dfci_2019` to test human `B2M`-low `CD4/CD40/HLA-DRA` on-treatment licensing (pre-registered open audit)
- **Key message**: Thank you for making `GSE91061` / `mel_dfci_2019` publicly reusable. In a pre-registered open audit (`Loops 8–10`) translating a recent murine MHC-I-null CRC mechanism (Requesens *et al.* *EMBO Mol Med* 2026) to human ICB cohorts, static pre-treatment bulk `CYT_8`/`LICENSE_4` showed weak RECIST discrimination (`0.53–0.66`) and pre-treatment `B2M`-low `LICENSE_4` did not predict response (`mel_dfci` `0.456`) — **but in paired `GSE91061` on-treatment biopsies, `LICENSE_4` surged (`+0.287`, `p_panel=0.002`) and sharpened response separation (`AUROC 0.716`), with an even larger `CYT_8` (`+0.951`) + `LICENSE_4` (`+0.767`) surge inside bottom-third pre-treatment `B2M`-low tumors (`n=14`, both `p_panel=0.0005`)**. We would welcome any clinical caveat or critique (especially regarding tumor purity dynamics during biopsy regression).

### Draft 8B — Refractory MSS CRC + PDAC cICB (`GSE179351`, Parikh / Ting / Hong team)
- **Subject**: `GSE179351` pure cICB paired biopsies show absence of `CD4/CD40/HLA-DRA` licensing vs melanoma (open audit)
- **Key message**: Using your paired `Pre-Tx → Pre-xRT` biopsies (`n=11` MSS CRC + `5` PDAC), we found that while `GZMB` (`+1.72`) and `IFNG` (`+0.76`) rose in MSS CRC after nivolumab+ipilimumab, the `CD4/CD40/CD40LG/HLA-DRA` licensing module actually *decreased* (`-0.733`, `0/4` positive) — contrasting sharply with melanoma anti-PD-1 (`+0.287`, and `+0.767` in `B2M`-low). We would appreciate your perspective on whether failure to ignite CD40/MHC-II licensing before radiation reflects stromal exclusion or myeloid suppression in metastatic MSS CRC.

### Draft 9A — CRC Single-Cell Atlases (`GSE132465` / `GSE144735`, Lee / Park / Tejpar team)
- **Subject**: Re-using SMC (`GSE132465`) & KUL3 (`GSE144735`) to deconvolve epithelial `B2M`–`CD8+` crosstalk and `BRD9` bulk-masking
- **Key message**: Thank you for releasing the clean SMC Korea and KUL3 Belgium single-cell atlases. Using patient-level compartment pseudobulks (`28` CRC tumors, `14` paired Tumor-Normal), we found that (i) stripping immune cells removes ~40% bulk mixing inflation (`rho +0.728 → +0.427`) while preserving genuine malignant-epithelial `B2M` ↔ `CD8+` T-cell `CYT_8` coupling (`p_panel=0.015`), and (ii) pure malignant epithelial purification rules out bulk-mixing hypotheses for a recent `BRD9 → CDK4/CDKN1B` claim (`rho = -0.567` in pure epithelium). We would welcome any comments on compartment definitions or epithelial subtype confounding.

### Draft 9B — Melanoma `CD45+` Single-Cell ICB (`GSE120575`, Sade-Feldman / Hacohen / Getz team)
- **Subject**: Matched-panel null audit of `GSE120575` (`CD45+` Smart-seq2): library detection-rate shift & paired `LICENSE_4` induction
- **Key message**: In a pre-registered patient/biopsy-level pseudobulk audit of `GSE120575` (`48` biopsies), `2,000` expression-matched random panels averaged `AUROC 0.211–0.253` (reflecting lower global gene detection in Responder `CD45+` cells, `11.7%` vs `14.7%`, consistent with your landmark finding of quieter `TCF7+` memory T cells in Responders vs larger myeloid/exhausted cells in Non-Responders). Within the `11` paired `Pre → Post` patients, `CD4/CD40/HLA-DRA` (`LICENSE_4`) surged `+0.591` (`p_panel = 0.0010`), echoing bulk `GSE91061`. We would greatly appreciate your advice on best-practice normalization for cross-study single-cell ICB benchmarks.

---

## 5. Verification Links (Repository Files)
- **Merged `main` (`31891a3`, Loops 1–7)**: `docs/SYNTHESIS-LOOP5-CROSS-COHORT-CRC-2026-12-15.md`, `docs/OUTREACH-REPLAY-MESSAGES-2026-12-LOOPS1-4.md`, `results/cross_cohort_crc_wnt_cyt_20261215_facts.md`, `results/pmmr_crc_rfs_prognostic_20261215_facts.md`, `results/crc_rnaseq_crossplatform_stroma_20261215_facts.md`
- **New Directions (`Loops 8–10`)**: `results/icb_treated_b2m_cd40_response_20261216_facts.md`, `results/singlecell_crc_icb_compartments_20261216_facts.md`, `results/clinical_pooled_crc_pancancer_20261216_facts.md`
- **Knowledge Graph & Memory**: `ontology/oncograph.py` (`VALIDATE: PASS`, `0` leak errors) and `aureliadb/` (`348` experiments with full positive, null, and falsified audit trail).
