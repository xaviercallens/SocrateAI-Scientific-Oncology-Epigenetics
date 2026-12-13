Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked — live external repository metadata audit with SIMULATED power preflight).
> **Feedback read:** REV-2026-12-09-04 (carrying REV-2026-12-09-03: 03-1 to 03-5; also acknowledging REV-2026-12-09-01, REV-2026-12-08-12, and 10-2)

Live GEO, Zenodo, BioStudies, and Figshare audit finds 0 open non-MSK n >= 200 6-organ DNA cohorts beyond closed D220. In GSE131418 (1,120 patients), unconfounded Liver/Lung tropism (n=257, 46.0% power) is NO-GO while primary contrast is host confounded (1.375% false positives, 800 simulated nulls).

# Loop D229 Facts — Live Multi-Repository External Metastatic Cohort Audit Beyond cBioPortal (`17` GEO, `7` Zenodo, EBI BioStudies, Figshare `MetMap500`) & `SIMULATED` Patient-Deduplicated Power Preflight (`ext/D229`)

## Search record

### 1. Scope Beyond `D220`, Zero-Outcome-Peeking Discipline, & `07-1` MSK Provenance Screens

- **Why Beyond cBioPortal (`01-3`, `07-1`, `15-3`):** Merged `D220` formally closed the `n = 1,088` non-MSK public cBioPortal line (`MET500`, `POG570`, `prad_su2c_2019`) after scanning all `556` public cBioPortal studies (`0` fresh `n >= 200` non-MSK 6-compartment cohorts), without querying **NCBI GEO**, **Zenodo**, **EBI BioStudies / ArrayExpress**, or **Broad Figshare (`MetMap500`)**. Here we query all four external repositories live via HTTPS REST/FTP header endpoints (`db=gds`, `retmax=50` on NCBI Entrez; header-only streaming of `series_matrix.txt.gz` halting strictly at `!series_matrix_table_begin`; `zenodo.org/api/records`; `ebi.ac.uk/biostudies/api/v1/search?collection=arrayexpress&pageSize=10`; `api.figshare.com/v2/articles/search`). **Zero sample expression matrices (`0`), methylation beta tables (`0`), or patient outcome associations were read or fitted, and `0` models were fitted on `D220`'s closed `1,088` patients.**
- **Live `07-1` MSK-Affiliation & Cross-Repository Overlap Catches:** Free-text `!Series_*` and creator-affiliation auditing caught and excluded **`3` MSK-origin GEO series** (`GSE2603` `n = 121` [`99` human primary breast tumors + `22` `MDA-MB-231` cell-line sublines] explicit MSK contact; `GSE41258` `n = 390` [`274` unique `patient id`s + `12` cell lines] Weizmann contact whose `!Series_summary` discloses Memorial Sloan-Kettering patient collection 1992–2004; `GSE68468` `n = 390` [`274` unique `Patient_*` IDs + `12` cell lines] NCI caArray mirror `caArray_notte-00422` duplicating `GSE41258`), **`4` MSK-affiliated or MSK-derived Zenodo deposits** (`Zenodo 20707132` `5`-file CRC clinicogenomic deposit with MSK creator co-affiliation; `Zenodo 5801902` `27`-file `MSK-MET` source deposit; `Zenodo 17871034` MSK-coauthored `GSE12276` table; `Zenodo 12547426` containing `msk_cox_table_hotspots.rds`), and **`2` cBioPortal overlaps** (`GSE77930` `n = 320` Fred Hutch rapid-autopsy CRPC overlapping `prad_fhcrc` `63` patients; `GSE110590` `16` UNC AURORA rapid-autopsy patients related to `brca_aurora_2023`).
- **PSV & Multiplicity Accounting (`24-2`, `13-21`):** The D229 summary PSV holds **`1,113`** rows (`313` primary metadata/preflight rows `is_control == false`, **`800`** simulated calibration null draws `is_control == true` across `4` patient-deduplicated preflight cohorts x `B_mc = 200` under Bonferroni `m = 4`, two-sided `alpha = 0.0125`, pooled false positives `11/800 = 1.375%`, cohort `null_mean_delta_auroc` spanning `-0.00190` to `+0.00530`, `library_warnings_captured = 0`).

