Feedback read: REV-2026-12-13-08

# Replay of an ESCC tumour-microenvironment paper (Zhao et al., Nat Commun 2026): 5 of 6 statements on cell-state abundance hold under the paper's own test; one fails by a hair (2026-12-13)

*Written 2026-12-13 by a language model (Claude). Not human-checked. Research only; no clinical statement. Rules `protocol/TUMOUR-MICROENVIRONMENT-ESCC-CX3CR1-REPLAY-PREREG.md` and the AMENDMENTS entries of 2026-12-13, committed and pushed before the run (`06c4291`); script `sim/tumour_microenvironment_escc_cx3cr1_replay.py` (self-test 8/8, input file pinned by sha256); data GEO GSE314906, `GSE314906_whole_obs.csv.gz` (per-cell metadata, 750,132 cells, 52 patients, 81 samples). One run, one analysis, 76 s on CPU. Paper: Zhao Y, Zhang R, Li Y, Liu S, ..., He Z, Li Y, Liu Z. Nature Communications 2026, PMID 42768014, PMC13594305, [doi 10.1038/s41467-026-76959-6](https://doi.org/10.1038/s41467-026-76959-6).*

## Verdicts (rule written before)
Test as in the paper: two-sided unpaired rank-sum, post versus pre, per response group, Benjamini-Hochberg across the 20 T/NK clusters (7 types for R4); "significant" = adjusted p < 0.05. Shares in percent of the T/NK compartment (clusters) or of all cells (types). delta = median post minus median pre, in percentage points.

| Claim (paper's words, place) | Verdict | Key numbers (R = responders; NR = non-responders) |
|---|---|---|
| **R1** three cytotoxic CD8 clusters "significant increases ... in responders but not in non-responders" (Fig. 3c) | **NOT CONFIRMED** (2 of 3) | ANXA1: R adj p 0.0003, delta +3.6; NR 0.64. CCL5: R 0.030, +1.9; NR 0.25. **GZMK: R 0.076 (raw p 0.045), delta +3.4**; NR 0.64. |
| **R2** exhausted CD8_CXCL13 and CD8_TYMS "significantly decreased ... in responders but not in non-responders" (Fig. 3c, abstract) | **CONFIRMED** | CXCL13: R 0.0039, delta -5.6; NR 0.94. TYMS: R 8e-6, -2.2; NR 0.80. |
| **R3** CD8_CX3CR1 "did not show significant change in relative abundance" (Results) | **CONFIRMED under the rule as written** (the script printed NOT CONFIRMED: coding error, see below) | R adj p 0.28 (delta +0.4); NR 0.67 (delta 0.0). Planted-signal power 0.99 (R), 0.81 (NR). |
| **R4** fibroblast and endothelial up, myeloid, plasma and T/NK down after treatment, "more pronounced in responders" (Fig. 1d) | **CONFIRMED** | All five significant in R in the stated direction (adj p 6e-7, 4e-7, 0.0016, 0.0008, 1e-4); more pronounced in R for 4 of 5 (plasma: NR change -6.6 against -3.5 in R). Deltas in R: +25.7, +9.7, -7.6, -3.5, -26.2. |
| **R5** Treg_LTB and Treg_TNFRSF4 "decreased during treatment, with a more pronounced reduction in responders" (Suppl. Fig. 5e) | **CONFIRMED** | LTB: R 0.0033, -2.4; NR -1.8. TNFRSF4: R 8e-6, -8.3; NR -1.7. |
| **R6** T_Mito "increased during treatment, particularly in responders" | **CONFIRMED** | R 1e-5, +3.9; NR +1.7. |

**Label-permutation control** (pre/post labels permuted among the samples of each response group, 2,000 draws): the number of claimed features significant in R is 2, 2, 5, 2, 1 for R1, R2, R4, R5, R6; permutation p 0.001, 0.0005, 0.0005, 0.002, 0.002. Chance does not give these counts. **Planted-signal check** (3-fold change planted in pre-treatment samples bootstrapped to the real sizes): power in R of 0.87 to 1.00 for every target except CD8_CXCL13 (0.74); in NR 0.27 to 1.00 (fibroblast 0.27, CXCL13 0.45).

## Reading
- **The paper's abundance statements mostly reproduce from the authors' own labels**: a strong post-treatment rise of fibroblasts and endothelium with a fall of T/NK, myeloid and plasma cells, lower exhausted CXCL13 and TYMS CD8 states and Tregs, and higher ANXA1/CCL5 cytotoxic states in responders.
- **R1 fails on one cluster by a small margin** (GZMK, adjusted p 0.076 against 0.05, 20-cluster BH). The paper does not say across which set of clusters it adjusted; with a smaller set it could pass (post hoc, below). NOT CONFIRMED is not a refutation.
- **The title and abstract claim that CX3CR1+ CD8+ T cells *increase* in responders is not what the abundance data show**: the cluster CD8_CX3CR1 does not change (R3), as the paper's Results itself says. The abstract's claim concerns TCR clonotypes (scTCR-seq), which are not in the deposited table and **were not tested**. So the headline of the title rests on data not replayed here.
- **"But not in non-responders"**: NR has 13 to 16 samples; power there is lower, so "not significant in NR" is weaker evidence than "significant in R" (rule kept, power reported).

## Coding error disclosed (after the run, before any fix)
The script's `evaluate()` tests a field that is `None` for R3 and therefore always printed R3 NOT CONFIRMED; the written rule was not coded and the self-test did not assert R3. The result file's numbers are unaffected. R3 above is the written rule applied to those numbers. The script was not edited after the run; the error is in `protocol/AMENDMENTS.md` (entry "after the run"). Other claims do not use that field.

## What was not checked
TCR clonotype statements (title, abstract), mutation and neoantigen statements, epithelial Gp1/Gp2 groups, viral RNA, CXCL12/CXCR4 expression, mIF, peripheral blood and mouse validations (no deposited table; the h5ad is 25 GB). Cluster identities were taken as labelled by the authors. Whether the clusters are real was not examined.

## Limits
Unpaired test as in the paper although 29 patients are paired; shares are compositional (one cluster rising lowers others); needle biopsies; one cohort, one centre; authors' labels and response (Mandard) used as given; sample counts match the paper (R 22/19, NR 16/13, 25/16/11 patients), so no selection difference was found; cells labelled T with B_ or Plasma_ cluster names (mixed labels) were excluded from the T/NK denominator (my rule; the paper does not say).

## Post hoc (not part of the rule; no verdict changed)
- GZMK in R: raw p 0.045; BH over the 10 CD8 clusters only: 0.065. Still above 0.05.
- Paired signed-rank test on the 16 R and 13 NR patients with both samples (unadjusted p): ANXA1 R 0.0013, NR 0.45; CCL5 R 0.021, **NR 0.0017**; GZMK R 0.058, NR 0.45; CXCL13 R 0.0001, NR 0.59; TYMS R <0.0001, NR 0.89; CX3CR1 R 0.083, NR 0.84; Treg_LTB R 0.021, NR 0.027; Treg_TNFRSF4 R 0.0001, NR 0.011; T_Mito R 0.0001, NR 0.008. So under a paired test CCL5, the Tregs and T_Mito also change in NR ("not in non-responders" would not hold for CCL5), while the R-versus-NR contrast of ANXA1, CXCL13 and TYMS stays clean.
- Other clusters significant in R in the exploratory table of the result file (BH, 20 clusters): CD8_FOS +9.4, CD8_IFIT1 -1.6, T_Prolif -2.5, T_Ribo +2.2; none in NR. Not hypotheses of the paper's text beyond CD8_FOS (also stated by the authors).

## Instructions 18-1 to 18-13 (carried over from 17-x, 16-13)
- **Feedback read line** at the top: done. **16-13 feasibility**: planted-signal power computed on pre-treatment samples before the rule was fixed; a 2-fold plant would have made R3 unconfirmable, so 3-fold was registered; R2 cannot be REFUTED by the rule (CXCL13 power 0.74 in the run, 0.69 in the pilot), said in advance. **Matched control** (label permutation, 2,000 draws): done. **Baseline as null / no model here**: not applicable (no model); the permutation is the null. **No gene panel**: no random-panel control needed. **Paths relative, no account names or addresses** (15-12): checked on every new file and the log. **Launch tested by a dry import** in isolated and non-isolated mode (13-11): done. **Constant columns** (11-2): p set to 1 and AUC 0.5, tested in the self-test. **Search the result file before writing "not computed"** (10-6): done. **First paragraph matches the table**: checked against the JSON. **Partial results per unit of work** (11-3): not needed for a 76 s run on one table. **Shares near a threshold** (11-4): GZMK stated as 0.076 against 0.05. Instructions on Lean, GPU, OrgaSim-Topo, CellGemma: not applicable.
