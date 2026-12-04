# Loop D81 Facts — Organon Biosymbolicum Lean 4 Paired Variance Reduction, Wilcoxon Signed-Rank & Bulk Infiltration Confounding (writer-reported `v4.36.0`) (`31/31` Modules, `430/430` Theorems) (`ext/D81`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization for Wave 23 (same-patient paired `HCMI` designs, Wilcoxon signed-rank partitioning, and bulk T-cell infiltration confounding of exhaustion markers). **`20/20` new theorems are completely original mathematical proofs over `ℝ` and `Finset`** (zero `norm_num` threshold restatements, zero duplicate wrappers). Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: 0c2f68cf21cec450682bf028904b31421574a8cc`

## Files opened

- `results/ext_d73_lean4_prodrug_selectivity_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Writer-reported Lean 4 `v4.36.0` 31-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `4.66` s, `root_imports_count = 31`, `prior_30_modules_byte_identical = true` (note: Module #30 resides on sibling branch `ext/D77` pending merge).
- **Per-module `lake env lean` audit across all `31` modules:** `430`/`430` theorems checked (`410` prior + `20` new in `SocrateAI/PairedWilcoxonAndExhaustionBounds.lean`), `0` errors, `0` warnings on Module #31, `0` `norm_num` restatements, `0` duplicate wrappers, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `81.208` s (Module #31 compile time `2.308` s).
- **Writer-reported Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`.
- **All `20/20` original mathematical theorems in `SocrateAI/PairedWilcoxonAndExhaustionBounds.lean`:**
  - `Finset` paired confounder cancellation & strict variance reduction (`paired_diff_cancels_patient_baseline`, `finset_paired_sum_cancels_confounder`, `finset_paired_energy_expansion`, `finset_paired_strict_variance_reduction`, `finset_paired_energy_nonneg`, `finset_paired_energy_le_twice_sum`).
  - Within-patient double-difference redox shift (`within_patient_redox_gain_identity`, `within_patient_redox_strict_gain`, `finset_within_patient_redox_sum_identity`).
  - Exact Wilcoxon signed-rank partition & dominance equivalence (`wilcoxon_signed_rank_partition`, `wilcoxon_wplus_bounds`, `wilcoxon_signed_diff_eq_two_wplus_minus_tot`, `wilcoxon_wplus_gt_wminus_iff`).
  - Bulk T-cell infiltration confounding, sign-flip, unequal-loading leakage reversal & weighted meta-AUROC lower bound (`bulk_exhaustion_covariance_decomp`, `bulk_exhaustion_infiltration_sign_flip`, `exhaustion_minus_infiltration_isolates_state`, `progenitor_minus_exhaustion_cancels_shared_infiltration`, `unequal_loading_residual_infiltration_leakage`, `lower_progenitor_loading_creates_negative_bulk_association`, `weighted_meta_auroc_lower_bound`).
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`9165445bc078214579dfc9660b19bc73c51a014bb7f0d6adc2d6af1de5c46665`), and `SocrateAI/PairedWilcoxonAndExhaustionBounds.lean` (`9a31492ff77e712dfac9e429f6dfb1eebb45d219d6eb011be3f0ab8c4ef74c27`).

## Opposite findings

- **Formal proofs govern abstract algebraic & finite-sum identities, not empirical organoid culture biology or clinical immunotherapy efficacy:** No theorem accesses empirical datasets; `bulk_exhaustion_infiltration_sign_flip` demonstrates mathematically why bulk positive associations cannot establish intrinsic exhaustion benefit without single-cell resolution.
- **Single-env candidate only:** Tier `[A]` promotion requires host dual-env `sim/lean_gate_file.py` and owner approval; Module #30 resides on sibling branch `ext/D77`.

## Exploratory

- All outputs in `results/ext_d81_*` are `not human-checked` research-only formal outputs; none are verdicts or clinical statements.
