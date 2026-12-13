# Replay of a recent paper: DDR and TP53 co-mutation and survival on immunotherapy in NSCLC (cBioPortal, 2026-12-13)

*Written by a language model (Claude). Not human-checked. Research only; no clinical claim, no medical advice. Committed with the script before the run.*

## Paper
Ye B, Wu C, Quan X, Jia X, Yao L, Lei L, Chen X. "The value of DNA repair gene and TP53 co-mutation in predicting the response of non-small cell lung cancer to immunotherapy." Discover Oncology 2026;17(1):7. PMID 41489765, PMC12770177, [doi 10.1007/s12672-025-03775-7](https://doi.org/10.1007/s12672-025-03775-7). Identifiers and full text opened in PubMed and PMC on 2026-12-13. Corresponding group as printed: Department of Medical Oncology, The Sixth People's Hospital of Chengdu, China.

## Data (public, no login)
cBioPortal study `tmb_mskcc_2018` ("TMB and Immunotherapy (MSK, Nat Genet 2019)", Samstein et al., PMID 30643254), NSCLC subset (the paper says "350 patients ... from MSKCC ... obtained from cBioPortal"; the study has exactly 350 samples with CANCER_TYPE = Non-Small Cell Lung Cancer, one per patient; ONCOTREE LUAD 271 / LUSC 45 / other 34, the same split as the paper's Table 1). Six raw API files (about 24 MB), pinned by sha256 inside the script.

## Read before this rule was written
The paper in full (its own numbers are what is replayed). In the data only: attribute names and their value labels (OS_STATUS format, DRUG_TYPE labels, age groups), sample counts by cancer type, histology, sample type and panel, and the three gene-panel gene lists. **No mutation was cross-tabulated, no gene frequency, no group size, no survival value or time was looked at.**

## Cohort and patient selection rule (fixed before the run)
Samples with CANCER_TYPE = "Non-Small Cell Lung Cancer"; the lowest sample identifier per patient; patient needs OS_MONTHS and OS_STATUS ("1:DECEASED" = event, "0:LIVING" = censored, as in cBioPortal). Gene mutated = at least one row in the mutation file for the sample, restricted to the 341 genes common to the three panels. TMB = sample attribute TMB_NONSYNONYMOUS. OS = months from the first immunotherapy (the study's definition; the paper uses the same attribute).

## Known gaps, stated before the run
1. **The paper's DDR list (276 genes, its ref. 21) could not be retrieved.** A fixed proxy of 39 canonical repair/chromatin-remodelling genes present in the common panel is used instead (listed in the script, `DDR_PROXY`; it contains SMARCA4, ATRX, ATM, POLE, which the paper names as DDR genes; TP53 is handled separately, as in the paper, where TP53 counts as DDR). Group sizes will therefore differ from the paper's (75 / 98 / 58 / 119) and a mismatch is not evidence against the paper. The R3 and R4 verdicts concern the proxy definition.
2. **Internal inconsistencies in the paper, read before the run** (arithmetic on its own numbers, no data): (a) Table 2 univariate hazard ratios against the same reference are 1.339 for "TP53 wt / other DDR mut" and 1.136 for "TP53 mut / other DDR mut", i.e. the co-mutated group has the *lower* hazard (about 0.85 against the DDR+/TP53- group), whereas the text says it has significantly shorter OS (log-rank p = 0.034); (b) the medians quoted under Fig. 2 (8.0 and 13.0 months) are identical to the DDR-mutant and DDR-wild-type medians of Table 1; (c) the text gives a TMB hazard ratio of 1.820 (1.282-2.584) whereas Table 2 gives 0.956 (0.933-0.978). No verdict is attached to these; they are noted so that a failure to reproduce is read with them in mind.
3. The paper does not state its Cox covariates exactly (it says variables with p < 0.1 enter, but histology, p > 0.1, is in the table). The multivariable model here is fixed (below).
4. TMB is built from the mutation counts of the same panel, so TMB-versus-mutation comparisons are partly circular (R2 has a matched control for that reason).

## Claims replayed (the paper's own words, place in the paper)
- **R1** (Results, "Clinical characteristics", "Gene mutation analysis", Table 1): "350 patients"; TP53 mutations "62%" (217); "KRAS (35.42%), KEAP1 (20%), STK11 (20%), and EGFR (12.4%)"; "SMARCA4 (10%), ATM (6.57%), ATRX (5.14%), POLE (4.57%)"; 219 deceased (62.6%); median TMB 6.92; median OS "10.00 [3.00, 18.75] months".
- **R2** (Results; Table 1; Fig. 1): "DDR mutation status demonstrated a significant association with tumor mutational burden"; median TMB "3.33 ... for DDR wild-type patients and 8.65 ... for DDR mutant patients, with exact p < 0.001".
- **R3** (Results, Fig. 2; Abstract): "a log-rank test (p = 0.034) demonstrated that DDR+/TP53+ patients had significantly shorter OS compared with DDR+/TP53- patients. The median OS was 8.0 months for DDR+/TP53+ patients versus 13.0 months for DDR+/TP53- patients."
- **R4** (Results, Table 2; Abstract): "Multivariable analysis confirmed that the presence of co-mutations was an independent predictor of poor outcome"; multivariable HR 1.900 (1.208-2.988) for TP53 mut / other DDR mut against the group with neither.
- **R5** (Table 2): TMB univariate hazard ratio per unit 0.971 (0.954-0.988).
- **R6** (Table 2): PD-1/PD-L1 monotherapy versus combination, univariate HR 2.470 (1.256-4.857).

## Numeric decision rules (fixed)
- **R1.** Twelve items: n; nine percentages (tolerance 1.0 percentage point; the paper rounds to at most 0.5); deceased share (1.0 point); median TMB (0.3); raw median OS (1.0 month). REPRODUCED if all pass; PARTLY if at least 9 of 12; else NOT REPRODUCED. Feasibility: the tolerance exceeds the paper's own rounding and the cohort is the same data, so the ceiling is exact agreement; the script checks the selection code on a toy study.
- **R2.** Groups: DDR mutated = TP53 or any proxy gene mutated. Mann-Whitney on TMB (two-sided), AUC. Crude CONFIRMED if the DDR median is higher and p < 0.001. Matched control: 1,000 random sets of 39 other genes from the 341 (excluding the proxy list and TP53) plus TP53, accepted only if their "any mutated" share is within 3 points of the proxy's, up to 200,000 tries; p = share of random sets with AUC at least the proxy's (seed 20261213). CONFIRMED if crude passes and control p <= 0.05; CONFIRMED CRUDE ONLY, NOT SPECIFIC TO THE DDR LIST if control p > 0.05; CONTROL INCONCLUSIVE if fewer than 1,000 sets are accepted; NOT CONFIRMED if crude fails.
- **R3.** Among patients with at least one proxy-DDR mutation: A = TP53 mutated, B = TP53 wild type. Log-rank (two-sided p), Cox hazard ratio A vs B. CONFIRMED if HR > 1, log-rank p <= 0.05 and the matched permutation p <= 0.05; CONFIRMED CRUDE ONLY if the first two pass but the permutation does not; REFUTED if HR < 1 and p <= 0.05 (the opposite direction is significant); NOT CONFIRMED otherwise; INCONCLUSIVE if either group has fewer than 30 patients. Matched control: 10,000 permutations of the TP53 label within quintiles of TMB (the mutation-burden strata), statistic = observed minus expected deaths in A, one-sided p for A worse, seed 20261213. KM medians reported against 8.0 and 13.0 (within 3 months counts as matching; descriptive, no verdict of its own).
- **R4.** Cox on the four genotype classes (reference: no TP53 and no proxy DDR), univariate and multivariable (+ drug type with Combo as reference, histology LUAD/LUSC/other, TMB continuous; patients with missing TMB dropped). CONFIRMED if the multivariable HR of "TP53 and other DDR" is > 1 with Wald p < 0.05; REFUTED if < 1 with p < 0.05; NOT CONFIRMED otherwise; INCONCLUSIVE if that group has fewer than 30 patients.
- **R5.** Univariate Cox, TMB per unit (patients with TMB). CONFIRMED if HR < 1, p < 0.05 and the estimate lies inside the paper's CI 0.954-0.988; REFUTED if HR > 1 with p < 0.05; else NOT CONFIRMED.
- **R6.** Univariate Cox, PD-1/PD-L1 vs Combo. CONFIRMED if p < 0.05 and the estimate lies inside 1.256-4.857; REFUTED if HR < 1 with p < 0.05; else NOT CONFIRMED; INCONCLUSIVE if fewer than 10 combination patients.

## Feasibility check of the thresholds (planted signal, in the script self-test)
Synthetic survival (exponential, 35 % censoring), group sizes 119 vs 58, HR 1.6 (the paper's 13 vs 8 months): power of the crude two-sided log-rank in the right direction 0.68 (0.48 at 60 vs 40); one-sided false-positive rate at HR 1 about 0.03; the stratified permutation has a false-positive rate near 0.07 under no effect (150 repetitions) and detects a planted HR 1.8 at n = 1000; Cox equals a brute-force partial-likelihood maximiser with ties; planted HR recovered within 8 %. So a true effect of the paper's size is reachable at the paper's sample size but not with certainty (power 0.68): a NOT CONFIRMED on R3 is partly a power statement and is read that way.

## Not replayed
Time-dependent ROC (AUC 0.70/0.72/0.74), PD-L1 subgroup (supplement not read), the Fisher co-occurrence test and the oncoplot, the supplement. No progression or response data exist in cBioPortal for this study (the paper says so).

## Seeds and command
Seed 20261213 for all random draws. The input files are pinned by sha256 in the script.
```
python sim/cbioportal_outcome_ddr_tp53_replay.py --selftest
python -I -B sim/cbioportal_outcome_ddr_tp53_replay.py --run DATA_DIR --out results/cbioportal_outcome_ddr_tp53_replay_20261213_result.json
```
One run, one analysis. Any crash on a real-data detail is recorded in AMENDMENTS before any fix; no rule is changed after a result.
