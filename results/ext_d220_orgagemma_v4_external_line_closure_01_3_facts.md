Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-02 (carrying REV-2026-12-09-01: 01-1 to 01-5; also acknowledging REV-2026-12-08-12 and 10-2)

**We formally close in writing the `OrgaGemma v4` institution-external line on the `n = 1,088` non-MSK patients (`MET500` `360`, `POG570` `344`, `prad_su2c_2019` `384`) already evaluated in merged `D206`, `D212`, and `D216`: three nulls (`69.8%`, `34.1%`, `184.8%` matched-null shares) are one result, with `0` new models fitted.** Across all `556` live public cBioPortal studies, `0` fresh `n >= 200` non-MSK `6`-compartment metastatic-biopsy cohorts remain, leaving one reopening test: a prospective controlled-access cohort (`Hartwig` or `GENIE BPC`) or completing `#285`'s missing `MSK-MET` null.

# Loop D220 Facts — Formal Written Closure of the `OrgaGemma v4` Institution-External Line (`D206`/`D212`/`D216`, `n = 1,088`) & Exhaustive `556`-Study Live Public cBioPortal Capacity Scan (`ext/D220`)

## Search record

### 1. Closure Framing, Sample Reuse (`01-3`, `01-4`), & PSV Filter (`24-2`)

Following the written-closure pattern of merged `D203` and `D211`, this package fits **zero (`0`) additional models, recalibrations, or subgroupings** on the shared `n = 1,088` institution-external non-MSK sample (`metastatic_solid_tumors_mich_2017` `n = 360`, `pog570_bcgsc_2020` `n = 344`, `prad_su2c_2019` `n = 384`; exact cross-package Brier parity `max |Delta| = 0.00e+00 < 1e-10` across `D206`, `D212`, and `D216`). Three BH-FDR nulls across `D206` (`0/4` pooled/per-cohort beats of `Base_Simple` or `H0`), `D212` (`0/7` primary `q_7`, `0/11` joint `q_11`), and `D216` (`0/3` primary `q_3` Wilcoxon and matched-null recalibration arms) on the exact same `1,088` patients constitute **one empirical null result**, not three independent tests.

