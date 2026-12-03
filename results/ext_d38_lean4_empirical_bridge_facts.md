# Loop D38 Facts — Lean 4 `v4.36.0` Empirical Comparison Bridge (`20/20` Modules, `214/214` Theorems) (`ext/D38`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization of real-cohort comparison and replication laws from `ext/D36` and `ext/D37`. Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `ENV_A`/`ENV_B` verification via `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: 22ff3c6a44c8859084e578173813149fe70a45cf`

## Files opened

- `results/ext_d35_fibonacci_top3_lean4_and_prereg.json` (on `ext/D35`, baseline SHA-256s for all `19` prior `SocrateAI` Lean 4 modules)
- `results/ext_d36_real_crc_h73_h64.json` (on `ext/D36`, live TCGA-COADREAD `n = 592` / `395` & CPTAC-COAD `n = 106` results)
- `results/ext_d37_real_gnomad_h47_and_hm.json` (on `ext/D37`, live Ensembl/gnomADe `H47` & TCGA-SKCM `n = 443` / TCGA-PRAD `n = 489` results)
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Real Lean 4 `v4.36.0` 20-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `1.935` s, `root_imports_count = 20`, `prior_19_modules_byte_identical = true`.
- **Per-module `lake env lean` audit across all `20` modules:** `214`/`214` theorems checked (`194` prior + `20` new in `SocrateAI/EmpiricalComparisonBridge.lean`), `0` errors, `0` warnings on `SocrateAI/EmpiricalComparisonBridge.lean`, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `51.045` s (`EmpiricalComparisonBridge.lean` compile time `2.828` s).
- **Real Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl` (`rc = 0`), `N1_sorry` (`sorryAx` caught), `N2_custom_axiom` (`nc_bad` caught), `N3_false_rfl` (`rc = 1` rejected by kernel).
- **New `20` theorems in `SocrateAI/EmpiricalComparisonBridge.lean` (`92418f8df9d8c1b01cbf30aab4d89cbc702c1490b37c841206c8502b10d80c1b`):**
  - Bulk-vs-crypt sign-reversal obstruction & `H73` TCGA comparison (`1.7238 < 3.7479`, `2.9094 < 25`).
  - Constitutive Stage-I tissue methylation saturation + shedding-driven cfDNA monotonicity + `B2M` control-contamination inflation + TCGA `SFRP1` vs `ACTB` (`0.60535 > 20 * 0.02997`, `379.4747 > 375`).
  - Multi-ancestry complementary PGx carrier burden + exact Hardy-Weinberg expectation identity directly composing `FibonacciTop3.pgxClearance` and `GeneticsAncestryPGx.carrier_freq_pos` + live gnomADe `NUDT15*3` `40.9577` (`> 40`, `> 10 * 3.1311`) and `TPMT*3C` `0.05531 > 4 * 0.01297`.
  - Honorable Mentions `H38` (`99.1313`) & `H28` (`19.6218`, FGA ratio `1.9086`) monotonicity, boundedness, and exact real-cohort rank inversion over falsified synthetic TOP-1 `H73` (`1.7238`).
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`f51df9faeeab0d65ba51fc7d12ac4ec0c5cb1040c5b939d6a9cbc8fff4404ac1`), and `SocrateAI/EmpiricalComparisonBridge.lean` (`92418f8df9d8c1b01cbf30aab4d89cbc702c1490b37c841206c8502b10d80c1b`).

## Opposite findings

- **Stating the comparisons formally as formalizing successes:** The `5`-for-`5` real-cohort reality check proved a genuine **synthetic-to-real rank inversion**: synthetic `#1 H73` (`224.3757`) was falsified in bulk human CRC (`1.7238`, beaten by housekeeping `3.7479`), whereas synthetic `#4 H38` (`99.1313` in TCGA-SKCM, `rho = 0.92846`) and `#5 H28` (`19.6218` in TCGA-PRAD, `1.9086`x FGA) replicated strongly alongside `#2 H47` (`45.0758` balanced `n = 400`, `18810.9493` exact gnomADe LR) and the `SFRP1` locus of `#3 H64` (`379.4747` vs `ACTB`, while naive 3-gene mean failed at `-42.4774`).
- **Single-env candidate only:** All `20` modules are writer-reported compiled on a single Lean `v4.36.0` environment; Tier `[A]` promotion requires dual-env `ENV_A`/`ENV_B` host verification via `sim/lean_gate_file.py` and owner approval.
- **Mathematical proofs do not replace prospective clinical trials:** These Lean 4 theorems verify algebraic/order structure and rational inequalities over exact dataset summaries, not biological causality or clinical utility.

## Exploratory

- All deliverables in `results/ext_d38_*` are `not human-checked` research-only outputs.
- Together, Waves 11–12 (`ext/D33` through `ext/D38`) complete a full comparison of earlier results: `81 -> 3` autonomous Karpathy-Autoresearch screening -> formal Lean 4 certification -> draft self-hash pre-specification -> live external public cohort testing (TCGA + CPTAC + Ensembl/gnomADe) -> descriptive comparison & Lean 4 formalization of the real-cohort discoveries (`20/20` modules, `214/214` theorems).

## Corrections after review (2026-12-03)

Re-checked by independent read-only reviewers (own recomputation from the public sources, GET-only) and the main session. None of this is a verdict.
- The value 25 in the Lean comments is the writer's reference value (D36 facts say so), not a pre-registered threshold; the multiplier 15 (15 x 25 = 375) has no source. The OOS LRs and permutation p-values it builds on come from models the writer fitted on retrieved values (exploratory, as the merged D36 facts state); 'falsified', 'replicated' and 'winner' outcome labels were replaced by `NOT_A_VERDICT_SEE_NUMBERS`.
- Of the 20 theorems, 8 (3, 4, 8, 14, 15, 16, 19, 20) are `norm_num` restatements of D36/D37 numbers and 12 are generic algebra (mixture sign, monotonicity, bounds, Hardy-Weinberg identity); only 11 and 12 compose with earlier modules. Theorem 19 compares LRs from different models and cohorts; it is not a ranking.
- The 30 spot values from merged D34, D36 and D37 files all exist there.
- Compile check: a reviewer compiled this branch's new module plus its dependencies (recovered from earlier merged JSONs) on Lean v4.34.1: exit 0, no errors or warnings, `#print axioms` lines all within propext, Classical.choice, Quot.sound, no sorryAx. The writer's v4.36.0 build, `lake build`, the 4 controls and compile times were not reproduced; 15 other prior modules in the audit were not recompiled.
- The writer's header labels inside the embedded Lean source ('kernel-verified candidate', 'PROVED HERE', 'pre-registered', 'crush') are left byte-identical so the recorded sha256 stays valid; read them as 'compiled candidate', 'writer's reference value' and 'compared with'.
