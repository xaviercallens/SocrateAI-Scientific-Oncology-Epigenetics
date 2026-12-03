# Loop D43 Facts — Live Real-Human TCGA Analysis of `MSI-H/WRN`, `B2M/JAK1/2` Escape & `CHIP` Age (`ext/D43`)

> **Status:** `not human-checked` — pure descriptive retrieval across `4` real human TCGA cohorts (`Colon`, `Endometrial`, `Gastric`, `AML`) with zero model fitting on retrieved data, plus an `n = 1` vs `n = 1` GDC raw HM450 probe-harmonization pilot. Research-only observational genomics; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 7ab9bd2f8a2b5637c47db963a4019a12fd0219a0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`) PanCanAtlas 2018 studies: `coadread_tcga_pan_can_atlas_2018`, `ucec_tcga_pan_can_atlas_2018`, `stad_tcga_pan_can_atlas_2018`, `laml_tcga_pan_can_atlas_2018`
- Live public GDC REST API (`https://api.gdc.cancer.gov/data`) pilot files `93a25f5e-7ed0-4227-9f7f-39811df7aec4` (Stage-I COAD) and `e3d47174-60aa-4548-a8e6-30681b583ecf` (Solid Tissue Normal COAD)
- `results/ext_d42_autoresearch_wave2_breakthroughs.json` (Wave-2 screening candidates `B45`, `B13`, `B46`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **`B13` (`MSI-H` vs `MSS` across `3` real human MSI-prone organs, total `n = 1526`):**
  - `Colon` (`n = 590`, `MSI-H = 99`): `MLH1` silencing `AUROC = 0.18824` (`p = 1.1932e-22`), 4-gene immune surge (`CD8A/IFNG/CXCL9/CD274`) `AUROC = 0.80748` (`p = 4.4718e-22`), `WRN` mRNA `AUROC = 0.57572` (`p = 0.017388`).
  - `Endometrial` (`n = 526`, `MSI-H = 169`): `MLH1` `AUROC = 0.13842`, 4-gene immune `AUROC = 0.66387` (`p = 1.2527e-09`), `WRN` `AUROC = 0.51073` (`p = 0.69102`).
  - `Gastric` (`n = 410`, `MSI-H = 78`): `MLH1` `AUROC = 0.04584`, 4-gene immune `AUROC = 0.71258` (`p = 5.0711e-09`), `WRN` `AUROC = 0.62554` (`p = 0.00055755`).
- **`B46` (`B2M/JAK1/JAK2` immunoediting escape mutations across the same `3` organs):**
  - Massive enrichment inside `MSI-H` tumors: `Colon` `0.2727` vs `0.0367` (`OR = 9.8542`, `p = 6.6612e-12`; immune pressure `AUROC = 0.80775`), `Endometrial` `0.3905` vs `0.0924` (`OR = 6.2913`, `p = 3.2922e-15`), `Gastric` `0.4103` vs `0.0211` (`OR = 32.2981`, `p = 1.1117e-19`).
- **`B45` (`DNMT3A/TET2/ASXL1` age association):**
  - `TCGA-LAML` myeloid (`n = 200`, mut `n = 66`, prevalence `0.33`): median age `60.5` (mut) vs `55.0` (WT), `AUROC = 0.60889` (`p = 0.012369`).
  - Pooled `MSS` solid tumors (`n = 1174`, mut `n = 60`): median age `60.0` vs `66.0`, `AUROC = 0.36914` (`p = 0.00062627`).
- **GDC raw HM450 probe-harmonization pilot (`n = 1` Stage-I COAD vs `n = 1` Normal COAD):** exact clinical `SEPT9` v2 CpGs jump (`cg17300544`: `0.0305` -> `0.8499`; `cg20275528`: `0.0215` -> `0.5038`), `SHOX2` (`cg01557547`: `0.0425` -> `0.7472`), `NDRG4` (`cg01466678`: `0.0315` -> `0.4155`), while harmonized `ACTB` (`cg23162587`: `0.0349` -> `0.0455`) and `GAPDH` (`cg00241355`: `0.0930` -> `0.0634`) remain flat.
- **Reproducibility:** Standalone script (`run_d43_real_tcga_msi_wrn_escape_chip.py`, `sha256 = a7ae8ab65bbcaef173fea7d254a76bf4d0e3027600dbb148c8cf9ab1d2f8f9b7`) embedded verbatim in JSON.

## Opposite findings

- **Bulk `WRN` mRNA expression does NOT strongly distinguish `MSI-H` from `MSS`:** `WRN` mRNA `AUROC` is weak/modest across `Colon` (`0.57572`), `Endometrial` (`0.51073`), and `Gastric` (`0.62554`) — consistent with biology where `WRN` synthetic lethality in `MSI-H` comes from functional helicase dependency on TA-dinucleotide repeat expansions, NOT from `WRN` transcriptional overexpression!
- **Tumor-only `DNMT3A/TET2/ASXL1` somatic calls are NOT blood CHIP measurements:** `TCGA-LAML` validates strong myeloid age association (`60.5` vs `55.0` years), while `MSS` solid-tumor calls (`AUROC = 0.36914`, `p = 0.00062627`) do not measure white-blood-cell CHIP in healthy plasma cfDNA.
- **GDC `/data` bulk download rate-limiting:** Multi-file sequential GDC `/data` downloads encountered repeated `curl 56` connection resets; only the `n = 1` vs `n = 1` probe-harmonization pilot completed cleanly, so multi-sample harmonized GDC cohorts remain an open next step.

## Exploratory

- All outputs in `results/ext_d43_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical statements.
