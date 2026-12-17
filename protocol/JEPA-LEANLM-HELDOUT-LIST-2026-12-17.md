# JEPA-LeanLM — Published Held-Out & Split Registry (2026-12-17)

*Written 2026-12-17 by a language model (Antigravity / Gemini), generated deterministically from `sim/jepa_leanlm_bridge.py --export-tasks --split-seed 20261217`. **Not human-checked.** Published **before** any `JEPA-LeanLM` benchmark or training run on Oncology `.lean` files. `Feedback read: REV-2026-12-14-07`. `JEPA-LeanLM` is a Lean 4 tactic proposer, NOT a proof verifier or biology predictor (NBI rule `F2`).*

- **Source repository**: `xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics` (`lean/`, `19` files, `289` raw `theorem` declarations, `247` unique statements; `79` auto-generated `VerdictArithmetic.lean` rational checks excluded from the default non-trivial benchmark)
- **Pre-registration**: [`protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md`](JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md)
- **Companion HiveMind runner**: `xaviercallens/HiveMind` (`scripts/run_jepa_leanlm_oncology_bench.py`, `artifacts/experiments/oncology_leanlm_bench_tasks_168.jsonl`, `artifacts/experiments/CPU_jepa_leanlm_oncology_bench_queue.json`)
- **Sealed `tasks_sha256` (`168` non-`VerdictArithmetic` tasks, proof bodies stripped)**: `a6331eff9e1cf535cda9cb5cb60fc908346b6128dee71a6653d880614de6c0c2`
- **Optional full `247`-task `tasks_sha256` (`--include-verdict-arithmetic`)**: `733a17a5856d6e07baedf64c312f7425de24950882baa268416303e823dcab22`
- **Split seed**: `20261217` (stratified by `module_family`, exact 2:1:1 cycle after deduplicating by `statement_sha256`)
- **Counts**: **`85 train`**, **`42 validation`**, **`41 test_ext`** — total **`168` unique statements** (`0` cross-split duplicate `statement_sha256`; `21` repeated `TopoStability` / `TopoStability_v2` statements collapsed to `lean/TopoStability_v3.lean`)
- **Core Lean 4 (zero Mathlib) subset**: `oncodsl` (`17` total: `9 train`, `4 validation`, `4 test_ext`)

## Exclusion Rule for HiveMind & AgoraSwarmHermes Task Miners (NBI Rule `F6`)
- Only rows with `split == "train"` (`85` statements) may enter SFT, DPO, or GRPO training.
- Rows with `split == "validation"` (`42` statements) are reserved strictly for prompt/hyperparameter checks.
- Rows with `split == "test_ext"` (`41` statements) are strictly held-out external evaluation and must **NEVER** enter training, Dream harvesting, or proof mining (nor may their proof bodies be emitted in any exported task JSONL). All copies of a `TopoStability` statement share the same `statement_sha256` and inherit the split of `TopoStability_v3.lean`.

## Family Breakdown
| `module_family` | Total | `train` | `validation` | `test_ext` | Imports |
|---|---:|---:|---:|---:|---|
| `compat_v4341` | 40 | 20 | 10 | 10 | Mathlib v4.34.1 |
| `dual_network` | 34 | 17 | 9 | 8 | Pinned Mathlib |
| `epigenetic_switch` | 44 | 22 | 11 | 11 | Pinned Mathlib |
| `geometry_ricci_hodge` | 12 | 6 | 3 | 3 | Pinned Mathlib |
| `oncodsl` | 17 | 9 | 4 | 4 | **Core Lean 4 (0 Mathlib)** |
| `topo_stability` | 21 | 11 | 5 | 5 | Pinned Mathlib (`TopoStability_v3.lean`) |
| **Total** | **168** | **85** | **42** | **41** | — |

## Complete 168-Task Registry (Proof Bodies Omitted)

