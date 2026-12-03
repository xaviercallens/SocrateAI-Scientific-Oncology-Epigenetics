# Draft pre-specification candidates (not registered, not fixed, not binding) & Lean 4 v4.36.0 Verification — Fibonacci Top 3 by the writer-set composite (`ext/D35`)

> **Status:** `not human-checked` — exploratory research-only draft pre-specification specifications and writer-reported single-env Lean 4 v4.36.0 kernel proofs. Zero clinical, screening, or therapeutic advice; zero NHANES access. Tier `[A]` promotion is the repository owner's decision after dual-env `ENV_A`/`ENV_B` verification via `sim/lean_gate_file.py`.

## 1. End-to-End Karpathy-Autoresearch Fibonacci Campaign (`81 -> 55 -> 21 -> 13 -> 8 -> 5 -> 3`)

- **Fixed `PREPARE` contract (Stage A, `ext/D33`):** `seed = 20261203`, `dev_frac = 0.6`, `holdout_frac = 0.4`, `prepare_sha256 = 8a0b4d23085d7bbd4b8b1d738bfca457af643b7c40527b114e4ee22e6cea4b11`
- **Stage B verification contract (`ext/D34`):** `stage_b_contract_sha256 = 07853caad00e0fb2fa964a4c00792e4366c3165259002aed4dd145714a46b816`
- **200-world Karpathy permuted-null selection-bias ceiling:** `mean = 2.8134`, `q95 = 6.4743`, `q99 = 8.4398`, `max = 13.3311` (`0.22` naive false-positive rate at nominal `chi2` `0.05`).
- **Locked `0.4` holdout discipline:** unsealed once in Round 6 for only the `5` finalists (`H73`, `H47`, `H64`, `H38`, `H28`); all `8` previously pruned Stage B hypotheses remained permanently sealed.
- **Planted fault detectors:** `6`/`6` caught in Stage A (`ext/D33`) and `10`/`10` caught in Stage B (`ext/D34`).

| Rank | Status | Hyp ID | Prereg ID | Organ | Layer Slot | Genes | OOS LR (`n=400`) | Gen Ratio | Calib Bias L2 | Neg-Ctrl FPR | Composite | Lean 4 Theorems |
| ---: | :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `RANK_1_BY_WRITER_COMPOSITE` | `H73` | `PREREG-FIB-TOP1-H73` | `Colon` | `l6_chemoprevention` | `PTGS2, APC, CTNNB1` | `224.3757` | `0.9397` | `0.0281` | `0.03` | `0.899189` | `6` |
| 2 | `RANK_2_BY_WRITER_COMPOSITE` | `H47` | `PREREG-FIB-TOP2-H47` | `Blood_Marrow` | `l1_pharmacogenomic_modifiers` | `NUDT15, TPMT` | `235.8319` | `1.15` | `0.06223` | `0.06` | `0.870163` | `7` |
| 3 | `RANK_3_BY_WRITER_COMPOSITE` | `H64` | `PREREG-FIB-TOP3-H64` | `Colon` | `l4_liquid_biopsy_cfdna` | `SEPTIN9, RASSF1, SFRP1` | `179.8743` | `0.7638` | `0.01256` | `0.01` | `0.839551` | `5` |
| 4 | `HONORABLE_MENTION_RANK_4` | `H38` | `NONE_HONORABLE_MENTION` | `Skin_Melanoma` | `l2_melanoma` | `IFNG, CD274, PDCD1, CXCL9` | `140.3607` | `1.0145` | `0.26441` | `0.03` | `0.825112` | `0` |
| 5 | `HONORABLE_MENTION_RANK_5` | `H28` | `NONE_HONORABLE_MENTION` | `Prostate` | `l2_prostate` | `AR, TP53, PTEN` | `138.8565` | `1.2026` | `0.30157` | `0.01` | `0.805265` | `0` |

## 2. Draft pre-specification candidates (not registered, not fixed, not binding) (Canonical JSON SHA-256)

