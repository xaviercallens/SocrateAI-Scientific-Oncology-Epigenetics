# Replay of a recent paper: USP8 as a synthetic lethal dependency of ARID1A-deficient ovarian cancer cells, on DepMap (2026-12-13)

*Written by a language model (Claude). Not human-checked. Research only; no clinical claim, no treatment advice. Committed with the script before the run.*

## Paper
Saito R, Fukushima M, et al., "Targeting USP8 causes synthetic lethality through degradation of FGFR2 in ARID1A-deficient ovarian clear cell carcinoma", npj Precision Oncology 2025;9(1):69, PMID 40074856, doi 10.1038/s41698-025-00850-8 (PMC11903656; text read in PubMed Central). Corresponding team as printed: Division of Cancer Therapeutics, National Cancer Center Research Institute, Tokyo, Japan (with Dept of Obstetrics and Gynecology, Jikei University School of Medicine).

## Data (public, no login, three files, 0.58 GB)
DepMap 24Q4 Public on figshare, article 27993248: `CRISPRGeneEffect.csv`, `Model.csv`, `OmicsSomaticMutationsMatrixDamaging.csv` (pinned by sha256 in the script). **Gap stated before the run**: the paper used an earlier, unnamed DepMap release (it says "over 1000 cell lines", 17,309 genes) and its own, undescribed selection of "ARID1A-deficient" lines "based on genetic mutations and cancer type". Ours: lineage "Ovary/Fallopian Tube"; deficient = at least one damaging ARID1A mutation (matrix value > 0); proficient = value 0. A failure to reproduce is therefore not a refutation of the authors' numbers.

## Looked at before the rule
Only labels and counts: Model.csv lineage counts; ARID1A damaging-mutation counts (ovarian lines with CRISPR data: 59, of which 15 deficient and 44 proficient; all lines: 118 deficient, 1,060 proficient). No gene-effect value of any gene was read.

## Claims (the paper's words, place in paper)
- **R1** (Results, "Identification of USP8 as a synthetic lethal target in ARID1A-deficient OCCC", Fig. 1A,B): "we calculated the dependency index by determining the difference between the dependency scores for ARID1A-deficient ovarian cancer cells and those for ARID1A-proficient ovarian cancer cell lines ... The criterion for selecting candidate synthetic lethal targets was a dependency index of <=0.3 [read as a difference of -0.3 or lower]." Statistic: index = mean gene effect (deficient) - mean (proficient), ovarian lines. Rule: CONFIRMED if index(USP8) <= -0.30 and one-sided label-permutation p <= 0.05 (10,000 permutations of the labels within ovarian lines); REFUTED if index >= -0.15; otherwise NOT CONFIRMED.
- **R2** (same paragraph): "This procedure identified four candidate genes ...: USP8, ARID1B, EGLN1, and EEF1A1." Rule: number of these four with index <= -0.30. CONFIRMED if >= 3, NOT CONFIRMED if 2, REFUTED if <= 1. Descriptive, no verdict: total number of genes passing, and the number passing by chance when the labels are permuted (1,000 permutations: median, 95th percentile, max), so the reader can see the noise ceiling.
- **R3** (Abstract: "identified the deubiquitinating enzyme USP8 as a synthetic lethal target ... only"): rank of USP8 among all genes (valid in >= 90 % of each group) ordered by index, most negative first. CONFIRMED if rank <= 10, NOT CONFIRMED if 11-50, REFUTED if > 50.
- **R4** (title and abstract, "ARID1A-deficient" cancers; extension beyond ovary, labelled as such): across all lineages, lineage-stratified difference (deficient minus proficient, weights n1*n0/(n1+n0), lineages with >= 3 lines of each group) for USP8. **Matched random control**: 10,000 draws (with replacement) of single genes from the stratum of USP8 (mean-effect decile x effect-SD tertile, all genes valid in >= 90 % of lines), seed 20261213; share of draws with a statistic as low as USP8's. CONFIRMED if stat <= -0.10 and share <= 0.05 and lineage-restricted label-permutation p <= 0.05 (2,000 permutations within each lineage); REFUTED if stat >= -0.03; otherwise NOT CONFIRMED.

Not replayed (said): USP8 inhibitor DUB-IN-2 IC50 (own experiments), siRNA viability, FGFR2 degradation, xenografts, the statement that USP8 mRNA does not differ (expression file not downloaded).

## Feasibility check (instruction 16-13), written before the run
Synthetic data with the real group sizes (15 vs 44) and an assumed gene-effect SD of 0.3 (assumed, not read): a planted shift of -0.4 passes the R1 rule in 166 of 200 draws (>= 160 required in the self-test); a null gene passes in 0 of 200. A -0.3 shift is at the edge of detectability (power well under 80 %), so R1 can fail on noise even if the effect is real; "NOT CONFIRMED" there means "not shown", not "absent". For R4 the self-test plants -0.2 in eight lineages x 72 lines and recovers it as the lowest of 300 genes; the thresholds (-0.10, -0.03) lie below and above that.

## Seed, command
Seed 20261213. `python -I sim/usp8_arid1a_drug_dependency_replay.py --run DATA_DIR --out results/usp8_arid1a_drug_dependency_replay_20261213_result.json`. One run, one analysis, CPU, a few minutes.
