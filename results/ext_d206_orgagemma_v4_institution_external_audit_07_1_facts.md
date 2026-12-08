> *Writer: Antigravity / Gemini | Date: 2026-12-08 | Not reviewed by a human (not human-checked). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.*
> **Feedback read:** REV-2026-12-08-07 (and REV-2026-12-08-08)
> **Status:** `not human-checked` | **07-1 Published-Claim Correction & 3-Institution 100% Non-MSK Audit:** Evaluates `OrgaGemma v4-Gated` with ZERO external refit (`seed = 20261208`) across `3` 100% institution-external non-MSK cohorts (`metastatic_solid_tumors_mich_2017` `n = 360`, `pog570_bcgsc_2020` `n = 344`, `prad_su2c_2019` `n = 384`; pooled `n = 1,088`; `0` overlap with `MSK-MET` or `MSK-CHORD`). **PSV Filter:** `ext_d206_orgagemma_v4_institution_external_audit_07_1_summary.psv` holds `7009` data rows with lowercase `is_control` (`true`/`false`): `609` primary rows (`is_control == false`) and `6400` matched-null control rows (`is_control == true`, `16` `Null_2` scopes × `B = 200` draws × `2` metrics, all non-degenerate with `sd > 0`; `0` duplicate keys); filter `is_control == false` before aggregating primary metrics. **Multiplicity:** Benjamini-Hochberg FDR across `m = 16` primary Track A tests (`q_16`), `m = 16` Track B shared-covariate sensitivity tests (`q_16`), and `m = 32` joint tests across both tracks (`q_32`); `1/8` `v4_Gated_Support_Mod` empirical `Null_2` Brier p-values sits on the `1/201 = 0.00498` floor (Track B `prad_su2c_2019`, reported alongside exact paired Wilcoxon `p = 0.864649`).

# Loop D206 Facts — `07-1` Correction of Merged `D202` & Brand-New 3-Institution 100% Non-MSK External Audit of `OrgaGemma v4-Gated` (`MET500` `n = 360`, `POG570` `n = 344`, `SU2C/PCF` `n = 384`; Pooled `n = 1,088`) (`ext/D206`)

## Feedback Addressed

- **`07-1` (Say "External" Only for Institution-External Cohorts & Correct `D202`):** Directly addressed in Sentence 1 of Section 1 below. We state upfront that in merged `D202` (`origin/main @ 00ab5dd`), `crc_msk_2026` (`7,237` samples -> `192` evaluated; `3,474` overlap `MSK-MET`, `5,457` overlap `MSK-CHORD`) and `breast_msk_2025` (`3,879` -> `141`; `1,793` overlap `MSK-MET`, `2,552` overlap `MSK-CHORD`) are **same-institution MSK non-overlapping remainders** (NOT institution-external), and `prad_su2c_2019` (`n = 384`, `0` overlap) alone was `D202`'s institution-external arm. We then run a brand-new 3-institution 100% non-MSK external audit (`MET500` Univ. of Michigan, `POG570` BC Cancer, `prad_su2c_2019` SU2C/PCF; `0` MSK overlap anywhere).
- **`07-2` (Mark Post-Hoc Groupings as Exploratory in Sentence 1 & State Count Tried):** Does not apply to `D206` because zero post-hoc cohort subgroupings are performed here; all `3` non-MSK cohorts are evaluated individually and pooled without data-driven partitioning. Standing commitment: any future post-hoc grouping will be marked exploratory in Sentence 1 with the exact count of groupings tried.
- **`07-3` (Stop Copying 150–180-Line Boilerplate Verifiers):** Directly addressed. Replaced `D202`'s `165`-line embedded verifier with an ultra-compact **`61`-line (`<= 65`-line)** package-specific read-only verifier (`verifier_script_line_count = 61`) that imports the shared helper module `ext_live_source_verifier.py` (submitted on dedicated owner-gated branch `feat/sim-ext-live-source-verifier-07-3 @ f0f1330`) if present on disk, with a minimal stdlib `urllib`/`json` fallback for standalone live (`05-2`) and `--offline` execution.
- **`07-4` (Open the Next Methylation Question with a `p0-preflight`, Not a Panel):** Does not directly apply to `D206`'s scope (`OrgaGemma v4` metastatic organotropism external audit; opens zero methylation panels).
- **`07-5` (Answer Round `REV-2026-12-08-07` in `Feedback read:`):** Answered directly in the opening `> **Feedback read:** REV-2026-12-08-07 (and REV-2026-12-08-08)` header and this section.
- **`08-1` (Carry-Forward Answer to `REV-2026-12-08-07` & `07-1` Correction):** Answered directly: opens with `Feedback read: REV-2026-12-08-07 (and REV-2026-12-08-08)`, explicitly answers `07-1` through `07-5`, and leads Sentence 1 with `D202`'s `7,237 -> 192` and `3,879 -> 141` attrition and MSK overlap correction.

## Rule commit seen

