> *Not reviewed by a human. Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.*
> **Feedback read:** REV-2026-12-08-05
> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-08. **Freshness:** `0` prior mentions of `crc_msk_2026`, `breast_msk_2025`, or `prad_su2c_2019` anywhere on `origin/main @ 029fa99`, and `0` patient overlap with `msk_met_2021` or `msk_chord_2024`. **PSV Filter:** `ext_d202_orgagemma_v4_gated_three_fresh_external_cohorts_summary.psv` holds `3460` data rows with lowercase `is_control` (`true`/`false`): `260` primary rows (`is_control == false`) and `3200` matched-null control rows (`is_control == true`, `B = 200` draws across `16` `Null_2` scopes; `0` duplicate keys); filter `is_control == false` before aggregating primary metrics. Multiplicity (Benjamini-Hochberg FDR across `m = 16` headline external tests, `q_16`): `2/4` empirical `Null_2` p-values sit on the `1/201 = 0.00498` floor (reported beside exact paired patient Wilcoxon `p`).

# Loop D202 Facts — `OrgaGemma v4-Gated` Multi-Cohort External Audit Across Three Strictly Fresh External Cohorts (`crc_msk_2026` `n = 192`, `breast_msk_2025` `n = 141`, Non-MSK `prad_su2c_2019` `n = 384`; Pooled `n = 717`) (`ext/D202`)

## Feedback Addressed

- **`05-1` (Lean Verifier Size):** Does not apply directly to `D202`, which is an empirical Python `OrgaGemma` external evaluation package with zero `.lean` modules.
- **`05-2` (Live Source Recomputation in Compact Verifier):** Embedded read-only `verifier_script` (`165` lines `<= 175`, zero modeling pipeline per `03-1`) verifies full primary PSV-to-JSON parity across all `260` primary rows AND `F7` PSV-to-JSON parity across all `3,200` `Null_2` draws AND live-queries cBioPortal `/api/studies/<id>` for all `5` study totals (dynamically counted) plus recomputes live `prad_su2c_2019` `TISSUE_SITE` counts (`LN = 167`, `Bone = 160`, `Liver = 64`), printing `VERIFIER: PASS | rows=3460 (prim=260, ctrl=3200) | scopes=16 | prim_max_diff=4.99e-07 | f7_max_diff=4.16e-08 | bh_m=16 | live_source_05_2=5/5_study_totals_match+prad_su2c_2019(LN=167,Bone=160,Liver=64,rows=444)` (and supporting `--offline` replay).
- **`05-3` (Formal Closure of TCGA Methylation-Multimodal Family):** Inapplicable to `D202`'s scope, because `D202` evaluates zero TCGA methylation cohorts or curated gene panels; `D202` strictly evaluates `OrgaGemma` metastatic organotropism gating across `3` fresh non-TCGA cohorts (`crc_msk_2026`, `breast_msk_2025`, `prad_su2c_2019`).
- **`05-4` & `06-1` (Carry-Forward Header & Feedback Discipline):** Opened directly with `> **Feedback read:** REV-2026-12-08-05` and answered `05-1` through `05-4` explicitly; off-main `origin/feedback/REV-*` branches are intentionally omitted from `## Files opened`.

## Rule commit seen

