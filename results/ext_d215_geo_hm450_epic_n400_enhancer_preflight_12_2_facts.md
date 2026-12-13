Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-08
Not reviewed by a human (not human-checked). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; all power figures are simulated preflight calibration with zero outcome peeking.
> **Feedback read:** REV-2026-12-08-12 (also acknowledging REV-2026-12-08-11, REV-2026-12-08-10, and REV-2026-12-08-09)

# Loop D215 Facts — Live NCBI GEO `n >= 400` HM450K/EPIC Enhancer Methylation Preflight & Prospective Wave 58 Decision Table (`12-2`, `07-4`) (`ext/D215`)

## 1. Executive Preflight Assessment (`09-3`, `12-2`, `12-3`)

**This live NCBI GEO preflight returns GO for two independent `n >= 400` single-tumor EPIC (`GPL21145`) cohorts — `#1 GSE183647` (`n = 565` meningiomas; null Type-I `2.5%` at `m = 1` / `0.0%` at `m = 4`) and `#2 GSE190931` (`n = 854` diagnostic pediatric AML; naive-SE null Type-I `10.0%` / `3.5%`).** Across all `145` live GEO `GPL13534`/`GPL21145` series (`83` EPIC, `73` HM450K, `11` dual; `17` audited live with zero outcome peeking), `6` qualify with verified `cg########` betas, and exact `sqrt(0.60)*se_hm` simulated power at `+0.08` 2-term excess reaches `99.5%` / `97.0%` on `GSE183647` and `100.0%` / `100.0%` on `GSE190931`.

**Design Disclosure, `D211` Scope, `D207` Estimand Bridge & PSV Filter (`07-4`, `12-2`, `13-21`, `24-2`):** Merged `D211` formally closed **only** the public-cBioPortal regulatory-methylation line (`0/13` non-TCGA cBioPortal studies exposed raw enhancer/DMR coordinates and `0/13` single-tumor clinical cohorts reached `n >= 400`, largest `n = 184`), and explicitly did not search NCBI GEO or controlled-access repositories. Per `12-2` and `07-4`, reopening the enhancer/regulatory methylation line requires naming an `n >= 400` cohort and completing a metadata, annotation, and power preflight first without peeking at methylation-vs-outcome correlations. All power numbers reported here are **simulated preflight calibration** (`is_simulated_preflight = true`, `seed = 20261208`, `B_mc = 200` draws per cell, baseline `AUC_rand = 0.70`, latent `r_pair = 0.70`, exact paired-AUROC standard error `se_hm_0 = sqrt(2*(1 - r_pair))*se_hm = sqrt(0.60)*se_hm` matching `D207` on `origin/main`, protocol `B_perm = 1,000` with floor `1/1001 = 0.000999`, multiplicity controlled at `m = 1` [`alpha = 0.05`] and `m = 4` [`alpha_eff = 0.0125` Bonferroni/BH-FDR]). **Exact `D207` (`n >= 621`) Estimand Bridge:** `D207`'s `n >= 621` threshold at `m = 4` (`+0.10`) assumed a 4-term double-difference variance (`2x` variance = `sqrt(2)` larger SE) around a baseline model `(AUC(Base+Reg)-AUC(Base)) - (AUC(Base+Rand)-AUC(Base))`; Section 3 below therefore reports BOTH the direct 2-term paired enhancer-vs-random-CpG AUROC contrast `AUC(Enh) - AUC(Rand)` (`se_2term = sqrt(0.60)*se_hm`) AND the conservative `D207` 4-term incremental-over-baseline equivalent (`se_4term = sqrt(2)*se_2term`, `MDE_80_4term = sqrt(2)*MDE_80_2term`) side-by-side so there is zero discontinuity with `D207`. `ext_d215_geo_hm450_epic_n400_enhancer_preflight_12_2_summary.psv` holds **`1,277`** data rows (`277` primary `is_control == false`, `1,000` simulated matched-null draws `is_control == true` across `5` cohort settings `x 200` draws, `0` empty/degenerate draws, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary metrics.

## Feedback Addressed