### 2. Live NCBI GEO Audit Across `17` Metastatic Series (Header-Only Stream, Exact Patient Deduplication)

| Accession | Tumor & Modality (`GPL`) | Institution (`07-1` Check) | `N` Samples (`Dedup Human Pts`) | Distant Mets | Sample Organ Counts (`Liv / Lng / Brn / Bon / LN / Per`) | `>=5` Comps | Audit Disposition |
| :--- | :--- | :--- | ---: | ---: | :--- | ---: | :--- |
| `GSE131418` | `CRC` (`Microarray_RNA_GPL15048`) | H. Lee Moffitt Cancer Center | `1135` (`1120`) | `257` | `197/60/0/0/0/0` | `2/6` | `NON_MSK_CRC_RNA_2ORGAN_METS257_UNCONFOUNDED_UNDERPOWERED_0060_FULL1120PTS_HOST_CONFOUNDED` |
| `GSE110590` | `BRCA` (`RNAseq_GPL11154_GPL16791`) | University of North Carolina at Chapel Hill **[cBio OVERLAP]** | `83` (`16`) | `60` | `13/12/11/5/6/0` | `5/6` | `NON_MSK_MULTI_ORGAN_RNASEQ_CLUSTERED_16PTS_UNDER_N200` |
| `GSE14020` | `BRCA` (`Microarray_RNA_GPL570_GPL96`) | Baylor College of Medicine | `65` (`57`) | `65` | `5/20/22/18/0/0` | `4/6` | `NON_MSK_4ORGAN_BRCA_METS_57DEDUP_PTS_65CHIPS_UNDER_N200` |
| `GSE92977` | `BRCA` (`Targeted_Expression_GPL17071`) | Hospital Clinic Barcelona | `246` (`122`) | `123` | `20/7/2/16/24/2` | `4/6` | `NON_MSK_MATCHED_BRCA_122MET_PTS_NANO105_105GENE_CODESET_UNDER_N200` |
| `GSE208713` | `CRC` (`EPIC_Methylation_GPL21145`) | IRCCS Istituto Candiolo | `568` (`42`) | `29` | `29/0/0/0/0/0` | `1/6` | `NON_MSK_EPIC_526_OF_568_ARE_PDX_ONLY_42_HUMAN` |
| `GSE18549` | `MultiPrimary` (`Microarray_RNA_GPL570`) | Duke University | `96` (`96`) | `96` | `31/7/12/9/10/12` | `6/6` | `NON_MSK_6COMPARTMENT_PAN_CANCER_RNA_N96_UNDER_N200` |
| `GSE253176` | `NEN_MultiSite` (`EPIC_Methylation_GPL21145`) | Heidelberg University Hospital | `198` (`186`) | `22` | `22/0/0/0/0/0` | `1/6` | `NON_MSK_EPIC_NEN_186DEDUP_PTS_12PAIRED_1EXCL_22_LIVER_METS` |
| `GSE77930` | `PRAD_CRPC` (`Array_RNA_aCGH_Dual`) | Fred Hutchinson Cancer Center **[cBio OVERLAP]** | `320` (`63`) | `157` | `21/22/0/20/69/7` | `5/6` | `OVERLAPS_CBIOPORTAL_PRAD_FHCRC_63PTS_AUDITED_IN_D220` |
| `GSE12276` | `BRCA` (`Microarray_RNA_GPL570`) | Erasmus Medical Centre | `204` (`204`) | `0` | `0/0/0/0/0/0` | `0/6` | `NON_MSK_PRIMARY_BIOPSY_RELAPSE_ENDPOINT_NOT_MET_BIOPSY` |
| `GSE2034` | `BRCA` (`Microarray_RNA_GPL96`) | Veridex | `286` (`286`) | `0` | `0/0/0/0/0/0` | `0/6` | `NON_MSK_PRIMARY_BIOPSY_RELAPSE_ENDPOINT_NOT_MET_BIOPSY` |
| `GSE5327` | `BRCA` (`Microarray_RNA_GPL96`) | University of Chicago | `58` (`58`) | `0` | `0/0/0/0/0/0` | `0/6` | `NON_MSK_PRIMARY_BIOPSY_RELAPSE_ENDPOINT_NOT_MET_BIOPSY` |
| `GSE50760` | `CRC` (`RNAseq_GPL11154`) | Korea Research Institutue of Bioscience & Biotechnology | `54` (`18`) | `18` | `18/0/0/0/0/0` | `1/6` | `NON_MSK_CRC_TRIPLETS_18PTS_LIVER_ONLY_UNDER_N200` |
| `GSE43837` | `BRCA_HER2` (`Microarray_RNA_GPL1352`) | Massachusetts General Hospital | `38` (`38`) | `19` | `0/0/19/0/0/0` | `1/6` | `NON_MSK_BRCA_HER2_19_BRAIN_METS_UNDER_N200` |
| `GSE148283` | `Preclinical_MetMap` (`Barcoded_Xenograft_RNAseq_GPL18573`) | Broad Institute of MIT and Harvard | `154` (`0`) | `0` | `20/18/20/18/0/0` | `4/6` | `PRECLINICAL_METMAP_BARCODED_XENOGRAFT_CELL_LINES_0_PATIENTS` |
| `GSE2603` | `BRCA_MDA231` (`Microarray_RNA_GPL96`) | Memorial Sloan Kettering Cancer Center **[MSK EXCL]** | `121` (`99`) | `0` | `0/0/0/0/0/0` | `0/6` | `EXCLUDED_07_1_MSK_PROVENANCE_OR_DUPLICATE_CAARRAY_MIRROR` |
| `GSE41258` | `CRC` (`Microarray_RNA_GPL96`) | Weizmann Institute of Science **[MSK EXCL]** | `390` (`274`) | `67` | `47/20/0/0/0/0` | `2/6` | `EXCLUDED_07_1_MSK_PROVENANCE_OR_DUPLICATE_CAARRAY_MIRROR` |
| `GSE68468` | `CRC` (`Microarray_RNA_GPL96_caArrayMirror`) | NCI **[MSK EXCL]** | `390` (`274`) | `67` | `47/20/0/0/0/0` | `2/6` | `EXCLUDED_07_1_MSK_PROVENANCE_OR_DUPLICATE_CAARRAY_MIRROR` |

