# Pre-registration — G4f, which sites stay demethylated?

**Registered 2026-11-20, before the array annotation was downloaded and
before any value of the two knockout series was read.** Loop iteration 18.
Requested by the owner. Written by a language model; not reviewed by a
human.

## 1. Starting point, and its weakness

The exploratory run of G4e (`results/demethylation_memory_explore_log.txt`,
tier X) found, in the wild-type time course of GSE51810, that 3.3 % of the
sites demethylated by decitabine are flat after day 42 and have recovered at
most half of their loss at day 68. That set was defined **after** seeing the
data, from two noisy measurements per site with no replicate. Part of it is
certainly noise: sites picked because their day-68 value happened to be low.
So the first question is not "what are these sites" but "is this set a
property of the sites at all". Hypotheses H3 and H4 test that on
measurements that did not serve to define the set.

## 2. Definitions (fixed)

From the wild-type series (columns SAMPLE 1 to 7; filters of G4e):
T = sites with β(control) ≥ 0.8 and β(day 5) ≤ β(control) − 0.3;
R(t) = (β(t) − β(day 5)) / (β(control) − β(day 5)).

- **STAY**: sites of T with (β(day 68) − β(day 42)) / 26 ≤ 0.001 per day
  and R(day 68) ≤ 0.5.
- **BACK**: sites of T with R(day 68) ≥ 0.9.

Annotation: the Illumina manifest distributed by GEO for platform GPL13534
(`GPL13534_HumanMethylation450_15017482_v.1.1.csv.gz`), columns
`Relation_to_UCSC_CpG_Island`, `UCSC_RefGene_Group`, `CHR`,
`Infinium_Design_Type`, `UCSC_RefGene_Name`. "Promoter" = any of TSS200,
TSS1500, 5'UTR, 1stExon among the groups of the probe; "body" = Body and
no promoter group.

## 3. What the agent expects, and why it is not blind

From memory, unverified: the paper behind GSE51810 reports that gene bodies
remethylate fast and some promoters slowly. H1 and H2 are therefore
expected by the literature; confirming them would re-find a published
observation with our own definition. H3 and H4 are, to the agent's
knowledge, not taken from a source.

## 4. Hypotheses

Odds ratios compare STAY with BACK, Mantel–Haenszel over the two probe
designs (I and II), with a 95 % interval from 1,000 bootstrap resamples of
whole chromosomes (neighbouring sites are not independent).

- **H1.** STAY sites are more often in CpG islands than BACK sites: odds
  ratio ≥ 2 and lower bound of the interval > 1.
- **H2.** STAY sites are more often in promoters (against gene bodies) than
  BACK sites: odds ratio ≥ 1.5 and lower bound > 1.
- **H3, the set is a property of the sites (same laboratory, other
  cultures).** In each of the two knockout series of GSE51810 (SAMPLE 8 to
  14, and SAMPLE 15 to 22), among STAY and BACK sites that are also high in
  that series' control and demethylated at its day 5 (same thresholds), the
  recovery R(day 68) of that series separates the two sets: probability
  that a BACK site has a higher R than a STAY site (AUC) ≥ 0.70, in both
  series.
- **H4, other laboratory.** In the nine clones of GSE149255, the mean β
  over the clones separates the two sets: AUC (BACK higher) ≥ 0.65.

## 5. Controls

- Annotation join: among all probes, the share with β(control) ≤ 0.2 must
  be at least 30 points higher in CpG islands than in "open sea" probes
  (islands are known to be mostly unmethylated). Otherwise the join is
  wrong: UNINFORMATIVE.
- Sizes: STAY must have at least 500 sites and at least 100 in each probe
  design; otherwise UNINFORMATIVE.
- Negative: with the labels STAY and BACK shuffled 200 times, the H1 odds
  ratio must reach 2 in fewer than 5 % of shuffles, and the H3 AUC must
  reach 0.70 in fewer than 5 %.
- Noise control for H3: STAY is partly selected on a low day-68 value in
  the wild type; the knockout series are separate cultures and arrays, so a
  set made only of wild-type noise gives AUC near 0.5. No further control.

## 6. Verdict table

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| H3 fails in both series and H4 fails | the set STAY is **not shown to be a property of the sites**; H1 and H2 are then reported but not interpreted |
| H3 holds in both series | the set is reproducible across cultures; each of H1, H2, H4 CONFIRMED or REFUTED |

Descriptive output, not tested (tier X): the composition of STAY and BACK by
island relation, gene region and chromosome; the genes with the most STAY
probes; the list of STAY probes in `results/g4f_stay_sites.txt`.

## 7. What a pass would not mean

- Reproducible slow or absent return in one cell line and its derivatives,
  not a stable state: the series stops at day 68.
- The knockout lines lack methyltransferases; their recovery is expected to
  differ. H3 asks only whether the same sites lag.
- 450K probes cover about 2 % of CpG sites and favour promoters.
- A gene list from a cell line is not a list of drug targets. No clinical
  statement follows.
