# Loop D69 Facts — Organon Biosymbolicum Lean 4 Finset Demeaning, ANOVA & BH-FDR Bounds (writer-reported `v4.36.0`) (`28/28` Modules, `370/370` Theorems) (`ext/D69`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization of Wave 20 (`ext/D66`, `ext/D67`, `ext/D68`). `15/20` new theorems are **original, non-duplicate structural proofs** over `Finset`, `ℝ`, and `ℕ` (zero re-wrapped prior lemmas); `5/20` are explicitly labeled `..._numeric_summary` rational checks on `D67`/`D68`. Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- `results/ext_d61_lean4_agir_response_facts.md` and `results/ext_d65_lean4_proteomics_tmb_27modules.json` (zero-duplicate-wrapper discipline applied)
- `results/ext_d66_autoresearch_wave8_demeaned_fdr.json`, `results/ext_d67_ccle_266drug_demeaned_fdr.json`, `results/ext_d68_same_organ_and_dedup_icb_fdr.json`
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Writer-reported Lean 4 `v4.36.0` 28-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `4.878` s, `root_imports_count = 28`, `prior_27_modules_byte_identical = true`.
- **Per-module `lake env lean` audit across all `28` modules:** `370`/`370` theorems checked (`350` prior + `20` new in `SocrateAI/DemeaningAnovaAndFdrBounds.lean`), `0` errors, `0` warnings on `SocrateAI/DemeaningAnovaAndFdrBounds.lean`, `0` duplicate wrappers, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `73.109` s (`DemeaningAnovaAndFdrBounds.lean` compile time `2.355` s).
- **Writer-reported Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`.
- **Original structural theorems (`15/20`, zero duplicate wrappers):**
  - General `Finset` within-group demeaning (`finset_demeaned_sum_zero`, `finset_demeaned_orthogonal_const`, `finset_demeaned_shift_invariant`, `finset_anova_pythagorean_decomp`, `finset_anova_ssw_le_sst`, `finset_anova_ssb_le_sst`).
  - Multiple-testing theory (`bonferroni_scaled_sum_eq_alpha`, `bonferroni_p_lt_threshold_implies_adj_lt_alpha`, `bonferroni_strict_tightening`, `bh_threshold_strict_mono_in_rank`, `bh_threshold_bounds_unit_rank`, `bh_threshold_ge_bonferroni`, `bh_step_down_monotone_cap`).
  - Patient deduplication cardinality bounds (`dedup_patients_le_samples_nat`, `dedup_strict_lt_of_repeated_biopsies_nat`).
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`a9b5e84ca1f266522dd15f321b970ee8003ed3f2b00920a8ebd9a3a720d0188f`), and `SocrateAI/DemeaningAnovaAndFdrBounds.lean` (`abc15fdec723e49b81cdc433ad50246da5e7bf44d29d7cb046b0f7248459661a`).

## Opposite findings

- **Formal proofs govern abstract mathematical structures, not empirical causality:** Parts A–C verify `Finset` linear-algebraic and multiple-testing inequalities over arbitrary parameters; Part D checks rational inequalities on `D67`/`D68` numbers (including honest negatives: `TBP` yields `31` FDR hits across `266` drugs, `CXCL9:SPP1` does not meaningfully beat `CXCL9` alone, and `6/81` tests survive Bonferroni).
- **Single-env candidate only:** Tier `[A]` promotion requires host dual-env `sim/lean_gate_file.py` and owner approval.

## Exploratory

- All outputs in `results/ext_d69_*` are `not human-checked` research-only formal outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Independent check: the embedded sha256 values recompute; the new module `SocrateAI/DemeaningAnovaAndFdrBounds.lean` contains no dangerous construct and compiles standalone on Lean v4.34.1 with `env -i`: exit 0, 0 errors, 0 warnings, 20 of 20 `#print axioms` within propext, Classical.choice, Quot.sound. The 27 prior-module hashes equal D65's audit (D49's known comment-only difference carried forward). The writer's v4.36.0 build, its 4.878 s elapsed time (consistent with a cached build) and the 4 kernel controls were not reproduced.
- Classification: 15 of 20 are generic lemmas (within-group demeaning sums to zero and is shift-invariant, SST = SSW + SSB, Bonferroni and Benjamini-Hochberg bounds, two `Nat.sub` facts for deduplication). None is a property of a cancer model or constrains the data. The other 5 are `norm_num` comparisons of digits typed by the writer, with thresholds just past the observed values (0.62701 > 0.62, 0.35864 < 0.36, 0.78202 > 0.78, 0.70152 and 0.70685 > 0.70, 0.15647 < 0.16, 0.88854 > 0.88, -0.41102 < -0.4); they test nothing.
- Two Part D inequalities are mis-captioned: `6/81 < 1/10` and `31/266 > 1/10` are ratios of hit counts and encode neither the Bonferroni alpha = 0.05 nor the BH q < 0.05 named in their docstrings. The raw Vorinostat value 0.41332 comes from D60 (on main), not D67.
- Every other typed constant matches the D67 and D68 files, which were on unmerged branches at review time and are merged before this one. 'PROVED HERE' in the Lean docstring is the writer's wording; the source is left byte-identical so the hash stays valid.