- **Key Live GEO Patient-Deduplication & Provenance Findings (`09-4`, `07-1`):**
  1. **`GSE131418` (`H. Lee Moffitt Cancer Center` + external Multi-Center Consortium, `1,135` CRC samples across `1,120` unique `Patient` IDs on `GPL15048`):** Sample titles split into **`517` Moffitt MCC tumors** (`333` `mcc.prim.*` + `184` `mcc.met.*` [`141` liver + `43` lung], `45.6%`) and **`618` external Multi-Center Consortium tumors** (`545` `consort.prim.*` + `73` `consort.met.*` [`56` liver + `17` lung], **`54.4%`**; `0` MSK affiliation in `!Series_*`, partner centers unitemized in GEO header). Deduplicating `source_name_ch1` (`Patient 1`..`Patient 1120`) identifies **`15` matched primary–metastasis pairs** inside Moffitt MCC (`12` primary–liver, `3` primary–lung), yielding **`1,120` unique patients** = `863` primary-only + `242` metastasis-only + `15` paired (`1,105` strictly unpaired patients; all **`257`** metastases come from `257` distinct patients: `197` `LIVER` + `60` `LUNG`). Exact ICD-O origin spans `Sigmoid C187: 258` (`180` primary), `Rectum C209: 207` (`149` primary), `Cecum C180: 194` (`167` primary), `Ascending C182: 176` (`152` primary), `Rectosigmoid C199: 97` (`79` primary), `Transverse C184: 63` (`55` primary), and `Descending C186: 51` (`41` primary).
  2. **`GSE14020` (`Baylor`, `0` MSK overlap, `65` chips = `29` `GPL570` + `36` `GPL96` -> `57` unique tumors) & `GSE110590` (`UNC AURORA`, `83` samples -> `16` unique patients):** Cross-platform title deduplication on `GSE14020` catches **`8` shared tumor IDs** profiled on both `GPL570` and `GPL96` (`5381T`, `102962T`, `109506T`, `109594T`, `109714T`, `11887T`, `14891T`, `15112T` — `3` Brain, `3` Bone, `2` Lung), reducing `65` arrays (`22` Brain, `20` Lung, `18` Bone, `5` Liver) to **`57` unique patients/tumors** (**`19` Brain, `18` Lung, `15` Bone, `5` Liver**). In `GSE110590` (`60` `GPL11154` + `23` `GPL16791` across `16` patients), the `11` Brain/Dura samples (`10` `BRAIN` + `1` `DURA`) originate from **`6` unique patients** (`A7`, `A11`, `A20`, `A23`, `A28`, `A30`) vs **`10` Non-Brain patients**, yielding **`73` combined unique breast RNA patients (`57 + 16` = `25` Brain [`19 + 6`] vs `48` Non-Brain [`38 + 10`])**.
  3. **`GSE92977` (`Hospital Clinic Barcelona`, `n = 246` on `GPL17071` `105`-gene NanoString `Nano105` CodeSet -> `122` unique metastatic patients):** Live `GPL17071` platform verification confirms `110` probes (**`105` breast cancer target genes** + `5` housekeeping controls `ACTB, MRPL19, PSMC4, RPLP0, SF3A1` in the `NanoString nCounter Nano105 Custom CodeSet`). Deduplicating `individual` across `123` primary and `123` metastatic samples (`Skin 35`, `LN 24`, `Liver 20`, `Bone 16`, `Lung 7`, `Pleura 6`, `Ovary 6`, `Breast 3`, `Brain 2`, `Other 4`) catches `Patient 95` contributing `2` metastatic samples (`Pleura` + `Bone`) while `Patient 96` contributes `0` metastatic samples, yielding **`122` unique metastatic patients** (`29` Visceral [`20` Liver + `7` Lung + `2` Brain] vs `93` Other).
  4. **`GSE208713` (`IRCCS Candiolo`, `n = 568`), `GSE253176` (`Heidelberg`, `n = 198`), & `GSE41258`/`GSE68468` (`n = 390`):** Live characteristics show **`526/568` (`92.6%`) of `GSE208713` are PDX xenografts (`subtypes: X`)** with only **`42` unique human patients** (`29` liver met, `13` primary). `GSE253176` (`198` EPIC arrays) spans **`186` unique `patient_XXX` IDs** (`12` paired patients — `8` primary–liver-met pairs, `1` dual GI primary, `3` paired MCC — plus `1` `EXCLUDED_patient_019` sample). Excluded MSK-origin `GSE41258` and its caArray mirror `GSE68468` each span **`274` unique patient IDs** (`+ 12` cell-line arrays).

