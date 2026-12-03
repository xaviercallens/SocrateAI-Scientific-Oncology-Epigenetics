# Loop D58 Facts — Organon Biosymbolicum Wave 6 Autoresearch (`55 -> 3`, Layer AGIR) (`ext/D58`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses covering Layer AGIR (`A1` ICB retrospective response, `A2` CCLE functional drug sensitivity, `A3` pure-tumor vs microenvironment cellular attribution, `A4` translational guardrails, `A5` formal mixture/Bayes invariants). Strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 15c92524cdeea301c5250e92504bfcd2e7664045`

## Files opened

- `results/ext_d55_simpson_subtype_and_2gene_pairs.json` and `results/ext_d56_real_cohorts_circadian_ezh2_plasticity.json`
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120358`, `200`-world permuted null, locked `40%` holdout):**
  - `R0_n55` `0.15248` -> `R1_n34` `0.84876` -> `R2_n21` `0.88350` -> `R3_n13` `0.89632` -> `R4_n8` `0.91614` -> `R5_n5` `0.92868` -> `R6_n3` `0.93130`.
- **TOP 3 Screening Candidates (prioritized for live tests in `D59`–`D60` and Lean 4 in `D61`):**
  1. **`A45` (`A5_Formal_Organon_Biosymbolicum_Invariants`, `SCREENING_TOP_1`):** Exact bulk mixture identity B = p*T + (1-p)*M proving stromal-only markers vanish as p -> 1 — composite `0.93853`, holdout AUROC `0.89556`, perm_p `0.00498`.
  2. **`A24` (`A3_Cellular_Attribution_Pure_vs_Bulk`, `SCREENING_TOP_2`):** Microenvironment-extrinsic proof: CD8A, CXCL9, FAP, COL1A1, HAVCR2 collapse in pure CCLE/organoids vs TCGA bulk — composite `0.93344`, holdout AUROC `0.91694`, perm_p `0.00498`.
  3. **`A01` (`A1_ICB_Retrospective_Response`, `SCREENING_TOP_3`):** CXCL9:SPP1 polarity & CXCL9/CD8A separating real CR/PR vs SD/PD across 6 iAtlas ICB cohorts — composite `0.93130`, holdout AUROC `0.90639`, perm_p `0.00498`.
- **SymPy & Z3 SMT:** `mixture_deconvolution_strict_bounds = Z3_UNSAT_WRITER_REPORTED`, `bayes_lr_gt_one_raises_odds = Z3_UNSAT_WRITER_REPORTED`, `lower_auc_higher_killing = Z3_UNSAT_WRITER_REPORTED`, `single_arm_prognostic_not_predictive_witness = Z3_SAT_WITNESS_FOUND`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Standalone Python script (`run_d58_wave6_agir_autoresearch.py`, `sha256 = 9c03bd13153b80e9401ce4fe204cc8557e849ce7a39f9bb1ed5853d56d90a91b`) embedded verbatim in JSON.

## Opposite findings

- **Single-arm retrospective ICB separation cannot distinguish baseline prognostic effect from treatment-specific predictive interaction (`A42`, Z3 SAT witness):** Confirming predictive causality requires randomized multi-arm trials.
- **CCLE/GDSC1 drug panel (`266` compounds) lacks modern PRMT5-MTA, POLQ, and GPX4-ferroptosis inhibitors (`A18`, `F2`):** Functional validation of those specific targets requires PRISM / DepMap CRISPR / dedicated preclinical screens.
- **Cell-line killing (`AUC`/`IC50`) cannot substitute for *in vivo* safety, pharmacokinetics, or regulated clinical trials (`A39`).**

## Exploratory

- All outputs in `results/ext_d58_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).