- **PSV Filter & Multiplicity Disclosure (`24-2`, `13-21`):** `ext_d220_orgagemma_v4_external_line_closure_01_3_summary.psv` holds **`211`** data rows (`207` primary `is_control == false`, `4` audit control checks `is_control == true`, `0` degenerate rows, `0` duplicate keys, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary metrics. `D220` runs zero new statistical hypothesis tests on patient outcomes (all BH-FDR `q_16`, `q_7`, `q_11`, `q_12`, and `q_3` values are reproduced verbatim from merged `D206`, `D212`, and `D216`).
- **Live Public cBioPortal Metadata Scan (`05-2`, Zero Outcome Peeking):** Queried live cBioPortal `/api/studies?projection=DETAILED&pageSize=10000&pageNumber=0` (`556` studies), `/api/clinical-attributes?pageSize=100000&pageNumber=0` (`19733` clinical attributes), and `/api/molecular-profiles?pageSize=100000&pageNumber=0` (`2579` molecular profiles), plus patient counts, sample-list sizes, and clinical-site value histograms on candidate studies. **Zero somatic mutation matrices or clinical outcome associations were fetched or modeled.**

## Feedback Addressed

- **`02-1` & `01-5` (Carry-Forward Answer to `REV-2026-12-09-01`):** Answered directly in the opening `> **Feedback read:** REV-2026-12-09-02 (carrying REV-2026-12-09-01: 01-1 to 01-5; also acknowledging REV-2026-12-08-12 and 10-2)` line and item-by-item below.
- **`01-1` (`D214` Is a Lead, Not a Finding):** Acknowledged. `D214`'s `15`-patient breast GeoMx curvature result is an unreplicated lead (just as `D208`'s ovarian curvature signal vanished at the patient level in `D210`); `D220` opens zero spatial GeoMx analyses.
- **`01-2` (Prospective Methylation Protocol Committed Alone Before Running):** Acknowledged. `D215`'s `GSE183647` (meningioma) and `GSE190931` (diagnostic AML) are distinct tumors (no pooling) requiring a standalone prospective specification with `B = 1,000` matched nulls; `D220` opens zero methylation analyses.
- **`01-3` (Close the `OrgaGemma v4` External Line in Writing with the One Thing Left to Test):** Directly fulfilled as the primary deliverable of `D220`: formal written closure of the `n = 1,088` non-MSK line + exhaustive `556`-study public cBioPortal capacity boundary (`0` fresh `n >= 200` non-MSK `6`-compartment cohorts remaining) + explicit reopening gate in Section 4.
- **`01-4` (State What Is New Against a Reused Sample in Sentence 1):** Directly fulfilled in Sentence 1 above, explicitly naming merged `D206`, `D212`, and `D216` as the prior packages on the same `n = 1,088` patients and confirming `0` new models fitted on them.
- **`12-3` / `09-3` (Two-Sentence First Paragraph `<= 90` Words):** Paragraph 1 is strictly two crisp sentences (`81` words `<= 90`) carrying the written closure, matched-null shares, sample size/reuse (`D206`, `D212`, `D216`), `556`-study scan count (`0` fresh), and the one reopening test.
- **`12-4` (Same-Data Matched-Null Status Next to Every Cited Positive):** Explicitly stated in Section 2 below for `#285` (`NO` same-data MSK null), `D212` `Base_Simple_Fine` Brier (`YES`, same-data `B = 200` subtype-shuffle null `emp_p = 0.004975`), and all `D206`/`D212`/`D216` primary contrasts.
- **`10-2`, `11-2`, `09-1`, & `09-5`:** `D220` is **100% CPU-only** (`runtime = 29.08s`, zero GPU collision with the Jurkat/OrgaCell/blend queue); CellGemma HepG2 FAIL is acknowledged as not confirmed; the embedded **`63`-line (`<= 65`)** standalone read-only verifier runs without unmerged helper PRs `#293`/`#294`; `D220` adds zero Lean 4 modules (`09-5` addressed on the Lean track).

## Rule commit seen

Rule commit seen: `f5051f75bc18e04125d6315627d7ddcc4f349115`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/check_ledger.py`
- `results/ext_d203_fresh_cohort_methylation_multimodal_family_closure_facts.md`
- `results/ext_d211_non_tcga_methylation_line_closure_09_2_facts.md`
- `results/ext_d206_orgagemma_v4_institution_external_audit_07_1.json`
- `results/ext_d212_orgagemma_v4_within_primary_auroc_non_msk.json`
- `results/ext_d216_orgagemma_v4_cross_institution_recalibration.json`
- `results/orgagemma_v4_subtype_20261208.json`

### 2. Mechanical Quantitative Synthesis of Merged `D206`, `D212`, `D216`, & `#285` Null Audit (`12-4`)

