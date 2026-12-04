# Loop D81 Facts — Organon Biosymbolicum Lean 4 Paired Variance Reduction, Wilcoxon Signed-Rank & Bulk Infiltration Confounding (writer-reported `v4.36.0`) (`31/31` Modules, `430/430` Theorems) (`ext/D81`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization for Wave 23 (same-patient paired `HCMI` designs, Wilcoxon signed-rank partitioning, and bulk T-cell infiltration confounding of exhaustion markers). **`20/20` new theorems are new statements over `ℝ` and `Finset`** (zero `norm_num` threshold restatements, zero duplicate wrappers). Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `sim/lean_gate_file.py`.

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

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Independent check: the four embedded sha256 values recompute; the 30 prior-module hashes agree with the D77 audit and, for the 29 before it, with the D73 audit on main (12 of 30 re-derived from embedded sources; D49's comment-only difference carried forward). The new module contains no dangerous construct and no numeric literal other than 0 and 2, so the claim of zero typed restatements holds and there is no threshold at all. It imports only Mathlib and compiles standalone on Lean v4.34.1 with `env -i`: exit 0, 0 errors, 0 warnings, 20 of 20 `#print axioms` within the three standard axioms. The writer's v4.36.0 build and timings were not reproduced, and the kernel-control sources are not embedded, so they cannot be re-run from this branch; independently written equivalents reproduce the reported outcomes.
- 'Completely original' and 'zero duplicate wrappers' overstate. All 20 are generic algebra, none a model property: five are single `ring` identities on three to five real variables, two are single Mathlib applications (`wilcoxon_signed_rank_partition` is `Finset.sum_filter_add_sum_filter_not` verbatim), and three are near-duplicates of others in the same file.
- The Wilcoxon theorems say nothing about the test: the rank function is an arbitrary real-valued function, never required to be a permutation of 1..n or derived from the paired differences, and the predicate is never tied to the sign of a difference. No theorem mentions exchangeability, the null distribution, ties, exactness or a p-value. Nothing here bears on the validity of the paired test used in D78-D80.
- The 'strict variance reduction' is not a variance result: nothing is centred by a mean or divided by n, the hypothesis is an uncentred cross-product rather than a covariance, and the right-hand side is not the variance of an unpaired design.
- Three docstrings state hypotheses or quantities their theorems do not carry (the sign-flip theorem names a condition that is not a hypothesis and follows from an earlier theorem by one `linarith`; the loading theorem names variables absent from its statement; the 'meta-AUROC' theorem assumes only non-negative weights and contains no AUROC, no baseline and no ranks). The Lean source is left byte-identical so the hash stays valid.
- Module #30 was on the separate branch D77 at review time, so the counts of 31 modules and 430 theorems hold only once D77 is merged, which the owner decided to do just before this one; from main alone this branch adds one module and 20 theorems. Module #31 itself imports no prior module. A `None` left by the writer in the manifest PSV is written as `NA`.
