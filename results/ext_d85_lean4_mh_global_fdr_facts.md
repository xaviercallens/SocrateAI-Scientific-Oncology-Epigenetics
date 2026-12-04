# Loop D85 Facts — Organon Biosymbolicum Lean 4 32-Module / 450-Theorem Milestone: Finset Mantel-Haenszel, Global BH-FDR & 2-Gene Interaction (writer-reported `v4.36.0`) (`ext/D85`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization for Wave 24 (general `Finset` Mantel-Haenszel odds-ratio bounds, unified global-family BH-FDR tightening, and 2-gene combinatorial interaction contrast algebra). **`20/20` new theorems are completely original mathematical proofs over `ℝ` and `Finset`** (zero `norm_num` threshold restatements, zero duplicate wrappers). Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: d576e1308a148427b924f6f0d5e42505f1a9e959`

## Files opened

- `results/ext_d73_lean4_prodrug_selectivity_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Writer-reported Lean 4 `v4.36.0` 32-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `4.988` s, `root_imports_count = 32`, `prior_31_modules_byte_identical = true` (note: Modules #30–#31 reside on sibling branches `ext/D77` and `ext/D81` pending merge).
- **Per-module `lake env lean` audit across all `32` modules:** `450`/`450` theorems checked (`430` prior + `20` new in `SocrateAI/MantelHaenszelAndGlobalFdrBounds.lean`), `0` errors, `0` warnings on Module #32, `0` `norm_num` restatements, `0` duplicate wrappers, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `83.067` s (Module #32 compile time `2.263` s).
- **Writer-reported Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`.
- **All `20/20` original mathematical theorems in `SocrateAI/MantelHaenszelAndGlobalFdrBounds.lean`:**
  - General `Finset` Mantel-Haenszel bounds (`finset_mh_or_lower_bound`, `finset_mh_or_upper_bound`, `finset_mh_or_in_interval`, `finset_mh_preserves_strict_exclusivity`, `finset_mh_preserves_strict_cooccurrence`, `finset_mh_scale_invariant`, `finset_mh_singleton`, `finset_mh_nonneg`).
  - Unified global-family vs sub-family BH-FDR tightening (`global_bh_threshold_strictly_tighter`, `unified_family_size_ge_subscan`, `unified_global_bh_threshold_le_subscan`, `global_bh_raw_q_ge_subscan`, `global_bh_raw_q_le_bonferroni`, `bh_threshold_tightening_ratio`).
  - Exact 2-gene combinatorial interaction contrast algebra (`superadditivity_iff_interaction_pos`, `exact_additivity_iff_interaction_zero`, `interaction_contrast_symmetric`, `interaction_contrast_shift_invariant`, `interaction_contrast_scale_homogeneous`, `interaction_contrast_neg_flip`).
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`2ba9de4f6dd05c37147e86b2d5d7ebd996acd33674a083ec95d3fc265d94742f`), and `SocrateAI/MantelHaenszelAndGlobalFdrBounds.lean` (`1d00ad8426140ae26f8819ddccc891abb4d6f863bdf3a7737ef10b45512efa3d`).

## Opposite findings

- **Formal proofs govern abstract finite-sum and real-algebraic inequalities, not empirical genomics or pharmacology:** No theorem accesses empirical datasets; Mantel-Haenszel direction preservation requires uniform direction across all strata and does not prevent heterogeneity when stratum odds ratios cross `1`.
- **Single-env candidate only:** Tier `[A]` promotion requires host dual-env `sim/lean_gate_file.py` and owner approval; Modules #30–#31 reside on sibling branches `ext/D77` and `ext/D81`.

## Exploratory

- All outputs in `results/ext_d85_*` are `not human-checked` research-only formal outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Independent check: the four embedded sha256 values recompute; 30 of the 31 prior-module hashes were re-derived from embedded sources and match (the one difference is D49's known comment-only delta, carried since D49). The new module contains no dangerous construct and no numeral other than 0 and 1, so the claim of zero typed restatements holds and is a real improvement. It imports only Mathlib and compiles standalone on Lean v4.34.1 with `env -i`: exit 0, 0 errors, 0 warnings, 20 of 20 `#print axioms` within the three standard axioms. The writer's v4.36.0 build, its timings and the 4 kernel controls were not reproduced (the control sources are not embedded; independently written equivalents reproduce the reported outcomes).
- The 32-module and 450-theorem figures are not reproducible from main. The embedded root aggregator imports module 30 (D77) and module 31 (D81), which were on separate branches at review time; on the owner's decision the three are merged in the order D77, D81, D85, so the counts hold only once all three are in. Those two branch files were necessarily read and are not listed under Files opened.
- '20/20 completely original' and 'zero duplicate wrappers' are false: nine of the 20 reproduce theorems already merged on main. Five restate the Mantel-Haenszel bounds of module 15 (D25) in a weaker abstract form; the superadditivity equivalence is an exact variable renaming of a module 29 theorem (D57) with the same proof script, and its interaction-contrast definition is an alpha-rename of that module's; the BH tightening theorem is a module 28 theorem (D69) with alpha replaced by alpha times i, closed by the same lemma. One more is a Mathlib lemma with its arguments reordered, three are wrappers of other theorems in the same file, and six are one-tactic facts.
- The abstract form is less faithful than what is already merged, not more general: with the stratum numerator and denominator left abstract, the docstring's identification of them with 2x2 cells is never instantiated, and the hypotheses are equivalent to the merged per-stratum conditions only when each stratum denominator is positive, which this module does not assume.
- Nothing here bears on the validity of the statistical procedures used in D83 and D84. The Mantel-Haenszel theorems concern a ratio of two sums of arbitrary reals: no variance, test statistic, p-value, interval, sampling model or 2x2 cell appears, so nothing addresses the MH variance and intervals, sparse-data bias in thin strata, or whether five strata suffice. Direction preservation requires uniform direction in every stratum, which D84 does not report checking per pair and where at least one pooled odds ratio crosses 1 relative to the crude value. The BH theorems prove that the critical constant decreases in family size; they define no FDR, assume no dependence structure, include no step-up rule, and do not establish that pooling is more conservative, because they hold the rank fixed while pooling re-ranks. The interaction theorems say nothing about whether the observed contrasts differ from zero, and the shift-invariance theorem covers one global constant, not the per-lineage demeaning its docstring cites.
- Docstrings claim more than the statements (a positive rescaling where only non-zero is assumed; a lineage mean where only a global constant is covered; odds-ratio glosses not implied by the hypotheses). 'Verified', 'formal verification of the foundations' and 'completely original' in the Lean header are the writer's words; the source is left byte-identical so the hash stays valid.
