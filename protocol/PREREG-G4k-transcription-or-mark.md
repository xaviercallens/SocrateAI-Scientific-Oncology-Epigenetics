# Pre-registration — G4k, the mark or the transcription?

**Registered 2026-11-20, before any computation relating gene expression
to methylation recovery or to the histone mark.** Loop iteration 23.
Written by a language model; not reviewed by a human.

## 0. Why, and what has been seen

G4j (C-018): recovery follows the amount of H3K36me3 around a probe. The
competing explanation, stated in G4j and put to Dr Maurin: H3K36me3 is laid
down by transcription, so "much mark" also means "gene read a great deal",
and transcription itself, by some other route, could favour remethylation.
Model H (`program/MODEL-H.md`) gives the role to the mark.

Seen so far: everything in G4h, G4i, G4j. Not seen: any expression data.
The expression files named below were downloaded and their format read
(columns, number of lines); no number from them was related to anything.

This test cannot separate the two explanations fully. The mark is
downstream of transcription; holding expression fixed leaves the position
in the gene, the gene's length, and the noise of both measures.

## 1. Data and definitions

- Expression, untreated cells, ENCODE, gene quantifications (RSEM, GENCODE
  V29), two replicates each, sha256 prefixes checked by the script:
  HCT116 polyA plus RNA-seq ENCSR000CWM (ENCFF092ZUO aa36aac2,
  ENCFF906KQM 873350a3); Caco-2 total RNA-seq ENCSR469WPG (ENCFF810HIG
  92a7e326, ENCFF351WNJ 06a530ef). E = log2(1 + mean TPM of the two
  replicates). The many other HCT116 total RNA-seq experiments of ENCODE
  were not used: their experimental conditions were not examined.
- Gene names: HGNC complete set (6df77ac3), current symbol to Ensembl gene;
  a previous symbol is used only if it points to one gene and is not a
  current symbol.
- Probe set P: design I, gene-body probes (as G4h) whose annotation names
  exactly one gene, that gene having an expression value.
- Mark, as G4j: dose `c` = share of position ± 2,500 bases covered by
  H3K36me3 peaks of the line. MARK: c > 0. FAR: c = 0.
- Outcomes and eligibility as G4j: R42 in the three series of GSE51810;
  R21 in GSE57342.
- **Stratified AUC of A against B given strata**: over all pairs (one
  probe of A, one of B) taken *within the same stratum*, the proportion in
  which the A probe has the larger R (ties count one half). Strata with
  fewer than 20 probes in A or in B are left out and counted.
- Expression strata: ten classes of equal size of E among the eligible
  probes of P (equal values kept together). Mark strata: the five dose
  classes of G4j (c = 0; 0–0.1; 0.1–0.25; 0.25–0.5; above 0.5).
- HIGH / LOW expression: E above / at or below the median of E among the
  eligible probes of P.
- Intervals: 1,000 chromosome bootstraps, seed 2026.

## 2. Predictions

- T1 (main, the mark at fixed expression): wild type, stratified AUC of
  MARK against FAR given expression strata, for R42, ≥ 0.60 with lower
  bound > 0.5.
- T2 (the mark carries more than expression does): wild type,
  [stratified AUC of MARK against FAR given expression strata] minus
  [stratified AUC of HIGH against LOW given mark strata] > 0, lower bound
  > 0. The second term is printed with its own interval.
- T3 (reader): on probes of P eligible in wild type and in "3BKO", the
  quantity of T1 is larger in wild type than in "3BKO", lower bound of the
  difference > 0.
- T4 (another laboratory): GSE57342 HCT116, R21, the quantity of T1
  ≥ 0.55, lower bound > 0.5.
- T5 (another line): Caco-2, its own map and its own expression, R21, the
  quantity of T1 ≥ 0.55, lower bound > 0.5.

Descriptive, tier X: median R42 in the table expression third × (MARK,
FAR); the unstratified AUCs; the stratified AUC of HIGH against LOW among
FAR probes only.

## 3. Controls

- Expression data are what they claim: the two replicates of each line
  correlate (Spearman ≥ 0.9 over genes), and in P the share of MARK probes
  in the top third of E is at least twice that in the bottom third (the
  mark follows transcription; if not, names or files are mismatched).
- Mapping: at least 70 % of single-gene gene-body probes get an
  expression value.
- Peaks moved by 1,000,000 bases: the quantity of T1 between 0.45 and 0.55.
- Sizes: at least 200 eligible MARK probes in the strata kept, for each
  prediction; otherwise that prediction alone is UNINFORMATIVE.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| T1 and T2 confirmed | at equal expression of the gene the mark still goes with recovery, and more than expression does at equal mark |
| T1 confirmed, T2 refuted | both go with recovery; not separated |
| T1 refuted | the mark's association is accounted for by the gene's expression; model H's reading of the mark loses its support |

T3, T4, T5 are reported each on its own.

One run of `sim/transcription_or_mark.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- Steady-state RNA of a gene is not the local rate of transcription
  through a CpG. A pass says "gene expression level, as measured, does not
  account for it"; it does not exclude transcription.
- Ten strata leave differences of expression inside each stratum.
- RNA and histone maps come from other cultures than the methylation data.
- Not causal. Nothing about a drug or a patient.

Kill criterion: four hours.
