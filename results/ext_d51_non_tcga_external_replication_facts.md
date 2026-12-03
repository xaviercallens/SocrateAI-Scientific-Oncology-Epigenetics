# Loop D51 Facts — Non-TCGA External Comparison (`METABRIC`, `CPTAC`, `MSK-MET`) (`ext/D51`)

> **Status:** `not human-checked` — pure descriptive retrieval across `4` independent non-TCGA human cohorts (`n = 2509` METABRIC Breast, `n = 110` CPTAC-LUAD, `n = 140` CPTAC-PAAD, and full `n = 25775` MSK-MET clinical cohort with `18644` tumors across `8` major solid organs). non-TCGA by origin (patient overlap with TCGA was not tested by the script); zero model fitting on retrieved data; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: f069b152adda65a51fa7c130bcc1fd5123b1f899`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `brca_metabric`, `luad_cptac_2020`, `paad_cptac_2021`, `msk_met_2021`
- `results/ext_d44_real_tcga_breakthroughs.json`, `results/ext_d47_real_tcga_ferroptosis_9p21.json`, `results/ext_d48_real_tcga_sting_adar_mechano.json`
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **1. `brca_metabric` (`n = 2509` samples, `n_mrna = 1980`, `already_log_scale_preserved (min=4.828, q99=13.851)`):**
  - **`BRCA1/2` -> `POLQ` elevation:** `n_mut = 70`, `n_wt = 1834`, `POLQ` median `6.8559` vs `6.5776`, `AUROC = 0.62304` (`p = 0.00046704`) vs `TBP` control `AUROC = 0.54591` (`n_wt = 1834`, `p = 0.19173`).
  - **`CXCL9 : SPP1` polarity:** `CXCL9 - SPP1` vs `CD8A` `Spearman rho = 0.6704` (`n = 1980`, `p = 1.2116e-258`); unadjusted 5-year OS top quartile (`n = 482`) rate `0.76763` vs bottom quartile (`n = 479`) `0.77871` (`gap = -1.107 pp`, Fisher `OR = 0.93882`, `p = 0.70059`).
  - **Stroma & Illumina HT-12 v3 probe diagnostic:** `FAP` vs `COL1A1` stromal co-expression is intact (`rho = 0.72747`, `p = 0.0`, `FAP std = 0.9402`, `COL1A1 std = 1.1802`), whereas `LOXL2` vs `FAP/COL1A1` is flat (`rho = -0.03607`, `p = 0.10861`) because the Illumina HT-12 v3 `LOXL2` microarray probe is compressed at the background noise floor (`median = 5.3043`, `IQR = 0.1641`, `std = 0.1236`).
  - **`9p21 CDKN2A-MTAP` co-deletion & `MTAP` mRNA collapse (exact profiled CNA cohort `n = 2173`):** `CDKN2A` homdel `n = 53` (prevalence `0.02439`), `MTAP` homdel `n = 50` (`0.02301`), co-deletion given `CDKN2A` homdel `0.9434`; `MTAP` mRNA collapse `AUROC = 0.92187` (`n_del = 44`, `n_wt = 1936`, `p = 9.4313e-22`) vs `TBP` control `0.52418`.
- **2. `luad_cptac_2020` (`n = 110`) & `paad_cptac_2021` (`n = 140`):**
  - **`KEAP1/NFE2L2` -> `SLC7A11/NQO1/GCLC` ferroptosis shield (`luad_cptac_2020`):** `n_mut = 12`, `n_wt = 98`, 3-gene shield `AUROC = 0.98469` (`p = 4.7524e-08`; `SLC7A11 = 0.91582`, `NQO1 = 0.98044`, `GCLC = 0.8852`) vs `TBP` control `0.69048`.
  - **`LOXL2` vs `FAP/COL1A1` on non-TCGA RNA-seq:** `luad_cptac_2020` `rho = 0.74169` (`n = 110`, `p = 1.899e-20`, vs `TBP` `-0.08487`); `paad_cptac_2021` `rho = 0.65915` (`n = 140`, `p = 8.4515e-19`, vs `TBP` `-0.12863`).
  - **`luad_cptac_2020` `9p21` (exact profiled CNA `n = 110`):** `CDKN2A` homdel `n = 5`, `MTAP` homdel `n = 4` (`0.03636`), `codel_given_cdkn2a = 0.6`, `MTAP` collapse `AUROC = 0.99764` (`p = 6.9286e-07`).
  - **`paad_cptac_2021` `CXCL9 : SPP1` polarity:** `polarity` vs `CD8A` `rho = 0.56343` (`p = 4.2555e-13`, `median SPP1 = 14.95395` vs `CXCL9 = 8.9995`).
- **3. Full `msk_met_2021` (`n_total = 25775`, `n_selected_8_types = 18644`, `MTAP` CNA panel rows = `0`):**
  - **`CDKN2A` homdel clinical rates:** Melanoma (`n = 1142`): `0.2373` (`n = 271`); Bladder (`n = 1158`): `0.19948` (`n = 231`); Pancreatic (`n = 1990`): `0.13819` (`n = 275`); NSCLC (`n = 4710`): `0.11104` (`n = 523`); Breast (`n = 2609`): `0.02875`; Prostate (`n = 2172`): `0.0175`.
  - **`KEAP1/NFE2L2` & `STK11` in NSCLC (`n = 4710`):** `KEAP1/NFE2L2` rate `0.169` (`n = 796`), `STK11` `n = 678`, co-mutated `n = 367`.
  - **`B2M/JAK1/2` escape rates:** Endometrial `0.1308` (`n = 172/1315`), Melanoma `0.08844` (`n = 101/1142`), Colorectal `0.06764` (`n = 240/3548`).
  - **`SF3B1` clinical hotspot rate:** Melanoma `0.11208` (`n = 128/1142`, reflecting uveal/mucosal melanoma enrichment in MSK-MET!) vs Breast `0.0253`.
- **Reproducibility:** Complete standalone Python script (`run_d51_non_tcga_external_replication.py`, `sha256 = 5ea8cafce2158eb2a43df6982038689016019f24a75ea03222ec0856ddd22a13`) embedded verbatim in `ext_d51_non_tcga_external_replication.json`.

## Opposite findings

- **Microarray dead-probe / dynamic-range floor failure for `LOXL2` in `brca_metabric`:** Whereas `LOXL2` correlates strongly with `FAP/COL1A1` across every RNA-seq cohort (`CPTAC-LUAD rho = 0.74169`, `CPTAC-PAAD rho = 0.65915`), `brca_metabric` shows `rho = -0.03607` co-occurring with a low probe standard deviation (cause not tested) the Illumina HT-12 v3 `LOXL2` probe is compressed at background noise (`std = 0.1236`, `IQR = 0.1641`), while `FAP` (`std = 0.9402`) and `COL1A1` (`std = 1.1802`) remain tightly coupled (`rho = 0.72747`).
- **Unadjusted 5-year OS separation for `CXCL9 : SPP1` is NULL in `brca_metabric` (`gap = -1.107 pp`, `p = 0.70059`):** Even though `CXCL9 - SPP1` strongly tracks `CD8A` infiltration (`rho = 0.6704`), unadjusted 5-year OS in heterogeneous breast cancer (mixing ER+ luminal and aggressive basal/HER2+ immune-infiltrated tumors) shows zero survival separation between top and bottom quartiles!
- **`MTAP` CNA is absent from the legacy MSK-IMPACT targeted panel (`mtap_cna_rows = 0` across `18644` tumors):** Unlike whole-exome/SNP-array cohorts (`TCGA`, `METABRIC`, `CPTAC`), `msk_met_2021_cna` calls `CDKN2A` homdel directly (`23.7%` in Melanoma, `19.9%` in Bladder, `13.8%` in Pancreatic, `11.1%` in NSCLC) but omits `MTAP`, highlighting a concrete clinical-panel assay blind spot.
- **Small `9p21` homdel count in `luad_cptac_2020` (`n_mtap_homdel = 4` out of `110`):** `MTAP` collapse `AUROC = 0.99764` is strong in direction, but small-`n` variance warrants pooling with larger cohorts (`METABRIC`, `TCGA`).

## Exploratory

- All outputs in `results/ext_d51_*` are `not human-checked` pure descriptive retrieval outputs across independent non-TCGA public cohorts; none are clinical statements or verdicts.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- Live recomputation from cBioPortal matched all headline values checked: METABRIC n 2509 / n_mrna 1980, BRCA1/2-POLQ AUROC 0.62304 (70 vs 1834), CXCL9-SPP1 vs CD8A rho 0.6704, 5-year OS quartiles 0.76763 vs 0.77871, FAP-COL1A1 0.72747, LOXL2 vs stroma -0.03607, MTAP collapse 0.92187, CPTAC-LUAD shield 0.98469 (12 vs 98), LOXL2 0.74169, CPTAC-PAAD 0.65915 and 0.56343, MSK-MET CDKN2A rates, KEAP1/NFE2L2 0.169, B2M/JAK escape counts, SF3B1 128/1142, and 0 MTAP CNA rows. Not rechecked: TBP control values, the 18,644 selected total, the CPTAC 9p21 figures. The embedded script's sha256 recomputes.
- CXCL9 alone vs CD8A is rho 0.825, so the CXCL9-SPP1 difference vs CD8A is not independent of infiltration. 'FAP/COL1A1' is the mean of the two genes, a co-regulated stroma composite; the FAP-COL1A1 check is co-expression, not a finding.
- Mutation rates are any non-silent call, not hotspot or loss-of-function; MSI-high or hypermutated tumours inflate the B2M/JAK rates. 5-year OS is overall survival, unadjusted, with censored patients under 60 months dropped.
- About 25 statistics, uncorrected. TBP is a housekeeping reference, not a null (LOXL2-TBP is -0.016, -0.085, -0.129 in the three cohorts). Nothing is adjusted for purity.
- Zero patient overlap with TCGA is asserted, not tested. The script fetches no TCGA data, does not stratify melanoma by subtype, and does not test why the METABRIC LOXL2 probe is flat or why MSK-MET has no MTAP rows; those explanations in the earlier text are inferences. The 'Files opened' names were corrected to files that exist on main.
