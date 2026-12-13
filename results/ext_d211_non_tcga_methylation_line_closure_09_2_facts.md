> *Writer: Antigravity / Gemini | Date: 2026-12-08 | Not reviewed by a human (not human-checked). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.*
> **Feedback read:** REV-2026-12-08-09 (and REV-2026-12-08-10)

# Loop D211 Facts — Exhaustive Non-TCGA cBioPortal Methylation Capacity Inventory & Formal Written Closure of the Public-cBioPortal Regulatory-Methylation Line (`ext/D211`)

## 1. Executive Conclusion & Formal Written Line Closure (`09-2`, `09-3`)

**The public-cBioPortal regulatory-region methylation line is formally closed in writing: `0/13` (`0.00%`) non-TCGA cBioPortal methylation studies expose raw enhancer/DMR coordinates and `0/13` (`0.00%`) single-tumor clinical cohorts reach `n >= 400`.** Across all `556` live cBioPortal studies (`13` non-TCGA methylation studies, `0/2` eligible cohorts; zero empirical methylation or outcome data read), simulated power at the largest single-tumor clinical sample size (`n = 184`) reaches only `28.5%` for `+0.10` excess at `m = 4` (matched-null Type-I `5.5%` at `m = 1`, `1.5%` at `m = 4`).