| Merged Artifact | Cohort & Sample Unit (`n`) | Primary Estimand | Point Estimate (`Pooled`) | BH-FDR Outcome | Same-Data Matched Null (`12-4`) | Matched-Null Share / `emp p` (`Rank`) | Summary Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `#285` (`orgagemma_v4_subtype_20261208.json`) | Internal `MSK-MET` hold-out (`n_train = 10,655`, `n_test = 4,675`) | Within-primary AUROC gain (`all-primaries` secondary) | **`+0.041761`** (`95% CI [0.034905, 0.048682]`; all-primaries `+0.008848` `< 0.01`) | Internal split only (`boot = 10,000`) | **NO same-data MSK null run** (bootstrap CIs only; external null supplied by `D212`) | `NA` on MSK (`34.1%` null share on non-MSK in `D212`) | Internal positive lacking same-data MSK null |
| `D206` (`Track B` shared non-FGA) | `3` non-MSK cohorts (`n = 1,088`: `360 + 344 + 384`) | Multiclass Brier (`v4_Gated` vs `Base_Simple` & `H0`) | `v4_Gated` **`0.651312`** vs `Base_Simple` **`0.649652`** (`+0.001660`, worse, `Wilc p = 0.828572`); vs `H0` `0.654652` (`-0.003340`, `q_16 = 0.838693`) | **`0/4`** beats of `Base_Simple` or `H0` (`3/16` passes in `Track A` are `gated_vs_raw`; `3/16` in `Track B` are `2` `gated_vs_raw` + `1` `prad_su2c` `null2_emp`) | **YES** (`B = 200` `Null_2` non-driver genomic null on same `1,088` patients) | **`69.83%`** of gain vs `H0` (`emp p = 0.248756`, rank `50/201`, `q_16 = 0.786471`) | Null on institution-external Brier |
| `D212` (within-primary AUROC & Murphy) | **Same `n = 1,088`** non-MSK patients as `D206` | Within-primary AUROC + exact Murphy/Brier decomposition | `v4_Gated` within-primary AUROC **`0.566976`**; `v4_Gated - Base_Simple_Fine`: `Delta_Res = +0.002531` vs `Delta_Rel = +0.005543` (**`2.19x`** inflation) | **`0/7`** primary `q_7`, **`0/11`** joint `q_11` (`0` on `1/201` floor; `v4_Gated q_7 = 0.069652`) | **YES** (`B = 200` within-primary genomic & subtype shuffles on same `1,088` patients) | **`34.11%`** within-primary AUROC null share (`emp p = 0.019900`, rank `4/201`); **`200.04%`** Brier null share | Null on within-primary AUROC; `2.19x` Reliability inflation |
| `D212` (histological subtype contrast) | **Same `n = 1,088`** non-MSK patients | `Base_Simple_Fine - Coarse_Primary_Only` Brier | `Delta_Brier = -0.009393` (`Delta_Res = +0.005010`, `Delta_Rel = -0.002290`, `Delta_WBin = -0.002094`, `Wilc p = 6.715e-10`) | `q_12 = 8.058e-09` (zero genomics — OncoTree histology only) | **YES** (`B = 200` within-primary fine-subtype shuffle on same `1,088` patients) | Null share **`-26.57%`** (`emp p = 0.004975`, rank `1/201`) | Positive histology-only gain (no genomics) |
| `D216` (zero-leakage recalibration) | **Same `n = 1,088`** non-MSK patients as `D206`/`D212` | `3` zero-leakage recalibration arms (`TempMSK`, `Shrink25`, `LOIO`) | `TempMSK` (`T = 1.001991`, `Delta_Brier = +0.000025`, `Delta_Rel = -0.000117`); `Shrink25` (`Brier = 0.649365`, `-0.000287` vs `Base_Simple_Fine`, `q_3 = 0.295620`); `LOIO` (`+0.001549` vs gated, `+0.003209` vs base) | **`0/3`** `Wilc` & **`0/3`** null vs `Base`; **`0/3`** Rel null; **`1/12`** significant *degradation* (`POG570 TempMSK` `q_12 = 0.006976`, `p = 0.000581`) | **YES** (`B = 200` within-`(cohort, subtype)` genomic shuffle on same `1,088` patients) | `Shrink25`: **`184.78%`** Brier null share (`emp p = 0.915423`, rank `184/201`), **`58.85%`** Reliability null share (`emp p = 0.124378`, rank `25/201`), vs `Base` `emp p = 0.074627` (`q_3 = 0.134328`); `LOIO` rank `192/201` (`emp p = 0.955224`) | Null on all `3` zero-leakage recalibration arms |

### 3. Exhaustive Live Public cBioPortal `556`-Study Capacity Scan (Zero Outcome Peeking)