### 2.1 `PREREG-FIB-TOP1-H73` — TOP-1 Winner `H73` (`Colon`, `l6_chemoprevention`)
- **draft self-hash (no timestamp, no registration):** `c4f0135cca365c247bb9c6578e517d7898865b78a405407723ad8b5ba808fc5d`
- **Model Family & Formula:** `F_HAZARD_INTERCEPT_2P` — `t1 / (1 + t2 * u)` vs rival `c0 (no interception effect)`
- **Holdout Verification (`da998d4d298a3c36`):** OOS LR (`n=400`) = `224.3757`, OOS LR (`n=120`) = `71.5477`, Bootstrap 95% CI = `[180.4501, 267.7181]`, `Gen Ratio = 0.9397`, `Calib Bias L2 = 0.0281`, `Neg-Ctrl FPR = 0.03`, `Composite = 0.899189`.
- **Candidate External Validation Design:** Prospective or archived longitudinal colorectal adenoma / crypt-proliferation observational cohort (non-interventional biomarker stratification; external public dataset such as TCGA-COAD / MSK-MET Colon / published polyp-incidence methylation cohorts; zero NHANES access).
- **Primary Endpoint:** Out-of-sample log-likelihood ratio (LR) of 2-parameter rational decay model h(u) = t1 / (1 + t2 * u) vs constant-hazard rival c0, evaluated on an untouched external validation split.
- **Pre-Specified Falsifiers:**
  - External OOS LR falls below permuted-null q99 ceiling (8.4398) or 95% CI of t2 crosses 0
  - Effect sign reverses under >=15% covariate/age/stage stratification (Simpson reversal check)
  - Non-colonic negative-control pathway shows equal or larger LR
  - Signal collapses after excluding known pan-essential proliferation genes (MYC, GAPDH, DNMT1, UHRF1)
- **Lean 4 Proofs (`6`):** `h73_pos`, `h73_zero_u_eq_baseline`, `h73_le_baseline`, `h73_strict_anti_in_u`, `h73_identifiable_two_points`, `h73_coupled_organ_hazard_reduced`.

### 2.2 `PREREG-FIB-TOP2-H47` — TOP-2 Winner `H47` (`Blood_Marrow`, `l1_pharmacogenomic_modifiers`)
- **draft self-hash (no timestamp, no registration):** `4695442c29259f7ca06058d4193d2eeb8b9be03ae65196793603f2e751d4f2de`
- **Model Family & Formula:** `F_PGX_CLEARANCE_2P` — `t1 * (1 - (1 - t2) * g / 2)` vs rival `c0 (unstratified clearance)`
- **Holdout Verification (`3935591737f26fbe`):** OOS LR (`n=400`) = `235.8319`, OOS LR (`n=120`) = `76.1654`, Bootstrap 95% CI = `[196.0205, 274.2745]`, `Gen Ratio = 1.15`, `Calib Bias L2 = 0.06223`, `Neg-Ctrl FPR = 0.06`, `Composite = 0.870163`.
- **Candidate External Validation Design:** Multi-ancestry pharmacogenetic cohort or biobank summary data with explicit EAS, EUR, and AFR allele-frequency and clearance/phenotype strata (e.g., gnomAD v4 + PharmGKB / CPIC published summary tables; strictly observational, zero prescribing or dosing recommendations).
- **Primary Endpoint:** Out-of-sample LR of diploid clearance model c(g) = t1 * (1 - (1 - t2) * g / 2) for g in {0, 1, 2} vs unstratified rival c0, stratified by genetic ancestry.
- **Pre-Specified Falsifiers:**
  - External OOS LR fails to exceed permuted-null q99 (8.4398) in either EAS or EUR stratum
  - Variant attenuation parameter t2 95% CI includes 1.0 (no allelic-dosage attenuation)
  - Ancestry-shuffled negative control reproduces >=20% of observed LR (population-structure confounding)
  - Non-PGx housekeeping variants show comparable clearance stratification
