# Stage C Facts — Lean 4 `v4.36.0` Verification & Frozen Pre-Registration of Fibonacci TOP 3 Winners (`ext/D35`)

> **Status:** `not human-checked` — autonomous Karpathy-Autoresearch Stage C deliverable (formal Lean 4 `v4.36.0` kernel verification + frozen SHA-256 pre-registration specifications). Research-only hypothesis generation; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 77064b5bc356069fecdb06151fc193c939d22b6e`

## Files opened

- `results/ext_d31_lean4_genomics_library.json` (on `main` @ `77064b5`, baseline SHA-256s for all `18` prior `SocrateAI` Lean 4 modules)
- `results/ext_d33_fibonacci_81_to_13.json` (on `ext/D33`, Stage A `PREPARE` contract `prepare_sha256 = 8a0b4d23085d7bbd4b8b1d738bfca457af643b7c40527b114e4ee22e6cea4b11`)
- `results/ext_d34_fibonacci_13_to_top3.json` (on `ext/D34`, Stage B `stage_b_contract_sha256 = 07853caad00e0fb2fa964a4c00792e4366c3165259002aed4dd145714a46b816` and locked `0.4` holdout scoreboard)
- `sim/ext_pr_check.py` (PR hygiene and scope checker)
- `sim/check_ledger.py` (ledger integrity checker)
- `sim/lean_gate_file.py` (host dual-env `ENV_A`/`ENV_B` Lean Tier `[A]` promotion protocol)

## Search record

- **Real Lean 4 `v4.36.0` composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `1.826` s, `19`/`19` modules (`root_imports_count = 19`), `prior_18_modules_byte_identical = true`.
- **Per-module `lake env lean` audit across all `19` modules:** `194`/`194` theorems checked (`172` prior + `22` new in `SocrateAI/FibonacciTop3.lean`), `0` errors, `0` warnings on `SocrateAI/FibonacciTop3.lean`, `0` `sorryAx`, all `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `46.888` s (`SocrateAI/FibonacciTop3.lean` compile time `3.227` s).
- **Real Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl` (`rc = 0`), `N1_sorry` (`sorryAx` caught), `N2_custom_axiom` (`nc_bad` caught), `N3_false_rfl` (`rc = 1` rejected by kernel).
- **Composable cross-module Lean 4 proofs verified in `SocrateAI/FibonacciTop3.lean` (`6c4daee126b31a44cb7cd715ecdc4f79c27a19c37ce2db322f4bfc9fc8311fe4`):**
  - `H73` (`6` theorems): positivity, baseline boundary, attenuation bound, strict antitonicity in `u`, two-point global identifiability, and direct composition with `SocrateAI.UnifiedOncologyBridge.multiScaleHazard_pos`.
  - `H47` (`7` theorems): wild-type/homozygous boundaries, strict positivity and exact `[t1 * t2, t1]` envelope on `[0, 2]`, strict antitonicity in `g`, two-point identifiability, and direct composition with `SocrateAI.GeneticsAncestryPGx.carrier_freq_pos` and `nudt15_eas_vs_nfe_ratio_gt_34`.
  - `H64` (`5` theorems): zero-shedding FPR floor, exact `[t2, 1]` unit-interval envelope, strict monotonicity in `x` and `t1`, and two-point identifiability.
  - Exact rational tournament & holdout guards over `Q` (`4` theorems): `0.899189 > 0.870163 > 0.839551 > 0.825112`, and all three locked holdout OOS LRs (`224.3757`, `235.8319`, `179.8743`) strictly exceeding `20 * 8.4398` (`q99_null`).
- **Frozen SHA-256 pre-registration protocols generated (`3`):**
  - `PREREG-FIB-TOP1-H73`: `c4f0135cca365c247bb9c6578e517d7898865b78a405407723ad8b5ba808fc5d`
  - `PREREG-FIB-TOP2-H47`: `4695442c29259f7ca06058d4193d2eeb8b9be03ae65196793603f2e751d4f2de`
  - `PREREG-FIB-TOP3-H64`: `db465262702467cc0cfa88dea65ab7a3565dfbd84d88ba9702d405ffc608a545`
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`7481403356a61bb5ebe97b2ead7c236fdc9742fd5649de02ead1dc9d083d0919`), and `SocrateAI/FibonacciTop3.lean` (`6c4daee126b31a44cb7cd715ecdc4f79c27a19c37ce2db322f4bfc9fc8311fe4`).

## Opposite findings

- **Formal proofs certify algebraic/order properties, NOT biological truth:** Lean 4 kernel compilation proves mathematical identifiability, monotonicity, and boundedness of `H73`, `H47`, and `H64`, and does NOT validate biological causality, empirical cohort transportability, or clinical utility.
- **Single-env vs dual-env Tier `[A]` gate:** All `19` modules are writer-reported compiled on a single Lean `v4.36.0` environment. Per repository governance, promotion to Tier `[A]` requires the owner's decision after running dual-env `ENV_A`/`ENV_B` verification via `sim/lean_gate_file.py`.
- **Synthetic holdout vs real external wet-lab / clinical cohorts:** Even with the locked `0.4` holdout and `200`-world permuted-null control (`q99 = 8.4398`, `0.22` naive FPR), Stage A/B numerical scores come from synthetic parametric worlds anchored to public summary stats (`25775` MSK-MET samples, `gnomAD`, `DepMap`); genuine external validation requires testing the `3` frozen pre-registrations on independent public datasets.
- **Two honorable mentions did not make TOP 3:** `H38` (`Skin_Melanoma`, OOS LR `140.3607`, `Calib Bias L2 = 0.26441`, `Composite = 0.825112`) and `H28` (`Prostate`, OOS LR `138.8565`, `Calib Bias L2 = 0.30157`, `Composite = 0.805265`) cleared holdout LR easily but had materially larger calibration drift than the TOP 3 (`0.01256` to `0.06223`).
- **Stage A Ovarian null ceiling preserved:** `H33` (`Ovarian`, `min_N = 11980`) remained pruned in Round 3 and was never rescued.

## Exploratory

- All deliverables in this branch (`results/ext_d35_fibonacci_top3_lean4_and_prereg.json`, `results/ext_d35_fibonacci_top3_summary.psv`, `results/ext_d35_fibonacci_top3_prereg.md`, `results/ext_d35_fibonacci_top3_facts.md`) are `not human-checked` research-only outputs.
- Next autonomous step (after owner review & merge of `ext/D33`, `ext/D34`, `ext/D35`): execute the `3` frozen SHA-256 pre-registrations (`PREREG-FIB-TOP1-H73`, `PREREG-FIB-TOP2-H47`, `PREREG-FIB-TOP3-H64`) against independent public non-NHANES cohorts and run host dual-env `sim/lean_gate_file.py` on `SocrateAI/FibonacciTop3.lean`.
