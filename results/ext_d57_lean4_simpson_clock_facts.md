# Loop D57 Facts — Lean 4 Structural Simpson, 2x2 Synergy & Circadian Invariants (writer-reported `v4.36.0`) (`25/25` Modules, `310/310` Theorems) (`ext/D57`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization of Wave 17 (`ext/D54`, `ext/D55`, `ext/D56`). `15/20` new theorems are general structural/algebraic/statistical theorems over arbitrary reals `ℝ` and naturals `ℕ`; `5/20` are exact rational numeric summaries of `D55`/`D56` descriptive statistics. Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `ENV_A`/`ENV_B` verification via `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: 15c92524cdeea301c5250e92504bfcd2e7664045`

## Files opened

- `results/ext_d49_lean4_disruptive_frontiers_facts.md` (independent reviewer guidance applied directly to Module #25)
- `results/ext_d53_lean4_non_tcga_replication_24modules.json` (on `ext/D53`, baseline SHA-256s for all `24` prior modules)
- `results/ext_d54_autoresearch_wave5_circadian_simpson.json`, `results/ext_d55_simpson_subtype_and_2gene_pairs.json`, `results/ext_d56_real_cohorts_circadian_ezh2_plasticity.json`
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Real Lean 4 `v4.36.0` 25-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `5.149` s, `root_imports_count = 25`, `prior_24_modules_byte_identical = true`.
- **Per-module `lake env lean` audit across all `25` modules:** `310`/`310` theorems checked (`290` prior + `20` new in `SocrateAI/StratifiedSimpsonAndClockInvariants.lean`), `0` errors, `0` warnings on `SocrateAI/StratifiedSimpsonAndClockInvariants.lean`, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `63.8` s (`StratifiedSimpsonAndClockInvariants.lean` compile time `2.755` s).
- **Real Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`.
- **Upgraded structural theorem mix in `SocrateAI/StratifiedSimpsonAndClockInvariants.lean` (`649c565c98355e688a3fcaec8648fd7752e2c9b259a3db86a60eb3cb4376ef11`):**
  - `6` general Simpson/Mantel-Haenszel theorems (`pooledRate_decomp_equal_weights`, `equal_stratum_weights_forbid_simpson_reversal`, `simpson_reversal_iff_weight_shift`, `simpson_reversal_existence_general`, `mantelHaenszel_twoStratum_gt_one`, `directStandardized_rate_strict_mono`).
  - `5` general 2x2 combinatorial & distinct-counting theorems (`twoByTwo_interaction_decomp`, `twoByTwo_superadditive_iff_delta_pos`, `twoByTwo_orthogonal_axes_bound`, `distinct_union_le_sum_nat`, `fisher_cross_product_or_gt_one`).
  - `4` formal circadian/plasticity model theorems composed directly with `SocrateAI.OrgaGemmaGraph.resModifier` and `SocrateAI.PanCancerEpigeneticImmuneCompass.exclusionGap`.
  - `5` exact rational numeric summaries explicitly named `..._numeric_summary` (`D55` `METABRIC` Simpson reversal, `LUAD` `KRAS` orthogonality, `MSK-MET` 2-gene enrichment, `D56` 7-distinct-cohort `5277`-tumor Clock/`EZH2`/`MKI67` summary, and honest `EZH2`-`MHC-I` organ sign split).
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`acb4723394a5bafff3be243963a61b2c707d946209d5097a964232d31a04da1a`), and `SocrateAI/StratifiedSimpsonAndClockInvariants.lean` (`649c565c98355e688a3fcaec8648fd7752e2c9b259a3db86a60eb3cb4376ef11`).

## Opposite findings

- **Formal proofs govern abstract mathematical formulas, not biological causality:** As clarified in the module header, Parts A–C verify algebraic and statistical theorems on abstract parameters and Part D checks arithmetic inequalities on descriptive numbers from `D55`/`D56`; none constitutes biological proof or clinical guidance.
- **Honest negative/heterogeneity boundaries preserved in numeric summaries:** `Breast ARID1A+PIK3CA` near-null (`OR = 1.14532 < 1.2`), `KRAS`-only ferroptosis decoy (`0.45318 < 0.5`), and `EZH2` vs `MHC-I` opposite signs (`PRAD -0.344` vs `PAAD +0.246`) are recorded alongside positive findings.
- **Single-env candidate only:** Tier `[A]` promotion requires host dual-env `ENV_A`/`ENV_B` verification via `sim/lean_gate_file.py` and owner approval.

## Exploratory

- All outputs in `results/ext_d57_*` are `not human-checked` research-only formal outputs; none are verdicts or clinical statements.