- **Lean 4 Proofs (`7`):** `h47_wildtype_eq_t1`, `h47_homozygous_eq_t1_mul_t2`, `h47_pos`, `h47_bounds_on_genotype_domain`, `h47_strict_anti_in_g`, `h47_identifiable_wt_and_hom`, `h47_composed_with_nudt15_enrichment`.

### 2.3 `PREREG-FIB-TOP3-H64` — TOP-3 Winner `H64` (`Colon`, `l4_liquid_biopsy_cfdna`)
- **draft self-hash (no timestamp, no registration):** `db465262702467cc0cfa88dea65ab7a3565dfbd84d88ba9702d405ffc608a545`
- **Model Family & Formula:** `F_CFDNA_DETECT_2P` — `(t2 + t1 * x) / (1 + t1 * x)` vs rival `c0 (shedding-blind baseline rate)`
- **Holdout Verification (`4a08d7046ba224ec`):** OOS LR (`n=400`) = `179.8743`, OOS LR (`n=120`) = `42.9235`, Bootstrap 95% CI = `[136.0942, 222.0661]`, `Gen Ratio = 0.7638`, `Calib Bias L2 = 0.01256`, `Neg-Ctrl FPR = 0.01`, `Composite = 0.839551`.
- **Candidate External Validation Design:** Publicly archived colorectal cancer cfDNA methylation / fragmentomics case-control datasets stratified by tumor stage/shedding burden (e.g., GEO GSE datasets / published liquid-biopsy summary cohorts; research-only diagnostic modeling, no screening recommendation).
- **Primary Endpoint:** Out-of-sample LR of shedding-aware detection curve p(x) = (t2 + t1 * x) / (1 + t1 * x) vs shedding-blind constant-rate rival c0, with explicit background false-positive floor t2 at x = 0.
- **Pre-Specified Falsifiers:**
  - Estimated background false-positive floor t2 exceeds 0.10 in healthy/benign controls
  - Detection probability fails monotonicity across shedding quartiles (Stage I -> Stage IV)
  - External OOS LR fails to clear permuted-null q99 (8.4398) after age and batch adjustment
  - Non-methylated or batch-shuffled negative-control loci reproduce observed AUC/LR
- **Lean 4 Proofs (`5`):** `h64_zero_x_eq_floor`, `h64_bounds_unit_interval`, `h64_strict_mono_in_x`, `h64_strict_mono_in_t1`, `h64_identifiable_two_points`.

## 3. Composable 19-Module Lean 4 `v4.36.0` Library Audit & Reproduction

- **Library Totals (writer-reported compiled on `leanprover/lean4:v4.36.0`):** `19`/`19` modules (`18` prior `ext/D31` modules byte-identical by SHA-256 + `1` new module `SocrateAI/FibonacciTop3.lean`), `194`/`194` theorems (`172` prior + `22` new including `4` exact rational tournament/holdout margin theorems over `Q`), `0` errors, `0` warnings on `SocrateAI/FibonacciTop3.lean`, `0` `sorryAx`, `4`/`4` kernel controls (`PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`) passed.
- **Verbatim Build Config Embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`7481403356a61bb5ebe97b2ead7c236fdc9742fd5649de02ead1dc9d083d0919`), `SocrateAI/FibonacciTop3.lean` (`6c4daee126b31a44cb7cd715ecdc4f79c27a19c37ce2db322f4bfc9fc8311fe4`).
- **Exact Reproduction Commands:**
```bash
# 1. Reconstruct lakefile.toml, lean-toolchain, SocrateAI.lean, and SocrateAI/FibonacciTop3.lean
#    from results/ext_d35_fibonacci_top3_lean4_and_prereg.json (together with the 18 prior modules from ext/D31)
# 2. Build the full 19-module library and check axioms:
lake build SocrateAI
lake env lean SocrateAI/FibonacciTop3.lean
# 3. For host Tier [A] promotion (owner decision only), run dual-env gate:
python3 sim/lean_gate_file.py SocrateAI/FibonacciTop3.lean
```