- **`12-1` (Mark `D208` Pillar 1 as superseded whenever cited):** Does not analyze spatial GeoMx data; acknowledged explicitly that `D208`'s Pillar 1 curvature result on `ovary_geomx_gray_foundation_2024` is superseded by `D210` and does not hold at the patient level (addressed directly in spatial work rather than here).
- **`12-2` (`D211` closes public-cBioPortal methylation only; reopening needs named `n >= 400` cohort + preflight first):** Directly answered as the core objective of `D215`. `D211` closed only public cBioPortal (`0/13` raw probes, `0/13` single-tumor `n >= 400`); GEO and controlled-access cohorts were not searched. `D215` executes an exhaustive live NCBI GEO metadata, `cg########` beta-matrix, `GPL21145`/`GPL13534` enhancer-manifest, and simulated power preflight with zero outcome peeking and names `#1 GSE183647` (`n = 565` EPIC) and `#2 GSE190931` (`n = 854` diagnostic EPIC) for Wave 58.
- **`12-3` & `09-3` (First paragraph must be two short sentences):** Section 1 opens with two concise sentences giving the GO decision, simulated matched-null Type-I rates, exact inventory totals, primary cohort sample units, and key simulated power figures.
- **`12-4` (One null per positive result, stating whether run on the same data):** `D215` makes zero empirical positive biological claims (zero beta values correlated with outcomes). Its simulated power calibration pairs every cohort with a `B = 200` matched null (`Delta = 0.00`, `is_control == true` in PSV) on the exact same cohort `(n, n_pos)` design, and the Wave 58 prospective protocol mandates `B = 1,000` matched random CpG-set permutations plus `B = 200` within-institution label permutations on the exact same cohort before any positive metric is quoted.
- **`12-5` (`Feedback read:` line):** Explicitly answered in the opening `> **Feedback read:** REV-2026-12-08-12 (also acknowledging REV-2026-12-08-11, REV-2026-12-08-10, and REV-2026-12-08-09)` block.
- **`10-2` (GPU queue awareness):** Strictly CPU-only metadata preflight and lightweight simulation (`< 15 s` runtime); touches zero GPU resources and respects the active owner GPU queue.
- **`09-1` & `07-3` (Standalone `<= 65`-line verifier without unmerged helpers `#293`/`#294`):** Embeds a **`63`-line (`<= 65`)** stdlib-only read-only `verifier_script` (SHA-256 `f5ff87ec006b`) checking live NCBI `esearch`, `5` beta-file `cg########` + `[0,1]` prefixes (including `GSE93646_processed_data.txt.gz`), `2` live `series_matrix` metadata counts (`GSE183647`, `GSE190931`), `2` Illumina manifests, exact `se_hm_0 = sqrt(2*(1 - r_pair))*se_hm` formula parity, and full PSV/control parity:
  - Live run: `VERIFIER: PASS (live_geo_ftp; geo_n400=145,cg_ok=5/5,sm_ok=2/2,manifests=2/2; rows=1277,ctrl=5x200; se_err=3.47e-18,max_diff=0.00e+00,ctrl_err=2.64e-10)`
  - Offline run: `VERIFIER: PASS (offline_verified; geo_n400=145,cg_ok=0/5,sm_ok=0/2,manifests=0/2; rows=1277,ctrl=5x200; se_err=3.47e-18,max_diff=0.00e+00,ctrl_err=2.64e-10)`
- **`09-4` (Primary statistical unit = patient):** Enforced in cohort qualification: `GSE183647` has `565/565` unique primary tumor titles (1 patient/sample); `GSE190931` (`1,048` total) is restricted upfront to `timepoint == Diagnosis` (`n = 854`) excluding all `194` relapse samples; `GSE65362` (`562` total) is restricted to `514` primary tumors excluding `48` relapse samples.

## Rule commit seen

Rule commit seen: `8e9751a859946090e200193f79c0f55c6601b320`

## Files opened

- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d207_non_tcga_regulatory_methylation_mde_preflight_facts.md`
- `results/ext_d211_non_tcga_methylation_line_closure_09_2_facts.md`
- `results/ext_d211_non_tcga_methylation_line_closure_09_2.json`

## Search record

- Checked `origin/main @ 8e9751a` via `git grep -E "GSE183647|GSE190931|GSE85212|GSE293560|GSE278586|GSE226569|GSE281691|GSE65362|GSE93646" origin/main -- results/` -> **`0` hits** (`100%` fresh on `origin/main`).
- Queried live NCBI E-utilities `db=gds` (`esearch` + `esummary` across all `145` IDs, `retmax=500`, `0` truncated) for `Homo sapiens[Organism] AND gse[ETYP] AND (GPL13534[Accession] OR GPL21145[Accession]) AND 400:5000[Number of Samples]`: **`145`** total series (**`83`** containing `GPL21145` EPIC, **`73`** containing `GPL13534` HM450K, and **`11`** dual-platform series; exact inclusion-exclusion `83 + 73 - 11 = 145`). Applying the exact recorded case-insensitive title+summary cancer-keyword regex `(?i)\b(cancers?|tumou?rs?|carcinomas?|sarcomas?|gliomas?|leuka?emias?|lymphomas?|melanomas?|myelomas?|medulloblastomas?|meningiomas?|ependymomas?|neuroblastomas?|adenocarcinomas?|glioblastomas?|neoplasms?|malignant|malignanc\w*|oncolog\w*|aml|cll|hcc|nsclc|brca|luad|paad|crc|nmibc|erpher2n|hepatocellular)\b` yields **`45`** cancer/tumor series (capturing all `17/17` deep-audited candidates).
- Deep-audited **`17`** cancer/tumor candidates live on NCBI GEO HTTPS FTP (`*_series_matrix.txt.gz` metadata header up to `!series_matrix_table_begin`, live `HEAD Content-Length / 1e6`, and `<= 96 KB` streaming byte-range prefix read of processed beta files verifying `cg########` probe IDs and `[0,1]` beta values): **`6` QUALIFIED** (`3` EPIC `GPL21145`, `3` HM450K `GPL13534`), **`3` PARTIAL** (no varying public tumor target in GEO series matrix), and **`8` DISQUALIFIED** (blood leukocytes, `< 400` primary tumors, multi-entity pan-tumor atlases, or overlapping meta-analysis).
- Verified live Illumina GEO platform manifests via `<= 96 KB` streaming prefix reads:
  - **`GPL21145` (Infinium MethylationEPIC, `47` columns, first probe `cg07881041`):** verified **`18`** regulatory/genomic annotation columns (`UCSC_RefGene_Name, UCSC_RefGene_Accession, UCSC_RefGene_Group, UCSC_CpG_Islands_Name, Relation_to_UCSC_CpG_Island, Phantom4_Enhancers, Phantom5_Enhancers, DMR, 450k_Enhancer, HMM_Island, Regulatory_Feature_Name, Regulatory_Feature_Group, DNase_Hypersensitivity_NAME, DNase_Hypersensitivity_Evidence_Count, OpenChromatin_NAME, OpenChromatin_Evidence_Count, TFBS_NAME, TFBS_Evidence_Count`).
  - **`GPL13534` (HumanMethylation450, `33` columns, first probe `cg00035864`):** verified **`11`** regulatory/genomic annotation columns (`UCSC_RefGene_Name, UCSC_RefGene_Accession, UCSC_RefGene_Group, UCSC_CpG_Islands_Name, Relation_to_UCSC_CpG_Island, Phantom, DMR, Enhancer, HMM_Island, Regulatory_Feature_Name, Regulatory_Feature_Group`).

## 2. Live GEO FTP Metadata & `cg########` Beta-Matrix Audit (`n = 17` Candidates)

