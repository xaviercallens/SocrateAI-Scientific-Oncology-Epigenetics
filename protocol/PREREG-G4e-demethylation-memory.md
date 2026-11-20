# Pre-registration — G4e, does demethylation persist? Two public experiments

**Registered 2026-11-20, before any methylation value of either dataset was
downloaded.** Loop iteration 17. Written by a language model; not reviewed
by a human.

## 1. Why

The model of `program/MODEL.md`, inside its bistable window (G3.4), predicts
**hysteresis**: if the methylation rates are lowered for a while and then
restored, a system that has fallen to the low-methylation state stays
there. A system with a single steady state returns to where it was. This is
the one qualitative prediction of the switch picture that an experiment can
contradict: after a transient inhibition of the writer, do CpG sites come
back, or do some stay demethylated?

Two public experiments on the colorectal cancer cell line HCT116 treated
with decitabine (5-aza-2'-deoxycytidine), Illumina 450K arrays, found by a
search of GEO on 2026-11-20:

- **GSE51810** (PubMed 25263941): time course, control then days 5, 14, 24,
  42, 54, 68 after treatment. File `GSE51810_average_beta.txt.gz`.
- **GSE149255** (PubMed 32958049): mock-treated bulk, decitabine-treated
  bulk, and nine clones grown from single treated cells. File
  `GSE149255_unmethylated_methylated.txt.gz`.

## 2. What the agent already knew — the predictions are not blind

- The GEO summary of GSE149255, read during the search, says that complete
  demethylation of specific genes was observed "depending upon clones".
- From memory, unverified: the paper behind GSE51810 reports that most
  sites remethylate within weeks and that some do not.

So the direction of the results is suggested by the authors' own summaries.
What is registered here is a genome-wide statistic with thresholds fixed in
advance, computed by us. A pass is an **independent re-analysis consistent
with the switch picture**, not a discovery, and not a test of our equations
in particular: any model with memory predicts the same.

Only sample titles and series descriptions were read. No value was read.

## 3. Definitions

β is the array's methylation fraction of a CpG site, between 0 and 1. For
GSE149255, β = M / (M + U + 100) from the two signal columns. Probes with a
missing value in any sample used are dropped; for GSE149255, probes whose
M + U is below the 5th percentile of their sample in any sample are dropped.
If a file carries detection p-values, probes with p > 0.01 in any sample
used are dropped. Only the wild-type samples of GSE51810 are used. No probe
annotation is used (no removal of sex-chromosome or SNP probes).

Zones: low β ≤ 0.2; middle 0.4 ≤ β ≤ 0.6; high β ≥ 0.8; the two **gaps** are
0.2 < β < 0.4 and 0.6 < β < 0.8.

## 4. Predictions

Clones (GSE149255). S = sites with β(mock) ≥ 0.8 and
β(treated bulk) ≤ β(mock) − 0.2. Pairs = (site of S, clone).

- **D1, digital states.** The fraction of pairs in the gaps is at most half
  the fraction of S sites in the gaps in the treated bulk. (A clone holds a
  site at none, one or both copies methylated; the bulk is a mixture.)
- **D2, memory.** At least 10 % of pairs have β ≤ 0.6.
- **D3, clones differ.** Among sites of S with β ≤ 0.6 in at least one
  clone, at least half have β ≥ 0.8 in at least one other clone.

Time course (GSE51810, wild type). T = sites with β(control) ≥ 0.8 and
β(day 5) ≤ β(control) − 0.3. Recovery
R(t) = (β(t) − β(day 5)) / (β(control) − β(day 5)).

- **T1, incomplete return.** At day 68, at least 10 % of T sites have
  R ≤ 0.5.
- **T2, plateau.** For those sites, the median of β(day 68) − β(day 54) is
  below 0.02.

If the control has two replicates, their mean is used.

## 5. Controls

- Data quality: in the mock bulk and in the time-course control, at least
  70 % of probes are in the low or high zone.
- Unaffected sites (GSE149255): sites with β(mock) ≥ 0.8 and
  |β(treated bulk) − β(mock)| ≤ 0.05 must be in the high zone in at least
  90 % of (site, clone) pairs. Otherwise the clones differ from the parent
  for reasons other than the drug and the dataset is UNINFORMATIVE.
- Treatment effect (GSE51810): at least 5 % of probes with
  β(control) ≥ 0.8 are in T; otherwise no demethylation to recover from.
- Negative, label shuffle: with β(mock) and β(treated bulk) exchanged, the
  set S must shrink to less than 5 % of its size.
- Negative, a system without memory: a synthetic time course in which
  every site of T returns to its control value with one common rate
  (recovery 95 % at day 68) plus the noise observed between replicates or,
  failing replicates, a noise of standard deviation 0.03, must **fail** T1.

## 6. Model illustration (not a test)

`sim/demethylation_memory.py` also integrates the model at the witness
constants through a pulse (θ = 1, then θ = 1/2, then θ = 1) starting from
the high-methylation steady state, and the same at a base level θ = 1.2
(single steady state), to show the two behaviours the predictions contrast.
Floating point, tier C at most, illustrative.

## 7. Verdict table

| Outcome | Verdict |
|---|---|
| A control fails for a dataset | UNINFORMATIVE for that dataset |
| Controls pass | each of D1, D2, D3, T1, T2 marked CONFIRMED or REFUTED |
| D2 and T1 both refuted | the data **contradict persistent demethylation** in this system; published as such |
| All five confirmed | re-analysis CONSISTENT with a memory of the demethylated state |

## 8. What a pass would not mean

- One cancer cell line in culture. Cell lines are not tissues; HCT116 has
  its own abnormal methylation.
- In a bulk time course, an incomplete return can come from slow kinetics
  or from the outgrowth of some cells, not only from memory. The clones
  answer part of this; the time at which they were measured is taken from
  the record, not chosen by us.
- A drug that damages DNA and is incorporated into it is not "the writer
  rates multiplied by θ". The correspondence with G3.4 is loose.
- Persistent demethylation in cultured cells says nothing on whether a
  patient benefits from a hypomethylating drug. No clinical statement
  follows.
- Arrays: two probe chemistries with different ranges, cross-reactive
  probes, a near-diploid line with copy-number changes. The zones are
  coarse on purpose.