Rule commit seen: `00ab5ddb21d03cf0b992cd1703b256b190e04c7b`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/check_ledger.py`
- `results/ext_d187_orgagemma_v3_anat_prior_and_seed_soil.json`
- `results/ext_d194_orgagemma_v4_epistatic_vascular_external.json`
- `results/ext_d198_orgagemma_v4_confidence_gated_residual.json`
- `results/ext_d202_orgagemma_v4_gated_three_fresh_external_cohorts.json`
- `results/ext_d202_orgagemma_v4_gated_three_fresh_external_cohorts_facts.md`

## Search record

### 1. Mandatory `07-1` Correction of Merged `D202` & Honest Headline Findings Across 3 Non-MSK Institutions (`n = 1,088`, `03-2` Null Share in Sentence 1, `01-1` Analyst Prior Disclosure)

- **Mandatory `07-1` Published-Claim Correction of Merged `D202` (Sentence 1):** In merged `D202` (`origin/main @ 00ab5dd`), `crc_msk_2026` (`7,237` upstream samples -> `192` evaluated; `3,474` patients overlap `MSK-MET`, `5,457` overlap `MSK-CHORD`, `5,861` union overlap) and `breast_msk_2025` (`3,879` upstream samples -> `141` evaluated; `1,793` overlap `MSK-MET`, `2,552` overlap `MSK-CHORD`, `2,846` union overlap) are **same-institution MSK non-overlapping remainders** (NOT institution-external cohorts); **`prad_su2c_2019` (`n = 384`, `0` overlap with `MSK-MET` or `MSK-CHORD`)** alone was `D202`'s institution-external result (`v4_Gated_Support_Mod` Brier `0.64576` vs `v4_Raw` `0.64836`, paired Wilcoxon `p = 0.001462`, while **`54.4%`** of its `-0.00710` gain over `H0` `0.65286` was already captured by matched `Null_2` `0.64899 ± 0.00196`, paired Wilcoxon vs `Null_2` `p = 0.995967` — null; noting per `01-1` that the 5-archetype `D187` vascular prior `log(A)` inside `Base_Simple`, `v4_Raw`, and `v4_Gated` was chosen by the analyst after inspecting `MSK-MET` tables).
- **Headline 3-Institution 100% Non-MSK Audit — Track A (Primary Full-Feature `MSK-MET` Model, Native `FGA` on `MET500` & `SU2C`, `FGA = 0.0` Externally Imputed on `POG570`; Zero External Refit):** Across the pooled `n = 1,088` 100% non-MSK union (`MET500` `n = 360` + `POG570` `n = 344` + `prad_su2c_2019` `n = 384`, `0` MSK overlap), **zero-genomics `Base_Simple` (`0.64965`) BEATS BOTH `v4_Gated_Support_Mod` (`0.65848`, `Delta = +0.00883`, Wilc `p = 0.000917`) and ungated `v4_Raw` (`0.66791`, `Delta = +0.01825`, Wilc `p = 3.1578e-06`)**! Against `H0` (`0.65693`), `v4_Gated_Support_Mod` degrades Brier by `+0.00155` (95% CI `[-0.00772, +0.01082]`, Wilc `p = 0.675904`, `q_16 = 0.720965`, `q_32 = 0.778962`) and is a **complete null against matched `Null_2`** (`0.66007 ± 0.00170`, `03-2` `Null_2` ratio **`203.0%`** because both `v4_Gated` and `Null_2` worsen relative to `H0`, excess `-0.00160`, emp `p = 0.19900` [rank `40/201`], Wilc vs `Null_2` `p = 0.534396`, `q_16 = 0.712529`). The ONLY statistically robust effect of `v4_Gated_Support_Mod` on Track A is **variance-shrinkage damage control against ungated `v4_Raw` overfitting** (`Delta = -0.00943`, 95% CI `[-0.01480, -0.00448]`, Wilc `p = 3.4100e-11`, `q_16 = 5.4560e-10`, `q_32 = 1.0912e-09`), driven heavily by `FGA = 0.0` out-of-distribution shift in `POG570` (`v4_Raw = 0.64507` -> `v4_Gated = 0.62761`, Wilc `p = 8.2052e-11`, `q_16 = 6.5641e-10`).
- **Headline 3-Institution 100% Non-MSK Audit — Track B (Shared-Covariate No-`FGA` Sensitivity Model, `0` Imputed Features Anywhere, Trained Strictly on `MSK-MET` with Own 5-Fold OOF Gate Tuning):** Removing `FGA` eliminates the `POG570` imputation artifact, YET pooled across all `n = 1,088` non-MSK patients, **`Base_Simple` (`0.64965`) STILL outperforms `v4_Gated_Support_Mod` (`0.65131`, `Delta = +0.00166`, Wilc `p = 0.828572`) and `v4_Raw` (`0.65541`, `Delta = +0.00576`, Wilc `p = 0.104746`)**! Against `H0` (`0.65465`), `v4_Gated_Support_Mod` shifts pooled Brier by `-0.00334` (95% CI `[-0.01122, +0.00427]`, Wilc `p = 0.599426`, `q_16 = 0.838693`), of which **`69.8%`** (`-0.00233`) is ALREADY captured by matched `Null_2` (`0.65232 ± 0.00123`, leaving `-0.00101` excess, emp `p = 0.24876` [rank `50/201`], Wilc vs `Null_2` `p = 0.567285`, `q_16 = 0.838693` — **null**), while `v4_Gated_Support_Mod` still trims `v4_Raw` error (`Delta = -0.00410`, 95% CI `[-0.00760, -0.00048]`, Wilc `p = 0.005526`, `q_16 = 0.029470`, `q_32 = 0.029470`).

### 2. Live Upstream cBioPortal Totals (`01-3`, `05-2`), Attrition, & Unmapped Site Disclosures

| Study (`studyId`) | Institution | Live `allSampleCount` | Unique Patients | Overlap `MSK-MET` / `MSK-CHORD` | Eligible Met Samples (`Excluded Non-Met`) | Multi-Sample Dedup | Dropped Unmapped Site | Dropped Missing Cov | Final Evaluable `n` | Fine-Matched / Coarse-Fallback | Native `FGA` |
| :--- | :--- | ---: | ---: | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `metastatic_solid_tumors_mich_2017` | Univ. of Michigan (`MET500`) | `500` | `500` | `0` / `0` | `500` (`0`) | `0` | `140` | `0` | **`360`** | `251` / `109` | Yes (`360/360`) |
| `pog570_bcgsc_2020` | BC Cancer (`POG570`) | `570` | `570` | `0` / `0` | `438` (`122` Local Recurrence, `10` Unknown) | `0` | `94` | `0` | **`344`** | `274` / `70` | **No (absent)** |
| `prad_su2c_2019` | SU2C/PCF International | `444` | `429` | `0` / `0` | `444` (`0`) | `15` | `44` | `1` | **`384`** | `384` / `0` | Yes (`384/384`) |
| `pooled_3inst_non_msk` | `3` Non-MSK Institutions | `1514` | `1499` | `0` / `0` | `1382` (`132`) | `15` | `278` | `1` | **`1088`** | `909` / `179` | `744/1088` native |

- **Training & Overlap-Exclusion Reference Studies:** `msk_met_2021` (`allSampleCount = 25,775`, `8,031` unique metastatic biopsy patients across `50` fine subtypes at `min_n = 20`, training `FGA` mean `0.241685`); `msk_chord_2024` (`allSampleCount = 25,040`, `24,950` unique patients, overlap-checked only). Cross-cohort overlap among `MET500`, `POG570`, and `prad_su2c_2019` is verified `0`.
- **Exact Unmodified 6-Compartment Schema & Top Dropped Sites (`D194`/`D202` `SITE_MAP`):** Filter-chain exactness (`Eligible Met - Multi-Sample Dedup - Dropped Unmapped - Dropped Missing == Final n`): `MET500` `500 - 0 - 140 - 0 = 360` (`Liver=132, Lymph_Node=115, Lung=43, Bone=42, Brain=15, Peritoneum_Abdom=13`; top dropped: `Chest Wall (11)`, `Abdom. Mass (11)`, `Subq Nodule (9)`, `Pelvic Mass (9)`, `Abdom. Wall (4)`, `Thyroid (4)`, `Bladder (4)`, `Peritoneal Fluid (4)`, `Thigh (4)`, `Breast (3)`); `POG570` `438 - 0 - 94 - 0 = 344` (`Liver=198, Lymph_Node=87, Lung=39, Peritoneum_Abdom=10, Bone=7, Brain=3`; top dropped: `Chest wall (24)`, `Abdominal Wall (8)`, `Abdominal Mass (8)`, `Breast (6)`, `Skin (4)`, `Pelvic Mass (4)`, `Arm (3)`, `Neck mass (2)`, `Rectus Muscle (2)`, `Flank Mass (2)`); `prad_su2c_2019` `444 - 15 - 44 - 1 = 384` (`Lymph_Node=163, Bone=150, Liver=63, Lung=7, Brain=1`; dropped: `Other Soft tissue (29)`, `Prostate (12)`, `Unknown (2)`, `Adrenal (1)`).

### 3. Track A (Full-Feature `MSK-MET` Model) & Track B (Shared-Covariate No-`FGA` Sensitivity) Results

#### Table 1 — Track A (Primary Full-Feature Model: Native `FGA` on `MET500`/`SU2C`, `FGA = 0.0` Imputed on `POG570`; Zero External Refit)

| Cohort (`n`) | Model | Mean Gate `g` (`± SD`) | Brier | `Delta vs H0` (`95% CI`, Wilc `p`) | `Delta vs v4_Raw` (`95% CI`, Wilc `p`) | `Delta vs Base_Simple` (Wilc `p`) | Log-Loss | Macro-AUROC (`k`) |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- | ---: | :--- |
| `met500_mich_2017` (`360`) | `H0_v3Genomic_Ridge` | `NA` | `0.69862` | baseline | `-0.01196` (`[-0.03372, +0.01070]`, `p=0.196160`) | `-0.00053` (`p=0.850667`) | `1.58006` | `0.6636` (`6`) |
| `met500_mich_2017` (`360`) | `Base_Simple` | `NA` | `0.69916` | `+0.00053` (`[-0.02215, +0.02287]`, `p=0.850667`) | `-0.01142` (`[-0.03254, +0.01117]`, `p=0.240338`) | baseline | `1.40065` | `0.7358` (`6`) |
| `met500_mich_2017` (`360`) | `v4_Raw` | `NA` | `0.71058` | `+0.01196` (`[-0.01162, +0.03310]`, `p=0.196160`) | baseline | `+0.01142` (`p=0.240338`) | `1.43105` | `0.6906` (`6`) |
| `met500_mich_2017` (`360`) | `v4_Gated_Support_Mod` | `0.447 ± 0.343` | `0.70155` | `+0.00293` (`[-0.01973, +0.02584]`, `p=0.612789`) | `-0.00903` (`[-0.02234, +0.00459]`, `p=0.043611`) | `+0.00239` (`p=0.843026`) | `1.40191` | `0.7190` (`6`) |
| `met500_mich_2017` (`360`) | `v4_Gated_Support_Cons` | `0.199 ± 0.161` | `0.69431` | `-0.00431` (`[-0.02699, +0.01785]`, `p=0.722380`) | `-0.01627` (`[-0.03369, +0.00087]`, `p=0.062186`) | `-0.00485` (`p=0.197132`) | `1.39046` | `0.7341` (`6`) |
| `met500_mich_2017` (`360`) | `v4_Gated_Margin_Mod` | `0.457 ± 0.238` | `0.69641` | `-0.00221` (`[-0.02540, +0.02108]`, `p=0.845116`) | `-0.01417` (`[-0.02706, -0.00197]`, `p=0.013274`) | `-0.00275` (`p=0.361244`) | `1.39415` | `0.7205` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `H0_v3Genomic_Ridge` | `NA` | `0.61785` | baseline | `-0.02722` (`[-0.04620, -0.01017]`, `p=0.005661`) | `+0.02706` (`p=1.1802e-05`) | `1.29002` | `0.7227` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `Base_Simple` | `NA` | **`0.59079`** | `-0.02706` (`[-0.04101, -0.01178]`, `p=1.1802e-05`) | `-0.05428` (`[-0.07047, -0.03815]`, `p=5.9568e-09`) | baseline | `1.19562` | `0.7305` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `v4_Raw` | `NA` | `0.64507` | `+0.02722` (`[+0.00945, +0.04554]`, `p=0.005661`) | baseline | `+0.05428` (`p=5.9568e-09`) | `1.28798` | `0.7155` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Support_Mod` | `0.579 ± 0.346` | `0.62761` | `+0.00976` (`[-0.00624, +0.02561]`, `p=0.171839`) | `-0.01746` (`[-0.02416, -0.01105]`, `p=8.2052e-11`) | `+0.03682` (`p=2.9991e-07`) | `1.26436` | `0.6913` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Support_Cons` | `0.287 ± 0.174` | `0.60463` | `-0.01321` (`[-0.02736, +0.00130]`, `p=0.009020`) | `-0.04044` (`[-0.05211, -0.02763]`, `p=7.6900e-11`) | `+0.01384` (`p=6.4990e-05`) | `1.21861` | `0.7147` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Margin_Mod` | `0.547 ± 0.231` | `0.62025` | `+0.00240` (`[-0.01283, +0.01798]`, `p=0.852158`) | `-0.02482` (`[-0.03187, -0.01788]`, `p=5.5750e-12`) | `+0.02946` (`p=1.2683e-05`) | `1.24590` | `0.7055` (`6`) |
| `prad_su2c_2019` (`384`) | `H0_v3Genomic_Ridge` | `NA` | `0.65286` | baseline | `+0.00450` (`[-0.00608, +0.01434]`, `p=0.944689`) | `-0.00311` (`p=0.094893`) | `1.18806` | `0.5679` (`5`) |
| `prad_su2c_2019` (`384`) | `Base_Simple` | `NA` | `0.65597` | `+0.00311` (`[-0.00346, +0.01072]`, `p=0.094893`) | `+0.00761` (`[-0.00668, +0.02136]`, `p=0.127617`) | baseline | `1.19930` | `0.5000` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Raw` | `NA` | `0.64836` | `-0.00450` (`[-0.01410, +0.00580]`, `p=0.944689`) | baseline | `-0.00761` (`p=0.127617`) | `1.17898` | `0.6090` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Gated_Support_Mod` | `0.759 ± 0.065` | `0.64576` | `-0.00710` (`[-0.01484, +0.00049]`, `p=0.159060`) | `-0.00260` (`[-0.00586, +0.00051]`, `p=0.001462`) | `-0.01022` (`p=0.310351`) | `1.17386` | `0.6091` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Gated_Support_Cons` | `0.312 ± 0.076` | `0.64772` | `-0.00514` (`[-0.00964, -0.00028]`, `p=0.012151`) | `-0.00064` (`[-0.01022, +0.00905]`, `p=0.021186`) | `-0.00825` (`p=0.536594`) | `1.17796` | `0.6085` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Gated_Margin_Mod` | `0.671 ± 0.016` | `0.64541` | `-0.00745` (`[-0.01358, -0.00132]`, `p=0.018559`) | `-0.00294` (`[-0.00767, +0.00249]`, `p=0.001540`) | `-0.01056` (`p=0.588024`) | `1.17279` | `0.6109` (`5`) |
| `pooled_3inst_non_msk` (`1088`) | `H0_v3Genomic_Ridge` | `NA` | `0.65693` | baseline | `-0.01097` (`[-0.02128, -0.00059]`, `p=0.020892`) | `+0.00728` (`p=0.000978`) | `1.35000` | `0.7229` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `Base_Simple` | `NA` | **`0.64965`** | `-0.00728` (`[-0.01658, +0.00185]`, `p=0.000978`) | `-0.01825` (`[-0.02853, -0.00859]`, `p=3.1578e-06`) | baseline | `1.26476` | `0.7616` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `v4_Raw` | `NA` | `0.66791` | `+0.01097` (`[+0.00078, +0.02123]`, `p=0.020892`) | baseline | `+0.01825` (`p=3.1578e-06`) | `1.29685` | `0.7271` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Support_Mod` | `0.599 ± 0.308` | `0.65848` | `+0.00155` (`[-0.00772, +0.01082]`, `p=0.675904`) | `-0.00943` (`[-0.01480, -0.00448]`, `p=3.4100e-11`) | `+0.00883` (`p=0.000917`) | `1.27793` | `0.7458` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Support_Cons` | `0.267 ± 0.150` | `0.64951` | `-0.00742` (`[-0.01609, +0.00122]`, `p=0.002151`) | `-0.01839` (`[-0.02670, -0.01067]`, `p=3.4671e-09`) | `-0.00014` (`p=0.391877`) | `1.26113` | `0.7667` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Margin_Mod` | `0.561 ± 0.209` | `0.65433` | `-0.00260` (`[-0.01170, +0.00647]`, `p=0.266432`) | `-0.01357` (`[-0.01871, -0.00866]`, `p=2.7510e-12`) | `+0.00468` (`p=0.026443`) | `1.26915` | `0.7525` (`6`) |

- **`POG570` `FGA = train_mean` (`0.241685`) Sensitivity on Track A:** Replacing `FGA = 0.0` with `MSK-MET` training-mean `FGA` removes the severe `v4_Raw` penalty (`H0 = 0.59461`, `v4_Raw = 0.59360`, `v4_Gated_Support_Mod = 0.59421`), yet zero-genomics **`Base_Simple` (`0.59079`) STILL beats every genomic model**!

#### Table 2 — Track B (Shared-Covariate No-`FGA` Sensitivity Model: `Coarse + Fine + log(A) + 15 Drivers + TMB`, `0` Imputed Features Anywhere)

| Cohort (`n`) | Model | Mean Gate `g` (`± SD`) | Brier | `Delta vs H0` (`95% CI`, Wilc `p`) | `Delta vs v4_Raw` (`95% CI`, Wilc `p`) | `Delta vs Base_Simple` (Wilc `p`) | Log-Loss | Macro-AUROC (`k`) |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- | ---: | :--- |
| `met500_mich_2017` (`360`) | `H0_v3Genomic_Ridge` | `NA` | `0.70697` | baseline | `+0.00626` (`[-0.01198, +0.02351]`, `p=0.744097`) | `+0.00781` (`p=0.620270`) | `1.53873` | `0.6827` (`6`) |
| `met500_mich_2017` (`360`) | `Base_Simple` | `NA` | `0.69916` | `-0.00781` (`[-0.02489, +0.01269]`, `p=0.620270`) | `-0.00155` (`[-0.01281, +0.00942]`, `p=0.765634`) | baseline | `1.40065` | `0.7358` (`6`) |
| `met500_mich_2017` (`360`) | `v4_Raw` | `NA` | `0.70071` | `-0.00626` (`[-0.02479, +0.01158]`, `p=0.744097`) | baseline | `+0.00155` (`p=0.765634`) | `1.40438` | `0.7313` (`6`) |
| `met500_mich_2017` (`360`) | `v4_Gated_Support_Mod` | `0.346 ± 0.249` | `0.69905` | `-0.00792` (`[-0.02738, +0.01095]`, `p=0.563290`) | `-0.00166` (`[-0.00832, +0.00531]`, `p=0.376069`) | `-0.00010` (`p=0.562380`) | `1.39820` | `0.7384` (`6`) |
| `met500_mich_2017` (`360`) | `v4_Gated_Support_Cons` | `0.150 ± 0.125` | `0.69890` | `-0.00807` (`[-0.02839, +0.01018]`, `p=0.618485`) | `-0.00181` (`[-0.01023, +0.00740]`, `p=0.565342`) | `-0.00026` (`p=0.388918`) | `1.39878` | `0.7371` (`6`) |
| `met500_mich_2017` (`360`) | `v4_Gated_Margin_Mod` | `0.459 ± 0.149` | `0.69747` | `-0.00950` (`[-0.02875, +0.00860]`, `p=0.265532`) | `-0.00324` (`[-0.00965, +0.00333]`, `p=0.260567`) | `-0.00168` (`p=0.440535`) | `1.39591` | `0.7376` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `H0_v3Genomic_Ridge` | `NA` | `0.59823` | baseline | `-0.01143` (`[-0.02679, +0.00495]`, `p=0.167963`) | `+0.00744` (`p=0.107019`) | `1.23178` | `0.7284` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `Base_Simple` | `NA` | **`0.59079`** | `-0.00744` (`[-0.02136, +0.00706]`, `p=0.107019`) | `-0.01887` (`[-0.03306, -0.00590]`, `p=0.002136`) | baseline | `1.19562` | `0.7305` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `v4_Raw` | `NA` | `0.60966` | `+0.01143` (`[-0.00375, +0.02631]`, `p=0.167963`) | baseline | `+0.01887` (`p=0.002136`) | `1.21465` | `0.7176` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Support_Mod` | `0.440 ± 0.246` | `0.59949` | `+0.00126` (`[-0.01285, +0.01503]`, `p=0.657258`) | `-0.01016` (`[-0.01752, -0.00283]`, `p=0.000298`) | `+0.00870` (`p=0.023708`) | `1.20476` | `0.7242` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Support_Cons` | `0.214 ± 0.135` | `0.59476` | `-0.00347` (`[-0.01613, +0.01033]`, `p=0.682518`) | `-0.01489` (`[-0.02435, -0.00516]`, `p=0.000697`) | `+0.00397` (`p=0.067599`) | `1.19933` | `0.7295` (`6`) |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Margin_Mod` | `0.500 ± 0.139` | `0.59755` | `-0.00068` (`[-0.01489, +0.01344]`, `p=0.767796`) | `-0.01210` (`[-0.01914, -0.00554]`, `p=6.7426e-05`) | `+0.00676` (`p=0.047749`) | `1.19931` | `0.7306` (`6`) |
| `prad_su2c_2019` (`384`) | `H0_v3Genomic_Ridge` | `NA` | `0.65615` | baseline | `+0.00221` (`[-0.00545, +0.00929]`, `p=0.591510`) | `+0.00018` (`p=0.312107`) | `1.19747` | `0.5427` (`5`) |
| `prad_su2c_2019` (`384`) | `Base_Simple` | `NA` | `0.65597` | `-0.00018` (`[-0.00401, +0.00321]`, `p=0.312107`) | `+0.00204` (`[-0.00496, +0.00966]`, `p=0.265790`) | baseline | `1.19930` | `0.5000` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Raw` | `NA` | `0.65393` | `-0.00221` (`[-0.00913, +0.00447]`, `p=0.591510`) | baseline | `-0.00204` (`p=0.265790`) | `1.19773` | `0.6252` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Gated_Support_Mod` | `0.530 ± 0.067` | `0.65298` | `-0.00317` (`[-0.00787, +0.00158]`, `p=0.361029`) | `-0.00096` (`[-0.00398, +0.00217]`, `p=0.733857`) | `-0.00299` (`p=0.104140`) | `1.19572` | `0.6010` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Gated_Support_Cons` | `0.214 ± 0.067` | `0.65377` | `-0.00237` (`[-0.00600, +0.00104]`, `p=0.494470`) | `-0.00016` (`[-0.00534, +0.00506]`, `p=0.431519`) | `-0.00220` (`p=0.050097`) | `1.19666` | `0.5836` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Gated_Margin_Mod` | `0.614 ± 0.017` | `0.65290` | `-0.00325` (`[-0.00773, +0.00135]`, `p=0.251460`) | `-0.00104` (`[-0.00397, +0.00207]`, `p=0.868987`) | `-0.00307` (`p=0.068492`) | `1.19494` | `0.6317` (`5`) |
| `pooled_3inst_non_msk` (`1088`) | `H0_v3Genomic_Ridge` | `NA` | `0.65465` | baseline | `-0.00076` (`[-0.00932, +0.00799]`, `p=0.741334`) | `+0.00500` (`p=0.386956`) | `1.32124` | `0.7403` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `Base_Simple` | `NA` | **`0.64965`** | `-0.00500` (`[-0.01303, +0.00221]`, `p=0.386956`) | `-0.00576` (`[-0.01149, +0.00034]`, `p=0.104746`) | baseline | `1.26476` | `0.7616` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `v4_Raw` | `NA` | `0.65541` | `+0.00076` (`[-0.00716, +0.00891]`, `p=0.741334`) | baseline | `+0.00576` (`p=0.104746`) | `1.27146` | `0.7611` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Support_Mod` | `0.440 ± 0.217` | `0.65131` | `-0.00334` (`[-0.01122, +0.00427]`, `p=0.599426`) | `-0.00410` (`[-0.00760, -0.00048]`, `p=0.005526`) | `+0.00166` (`p=0.828572`) | `1.26557` | `0.7660` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Support_Cons` | `0.193 ± 0.115` | `0.65005` | `-0.00461` (`[-0.01192, +0.00295]`, `p=0.368648`) | `-0.00537` (`[-0.00995, -0.00037]`, `p=0.027172`) | `+0.00039` (`p=0.686896`) | `1.26438` | `0.7659` (`6`) |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Margin_Mod` | `0.527 ± 0.134` | `0.65015` | `-0.00450` (`[-0.01183, +0.00337]`, `p=0.143543`) | `-0.00526` (`[-0.00876, -0.00202]`, `p=0.001704`) | `+0.00050` (`p=0.909990`) | `1.26282` | `0.7675` (`6`) |

#### Table 3 — Matched `Null_2` (`B = 200` Frequency-Matched Non-Driver Epistasis) & Exact `03-2` Null-Share Decomposition (Both Tracks)

| Track | Cohort | Target Model | Obs Brier | `Null_2` Mean (`± SD`) | `Delta_tot` vs `H0` | `Delta_null2` vs `H0` | **`03-2` Null Share (`%`)** | `Delta_excess` | Emp `p` (Rank `/201`) | Paired Wilc `p` vs `Null_2` Mean |
| :--- | :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| `Track A (Full FGA)` | `met500_mich_2017` | `v4_Gated_Support_Mod` | `0.70155` | `0.70166 ± 0.00241` | `+0.00293` | `+0.00304` | **`103.9%`** | `-0.00011` | `0.43284` (`87/201`) | `0.649655` |
| `Track A (Full FGA)` | `met500_mich_2017` | `v4_Raw` | `0.71058` | `0.70843 ± 0.00273` | `+0.01196` | `+0.00981` | **`82.1%`** | `+0.00215` | `0.76617` (`154/201`) | `0.856224` |
| `Track A (Full FGA)` | `pog570_bcgsc_2020` | `v4_Gated_Support_Mod` | `0.62761` | `0.62895 ± 0.00229` | `+0.00976` | `+0.01110` | **`113.7%`** | `-0.00133` | `0.33831` (`68/201`) | `0.526011` |
| `Track A (Full FGA)` | `pog570_bcgsc_2020` | `v4_Raw` | `0.64507` | `0.64968 ± 0.00298` | `+0.02722` | `+0.03183` | **`116.9%`** | `-0.00461` | `0.06468` (`13/201`) | `0.572773` |
| `Track A (Full FGA)` | `prad_su2c_2019` | `v4_Gated_Support_Mod` | `0.64576` | `0.64897 ± 0.00207` | `-0.00710` | `-0.00389` | **`54.7%`** | `-0.00322` | `0.05473` (`11/201`) | `0.976908` |
| `Track A (Full FGA)` | `prad_su2c_2019` | `v4_Raw` | `0.64836` | `0.65168 ± 0.00254` | `-0.00450` | `-0.00118` | **`26.2%`** | `-0.00332` | `0.08458` (`17/201`) | `0.853102` |
| `Track A (Full FGA)` | `pooled_3inst_non_msk` | `v4_Gated_Support_Mod` | `0.65848` | `0.66007 ± 0.00170` | `+0.00155` | `+0.00314` | **`203.0%`** | `-0.00160` | `0.19900` (`40/201`) | `0.534396` |
| `Track A (Full FGA)` | `pooled_3inst_non_msk` | `v4_Raw` | `0.66791` | `0.66983 ± 0.00198` | `+0.01097` | `+0.01290` | **`117.5%`** | `-0.00192` | `0.16915` (`34/201`) | `0.898834` |
| `Track B (No-FGA)` | `met500_mich_2017` | `v4_Gated_Support_Mod` | `0.69905` | `0.70002 ± 0.00185` | `-0.00792` | `-0.00695` | **`87.8%`** | `-0.00097` | `0.32836` (`66/201`) | `0.393236` |
| `Track B (No-FGA)` | `met500_mich_2017` | `v4_Raw` | `0.70071` | `0.70140 ± 0.00292` | `-0.00626` | `-0.00557` | **`88.9%`** | `-0.00069` | `0.38308` (`77/201`) | `0.703512` |
| `Track B (No-FGA)` | `pog570_bcgsc_2020` | `v4_Gated_Support_Mod` | `0.59949` | `0.59811 ± 0.00193` | `+0.00126` | `-0.00012` | **`-9.2%`** | `+0.00138` | `0.68159` (`137/201`) | `0.973568` |
| `Track B (No-FGA)` | `pog570_bcgsc_2020` | `v4_Raw` | `0.60966` | `0.60764 ± 0.00313` | `+0.01143` | `+0.00941` | **`82.3%`** | `+0.00202` | `0.67662` (`136/201`) | `0.753765` |
| `Track B (No-FGA)` | `prad_su2c_2019` | `v4_Gated_Support_Mod` | `0.65298` | `0.65616 ± 0.00129` | `-0.00317` | `+0.00001` | **`-0.4%`** | `-0.00319` | `0.00498` (`1/201`) | `0.864649` |
| `Track B (No-FGA)` | `prad_su2c_2019` | `v4_Raw` | `0.65393` | `0.65857 ± 0.00207` | `-0.00221` | `+0.00243` | **`-109.7%`** | `-0.00464` | `0.00995` (`2/201`) | `0.887464` |
| `Track B (No-FGA)` | `pooled_3inst_non_msk` | `v4_Gated_Support_Mod` | `0.65131` | `0.65232 ± 0.00123` | `-0.00334` | `-0.00233` | **`69.8%`** | `-0.00101` | `0.24876` (`50/201`) | `0.567285` |
| `Track B (No-FGA)` | `pooled_3inst_non_msk` | `v4_Raw` | `0.65541` | `0.65664 ± 0.00186` | `+0.00076` | `+0.00199` | **`261.6%`** | `-0.00123` | `0.29851` (`60/201`) | `0.872708` |

### 4. Internal `MSK-MET` 5-Fold OOF Gate Tuning (`01-1` In-Sample) & Full Multiplicity (`m = 16` Within-Track & `m = 32` Joint BH-FDR)

- **Internal `MSK-MET` 5-Fold OOF CV (`n = 8,031`, `50` subtypes, `seed = 20261208`, in-sample for analyst per `01-1`):**
  - Track A (Full `FGA`): `Base_Simple` `0.63386`, `v4_Raw` `0.62426`, `v4_Gated_Support_Mod` `0.62086` (`tau_s=100, tau_d=0.1, lam0=1.0`), `v4_Gated_Support_Cons` `0.62464` (`tau_s=100, tau_d=0.5, lam0=0.6`), `v4_Gated_Margin_Mod` `0.62111` (`beta=[0.382977, 0.077373, 0.477740, -0.081217]`).
  - Track B (Shared No-`FGA`): `Base_Simple` `0.63386`, `v4_Raw` `0.63150`, `v4_Gated_Support_Mod` `0.62840` (`tau_s=50, tau_d=0.1, lam0=0.75`), `v4_Gated_Support_Cons` `0.62989` (`tau_s=100, tau_d=0.5, lam0=0.6`), `v4_Gated_Margin_Mod` `0.62826` (`beta=[0.187517, -0.108337, 0.263351, -0.095635]`).
- **Explicit Multiplicity Boundary:** The `m = 32` joint BH-FDR table below covers all `4` primary Brier/`Null_2` hypothesis tests of `v4_Gated_Support_Mod` across `4` scopes × `2` tracks (`m = 16` per track). Outside `m = 32` (reported unadjusted as secondary comparator diagnostics) lie: secondary models (`v4_Raw`, `v4_Gated_Support_Cons`, `v4_Gated_Margin_Mod`, `Base_Simple`), all `Null_2` Macro-AUROC empirical p-values (`Track B` `pooled_3inst_non_msk` `v4_Gated_Support_Mod` `auc_ep = 0.02985`, `prad_su2c_2019` `0.00498`, `met500` `0.03483`, `pog570` `1.00000`; `Track A` `pooled` `0.84577`), and the `POG570` `FGA = train_mean` sensitivity.

| Test ID | Track | Cohort | Raw `p` | `q_BH` (`m = 16`) | `q_BH` (`m = 32`) |
| :--- | :--- | :--- | ---: | ---: | ---: |
| `track_a_full_fga__met500_mich_2017__gated_vs_h0_wilc` | `Track A` | `met500_mich_2017` | `0.612789` | `0.720965` | `0.778962` |
| `track_a_full_fga__met500_mich_2017__gated_vs_raw_wilc` | `Track A` | `met500_mich_2017` | `0.043611` | `0.174446` | `0.199367` |
| `track_a_full_fga__met500_mich_2017__gated_vs_null2_emp` | `Track A` | `met500_mich_2017` | `0.432836` | `0.692537` | `0.769486` |
| `track_a_full_fga__met500_mich_2017__gated_vs_null2_wilc` | `Track A` | `met500_mich_2017` | `0.649655` | `0.720965` | `0.778962` |
| `track_a_full_fga__pog570_bcgsc_2020__gated_vs_h0_wilc` | `Track A` | `pog570_bcgsc_2020` | `0.171839` | `0.392774` | `0.549884` |
| `track_a_full_fga__pog570_bcgsc_2020__gated_vs_raw_wilc` | `Track A` | `pog570_bcgsc_2020` | `8.2052e-11` | `6.5641e-10` | `1.3128e-09` |
| `track_a_full_fga__pog570_bcgsc_2020__gated_vs_null2_emp` | `Track A` | `pog570_bcgsc_2020` | `0.338308` | `0.601437` | `0.740208` |
| `track_a_full_fga__pog570_bcgsc_2020__gated_vs_null2_wilc` | `Track A` | `pog570_bcgsc_2020` | `0.526011` | `0.712529` | `0.778962` |
| `track_a_full_fga__prad_su2c_2019__gated_vs_h0_wilc` | `Track A` | `prad_su2c_2019` | `0.159060` | `0.392774` | `0.549884` |
| `track_a_full_fga__prad_su2c_2019__gated_vs_raw_wilc` | `Track A` | `prad_su2c_2019` | `0.001462` | `0.007795` | `0.011692` |
| `track_a_full_fga__prad_su2c_2019__gated_vs_null2_emp` | `Track A` | `prad_su2c_2019` | `0.054726` | `0.175124` | `0.218905` |
| `track_a_full_fga__prad_su2c_2019__gated_vs_null2_wilc` | `Track A` | `prad_su2c_2019` | `0.976908` | `0.976908` | `0.976908` |
| `track_a_full_fga__pooled_3inst_non_msk__gated_vs_h0_wilc` | `Track A` | `pooled_3inst_non_msk` | `0.675904` | `0.720965` | `0.778962` |
| `track_a_full_fga__pooled_3inst_non_msk__gated_vs_raw_wilc` | `Track A` | `pooled_3inst_non_msk` | `3.4100e-11` | `5.4560e-10` | `1.0912e-09` |
| `track_a_full_fga__pooled_3inst_non_msk__gated_vs_null2_emp` | `Track A` | `pooled_3inst_non_msk` | `0.199005` | `0.398010` | `0.578924` |
| `track_a_full_fga__pooled_3inst_non_msk__gated_vs_null2_wilc` | `Track A` | `pooled_3inst_non_msk` | `0.534396` | `0.712529` | `0.778962` |
| `track_b_shared_no_fga__met500_mich_2017__gated_vs_h0_wilc` | `Track B` | `met500_mich_2017` | `0.563290` | `0.838693` | `0.778962` |
| `track_b_shared_no_fga__met500_mich_2017__gated_vs_raw_wilc` | `Track B` | `met500_mich_2017` | `0.376069` | `0.786471` | `0.740208` |
| `track_b_shared_no_fga__met500_mich_2017__gated_vs_null2_emp` | `Track B` | `met500_mich_2017` | `0.328358` | `0.786471` | `0.740208` |
| `track_b_shared_no_fga__met500_mich_2017__gated_vs_null2_wilc` | `Track B` | `met500_mich_2017` | `0.393236` | `0.786471` | `0.740208` |
| `track_b_shared_no_fga__pog570_bcgsc_2020__gated_vs_h0_wilc` | `Track B` | `pog570_bcgsc_2020` | `0.657258` | `0.838693` | `0.778962` |
| `track_b_shared_no_fga__pog570_bcgsc_2020__gated_vs_raw_wilc` | `Track B` | `pog570_bcgsc_2020` | `0.000298` | `0.004772` | `0.003182` |
| `track_b_shared_no_fga__pog570_bcgsc_2020__gated_vs_null2_emp` | `Track B` | `pog570_bcgsc_2020` | `0.681592` | `0.838693` | `0.778962` |
| `track_b_shared_no_fga__pog570_bcgsc_2020__gated_vs_null2_wilc` | `Track B` | `pog570_bcgsc_2020` | `0.973568` | `0.973568` | `0.976908` |
| `track_b_shared_no_fga__prad_su2c_2019__gated_vs_h0_wilc` | `Track B` | `prad_su2c_2019` | `0.361029` | `0.786471` | `0.740208` |
| `track_b_shared_no_fga__prad_su2c_2019__gated_vs_raw_wilc` | `Track B` | `prad_su2c_2019` | `0.733857` | `0.838693` | `0.809773` |
| `track_b_shared_no_fga__prad_su2c_2019__gated_vs_null2_emp` | `Track B` | `prad_su2c_2019` | `0.004975` | `0.029470` | `0.029470` |
| `track_b_shared_no_fga__prad_su2c_2019__gated_vs_null2_wilc` | `Track B` | `prad_su2c_2019` | `0.864649` | `0.922292` | `0.922292` |
| `track_b_shared_no_fga__pooled_3inst_non_msk__gated_vs_h0_wilc` | `Track B` | `pooled_3inst_non_msk` | `0.599426` | `0.838693` | `0.778962` |
| `track_b_shared_no_fga__pooled_3inst_non_msk__gated_vs_raw_wilc` | `Track B` | `pooled_3inst_non_msk` | `0.005526` | `0.029470` | `0.029470` |
| `track_b_shared_no_fga__pooled_3inst_non_msk__gated_vs_null2_emp` | `Track B` | `pooled_3inst_non_msk` | `0.248756` | `0.786471` | `0.663350` |
| `track_b_shared_no_fga__pooled_3inst_non_msk__gated_vs_null2_wilc` | `Track B` | `pooled_3inst_non_msk` | `0.567285` | `0.838693` | `0.778962` |

### 5. Reproducibility, `07-3` Ultra-Compact Verifier (`61` Lines) & `05-2` Live Receipt

- **Builder provenance (`03-1`):** `build_d206.py` (`builder_script_sha256 = 5bd1c2aa7a4bb2ce7d53eda29ca8fbec314f472b6579e0277630d46b6274c177`) lives strictly outside the package JSON. JSON embeds ONLY the **`61`-line (`<= 65`-line)** read-only `verifier_script` (`verifier_script_sha256 = a7b7e18859f4eb942a08b04e2617b19e0985d6b70d59350190753c922c3e3c33`), importing `ext_live_source_verifier.py` (owner-gated branch `feat/sim-ext-live-source-verifier-07-3 @ f0f1330`) if present on disk with a minimal stdlib fallback.
- **Live `05-2` Verifier Output:** `VERIFIER: PASS | rows=7009 (prim=609, ctrl=6400) | pairs=705 | max_diff=4.16e-08 | live_cbioportal:5/5+met500_biopsy(Liver=132,LN=112,Lung=42,Bone=40)`
- **Offline Replay Verifier Output (`--offline`):** `VERIFIER: PASS | rows=7009 (prim=609, ctrl=6400) | pairs=705 | max_diff=4.16e-08 | offline_receipt:5/5`
- **Runtime Diagnostics:** `library_warnings_captured = 0` (`max_iter = 1000` on all logistic models); runtime `127.32s`.

## Opposite findings

- **Zero-Genomics `Base_Simple` Beats `OrgaGemma v4-Gated` Across Truly Institution-External Non-MSK Cohorts (`n = 1,088`):** On BOTH Track A (full-feature model) and Track B (shared-covariate no-`FGA` model with zero imputed covariates), `Base_Simple` (`0.64965`, using ONLY `Coarse + Fine + D187 vascular prior log(A)`) outperforms `v4_Gated_Support_Mod` (`0.65848` Track A, `p = 0.000917`; `0.65131` Track B, `p = 0.828572`) and `v4_Raw` (`0.66791` Track A, `p = 3.1578e-06`; `0.65541` Track B, `p = 0.104746`) pooled across `MET500`, `POG570`, and `prad_su2c_2019`.
- **Complete Pooled Null Against Matched `Null_2` (`03-2` & `03-3`):** On Track B (no `FGA`), `Null_2` already captures **`69.8%`** of `v4_Gated_Support_Mod`'s small `-0.00334` pooled shift over `H0` (`emp p = 0.24876`, Wilc `p = 0.567285`, `q_32 = 0.778962`), and **`87.8%`** on `MET500` (`emp p = 0.32836`, Wilc `p = 0.393236`). On `POG570`, `v4_Gated_Support_Mod` is worse than `Null_2` (`0.59949` vs `0.59811`, `emp p = 0.68159`). Across all `8` cohort/pooled scopes (`4` Track A + `4` Track B), **`0/8` paired Wilcoxon tests of `v4_Gated_Support_Mod` vs `Null_2` mean reach significance** (`p >= 0.393236`, `q_32 >= 0.740208`); the sole empirical `Null_2` Brier pass (`Track B prad_su2c_2019`, `emp p = 0.004975`, `q_32 = 0.029470`) fails paired patient Wilcoxon vs `Null_2` (`p = 0.864649`) and vs `Base_Simple` (`p = 0.104140`), confirming that `v4-Gated` functions as variance-shrinkage protection against `v4_Raw` overfitting rather than delivering reproducible driver-epistasis gains across independent non-MSK institutions.
- **Cross-Institution Covariate & Biopsy-Site Shift:** `FGA` is natively absent in `POG570` (creating severe `v4_Raw` degradation when imputed as `0.0` in Track A), and `278/1,382` (`20.1%`) eligible non-MSK metastatic biopsies fall outside the `6` canonical `D194`/`D202` compartments (e.g., `Chest Wall`, `Soft Tissue`, `Abdominal/Pelvic Mass`).

## Exploratory

- All outputs in `ext_d206_orgagemma_v4_institution_external_audit_07_1.{json,_facts.md,_summary.psv}` are `not human-checked`, strictly exploratory computational research artifacts. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero modifications to `main`, `lean/`, `program/`, `sim/`, or `layers/`. Runtime: `127.32s`.

## Corrections after review

Round REV-2026-12-08-09 read the embedded 61-line verifier (json, math, urllib GET only; hash matches) and ran it live: PASS (7009 rows, 5/5 live study totals, MET500 biopsy sites Liver 132, LN 112, Lung 42, Bone 40, PSV to JSON difference 4e-08). The prad_su2c_2019 figures quoted from D202 (Brier 0.64576, 0.64836, 0.65286, matched null 0.64899, Wilcoxon vs null p = 0.995967) match the merged D202 PSV. Reading: (1) this package answers 07-1 as asked: it corrects D202 in the first sentence (7,237 to 192 and 3,879 to 141 are MSK remainders, only prad_su2c_2019 was institution-external) and runs three institutions with no MSK overlap. (2) The result is a null: the gated model does not beat the zero-genomics baseline pooled over 1,088 patients, and is a null against the matched Null_2 (203% of its gain, empirical p = 0.199). (3) Track A imputes FGA = 0 on POG570, which the package itself says drives the only robust effect (damage control against the ungated model); Track B removes the imputation and gives the same reading. (4) The package refers to a shared helper on branch feat/sim-ext-live-source-verifier-07-3 (f0f1330): that branch is on the remote but has no pull request and is not merged; the verifier falls back to its own stdlib code, so the package runs without it.