Rule commit seen: `029fa99fc78a0467816f243a5415301e2eea4786`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/check_ledger.py`
- `results/ext_d187_orgagemma_v3_anat_prior_and_seed_soil.json`
- `results/ext_d190_orgagemma_v3_entropy_null_and_external_anatprior.json`
- `results/ext_d194_orgagemma_v4_epistatic_vascular_external.json`
- `results/ext_d198_orgagemma_v4_confidence_gated_residual.json`

## Search record

### 1. External Headline Results FIRST (`03-2` Null Share in Sentence 1 + `03-3` Multi-Cohort Carry-Over + `01-1` Analyst Prior Disclosure) — Zero External Refit

- **Pooled Three-Cohort External Headline (`03-2` Matched-Null Share in Sentence 1 + `01-1` Analyst Prior Disclosure):** Across the pooled strictly-external three-cohort union (`n = 717` unique metastatic patients across `crc_msk_2026`, `breast_msk_2025`, and non-MSK `prad_su2c_2019` with `0` overlap with `msk_met_2021` or `msk_chord_2024` and ZERO external refit; noting per `01-1` that the 5-archetype `D187` vascular prior `log(A)` used inside `Base_Simple`, `v4_Raw`, and `v4_Gated` was chosen by the analyst after viewing `MSK-MET` tables), `v4_Gated_Support_Mod` changes multiclass Brier vs `H0_v3Genomic_Ridge` by **`-0.00758`** (`0.67176` vs `0.67934`, 95% CI `[-0.01506, -0.00010]`, paired Wilcoxon `p = 0.098715`), of which **`28.5%`** (`-0.00216`) is generic hierarchical/vascular/interaction freedom ALREADY captured by the strongest matched null **`Null_2_FreqMatchedNonDriverEpistasis`** (`mean Brier = 0.67718 ± 0.00140`), leaving **`-0.00542`** driver-specific excess (emp `p = 0.00498`, rank `1/201`, paired Wilcoxon vs `Null_2` mean `p = 0.185359`), while ungated `v4_Raw` changes Brier vs `H0` by **`-0.00743`** (`0.67191`) of which **`14.7%`** (`-0.00109`) is already captured by `Null_2` (leaving `-0.00633` excess, emp `p = 0.00498`, Wilcoxon `p = 0.341761`). Against ungated `v4_Raw`, `v4_Gated_Support_Mod` shifts pooled Brier by **`-0.00015`** (95% CI `[-0.00506, +0.00477]`, paired Wilcoxon `p = 0.178722`) and vs `Base_Simple` (`0.68164`) by **`-0.00988`** (Wilcoxon `p = 0.363333`).
- **Colorectal `crc_msk_2026` (`n = 192`, `0` overlap with `MSK-MET` & `MSK-CHORD`, zero external refit):** `v4_Gated_Support_Mod` Brier = `0.64990` (mean gate `g = 0.659 ± 0.217`, Macro-AUROC `0.6776` over `6` sites) vs `H0` `0.65129` (`Delta = -0.00139`, 95% CI `[-0.01730, +0.01374]`, Wilc `p = 0.536129`), vs `Base_Simple` `0.66202` (`Delta = -0.01212`, Wilc `p = 0.027647`), vs `v4_Raw` `0.64278` (`Delta = +0.00712`, Wilc `p = 0.110928`), and vs `Null_2` `0.66370 ± 0.00234` (`03-2` `Null_2` share = **`-894.7%`**, because `Null_2` is worse than `H0` by `+0.01241`, capturing `0%` of the gain over `H0`; `Delta_excess = -0.01380`, emp `p = 0.00498` [rank `1/201`], Wilc vs `Null_2` mean `p = 0.074831`).
- **Breast `breast_msk_2025` (`n = 141`, `0` overlap with `MSK-MET` & `MSK-CHORD`, zero external refit):** `v4_Gated_Support_Mod` Brier = `0.77233` (mean gate `g = 0.163 ± 0.311`, Macro-AUROC `0.5442` over `6` sites) vs `H0` `0.78964` (`Delta = -0.01730`, 95% CI `[-0.03867, +0.00305]`, Wilc `p = 0.267747`), vs `Base_Simple` `0.77826` (`Delta = -0.00593`, Wilc `p = 0.188652`), vs `v4_Raw` `0.77572` (`Delta = -0.00339`, Wilc `p = 0.824904`), and vs `Null_2` `0.77228 ± 0.00291` (`03-2` `Null_2` share = **`100.3%`**, `Delta_excess = +0.00006`, emp `p = 0.43781` [rank `88/201`], Wilc vs `Null_2` mean `p = 0.930735`).
- **Non-MSK Prostate `prad_su2c_2019` (`n = 384`, `0` overlap with `MSK-MET` & `MSK-CHORD`, zero external refit):** `v4_Gated_Support_Mod` Brier = `0.64576` (mean gate `g = 0.759 ± 0.065`, Macro-AUROC `0.6091` over `5` sites) vs `H0` `0.65286` (`Delta = -0.00710`, 95% CI `[-0.01496, +0.00075]`, Wilc `p = 0.159060`), vs `Base_Simple` `0.65597` (`Delta = -0.01022`, Wilc `p = 0.310351`), vs `v4_Raw` `0.64836` (`Delta = -0.00260`, Wilc `p = 0.001462`), and vs `Null_2` `0.64899 ± 0.00196` (`03-2` `Null_2` share = **`54.4%`**, `Delta_excess = -0.00324`, emp `p = 0.04975` [rank `10/201`], Wilc vs `Null_2` mean `p = 0.995967`).

#### Table 1 — External Performance Across All Three Strictly Fresh Cohorts & Pooled Union (Zero External Refit, `6` Canonical `D194`/`D198` Compartments)

| Cohort (`n`) | Model | Mean Gate `g` (`± SD`) | Brier | `Delta vs H0` (`95% CI`, Wilc `p`) | `Delta vs v4_Raw` (`95% CI`, Wilc `p`) | Log-Loss | Macro-AUROC (`k` sites) |
| :--- | :--- | :--- | ---: | :--- | :--- | ---: | :--- |
| `crc_msk_2026` (`192`) | `H0_v3Genomic_Ridge` | `NA` | `0.65129` | baseline | `+0.00851` (`[-0.00926, +0.02710]`, `p=0.209763`) | `1.32171` | `0.6435` (`6`) |
| `crc_msk_2026` (`192`) | `Base_Simple` | `NA` | `0.66202` | `+0.01073` (`[-0.00455, +0.02536]`, `p=0.230744`) | `+0.01924` (`[-0.00264, +0.04059]`, `p=0.028759`) | `1.33093` | `0.5490` (`6`) |
| `crc_msk_2026` (`192`) | `v4_Raw` | `NA` | `0.64278` | `-0.00851` (`[-0.02583, +0.01021]`, `p=0.209763`) | baseline | `1.28813` | `0.6855` (`6`) |
| `crc_msk_2026` (`192`) | `v4_Gated_Support_Mod` | `0.659 ± 0.217` | `0.64990` | `-0.00139` (`[-0.01730, +0.01374]`, `p=0.536129`) | `+0.00712` (`[-0.00323, +0.01832]`, `p=0.110928`) | `1.29899` | `0.6776` (`6`) |
| `crc_msk_2026` (`192`) | `v4_Gated_Support_Cons` | `0.303 ± 0.113` | `0.65464` | `+0.00335` (`[-0.01146, +0.01806]`, `p=0.989652`) | `+0.01186` (`[-0.00356, +0.02729]`, `p=0.064566`) | `1.30957` | `0.6591` (`6`) |
| `crc_msk_2026` (`192`) | `v4_Gated_Margin_Mod` | `0.612 ± 0.144` | `0.64883` | `-0.00246` (`[-0.01677, +0.01315]`, `p=0.456581`) | `+0.00605` (`[-0.00448, +0.01570]`, `p=0.137865`) | `1.29622` | `0.6811` (`6`) |
| `breast_msk_2025` (`141`) | `H0_v3Genomic_Ridge` | `NA` | `0.78964` | baseline | `+0.01392` (`[-0.00094, +0.02958]`, `p=0.413311`) | `1.65466` | `0.5705` (`6`) |
| `breast_msk_2025` (`141`) | `Base_Simple` | `NA` | `0.77826` | `-0.01138` (`[-0.03291, +0.01043]`, `p=0.620625`) | `+0.00254` (`[-0.01883, +0.02234]`, `p=0.755195`) | `1.61612` | `0.5134` (`6`) |
| `breast_msk_2025` (`141`) | `v4_Raw` | `NA` | `0.77572` | `-0.01392` (`[-0.02961, +0.00278]`, `p=0.413311`) | baseline | `1.59064` | `0.5784` (`6`) |
| `breast_msk_2025` (`141`) | `v4_Gated_Support_Mod` | `0.163 ± 0.311` | `0.77233` | `-0.01730` (`[-0.03867, +0.00305]`, `p=0.267747`) | `-0.00339` (`[-0.01985, +0.01214]`, `p=0.824904`) | `1.59724` | `0.5442` (`6`) |
| `breast_msk_2025` (`141`) | `v4_Gated_Support_Cons` | `0.070 ± 0.135` | `0.77483` | `-0.01481` (`[-0.03483, +0.00565]`, `p=0.398203`) | `-0.00089` (`[-0.01834, +0.01728]`, `p=0.961426`) | `1.60495` | `0.5302` (`6`) |
| `breast_msk_2025` (`141`) | `v4_Gated_Margin_Mod` | `0.230 ± 0.217` | `0.77254` | `-0.01710` (`[-0.03629, +0.00302]`, `p=0.284996`) | `-0.00318` (`[-0.01864, +0.01076]`, `p=0.808918`) | `1.59504` | `0.5585` (`6`) |
| `prad_su2c_2019` (`384`) | `H0_v3Genomic_Ridge` | `NA` | `0.65286` | baseline | `+0.00450` (`[-0.00532, +0.01457]`, `p=0.944689`) | `1.18806` | `0.5679` (`5`) |
| `prad_su2c_2019` (`384`) | `Base_Simple` | `NA` | `0.65597` | `+0.00311` (`[-0.00343, +0.01080]`, `p=0.094893`) | `+0.00761` (`[-0.00705, +0.02246]`, `p=0.127617`) | `1.19930` | `0.5000` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Raw` | `NA` | `0.64836` | `-0.00450` (`[-0.01477, +0.00585]`, `p=0.944689`) | baseline | `1.17898` | `0.6090` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Gated_Support_Mod` | `0.759 ± 0.065` | `0.64576` | `-0.00710` (`[-0.01496, +0.00075]`, `p=0.159060`) | `-0.00260` (`[-0.00593, +0.00064]`, `p=0.001462`) | `1.17386` | `0.6091` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Gated_Support_Cons` | `0.312 ± 0.076` | `0.64772` | `-0.00514` (`[-0.00974, -0.00041]`, `p=0.012151`) | `-0.00064` (`[-0.01034, +0.00916]`, `p=0.021186`) | `1.17796` | `0.6085` (`5`) |
| `prad_su2c_2019` (`384`) | `v4_Gated_Margin_Mod` | `0.671 ± 0.016` | `0.64541` | `-0.00745` (`[-0.01379, -0.00165]`, `p=0.018559`) | `-0.00294` (`[-0.00807, +0.00248]`, `p=0.001540`) | `1.17279` | `0.6109` (`5`) |
| `pooled_3fresh_external` (`717`) | `H0_v3Genomic_Ridge` | `NA` | `0.67934` | baseline | `+0.00743` (`[-0.00041, +0.01476]`, `p=0.292062`) | `1.31561` | `0.7394` (`6`) |
| `pooled_3fresh_external` (`717`) | `Base_Simple` | `NA` | `0.68164` | `+0.00230` (`[-0.00518, +0.00927]`, `p=0.771326`) | `+0.00973` (`[-0.00036, +0.01954]`, `p=0.746494`) | `1.31652` | `0.7451` (`6`) |
| `pooled_3fresh_external` (`717`) | `v4_Raw` | `NA` | `0.67191` | `-0.00743` (`[-0.01529, +0.00046]`, `p=0.292062`) | baseline | `1.28916` | `0.7682` (`6`) |
| `pooled_3fresh_external` (`717`) | `v4_Gated_Support_Mod` | `0.615 ± 0.293` | `0.67176` | `-0.00758` (`[-0.01506, -0.00010]`, `p=0.098715`) | `-0.00015` (`[-0.00506, +0.00477]`, `p=0.178722`) | `1.29062` | `0.7689` (`6`) |
| `pooled_3fresh_external` (`717`) | `v4_Gated_Support_Cons` | `0.262 ± 0.138` | `0.67457` | `-0.00477` (`[-0.01074, +0.00154]`, `p=0.076865`) | `+0.00266` (`[-0.00493, +0.01042]`, `p=0.612202`) | `1.29717` | `0.7717` (`6`) |
| `pooled_3fresh_external` (`717`) | `v4_Gated_Margin_Mod` | `0.568 ± 0.209` | `0.67133` | `-0.00801` (`[-0.01472, -0.00137]`, `p=0.021695`) | `-0.00058` (`[-0.00552, +0.00433]`, `p=0.157917`) | `1.28888` | `0.7740` (`6`) |

