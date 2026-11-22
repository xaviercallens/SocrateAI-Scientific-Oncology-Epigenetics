# DRAFT — not registered

# Pre-registration (draft) — do sites found in both methylation states across cell lines keep a displaced state longer after a demethylating pulse, beyond what annotation already says?

**Draft of 2026-11-22. Not registered, not committed, no code written,
no day-21 value read against the predictor.** Written by a language
model from a proposal and a sceptical review; not reviewed by a
human. No test number is assigned: the owner decides.

This test feeds nothing into the statistical model S or the dual
model D. For the cell model M it could at most support a prior: a
class of loci keeps the memory of a perturbation in culture. A bulk
array cannot show two stable states in one cell, so the words
"bistable" and "reversion" are not used in any verdict.

## 0. What has been seen

- **Literature (tier L), abstracts only.** Li et al. 2014 (doi
  10.18632/oncotarget.1782, PMID 24583822): 63 cancer cell lines
  treated with low-dose azacitidine; source of GSE57342. Huang,
  Ernberg and Kauffman 2009 (doi 10.1016/j.semcdb.2009.07.003; not
  verified): cancer states read as attractors. The owner's census of
  bistability in small networks (doi 10.5281/zenodo.24131124): 754
  witnesses among 10,523 networks, 3,891 undecided; and
  `results/threshold_log.txt`: the methylation switch has three steady
  states only for theta between 0.957 and 1.037. Two stable states
  are the exception; this test asks whether data show a trace of
  them.
- **Our data.** Seen: the header of
  `GSE57342_processed_data.txt.gz` (678 columns; 26 breast lines with
  a day-3 mock; 13 ovarian lines with a d3 mock; colorectal lines with
  mock, day 3 and day 21). On the **first 100,000 probes**, using
  mock and day-3 columns only: 13,918 switchable, 10,017 pinned,
  76,065 other; switchable / pinned eligible probes per line:
  COLO201 2,271 / 5,073; DLD1 3,907 / 5,892; HCT116 610 / 950; Lovo
  1,520 / 3,966; CACO2 233 / 452; SW620 1,613 / 3,002; SKCO1
  819 / 2,013. **No day-21 value was read against switchability.**
- **Declared exposure.** G4g (seen): the area under the curve of the
  frozen STAY and BACK sets per line — HCT116 0.776, CACO2 0.610,
  COLO201 0.373, median of six other lines 0.484 — and CACO2 near
  full recovery (median return about 1.0). The breast and ovarian
  columns were read once descriptively in G4g. G4f to G4k: island
  class, gene-body mark and expression go with recovery in HCT116.
  The general claim of G4f/G4g was refuted; the prior for this test
  is low.

## 1. Harness (fixed)

**Probes.** Excluded before anything else: probes on chromosome X or
Y; probes with a SNP flagged in the manifest (`Probe_SNPs`,
`Probe_SNPs_10`); probes on a published cross-reactive list (the list
and its DOI must be written here before registration; none is given
from memory); detection p above 0.01.

**Predictor (no colorectal line).** From the mock columns of the 39
breast and ovarian lines — the exact column name per line is listed
in an annex before registration — per probe i: lo_i = share of lines
with beta below 0.3; hi_i = share above 0.7; switchability
S_i = min(lo_i, hi_i); mean_i = mean beta across lines. Classes:
switchable S_i ≥ 0.2; pinned S_i = 0 and hi_i = 1.

**Outcome (G4g definitions, unchanged).** In colorectal line L,
eligible probes have beta(mock) ≥ 0.8 and beta(day 3) ≤ beta(mock)
− 0.2. R21 = (beta(day 21) − beta(day 3)) / (beta(mock) − beta(day 3)).
"Low return" = R21 below the line's median. The mock column used for
each line is listed in the annex (DLD1 and Lovo have a day-1 mock
only; this is declared).