Partitioning all **`556`** live public cBioPortal studies (`19733` clinical attributes, `2579` molecular profiles):
- **`193`** MSK same-institution studies (excluded: non-external),
- **`122`** TCGA / PCAWG primary-tumor catalog studies (excluded: primary biopsies / TCGA overlap),
- **`13`** non-clinical cell-line, PDX, or organoid collections (excluded),
- **`3`** non-MSK metastatic-biopsy cohorts **already exhausted** in `D206`, `D212`, and `D216` (`metastatic_solid_tumors_mich_2017`, `pog570_bcgsc_2020`, `prad_su2c_2019`),
- **`225`** other non-MSK/non-TCGA clinical studies, among which **`0`** qualify as a fresh `n >= 200` multi-organ `6`-compartment metastatic-biopsy cohort (`19` non-MSK/non-TCGA `mixed` studies total: `10` cell-line/PDX/organoid, `5` missing met-site attributes, `2` already audited in `D206`/`D212`/`D216`, `2` small rare-sarcoma studies with `n <= 131`).

| `study_id` | Cancer | `allSampleCount` | Patients | Sequenced | Site Attrs (`Preview`) | Classification | Capacity Audit Finding (Metadata Only) |
| :--- | :--- | ---: | ---: | ---: | :--- | :--- | :--- |
| `metastatic_solid_tumors_mich_2017` | `mixed` | `500` | `500` | `500` | `1` (`BIOPSY_SITE`) | `ALREADY_AUDITED_D206_D212_D216` | Exhausted in D206/D212/D216 (n = 360 6-compartment biopsies) |
| `pog570_bcgsc_2020` | `mixed` | `570` | `570` | `570` | `1` (`BIOPSY_SITE`) | `ALREADY_AUDITED_D206_D212_D216` | Exhausted in D206/D212/D216 (n = 344 6-compartment biopsies) |
| `prad_su2c_2019` | `prad` | `444` | `429` | `444` | `1` (`TISSUE_SITE`) | `ALREADY_AUDITED_D206_D212_D216` | Exhausted in D206/D212/D216 (n = 384 6-compartment biopsies) |
| `brca_mbcproject_2022` | `brca` | `379` | `301` | `379` | `29` (`BX_LOCATION, METS_SITES_AT_METS_ABST, METS_SITES_AT_METS_ABST_ADRENAL_GLAND, METS_SITES_AT_METS_ABST_ASCITES, METS_SITES_AT_METS_ABST_BONE`) | `SINGLE_PRIMARY_INCOMPATIBLE_SCHEMA_OR_LOW_MET_N` | Single-primary BRCA provisional; 314/379 biopsies are Breast/Blood (65 non-Breast/Blood); patient-level multi-label METS_SITES_AT_METS_ABST has 54/301 pending/missing |
| `blca_iatlas_imvigor210_2017` | `blca` | `347` | `347` | `242` | `1` (`BIOPSY_SITE`) | `SINGLE_PRIMARY_INCOMPATIBLE_SCHEMA_OR_LOW_MET_N` | Single-primary BLCA trial; 261/276 BIOPSY_SITE are Bladder/Kidney; only 15 distant biopsies (10 Lung, 5 Liver; 0 Bone/Brain/LN/Peritoneum) |
| `angs_painter_2025` | `angs` | `328` | `274` | `129` | `3` (`BX_LOCATION, MRD_EVER_METASTATIC_SITES_MASKED, MRD_METASTATIC_SITES_AT_METASTATIC_DIAGNOSIS_ MASKED`) | `SINGLE_PRIMARY_INCOMPATIBLE_SCHEMA_OR_LOW_MET_N` | Single-primary rare Angiosarcoma provisional; only 129 sequenced (< 200) and masked patient-level sites |
| `brca_mbcproject_wagle_2017` | `brca` | `237` | `180` | `237` | `33` (`BX_LOCATION, EVER_METS_SITES, METS_SITES_AT_DX, METS_SITES_AT_METS_ABST_ADRENAL_GLAND, METS_SITES_AT_METS_ABST_ASCITES`) | `SINGLE_PRIMARY_UNDER_N200_OR_SUBSET` | Archived earlier subset of brca_mbcproject_2022 (180 patients) |
| `prad_su2c_2015` | `prad` | `150` | `150` | `150` | `0` (`none`) | `SINGLE_PRIMARY_UNDER_N200_OR_SUBSET` | Earlier SU2C/PCF prostate cohort (n = 150 < 200, overlaps/precedes prad_su2c_2019) |
| `mel_dfci_2019` | `mel` | `144` | `144` | `144` | `2` (`BIOPSY_SITE, BIOPSY_SITE_CATEG`) | `SINGLE_PRIMARY_UNDER_N200_OR_SUBSET` | Single-primary melanoma (n = 144 < 200 patients) |
| `brca_aurora_2023` | `brca` | `155` | `55` | `134` | `1` (`METASTATIC_SITE`) | `SINGLE_PRIMARY_UNDER_N200_OR_SUBSET` | Single-primary BRCA multi-site (55 unique patients < 200) |
| `prad_fhcrc` | `prad` | `176` | `63` | `141` | `1` (`TISSUE_SITE`) | `SINGLE_PRIMARY_UNDER_N200_OR_SUBSET` | Single-primary prostate rapid autopsy (63 unique patients < 200) |
| `pan_origimed_2020` | `mixed` | `10194` | `10194` | `10194` | `0` (`none`) | `MISSING_MET_SITE_FIELD` | Pan-cancer n = 10,194; exposes only SAMPLE_TYPE (Primary/Met), zero metastatic organ site attribute |
| `pediatric_dkfz_2017` | `mixed` | `961` | `961` | `876` | `0` (`none`) | `MISSING_MET_SITE_FIELD` | Pediatric pan-cancer n = 961; exposes only SAMPLE_TYPE, zero metastatic organ site attribute |
| `pancan_mappyacts_2022` | `mixed` | `786` | `786` | `674` | `0` (`none`) | `MISSING_MET_SITE_FIELD` | Pediatric pan-cancer n = 786; 0/17 site or organ clinical attributes |
| `mixed_allen_2018` | `mixed` | `249` | `249` | `249` | `0` (`none`) | `MISSING_MET_SITE_FIELD` | Mixed solid tumors n = 249; 0/27 site or organ clinical attributes |
| `brca_igr_2015` | `brca` | `216` | `216` | `216` | `0` (`none`) | `MISSING_MET_SITE_FIELD` | Metastatic BRCA n = 216; exposes only SAMPLE_TYPE, zero metastatic organ site attribute |
| `prostate_pcbm_swiss_2019` | `prostate` | `168` | `51` | `168` | `0` (`none`) | `MISSING_MET_SITE_FIELD` | Prostate brain mets only (51 patients); zero multi-organ site attribute |
| `pancan_pdmr_2025` | `mixed` | `6272` | `950` | `6272` | `0` (`none`) | `NON_CLINICAL_MODEL_COLLECTION` | PDX/organoid models (PDMR), non-clinical; zero met-site attribute |
| `pancan_hcmi_2025` | `mixed` | `1183` | `637` | `1026` | `0` (`none`) | `NON_CLINICAL_MODEL_COLLECTION` | Pan-cancer organoids (HCMI), non-clinical; zero met-site attribute |
| `ccle_genentech_2014` | `mixed` | `675` | `677` | `675` | `1` (`METASTATIC_SITE`) | `NON_CLINICAL_MODEL_COLLECTION` | Cell lines (CCLE Genentech), non-clinical |
| `pptc_2019` | `mixed` | `261` | `244` | `261` | `1` (`SAMPLE_SITE`) | `NON_CLINICAL_MODEL_COLLECTION` | Pediatric PDX models (PPTC), non-clinical |
| `pan_pdo_wcm_2026` | `mixed` | `227` | `100` | `224` | `1` (`TISSUE_SITE`) | `NON_CLINICAL_MODEL_COLLECTION` | Pan-cancer patient-derived organoids (WCM), non-clinical |
| `msk_met_2021` | `mixed` | `25775` | `25775` | `25775` | `2` (`METASTATIC_SITE, MET_SITE_COUNT`) | `MSK_INTERNAL` | Source MSK training/internal cohort (25,775 samples; same institution) |
| `msk_chord_2024` | `mixed` | `25040` | `24950` | `25040` | `1` (`METASTATIC_SITE`) | `MSK_INTERNAL` | Same-institution MSK-CHORD cohort (25,040 samples; overlaps MSK-MET) |
| `msk_impact_50k_2026` | `mixed` | `54331` | `48179` | `54331` | `1` (`METASTATIC_SITE`) | `MSK_INTERNAL` | Same-institution MSK-IMPACT 50K cohort (54,331 samples; overlaps MSK-MET) |

