Written 2026-12-03 by SocrateAI Track D33 computational oncology subagent; not human-checked.
Rule commit seen: 77064b5bc356069fecdb06151fc193c939d22b6e

# GOAL-D33 / LOOP-FIB-R1-R3 (Stage A): Karpathy-Autoresearch Fibonacci Hypothesis Tournament (81 -> 55 -> 21 -> 13)

Pure research-only computational oncology, epigenetics, formal symbolic identifiability, and statistical design-floor screening. Contains zero clinical or therapeutic guidance.

## Files opened
- `sim/autoresearch_loop.py` (read-only fixed `PREPARE` convention with `HOLDOUT = 0.40`)
- `sim/ext_pr_check.py` (read-only mechanical PR form verification)
- `layers/L1_general_biology/manifest.json` through `layers/L6_prevention_early_detection/manifest.json` (`247` valid slot IDs)
- `results/ext_d15_f6_within_stratum_cbioportal.json`
- `results/ext_d16_cellgemma_exvivo_calibration.json`
- `results/ext_d23_roadmap_v2_post_verification.json`
- `results/ext_d28_orgagemma_known_answer_benchmarks.json`
- `results/ext_d30_10organ_adversarial_countertests.json`
- `<scratch>/cellgemma_kg_sentences.json` (`19881` grounded genes)

## Search record
- **Fixed `PREPARE` Contract**: `SEED = 20261203`, `dev_frac = 0.6`, `holdout_frac = 0.4` (Holdout strictly sealed in Stage A), `prepare_sha256 = 8a0b4d23085d7bbd4b8b1d738bfca457af643b7c40527b114e4ee22e6cea4b11`.
- **Live Grounding Anchors Loaded**: `19881` CellGemma KG genes, `247` L1–L6 manifest slots, `8` Anti-Roadmap dead ends (`DE-01`..`DE-08`), `4` DepMap pan-essential confounders (`DNMT1`, `GAPDH`, `MYC`, `UHRF1`), `D15` FGA elevated in `7`/10 strata (`APC` OR `0.8714` pooled vs `1.2334` MH), `D16` freeze-wall `max_abs_log_effect_g = 1.0`, `D28` `12/12` benchmarks, `D30` `n = 25775` MSK-MET samples (`10143` metastases, `10`/10 adversarial counter-tests).
- **Formal & Numerical Tooling**: SymPy `1.14.0`, Z3 `5.4.1`, NumPy `2.5.5`, SciPy `1.18.1`.

## Tournament Funnel Summary (`81 -> 55 -> 21 -> 13`)
- **Initial Registry**: `81` mechanistic hypotheses (`9` domains × `9` hypotheses).
- **Round 1 (`81 -> 55`)**: Pruned `26` hypotheses (`19` hard gate rejections across Anti-Roadmap `DE-01`..`DE-08`, ungrounded KG genes, invalid manifest slot, pan-essential leak, and `k > 2` overparameterization; `7` by R1 grounding rank cutoff).
- **Round 2 (`55 -> 21`)**: Pruned `34` hypotheses (`15` live formal rejections: `9` SymPy structural rank-deficiency failures with explicit non-empty nullspace and `6` Z3 `QF_NRA` `SAT` invariant counterexamples; `19` by Jacobian conditioning and grounding cutoff).
- **Round 3 (`21 -> 13`)**: Evaluated strictly on the `60%` Development split. Pruned `8` hypotheses (`1` hard numerical gate rejections on `FIM cond > 1e5`, `min_N > 1000`, or `profile_flat >= 0.60`; `7` by Dev sharpness rank cutoff).
- **Total Stage A Eliminations**: `68` pruned; **`13` survivors** spanning `7` biological domains and `9` organs advance cleanly to Stage B (`<scratch>/d33_payload/d33_survivors_13.json`).
- **Planted-Fault Integrity Verification**: **`6/6`** deliberate tournament-integrity faults caught programmatically (`PF-01_HoldoutLeak` through `PF-06_AdviceRegexInjection`).

