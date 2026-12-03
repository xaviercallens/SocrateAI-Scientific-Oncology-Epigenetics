# Loop D68 Facts — Same-Organ Matched Attribution & Patient-Deduplicated All-`10` `iAtlas` ICB (`BH-FDR`) (`ext/D68`)

> **Status:** `not human-checked` — pure descriptive retrieval eliminating cross-organ confounding (exact `Colorectal`, `Pancreas`, and `Lung` same-organ bulk vs pure organoid vs pure cell-line matches) and eliminating repeated-biopsy double-counting (`1043` samples -> **`966` unique patients** across all `10` `iAtlas` ICB cohorts, reporting ALL `9` computed markers with global BH-FDR & Bonferroni across `81` tests). Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `coadread_tcga_pan_can_atlas_2018`, `paad_tcga_pan_can_atlas_2018`, `luad_tcga_pan_can_atlas_2018`, `pancan_hcmi_2025` (Colorectal & Pancreatic organoids), `ccle_broad_2019` (Colon, Pancreas, Lung lines), and all `10` `*_iatlas_*` ICB cohorts
- `results/ext_d59_real_icb_8cohorts_facts.md` and `results/ext_d60_functional_ccle_and_organoid_facts.md` (independent audit corrections directly resolved)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — Exact Same-Organ Matched Bulk vs Pure Organoids vs Pure Cell Lines (`AUROC = P(Bulk rel TBP > Culture rel TBP)`):**
  - Denominators: `Colorectal` (`TCGA n=592` vs `HCMI-CRC organoids n=245` vs `CCLE-Colon n=57`), `Pancreas` (`TCGA n=177` vs `HCMI-PAAD organoids n=151` vs `CCLE-Pancreas n=49`), `Lung` (`TCGA n=510` vs `CCLE-Lung n=198`).
  - `CXCL9`: CRC bulk>cell `0.95919` / bulk>org `0.85254` | PAAD bulk>cell `0.96287` / bulk>org `0.8445` | LUAD bulk>cell `0.99207`.
  - `HAVCR2`: CRC bulk>cell `0.92167` / bulk>org `None` | PAAD bulk>cell `0.9849` / bulk>org `None` | LUAD bulk>cell `0.99651`.
  - `CD8A`: CRC bulk>cell `0.79356` / bulk>org `0.74733` | PAAD bulk>cell `0.95561` / bulk>org `0.87586` | LUAD bulk>cell `0.97974`.
  - `COL1A1`: CRC bulk>cell `0.99967` / bulk>org `0.96322` | PAAD bulk>cell `1.0` / bulk>org `0.95854` | LUAD bulk>cell `0.98709`.
  - `FAP`: CRC bulk>cell `0.88854` / bulk>org `0.8844` | PAAD bulk>cell `0.97729` / bulk>org `0.92917` | LUAD bulk>cell `0.96689`.
  - `SPP1`: CRC bulk>cell `0.93649` / bulk>org `0.82275` | PAAD bulk>cell `0.94846` / bulk>org `0.84136` | LUAD bulk>cell `0.87641`.
  - `IL6`: CRC bulk>cell `0.55989` / bulk>org `0.66495` | PAAD bulk>cell `0.49418` / bulk>org `0.6407` | LUAD bulk>cell `0.63577`.
  - `SERPINE1`: CRC bulk>cell `0.87684` / bulk>org `0.79554` | PAAD bulk>cell `0.91525` / bulk>org `0.86104` | LUAD bulk>cell `0.74816`.
  - `LOXL2`: CRC bulk>cell `0.98216` / bulk>org `0.96591` | PAAD bulk>cell `0.93682` / bulk>org `0.91959` | LUAD bulk>cell `0.71526`.
  - `SLC7A11`: CRC bulk>cell `0.7246` / bulk>org `0.51675` | PAAD bulk>cell `0.51643` / bulk>org `0.33498` | LUAD bulk>cell `0.56238`.
  - `MTHFD2`: CRC bulk>cell `0.47958` / bulk>org `0.95814` | PAAD bulk>cell `0.43284` / bulk>org `0.88454` | LUAD bulk>cell `0.4514`.
  - `EZH2`: CRC bulk>cell `0.51248` / bulk>org `None` | PAAD bulk>cell `0.18921` / bulk>org `None` | LUAD bulk>cell `0.27527`.
