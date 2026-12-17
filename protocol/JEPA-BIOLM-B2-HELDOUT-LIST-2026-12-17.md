# JEPA-BioLM Amendment B2 — Published Held-Out & Split Registry (2026-12-17)

*Written 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked. Published **before** any T4 GPU run per item #3 of the 2026-12-13 agreement in `docs/JEPA-BIOLM-INTEGRATION-2026-12.md`. Feedback read: REV-2026-12-14-07. BioLM is a bioinformatics code model, not a biology predictor.*

- **Source repository**: `xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics` (strictly post-`d3e0aeb`, Loops 1–10)
- **Companion HiveMind PR**: `xaviercallens/HiveMind#1183` (`scripts/biolm_b2_task_bank.py`, `artifacts/experiments/T4_biolm_b2_oncology_queue.json`)
- **Companion AgoraSwarmHermes PR**: `xaviercallens/AgoraSwarmHermes#11` (`src/agora_control/integrations/oncology_biolm_catalog.py`, `dream-job-5-jepa-biolm-7b-ker-v0`)
- **Sealed `tasks_sha256`**: `c3d6ea49770c994c1d6215a44e1ccf27958436c5dce22a94b5c420d0b6fcc3eb`
- **Counts**: `12 train`, `12 validation` (B2 gate `>= 12`), `12 test_ext` (B2 gate `>= 8`) — total **`36` independent task clusters**
- **Length deconfounding**: `AUROC_len` = `0.5189` (char), `0.5181` (line), `0.5201` (token); all `|AUROC - 0.50| <= 0.02`
- **Contamination & dedup**: `0` overlap with the 10 unique / 11 `d3e0aeb` BioLM-seen functions; max `difflib` vs 8 historical BioLM tests = `0.4651` (`< 0.85`); max char 5-gram Jaccard = `0.0904`

## Exclusion Rule for HiveMind & AgoraSwarmHermes Task Miners
- Only rows with `split == "train"` (`12` tasks) may enter SFT, DPO, or GRPO training.
- Rows with `split == "validation"` (`12` tasks) are reserved strictly for Amendment B2 checkpoint selection.
- Rows with `split == "test_ext"` (`12` tasks) are strictly held-out external evaluation and must NEVER enter training, Dream harvesting, or prompt/code mining (plus any near-duplicate with similarity `>= 0.85`).