### Top 13 Advancing Survivors (60% Development Split Metrics)
| Rank | Hyp ID | Domain | Organ | Model Family | SymPy Rank | Z3 | Dev FIM Cond | Dev min_N | Dev Asimov LR (N=300) | Dev Profile Flat | Sharpness |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `H46` | `D6_Germline_Ancestry_PGx` | Colon | `F_PGX_CLEARANCE_2P` | `2/2` | `UNSAT` | `2.547` | `16` | `153.7607` | `0.04` | `0.900135` |
| 2 | `H47` | `D6_Germline_Ancestry_PGx` | Blood_Marrow | `F_PGX_CLEARANCE_2P` | `2/2` | `UNSAT` | `2.658` | `18` | `131.9535` | `0.04` | `0.885587` |
| 3 | `H73` | `D9_Prevention_Interception_NS` | Colon | `F_HAZARD_INTERCEPT_2P` | `2/2` | `UNSAT` | `8.338` | `18` | `131.3885` | `0.08` | `0.854501` |
| 4 | `H75` | `D9_Prevention_Interception_NS` | Breast | `F_HAZARD_INTERCEPT_2P` | `2/2` | `UNSAT` | `8.265` | `26` | `93.6423` | `0.04` | `0.82511` |
| 5 | `H74` | `D9_Prevention_Interception_NS` | Liver | `F_HAZARD_INTERCEPT_2P` | `2/2` | `UNSAT` | `8.809` | `26` | `94.0383` | `0.04` | `0.824198` |
| 6 | `H37` | `D5_OrgaGemma_Spatial_Immune` | Pancreas | `F_SPATIAL_BARRIER_2P` | `2/2` | `UNSAT` | `48.928` | `17` | `142.2734` | `0.16` | `0.822602` |
| 7 | `H64` | `D8_Early_Detection_Biomarkers` | Colon | `F_CFDNA_DETECT_2P` | `2/2` | `UNSAT` | `41.158` | `19` | `125.0995` | `0.32` | `0.788911` |
| 8 | `H65` | `D8_Early_Detection_Biomarkers` | Pancreas | `F_CFDNA_DETECT_2P` | `2/2` | `UNSAT` | `49.219` | `26` | `92.5671` | `0.32` | `0.755341` |
| 9 | `H03` | `D1_Epigenetic_Chromatin` | Endometrium | `F_SPATIAL_BARRIER_2P` | `2/2` | `UNSAT` | `34.177` | `36` | `66.6205` | `0.16` | `0.747647` |
| 10 | `H38` | `D5_OrgaGemma_Spatial_Immune` | Skin_Melanoma | `F_MICHAELIS_BOUNDED` | `2/2` | `UNSAT` | `29.366` | `37` | `64.5275` | `0.16` | `0.746244` |
| 11 | `H01` | `D1_Epigenetic_Chromatin` | Lung | `F_MICHAELIS_BOUNDED` | `2/2` | `UNSAT` | `87.24` | `34` | `70.5453` | `0.24` | `0.730857` |
| 12 | `H28` | `D4_CIN_FGA_Metastasis` | Prostate | `F_SIMPSON_STRATIFIED_2P` | `2/2` | `UNSAT` | `11.153` | `44` | `53.6731` | `0.24` | `0.72792` |
| 13 | `H20` | `D3_Mutational_Clocks_Lifespan` | Breast | `F_MICHAELIS_BOUNDED` | `2/2` | `UNSAT` | `141.674` | `35` | `67.9862` | `0.24` | `0.721944` |

