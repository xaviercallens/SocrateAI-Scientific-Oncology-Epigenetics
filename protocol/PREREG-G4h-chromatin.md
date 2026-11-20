# Pre-registration — G4h, does the chromatin of the cell line explain which sites lag?

**Registered 2026-11-20, before any ENCODE peak file was downloaded.** Loop
iteration 20. Written by a language model; not reviewed by a human. Only
the ENCODE metadata (experiment, mark, file accession, genome assembly)
were read.

## 1. Question

G4g: the sites that lag after demethylation in HCT116 lag again in HCT116
in another laboratory, and do not lag in other colorectal lines. The lag is
a property of the site in that line. Two readings: something genetic in
HCT116 at those places, or the state of the chromatin there in HCT116.

This iteration tests the second reading with histone-mark maps of
**untreated** cells from ENCODE, for two lines that are both in the
unseen-data set of G4g: HCT116 and Caco-2. The decisive part is a
cross-over (K5): if chromatin is what matters, the map of a line should
predict recovery in that line better than the map of the other line. A
genetic or sequence explanation does not predict that.

## 2. What the agent expects, and from where

From memory, unverified: the de novo methyltransferase DNMT3B is recruited
by the mark H3K36me3, found over the bodies of transcribed genes; this is a
published mechanism and fits the faster return of gene bodies. K1, K3 and
K4 are therefore expected. K2 is a guess from the gene names seen in G4f
(developmental genes are often Polycomb targets). K5 is not taken from a
source and is the test.

## 3. Data

ENCODE replicated-peak files, assembly hg19 (the array manifest gives hg19
positions), untreated cells:

- HCT116: H3K36me3 ENCFF108HPY and ENCFF506OSH (union); H3K27me3
  ENCFF255ARD; H3K4me3 ENCFF982EZU and ENCFF699VYO (union); H3K9me3
  ENCFF723YDW; H2AFZ ENCFF782UBH; H3K27ac ENCFF282NVG; H3K4me1 ENCFF505EDN.
- Caco-2: H3K36me3 ENCFF190DNT; H3K27me3 ENCFF604KXO; H3K4me3 ENCFF876QHF.

A probe is "in" a mark if its CpG position lies inside a peak. Probes of
Infinium design I only, as in G4f and G4g. Methylation data: the frozen
sets STAY and BACK of G4f; and, in GSE57342, per line, the eligible probes
and the recovery R21 exactly as defined in G4g.

## 4. Predictions

- **K1.** In HCT116, BACK probes are more often in H3K36me3 than STAY
  probes: odds ratio ≥ 2, lower bound of the chromosome-bootstrap 95 %
  interval > 1.
- **K2.** In HCT116, STAY probes are more often in H3K27me3 than BACK
  probes: odds ratio ≥ 1.5, lower bound > 1.
- **K3.** HCT116 in GSE57342, all eligible design I probes: probes in
  HCT116 H3K36me3 have a higher R21 than probes outside: AUC ≥ 0.60.
- **K4.** Caco-2 in GSE57342, all eligible design I probes, Caco-2
  H3K36me3: AUC ≥ 0.60.
- **K5, cross-over.** In each of the two lines, the AUC obtained with the
  line's own H3K36me3 map exceeds the AUC obtained with the other line's
  map, and the lower bound of the chromosome-bootstrap 95 % interval of the
  difference is above 0. Both lines must satisfy it.

## 5. Controls

- Coordinates: in each line, among all design I probes, the share inside
  H3K4me3 peaks is at least three times higher for TSS200 probes than for
  gene-body probes, and the share inside H3K36me3 is higher for gene-body
  probes than for TSS200 probes. Otherwise the join is wrong:
  UNINFORMATIVE.
- Negative: with every H3K36me3 peak of HCT116 moved 1,000,000 bases along
  its chromosome, the K1 odds ratio must fall between 0.8 and 1.25.
- The two maps must differ enough for K5 to mean something: among design I
  probes, at least 10 % of the probes in either H3K36me3 map are in only
  one of them. Otherwise K5 is UNINFORMATIVE.

## 6. Verdict table

| Outcome | Verdict |
|---|---|
| A coordinate or shift control fails | UNINFORMATIVE |
| K5 confirmed in both lines | the line's own chromatin predicts the recovery better than another line's: supports the chromatin reading over a pure sequence reading |
| K3 and K4 confirmed, K5 refuted | H3K36me3 goes with recovery, but not in a line-specific way that these maps can show |
| K1 and K3 refuted | H3K36me3 does not explain the lag in these data |

Each of K1 to K5 is reported CONFIRMED or REFUTED. Descriptive, tier X: the
odds ratios STAY against BACK for the other HCT116 marks.

## 7. What a pass would not mean

- Association in cell lines, not mechanism: no enzyme was removed or
  added. (The knockout series of GSE51810 could speak to that; not used
  here.)
- A line-specific map does not exclude a genetic cause behind the map.
- Peak files reduce a continuous signal to in or out; ENCODE maps come from
  other cultures of the lines than those treated.
- Nothing on patients.
