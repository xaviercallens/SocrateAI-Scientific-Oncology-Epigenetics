Feedback read: REV-2026-12-13-08

# Replay of Ye et al. 2026: DDR and TP53 co-mutation and survival on immunotherapy in NSCLC (cBioPortal): the cohort numbers reproduce exactly, the headline survival claim does not (2026-12-13)

*Written on 2026-12-13 by a language model (Claude). Not human-checked. Research only; no clinical claim, no medical advice. Rules `protocol/CBIOPORTAL-OUTCOME-DDR-TP53-REPLAY-PREREG.md` and the AMENDMENTS entry of 2026-12-13, committed and pushed before the run (`0bcd9d0`); script `sim/cbioportal_outcome_ddr_tp53_replay.py` (self-test 12/12, six input files pinned by sha256); data: public cBioPortal study `tmb_mskcc_2018` (Samstein et al., Nat Genet 2019, PMID 30643254), NSCLC subset, no login. One run, one analysis (6 s, CPU), no script change after the run, no crash. Paper: Ye B, Wu C, Quan X, Jia X, Yao L, Lei L, Chen X, Discover Oncology 2026;17(1):7, PMID 41489765, [doi 10.1007/s12672-025-03775-7](https://doi.org/10.1007/s12672-025-03775-7).*

## Instructions 18-1 to 18-13 (carried over from 17-x and 16-13)
- 16-13 (feasibility before fixing a threshold): done. A planted-signal check is in the self-test and in the rule: power 0.68 at the paper's group sizes with HR 1.6, 0.48 at 60 vs 40, false-positive rate about 0.03 (crude) and about 0.07 (permutation); R1 tolerances exceed the paper's own rounding. A non-significant R3 is therefore partly a power statement, and is read so below.
- 15-12 (paths relative): done; log, result and facts contain no machine path (checked by grep).
- 13-11 (dry run of the launch command): the self-test and the run used the same interpreter and the same `-I -B` flags.
- Rule written and pushed before any outcome value was read (only labels, counts and panel lists beforehand); matched control with 10,000 permutations stratified by mutation burden (TMB quintile) and 1,000 matched random gene sets; script, amendment with sha256, relative paths, "written by a language model" line on each file.
- The numbered items 1 to 12 of the older rounds were not individually reopened in this task; those that I know of are applied as listed above. This is a limit, not a claim of full compliance.

## Verdicts (rule written before)
| Claim (paper's words, place) | Our measure | Verdict |
|---|---|---|
| **R1** cohort descriptives (Results, Table 1): 350 patients; TP53 62 %; KRAS 35.42; KEAP1 20; STK11 20; EGFR 12.4; SMARCA4 10; ATM 6.57; ATRX 5.14; POLE 4.57 %; 62.6 % deceased; median TMB 6.92; raw median OS 10.0 months | 350; TP53 62.00; KRAS 35.43; KEAP1 20.00; STK11 20.00; EGFR 12.29; SMARCA4 10.00; ATM 6.57; ATRX 5.14; POLE 4.57 %; 62.57 %; TMB 6.918; 10.0 months. 13 of 13 items within tolerance | **REPRODUCED** (to the patient, apart from EGFR 12.29 against 12.4) |
| **R2** "DDR mutation ... significant association with tumor mutational burden": medians 8.65 vs 3.33, p < 0.001 (Table 1, Fig. 1) | proxy DDR (or TP53) mutated, 77.4 % of patients: median TMB 8.81 vs 3.91, AUC 0.820, Mann-Whitney p 5e-18. 1,000 random 39-gene sets plus TP53, matched on the share mutated: mean AUC 0.811; share of random sets at least as high 0.374 | **CONFIRMED CRUDE ONLY, NOT SPECIFIC TO THE DDR LIST** |
| **R3** "DDR+/TP53+ ... significantly shorter OS compared with DDR+/TP53-", log-rank p = 0.034, medians 8.0 vs 13.0 months (Fig. 2) | proxy groups 106 (A) vs 54 (B): hazard ratio A vs B **0.88** (95 % CI 0.58-1.33), log-rank p 0.54; KM medians 13.0 vs 13.0 months; stratified permutation (TMB quintiles) p for A worse 0.185 | **NOT CONFIRMED** (direction opposite to the paper, not significant; power at these sizes about 0.65) |
| **R4** "co-mutation ... an independent predictor of poor outcome", multivariable HR 1.900 (1.208-2.988) (Table 2) | multivariable HR for TP53 + other DDR vs neither: **1.96** (1.23-3.11), p 0.004 (n = 350; TMB, drug type, histology in the model). Same model: TP53 alone 1.70 (1.17-2.47), DDR alone 1.51 (0.97-2.37) | **CONFIRMED** under the rule (see post hoc: it does not carry the claim made in the text) |
| **R5** TMB univariate HR per unit 0.971 (0.954-0.988) | 0.971 (0.955-0.988), p 0.0009 | **CONFIRMED** |
| **R6** PD-1/PD-L1 vs combination, HR 2.470 (1.256-4.857) | 2.438 (1.239-4.796), p 0.010, 21 combination patients | **CONFIRMED** |

Univariate Cox against the same reference (paper in brackets): TP53 only 1.53 (1.676), DDR only 1.21 (1.339), both 1.06 (1.136). The paper's own pattern, that the co-mutated class has the lowest hazard of the three, is reproduced; the proxy group sizes (79 / 111 / 54 / 106) differ from the paper's (75 / 98 / 58 / 119).

## Reading
The data are the same as the authors' (R1, R5, R6 match to the second decimal). What does not hold is the sentence of the abstract that DDR+/TP53+ patients do worse than DDR+/TP53- patients: with our proxy definition the hazard ratio is below 1, and so are the paper's own univariate numbers (1.136 vs 1.339 against the same reference, about 0.85). The "independent predictor" statement (R4) passes only because the reference group (neither gene mutated) has the lowest TMB and TMB is protective in this cohort; the HR is similar for every genotype class that has any mutation.

## Not checked
Time-dependent ROC, the PD-L1 subgroup, the Fisher test and the oncoplot, the supplement. The paper's exact 276-gene DDR list (its ref. 21) could not be retrieved, so the DDR groups use a 39-gene proxy fixed before the run; group sizes differ and the R2 to R4 verdicts concern the proxy. No result with the authors' list was obtained.

## Limits
- Proxy DDR list (above): a failure on R3 does not show that the authors' own grouping gives no difference. Their own Table 2 nevertheless points the same way as ours.
- Power: about 0.65 at 106 vs 54 for HR 1.6; the confidence interval of R3 (0.58-1.33) includes the paper's implied effect only at its upper end (1.33 < 1.6), so a hazard ratio of 1.6 is unlikely here but smaller harms are not excluded.
- OS is time from the first immunotherapy in a retrospective single-centre cohort of mixed treatment (94 % PD-1/PD-L1 monotherapy); no response or progression data exist in cBioPortal. Association only, no causal or treatment statement.
- TMB and mutation status come from the same panel, so R2 is partly circular; this is why a matched random-gene control was fixed.
- The paper's TMB hazard ratio is reported inconsistently (1.820 in the text, 0.956 in Table 2); R5 compared against the univariate Table 2 value.

## Post hoc (after the verdicts; changes none; script `sim/cbioportal_outcome_ddr_tp53_posthoc.py`)
- Among the 160 proxy-DDR-mutated patients, TP53 mutated (106) vs wild type (54): unadjusted HR 0.88 (0.58-1.33), p 0.55; adjusted for drug type, histology and TMB 1.36 (0.86-2.17), p 0.19. Direction flips once TMB is included; neither is significant.
- Median TMB rises with class: neither 3.9, TP53 only 5.9, DDR only 7.8, both 14.4 (TP53+ vs TP53- among DDR+: 14.4 vs 7.8). The survival comparison of A and B is therefore a comparison of different TMB levels, and TMB itself has HR 0.971 per unit; this is the likely reason the crude and adjusted directions differ. This is an interpretation, not a tested mechanism.
- Hypothesis for the authors, not tested: the Fig. 2 medians (8.0, 13.0) equal the DDR-mutant and DDR-wild-type medians of Table 1, which may mean the figure and the text were mixed up. Worth asking them.
