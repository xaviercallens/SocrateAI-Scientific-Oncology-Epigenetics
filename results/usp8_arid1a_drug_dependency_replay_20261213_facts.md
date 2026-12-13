Feedback read: REV-2026-12-13-08

# Replay of Saito et al. 2025: USP8 as a dependency of ARID1A-deficient ovarian cancer lines is not seen in DepMap 24Q4 (2026-12-13)

*Written on 2026-12-13 by a language model (Claude). Not human-checked. Research only; no clinical claim, no treatment advice. Rule `protocol/USP8-ARID1A-DRUG-DEPENDENCY-REPLAY-PREREG.md` and AMENDMENTS entry of 2026-12-13, committed and pushed before the run (`30c8944`); script `sim/usp8_arid1a_drug_dependency_replay.py` (self-test 9/9; three input files pinned by sha256). One run, one analysis (75 s, no crash, no rule changed). Paper: Saito et al., npj Precision Oncology 2025;9:69, PMID 40074856, doi 10.1038/s41698-025-00850-8. Data: DepMap 24Q4 Public, figshare article 27993248 (CRISPRGeneEffect, Model, damaging-mutation matrix).*

## Instructions 18-1 to 18-13 (carried over from 17-x and 16-13)
Followed as in the earlier replays of this day: rule, script and amendment committed and pushed before the run; data files pinned by sha256; identifiers opened at the source (PubMed, PMC full text, figshare file list); matched random control for R4 (10,000 draws) and a permutation null for R1 and R2; sample sizes, seeds, thresholds and limits stated; post hoc observations in a separate section; verdicts only from the rule. Instruction 16-13: a planted-signal feasibility check was written into the rule before the run (a -0.4 shift at n = 15 vs 44, SD 0.3 assumed, passes R1 in 166 of 200 simulated draws; a -0.3 shift is at the edge of power).

## Verdicts (rule written before)
| No. | Paper's statement | Measure | Result | Verdict |
|---|---|---|---|---|
| R1 | USP8 has a dependency index (deficient minus proficient ovarian lines) at the selection threshold | index, 15 ARID1A-deficient vs 44 proficient ovarian lines; 10,000 label permutations | **+0.021** (threshold -0.30); permutation p = 0.58 | **REFUTED** (rule: index >= -0.15) |
| R2 | the procedure yields four genes: USP8, ARID1B, EGLN1, EEF1A1 | how many of the four reach -0.30 | **2 of 4**: ARID1B -0.314, EGLN1 -0.313; USP8 +0.021; EEF1A1 not evaluable (too many missing values, excluded by the 90 % validity filter) | **NOT CONFIRMED** (rule: 2 = not confirmed) |
| R3 | USP8 is the (only) synthetic lethal target found | rank of USP8 among 17,205 valid genes | **rank 11,511** | **REFUTED** (rule: rank > 50) |
| R4 | (extension) USP8 selective for ARID1A-deficient cancer across lineages | lineage-stratified difference, 118 deficient vs 1,060 proficient lines, 12 lineages used; 10,000 matched random genes (pool 1,720) | **+0.014**; share of matched genes as low 0.70; lineage permutation p 0.69 | **REFUTED** (rule: stat >= -0.03) |

## Details
- **E0.** 1,178 models with CRISPR and mutation calls; ovarian 59 (15 deficient, 44 proficient). Deficient lines: A2780, EFO-27, IGROV1, JHOC-5, NZOV9, OAW42, OC 314, OC 316, OVISE, OVK18, OVMANA, OVMIU, OVTOKO, SK-OV-3, TOV-21G.
- **R2, descriptive.** 21 genes reach -0.30 in this release (ADSL, ARID1B, ATP1A1, CDAN1, CYC1, DKC1, EARS2, EGLN1, KIDINS220, KIF11, MARS2, MDM2, RPL14, RPS23, TRPM7, TSC2, USP7, WRN, XPR1, YARS2, YRDC). With labels permuted, the median number of genes reaching -0.30 is 5 (95th percentile 15, max 37): **21 is above chance, but a list of 4 would also arise from noise**. The paper's 4 of 17,309 is a smaller list than our 21 because the release and line selection differ.
- **R3.** Top of the ranking: MDM2 -0.58, WRN -0.39, CDAN1, USP7, EARS2, YRDC, ADSL, XPR1, KIF11, YARS2.
- **Descriptive sensitivity (no verdict).** USP8 index with homozygous-only deficiency (7 lines vs the other 52 ovarian lines): -0.069. Clear-cell ovarian lines only (5 deficient vs 3 proficient): -0.260.

## What was not checked
DUB-IN-2 IC50, siRNA viability, FGFR2 degradation and xenografts (the authors' own experiments; DUB-IN-2 is not in the DepMap files used); USP8 mRNA similarity between groups; the authors' exact DepMap release and their line selection (not stated).

## Limits
- Release 24Q4 against the authors' older, unnamed release; our definition of "ARID1A-deficient" (any damaging mutation) is not necessarily theirs. A different selection (for example clear-cell lines only) is not tested by the rule.
- 15 vs 44 lines: a -0.3 effect is near the limit of what the rule detects, so R1 and R2 show absence in this release and selection, not absence in the biology.
- EEF1A1 could not be evaluated, which lowers R2 mechanically; with a value at or below -0.30 R2 would read 3 of 4.
- Single-gene claims; no multiple-testing story is replayed because the paper has none beyond the -0.3 cut.

## Post hoc (noticed after the verdict, not part of any verdict)
- The clear-cell-only index for USP8 (-0.26, 5 vs 3 lines) is in the direction the authors describe and close to their cut, which suggests their selection (cancer type "clear cell") may differ from ours. With 8 lines this is anecdotal and was not tested.
- MDM2 and USP7 at the top of the ranking is what a difference in TP53 status between the groups would produce (MDM2 and USP7 loss matter mainly in TP53 wild-type cells); this is a guess, TP53 status was not examined.