| Accession | Total `n` | Primary Tumor `n` | Platform | Verified Beta File (`MB`, first `cg`) | Public Target Metadata & Circularity Risk | Preflight Status |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **`GSE183647`** | `565` | **`565`** | `GPL21145` (EPIC) | `GSE183647_meningioma_betas.csv.gz` (`3,384.1 MB`, `cg07881041`) | WHO_grade_2_3_vs_1 (histopathologic; HKU=365, UCSF=200) (`LOW_histopathologic`) | **QUALIFIED (#1 Primary)** |
| **`GSE190931`** | `1,048` | **`854`** | `GPL21145` (EPIC) | `GSE190931_Matrix_processed.csv.gz` (`5,574.8 MB`, `cg21870274`) | Chromosomal_fusion_any_vs_None (Diagnosis-only n=854 of 1048) (`LOW_genetic_fusion`) | **QUALIFIED (#2 Co-Primary)** |
| **`GSE85212`** | `763` | **`763`** | `GPL13534` (450K) | `GSE85212_Methylation_763samples_SubtypeStudy_TaylorLab_beta_values.txt.gz` (`1,997.2 MB`, `cg00001349`) | Medulloblastoma_subgroup_Group4_vs_other (4 subgroups) (`MODERATE_meth_associated`) | **QUALIFIED (#3 Backup)** |
| **`GSE65362`** | `562` | **`514`** | `GPL13534` (450K) | `GSE65362_Matrixprocessed.txt.gz` (`2,265.9 MB`, `cg00000029`) | WHO_grade_3_vs_1_2 (463 graded of 514 primary; 48 relapse excluded) (`LOW_histopathologic`) | **QUALIFIED (#4 Backup)** |
| **`GSE93646`** | `428` | **`428`** | `GPL13534` (450K) | `GSE93646_processed_data.txt.gz` (`1,798.2 MB`, `cg13869341`) | Histopathologic_pathology_CLA_vs_nonCLA (`LOW_histopathologic`) | **QUALIFIED (#5 Backup)** |
| **`GSE293560`** | `402` | **`402`** | `GPL21145` (EPIC) | `GSE293560_beta_values.txt.gz` (`2,816.8 MB`, `cg14817997`) | WHO_first_glioma_grade_4_vs_2_3 (histopathologic) (`LOW_histopathologic`) | **QUALIFIED (#6 Backup)** |
| `GSE226569` | `694` | `694` | `GPL13534` (450K) | `GSE226569_Methy_ProcessedMatrix.csv.gz` (`1,620.5 MB`, `cg00000165`) | None_in_series_matrix (only Sex=Female, tissue=breast tumor) (`NA_no_target`) | PARTIAL (no public target) |
| `GSE278586` | `499` | `499` | `GPL21145` (EPIC) | `GSE278586_ProcessedData_LUepic_n499.txt.gz` (`2,661.4 MB`, `cg18478105`) | Constant_ERpHER2n_499_of_499 (no varying target in series matrix) (`NA_constant_label`) | PARTIAL (constant label) |
| `GSE276299` | `950` | `950` | `GPL21145` (EPIC) | `GSE276299_beta_950SJ_val*_set.txt.gz` (`3,146.0 MB`, `cg00001583`) | None_in_series_matrix (multi-entity CNS FFPE; Sex only) (`NA_multi_entity_no_target`) | PARTIAL (multi-entity/no target) |
| `GSE281691` | `481` | `0` | `GPL21145` (EPIC) | `GSE281691_HCC_matrix_processed.txt.gz` (`2,677.1 MB`, `cg00000029`) | Peripheral_blood_leukocyte_HCC_case_control (481/481 blood) (`NA_blood`) | DISQUALIFIED (blood) |
| `GSE183920` | `603` | `0` | `GPL21145` (EPIC) | `GSE183920_Matrix_Processed.csv.gz` (`3,517.2 MB`, `cg18478105`) | White_blood_cell_NMIBC_recurrence (603/603 blood) (`NA_blood`) | DISQUALIFIED (blood) |
| `GSE287331` | `446` | `69` | `GPL21145` (EPIC) | `GSE287331_betas_processed.csv.gz` (`2,687.0 MB`, `cg00000029`) | Only_69_breast_tumors (377 benign/normal breast) (`NA_underpowered`) | DISQUALIFIED (`n_tumor < 400`) |
| `GSE225845` | `595` | `224` | `GPL21145` (EPIC) | `GSE225845_tumors_normalized_betas.txt.gz` (`945.1 MB`, `cg18478105`) | Only_224_breast_tumors (371 normal/adj_norm + shifted metadata) (`NA_underpowered`) | DISQUALIFIED (`n_tumor < 400`) |
| `GSE90496` | `2,801` | `2,801` | `GPL13534` (450K) | `GSE90496_beta.txt.gz` (`9,909.3 MB`, `cg00000957`) | Pan_CNS_82plus_entities_reference_atlas (`NA_multi_entity`) | DISQUALIFIED (multi-entity) |
| `GSE109379` | `1,104` | `1,104` | `GPL13534` (450K) | `GSE109379_processed_data.txt.gz` (`391.0 MB`, `cg00000957`) | Pan_CNS_82plus_entities_test_atlas (`NA_multi_entity`) | DISQUALIFIED (multi-entity) |
| `GSE140686` | `1,505` | `1,505` | `13534;21145` | `GSE140686_GPL21145_matrix_processed.txt.gz` (`3,581.3 MB`, `cg00000029`) | Pan_sarcoma_multi_entity_dual_platform (`NA_multi_entity`) | DISQUALIFIED (multi-entity) |
| `GSE130051` | `1,501` | `1,391` | `21145;13534` | `GSE130051_beta_values.csv.gz` (`5,617.6 MB`, `cg00050873`) | Meta_analysis_reaggregating_GSE85212_and_GSE93646 (`NA_duplicate_meta`) | DISQUALIFIED (overlap) |

- **Verified Beta-File Notes:** `GSE93646` uses **`GSE93646_processed_data.txt.gz`** (`1,798.2 MB`; live prefix values `[0.7998, 0.9093, 0.9029]` confirming `[0,1]` processed betas, NOT `GSE93646_non_normalized.txt.gz` raw intensities). `GSE225845` uses **`GSE225845_tumors_normalized_betas.txt.gz`** (`945.1 MB`; companion adjacent-normal file is `591.3 MB`). `GSE140686` uses **`GSE140686_GPL21145_matrix_processed.txt.gz`** (`3,581.3 MB`; companion HM450K split `GSE140686_GPL13534_matrix_processed.txt.gz` is `1,707.3 MB`).

## 3. Simulated Preflight Power, Exact `sqrt(0.60)*se_hm` Calibration & `D207` Estimand Bridge (`07-4`, `13-21`)

All values below are **simulated** (`B_mc = 200` paired Gaussian-copula draws per cell; `seed = 20261208`; baseline `AUC_rand = 0.70`, latent `r_pair = 0.70`; exact paired SE `se_hm_0 = sqrt(2*(1 - r_pair))*se_hm = sqrt(0.60)*se_hm`; zero outcome peeking). At protocol `B_perm = 1,000`, the minimum resolvable one-sided empirical p-value is `1/1001 = 0.000999` (`z >= 3.0905`), comfortably below both `alpha = 0.05` (`m = 1`) and `alpha_eff = 0.0125` (`m = 4`). **`13-21` Variance-Attenuation Disclosure:** Under the exact `sqrt(0.60)*se_hm` denominator, latent predictor correlation `r_pair = 0.70` attenuates slightly through the nonlinear rank/AUROC map (just as in `D207`), yielding null-calibration `mc_sd_over_se0` ratios in `0.928`–`1.271` (and `0.856`–`1.271` across all `25` grid cells). **`D207` (`n >= 621`) Bridge:** Direct 2-term `AUC(Enh) - AUC(Rand)` uses `se_2term = sqrt(0.60)*se_hm`, whereas `D207`'s 4-term double-difference `(AUC(Base+Reg)-AUC(Base)) - (AUC(Base+Rand)-AUC(Base))` carries `2x` variance (`se_4term = sqrt(2)*se_2term`, `MDE_80_4term = sqrt(2)*MDE_80_2term`), shown side-by-side below.

### Table 3A — Cohort `MDE_80` Summary (2-Term Direct Contrast vs Conservative `D207` 4-Term Bridge)

| Cohort Simulation Setting | `n` (`n_pos`) | Exact `se_hm_0` (`sqrt(0.60)*se_hm`) | MC Null SD (`Delta=0`) | Null `mc_sd/se0` | 2-Term `MDE_80` (`m=1` / `m=4`) | `D207` 4-Term `MDE_80` (`m=1` / `m=4`) | Null Type-I (`m=1` / `m=4`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`GSE183647` Full (EPIC)** | `565` (`177`) | `0.01920` | `0.01781` | `0.928` | `0.0443` / `0.0549` | `0.0626` / `0.0777` | `2.5%` / `0.0%` |
| **`GSE183647` UCSF Ext (`07-1`)** | `200` (`63`) | `0.03226` | `0.03360` | `1.041` | `0.0835` / `0.1036` | `0.1181` / `0.1465` | `6.5%` / `3.0%` |
| **`GSE190931` Diag (EPIC)** | `854` (`619`) | `0.01442` | `0.01832` | `1.271` | `0.0456` / `0.0565` | `0.0644` / `0.0799` | `10.0%` / `3.5%` |
| `GSE85212` (HM450K) | `763` (`326`) | `0.01503` | `0.01537` | `1.022` | `0.0382` / `0.0474` | `0.0540` / `0.0670` | `4.5%` / `0.0%` |
| `GSE293560` (EPIC) | `402` (`139`) | `0.02202` | `0.02141` | `0.972` | `0.0532` / `0.0660` | `0.0753` / `0.0933` | `4.5%` / `1.0%` |

### Table 3B — Complete Simulated Power & Unread-Diagnostic Audit (All `25` Cells: `Delta in {0.00, +0.05, +0.08, +0.10, +0.15}`, `mc_sd_over_se0`, & `frac_reaching_b1000_floor`)

| Cohort Simulation Setting | `Delta_true` | MC Mean `Delta` | MC SD `Delta` | `mc_sd_over_se0` | Power/Type-I `m=1` (`0.05`) | Power/Type-I `m=4` (`0.0125`) | `frac_reaching_b1000_floor` (`p<=1/1001`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`GSE183647` Full (EPIC)** | `0.00` (Null) | `-0.00194` | `0.01781` | `0.928` | `2.5%` | `0.0%` | `0.0%` |
| **`GSE183647` Full (EPIC)** | `+0.05` | `+0.04901` | `0.01840` | `0.958` | `84.0%` | `59.5%` | `27.5%` |
| **`GSE183647` Full (EPIC)** | `+0.08` | `+0.08007` | `0.01867` | `0.972` | `99.5%` | `97.0%` | `87.5%` |
| **`GSE183647` Full (EPIC)** | `+0.10` | `+0.09926` | `0.01644` | `0.856` | `100.0%` | `100.0%` | `99.0%` |
| **`GSE183647` Full (EPIC)** | `+0.15` | `+0.15022` | `0.01831` | `0.954` | `100.0%` | `100.0%` | `100.0%` |
| **`GSE183647` UCSF Ext (`07-1`)** | `0.00` (Null) | `+0.00127` | `0.03360` | `1.041` | `6.5%` | `3.0%` | `0.0%` |
| **`GSE183647` UCSF Ext (`07-1`)** | `+0.05` | `+0.04839` | `0.03292` | `1.020` | `43.5%` | `20.5%` | `5.0%` |
| **`GSE183647` UCSF Ext (`07-1`)** | `+0.08` | `+0.08132` | `0.03176` | `0.984` | `82.0%` | `61.5%` | `30.0%` |
| **`GSE183647` UCSF Ext (`07-1`)** | `+0.10` | `+0.10091` | `0.02908` | `0.901` | `95.5%` | `79.0%` | `50.5%` |
| **`GSE183647` UCSF Ext (`07-1`)** | `+0.15` | `+0.15004` | `0.03142` | `0.974` | `100.0%` | `100.0%` | `93.5%` |
| **`GSE190931` Diag (EPIC)** | `0.00` (Null) | `+0.00110` | `0.01832` | `1.271` | `10.0%` | `3.5%` | `1.0%` |
| **`GSE190931` Diag (EPIC)** | `+0.05` | `+0.04974` | `0.01596` | `1.107` | `95.5%` | `88.5%` | `60.0%` |
| **`GSE190931` Diag (EPIC)** | `+0.08` | `+0.08006` | `0.01511` | `1.048` | `100.0%` | `100.0%` | `99.0%` |
| **`GSE190931` Diag (EPIC)** | `+0.10` | `+0.10087` | `0.01602` | `1.111` | `100.0%` | `100.0%` | `100.0%` |
| **`GSE190931` Diag (EPIC)** | `+0.15` | `+0.15102` | `0.01586` | `1.100` | `100.0%` | `100.0%` | `100.0%` |
| `GSE85212` (HM450K) | `0.00` (Null) | `-0.00189` | `0.01537` | `1.022` | `4.5%` | `0.0%` | `0.0%` |
| `GSE85212` (HM450K) | `+0.05` | `+0.05031` | `0.01578` | `1.050` | `94.5%` | `87.0%` | `61.0%` |
| `GSE85212` (HM450K) | `+0.08` | `+0.08080` | `0.01470` | `0.978` | `100.0%` | `100.0%` | `99.0%` |
| `GSE85212` (HM450K) | `+0.10` | `+0.09854` | `0.01562` | `1.039` | `100.0%` | `100.0%` | `100.0%` |
| `GSE85212` (HM450K) | `+0.15` | `+0.15071` | `0.01421` | `0.945` | `100.0%` | `100.0%` | `100.0%` |
| `GSE293560` (EPIC) | `0.00` (Null) | `-0.00230` | `0.02141` | `0.972` | `4.5%` | `1.0%` | `0.0%` |
| `GSE293560` (EPIC) | `+0.05` | `+0.05052` | `0.02062` | `0.936` | `74.5%` | `58.5%` | `18.0%` |
| `GSE293560` (EPIC) | `+0.08` | `+0.07892` | `0.02272` | `1.031` | `98.5%` | `92.5%` | `67.0%` |
| `GSE293560` (EPIC) | `+0.10` | `+0.10008` | `0.02101` | `0.954` | `100.0%` | `99.5%` | `94.5%` |
| `GSE293560` (EPIC) | `+0.15` | `+0.15111` | `0.02177` | `0.988` | `100.0%` | `100.0%` | `100.0%` |

## 4. Prospective Wave 58 GO / NO-GO Protocol (`12-2`, `12-4`)

- **Decision:** **GO** for Wave 58 execution on **`#1 GSE183647`** (`n = 565` EPIC meningiomas, WHO Grade `2+3` vs `1`, built-in cross-institution `HKU n=365 -> UCSF n=200` external test per `07-1`; `m = 4` `MDE_80` = `0.0549` 2-term / `0.0777` conservative `D207` 4-term) paired with **`#2 GSE190931`** (`n = 854` diagnostic EPIC pediatric AML, chromosomal fusion vs `None`, exceeding `D207`'s `n >= 621` threshold; `m = 4` `MDE_80` = `0.0565` 2-term / `0.0799` conservative `D207` 4-term), satisfying `D207`'s two-independent-cohort standard with non-methylation ground-truth endpoints.
- **Primary Estimand:** Direct 2-term paired contrast `AUC(Enh) - AUC(Rand)` plus incremental-over-baseline 4-term bridge `(AUC(Base+Enh)-AUC(Base)) - (AUC(Base+Rand)-AUC(Base))` of `Phantom5_Enhancers`+`DMR` probes over matched random CpG subsets stratified by `Relation_to_UCSC_CpG_Island`, Infinium probe type, and training-fold variance decile.
- **Mandatory Matched Null (`12-4`):** `B = 1,000` matched random CpG-set permutations (`floor p = 0.000999`) plus `B = 200` within-institution label permutations stored as `is_control == true` in PSV; every positive metric must report its exact matched-null share (`%`) on the same data.

## Opposite findings

1. **Several high-profile `n >= 400` cancer-titled GEO EPIC studies fail primary-tumor qualification on direct metadata inspection:** Both `GSE281691` (`n = 481`, liver cancer) and `GSE183920` (`n = 603`, bladder cancer) profile **peripheral blood leukocytes**, not primary tumor DNA; `GSE287331` (`n = 446`) and `GSE225845` (`n = 595`) contain only `69` and `224` breast tumors respectively (`< 400`), and `GSE225845` exhibits shifted series-matrix characteristic columns.
2. **Large breast-tumor GEO cohorts (`GSE226569` `n = 694`, `GSE278586` `n = 499`) lack varying public clinical/subtype endpoints in GEO series matrices:** Both host valid `cg########` beta matrices, but `GSE226569` exposes only `Sex=Female` and `GSE278586` holds constant `ERpHER2n` across all `499` samples, preventing self-contained public GEO evaluation without external controlled-access phenotype linkage.
3. **Cross-institution external testing inside `GSE183647` (`UCSF n = 200`) is underpowered for small `+0.05` excess and under the conservative `D207` 4-term estimand:** Simulated 2-term power on the `n = 200` UCSF external split is only `43.5%` (`m = 1`) / `20.5%` (`m = 4`) at `+0.05` (with only `5.0%` reaching the `B = 1,000` floor), reaching `82.0%` (`m = 1`) / `61.5%` (`m = 4`) at `+0.08` and `95.5%` (`m = 1`) / `79.0%` (`m = 4`) at `+0.10`, while its conservative `D207` 4-term `m = 4` `MDE_80` is `0.1465` (`> 0.10`); full-cohort (`n = 565`) CV plus `GSE190931` (`n = 854`) are required to detect `+0.05`–`+0.08` enhancer excess.
4. **Processed EPIC beta matrices are large (`2.8`–`5.6 GB` gzipped):** Wave 58 execution must stream `GSE183647_meningioma_betas.csv.gz` (`3,384.1 MB`) and `GSE190931_Matrix_processed.csv.gz` (`5,574.8 MB`) line-by-line rather than loading full dense float64 matrices into RAM simultaneously.
5. **Naive Hanley–McNeil z-test Type-I inflation under `72.5%/27.5%` class imbalance (`13-21`):** On `GSE190931` (`n = 854`, `n_pos = 619`, `n_neg = 235`), exact `sqrt(0.60)*se_hm` underestimates empirical MC null SD (`mc_sd_over_se0 = 1.271`, naive z-test Type-I `10.0%` at `m = 1`, `3.5%` at `m = 4`, `1.0%` at the `B = 1,000` floor), mirroring `D207`'s `13-21` latent-to-metric correlation attenuation plus Hanley–McNeil `Q1/Q2` class-imbalance asymmetry. Wave 58 therefore uses empirical `B = 1,000` permutation p-values and MC-calibrated `MDE_80` (`0.0565` 2-term / `0.0799` 4-term) rather than naive asymptotic z-tests.

## Exploratory Scope & Limitations

This package is strictly **Exploratory** metadata inventory and simulated preflight power calibration on public NCBI GEO series and Illumina platform manifests. Zero empirical methylation beta values were correlated with biological labels, and all power estimates depend on the `D207` paired Gaussian-copula assumption (`AUC_rand = 0.70`, `r_pair = 0.70`, exact `se_hm_0 = sqrt(0.60)*se_hm` for 2-term contrast and `sqrt(2)*se_hm_0` for 4-term bridge). Real enhancer-vs-random probe correlations, FFPE vs cryopreserved technical batch effects, and probe missingness will be measured empirically only in Wave 58 under the specified matched-null protocol. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made.

## Corrections after review

Round REV-2026-12-09-01 read the embedded 63-line verifier (urllib GET to NCBI GEO and eutils, a bounded zlib read of the first 96 KB of beta files; no writes; hash matches) and ran it live: PASS (145 live GEO series on GPL13534 and GPL21145, 5/5 beta files with cg-prefixed probes in [0,1], 2/2 series matrices, 2/2 Illumina manifests, 1277 rows, difference 0). At source I recounted the sample lists in the GEO series matrices: GSE183647 565, GSE190931 1048 (the package restricts it to 854 diagnosis samples), GSE339236 410, all as stated. Reading: this answers 12-2 as asked (a named n >= 400 cohort and a preflight before any panel); it reads no methylation-versus-outcome value. The GO rests on simulated power under an assumed paired correlation of 0.70 and a random-CpG baseline of AUROC 0.70, so it says the cohorts are large enough if those assumptions hold, not that an enhancer effect exists. The next step is a pre-registration with its own threshold, not a panel.
