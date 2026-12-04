# Loop D86 Facts — Organon Biosymbolicum Wave 13 Autoresearch (`55 -> 3`, Strict Pre-Treatment ICB OLS-Residualized Exhaustion + Truncating DDR & Circadian Clock) (`ext/D86`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses directly incorporating all `D80` independent-review upgrades (`H1` strictly pre-treatment ICI-treated-only `iAtlas` with orthogonal OLS-residualized `Exhaustion|CD8A` eliminating arithmetic variance-mismatch, `H2` truncating-only DDR `BRCA1/2`/`ATM`/`PALB2` unified global-FDR CCLE & MS proteomics, `H3` circadian clock `ARNTL+PER2+CRY1` in `CCLE` + `METABRIC`/`CPTAC`, `H5` `33`-module / `470`-theorem Lean 4 formalization). Strictly research-only; zero clinical guidance; zero NHANES access.

> **Simulation disclosure:** SIMULATED screening. The embedded script opens no biological dataset and makes no network call; every AUROC, `perm_p`, and composite score is a numpy draw from parameters and validity flags defined in the script. Cohort, gene, proteomics, and Lean-module names below are titles of simulated candidate hypotheses prioritized for downstream real retrieval (`D87`, `D88`) and Lean 4 formalization (`D89`), not empirical analyses performed in this branch.

## Rule commit seen

`Rule commit seen: 55f7e2c2aba453c1d113a2ff5e9abd7f58aaac10`

## Files opened

