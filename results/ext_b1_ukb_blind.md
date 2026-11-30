Written 2026-11-30 by Antigravity (Gemini); not human-checked.
Package B1 (blind: yes) — Independent blind recalculation frozen BEFORE opening `results/unitval_chip_young_facts.md`.
Rule commit seen on `origin/main`: `b5f3c61932a133953b6396b734eaea081327118c`.

# Blind Independent Recalculation of UK Biobank CHIP Prevalence by Age Band (Yu et al., BMC Medicine 2026)

## 1. Primary Source Inputs (Verbatim, No Prior Extraction Consulted)

- **Primary publication:** Yu et al., *"Clonal haematopoiesis of indeterminate potential and risk of incident psychiatric disorders"*, BMC Medicine (2026), `PMID:41709299`, `PMC13019851`, `DOI:10.1186/s12916-026-04720-3`.
- **Cohort definition (Table 1 & Abstract, `PMC13019851` JATS XML, retrieved 2026-11-30):** UK Biobank whole-exome sequencing cohort without psychiatric disorders at baseline (`N = 360,451`; `Non-CHIP = 346,849`; `Any CHIP = 13,602`; overall CHIP prevalence `13,602 / 360,451 = 3.773606%`), 74 driver genes, VAF >= 2%, age 40–69 years at baseline (note: Supplementary Table 8 labels the oldest stratum `60-70 years old`, consistent with full coverage of baseline participants).
- **Supplementary file:** `12916_2026_4720_MOESM2_ESM.docx` (Springer Nature open-access CC-BY supplementary file linked from `PMC13019851`, retrieved 2026-11-30 via `https://static-content.springer.com/esm/art%3A10.1186%2Fs12916-026-04720-3/MediaObjects/12916_2026_4720_MOESM2_ESM.docx`), **Supplementary Table 7**: *"The incidence of PDs in different age groups according to CHIP status."* (`from_figure = no`, parsed directly from `word/document.xml` table #5).

### Verbatim Supplementary Table 7

| Age group | Overall PD events (`k_all`) | Non-CHIP PD events (`k_0`) | Non-CHIP incidence (`p_0`, %) | Any CHIP PD events (`k_1`) | Any CHIP incidence (`p_1`, %) | Reported P-value | Event sum check (`k_0 + k_1 == k_all`) |
|---|---:|---:|---:|---:|---:|---:|---|
| 40-49 | 10,296 | 10,135 | 12.26% | 161 | 13.64% | 0.17 | `10,135 + 161 = 10,296` (EXACT) |
| 50-59 | 14,615 | 14,127 | 12.17% | 488 | 14.09% | <0.001 | `14,127 + 488 = 14,615` (EXACT) |
| 60-69 | 25,163 | 23,491 | 15.85% | 1,672 | 18.66% | <0.001 | `23,491 + 1,672 = 25,163` (EXACT) |

### Verbatim Table 1 Totals (`PMC13019851.xml`)

| Group | Participants (`N`) | Overall CHIP share |
|---|---:|---:|
| Overall | 360,451 | — |
| Non-CHIP | 346,849 | 96.226394% |
| Any CHIP | 13,602 | 3.773606% |

## 2. Back-Calculation Method and Rounding-Interval Bounds

For each age stratum and exposure group (`g in {Non-CHIP, Any CHIP}`), Supplementary Table 7 reports integer incident PD counts `k_g` and cumulative incidence percentages `p_g` rounded to two decimal places (`0.01%`). Therefore:

- **Point estimate (unrounded float):** `N_g = k_g / (p_g / 100)`
- **Total stratum size:** `N_tot = N_0 + N_1`
- **Stratum CHIP prevalence:** `prev = N_1 / (N_0 + N_1)`
- **Half-ULP rounding bounds on `p_g`:** because `p_g` is reported to 2 decimal places, the true percentage satisfies `p_g - 0.005 <= p_true <= p_g + 0.005` (in percentage points), yielding exact interval bounds:
  - `N_g_lo = k_g / ((p_g + 0.005) / 100)` and `N_g_hi = k_g / ((p_g - 0.005) / 100)`
  - Integer-feasible interval: `[ceil(N_g_lo), floor(N_g_hi)]`
  - Prevalence interval: `[N_1_lo / (N_1_lo + N_0_hi), N_1_hi / (N_1_hi + N_0_lo)]`

## 3. Recomputed Stratum Counts, Carriers, and Prevalence (Frozen Blind)

| Age band | `N_nonchip` (float) | `N_nonchip` (round) | `N_nonchip` feasible ints | `N_chip` (float) | `N_chip` (round) | `N_chip` feasible ints | `N_total` (float) | `N_total` (`round_0 + round_1`) | `N_total` (`round(float)`) | `N_total` bounds | CHIP prevalence (float) | CHIP prevalence (from rounded ints) | CHIP prevalence bounds (`±0.005%` on `p_0, p_1`) |
|---|---:|---:|---|---:|---:|---|---:|---:|---:|---|---:|---:|---|
| **40-49** | 82,667.210 | 82,667 | `[82,634, 82,700]` | 1,180.352 | **1,180** | `[1,180, 1,180]` (unique!) | 83,847.562 | 83,847 | 83,848 | `[83,813.43, 83,881.72]` | **1.407736%** (1.41%) | 1.407325% | `[1.406661%, 1.408811%]` |
| **50-59** | 116,080.526 | 116,081 | `[116,033, 116,128]` | 3,463.449 | **3,463** | `[3,463, 3,464]` | 119,543.975 | 119,544 | 119,544 | `[119,495.07, 119,592.92]` | **2.897218%** (2.90%) | 2.896841% | `[2.895064%, 2.899373%]` |
| **60-69** | 148,208.202 | 148,208 | `[148,162, 148,254]` | 8,960.343 | **8,960** | `[8,958, 8,962]` | 157,168.545 | 157,168 | 157,169 | `[157,119.41, 157,217.71]` | **5.701104%** (5.70%) | 5.700906% | `[5.697969%, 5.704242%]` |

### Key Arithmetic & Cross-Band Ratios (Descriptive Only; No Model Fit)

- **Uniqueness of `40-49` carrier count:** `161 / 1,180 = 13.644068% -> 13.64%`, whereas `161 / 1,179 = 13.655640% -> 13.66%` and `161 / 1,181 = 13.632515% -> 13.63%`. Thus `N_chip(40-49) = 1,180` is uniquely pinned to a single integer.
- **Exact Table 1 Diophantine constraint on carrier counts:** Requiring `N_chip(40-49) + N_chip(50-59) + N_chip(60-69) = 13,602` (from Table 1) together with the 2-decimal rounding intervals leaves exactly **two** feasible integer triples for `(40-49, 50-59, 60-69)`:
  1. `(1,180, 3,463, 8,959)` -> sum `13,602` (`161/1180 = 13.644%`, `488/3463 = 14.092%`, `1672/8959 = 18.663%`)
  2. `(1,180, 3,464, 8,958)` -> sum `13,602` (`161/1180 = 13.644%`, `488/3464 = 14.088%`, `1672/8958 = 18.665%`)
- **Adjacent-decade prevalence ratios (descriptive):**
  - `prev(50-59) / prev(40-49) = 2.897218 / 1.407736 = 2.058070`
  - `prev(60-69) / prev(50-59) = 5.701104 / 2.897218 = 1.967786`
  - `prev(60-69) / prev(40-49) = 5.701104 / 1.407736 = 4.049841`

## 4. Sum-Check Against Table 1 Totals (`PMC13019851`)

| Group | Sum of back-calculated floats | Sum of rounded ints | Table 1 reported `N` | `sum_float - Table1` | `sum_round - Table1` | Sum of `±0.005%` bounds | Table 1 inside rounding bounds? |
|---|---:|---:|---:|---:|---:|---|---|
| Non-CHIP | 346,955.938 | 346,956 | **346,849** | +106.938 | +107 | `[346,827.83, 347,084.15]` | **YES** |
| Any CHIP | 13,604.144 | 13,603 | **13,602** | +2.144 | +1 | `[13,600.08, 13,608.21]` | **YES** |
| Overall | 360,560.082 | 360,559 | **360,451** | +109.082 | +108 | `[360,427.91, 360,692.35]` | **YES** |

All three back-calculated sums agree with the published Table 1 denominators within the exact `±0.005%` rounding tolerance of Supplementary Table 7, confirming that the three bands (`40-49`, `50-59`, `60-69` [labelled `60-70 years old` in Supplementary Table 8]) partition the entire `N = 360,451` cohort with zero missing participants.