#### Table 2 — Matched `Null_2` (`B = 200` Frequency-Matched Non-Driver Epistasis) & Exact `03-2` Null-Share Decomposition

| Cohort | Target Model | Obs Brier | `Null_2` Mean (`± SD`) | `Delta_tot` vs `H0` | `Delta_null2` vs `H0` | **`03-2` Null Share (`%`)** | `Delta_excess` | Emp `p` (Rank `/201`) | Exact Wilc `p` vs `Null_2` Mean |
| :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| `crc_msk_2026` | `v4_Gated_Support_Mod` | `0.64990` | `0.66370 ± 0.00234` | `-0.00139` | `+0.01241` | **`-894.7%`** | `-0.01380` | `0.00498` (`1/201`) | `0.074831` |
| `crc_msk_2026` | `v4_Raw` | `0.64278` | `0.66512 ± 0.00303` | `-0.00851` | `+0.01384` | **`-162.6%`** | `-0.02235` | `0.00498` (`1/201`) | `0.034393` |
| `breast_msk_2025` | `v4_Gated_Support_Mod` | `0.77233` | `0.77228 ± 0.00291` | `-0.01730` | `-0.01736` | **`100.3%`** | `+0.00006` | `0.43781` (`88/201`) | `0.930735` |
| `breast_msk_2025` | `v4_Raw` | `0.77572` | `0.76829 ± 0.00378` | `-0.01392` | `-0.02135` | **`153.4%`** | `+0.00744` | `1.00000` (`201/201`) | `0.518796` |
| `prad_su2c_2019` | `v4_Gated_Support_Mod` | `0.64576` | `0.64899 ± 0.00196` | `-0.00710` | `-0.00387` | **`54.4%`** | `-0.00324` | `0.04975` (`10/201`) | `0.995967` |
| `prad_su2c_2019` | `v4_Raw` | `0.64836` | `0.65174 ± 0.00240` | `-0.00450` | `-0.00112` | **`24.9%`** | `-0.00338` | `0.05970` (`12/201`) | `0.877674` |
| `pooled_3fresh_external` | `v4_Gated_Support_Mod` | `0.67176` | `0.67718 ± 0.00140` | `-0.00758` | `-0.00216` | **`28.5%`** | `-0.00542` | `0.00498` (`1/201`) | `0.185359` |
| `pooled_3fresh_external` | `v4_Raw` | `0.67191` | `0.67824 ± 0.00169` | `-0.00743` | `-0.00109` | **`14.7%`** | `-0.00633` | `0.00498` (`1/201`) | `0.341761` |