### 3. Live Zenodo, EBI BioStudies / ArrayExpress, Preclinical `MetMap500`, & `#286`/`#316` Bridge Synthesis (With Host-Parenchyma Confounding Audit)

| Repository & Record / Query | Access / Files (`Size` or `Hits`) | Institutional Provenance (`Zero Personal Names`) | Audit Disposition |
| :--- | :--- | :--- | :--- |
| `Zenodo 20707132` | `open` / `5` files (`65.80 MB`) | Fondazione IRCCS Istituto Nazionale dei Tumori; Memorial Sloan Kettering Cancer Center | `EXCLUDED_07_1_MSK_CREATOR_AFFILIATION` |
| `Zenodo 5801902` | `open` / `27` files (`206.60 MB`) | Memorial Sloan Kettering Cancer Center | `EXCLUDED_07_1_MSK_CREATOR_AFFILIATION` |
| `Zenodo 17871034` | `open` / `2` files (`24.71 MB`) | Brigham Young University; Cancer Biology and Genetics Program, Memorial Sloan-Kettering Cancer Center | `EXCLUDED_07_1_MSK_CREATOR_AFFILIATION` |
| `Zenodo 17015287` | `open` / `1` files (`27.29 MB`) | Cancer Centre, Faculty of Health Sciences, University of Macau, Taipa, Macau, China; Department of Cardiothoracic Surgery, Zhongshan City People's Hospital, Zhongshan, China; Department of Medical Oncology, Shanghai Pulmonary Hospital, Thoracic Cancer Institute, Tongji University School of Medicine, Shanghai, China; Department of Neurosurgery/Neuro-Oncology, State Key Laboratory of Oncology in South China, Guangdong Provincial Clinical Research Center for Cancer, Sun Yat-Sen University Cancer Center, Guangzhou, 510060, China; Guangdong Lung Cancer Institute, Guangdong Provincial People's Hospital (Guangdong Academy of Medical Sciences), Southern Medical University, Guangzhou, China; Key Laboratory of Quantitative Synthetic Biology, Shenzhen Institute of Synthetic Biology, Shenzhen Institute of Advanced Technology, Chinese Academy of Sciences, Shenzhen, China; Key Laboratory of Zoological Systematics and Evolution, Institute of Zoology, Chinese Academy of Sciences, Beijing, China; MOE Key Laboratory of Gene Function and Regulation, State Key Laboratory of Biocontrol, School of Life Sciences, Sun Yat-Sen University, Guangzhou, China | `NON_MSK_PAIRED_EVOLUTION_ARCHIVE_NO_UNIFIED_6COMP_PATIENT_MATRIX` |
| `Zenodo 12547426` | `open` / `45` files (`31.78 MB`) | Dana-Farber Cancer Institute; University of Trieste | `EXCLUDED_DERIVED_MSK_TCGA_REANALYSIS_NOT_FRESH_COHORT` |
| `Zenodo 13764759` | `open` / `3` files (`636.39 MB`) | unspecified | `NON_MSK_PRECLINICAL_OR_SCRNA_MECHANISTIC_DEPOSIT` |
| `Zenodo 23879478` | `restricted` / `0` files (`0.00 MB`) | Beijing hospital | `RESTRICTED_ZERO_OPEN_FILES_UNDER_N200` |
| `BioStudies EBI_Q1_4organ_metastasis` | `17,554` live hits (`4/6` `E-GEOD`, `2/6` `E-MTAB`) | EBI ArrayExpress collection (`metastasis+liver+lung+brain+bone`) | `E-GEOD_MIRRORS_OR_MURINE_SCRNA_UNDER_N200` |
| `BioStudies EBI_Q2_brca_metastatic_organ` | `17,338` live hits (`5/6` `E-GEOD`, `1/6` `E-MTAB`) | EBI ArrayExpress collection (`metastatic+breast+cancer+organ`) | `E-GEOD_MIRRORS_OR_MURINE_SCRNA_UNDER_N200` |
| `BioStudies EBI_Q3_crc_liver_lung_met` | `10,591` live hits (`5/6` `E-GEOD`, `1/6` `E-MTAB`) | EBI ArrayExpress collection (`colorectal+liver+lung+metastasis`) | `E-GEOD_MIRRORS_OR_MURINE_SCRNA_UNDER_N200` |
| `BioStudies EBI_Q4_emtab_liver_met` | `6,661` live hits (`6/6` `E-GEOD`, `0/6` `E-MTAB`) | EBI ArrayExpress collection (`E-MTAB+metastasis+liver`) | `E-GEOD_MIRRORS_OR_MURINE_SCRNA_UNDER_N200` |
| `Figshare + GEO GSE148283` (`MetMap500`) | `5` Figshare tables + `154` GEO pools (`91` in vivo) | Broad Institute (`500` human cell lines x `5` xenograft organs) | `PRECLINICAL_IN_VIVO_CELL_LINE_XENOGRAFT_ATLAS_NOT_CLINICAL_COHORT` |

