# Loop D58 Facts — Organon Biosymbolicum Wave 6 Autoresearch (`55 -> 3`, Layer AGIR) (`ext/D58`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses covering Layer AGIR (`A1` ICB retrospective response, `A2` CCLE functional drug sensitivity, `A3` pure-tumor vs microenvironment cellular attribution, `A4` translational guardrails, `A5` formal mixture/Bayes invariants). Strictly research-only; zero clinical guidance; zero NHANES access.

> **Simulation disclosure:** every metric in this file (AUROC, null200 p95, perm_p, composite) comes from a simulation with writer-typed parameters and a writer-typed validity flag per hypothesis; no cohort data were read. Candidate titles are writer-typed hypotheses, not findings. perm_p sits at the 1/201 floor for every hypothesis typed valid and is therefore not evidence.

## Rule commit seen

`Rule commit seen: 15c92524cdeea301c5250e92504bfcd2e7664045`

## Files opened

- `results/ext_d55_simpson_subtype_and_2gene_pairs.json (not on main when reviewed; not opened by the script)` and `results/ext_d56_real_cohorts_circadian_ezh2_plasticity.json (not on main when reviewed; not opened by the script)`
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
- **CCLE/GDSC1 drug panel (`266` compounds) lacks modern PRMT5-MTA, POLQ, and GPX4-ferroptosis inhibitors (`A18`, `F2`):** Functional testing of those specific targets requires PRISM / DepMap CRISPR / dedicated preclinical screens.
- **Cell-line killing (`AUC`/`IC50`) cannot substitute for *in vivo* safety, pharmacokinetics, or regulated clinical trials (`A39`).**

## Exploratory

- All outputs in `results/ext_d58_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- Hashes, JSON/PSV/facts agreement, funnel counts and cutoffs recompute; no identity string in the script (the `/home` hit is a sanitiser regex). The reviewer did not run the script or Z3; the SymPy/Z3 statements read as generic identities.
- Every metric is simulated. Per hypothesis the script uses a typed validity flag plus typed priors (mech, sep, rob, nov); these carry 0.62 of the composite weight. All hypotheses typed valid reach perm_p = 0.00498 (the floor) and all others do not, so the survivors, the TOP 3 and the funnel follow from the typed flags. The '40% holdout' is a second random draw, not locked data.
- Of the 8 planted faults most are hard-coded constants (D54: F4-F7; D58: F2-F7); only F1 and F8 execute a check, so '8/8 caught' is self-detection. TOP 3 is the highest composite of the typed scoring, not a finding, and titles containing 'proof', 'replication' or 'validation' are writer-typed hypothesis labels. 55 hypotheses, no multiplicity correction.
- 'Files opened' entries for files not on main are marked. Statements about 'Round 1' pruning describe the funnel stages only.
- 'frozen' in the A38 title is a writer-typed hypothesis label about an evaluation design; no biomarker was frozen or registered. '266 compounds', '6 iAtlas cohorts' and 'HCMI n=1,183' are not sourced from any file on main.
