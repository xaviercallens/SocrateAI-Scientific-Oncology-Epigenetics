# Loop D54 Facts — Karpathy-Autoresearch Wave 5 Fibonacci Funnel (`55 -> 3`) (`ext/D54`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` new oncology hypotheses spanning `5` frontiers (`C1` Subtype Simpson Unmasking, `C2` Circadian Clock Disruption, `C3` Combinatorial 2-Gene Co-Vulnerabilities, `C4` EZH2/EMT Lineage Plasticity, `C5` Structural Formal Identifiability). Strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 15c92524cdeea301c5250e92504bfcd2e7664045`

## Files opened

- `results/ext_d49_lean4_disruptive_frontiers_facts.md` (independent source re-check guidance on distinct-cohort counting and structural Lean proofs)
- `results/ext_d50_autoresearch_wave4_metabolic.json` and `results/ext_d51_non_tcga_external_replication.json` (motivating subtype-stratified breast Simpson test and 2-gene combinatorial follow-up)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Screening Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120354`, `200`-world permuted null, locked `40%` holdout):**
  - `R0_n55` `0.19812` -> `R1_n34` `0.82212` -> `R2_n21` `0.86357` -> `R3_n13` `0.88718` -> `R4_n8` `0.90018` -> `R5_n5` `0.92481` -> `R6_n3` `0.92759`.
- **TOP 3 Screening Candidates (prioritized for live human-cohort tests in `D55`–`D56` and Lean 4 formalization in `D57`):**
  1. **`C01` (`C1_Subtype_Simpson_Unmasking`, `SCREENING_TOP_1`):** Simpson's attenuation/reversal of CXCL9:SPP1 5-yr OS across ER+/ER- & PAM50 strata in METABRIC — composite `0.93525`, train AUROC `0.91457`, holdout AUROC `0.88500`, null200 p95 `0.56893`, perm_p `0.00498`.
  2. **`C45` (`C5_Structural_Formal_Identifiability`, `SCREENING_TOP_2`):** Exact 2-stratum Simpson reversal necessary & sufficient weight-shift algebraic criterion — composite `0.93249`, train AUROC `0.85185`, holdout AUROC `0.86056`, null200 p95 `0.57842`, perm_p `0.00498`.
  3. **`C23` (`C3_Combinatorial_2Gene_CoVulnerabilities`, `SCREENING_TOP_3`):** KRAS+KEAP1 vs KRAS+STK11 vs KRAS-only dual-axis stratification (ferroptosis shield + immune cold) — composite `0.92759`, train AUROC `0.92531`, holdout AUROC `0.88889`, null200 p95 `0.56764`, perm_p `0.00498`.
- **SymPy & Z3 SMT Verification:**
  - SymPy: `equal_weight_pooled_diff = s1H*w - s1L*w - s2H*w + s2H + s2L*w - s2L`, `two_by_two_interaction_delta11 = f00 - f01 - f10 + f11`.
  - Z3: `equal_weight_no_simpson_reversal = Z3_UNSAT_WRITER_REPORTED`, `simpson_reversal_unbalanced_witness = Z3_SAT_WITNESS_FOUND`, `two_by_two_superadditivity = Z3_UNSAT_WRITER_REPORTED`, `mantel_haenszel_stratum_dominance = Z3_UNSAT_WRITER_REPORTED`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`), including `F2_simpson_pooling_trap` (`within +0.08` -> `pooled -0.03`) and `F3_overlapping_cohort_double_count`.
- **Reproducibility:** Complete standalone Python script (`run_d54_wave5_circadian_simpson_pairs_autoresearch.py`, `sha256 = 35fc4888ac8ed941daddf063d7a385f85876add372ebd15382d44892a8a13a2e`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening scores are prioritization heuristics, not empirical proof:** Real-cohort subtype stratification (`D55`) and multi-organ circadian/EZH2 retrieval (`D56`) must independently test whether Simpson's reversal or 2-gene interactions actually materialize in human cohorts.
- **Un-timestamped bulk tumor RNA cannot measure 24-hour circadian phase (`C17`, `F7`):** Without surgical collection timestamps, bulk `PER1/PER2/PER3/CRY2/NR1D1` levels reflect steady-state transcriptional amplitude / co-regulation rather than circadian oscillation phase.
- **Overlapping cohort counts cannot be summed as distinct patients (`C50`, `F3`) and toy-formula monotonicity proofs do not establish biological causality (`C51`):** Both failure modes were explicitly planted and pruned in Round 1.

## Exploratory

- All outputs in `results/ext_d54_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).