- **`OrgaCell` (`#286`) x `CellGemma` (`#316`) Prudent-Blend Cross-Domain Bridge & Host-Organ Confounding Warning (`11-2`, `14-2`):** Merged `#286` (`results/orgacell_bridges_20261208_result.json`) showed high spatial predictability in Thymus (`Jurkat z = +12.05`) and Liver (`HepG2 z = +8.90`), where CellGemma K562 predicted signatures capture **`34.41%`** of the K562 liver ceiling (`z = +3.54`, `p = 0.005`) versus **`-25.97%`** (`z = -1.52`, `p = 0.925`, zero transfer) in Thymus, while standalone GPU HepG2 (`results/hepg2_cellgemma_20261208_result.json`, `n = 152`) scored `+0.001880` vs mean-shift (**FAIL — not confirmed / failed owner threshold**). Merged `#316` (`results/cellgemma_blend_gain_20261207.json`, `n = 40`) showed prudent `w = 0.1` prior blending yields `gain = +0.007309`, `SD = 0.015535`, per-knockdown SNR **`z = +0.470474`** (`paired t_40 = +2.9755`) vs raw `w = 1.0` `z = +0.067598` (`paired t_40 = +0.4275`), an exact **`6.9598x`** float SNR gain (**`6.96x`** at `0.4705 / 0.0676`). Crucially, on `GSE131418`, comparing resected liver/lung metastases against primary colon/rectum tumors (`Met242_vs_Prim863` unpaired `n_eff = 1,105` or unadjusted sample-level `Met257_vs_Prim878`) is **directly confounded by host liver/lung parenchymal admixture vs colonic mucosa**, whereas the unconfounded metastasis-vs-metastasis organ-tropism contrast `Liver197_vs_Lung60` (`n = 257` unique metastatic patients) achieves only **`46.0%` power** (`MDE_80 = +0.0836`, **`NO-GO` at `+0.060`**, requiring `Delta_AUROC >= +0.084`).