| # | `task_id` | `split` | `module_family` | `theorem_id` | Line | `statement_sha256` (prefix) | Collapsed duplicates |
|---:|---|---|---|---|---:|---|---|
| 1 | `onco_lean_07153f3bca8a` | `test_ext` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::empRad_nonneg_of_zero_mem` | 71 | `07153f3bca8a5466` | 0 |
| 2 | `onco_lean_3ee7d9ecc888` | `test_ext` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::gibbsZ_pos` | 307 | `3ee7d9ecc88834d8` | 0 |
| 3 | `onco_lean_58d50e2feee3` | `test_ext` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::pacbayes_abs_persistence_lifetime_shift_bound` | 560 | `58d50e2feee3b678` | 0 |
| 4 | `onco_lean_5a70620f32ca` | `test_ext` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::subGauss_product_sum_bound` | 426 | `5a70620f32ca6350` | 0 |
| 5 | `onco_lean_865eee9daa02` | `test_ext` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::permMatchCost_comp_triangle` | 438 | `865eee9daa02090e` | 0 |
| 6 | `onco_lean_93bd11354565` | `test_ext` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::bernoulli_var_le_quarter` | 261 | `93bd113545651f9b` | 0 |
| 7 | `onco_lean_9af85bee1eb9` | `test_ext` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::pacbayes_scaled_linear_bound` | 380 | `9af85bee1eb9f0f5` | 0 |
| 8 | `onco_lean_a0ac7cdad1b2` | `test_ext` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::empRisk_replace_one_diff_bound` | 493 | `a0ac7cdad1b2ef14` | 0 |
| 9 | `onco_lean_b8ca66985e02` | `test_ext` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::massart_finite_class_sqrt_bound` | 202 | `b8ca66985e02804e` | 0 |
| 10 | `onco_lean_e9a2006401c5` | `test_ext` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::persWeight_coarse_grain_kl_contraction` | 604 | `e9a2006401c5fc0c` | 0 |
| 11 | `onco_lean_4e7e4441524f` | `test_ext` | `dual_network` | `lean/NetworkModel.lean::modifier_ge_one` | 44 | `4e7e4441524f093c` | 0 |
| 12 | `onco_lean_5278d22fc303` | `test_ext` | `dual_network` | `lean/DualModel.lean::dual_gt_iff` | 184 | `5278d22fc3030f92` | 0 |
| 13 | `onco_lean_7edbf960bae6` | `test_ext` | `dual_network` | `lean/DualModel.lean::hazard_double_growth` | 147 | `7edbf960bae67904` | 0 |
| 14 | `onco_lean_81be1771f0c2` | `test_ext` | `dual_network` | `lean/DualModel.lean::hazard_pos` | 102 | `81be1771f0c28b56` | 0 |
| 15 | `onco_lean_9a2b2190d7b0` | `test_ext` | `dual_network` | `lean/DualModel.lean::size_doubles` | 58 | `9a2b2190d7b05edd` | 0 |
| 16 | `onco_lean_beedd3450e71` | `test_ext` | `dual_network` | `lean/DualModel.lean::factor_of_lt` | 231 | `beedd3450e713604` | 0 |
| 17 | `onco_lean_d289111b83ed` | `test_ext` | `dual_network` | `lean/DualModel.lean::factor_eq_one_of_eq` | 226 | `d289111b83ed84a9` | 0 |
| 18 | `onco_lean_d603bc563d2a` | `test_ext` | `dual_network` | `lean/NetworkModel.lean::sensitivity_inverts_sir` | 63 | `d603bc563d2ad88e` | 0 |
| 19 | `onco_lean_04073200f736` | `test_ext` | `epigenetic_switch` | `lean/MethylationSwitch.lean::no_collab_unique` | 116 | `04073200f736f269` | 0 |
| 20 | `onco_lean_15051f1dbd25` | `test_ext` | `epigenetic_switch` | `lean/MethylationRegion.lean::diag_saddle` | 180 | `15051f1dbd2566e7` | 0 |
| 21 | `onco_lean_36e5aa06dcfe` | `test_ext` | `epigenetic_switch` | `lean/MethylationInvariance.lean::no_steady_m_face` | 81 | `36e5aa06dcfe0ce8` | 0 |
| 22 | `onco_lean_388c6dbbc799` | `test_ext` | `epigenetic_switch` | `lean/ToySwitch.lean::toy_pos_mid` | 46 | `388c6dbbc79930fb` | 0 |
| 23 | `onco_lean_40df1172eb05` | `test_ext` | `epigenetic_switch` | `lean/MethylationInvariance.lean::inward_u` | 45 | `40df1172eb0537dc` | 0 |
| 24 | `onco_lean_45f327dbe2b9` | `test_ext` | `epigenetic_switch` | `lean/MethylationThreshold.lean::unique_low_writer` | 67 | `45f327dbe2b9d5bc` | 0 |
| 25 | `onco_lean_5c9e06596309` | `test_ext` | `epigenetic_switch` | `lean/MethylationInvariance.lean::inward_h` | 55 | `5c9e06596309c03d` | 0 |
| 26 | `onco_lean_7206b44c6880` | `test_ext` | `epigenetic_switch` | `lean/MethylationRegion.lean::asym_stable` | 116 | `7206b44c688044ab` | 0 |
| 27 | `onco_lean_90e33ef100b6` | `test_ext` | `epigenetic_switch` | `lean/MethylationHistone.lean::steady_mark` | 51 | `90e33ef100b6003a` | 0 |
| 28 | `onco_lean_f1dba7a9b83c` | `test_ext` | `epigenetic_switch` | `lean/MethylationNecessity.lean::witness_ab_zero` | 287 | `f1dba7a9b83c3069` | 0 |
| 29 | `onco_lean_f9b5cfe80bff` | `test_ext` | `epigenetic_switch` | `lean/ToySwitch.lean::toy_neg_high` | 52 | `f9b5cfe80bff0248` | 0 |
| 30 | `onco_lean_8809b82b73bb` | `test_ext` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::hodge_edge_dirichlet_nonneg` | 130 | `8809b82b73bbdce3` | 0 |
| 31 | `onco_lean_99e0501b6460` | `test_ext` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::balancedForman_zero_tri_nonpos` | 118 | `99e0501b64605ca8` | 0 |
| 32 | `onco_lean_c3f09002a841` | `test_ext` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::augmentedForman_neg_bottleneck_iff` | 106 | `c3f09002a8413fe8` | 0 |
| 33 | `onco_lean_32969e6c0d22` | `test_ext` | `oncodsl` | `lean/OncoDSL/Data.lean::onco_r1_ok` | 360 | `32969e6c0d22c0ef` | 0 |
| 34 | `onco_lean_4aaef31d0634` | `test_ext` | `oncodsl` | `lean/OncoDSL/Data.lean::onco_r3_onco_SubtypeSpecificity` | 365 | `4aaef31d0634f2b3` | 0 |
| 35 | `onco_lean_4b8d509b14d8` | `test_ext` | `oncodsl` | `lean/OncoDSL/Examples.lean::toy_gen_cancer` | 37 | `4b8d509b14d80586` | 0 |
| 36 | `onco_lean_93785af3d923` | `test_ext` | `oncodsl` | `lean/OncoDSL/Examples.lean::toy_r1_catches` | 30 | `93785af3d923ddd2` | 0 |
| 37 | `onco_lean_0ba02224c3ed` | `test_ext` | `topo_stability` | `lean/TopoStability_v3.lean::sqrt_holder_half` | 329 | `0ba02224c3edf1be` | 2 (`TopoStability` v1/v2) |
| 38 | `onco_lean_24189230cf16` | `test_ext` | `topo_stability` | `lean/TopoStability_v3.lean::corrToDist_isometry` | 258 | `24189230cf1651f8` | 2 (`TopoStability` v1/v2) |
| 39 | `onco_lean_2810b88011e8` | `test_ext` | `topo_stability` | `lean/TopoStability_v3.lean::corrToDistAbs_lipschitz` | 298 | `2810b88011e825d3` | 2 (`TopoStability` v1/v2) |
| 40 | `onco_lean_62a4f03f8cde` | `test_ext` | `topo_stability` | `lean/TopoStability_v3.lean::Close.mono` | 99 | `62a4f03f8cde863e` | 2 (`TopoStability` v1/v2) |
| 41 | `onco_lean_a677015a811a` | `test_ext` | `topo_stability` | `lean/TopoStability_v3.lean::rips_shift` | 154 | `a677015a811a0faf` | 2 (`TopoStability` v1/v2) |
| 42 | `onco_lean_1c3d4f9a6495` | `train` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::kl_finset_log_sum_ineq` | 209 | `1c3d4f9a649592f5` | 0 |
| 43 | `onco_lean_2222c78880b2` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::subGauss_optimal_chernoff_tail_bound` | 470 | `2222c78880b2d662` | 0 |
| 44 | `onco_lean_2328f1227b4f` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::empRad_subadditive_add` | 124 | `2328f1227b4fd540` | 0 |
| 45 | `onco_lean_372544406353` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::loo_expected_gap_le_stability` | 548 | `372544406353fc96` | 0 |
| 46 | `onco_lean_4d1394f34e3f` | `train` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::donsker_varadhan_attained_by_gibbs` | 354 | `4d1394f34e3f5cea` | 0 |
| 47 | `onco_lean_4d4437d3c520` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::massart_finite_class_mgf_bound` | 152 | `4d4437d3c520bd28` | 0 |
| 48 | `onco_lean_51c5ac48f208` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::stable_algorithm_two_sided_chernoff_bound` | 575 | `51c5ac48f2088a21` | 0 |
| 49 | `onco_lean_52840ac18205` | `train` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::kl_two_bin_log_sum_ineq` | 171 | `52840ac18205268f` | 0 |
| 50 | `onco_lean_5486e5b7c747` | `train` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::discKL_self_eq_zero` | 55 | `5486e5b7c747d3dd` | 0 |
| 51 | `onco_lean_60b895a2eb40` | `train` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::jsDiv_le_log_two` | 266 | `60b895a2eb409af6` | 0 |
| 52 | `onco_lean_639cc93b8fab` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::massart_rademacher_bounded_eval_bridge` | 649 | `639cc93b8fab1fb4` | 0 |
| 53 | `onco_lean_64ee53fa342d` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::empRisk_replace_one_coarse_bound` | 533 | `64ee53fa342de10b` | 0 |
| 54 | `onco_lean_94a160ff7e70` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::symmetric_rademacher_mgf_le_subGauss` | 309 | `94a160ff7e70e5f0` | 0 |
| 55 | `onco_lean_972025f0baf6` | `train` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::discKL_eq_zero_iff_eq_on_support` | 90 | `972025f0baf66538` | 0 |
| 56 | `onco_lean_9bc8485224ed` | `train` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::persEntropy_nonneg` | 493 | `9bc8485224ed02ff` | 0 |
| 57 | `onco_lean_a20f6ae2c9b9` | `train` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::totalPersLen_perm_matching_stability` | 464 | `a20f6ae2c9b92ce7` | 0 |
| 58 | `onco_lean_c457d0cd5640` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::chernoff_markov_exp_tail_bound` | 437 | `c457d0cd56401bb7` | 0 |
| 59 | `onco_lean_d5aac0c1f1e7` | `train` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::gibbs_inequality_discKL_nonneg` | 64 | `d5aac0c1f1e7285a` | 0 |
| 60 | `onco_lean_e076be819b5d` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::exp_bounded_interval_convex_bound` | 243 | `e076be819b5d45d4` | 0 |
| 61 | `onco_lean_ee2cf8a2c65b` | `train` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::empRad_shift_invariant_eq` | 100 | `ee2cf8a2c65b13c6` | 0 |
| 62 | `onco_lean_05c521b77076` | `train` | `dual_network` | `lean/NetworkModel.lean::modifier_strictAnti` | 49 | `05c521b7707642eb` | 0 |
| 63 | `onco_lean_086cb374fb5a` | `train` | `dual_network` | `lean/DualModel.lean::dual_pos` | 179 | `086cb374fb5ab447` | 0 |
| 64 | `onco_lean_0870e2a6cfd8` | `train` | `dual_network` | `lean/DualModel.lean::weight_strictMono` | 252 | `0870e2a6cfd8107c` | 0 |
| 65 | `onco_lean_28ec7832d61b` | `train` | `dual_network` | `lean/DualModel.lean::factor_no_shrinkage` | 261 | `28ec7832d61b5fe3` | 0 |
| 66 | `onco_lean_42e0ef179af4` | `train` | `dual_network` | `lean/DualModel.lean::weight_pos_lt_one` | 219 | `42e0ef179af4f00c` | 0 |
| 67 | `onco_lean_5015ac15afa9` | `train` | `dual_network` | `lean/DualModel.lean::ratio_eq_one_iff` | 267 | `5015ac15afa91251` | 0 |
| 68 | `onco_lean_7d4f31a4c445` | `train` | `dual_network` | `lean/DualModel.lean::risk_nonneg` | 70 | `7d4f31a4c445a4b5` | 0 |
| 69 | `onco_lean_7e3b9b238a02` | `train` | `dual_network` | `lean/DualModel.lean::bracket_factor_gt_two` | 141 | `7e3b9b238a0278f1` | 0 |
| 70 | `onco_lean_8516512d27ae` | `train` | `dual_network` | `lean/NetworkModel.lean::chain_reference` | 86 | `8516512d27aea06f` | 0 |
| 71 | `onco_lean_ab33e1ce34b0` | `train` | `dual_network` | `lean/DualModel.lean::hazard_nonidentifiable` | 96 | `ab33e1ce34b049d4` | 0 |
| 72 | `onco_lean_ad73b88603ec` | `train` | `dual_network` | `lean/NetworkModel.lean::margin_form_eq_site_form` | 73 | `ad73b88603ece8c8` | 0 |
| 73 | `onco_lean_b08fb5853d8f` | `train` | `dual_network` | `lean/DualModel.lean::dual_compose` | 204 | `b08fb5853d8fc924` | 0 |
| 74 | `onco_lean_c2d3ea9b1ea4` | `train` | `dual_network` | `lean/DualModel.lean::hazard_double_growth_gt` | 159 | `c2d3ea9b1ea42c40` | 0 |
| 75 | `onco_lean_c51eb77185ad` | `train` | `dual_network` | `lean/DualModel.lean::hazard_linear_initiation` | 123 | `c51eb77185ad39fe` | 0 |
| 76 | `onco_lean_d2379658dc7a` | `train` | `dual_network` | `lean/DualModel.lean::dual_zero_coeff` | 174 | `d2379658dc7aa6a7` | 0 |
| 77 | `onco_lean_d6096e065fa7` | `train` | `dual_network` | `lean/DualModel.lean::ratio_scale` | 271 | `d6096e065fa70742` | 0 |
| 78 | `onco_lean_def695959c89` | `train` | `dual_network` | `lean/DualModel.lean::factor_of_gt` | 241 | `def695959c8926bc` | 0 |
| 79 | `onco_lean_03dcde2f6597` | `train` | `epigenetic_switch` | `lean/MethylationInvariance.lean::F2_bounds` | 108 | `03dcde2f65979cd0` | 0 |
| 80 | `onco_lean_0c6dcd45da09` | `train` | `epigenetic_switch` | `lean/MethylationNecessity.lean::unique_of_a_d_zero` | 48 | `0c6dcd45da092a57` | 0 |
| 81 | `onco_lean_1bcb7c62ef31` | `train` | `epigenetic_switch` | `lean/ToySwitch.lean::no_memory_below` | 60 | `1bcb7c62ef31d601` | 0 |
| 82 | `onco_lean_24f357162b03` | `train` | `epigenetic_switch` | `lean/ToySwitch.lean::toy_neg_low` | 38 | `24f357162b03bb12` | 0 |
| 83 | `onco_lean_2f67544647e9` | `train` | `epigenetic_switch` | `lean/MethylationSwitch.lean::jacobian_is_derivative` | 37 | `2f67544647e98124` | 0 |
| 84 | `onco_lean_39bf487a902f` | `train` | `epigenetic_switch` | `lean/MethylationInvariance.lean::inward_m` | 50 | `39bf487a902fc546` | 0 |
| 85 | `onco_lean_42285e25cda2` | `train` | `epigenetic_switch` | `lean/ToySwitch.lean::memory_above` | 70 | `42285e25cda2270e` | 0 |
| 86 | `onco_lean_44147dee783f` | `train` | `epigenetic_switch` | `lean/MethylationSwitch.lean::witness_stable_lo` | 92 | `44147dee783fad01` | 0 |
| 87 | `onco_lean_448a8e0f5f5a` | `train` | `epigenetic_switch` | `lean/MethylationRegion.lean::region_asym_exists` | 62 | `448a8e0f5f5a7deb` | 0 |
| 88 | `onco_lean_5e95192ade67` | `train` | `epigenetic_switch` | `lean/MethylationHistone.lean::box_pos` | 63 | `5e95192ade679096` | 0 |
| 89 | `onco_lean_6a17d40467e0` | `train` | `epigenetic_switch` | `lean/MethylationSwitch.lean::witness_stable_hi` | 100 | `6a17d40467e0ccd5` | 0 |
| 90 | `onco_lean_7519b5b2fa48` | `train` | `epigenetic_switch` | `lean/MethylationNecessity.lean::unique_of_a_c_zero` | 156 | `7519b5b2fa481728` | 0 |
| 91 | `onco_lean_8adb725d28c7` | `train` | `epigenetic_switch` | `lean/MethylationHistone.lean::high_only` | 73 | `8adb725d28c78dd2` | 0 |
| 92 | `onco_lean_90a6348aae9c` | `train` | `epigenetic_switch` | `lean/MethylationInvariance.lean::inward_u_strict` | 67 | `90a6348aae9c8c99` | 0 |
| 93 | `onco_lean_92cb63e67876` | `train` | `epigenetic_switch` | `lean/MethylationHistone.lean::unique_high_mark` | 110 | `92cb63e67876c5de` | 0 |
| 94 | `onco_lean_9e2522c5b797` | `train` | `epigenetic_switch` | `lean/MethylationNecessity.lean::unique_of_b_c_zero` | 100 | `9e2522c5b7977639` | 0 |
| 95 | `onco_lean_a3c36c3e9c40` | `train` | `epigenetic_switch` | `lean/MethylationInvariance.lean::F1_bounds` | 85 | `a3c36c3e9c400260` | 0 |
| 96 | `onco_lean_c20b5ab2bfdf` | `train` | `epigenetic_switch` | `lean/ToySwitch.lean::toy_zeros` | 24 | `c20b5ab2bfdf58f9` | 0 |
| 97 | `onco_lean_ce329fe756a0` | `train` | `epigenetic_switch` | `lean/MethylationThreshold.lean::steady_quartic` | 51 | `ce329fe756a01863` | 0 |
| 98 | `onco_lean_d63ebcd755e0` | `train` | `epigenetic_switch` | `lean/MethylationInvariance.lean::inward_m_strict` | 72 | `d63ebcd755e0c403` | 0 |
| 99 | `onco_lean_d7ba3d403d8c` | `train` | `epigenetic_switch` | `lean/MethylationSwitch.lean::witness_steady` | 84 | `d7ba3d403d8c0d76` | 0 |
| 100 | `onco_lean_f66deb71de5b` | `train` | `epigenetic_switch` | `lean/MethylationRegion.lean::diag_unique` | 258 | `f66deb71de5bbb68` | 0 |
| 101 | `onco_lean_0238148911b1` | `train` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::hodge_harmonic_iff_grad_and_curl_zero` | 140 | `0238148911b1bc4a` | 0 |
| 102 | `onco_lean_790f3bdcfa38` | `train` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::augmentedForman_triangle_shift` | 112 | `790f3bdcfa3820f8` | 0 |
| 103 | `onco_lean_b6854f267d78` | `train` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::ricciFlow_step_shrinks_pos_curvature` | 90 | `b6854f267d785290` | 0 |
| 104 | `onco_lean_bf595eabb214` | `train` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::a2_riesz_total_excess_nonneg` | 171 | `bf595eabb2148f2a` | 0 |
| 105 | `onco_lean_c084c1276c3a` | `train` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::ricciFlow_step_stretches_neg_curvature` | 98 | `c084c1276c3a7321` | 0 |
| 106 | `onco_lean_f3442ce28082` | `train` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::mobius_2d_exact_cell_identity` | 164 | `f3442ce28082c329` | 0 |
| 107 | `onco_lean_1cf29bf0d04e` | `train` | `oncodsl` | `lean/OncoDSL/Data.lean::onco_r2_n285` | 363 | `1cf29bf0d04ee9bc` | 0 |
| 108 | `onco_lean_3dcec6f9f670` | `train` | `oncodsl` | `lean/OncoDSL/Data.lean::onco_gen_MONDO_0005494` | 368 | `3dcec6f9f67064e0` | 0 |
| 109 | `onco_lean_55d4e60f90d0` | `train` | `oncodsl` | `lean/OncoDSL/Examples.lean::toy_gen_breast` | 38 | `55d4e60f90d0c12e` | 0 |
| 110 | `onco_lean_7becf1b2c1b0` | `train` | `oncodsl` | `lean/OncoDSL/Data.lean::onco_gen_MONDO_0007254` | 369 | `7becf1b2c1b0c838` | 0 |
| 111 | `onco_lean_8aedbd08d4a4` | `train` | `oncodsl` | `lean/OncoDSL/Core.lean::r1Ok_sound` | 125 | `8aedbd08d4a456db` | 0 |
| 112 | `onco_lean_a77a11800cf9` | `train` | `oncodsl` | `lean/OncoDSL/Data.lean::onco_r1_errors` | 359 | `a77a11800cf98c6b` | 0 |
| 113 | `onco_lean_b379987c3ddf` | `train` | `oncodsl` | `lean/OncoDSL/Core.lean::generalises_sound` | 139 | `b379987c3ddffabf` | 0 |
| 114 | `onco_lean_b7bdd94c6952` | `train` | `oncodsl` | `lean/OncoDSL/Data.lean::onco_r3_NCIT_C19151` | 367 | `b7bdd94c695253db` | 0 |
| 115 | `onco_lean_eb2dfece5a29` | `train` | `oncodsl` | `lean/OncoDSL/Data.lean::onco_r1_warnings` | 361 | `eb2dfece5a29ddc5` | 0 |
| 116 | `onco_lean_55b0e02a78d9` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::ripsSimplex_of_subset` | 128 | `55b0e02a78d95922` | 2 (`TopoStability` v1/v2) |
| 117 | `onco_lean_5998aaf41931` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::Close.symm` | 94 | `5998aaf4193115b6` | 2 (`TopoStability` v1/v2) |
| 118 | `onco_lean_5d9fdb5d804a` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::ripsSimplex_mono` | 134 | `5d9fdb5d804ad6b9` | 2 (`TopoStability` v1/v2) |
| 119 | `onco_lean_73bfcbc0a9de` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::sym2Lock_admits_triangle` | 380 | `73bfcbc0a9de9309` | 2 (`TopoStability` v1/v2) |
| 120 | `onco_lean_95c19852c36e` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::sqrt_not_lipschitz` | 310 | `95c19852c36e3244` | 2 (`TopoStability` v1/v2) |
| 121 | `onco_lean_a688baea1d1b` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::ripsSimplex_ripsValue` | 208 | `a688baea1d1ba0ee` | 2 (`TopoStability` v1/v2) |
| 122 | `onco_lean_a7b4762ad5ae` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::ripsValue_le_iff` | 194 | `a7b4762ad5ae01cf` | 2 (`TopoStability` v1/v2) |
| 123 | `onco_lean_d1f106312120` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::rips_interleaving_roundtrip` | 172 | `d1f106312120c5ef` | 2 (`TopoStability` v1/v2) |
| 124 | `onco_lean_f6a48746baa0` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::Close.trans` | 103 | `f6a48746baa001f2` | 2 (`TopoStability` v1/v2) |
| 125 | `onco_lean_f890c7fbd1b6` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::rips_interleaving` | 162 | `f890c7fbd1b6dce1` | 2 (`TopoStability` v1/v2) |
| 126 | `onco_lean_fb11542a9a2b` | `train` | `topo_stability` | `lean/TopoStability_v3.lean::prod_nonempty` | 183 | `fb11542a9a2b968b` | 2 (`TopoStability` v1/v2) |
| 127 | `onco_lean_0434c8253602` | `validation` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::empRad_scale_nonneg_eq` | 83 | `0434c825360284d5` | 0 |
| 128 | `onco_lean_0dd6671768a9` | `validation` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::empRad_monotone_subset` | 143 | `0dd6671768a9de99` | 0 |
| 129 | `onco_lean_2e63458ab0c3` | `validation` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::shannonH_le_log_card` | 158 | `2e63458ab0c347be` | 0 |
| 130 | `onco_lean_4855c7d8341f` | `validation` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::permMatchCost_inv_eq` | 423 | `4855c7d8341f103d` | 0 |
| 131 | `onco_lean_4ccf60689e5d` | `validation` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::donsker_varadhan_variational_bound` | 316 | `4ccf60689e5da8cb` | 0 |
| 132 | `onco_lean_52a78cd9037b` | `validation` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::mcdiarmid_sum_sq_sensitivity_eq` | 561 | `52a78cd9037bc0d7` | 0 |
| 133 | `onco_lean_8a476e4609bb` | `validation` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::jsDiv_symm_and_nonneg` | 241 | `8a476e4609bb756b` | 0 |
| 134 | `onco_lean_abde58794e47` | `validation` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::shannonH_eq_log_card_sub_kl_uniform` | 140 | `abde58794e47c1a9` | 0 |
| 135 | `onco_lean_ac1bfbd92287` | `validation` | `compat_v4341` | `lean/compat_v4341/RademacherHoeffdingAndStability.lean::hoeffding_cgf_second_deriv_bound` | 265 | `ac1bfbd922871d8b` | 0 |
| 136 | `onco_lean_d89d8be510c4` | `validation` | `compat_v4341` | `lean/compat_v4341/PersistentHomologyAndPACBayes.lean::persEntropy_eq_log_card_iff_equal_lifetimes` | 515 | `d89d8be510c4169e` | 0 |
| 137 | `onco_lean_05485db1deb7` | `validation` | `dual_network` | `lean/DualModel.lean::risk_lt_one` | 75 | `05485db1deb71f96` | 0 |
| 138 | `onco_lean_2d221e8be4ab` | `validation` | `dual_network` | `lean/NetworkModel.lean::chain_dual_zero` | 82 | `2d221e8be4ab0fd2` | 0 |
| 139 | `onco_lean_5417ca92e2ea` | `validation` | `dual_network` | `lean/DualModel.lean::risk_le_hazard` | 80 | `5417ca92e2eaa3c7` | 0 |
| 140 | `onco_lean_5ac88fc47341` | `validation` | `dual_network` | `lean/DualModel.lean::size_doubling_time` | 51 | `5ac88fc47341e973` | 0 |
| 141 | `onco_lean_752f41981a8f` | `validation` | `dual_network` | `lean/NetworkModel.lean::modifier_mono_margin` | 56 | `752f41981a8f49e4` | 0 |
| 142 | `onco_lean_7eeeada76885` | `validation` | `dual_network` | `lean/DualModel.lean::bracket_ratio_double_growth` | 129 | `7eeeada768856522` | 0 |
| 143 | `onco_lean_a82670570b15` | `validation` | `dual_network` | `lean/DualModel.lean::risk_mono` | 85 | `a82670570b15069c` | 0 |
| 144 | `onco_lean_adb47e706f8c` | `validation` | `dual_network` | `lean/DualModel.lean::hazard_strictMono_age` | 111 | `adb47e706f8c377b` | 0 |
| 145 | `onco_lean_b13a2c688b89` | `validation` | `dual_network` | `lean/NetworkModel.lean::modifier_at_reference` | 41 | `b13a2c688b89032f` | 0 |
| 146 | `onco_lean_1002c4426377` | `validation` | `epigenetic_switch` | `lean/MethylationHistone.lean::piece_pos` | 67 | `1002c44263774100` | 0 |
| 147 | `onco_lean_1e838c15e8f5` | `validation` | `epigenetic_switch` | `lean/MethylationRegion.lean::diag_exists` | 137 | `1e838c15e8f5543d` | 0 |
| 148 | `onco_lean_210782a42c4b` | `validation` | `epigenetic_switch` | `lean/MethylationRegion.lean::offdiag_h` | 52 | `210782a42c4bc5ef` | 0 |
| 149 | `onco_lean_3a7e448da630` | `validation` | `epigenetic_switch` | `lean/MethylationInvariance.lean::no_steady_u_face` | 77 | `3a7e448da630ff31` | 0 |
| 150 | `onco_lean_515d4199efe4` | `validation` | `epigenetic_switch` | `lean/MethylationRegion.lean::no_asym_outside` | 232 | `515d4199efe42346` | 0 |
| 151 | `onco_lean_5fae90bcbcb6` | `validation` | `epigenetic_switch` | `lean/MethylationNecessity.lean::pos_of_pos_mul` | 42 | `5fae90bcbcb6f6d9` | 0 |
| 152 | `onco_lean_665c83f2067a` | `validation` | `epigenetic_switch` | `lean/MethylationNecessity.lean::unique_of_b_d_zero` | 214 | `665c83f2067a08b7` | 0 |
| 153 | `onco_lean_8fbb60ab92a8` | `validation` | `epigenetic_switch` | `lean/MethylationSwitch.lean::witness_in_simplex` | 77 | `8fbb60ab92a89c58` | 0 |
| 154 | `onco_lean_ad0128895933` | `validation` | `epigenetic_switch` | `lean/MethylationSwitch.lean::witness_saddle_mid` | 108 | `ad0128895933ca33` | 0 |
| 155 | `onco_lean_ebde6f3b547e` | `validation` | `epigenetic_switch` | `lean/MethylationThreshold.lean::quartic_one_positive_root` | 34 | `ebde6f3b547ed1a9` | 0 |
| 156 | `onco_lean_eefa76950c7f` | `validation` | `epigenetic_switch` | `lean/MethylationNecessity.lean::witness_cd_zero` | 272 | `eefa76950c7f0ebe` | 0 |
| 157 | `onco_lean_604af63ccacf` | `validation` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::ollivierRicci_pos_iff_contraction` | 70 | `604af63ccacf74d9` | 0 |
| 158 | `onco_lean_ccbad2003866` | `validation` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::ollivierRicci_le_one` | 63 | `ccbad2003866bc71` | 0 |
| 159 | `onco_lean_cff4e6a9aa96` | `validation` | `geometry_ricci_hodge` | `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean::ollivierRicci_wasserstein_contraction` | 82 | `cff4e6a9aa965ed1` | 0 |
| 160 | `onco_lean_5d6709b38770` | `validation` | `oncodsl` | `lean/OncoDSL/Examples.lean::toy_r3` | 35 | `5d6709b3877094c9` | 0 |
| 161 | `onco_lean_633b425aca5b` | `validation` | `oncodsl` | `lean/OncoDSL/Examples.lean::toy_r1_not_ok` | 31 | `633b425aca5bbe35` | 0 |
| 162 | `onco_lean_928bd994e3ce` | `validation` | `oncodsl` | `lean/OncoDSL/Data.lean::onco_gen_MONDO_0004992` | 370 | `928bd994e3ce9041` | 0 |
| 163 | `onco_lean_ef0d680b7107` | `validation` | `oncodsl` | `lean/OncoDSL/Examples.lean::toy_r2` | 33 | `ef0d680b7107b4de` | 0 |
| 164 | `onco_lean_1b3843b2e9f9` | `validation` | `topo_stability` | `lean/TopoStability_v3.lean::ripsSimplex_empty` | 140 | `1b3843b2e9f918a6` | 2 (`TopoStability` v1/v2) |
| 165 | `onco_lean_3e5cab078495` | `validation` | `topo_stability` | `lean/TopoStability_v3.lean::corrToDist_close` | 264 | `3e5cab0784956181` | 2 (`TopoStability` v1/v2) |
| 166 | `onco_lean_b681eaedf9a9` | `validation` | `topo_stability` | `lean/TopoStability_v3.lean::pipeline_stability` | 276 | `b681eaedf9a9f9d3` | 2 (`TopoStability` v1/v2) |
| 167 | `onco_lean_e21ffd097918` | `validation` | `topo_stability` | `lean/TopoStability_v3.lean::ripsValue_lipschitz` | 222 | `e21ffd0979188ae6` | 2 (`TopoStability` v1/v2) |
| 168 | `onco_lean_e61b01151553` | `validation` | `topo_stability` | `lean/TopoStability_v3.lean::Close.refl` | 112 | `e61b01151553f208` | 2 (`TopoStability` v1/v2) |
