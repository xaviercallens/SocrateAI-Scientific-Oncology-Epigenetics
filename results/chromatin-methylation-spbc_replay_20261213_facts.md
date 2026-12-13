Feedback read: REV-2026-12-13-08 (instructions 18-1 to 18-13, carried from 17-x and 16-13; what was done is listed at the end)

# Replay of a 2026 methylation paper (second primary breast cancers, GSE302010): the DMS count, the direction and the epiTOC difference reproduce; the CpG-density pattern does not belong to the true labels (2026-12-13)

*Written 2026-12-13 by a language model (Claude). Not human-checked. Research only; no clinical claim. Rule `protocol/CHROMATIN-METHYLATION-SPBC-REPLAY-PREREG.md` and AMENDMENTS entry of 2026-12-13, committed and pushed before the run (`a04f21c`); script `sim/chromatin-methylation-spbc_replay.py` (self-test 13/13, five input files pinned by sha256); GEO GSE302010. One run, one analysis, 373 s on CPU. Paper: "Distinct epigenetic alterations and accelerated mitotic aging define second primary breast cancers", Scientific Reports 2026, PMID 42204273, [doi 10.1038/s41598-026-54795-4](https://doi.org/10.1038/s41598-026-54795-4) (full text read in PubMed Central, PMC13444104).*

## Verdicts (rule written before)
| Claim | Paper | Replay | Control | Verdict |
|---|---|---|---|---|
| R1a DMS count (|diff| >= 0.15, Welch p < 0.05) | 11,321 | **11,188** (ratio 0.988) | window 0.8-1.2 | **CONFIRMED** |
| R1b "not random" | - | 11,188 | 1,000 within-batch relabelings: mean 2,738, 95th centile 6,948, max 13,081; p = **0.005** | **CONFIRMED** (see feasibility: the check failed) |
| R1c hypo > hyper | 6,990 / 4,331 (61.7 % hypo) | **6,911 / 4,277** (61.8 % hypo) | - | **CONFIRMED** |
| R1d after FDR | 1,743 | **1,678** (BH over all probes; ratio 0.96) | window 0.5-1.5 | **CONFIRMED** |
| R2 epiTOC higher in SPBC | P = 0.028; age-adjusted 0.026 | **P = 0.0282** (exact Wilcoxon, AUC 0.714); age-adjusted **0.0326**; medians 0.184 vs 0.157; 338 of 385 CpGs present | - | **CONFIRMED** |
| R2s epiTOC specific | - | AUC 0.714 | 2,000 matched random sets: mean 0.491, sd 0.031, 95th centile 0.544; share >= observed 0.0005 | **SPECIFIC** |
| R3 hyper-DMS at high CpG density, hypo-DMS at low (density proxy) | enrichment in dense / promoter vs open sea | hyper rank 0.640, hypo rank 0.394 | mean-beta matched sets: 0.433 and 0.419; both p = 0.0005 | **CONFIRMED** by the rule, but see the next section |

## Feasibility checks (16-13), reported plainly
- **F1 (R1b) FAILED.** With +0.20 planted at 3,000 probes under batch-respecting pseudo-labels, the within-batch permutation gave p = 0.16-0.34 in all 5 trials (about 70-80 % of the planted probes were found, but the null is wide: 95th centile about 6,000-8,000 DMS). So a **NOT CONFIRMED** on R1b would have been INCONCLUSIVE by the rule; the CONFIRMED verdict is not gated by this check. It stands (p = 0.005), but this test is weak: 13 SPBC samples all sit on one array, so only 27,132 batch-respecting labelings exist and many resemble the true one. A part of the failed check is the real SPBC/FPBC signal leaking into the pseudo-labels (they overlap the true labels); that was not separated in the rule.
- F2 (R2, R2s) passed: 10/10 trials p <= 0.05 and share <= 0.05 at a planted 1.2 SD shift. F3 (R3) passed: 5/5.

## Important, in the rule's own outputs
- **The density pattern (R3) is not specific to the true labels.** In 1,000 within-batch relabelings, the DMS set of a *random* labeling reaches the observed hyper density rank in 53 % of draws and the observed hypo rank in 33 %. Whatever labels are used, hyper-DMS sit at denser probes than random probes of the same mean methylation. The R3 verdict (CONFIRMED) is the rule's, against mean-beta-matched random probes, and it agrees with the paper's description, but it does not show that SPBC vs FPBC drives it.
- **Batch is confounded with group** (all 13 SPBC on Array 1; 6 FPBC on Array 1, 23 on Array 2). The deposited matrix is ComBat-corrected by the authors; the correction cannot be checked here. Within Array 1 only (13 vs 6), the epiTOC difference is still there: AUC 0.82, exact p = 0.029.
- **Labels.** GEO titles (13 SPBC / 29 FPBC) are used; the annotation file gives 14 / 28 (sample JW-SBC-13 differs). With the annotation labels the epiTOC p is 0.046 (AUC 0.69).
- **Test choice.** Welch 11,188; Student 11,671; Mann-Whitney 11,222: the count does not depend on the per-site test. "BH over the DMS only" gives 11,188 (all, by construction) and is not a measure.
- **R2 test.** A Welch t-test on the same scores gives p = 0.128 (scores are non-normal, Shapiro p 0.001 and 0.00009), so the result depends on the rank test the paper names.

## Post hoc (not part of any verdict)
- The match to the paper is close for every number (count 1.2 % lower, FDR count 3.7 % lower, epiTOC p 0.0282 against 0.028), which suggests the same test, filters and data as the authors, but the deposited matrix is the authors' own normalised one: this replay checks their analysis step from that matrix, not the arrays' raw processing, the probe filtering or the ComBat step.
- Relation to our work (descriptive only; our model makes no prediction for this comparison). The 338 epiTOC CpGs (Polycomb-target promoters, unmethylated in fetal tissue) have mean beta 0.17 in FPBC and 0.21 in SPBC; 70 % (FPBC) and 61 % (SPBC) of their beta values are below 0.2, and under 1 % are above 0.8. They are mostly in a low-methylation state, with a shift of the mean of 0.04 and not a switch of individual CpGs to the high state in these bulk tumours. Our switch model (`results/switch_dynamics_20261212_log.txt`) has a low state near m = 0.05 and a high state near 0.5 in model units; bulk-tissue betas are mixtures over cells and cannot show bistability of single loci, so no comparison with the model's thresholds is made.

## Not checked
DMR analysis (DMRcate), GO enrichment, transcription-factor binding sites and ENCODE ChIP-seq, TCGA validation cohort, expression, proteomics, survival; real CpG-island / promoter labels (a density proxy was used); the paper's exact per-site test (not named); raw IDAT processing and the ComBat step.

## Limits
42 tumours, one institution; batch confounded with group; one sample labelled differently in two GEO files; F1 failed; epiTOC list taken from the EpiMitClocks package (338 of 385 CpGs present on the deposited matrix), not from the paper's supplement; random sets match only mean methylation and density, not Polycomb biology.

## Instructions 18-1 to 18-13 (carried from 17-x, 16-13)
- Rule, matched random controls, seeds and exact command written and pushed before the run; one run; no rule changed after the result (16-13 / 12-9).
- Feasibility by planted signal before the thresholds were fixed (16-13); its failure for R1b is reported above, not hidden.
- Constant or zero-variance probes are flagged and not counted (tested; none among the candidates); probes and CpGs matched by id, sample columns by name, tested with a permuted probe order (14-4); stages logged and the result file rewritten after each stage (13-3).
- Simpler-test caveat (12-10): the per-site test is not named in the paper; Student and Mann-Whitney counts are reported, and a count difference would not have been a refutation.
- Accession and sha256 named (12-9); no machine paths in committed files (15-12); p-values are reported on the side of their threshold (11-8). Items of 18-x about ODE solvers, held-out cohorts and Lean packages do not apply to this replay.