- **Metadata-Only Deep Check of the Only Two `n >= 200` Non-MSK Single-Primary Studies With Site Attributes:**
  1. **`brca_mbcproject_2022`** (`301` patients, `379` sequenced samples): `BX_LOCATION` (`379` rows) is **`314/379`** (`210` primary `BREAST` + `104` `BLOOD`, leaving only `65` non-Breast/Blood samples across all sites including regional axilla/chest wall); patient-level `METS_SITES_AT_METS_ABST` is multi-label ever-metastasis with `54/301` pending/missing, provisional, and single-primary breast only.
  2. **`blca_iatlas_imvigor210_2017`** (`347` patients, `242` sequenced): `BIOPSY_SITE` (`276` non-null rows) is **`261/276`** (`194` `Bladder` + `67` `Kidney`), leaving only **`15`** distant organ biopsies (`10` Lung, `5` Liver; `0` Bone, `0` Brain, `0` Lymph Node, `0` Peritoneum).

### 4. Formal Written Closure & The One Thing Left to Test (`01-3`)

Because `D206`, `D212`, and `D216` all yielded BH-FDR nulls on the exact same `n = 1,088` non-MSK patients (`0/4` beats of `Base_Simple`/`H0` in `D206`, `0/7 q_7` and `0/11 q_11` in `D212`, `0/3 q_3` recalibration arms in `D216`), and because **`0/556`** fresh `n >= 200` non-MSK `6`-compartment metastatic-biopsy cohorts remain on public cBioPortal, **the `OrgaGemma v4` institution-external line on `MET500 + POG570 + prad_su2c_2019` (`n = 1,088`) and public cBioPortal is formally closed in writing.** Zero further models, recalibrations, feature subsets, or post-hoc subgroupings will be fitted on those `1,088` patients.