### 2. Live Upstream cBioPortal Source Totals (`01-3`), Overlap Exclusions, & Unmapped Site Disclosures

| Study (`studyId`) | Live `allSampleCount` | Unique Patients | Overlap `MSK-MET` / `MSK-CHORD` / Union | Fresh Met Samples | Dropped Unmapped/Other Site | Dropped Missing FGA/TMB | Multi-Sample Patient Deduplications | Final Evaluable `n` (`0` Overlap) | Fine-Matched vs Coarse-Fallback |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `crc_msk_2026` | `7237` | `6789` | `3474` / `5457` / `5861` | `226` | `30` | `1` | `3` | **`192`** | `181` matched / `11` coarse-fallback |
| `breast_msk_2025` | `3879` | `3116` | `1793` / `2552` / `2846` | `209` | `50` | `9` | `9` | **`141`** | `31` matched / `110` coarse-fallback |
| `prad_su2c_2019` | `444` | `429` | `0` / `0` / `0` | `444` | `44` | `1` | `15` | **`384`** | `384` matched / `0` coarse-fallback |

- **Training Cohort (`msk_met_2021`):** Live `allSampleCount = 25775` -> `8031` unique metastatic biopsy patients across `50` fine subtypes (`min_n = 20`, retaining rarer subtypes with `20 <= n < 100`, whereas `D194`/`D198` restricted to `>= 100` `IS_DIST_MET_MAPPED` patients yielding `40` subtypes and `n = 7646`); `msk_chord_2024` live `allSampleCount = 25040` (`24950` patients used exclusively as an exclusion list to ensure strict freshness).
- **6-Compartment Schema & Unmapped-Site Disclosure:** Preserves the exact `6` canonical compartments of `D187`/`D194`/`D198` (`Liver`, `Lymph_Node`, `Lung`, `Bone`, `Peritoneum_Abdom`, `Brain`; mapping `TISSUE_SITE='LN'` -> `Lymph_Node` in `prad_su2c_2019`) so the `6`-dim `D187` vascular prior `ANAT_ARCHETYPES` transfers with zero ad-hoc edits. Filter-chain exactness (`Fresh Met Samples - Dropped Unmapped - Dropped Missing - Multi-Sample Patient Deduplications == Final Evaluable n`): `crc_msk_2026` `226 - 30 - 1 - 3 = 192`; `breast_msk_2025` `209 - 50 - 9 - 9 = 141`; `prad_su2c_2019` `444 - 44 - 1 - 15 = 384`. Top dropped/unmapped sites: `crc_msk_2026` (`30` dropped: `Soft Tissue (13)`, `Pancreas (3)`, `Small Intestine (3)`, `Vagina (2)`; note that `Pelvis` [`n = 4`] was **mapped to `Bone`** [`2 Bone + 4 Pelvis = 6`] via `D194`'s `SITE_MAP`, NOT dropped); `breast_msk_2025` (`50` dropped: `Skin (14)`, `Chest Wall (11)`, `Soft Tissue (9)`); `prad_su2c_2019` (`44` dropped: `Other Soft tissue (29)`, primary `Prostate (12)`, `Unknown (2)`, `Adrenal (1)`).
- **`breast_msk_2025` TMB Missingness & OncoTree Sensitivity:** `TMB_NONSYNONYMOUS` is absent in `breast_msk_2025`; primary evaluation applies the `MSK-MET` breast-training median ratio (`0.864698` TMB per `MUTATION_COUNT`, zero external fitting). Under training-mean TMB imputation (`n = 147`), Brier scores are nearly identical (`H0 = 0.79246`, `Base_Simple = 0.78168`, `v4_Raw = 0.78021`, `v4_Gated_Support_Mod = 0.77658`). On the exact OncoTree fine-matched breast subset (`n = 31`), Brier is `H0 = 0.75385`, `Base_Simple = 0.77212`, `v4_Raw = 0.74215`, `v4_Gated_Support_Mod = 0.74517` (mean gate `g = 0.742`).

### 3. Internal `MSK-MET` 5-Fold OOF Gate Tuning (`01-1` Analyst In-Sample) & Multiplicity (`m = 16` BH-FDR)

- **Tests Outside the `BH m = 16` Primary Family (Explicit Multiplicity Boundary):** The `m = 16` BH-FDR family below covers the `4` primary Brier/Null_2 hypothesis tests of `v4_Gated_Support_Mod` across the `3` cohorts + pooled union. Outside `m = 16` (reported as unadjusted exploratory/comparator diagnostics) lie: secondary models (`v4_Raw`, `v4_Gated_Support_Cons`, `v4_Gated_Margin_Mod`, `Base_Simple`), all `Null_2` Macro-AUROC empirical p-values (including `breast_msk_2025` `empirical_p_auroc = 0.00498` [rank `1/201`] for both `v4_Raw` and `v4_Gated_Support_Mod` despite `Brier` nullity), and the `breast_msk_2025` sensitivity runs (`tmb_train_mean_imputation`, `exact_matched_fine_subtypes_only`).
- **Internal `MSK-MET` 5-Fold CV (`n = 8031`, `50` subtypes at `min_n = 20` vs `n = 7646` / `40` subtypes at `>= 100` in `D194`/`D198`; `seed = 20261208`, in-sample for analyst per `01-1`):** `Base_Simple` OOF Brier = `0.63386`; `v4_Raw` = `0.62426`; `v4_Gated_Support_Mod` = `0.62086` (`tau_s=100.0, tau_d=0.1, lam0=1.0`); `v4_Gated_Support_Cons` = `0.62464` (`tau_s=100.0, tau_d=0.5, lam0=0.6`); `v4_Gated_Margin_Mod` = `0.62111` (`beta=[0.382977, 0.077373, 0.47774, -0.081217]`).

| Test ID | Cohort | Raw `p` | `q_BH` (`m = 16`) |
| :--- | :--- | ---: | ---: |
| `crc_msk_2026_gated_vs_h0_wilc` | `crc_msk_2026` | `0.536129` | `0.659851` |
| `crc_msk_2026_gated_vs_raw_wilc` | `crc_msk_2026` | `0.110928` | `0.253550` |
| `crc_msk_2026_gated_vs_null2_emp` | `crc_msk_2026` | `0.004975` | `0.026534` |
| `crc_msk_2026_gated_vs_null2_wilc` | `crc_msk_2026` | `0.074831` | `0.239460` |
| `breast_msk_2025_gated_vs_h0_wilc` | `breast_msk_2025` | `0.267747` | `0.389450` |
| `breast_msk_2025_gated_vs_raw_wilc` | `breast_msk_2025` | `0.824904` | `0.942748` |
| `breast_msk_2025_gated_vs_null2_emp` | `breast_msk_2025` | `0.437811` | `0.583748` |
| `breast_msk_2025_gated_vs_null2_wilc` | `breast_msk_2025` | `0.930735` | `0.992784` |
| `prad_su2c_2019_gated_vs_h0_wilc` | `prad_su2c_2019` | `0.159060` | `0.296574` |
| `prad_su2c_2019_gated_vs_raw_wilc` | `prad_su2c_2019` | `0.001462` | `0.023385` |
| `prad_su2c_2019_gated_vs_null2_emp` | `prad_su2c_2019` | `0.049751` | `0.199005` |
| `prad_su2c_2019_gated_vs_null2_wilc` | `prad_su2c_2019` | `0.995967` | `0.995967` |
| `pooled_3fresh_external_gated_vs_h0_wilc` | `pooled_3fresh_external` | `0.098715` | `0.253550` |
| `pooled_3fresh_external_gated_vs_raw_wilc` | `pooled_3fresh_external` | `0.178722` | `0.296574` |
| `pooled_3fresh_external_gated_vs_null2_emp` | `pooled_3fresh_external` | `0.004975` | `0.026534` |
| `pooled_3fresh_external_gated_vs_null2_wilc` | `pooled_3fresh_external` | `0.185359` | `0.296574` |

### 4. Reproducibility, `03-1` Compact Verifier & `05-2` Live Source Recomputation Receipt

- **Builder provenance (`03-1`):** `build_d202.py` (`builder_script_sha256 = d5622a33f5c3776c3edc1a65a7502b640b44a2f665e0f14ae7ad225a6f4e66bd`) is kept strictly outside the package JSON. JSON embeds ONLY the `165`-line read-only `verifier_script` (`verifier_script_sha256 = 3b0adf2d6ceb0d60ed451adf75f4416e1c6b3b3889eede0dec6c7a0a9270d003`).
- **Live `05-2` Verifier Output:** `VERIFIER: PASS | rows=3460 (prim=260, ctrl=3200) | scopes=16 | prim_max_diff=4.99e-07 | f7_max_diff=4.16e-08 | bh_m=16 | live_source_05_2=5/5_study_totals_match+prad_su2c_2019(LN=167,Bone=160,Liver=64,rows=444)`
- **Offline Replay Verifier Output (`--offline`):** `VERIFIER: PASS | rows=3460 (prim=260, ctrl=3200) | scopes=16 | prim_max_diff=4.99e-07 | f7_max_diff=4.16e-08 | bh_m=16 | live_source=OFFLINE_SKIPPED`
- **Runtime Diagnostics:** `library_warnings_captured = 0` (`max_iter = 1000` on all logistic models).

## Opposite findings

- **Large Generic Share of Gains Over `H0` (`03-2`) & Strict `breast_msk_2025` Null:** Across the pooled 3-cohort external union (`n = 717`), `Null_2` already captures **`28.5%`** of `v4_Gated_Support_Mod`'s gain over `H0` (`14.7%` for `v4_Raw`), and paired patient Wilcoxon of `v4_Gated_Support_Mod` against `Null_2`'s mean prediction is **not significant** (`p = 0.185359`, `q_16 = 0.296574`). On `breast_msk_2025` (`n = 141`), `v4_Gated_Support_Mod` is a **complete null against `Null_2`** (`100.3%` null share; `153.4%` for `v4_Raw`; emp `p = 0.43781`, Wilcoxon `p = 0.930735`) because `110/141` (`78.0%`) fresh breast patients carry updated 2025 OncoTree fine-subtype labels unseen in `MSK-MET 2021`, where `H0` lacks a `Coarse` fallback while `Base_Simple`, `v4_Raw`, `v4_Gated`, and `Null_2` all inherit `Coarse = Breast Cancer + log(A)`.
- **Per-Cohort Heterogeneity & Limits of Confidence Gating (`03-3`):** On non-MSK `prad_su2c_2019` (`n = 384`), `v4_Gated_Support_Mod` significantly trims `v4_Raw` error (`Delta = -0.00260`, paired Wilcoxon `p = 0.001462`, `q_16 = 0.023385`), yet **`54.4%`** of its gain over `H0` is captured by `Null_2`, its empirical `Null_2` test sits right on `p = 0.04975` (`q_16 = 0.199005`), and paired patient Wilcoxon vs `Null_2` mean is `p = 0.995967` (null). Conversely, on `crc_msk_2026` (`n = 192`), ungated `v4_Raw` (`0.64278`) slightly outperforms `v4_Gated_Support_Mod` (`0.64990`, `Delta = +0.00712`, Wilcoxon `p = 0.110928`) while `Null_2` (`0.66370`) degrades relative to `H0` (`+0.01241`, raw ratio `-894.7%`, i.e., `0%` generic gain over `H0`). Thus, `v4_Gated_Support_Mod`'s gain over `v4_Raw` holds in `1/3` cohorts (`prad_su2c_2019`, single-cohort lead) and ties pooled (`Delta = -0.00015`, Wilcoxon `p = 0.178722`), while no cohort confirms a paired-Wilcoxon driver-specific excess over `Null_2` after BH-FDR (`0/4` `q_16 < 0.05` on `*_gated_vs_null2_wilc`).
- **Single-Organ Site Imbalance:** Each single-organ external cohort (`crc_msk_2026`, `breast_msk_2025`, `prad_su2c_2019`) naturally concentrates in 2–3 dominant organ sites (`Liver` in CRC; `LN` & `Bone` in Prostate; `Liver`/`LN`/`Bone` in Breast), so per-cohort Macro-AUROC averages only over evaluable sites (`k = 5`–`6`) with small rare-site denominators (e.g., `Brain n = 1` in `prad_su2c_2019`).

## Exploratory

- All outputs in `ext_d202_orgagemma_v4_gated_three_fresh_external_cohorts.{json,_facts.md,_summary.psv}` are `not human-checked`, strictly exploratory computational research artifacts. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero modifications to `main`, `lean/`, or `program/`. Runtime: `516.28s`.

## Corrections after review

Round REV-2026-12-08-07 read the embedded 165-line verifier (json, math, urllib: cBioPortal GET and one read-only fetch POST; hash matches) and ran it: PASS (3460 rows, 5/5 live study totals, PSV to JSON difference 5e-07). Source totals at cBioPortal: crc_msk_2026 7237, breast_msk_2025 3879, prad_su2c_2019 444 (match). Reading: (1) crc_msk_2026 and breast_msk_2025 are MSK cohorts that overlap MSK-MET and MSK-CHORD heavily (the PSV lists 3474 and 5457 overlapping patients for CRC, 1793 and 2552 for breast); the 192 and 141 patients evaluated are the non-overlapping remainder, so these two are not independent-institution cohorts and the remainder may differ from the training population (a selection I could not test); prad_su2c_2019 (0 overlap) is the only institution-external cohort. (2) The gated model changes the pooled Brier by -0.00758 with a 95% interval that touches zero (-0.01506, -0.00010) and a paired Wilcoxon p = 0.099; 28.5% of that is already captured by the matched null. A small, uncertain gain, not a result.