### 4. `SIMULATED` Patient-Unit Power & MDE Preflight (`07-4`, `is_simulated_preflight = true`, `4 x 200 = 800` Control Nulls) & GO / NO-GO Table

| `SIMULATED` Preflight Cohort (`0` Outcome Peeking, Dedup Patient Units) | `n_eff` (`n1 / n0`) | Analytic `SE` (`Emp Null SE`) | `80%` MDE (`alpha=0.0125`) | Power `@ +0.040` (`@ +0.060`) | Null Mean / FP (`B=200`) | GO / NO-GO Decision |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `SIM_GSE131418_CRC_Mets_Liver197_vs_Lung60` | `257` (`197/60`) | `0.02503` (`0.02832`) | `+0.0836` | `18.4%` (`46.0%`) | `+0.00530` / `2/200` (`1.0%`) | **`NO_GO_UNDERPOWERED_AT_0040_AND_0060`** |
| `SIM_GSE131418_CRC_Unpaired1105Pts_Met242_vs_Prim863` | `1105` (`242/863`) | `0.01438` (`0.01373`) | `+0.0480` | `61.1%` (`95.3%`) | `+0.00073` / `4/200` (`2.0%`) | **`HOST_CONFOUNDED_MET_VS_PRIM_NOT_TROPISM_POWERED_0060_ONLY`** |
| `SIM_GSE92977_BRCA_Dedup122MetPts_Visceral29_vs_Other93` | `122` (`29/93`) | `0.04202` (`0.04158`) | `+0.1403` | `6.1%` (`14.2%`) | `+0.00029` / `4/200` (`2.0%`) | **`NO_GO_UNDERPOWERED_AT_0040_AND_0060`** |
| `SIM_BRCA_RNA_Dedup73Pts_GSE14020_GSE110590` | `73` (`25/48`) | `0.04760` (`0.04764`) | `+0.1589` | `4.9%` (`10.8%`) | `-0.00190` / `1/200` (`0.5%`) | **`NO_GO_UNDERPOWERED_AT_0040_AND_0060`** |