- **THE ONE THING LEFT TO TEST (`01-3` Reopening Gate):**
  - **Primary External Reopening Gate (`Gate B` — Genuinely Fresh Controlled-Access Cohort):** Commit a standalone prospective protocol **alone before touching outcome data** specifying one primary endpoint (multiclass Brier & within-primary AUROC vs `Base_Simple_Fine`), one BH-FDR threshold (`q <= 0.05`), and one `B = 1,000` same-data matched genomic-shuffle null on a **zero-overlap controlled-access non-MSK pan-cancer metastatic-biopsy cohort (`n >= 1,000`, all `6` target compartments)** — specifically **Hartwig Medical Foundation (HMF)** metastatic WGS or **AACR Project GENIE BPC** (excluding MSK sites).
  - **Secondary Internal Housekeeping Gate (`Gate A`, strictly internal per `12-4`):** Before `#285`'s internal `MSK-MET` hold-out `+0.0418` is cited again as an independent positive, run its missing `B = 200` matched shuffled-subtype and shuffled-genomic null on the exact `MSK-MET` hold-out split (`n_test = 4,675`) of `orgagemma_v4_subtype_20261208.json`.

### 5. Reproducibility & Standalone `63`-Line Verifier (`09-1`, `05-2`, `24-2`)

- **Standalone Verifier (`63` lines `<= 65`, SHA-256 `e02b62213a1c`):** Runs 100% standalone without unmerged helpers `#293`/`#294`, verifying exact parity (`< 1e-10`) against merged `D206`, `D212`, `D216`, and `#285` on `origin/main`, live cBioPortal study totals (`556` + `25/25` audited studies), all `4` `is_control == true` audit controls, and direct structured JSON↔PSV parity across all `211` rows.
- **Live Verifier Output:** `VERIFIER: PASS | live_cbioportal:556+25/25 | merged=7/7 (diff=0.00e+00) | psv=211/211 (diff=4.98e-07) | qualified_fresh=0`
- **Offline Verifier Output (`--offline`):** `VERIFIER: PASS | offline_receipt | merged=7/7 (diff=0.00e+00) | psv=211/211 (diff=4.98e-07) | qualified_fresh=0`
- **Runtime & Warnings:** `runtime = 29.08s` (100% CPU-only), `library_warnings_captured = 0`.

