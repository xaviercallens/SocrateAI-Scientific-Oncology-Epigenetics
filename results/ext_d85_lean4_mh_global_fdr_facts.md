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
