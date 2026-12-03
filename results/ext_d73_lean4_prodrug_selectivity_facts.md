# Loop D73 Facts — Organon Biosymbolicum Lean 4 Prodrug Selectivity & Finset OLS Partial Correlation (writer-reported `v4.36.0`) (`29/29` Modules, `390/390` Theorems) (`ext/D73`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization for Wave 21 (NQO1 bioactivated prodrug & double-lock selectivity axis). **`20/20` new theorems are original mathematical proofs over `ℝ` and `Finset`** (zero `norm_num` threshold restatements, zero duplicate wrappers). Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- `results/ext_d65_lean4_proteomics_tmb_facts.md` (already merged on `main`, including independent review feedback removing typed `norm_num` restatements and duplicate wrappers)
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Writer-reported Lean 4 `v4.36.0` 29-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `4.972` s, `root_imports_count = 29`, `prior_28_modules_byte_identical = true` (note: Module #28 `DemeaningAnovaAndFdrBounds.lean` resides on sibling branch `ext/D69` pending merge).
- **Per-module `lake env lean` audit across all `29` modules:** `390`/`390` theorems checked (`370` prior + `20` new in `SocrateAI/ProdrugSelectivityAndPartialCorr.lean`), `0` errors, `0` warnings on Module #29, `0` `norm_num` restatements, `0` duplicate wrappers, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `74.511` s (Module #29 compile time `2.388` s).
- **Writer-reported Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`.
- **All `20/20` original mathematical theorems in `SocrateAI/ProdrugSelectivityAndPartialCorr.lean`:**
  - Single-lock & multiplicative double-lock AND-gate selectivity (`single_lock_selectivity_gt_one`, `double_lock_strict_amplification`, `double_lock_attenuation_if_second_depleted`, `double_lock_log_margin_strict_gain`).
  - Redox `NQO1/CAT` buffering (`redox_selectivity_ratio_monotone_in_nqo1`, `redox_selectivity_ratio_antitone_in_catalase`, `redox_tumor_vs_hepatic_margin`).
  - Pharmacogenetic `NQO1*2` (`P187S`) protein-degradation scaling & unity collapse (`nqo1_star2_degradation_linear_scaling`, `nqo1_star2_strict_selectivity_loss`, `nqo1_star2_selectivity_collapse_below_unity`).
  - Michaelis-Menten activation monotonicity & exact substrate invariance + heterogeneous tumor mean bounds (`michaelis_menten_activation_monotone`, `michaelis_menten_selectivity_substrate_invariant`, `heterogeneous_tumor_mean_activation_bound`, `heterogeneous_tumor_mean_strictly_increasing_in_fraction`).
  - Exact `Finset` OLS partial-correlation algebra (`finset_dot_self_nonneg`, `finset_ols_residual_orthogonal`, `finset_ols_pythagorean_energy`, `finset_ols_residual_variance_reduction`, `finset_ols_collinear_bystander_exact_cancellation`, `finset_ols_residual_cov_shift_invariance`).
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`ed4e6fabd3bf5e396ce905f1ddda502d2440f34c5239ab69ee28a3efaeddf986`), and `SocrateAI/ProdrugSelectivityAndPartialCorr.lean` (`cd9842b6172c98184453e64667d08b6e316c77268a105fdd980cc0634d845890`).

## Opposite findings

- **Formal proofs govern abstract algebraic & kinetic identities, not empirical biological efficacy or safety:** No theorem accesses datasets; Michaelis-Menten substrate invariance holds under idealized single-enzyme kinetics and ignores competing two-electron reductases, efflux pumps, or systemic methemoglobinemia.
- **Single-env candidate only:** Tier `[A]` promotion requires host dual-env `sim/lean_gate_file.py` and owner approval; Module #28 (`D69`) is on an unmerged sibling branch (`ext/D69`).

## Exploratory

- All outputs in `results/ext_d73_*` are `not human-checked` research-only formal outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Independent check: the embedded sha256 values recompute; the new module `SocrateAI/ProdrugSelectivityAndPartialCorr.lean` contains no dangerous construct and no typed data constant, and compiles standalone on Lean v4.34.1 with `env -i`: exit 0, 0 errors, 0 warnings, 20 of 20 `#print axioms` within the three standard axioms. `prior_28_modules_byte_identical`, the writer's v4.36.0 build time and the 4 kernel controls were not reproduced.
- All 20 are generic lemmas over arbitrary reals and finite sets: 14 are ratio and monotonicity identities of positive reals given prodrug names (the Michaelis-Menten 'substrate invariance' holds by construction, since the rate is E times a constant factor), and 6 are finite-sample least-squares residualisation lemmas, the mathematical basis of partial correlation. None refers to the D70-D72 data or constrains an empirical claim, and none says anything about a drug's use.
- The 29-module root imports D69's module, so D73 is merged after D69.