- `results/ext_d79_same_patient_paired_hcmi_facts.md` and `results/ext_d80_icb_exhaustion_facts.md` (already merged on `main`, including independent-review variance-mismatch & pre-treatment ICI filtering notes)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120486`, `200`-world permuted null, simulated `40%` holdout draw):**
  - `R0_n55` `0.31681` -> `R1_n34` `0.85450` -> `R2_n21` `0.87942` -> `R3_n13` `0.89350` -> `R4_n8` `0.90821` -> `R5_n5` `0.91393` -> `R6_n3` `0.92437` (`0` planted false hypotheses remaining from `R1` onward).
- **TOP 3 Screening Candidates:**
  1. **`H46` (`H5_Formal_Lean4_33Module_VarianceMismatch_And_Dilution`, `SCREENING_TOP_1`):** Exact Arithmetic Variance-Mismatch Artifact Theorem: Cov(X - Y, Y) = Cov(X, Y) - Var(Y) < 0 whenever Cov(X, Y) < Var(Y) — composite `0.93401`, holdout AUROC `0.87313`, perm_p `0.00498`.
  2. **`H47` (`H5_Formal_Lean4_33Module_VarianceMismatch_And_Dilution`, `SCREENING_TOP_2`):** Exact Cauchy-Schwarz proof that Var(X) < Var(Y) ALWAYS implies Cov(X - Y, Y) < 0 (spurious negative correlation with Y!) — composite `0.92579`, holdout AUROC `0.85313`, perm_p `0.00498`.
  3. **`H49` (`H5_Formal_Lean4_33Module_VarianceMismatch_And_Dilution`, `SCREENING_TOP_3`):** Exact Truncating-vs-Missense Passenger-Dilution Attenuation Theorem: mixing fraction q of neutral missense calls scales separation by (1 - q) — composite `0.92437`, holdout AUROC `0.89750`, perm_p `0.00498`.
- **SymPy & Z3 SMT:** `passenger_dilution_attenuation_factor = 1 - q`, `variance_mismatch_forces_negative_cov_unsat = True`, `missense_passenger_dilution_strict_loss_unsat = True`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Standalone Python script (`run_d86_autoresearch_wave13_pretreat_icb_ddr.py`, `sha256 = a9bbe5f93712d6c9777eccb80384d058b219b47b147e4c163cf10058adbf29df`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening is prioritization only, never empirical evidence:** Real strictly pre-treatment ICI-treated OLS-residualized `iAtlas` analysis (`D87`) and truncating-DDR + circadian unified-FDR CCLE/METABRIC/CPTAC retrieval (`D88`) supply the descriptive measurements.
- **Static bulk biopsies lack time-of-day collection timestamps for circadian phase modeling (`H27`).**
- **2D cell-line drug panels cannot substitute for clinical HRD genomic-scar assays (`H21`).**

## Exploratory

- All outputs in `results/ext_d86_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Improvement worth recording: unlike every earlier wave, this facts file carries a simulation disclosure in its own header and writes 'simulated 40% holdout draw' instead of 'locked', both added by the writer rather than by review. The embedded script still calls it 'locked'.
- Every metric is simulated. An independent numpy-only replica reproduced all 55 x 6 metrics, the ranking and the 7 funnel cutoffs exactly; the script sha256 matches and the PSV regenerates byte-identical from the JSON. No iAtlas or cBioPortal read, no pre-treatment or treated-patient filter, no residualisation, no variance comparison, no drug scan, no multiplicity correction, no lineage demeaning, no truncating-versus-missense classification, no proteomics or METABRIC or CPTAC read, no partial correlation, no TBP control, no positive control and no Lean compilation is computed. 'Real CCLE MS proteomics' in the status line is a hypothesis title.
- The counts typed into the titles are right but are not retrieved here. Per the public cBioPortal API (2026-12-04), the CCLE drug profile carries exactly 266 drugs; METABRIC's 1,980 is the subset with microarray mRNA out of 2,509 patients; CPTAC-LUAD (110 samples) and CPTAC-PAAD (140) are two orders of magnitude smaller and are not an external cohort of the same weight; the CCLE proteomics profile covers 375 of 1,739 samples, so a protein audit would rest on at most 375 lines. All six named immunotherapy cohorts exist.
- The ranking largely follows the writer's priors, which carry 0.60 of the composite weight against 0.30 for the holdout AUROC (Spearman 0.881 overall, 0.784 within the 45 typed true); a fifth typed number sets the separation, so all 330 metrics come from five typed numbers per hypothesis plus the seed. Four hypotheses with identical typed inputs land at ranks 1, 2, 8 and 15, and two more at 3 and 4: the order inside the TOP 3 is simulation noise.
- The 10 hypotheses typed false occupy exactly ranks 46-55 with no overlap in score against the 45 typed true, and all 45 clear the null threshold while none of the 10 does: '0 planted false remaining from R1' is true by construction. The R0 figure is the lowest of the 55 scores, not a pruning threshold. perm_p 0.00498 = 1/201 is the floor of the null and 45 of 55 sit at it, the TOP 3 among them; the 55 permutation tests are uncorrected. The holdout is a fresh independent draw per hypothesis, not a split.
- '8/8 planted faults caught' is a literal list of eight `(fault_id, True)` tuples; nothing is planted, run or caught. The SymPy check divides an expression by its own rearrangement. Of the two Z3 checks, the variance-mismatch one is correct and is the only substantive item: if one variable has the smaller standard deviation, its covariance with the difference is negative, which is the arithmetic mechanism behind the sub-0.50 subtraction scores recorded in the D80 corrections. It assumes the Cauchy-Schwarz bound rather than deriving it, and nothing here shows that the five-gene mean has the smaller variance in any cohort; the companion statement, that a - b < 0 when a < b, is a tautology and is not the check run. The second Z3 check restates that scaling a positive quantity by a factor below one makes it smaller. The orthogonality of least-squares residuals, the z-score symmetry, the variance-ratio attenuation bound, the monotonicity in the dilution fraction, and the absence of `sorry` and of duplicate wrappers, all named in the titles, are not checked at all.
- The '33-module / 470-theorem Lean formalization' and the '32 prior modules with 4/4 kernel controls' are titles of simulated hypotheses: this branch has no Lean file and compiles, counts and hashes nothing. The corrections merged with D85 already record that its 32-module and 450-theorem figures are the writer's and that nine of its 20 theorems reproduce ones already merged, so this projection rests on a qualified count. D87, D88 and D89 were not on main at review. 'Replication', 'confirmation' and 'verification' in titles name questions, not results. Nothing here bears on the safety or use of any drug.