**Design Disclosure & Secondary Breakdown (`07-4`, `13-21`, `24-2`):** This package combines a live metadata-only inventory of all `556` cBioPortal studies (`2,579` molecular profiles; `0` methylation beta values or clinical outcomes accessed) with **simulated** Monte Carlo power-viability controls (`B = 200` replicates per cell, `seed = 20261211`, Gaussian-copula incremental Spearman estimand `Delta_reg - Delta_rand` matching merged `D207` at `Delta_rand = 0.05`, latent `r_pair = 0.70`). Exactly `1/13` non-TCGA studies (`pancan_hcmi_2025`, `n = 824` samples across `535` unique patients) exceeds `400` total methylation samples, but it is a mixed pan-cancer organoid collection spanning `24` distinct cancer types (largest single cancer type: Colorectal Cancer `n = 182`) with a gene-summarized `HM450` profile (one probe per gene least correlated with expression). Every single-tumor clinical cohort with a documented methylation sample list has `n <= 184` (`aml_target_2018_pub`, legacy `HM27`), and all `5` CPTAC `EPIC` cohorts sit at `n = 91`–`103` (powered only for extreme excess `>= +0.24` at `m = 4`). `ext_d211_non_tcga_methylation_line_closure_09_2_summary.psv` holds **`3415`** data rows (`215` primary `is_control == false`, `3200` simulated MC control draws `is_control == true`, `0` empty/degenerate draws, `0` duplicate keys, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary metrics. Multiplicity is explicitly controlled at `m = 1` (`alpha = 0.05`) and `m = 4` (`Bonferroni / BH-FDR alpha_eff = 0.0125`) per `D207`.

## Feedback Addressed

- **`09-1` (Shared verifier PR & standalone execution):** Noted that the review loop already opened draft PRs `#293` and `#294` for the helper branches. This package runs **100% standalone without needing any unmerged helper**: its compact **`57`-line (`<= 65`)** embedded read-only `verifier_script` (SHA-256 `b1c3e906e42b`) uses `except ImportError:` fallback and verifies live cBioPortal counts, all `13` study metadata assertions, and all `3200` `is_control == true` MC control means/SDs/rejection rates in both live and `--offline` modes:
  - Live run: `VERIFIER: PASS (live_cbioportal:9/9+meth_sls:10/10; studies=13,single_ge400=0,raw_dmr=0; rows=3415,prim=215,ctrl=3200; max_diff=3.94e-08)`
  - Offline run: `VERIFIER: PASS (offline_verified:9/9; studies=13,single_ge400=0,raw_dmr=0; rows=3415,prim=215,ctrl=3200; max_diff=3.94e-08)`
- **`09-2` (Take `D207` at face value — find `n >= 400` cohorts or close the line in writing):** Directly answered as the primary goal of `D211`. After exhausting all `556` live cBioPortal studies (`13` non-TCGA methylation studies; `0/13` single-tumor clinical cohorts with `n >= 400`; `0/13` exposing raw enhancer/DMR coordinates; `0/2` eligible cohorts), we **formally close the public-cBioPortal regulatory-region methylation line in writing** and open zero empirical methylation panels.
- **`09-3` (Shorten the first paragraph):** Section 1 opens with two short sentences carrying only the closure conclusion, exact eligibility/power percentages (`0/13` = `0.00%`, simulated power & matched-null rate), and sample unit (`556` studies / `13` non-TCGA / `n = 184` single-tumor max); all breakdowns and tables follow below.
- **`09-4` (Spatial data: name the unit and state effective sample size):** Does not apply to `D211`, which is a metadata and simulated power audit of non-TCGA methylation studies rather than a spatial GeoMx ROI analysis (addressed separately in spatial work).
- **`09-5` (Lean: state what a new module adds):** Does not apply to `D211`, which adds zero Lean 4 modules or theorems.
- **`09-6` & `10-1` (Answer round `REV-2026-12-08-09` explicitly):** Answered in the `> **Feedback read:** REV-2026-12-08-09 (and REV-2026-12-08-10)` header and item-by-item above.
- **`10-2` (One GPU, two queued runs — avoid GPU collision):** `D211` is **100% CPU-only** (pure Python stdlib + NumPy metadata scan and synthetic MC simulation), uses `0` GPU resources, and opens no GPU protocol, ensuring zero collision with the HepG2/Jurkat/CellGemma blend GPU queue.

## Rule commit seen

Rule commit seen: `a9080c4bb66517309221f1cf84f906c58942f0c9`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/check_ledger.py`
- `results/ext_d207_non_tcga_regulatory_methylation_mde_preflight.json`
- `results/ext_d207_non_tcga_regulatory_methylation_mde_preflight_facts.md`

## Search record

- Queried live cBioPortal REST API `/api/studies?projection=DETAILED&pageSize=10000&pageNumber=0` (`pages_fetched=1, rows_fetched=556, truncated=false`) and `/api/molecular-profiles?pageSize=100000&pageNumber=0` (`pages_fetched=1, rows_fetched=2579, truncated=false`).
- Identified **`94`** studies with any methylation profile (`81` TCGA excluded; **`13` non-TCGA**: `11` with `molecularAlterationType == METHYLATION` plus `2` with `molecularAlterationType == GENERIC_ASSAY, genericAssayType == METHYLATION`: `pancan_hcmi_2025` and `brca_aurora_2023`). Verified `0` non-TCGA studies with non-zero legacy `methylationHm27SampleCount` were missed.
- Queried `/studies/{id}`, `/studies/{id}/patients?pageSize=10000`, `/studies/{id}/samples?pageSize=10000`, `/studies/{id}/sample-lists?pageSize=1000`, and `/sample-lists/{sl_id}/sample-ids` for all `13` non-TCGA studies, plus `/studies/pancan_hcmi_2025/clinical-data?clinicalDataType=SAMPLE&pageSize=100000` (`rows_fetched=34573, truncated=false`, `CANCER_TYPE`/`SAMPLE_TYPE` metadata only). **Zero methylation beta values or clinical outcomes were fetched (`0` records).**
- **HCMI Pan-Cancer Organoid Audit (`pancan_hcmi_2025`):** `824` methylation samples across `535` unique patients span **`24` cancer types** (top 5: Colorectal Cancer (`182`), Esophagogastric Cancer (`116`), Pancreatic Cancer (`113`), Glioma (`91`), Melanoma (`67`); `Primary=443`, `Metastatic=310`, `Recurrent=27`, `Non-Malignant=6`, `Additional Primary=2`). No single cancer type reaches `n = 200`, and the profile description explicitly specifies gene-summarized `HM450` (single probe per gene least correlated with expression).
- **Metadata Count Quirk Disclosed (`13-21`):** On `lusc_cptac_2021` (`allSampleCount=80`, `/samples=108`, `lusc_cptac_2021_methylation=103`) and `ucec_cptac_2020` (`allSampleCount=81`, `/samples=95`, `ucec_cptac_2020_custom_methylation=91`), cBioPortal's `/studies/{id}` `allSampleCount` field is smaller than `/studies/{id}/samples` and the methylation sample list; both counts are reported verbatim in Table 1.

## 2. Exhaustive Non-TCGA cBioPortal Methylation Capacity Inventory (All `13` Studies)

| `studyId` | Consortium / Cohort | Cancer Scope | `allSampleCount` | `methylationProfileId` | Assay & Resolution | Meth Samples (`Pts`) | `D207` Sample-Size Power (`80%`) | Raw Enhancer/DMR Coords |
| :--- | :--- | :--- | ---: | :--- | :--- | ---: | :--- | :--- |
| `pancan_hcmi_2025` | HCMI (Pan-Cancer Organoids) | Pan-cancer (24 types; max CRC=182) | `1183` | `pancan_hcmi_2025_methylation_hm450` | HM450 gene-summarized (least-corr probe) | `824` (`535` pts) | `+0.20@m4`, `+0.15@m4`, `+0.10@m1`, `+0.10@m4` | `NO` (gene/promoter only) |
| `aml_target_2018_pub` | TARGET Pediatric AML | Single tumor (AML) | `1025` | `aml_target_2018_pub_methylation_hm27` | HM27 gene-summarized (least-corr probe) | `184` (`184` pts) | `+0.20@m4` | `NO` (gene/promoter only) |
| `all_phase2_target_2018_pub` | TARGET Pediatric ALL Ph-II | Single tumor (ALL) | `1978` | `all_phase2_target_2018_pub_methylation_hm27` | HELP gene-summarized (least-corr probe) | `149` (`102` pts) | `+0.20@m4` | `NO` (gene/promoter only) |
| `brca_aurora_2023` | AURORA US Metastatic BRCA | Single tumor (BRCA, multi-site) | `155` | `brca_aurora_2023_methylation_hm450` | HM450 gene-summarized (GENERIC_ASSAY) | `131` (`51` pts) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |
| `wt_target_2018_pub` | TARGET Pediatric Wilms | Single tumor (Wilms) | `657` | `wt_target_2018_pub_methylation_hm450` | HM450 gene-summarized (least-corr probe) | `126` (`121` pts) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |
| `lusc_cptac_2021` | CPTAC LUSC | Single tumor (LUSC) | `80` (`/samples=108`) | `lusc_cptac_2021_methylation_epic` | EPIC gene-summarized | `103` (`103` pts) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |
| `paad_cptac_2021` | CPTAC PAAD | Single tumor (PAAD) | `140` | `paad_cptac_2021_methylation_epic` | EPIC gene-summarized | `100` (`100` pts) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |
| `luad_cptac_2020` | CPTAC LUAD | Single tumor (LUAD) | `110` | `luad_cptac_2020_methylation_epic` | EPIC gene-summarized | `100` (`100` pts) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |
| `gbm_cptac_2021` | CPTAC GBM | Single tumor (GBM) | `99` | `gbm_cptac_2021_methylation_epic` | EPIC gene-summarized | `97` (`97` pts) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |
| `ucec_cptac_2020` | CPTAC UCEC | Single tumor (UCEC) | `81` (`/samples=95`) | `ucec_cptac_2020_methylation_epic` | EPIC gene-summarized | `91` (`91` pts) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |
| `gbm_mayo_pdx_sarkaria_2019` | Mayo Clinic GBM PDX | PDX models (GBM) | `106` | `gbm_mayo_pdx_sarkaria_2019_methylation_hm450` | EPIC 850K gene-summarized (least-corr probe) | `73` (`73` pts) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |
| `blca_mskcc_solit_2012` | MSK Bladder Cancer | Single tumor (BLCA) | `97` | `blca_mskcc_solit_2012_methylation_hm27` | HM27 gene-summarized (most-neg probe) | `24` (`24` pts) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |
| `brca_metabric` | METABRIC Breast Cancer | Single tumor (BRCA) | `2509` | `brca_metabric_methylation_promoters_rrbs` | Promoter RRBS (TSS -500/+50bp only; no meth SL) | `NONE` (no meth SL) | FAILS ALL (`n < 144`) | `NO` (gene/promoter only) |

## 3. Simulated Monte Carlo Power-Viability Controls (`B = 200`, `is_control = true`, Zero Empirical Outcomes Touched)

Evaluating `D207`'s incremental over-baseline estimand (`Delta_reg - Delta_rand`, `Delta_rand = 0.05`, latent `r_pair = 0.70`, `seed = 20261211`, `B = 200` draws per cell) at the exact empirical sample sizes observed in Table 1: CPTAC EPIC (`n = 100`), largest single-tumor clinical cohort (`n = 184`, `aml_target_2018_pub`; also matching HCMI's max single cancer type `182`), HCMI unique organoid patients (`n = 535`), and HCMI total organoid samples (`n = 824`).

| Sample Size `n` (Empirical Anchor) | Simulated Setting | Analytical `SE_0` | Analytical MDE (`m = 1` / `m = 4`) | MC Mean (`SD`) | Emp Reject `m = 1` (`0.05`) | Emp Reject `m = 4` (`0.0125`) |
| :--- | :--- | ---: | :--- | :--- | ---: | ---: |
| `100` (`cptac_epic_typical_n100`) | Null Type-I | `0.0785` | `+0.1938` / `+0.2401` | `-0.0061` (`0.0798`) | `4.5%` | `2.0%` |
| `100` (`cptac_epic_typical_n100`) | Power (`+0.10`) | `0.0785` | `+0.1938` / `+0.2401` | `+0.1054` (`0.0794`) | `38.5%` | `20.0%` |
| `100` (`cptac_epic_typical_n100`) | Power (`+0.15`) | `0.0785` | `+0.1938` / `+0.2401` | `+0.1378` (`0.0825`) | `52.5%` | `32.0%` |
| `100` (`cptac_epic_typical_n100`) | Power (`+0.20`) | `0.0785` | `+0.1938` / `+0.2401` | `+0.1996` (`0.0748`) | `83.5%` | `62.0%` |
| `184` (`largest_single_tumor_aml_target_n184`) | Null Type-I | `0.0575` | `+0.1423` / `+0.1763` | `-0.0057` (`0.0615`) | `5.5%` | `1.5%` |
| `184` (`largest_single_tumor_aml_target_n184`) | Power (`+0.10`) | `0.0575` | `+0.1423` / `+0.1763` | `+0.1035` (`0.0609`) | `51.5%` | `28.5%` |
| `184` (`largest_single_tumor_aml_target_n184`) | Power (`+0.15`) | `0.0575` | `+0.1423` / `+0.1763` | `+0.1455` (`0.0599`) | `81.0%` | `59.5%` |
| `184` (`largest_single_tumor_aml_target_n184`) | Power (`+0.20`) | `0.0575` | `+0.1423` / `+0.1763` | `+0.1983` (`0.0624`) | `96.5%` | `86.5%` |
| `535` (`hcmi_pancan_organoid_patients_n535`) | Null Type-I | `0.0335` | `+0.0832` / `+0.1031` | `-0.0017` (`0.0353`) | `5.5%` | `2.0%` |
| `535` (`hcmi_pancan_organoid_patients_n535`) | Power (`+0.10`) | `0.0335` | `+0.0832` / `+0.1031` | `+0.0976` (`0.0345`) | `89.0%` | `70.5%` |
| `535` (`hcmi_pancan_organoid_patients_n535`) | Power (`+0.15`) | `0.0335` | `+0.0832` / `+0.1031` | `+0.1498` (`0.0328`) | `99.5%` | `98.5%` |
| `535` (`hcmi_pancan_organoid_patients_n535`) | Power (`+0.20`) | `0.0335` | `+0.0832` / `+0.1031` | `+0.2005` (`0.0373`) | `100.0%` | `99.5%` |
| `824` (`hcmi_pancan_organoid_samples_n824`) | Null Type-I | `0.0270` | `+0.0670` / `+0.0831` | `+0.0044` (`0.0272`) | `6.5%` | `2.0%` |
| `824` (`hcmi_pancan_organoid_samples_n824`) | Power (`+0.10`) | `0.0270` | `+0.0670` / `+0.0831` | `+0.1012` (`0.0272`) | `97.5%` | `93.0%` |
| `824` (`hcmi_pancan_organoid_samples_n824`) | Power (`+0.15`) | `0.0270` | `+0.0670` / `+0.0831` | `+0.1491` (`0.0271`) | `100.0%` | `100.0%` |
| `824` (`hcmi_pancan_organoid_samples_n824`) | Power (`+0.20`) | `0.0270` | `+0.0670` / `+0.0831` | `+0.1978` (`0.0254`) | `100.0%` | `100.0%` |

- **Power Takeaways:** At CPTAC size (`n = 100`), empirical `m = 4` power is only **`20.0%`** for `+0.10`, **`32.0%`** for `+0.15`, and **`62.0%`** for `+0.20` (confirming `D207`: powered only for `>= +0.24`). Even at the largest single-tumor clinical cohort (`n = 184`), `m = 4` power is only **`28.5%`** for `+0.10` and **`59.5%`** for `+0.15`, reaching `>= 80%` only for large `+0.20` excess (**`86.5%`**) — and `aml_target_2018_pub` uses legacy promoter-biased `HM27` gene summaries, not raw enhancer DMRs. Only at pan-cancer pooled organoid sizes (`n = 535` patients / `n = 824` samples) would `+0.10` excess at `m = 4` become powered (`70.5%` / `93.0%`), but `pancan_hcmi_2025` is neither a single-tumor cohort nor probe/enhancer-resolved.

## 4. Formal Written Closure & Re-Opening Conditions (`09-2`)

Because live cBioPortal hosts **`0/13`** non-TCGA single-tumor clinical cohorts with `n >= 400` methylation samples and **`0/13`** non-TCGA studies with raw enhancer/DMR CpG probe coordinates (meeting `0/2` of `D207`'s required independent cohorts), **we formally close the public-cBioPortal regulatory-region methylation line in writing**. Zero empirical methylation panels are opened on CPTAC-sized or other gene-summarized cBioPortal studies. Re-opening the regulatory-region DMR question in a future wave strictly requires sourcing raw IDAT / WGBS / RRBS probe-level matrices from external repositories (**GDC, PDC, GEO, or EGA**) covering at least **`2` independent non-TCGA single-tumor cohorts**, each with **`n >= 400`** (`>= 621` MC-calibrated for `+0.10` at `m = 4`), **`B >= 1,000`** matched-null permutations, and the incremental over-baseline estimand `Delta_reg - Delta_rand`.

## Opposite findings

1. **One non-TCGA cBioPortal study DOES exceed `n = 400` total methylation samples (`pancan_hcmi_2025`, `n = 824` samples / `535` unique patients):** A naive filter on `meth_sample_count >= 400` without inspecting cohort composition or assay resolution would appear to pass `1` study (`m = 4` simulated power `93.0%` at `+0.10` excess). Inspecting metadata shows it is a mixed pan-cancer organoid collection across `24` cancer types (max single type `182`) with gene-summarized `HM450` (not raw enhancer/DMR probes), so it cannot test single-tumor regulatory-region DMRs.
2. **`brca_metabric` has `2,509` total samples and a promoter `RRBS` profile, yet exposes no methylation sample list on cBioPortal:** Although total cohort size exceeds `400`, its cBioPortal profile is explicitly restricted to `TSS -500/+50 bp` promoter averages (zero distal enhancers) and provides no dedicated methylation sample list (`0/8` sample lists); raw enhancer-resolution RRBS/beta matrices require external EGA/GEO access.
3. **Large `+0.20` excess IS powered at `n = 184` (`86.5%` at `m = 4`):** On `aml_target_2018_pub` (`n = 184`), an unusually large incremental excess (`>= +0.20`) would be detectable in sample size alone, but `aml_target_2018_pub` exposes only legacy `HM27` promoter-biased gene-summarized methylation rather than distal regulatory/enhancer DMRs.
4. **Simulated MC null calibration shows mild finite-sample Type-I fluctuation (`4.5%`–`6.5%` at `m = 1`):** Consistent with `D207`, latent-predictor `r_pair = 0.70` induces empirical metric correlation slightly below `0.70`, causing simulated SD to slightly exceed analytical `SE_0` (`mc_sd / se_0` up to `1.071`).

## Exploratory Scope & Limitations

This package is strictly **Exploratory** computational feasibility and metadata capacity research on public cBioPortal study/profile/sample-list metadata paired with simulated Gaussian-copula power controls. Zero patient methylation beta values or clinical outcomes were accessed or modeled. Public cBioPortal metadata reflects live API counts on `2026-12-08`; future external data releases on GDC/PDC/GEO/EGA are outside cBioPortal's gene-summarized catalog. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made.

## Corrections after review

Round REV-2026-12-08-12 read the embedded 57-line verifier (json, math, urllib GET only; hash matches) and ran it live: PASS (9/9 live counts and 10/10 methylation sample lists, 13 studies, 3415 rows, difference 4e-08). At source: cBioPortal lists 556 studies, as the package says. Reading: this answers 09-2 by closing in writing the public-cBioPortal regulatory-region methylation line: none of 13 non-TCGA methylation studies exposes enhancer or DMR coordinates and none of the single-tumour cohorts reaches n = 400 (largest 184). The power figures (28.5% at n = 184 for +0.10 at m = 4) are simulated under the D207 assumption (paired correlation 0.70), not measured. The closure covers the public cBioPortal inventory; it does not cover data held elsewhere (for example GEO or controlled-access cohorts). One study counted as large (pancan_hcmi_2025, 824 methylation samples) is a 24-cancer organoid collection with gene-summarised methylation, so it is not a single-tumour test.