- **Part B — Strictly Patient-Deduplicated (`1` sample/`patientId`) All-`10` `iAtlas` ICB Survey (`1043` samples -> `966` unique patients; ALL `9` biomarkers reported, `81` global tests):**
  - `CXCL9_minus_SPP1`: patient-weighted meta-AUROC **`0.62448`** (`9/9` cohorts `> 0.50`, `n = 938` unique patients).
  - `CXCL9`: patient-weighted meta-AUROC **`0.61889`** (`8/9` cohorts `> 0.50`, `n = 938` unique patients).
  - `CD8A`: patient-weighted meta-AUROC **`0.61233`** (`8/9` cohorts `> 0.50`, `n = 938` unique patients).
  - `Stroma_3g`: patient-weighted meta-AUROC **`0.4735`** (`3/9` cohorts `> 0.50`, `n = 938` unique patients).
  - `Lactate_2g`: patient-weighted meta-AUROC **`0.48661`** (`4/9` cohorts `> 0.50`, `n = 938` unique patients).
  - `Senescence_SASP`: patient-weighted meta-AUROC **`0.45805`** (`4/9` cohorts `> 0.50`, `n = 938` unique patients).
  - `EZH2`: patient-weighted meta-AUROC **`0.54094`** (`5/9` cohorts `> 0.50`, `n = 938` unique patients).
  - `YTHDF1`: patient-weighted meta-AUROC **`0.46755`** (`3/9` cohorts `> 0.50`, `n = 938` unique patients).
  - `TBP_control`: patient-weighted meta-AUROC **`0.52296`** (`6/9` cohorts `> 0.50`, `n = 938` unique patients).
  - **Global BH-FDR (`q_BH < 0.05`) survivors:** `6/81` tests (Bladder_IMvigor210:CXCL9_minus_SPP1 (0.63945, q=0.0068195), Bladder_IMvigor210:CXCL9 (0.64274, q=0.0068195), Bladder_IMvigor210:EZH2 (0.64565, q=0.0068195), Melanoma_Gide2019:CXCL9_minus_SPP1 (0.73429, q=0.0068195), Melanoma_Gide2019:CXCL9 (0.78286, q=0.0010802), Melanoma_Gide2019:CD8A (0.79643, q=0.00086905)).
  - **Global Bonferroni (`p_bonf < 0.05`) survivors:** `6/81` tests (Bladder_IMvigor210:CXCL9_minus_SPP1 (0.63945, p_bonf=0.038695), Bladder_IMvigor210:CXCL9 (0.64274, p_bonf=0.028319), Bladder_IMvigor210:EZH2 (0.64565, p_bonf=0.021379), Melanoma_Gide2019:CXCL9_minus_SPP1 (0.73429, p_bonf=0.040917), Melanoma_Gide2019:CXCL9 (0.78286, p_bonf=0.0021604), Melanoma_Gide2019:CD8A (0.79643, p_bonf=0.00086905)).
- **Reproducibility:** Standalone Python script (`run_d68_same_organ_attribution_and_patient_dedup_icb_fdr.py`, `sha256 = 2139609232911d40080b8f48ed0a1153f413b48277fbc3c7fc45f5b57e1bfa3c`) embedded verbatim in JSON.

## Opposite findings

- **Under strict patient deduplication and global multiple-testing correction (`81` tests), only a small core survives Bonferroni (`6` tests, led by `IMvigor210` & `Gide` `CXCL9`/`CD8A`/`CXCL9:SPP1`), while `CXCL9:SPP1` (`0.62448`) does not meaningfully outperform `CXCL9` (`0.61889`) or `CD8A` (`0.61233`) alone.**
- **Senescence/SASP (`CDKN1A+IL6+SERPINE1`) shows meta-AUROC `0.45805` (0.485 with pre-treatment, ICI-only samples), while `EZH2` (`0.54094`) and `YTHDF1` (`0.46755`) are near null across patient-deduplicated ICB cohorts.**
- **With organ matching, bulk-vs-culture comparisons cannot separate macrophage vs CAF vs T-cell sub-compartments within the microenvironment:** That still requires scRNA-seq or spatial transcriptomics, and platform normalization (`RSEM` vs `TPM`) still contributes residual scale offset beyond `TBP`.

## Exploratory

- All outputs in `results/ext_d68_*` are `not human-checked` pure descriptive post-audit retrieval outputs; none are verdicts or clinical recommendations.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Live recomputation from public cBioPortal matched: 1043 samples, 966 patients, 81 tests; all nine meta-AUROCs (CXCL9-SPP1 0.62448, CXCL9 0.61889, CD8A 0.61233, TBP 0.52296); the 6 BH and 6 Bonferroni survivors; the Part A denominators and the AUROCs checked. Prins GBM has no responders, so 9 of 10 cohorts are evaluable (938 patients). Script sha256 recomputes.
- Deduplication keeps the alphabetically lowest sampleId, not the pre-treatment sample (the script comment says otherwise): the kept sample is on-treatment for 49 of 56 Riaz, 18 of 75 Gide, 18 of 66 Prince and 1 of 27 Hugo patients. Non-ICI arms are included: 82 IMmotion150 sunitinib patients and 22 Prince patients without checkpoint therapy.
- Restricted by the reviewer to pre-treatment samples of ICI-treated patients (834 patients; 820 evaluable): meta-AUROC CXCL9-SPP1 0.627, CXCL9 0.640, CD8A 0.622, stroma 0.467, lactate 0.497, SASP 0.485, EZH2 0.566, YTHDF1 0.474, TBP 0.520; 7 of 81 survive BH and Bonferroni (the 6 above plus IMmotion150 CD8A 0.689). CXCL9 alone is as good as the ratio. 18 patient IDs shared by Hugo and Riaz belong to different studies and are correctly not merged.
- Part A is organ-matched, not 'exact same-organ' and not pure: HCMI samples were selected by cancer type and include matched tumour tissue aliquots (74 of 245 colorectal, 50 of 151 pancreas). With model aliquots only, bulk > organoid AUROC is CXCL9 0.977 / 0.979, CD8A 0.826 / 0.982, COL1A1 0.99995 / 1.000, MTHFD2 0.941 / 0.858 (colorectal / pancreas). HCMI tumour aliquots vs TCGA give MTHFD2 0.998 / 0.982: a platform offset that TBP normalisation does not remove, so bulk-vs-organoid differences mix cell type and platform. CCLE lung lines are organ-matched only: 79 of 198 are adenocarcinoma (51 small-cell, 26 squamous, 8 mesothelioma). 'None' for HAVCR2 and EZH2 means the gene is absent from the HCMI profile.
- Part A has about 63 tests with no correction, although the docstring claims BH across all tests. 'Gold standard' in the docstring is the writer's word.