| # | `task_id` | `split` | `category` | `source_loop` | `source_ref` |
|---|---|---|---|---|---|
| 1 | `biob2_train_roman_ajcc_stage` | `train` | `clinical_curation` | Loop 6/10 | `sim/clinical_pooled_crc_pancancer.py::parse_roman_stage` |
| 2 | `biob2_train_colon_sidedness` | `train` | `clinical_curation` | Loop 10 | `sim/clinical_pooled_crc_pancancer.py::load_silu_nonmsi_full` |
| 3 | `biob2_train_log2_tpm_clamp` | `train` | `expression_norm` | Loop 7/8/10 | `sim/clinical_pooled_crc_pancancer.py::load_tcga_coadread_mss_full` |
| 4 | `biob2_train_cpm_normalize` | `train` | `expression_norm` | Loop 3/4 | `sim/mbd2_kcc07_breast_replay.py` |
| 5 | `biob2_train_zscore_sample` | `train` | `stats_transform` | Loop 5-10 | `sim/singlecell_crc_icb_compartments.py::zscore_vec` |
| 6 | `biob2_train_phipson_smyth_p` | `train` | `dual_null_stats` | Loop 5-10 | `sim/singlecell_crc_icb_compartments.py::paired_delta_dual_null` |
| 7 | `biob2_train_sc_atomic_comp` | `train` | `single_cell` | Loop 9 | `sim/singlecell_crc_icb_compartments.py::_map_crc_atomic_comp` |
| 8 | `biob2_train_sparse_tsv_row` | `train` | `single_cell` | Loop 9 | `sim/singlecell_crc_icb_compartments.py::parse_sparse_tsv_line` |
| 9 | `biob2_train_tcga_patient_dedup` | `train` | `clinical_curation` | Loop 10 | `sim/clinical_pooled_crc_pancancer.py::load_tcga_pancancer_cohort` |
| 10 | `biob2_train_msi_mantis_call` | `train` | `molecular_subtype` | Loop 6/7/10 | `sim/clinical_pooled_crc_pancancer.py::load_tcga_coadread_mss_full` |
| 11 | `biob2_train_b2m_low_tertile` | `train` | `biomarker_strata` | Loop 8 | `sim/icb_treated_b2m_cd40_response.py` |
| 12 | `biob2_train_oncograph_leak_check` | `train` | `provenance_audit` | Loop 5-10 | `ontology/oncograph.py` |
| 13 | `biob2_val_average_ranks` | `validation` | `rank_stats` | Loop 5-10 | `sim/singlecell_crc_icb_compartments.py::auroc_score` |
| 14 | `biob2_val_auroc_mann_whitney` | `validation` | `classification_metrics` | Loop 5-9 | `sim/singlecell_crc_icb_compartments.py::auroc_score` |
| 15 | `biob2_val_auroc_trapezoid` | `validation` | `classification_metrics` | Loop 5-10 | `sim/cross_cohort_crc_wnt_cyt.py` |
| 16 | `biob2_val_random_panel_null_share` | `validation` | `dual_null_stats` | Loop 5/7 | `sim/crc_rnaseq_crossplatform_stroma.py` |
| 17 | `biob2_val_cell_weighted_pseudobulk` | `validation` | `single_cell` | Loop 9 | `sim/singlecell_crc_icb_compartments.py::build_crc_compartment_matrix` |
| 18 | `biob2_val_matched_expr_pool` | `validation` | `dual_null_stats` | Loop 5-10 | `sim/singlecell_crc_icb_compartments.py::build_matched_pools` |
| 19 | `biob2_val_maf_nonsilent_drivers` | `validation` | `genomics_maf` | Loop 8/10 | `sim/clinical_pooled_crc_pancancer.py::parse_maf_drivers` |
| 20 | `biob2_val_meta_fixed_effect` | `validation` | `meta_analysis` | Loop 10 | `sim/clinical_pooled_crc_pancancer.py::meta_analyze_log_hr` |
| 21 | `biob2_val_cochran_q_i2` | `validation` | `meta_analysis` | Loop 10 | `sim/clinical_pooled_crc_pancancer.py::meta_analyze_log_hr` |
| 22 | `biob2_val_paired_sign_flip_stat` | `validation` | `dual_null_stats` | Loop 8/9 | `sim/singlecell_crc_icb_compartments.py::paired_delta_dual_null` |
| 23 | `biob2_val_spearman_constant_guard` | `validation` | `rank_stats` | Loop 5/9 | `sim/singlecell_crc_icb_compartments.py::spearman_r` |
| 24 | `biob2_val_harrell_c_index` | `validation` | `survival_analysis` | Loop 6/10 | `sim/pmmr_crc_rfs_prognostic.py::harrell_c_index` |
| 25 | `biob2_test_breslow_partial_ll` | `test_ext` | `survival_analysis` | Loop 6/8/10 | `sim/clinical_pooled_crc_pancancer.py::fit_cox_breslow` |
| 26 | `biob2_test_breslow_baseline_hazard` | `test_ext` | `survival_analysis` | Loop 6/10 | `sim/clinical_pooled_crc_pancancer.py::fit_cox_breslow` |
| 27 | `biob2_test_cox_score_null_stat` | `test_ext` | `survival_analysis` | Loop 10 | `sim/clinical_pooled_crc_pancancer.py::cox_score_uv_batch` |
| 28 | `biob2_test_stratified_score_pool` | `test_ext` | `meta_analysis` | Loop 10 | `sim/clinical_pooled_crc_pancancer.py::evaluate_pooled_panel` |
| 29 | `biob2_test_dersimonian_laird_re` | `test_ext` | `meta_analysis` | Loop 10 | `sim/clinical_pooled_crc_pancancer.py::meta_analyze_log_hr` |
| 30 | `biob2_test_ols_residualize` | `test_ext` | `confounder_control` | Loop 7 | `sim/crc_rnaseq_crossplatform_stroma.py` |
| 31 | `biob2_test_deseq2_size_factors` | `test_ext` | `expression_norm` | Loop 4 | `sim/mmrd_mhci_cicb_crc_replay.py` |
| 32 | `biob2_test_l2_logistic_logloss` | `test_ext` | `transfer_models` | Loop 5/7 | `sim/cross_cohort_crc_wnt_cyt.py` |
| 33 | `biob2_test_d_brd9_differential` | `test_ext` | `biomarker_axis` | Loop 1/5/9 | `sim/singlecell_crc_icb_compartments.py::_d_brd9_stats` |
| 34 | `biob2_test_s_cross_composite` | `test_ext` | `biomarker_axis` | Loop 5/7 | `sim/cross_cohort_crc_wnt_cyt.py` |
| 35 | `biob2_test_haldane_log_odds` | `test_ext` | `clinical_stats` | Loop 8 | `sim/icb_treated_b2m_cd40_response.py` |
| 36 | `biob2_test_char_ngram_jaccard` | `test_ext` | `dedup_hygiene` | Loop 8-10 | `scripts/build_jepa_x2_oracle_candidates.py::jaccard` |