**Lines.** HCT116, COLO201, DLD1, Lovo, SW620, SKCO1. **CACO2 is
excluded from every verdict** (ceiling seen in G4g; too few eligible
probes). A line with fewer than 1,000 switchable or 1,000 pinned
eligible probes is not evaluable; fewer than four evaluable lines
gives UNINFORMATIVE. (The floor of 1,000 replaces the proposal's
2,000; it must be justified by the self-test power in section 5, or
raised, before registration.)

**Models.** B0 ("annotation only"): logistic model of low return on
island relation, probe design type, gene region, demethylation depth
at day 3, mean_i, and membership of the STAY set of G4f. B1 = B0 +
S_i.

**Leave-one-line-out.** For each evaluable line in turn, B0 and B1
are fitted on the other lines and read on that line. No line is
chosen as "locked": every line's outcome has been seen in G4g for
another predictor, and this is why no selection is made.

**Metric:** the median over evaluable lines of
AUC(B1) − AUC(B0) on the held-out line.

## 2. Predictions and verdicts

- **G1 (the gate; the only verdict on the hypothesis).** CONFIRMED if
  the median gain is at least 0.02, is above the 95th percentile of
  the null loops, and is positive in at least two thirds of the
  evaluable lines. REFUTED if the median gain is below 0.02 or inside
  the null band. Predicted **REFUTED**: switchability is mostly the
  island class and the mean seen another way, and G4g showed that
  lagging is specific to the line.
- **G2 (is S more than tissue identity?).** S computed from the 13
  ovarian lines alone and from the 26 breast lines alone: Spearman
  correlation across probes at least 0.5. If not, S is a tissue
  marker and G1 is declared UNINFORMATIVE. Predicted CONFIRMED.

**Read-outs without verdict:** per line, AUC = P(R21 of a switchable
probe < R21 of a pinned probe), with bootstrap intervals over
chromosomes; the AUC of S for demethylation depth (outside 0.35–0.65
means the direction read-out is confounded with depth); the same
direction read-out with R68 in GSE51810 (HCT116, day 68); CACO2,
shown apart; class sizes on the full array.

## 3. Null loops

S is permuted among probes inside strata of island class × decile of
mean_i, 200 times, and the whole leave-one-line-out comparison is
replayed. Reported: the null distribution of the median gain and the
share of null loops reaching 0.02.

## 4. Limits stated beforehand

A site high in one line and low in another may differ for genetic
reasons (copy number, sequence) or by tissue of origin; the
exclusions reduce this and do not remove it. Bulk arrays average
alleles and cells: no site is shown to have two states in a cell.
Predictor and outcome come from the same laboratory and the same
arrays. One culture per line and day, one drug, 21 days. The baseline
has annotation only: the gene-body mark and expression of G4h/G4k
exist for HCT116 alone, so a pass would mean "adds to annotation",
not "adds to everything known". The six lines are not a random
sample of anything, and their recovery has been seen before with
another predictor. Nothing here concerns a return towards a normal
state, a tissue, a person, a cause of cancer or a treatment. A
passed gate would support "the locus class predicts memory of a
perturbation in culture" and no more; a failed gate leaves M
unchanged.

## 5. Safeguards

- `--selftest` on synthetic probes and lines of the real sizes: a
  planted two-state class returning half as much is found by G1; G1
  fails when the planted class coincides exactly with the island
  class; a class with no effect stays inside the null band; the
  smallest planted difference in return that G1 detects with power
  0.8 at the floor of 1,000 probes is printed, and the floor is
  raised if that difference is larger than a third of the spread of
  R21. Every printed line comes from a function exercised in the
  self-test.
- **K1** checksums of the two data files as registered for G4e and
  G4g. **K2** the G4g table is reproduced (HCT116 0.776 for the
  frozen sets), else stop. **K3** the evaluability floor above.
  **K4** the class sizes on the first 100,000 probes reproduce the
  counts of section 0 before exclusions.
- One run, one core (estimated 1.5 hours; the file is 1.36 GB and is
  read in one pass). The log is not edited. No clinical statement.
  Tier C; literature tier L. GEO files are not redistributed.