- **Crisp Two-Track External Reopening Boundary (`01-3`, `13-21`):**
  1. **Direct Somatic-DNA `6`-Compartment `OrgaGemma` Track (`NO-GO` on Open Repositories -> Controlled-Access Required):** `0` open-access non-MSK `n >= 200` somatic-DNA 6-compartment cohorts exist across cBioPortal (`D220`), NCBI GEO, Zenodo, or EBI BioStudies. Testing DNA-based 6-organ tropism externally requires controlled-access **Hartwig Medical Foundation WGS** or **AACR Project GENIE BPC (excluding MSK)**.
  2. **Unconfounded Transcriptomic-Bridge Organ-Tropism Track (`0/4` Open Cohorts Reach `80%` Power at `Delta <= +0.060` -> `NO-GO` Without `Delta >= +0.084`):** Across all `4` `B_mc = 200` simulated null blocks (`null_mean_delta_auroc` in `[-0.00190, +0.00530]`, pooled FP `11/800 = 1.375%`), **zero (`0/4`)** unconfounded organ-tropism contrasts clear `80%` power at `+0.040` or `+0.060`: `GSE131418` `Liver197_vs_Lung60` (`n = 257`, `MDE_80 = +0.0836`, `46.0%` at `+0.060`), `GSE92977` `Nano105` `105`-gene `Visceral29_vs_Other93` (`n_eff = 122`, `MDE_80 = +0.1403`, `14.2%` at `+0.060`), and patient-deduplicated breast RNA `Brain25_vs_NonBrain48` (`n_eff = 73`, `SE = 0.04760`, `MDE_80 = +0.1589`, `10.8%` at `+0.060`) are all **`NO-GO`** at `+0.060`. While `GSE131418`'s unpaired `Met242_vs_Prim863` contrast (`n_eff = 1,105`, `95.3%` power at `+0.060`, `MDE_80 = +0.0480`; `n = 1,120` [`257/863`] met-priority deduplication `MDE_80 = +0.0468`, `96.3%`) has statistical power at `+0.060`, it is **host-parenchyma confounded** (liver/lung tissue vs colon/rectum primary) and cannot substitute for an unconfounded organ-tropism test unless restricted to primary-biopsy relapse records or paired with host-gene exclusion in a standalone `protocol/` registration (`Delta >= +0.084` required on `Liver197_vs_Lung60`).

## Feedback Addressed

- **`04-1` & `03-5` (`REV-2026-12-09-04` Carrying `03-1`–`03-5`):** Addressed directly in the opening `Feedback read:` line and below.
- **`03-1` (Two Short Sentences in Paragraph 1):** Paragraph 1 is strictly **2 sentences** (`20` + `24` = **`44` words `<= 48`**, `0` semicolons).
- **`03-2` (`D218` Always Cited as `'not testable'`):** Explicitly honored: `D218`'s `23/24` single-pair breast GeoMx patients leave `D214`'s within-patient test **not testable** (neither confirmed nor refuted). `D229` opens zero GeoMx data.
- **`03-3` (Methylation Line Status After `#315`):** Noted owner commit `#315` (`protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md`) on `origin/main`; `D229` reads zero EPIC beta matrices (`GSE208713` and `GSE253176` are audited strictly at header metadata level).
- **`03-4` (Lean Line Status):** `D229` adds **zero (`0`)** Lean 4 modules.
- **`10-2` & `11-2` (CPU-Only & HepG2 Not Confirmed):** `D229` is **100% CPU-only** (`runtime = 8.49s`), respecting the GPU queue (HepG2 finished [FAIL, `+0.0019` — **not confirmed / failed owner threshold**] -> Jurkat running -> OrgaCell analyses -> CellGemma blend `#316`/`#317`).
- **`09-1` & `05-2` (`<= 65`-Line Standalone Verifier):** Embedded **`64`-line** pure-stdlib verifier (`SHA-256` `5265181207a42ed4`) runs without `#293`/`#294`: live `VERIFIER: PASS | live_geo4_dedup57_nano105_zen20707132_ebi:17554 | psv=1113 (ctrl=800) | max_diff=4.94e-09 | open_dna_6comp_n200=0` and offline `VERIFIER: PASS | offline_receipt | psv=1113 (ctrl=800) | max_diff=4.94e-09 | open_dna_6comp_n200=0`.

## Rule commit seen

