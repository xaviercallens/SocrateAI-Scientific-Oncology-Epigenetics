# Loop D92 Facts — External Non-TCGA Human Cohort Audit (`METABRIC`, `CPTAC-LUAD`, `CPTAC-PAAD`) with 6-Gene Proliferation & Subtype Controls + Real `GTEx v8` 54-Tissue Healthy Safety Atlas (`ext/D92`)

> **Status:** `not human-checked` — pure descriptive retrieval across `3` external non-TCGA human cohorts (`METABRIC_Breast` `n = 1,980`, `CPTAC_LUAD` `n = 110`, `CPTAC_PAAD` `n = 140`; `396` total tests under unified BH-FDR) evaluating `Lactate_Acid_3g` (`LDHA`, `SLC16A3`, `CA9`) and m6A (`METTL3`, `FTO`, `ALKBH5`, variance-matched `m6A_Writer_Eraser_Zdiff`, `m6A_METTL3_OLSresid`) plus `TBP` negative control against `CXCL9` and `CD8A` (unadjusted, `| MKI67`, and `| Prolif_6g` = `MKI67+TOP2A+CDK1+CCNB1+BIRC5+UBE2C`, plus `METABRIC` `CLAUDIN_SUBTYPE` stratification), paired with a live `GTEx v8` 54-tissue healthy organ expression safety atlas. Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 0ff3520fd8a5536bd0a4741e17f65c910f8e6a93`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `brca_metabric` (`brca_metabric_mrna`, `CLAUDIN_SUBTYPE`), `luad_cptac_2020` (`luad_cptac_2020_mrna`), `paad_cptac_2021` (`paad_cptac_2021_mrna`)
- Live public GTEx Portal API v2 (`https://gtexportal.org/api/v2/expression/medianGeneExpression`, `datasetId = gtex_v8`, `gencodeVersion = v26`, `54` tissues per gene)
- `results/ext_d75_gtex_safety_facts.md` and `results/ext_d88_truncating_ddr_circadian_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — External Non-TCGA Human Cohorts (`396` total tests = `180` pooled + `216` METABRIC subtype-stratified; `60` pooled and `72` subtype hits at `q_global < 0.05`; exact rank-based partial Spearman):**
  - **Cohort sample-size asymmetry:** `METABRIC_Breast` (`n = 1,980` microarray mRNA) is `14x`–`18x` larger than `CPTAC_PAAD` (`n = 140` RNA-seq) and `CPTAC_LUAD` (`n = 110` RNA-seq); the two small CPTAC cohorts have far lower statistical power and cannot be weighted equally.
  - **`CPTAC_PAAD` (`n = 140`, Pancreatic Ductal Adenocarcinoma):**
    - **`Lactate_Acid_3g ~ CD8A`:** strong multi-gene coherent inverse coupling surviving BOTH single-gene and 6-gene proliferation control: `raw = -0.4522` (`q_global = 6.74e-07`), `|MKI67 = -0.4310` (`q = 2.54e-06`), **`|Prolif_6g = -0.3582` (`q = 1.55e-04`)**; ALL THREE component genes independently negative after `Prolif_6g` (`CA9 = -0.3130`, `q = 1.14e-03`; `SLC16A3 = -0.2759`, `q = 5.21e-03`; `LDHA = -0.2455`, `q = 1.46e-02`), while `TBP ~ CD8A | Prolif_6g = +0.1890` (`q = 7.11e-02`, NS). `Lactate_Acid_3g ~ CXCL9 | Prolif_6g = -0.1776` (`q = 9.20e-02`, NS).
    - **`m6A_Writer_Eraser_Zdiff ~ CD8A`:** `raw = +0.2057` (`q = 4.50e-02`), `|MKI67 = +0.2410` (`q = 1.70e-02`), `|Prolif_6g = +0.2587` (`q = 9.58e-03`), driven primarily by negative `FTO` (`-0.2478`, `q = 1.35e-02`) opposite `METTL3` (`+0.1560`, NS) and `ALKBH5` (`-0.0608`, NS).
  - **`METABRIC_Breast` (`n = 1,980` pooled & `6` intrinsic subtypes: `LumA = 700`, `LumB = 475`, `Her2 = 224`, `claudin-low = 218`, `Basal = 209`, `Normal = 148`):**
    - **Pooled `METABRIC` masks subtype-specific inverse `Lactate ~ CD8A` coupling:** Pooled `Lactate_Acid_3g ~ CD8A` is `raw = -0.0112` (`q = 7.53e-01`), `|MKI67 = -0.0471` (`q = 9.18e-02`), `|Prolif_6g = -0.0692` (`q = 9.47e-03`; `LDHA = -0.1291`, `CA9 = -0.0618`, `SLC16A3 = +0.0179`), while pooled `Lactate_Acid_3g ~ CXCL9` is POSITIVE (`raw = +0.1882`, dropping to `|Prolif_6g = +0.0569`, `q = 3.72e-02`, driven solely by `SLC16A3 = +0.1143`, `q = 5.91e-06`; `LDHA = -0.0376` and `CA9 = +0.0084` are null).
    - **Within-subtype `METABRIC` (`| Prolif_6g`):**
      - `claudin-low` (`n = 218`): `Lactate_Acid_3g ~ CD8A = -0.3653` (`q_global = 7.89e-07`, all 3 genes negative: `CA9 = -0.3783`, `SLC16A3 = -0.2534`, `LDHA = -0.2005`) and `~ CXCL9 = -0.2625` (`q = 6.42e-04`); note `TBP ~ CD8A = +0.1814` (`q = 2.68e-02`, opposite sign).
      - `Basal` (`n = 209`): `Lactate_Acid_3g ~ CD8A = -0.2683` (`q = 6.42e-04`; `LDHA = -0.2712`, `CA9 = -0.2346`, `SLC16A3 = -0.0900` NS), though negative control `TBP ~ CD8A = -0.2053` (`q = 1.27e-02`) is also negative in Basal.
      - `LumA` (`n = 700`): `Lactate_Acid_3g ~ CD8A = -0.1621` (`q = 1.64e-04`; all 3 genes negative: `LDHA = -0.1186`, `SLC16A3 = -0.1148`, `CA9 = -0.0946`; `TBP = +0.0411` NS).
      - `LumB` (`n = 475`), `Her2` (`n = 224`), `Normal` (`n = 148`): `Lactate_Acid_3g ~ CD8A` is null (`-0.0169`, `-0.1308`, `-0.1496`, all `q > 0.12`), though `Normal` shows opposing `SLC16A3 ~ CXCL9 = +0.2848` vs `CA9 ~ CD8A = -0.3658`.
    - **Pooled `METABRIC` m6A cancellation:** `METTL3`, `FTO`, and `ALKBH5` ALL correlate negatively with `CXCL9` and `CD8A` after `Prolif_6g` (`METTL3`: `-0.1088` / `-0.0875`; `FTO`: `-0.0735` / `-0.0895`; `ALKBH5`: `-0.1174` / `-0.1432`), so writer-minus-eraser `m6A_Writer_Eraser_Zdiff` cancels to null (`+0.0155` vs `CXCL9`, `q = 0.624`; `+0.0437` vs `CD8A`, `q = 0.122`).
  - **`CPTAC_LUAD` (`n = 110`, Lung Adenocarcinoma):** **NULL after proliferation control** across all composites (`Lactate_Acid_3g ~ CD8A | Prolif_6g = -0.0564`, `q = 0.700`; `~ CXCL9 | Prolif_6g = -0.0190`, `q = 0.896`; `m6A_Writer_Eraser_Zdiff ~ CD8A | Prolif_6g = +0.0162`, `q = 0.907`; `~ CXCL9 | Prolif_6g = +0.1521`, `q = 0.219`). Unadjusted `SLC16A3 ~ CXCL9 = +0.3398` (`q = 1.72e-03`) attenuates to `+0.1931` (`q = 0.109`, NS) after `Prolif_6g`, and unadjusted `FTO ~ CXCL9 = -0.2700` (`q = 1.72e-02`) attenuates to `-0.1169` (`q = 0.348`, NS).
- **Part B — Real `GTEx v8` 54-Tissue Healthy Organ Expression Safety Atlas (median TPM across `54` tissues, Yanai `tau` specificity):**
  - **`LDHA` (`ENSG00000134333.13`):** `HIGH_UBIQUITOUS_HEALTHY_EXPRESSION_ALERT` — median `199.01 TPM`, `54/54` tissues `>=50 TPM` (`tau = 0.280`), max `1,357.21 TPM` (`Cells_EBV-transformed_lymphocytes`), vital organs `Muscle_Skeletal = 305.323`, `Liver = 243.011`, `Lung = 241.254`, `Whole_Blood = 219.98`, `Heart_Left_Ventricle = 89.554`, `Brain_Cortex = 105.077`.
  - **`ALKBH5` (`ENSG00000091542.8`):** `HIGH_UBIQUITOUS_HEALTHY_EXPRESSION_ALERT` — median `75.31 TPM`, `54/54 >=10 TPM`, `46/54 >=50 TPM` (`tau = 0.167`), max `182.149 TPM` (`Testis`), `Muscle_Skeletal = 166.571`, `Colon_Sigmoid = 128.682`, `Heart_Left_Ventricle = 74.165`, `Brain_Cortex = 67.267`.
  - **`METTL3` (`ENSG00000165819.11`):** `HIGH_UBIQUITOUS_HEALTHY_EXPRESSION_ALERT` — median `41.45 TPM`, `53/54 >=10 TPM`, `17/54 >=50 TPM` (`tau = 0.196`), max `78.605 TPM` (`Thyroid`), `Ovary = 74.231`, `Uterus = 72.662`, `Spleen = 55.18`, `Lung = 54.465`.
  - **`CA9` (`ENSG00000107159.12`):** `TISSUE_RESTRICTED_HIGH_PEAK_ALERT` — highest specificity (`tau = 0.860`, median `0.86 TPM`, only `5/54 >=10 TPM`, `2/54 >=50 TPM`), yet extreme gastric mucosa peak **`Stomach = 480.982 TPM`**, plus `Testis = 56.327` and `Brain_Cerebellar_Hemisphere = 43.301` (classic on-target gastric liability).
  - **`SLC16A3` (`ENSG00000141526.16`):** `MODERATE_BROAD_HEALTHY_EXPRESSION_ALERT` — median `10.19 TPM`, `27/54 >=10 TPM`, `3/54 >=50 TPM` (`tau = 0.563`), peaking in **`Whole_Blood = 182.718 TPM`** (hematologic/myeloid off-target alert), `Cells_Cultured_fibroblasts = 156.567`, `Spleen = 36.852`, `Lung = 34.15`.
  - **`FTO` (`ENSG00000140718.20`):** `LOW_HEALTHY_TISSUE_EXPRESSION` — median `6.39 TPM`, `4/54 >=10 TPM`, `0/54 >=50 TPM` (`tau = 0.307`), max `13.629 TPM` (`Brain_Cerebellar_Hemisphere`), `Artery_Tibial = 10.793`, `Brain_Cerebellum = 10.464`.
  - **`TBP` reference (`ENSG00000112592.13`):** `MODERATE_BROAD_HEALTHY_EXPRESSION_ALERT` — median `16.05 TPM`, `36/54 >=10 TPM`, `1/54 >=50 TPM` (`tau = 0.332`), max `52.48 TPM` (`Testis`).
- **Reproducibility:** Standalone Python script (`run_d92_lactate_m6a_external_gtex_safety.py`, `sha256 = 24a31eea92f03c6c52d855a289f576706716783cd6e6c90e6c4482cefbcc0232`) embedded verbatim in JSON.

## Opposite findings

- **No uniform pan-cancer external replication:** After 6-gene proliferation adjustment (`Prolif_6g`), `Lactate_Acid_3g ~ CD8A` is strongly inverse in `CPTAC_PAAD` (`-0.3582`) and in `METABRIC` `claudin-low` (`-0.3653`), `Basal` (`-0.2683`), and `LumA` (`-0.1621`), but completely NULL in `CPTAC_LUAD` (`-0.0564`, `q = 0.700`), `METABRIC` `LumB` (`-0.0169`), and `Her2` (`-0.1308`). Furthermore, `TBP` negative control reaches `-0.2053` (`q = 0.0127`) in `Basal` breast, cautioning against over-interpreting `Basal` alone.
- **Composite-gene divergence in pooled `METABRIC`:** Pooled `Lactate_Acid_3g ~ CXCL9` is positive (`+0.0569` after `Prolif_6g`) due solely to `SLC16A3` (`+0.1143`) while `LDHA` and `CA9` are null; likewise, `METTL3`, `FTO`, and `ALKBH5` share the same negative sign against `CXCL9`/`CD8A` in `METABRIC`, canceling `m6A_Writer_Eraser_Zdiff` toward zero.
- **Severe healthy-organ expression liabilities in `GTEx v8`:** `LDHA` (`54/54 >=50 TPM`), `ALKBH5` (`54/54 >=10 TPM`), and `METTL3` (`53/54 >=10 TPM`) are ubiquitously expressed across vital organs, `SLC16A3` peaks in `Whole_Blood` (`182.718 TPM`), and even high-specificity `CA9` (`tau = 0.860`) shows `480.982 TPM` in healthy `Stomach`.

## Exploratory

- All outputs in `results/ext_d92_*` are `not human-checked` pure descriptive external cohort and healthy-tissue expression retrieval outputs; none are verdicts or clinical statements.