## Opposite findings
Every round intentionally surfaced and pruned mechanistic failures rather than inflating survivor counts (`68` total eliminations):
1. **Round 1 Empirical & Anti-Roadmap Rejections (`19` hard + `7` rank)**: Caught all embedded `DE-01`..`DE-08` dead ends, ungrounded gene symbols (`NICHEFAKE1`, `CHECKFAKE9`, `PERTURBFAKE7`), invalid slot `l4_nonexistent_magic_biomarker`, live `D16` pan-essential `GAPDH` leak (`H58`), and `k > 2` overparameterized cascades.
2. **Round 2 Live SymPy & Z3 Falsifications (`9` SymPy rank failures, `6` Z3 `SAT` counterexamples)**: Models with product (`t1*t2`), sum (`t1+t2`), ratio (`t1/(t1+t2*x)`), or shift (`t1/t2`) collinearity collapsed to exact SymPy rank `1/2`; linear subtraction hazards, quadratic PPV extrapolations, simplex-violating efficacy laws, and quadratic freeze-wall breaches were falsified by exact Z3 `SAT` numerical counterexamples.
3. **Round 3 Development-Split Numerical Falsifications (`1` numerical gate failures + `7` rank cutoffs)**:
   - `H33` (D4_CIN_FGA_Metastasis, Ovary): `PRUNED_R3_NUMERICAL` — `dev_fim_cond = 6.904`, `dev_min_n = 11980`, `dev_asimov_lr_n300 = 0.1965`, `dev_profile_flat = 1.0` (OVER_FLOOR_MIN_N(min_n=11980>1000); FLAT_PROFILE_LIKELIHOOD(flat=1.000>=0.60)).
   - `H29` (D4_CIN_FGA_Metastasis, Endometrium): `PRUNED_R3_RANK` — `dev_fim_cond = 20.749`, `dev_min_n = 41`, `dev_asimov_lr_n300 = 58.4591`, `dev_profile_flat = 0.32` (R3_SHARPNESS_CUTOFF(score=0.7154,min_n=41,cond=20.749)).
   - `H10` (D2_Clonal_Competition_Niche, Esophagus): `PRUNED_R3_RANK` — `dev_fim_cond = 134.081`, `dev_min_n = 34`, `dev_asimov_lr_n300 = 70.9773`, `dev_profile_flat = 0.44` (R3_SHARPNESS_CUTOFF(score=0.6967,min_n=34,cond=134.081)).
   - `H55` (D7_CellGemma_Perturb_Calib, Blood_Marrow): `PRUNED_R3_RANK` — `dev_fim_cond = 1163.718`, `dev_min_n = 42`, `dev_asimov_lr_n300 = 56.1632`, `dev_profile_flat = 0.4` (R3_SHARPNESS_CUTOFF(score=0.6583,min_n=42,cond=1163.718)).
   - `H30` (D4_CIN_FGA_Metastasis, Skin_Melanoma): `PRUNED_R3_RANK` — `dev_fim_cond = 7.333`, `dev_min_n = 82`, `dev_asimov_lr_n300 = 28.9655`, `dev_profile_flat = 0.32` (R3_SHARPNESS_CUTOFF(score=0.6442,min_n=82,cond=7.333)).
   - `H56` (D7_CellGemma_Perturb_Calib, Breast): `PRUNED_R3_RANK` — `dev_fim_cond = 412.038`, `dev_min_n = 57`, `dev_asimov_lr_n300 = 41.3931`, `dev_profile_flat = 0.32` (R3_SHARPNESS_CUTOFF(score=0.6405,min_n=57,cond=412.038)).
   - `H11` (D2_Clonal_Competition_Niche, Colon): `PRUNED_R3_RANK` — `dev_fim_cond = 42.961`, `dev_min_n = 100`, `dev_asimov_lr_n300 = 23.6829`, `dev_profile_flat = 0.28` (R3_SHARPNESS_CUTOFF(score=0.5957,min_n=100,cond=42.961)).
   - `H26` (D3_Mutational_Clocks_Lifespan, Ovary): `PRUNED_R3_RANK` — `dev_fim_cond = 29.535`, `dev_min_n = 191`, `dev_asimov_lr_n300 = 12.3702`, `dev_profile_flat = 0.32` (R3_SHARPNESS_CUTOFF(score=0.5079,min_n=191,cond=29.535)).

## Exploratory
- All `13` advancing hypotheses have one-way SHA-256 holdout commitments (`sealed_holdout_sha16`) recorded in `ext_d33_fibonacci_81_to_13.json` and `<scratch>/d33_payload/d33_survivors_13.json` for Stage B (`13 -> 5 -> 2 -> 1`) sealed holdout and permuted-null validation.
- Stage A never unseals or evaluates the `40%` Holdout split; all FIM condition numbers, Asimov LRs, `min_N` floors, and profile-flatness estimates reported here are strictly `60%` Development-split metrics and remain exploratory until Stage B out-of-sample verification.

## Corrections after review (2026-12-03)

Checked by the main session at source; nothing here is a verdict.
- Funnel recounted from the ledger PSV (81 rows, 12 fields each): R1 pruned 26 (19 hard + 7 rank), R2 pruned 34 (15 formal of which 9 have SymPy rank below 2, plus 19 rank cutoff), R3 pruned 8 (1 numerical + 7 rank), 13 advance; total 68 pruned. All match the facts.
- D15 constants cited (APC OR 0.8714 pooled, 1.2334 Mantel-Haenszel, n = 25,775) are present in the merged D15 JSON; `sim/autoresearch_loop.py` exists on `main`.
- Scope: the 81 hypotheses were generated by the writer and include planted dead ends and fake gene symbols used as controls. The hard gates and rank cutoffs (FIM cond, min_N, profile flatness, sharpness) are the writer's own thresholds. The 'Z3 UNSAT' items are bound or monotonicity statements about the writer's model forms. Survivors are screening output, not findings, and say nothing about real tumours.
- Not reproduced: the SymPy, Z3 and Development-split metrics (the scripts and the survivors payload live in the writer's scratch, not in this branch), the 6/6 planted faults, and the sealed-holdout hashes. The JSON status token 'PROVED_UNSAT' was renamed 'Z3_UNSAT_WRITER_REPORTED'. Stage B (holdout) is not run.