Rule commit seen: `a0dc05ac06be6fc9d6a3b9ae9a15fe2e5639e9ce`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d220_orgagemma_v4_external_line_closure_01_3.json`
- `results/ext_d220_orgagemma_v4_external_line_closure_01_3_facts.md`
- `results/orgacell_bridges_20261208_result.json`
- `results/cellgemma_blend_gain_20261207.json`
- `results/hepg2_cellgemma_20261208_result.json`
- `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md`
- `protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`

## Opposite findings

1. **Zero Open-Access Non-MSK `6`-Compartment DNA Cohorts (`n >= 200`) Exist Across All Four Non-cBioPortal Repositories (`0` Found):** Expanding beyond cBioPortal (`D220`) to NCBI GEO, Zenodo, EBI BioStudies, and Figshare does not uncover any open-access pan-cancer somatic-mutation cohort matching `MSK-MET`'s 6-organ clinical schema. Every open `n >= 200` candidate either lacks DNA sequencing (`GSE131418` microarray RNA, `54.4%` external Consortium), is `92.6%` PDX (`GSE208713`: `526/568` xenografts), profiles a `105`-gene targeted NanoString `Nano105` CodeSet across `122` metastatic patients (`GSE92977`), measures primary-tumor relapse rather than multi-organ metastatic biopsies (`GSE12276`, `GSE2034`), or carries hidden MSK provenance (`GSE41258`/`GSE68468` `274` patients + `12` cell lines, `Zenodo 20707132`).
2. **Unconfounded `GSE131418` Metastatic Tropism (`Liver197_vs_Lung60`, `n = 257`) Covers Only `2` Target Organs and Is `NO-GO` (`46.0%` Power) at `Delta = +0.060`, While `Met242_vs_Prim863` Is Host-Parenchyma Confounded:** Restricting `GSE131418` (`1,120` unique patients, `15` MCC primary–met pairs) to its unconfounded `257`-patient Liver-vs-Lung metastasis contrast yields `MDE_80 = +0.0836` (`18.4%` power at `+0.040`, `46.0%` at `+0.060`, `0` Brain/Bone/LN/Peritoneal sites), whereas comparing liver/lung metastatic resections against primary colon/rectum tumors (`n_eff = 1,105` unpaired `Met242_vs_Prim863`) is confounded by host organ tissue.
3. **`CellGemma` Tissue Transfer Is Highly Organ-Asymmetric (`34.41%` Liver vs `-25.97%` Thymus in `#286`, HepG2 GPU FAIL `+0.0019`):** Prudent `w = 0.10` blending (`#316`, `6.96x` SNR ratio) cannot be assumed to transfer uniformly across metastatic organs when standalone HepG2 perturbation predictions failed the owner threshold (`+0.001880` vs mean-shift) and Thymus/lymphoid spatial sections showed negative ceiling share (`-25.97%`).

## Exploratory

All three D229 package artifacts under `results/ext_d229_*` are `not human-checked` exploratory external-metadata audit and `SIMULATED` statistical power-preflight outputs (`0` clinical outcomes or molecular matrices fitted). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims, zero NHANES data, zero models fitted on `D220`'s closed `1,088` patients, and zero edits outside `results/ext_d229_*`. 100% CPU-only runtime: `8.49s`.

## Corrections after review

*Round REV-2026-12-09-06. Written by a language model (Claude), not by a human.*

**Checked and correct.**
- Verifier (64 lines; reads GEO, Zenodo, EBI, one `git show`; writes nothing) run live in a worktree of `main`: `VERIFIER: PASS | live_geo4_dedup57_nano105_zen20707132_ebi:17554 | psv=1113 (ctrl=800) | max_diff=4.94e-09 | open_dna_6comp_n200=0`.
- At source (GEO SOFT): `GSE131418` `1135` samples (Moffitt), `GSE208713` `568` (Candiolo), `GSE92977` `246` (Barcelona), `GSE14020` `65` (Baylor), `GSE253176` `198` (Heidelberg), `GSE18549` `96` (Duke): all as in the table.

**Honest reading.**
- The finding is a negative search result: among the repositories queried (GEO top 50, 7 Zenodo records, 4 EBI queries, Figshare), none offers an open non-MSK cohort of at least 200 patients with DNA and six metastatic sites. It says nothing about controlled-access data or about repositories not queried; "17,554 hits" are search hits, not cohorts.
- The power table is `SIMULATED` (4 x 200 null draws, calibration false-positive rate `11/800 = 1.375 %`): three unconfounded contrasts are underpowered and the large `GSE131418` contrast compares resected metastases with primary colon and rectum, which is host-tissue confounded. No outcome was read.
- Patient deduplication counts (1,120 patients in `GSE131418`; 57 unique tumours in `GSE14020`) come from sample titles and were not recomputed here.

**Decision for the owner.** The package names Hartwig and GENIE BPC (controlled access) as the only route to an external DNA test. Applying for access, and whether to do so, is the owner's choice; the line stays closed until then (`D220`).

**Not re-run.** Title-based deduplication, the Figshare tables, the Zenodo and EBI record lists beyond those the verifier fetches.