## Opposite findings

1. **Histological Fine Subtype (`Base_Simple_Fine`) Without Genomics DOES Improve Non-MSK Brier (`-0.009393`, `p = 6.715e-10`, `B = 200` Subtype-Shuffle Null `emp p = 0.004975`):** Closing the `OrgaGemma v4` genomic institution-external line does not erase `D212`'s zero-genomics OncoTree fine-subtype gain over coarse primary labels, which passed a same-data `B = 200` subtype-shuffle null (`rank = 1/201`, null share `-26.57%`). The failure is specifically that adding `OrgaGemma v4` genomics on top of `Base_Simple_Fine` inflates Murphy Reliability by `+0.005543` (`2.19x` its `+0.002531` Resolution gain) and fails every external BH-FDR and recalibration test.
2. **Public cBioPortal Does Contain Two Large Non-MSK Single-Primary Metastatic Projects (`brca_mbcproject_2022` `n = 301` pts, `blca_iatlas_imvigor210_2017` `n = 347` pts):** A naive `allSampleCount >= 200` metadata filter without inspecting biopsy-site distributions would flag these two studies as fresh candidates. Inspecting `BX_LOCATION` and `BIOPSY_SITE` histograms (zero outcome peeking) reveals `314/379` `brca_mbcproject_2022` biopsies are primary `BREAST`/`BLOOD` and `261/276` `blca_iatlas_imvigor210_2017` sites are `Bladder`/`Kidney` (`15` distant organ biopsies across only `2` sites), so neither provides a `6`-compartment `n >= 200` metastatic-biopsy evaluation.
3. **`D206` Track B Showed `1` Single-Cohort Empirical Null Pass (`prad_su2c_2019` `null2_emp p = 0.004975`, `q_16 = 0.02947`) and `2` `gated_vs_raw` Passes:** Those `3/16` passes in `D206` Track B do not rescue `OrgaGemma v4` externally because `gated_vs_raw` merely attenuates uncalibrated `v4_Raw` (`0.655412 -> 0.651312`, still worse than zero-genomics `Base_Simple` `0.649652`) and `prad_su2c_2019` paired Wilcoxon vs `Null_2` was `0.864649` while pooled `gated_vs_null2_emp` was `0.248756` (`q_16 = 0.786471`).

## Exploratory

All outputs in `ext_d220_orgagemma_v4_external_line_closure_01_3.json`, `ext_d220_orgagemma_v4_external_line_closure_01_3_summary.psv`, and `ext_d220_orgagemma_v4_external_line_closure_01_3_facts.md` are `not human-checked` and strictly exploratory computational synthesis and public-metadata capacity audit artifacts. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES data; zero new models fitted on the `1,088` non-MSK patients; zero modifications to `main`, `lean/`, `program/`, `sim/`, or `layers/`. 100% CPU-only runtime: `29.08s`.

## Corrections after review

Round REV-2026-12-09-03 read the embedded 63-line verifier (json, pathlib, GET to cBioPortal, git show read-only; hash matches) and ran it live: PASS (556 + 25 live study counts, 7/7 merged figures with difference 0, 211/211 PSV rows, 0 fresh qualified cohorts). Reading: this is the written closure asked in 01-3: no new model is fitted; D206, D212 and D216 give three nulls on the same 1,088 patients, counted as one result, with the cross-package Brier parity at 0. The scan for a fresh cohort finds none qualifying, so the line stays closed until a new source of patients exists. The closure is about the sample, not about the biology.
