# Pre-registration — E30, niche-count: does a published niche size change the order of tissues?

**Registered 2026-11-22, before the risk column of the table was set
against any corrected count.** Loop iteration 56. Written by a
language model; not reviewed by a human. Rank 4 of
`docs/PLAN-BOUCLE-DUAL.md`. Script: `sim/niche_count.py`. Log:
`results/niche_count_log.txt`.

Question. The count "stem cells × divisions" of Tomasetti and
Vogelstein ignores that a mutation must first take over its niche. With
n stem cells in a niche and a neutral mutant, the chance of taking over
is 1/n (Moran process). Does this correction, made with a published
niche size, change the order of tissues in the direction of risk? Where
it would enter: the cell model, on the initiation term (the constraint
on r × ρ of E24-b). Nothing in the statistical model, nothing in the
dual model.

## 0. What has been seen

- **Literature (tier L), opened on 22 November 2026.**
  - Nicholson et al. 2018 (Cell Stem Cell, doi
    10.1016/j.stem.2018.04.020; full text, PMC5989058): "human colonic
    crypts each contain between 5 and 10 active stem cells (95 %
    credible interval; mean = 7)".
  - Baker et al. 2014 (Cell Reports, doi 10.1016/j.celrep.2014.07.019;
    full text, PMC4471679): a "functional" stem-cell number of five to
    six per colonic crypt, in normal colon and in familial adenomatous
    polyposis; neutral drift.
  - Lee-Six et al. 2018 (Nature, doi 10.1038/s41586-018-0497-0;
    abstract only): 50,000 to 200,000 blood stem cells actively making
    white cells at any one time; one man aged 59.
  - Tomasetti and Vogelstein 2015 (Science, doi
    10.1126/science.1260825; abstract only; the DOI is now checked):
    lifetime risk "strongly correlated (0.81)" with the number of
    stem-cell divisions. The kind of coefficient is not in the
    abstract (rank correlation: from memory, unverified).
  - Nowak, Michor and Iwasa 2003 (PNAS, doi 10.1073/pnas.2535419100;
    abstract only): tissue architecture can cancel selective
    differences between cells. The value 1/n for a neutral mutant is
    the textbook result for the Moran process; no source was opened
    today for the formula itself.
  - Not opened today, cited by the plan only: Vermeulen et al. 2013
    (doi 10.1126/science.1243148); Hindersin et al. 2016 (doi
    10.1186/s13062-016-0140-7).
- **The table** (`tomasetti-vogelstein-table-s1.tsv`, community
  transcription, GitHub gist lmmx/4ab13755925e068d2999, sha256
  fbcd0cc0…58455e98b5; not the official supplement; not checked
  against it). Seen today: the header (7 columns), the number of rows
  (31), the 31 row names, and two cells, the stem-cell number of the
  two blood rows (135,000,000, as the plan says). The transcription
  names a row `ALL`. **Not seen: the risk column, the other counts,
  any correlation on this table.**
- **Known from earlier tests.** E24 and E24-b used eight rows of this
  table against risks estimated from NHANES (rank correlation +0.55
  on eight organs, not significant). The table's own risk column was
  not used there.
- **Self-test, on invented counts** (not those of the table): with one
  family moved by 1/7 the corrected count was preferred in about 12 %
  of planted tables; with the blood family moved, in about 72 to
  78 %. These numbers depend on the invented counts. They say that
  the first gate will very probably stay closed and that the second
  is near the bar.

## 1. Harness (fixed)

**Unit.** The tissue family. The 31 rows fall into 16 families, fixed
here from the row names alone: blood (ALL, CLL); skin, basal cells
(BCC); skin, melanocytes (Melanoma); colon and rectum (Colorectal,
with FAP, with Lynch); small bowel (two duodenum rows, small
intestine); oesophagus; gallbladder; brain (glioblastoma,
medulloblastoma); head and neck (2 rows); liver (2); lung (2); bone
(5 osteosarcoma rows); ovary; pancreas (2); testis; thyroid (2). A
family has one point: the mean of log10 risk and the mean of log10
count over its rows.

**Two corrections, asked one at a time, never mixed.**

| | Correction of the count | Rows moved | Source |
|---|---|---|---|
| N1 | count × 1/7 (neutral mutant, niche of 7) | the 3 colorectal rows | Nicholson 2018 |
| N2 | blood stem cells 100,000 instead of 135,000,000: count × 1e5 / 1.35e8 | the 2 blood rows | Lee-Six 2018 (geometric middle of 50,000–200,000) |

All other rows keep factor 1, by explicit assumption. The small bowel
is not corrected in the main analysis (a niche size there would be by
analogy only). N2 is a correction of the count itself, not a niche
correction; divisions per stem cell are left as in the table.

**Simple competitor.** The raw count of the table.

**Metric (one number per correction).** The gain: rank correlation
(Spearman, mean ranks for ties) between risk and corrected count,
minus the same with the raw count, over the 16 families.

**"Preferred".** The corrected count is preferred if all three hold:
(i) the gain is positive — a tie is a failure; (ii) the gain is above
the 95th centile of the gain in 2,000 simulated tables where risk
follows the raw count; (iii) the gain stays positive when any one
family that is not corrected is left out. Rule (iii) replaces the
locked control, which 16 families do not allow (deviation declared in
the plan, rule 6).

**Simulated tables.** Log risk of a row = log count of the world
(corrected count in the planted world, raw count in the null world)
+ noise. The noise is set so that the correlation over rows is 0.81,
the published value; half of the noise variance is shared by the
rows of a family. The counts are those of the real table; the risks
are simulated. Seed 30.

## 2. The gate, which binds

For each correction, before anything else: 2,000 planted tables. **If
the corrected count is preferred in fewer than 80 % of them, the
script prints "cannot be seen", the verdict is UNINFORMATIVE, and the
real correlation is not computed for that correction.** If no gate is
open, the risk column of the table is not parsed at all.

The gate uses the counts of the real table. It is run by the script in
the real run, before any reading of risk. The self-test exercises the
same functions on invented tables.

## 3. Predictions and verdict rules

- **N1** (the count corrected by 1/7 on the colorectal family is
  preferred to the raw count of the table). Gate closed:
  UNINFORMATIVE, "cannot be seen". Gate open: CONFIRMED if preferred
  on the real table, REFUTED otherwise. **Predicted: UNINFORMATIVE**
  (one family moved by less than one power of ten).
- **N2** (the count with 100,000 blood stem cells is preferred to the
  raw count of the table). Same rule. **Predicted: UNINFORMATIVE**,
  with less assurance: the gate is near the bar on invented counts.

REFUTED means only: on this table the corrected count does not order
the families better than the raw count. CONFIRMED gives one line in
the register of claims, at tier C on a tier-L table, and no entry in
the cell model (loop rule 8).

**Read-outs without verdict.** Counts only, always printed: number of
families whose rank changes; the share of null tables in which the
corrected count is preferred (the null loops of rule 7); the gate
with a planted correlation of 0.95 and 0.99, with the plain
correlation of logs in place of ranks, with rows as units; the gate
for a niche of 5 and of 10, for the small bowel corrected too, for
50,000 and 200,000 blood stem cells. Only behind an open gate: the
two rank correlations; the smallest gain with one family left out;
how many other families, given the same factor in turn, do at least
as well; the gain for the sensitivity values.

## 4. Limits stated beforehand

Nothing about a person. Nothing about 28 of the 31 rows for N1, or 29
for N2: they are kept at factor 1 by assumption, not because their
niche is known to be 1. Three corrected rows are one family: one
point moves. A negative or unanswered result does not say that tissue
architecture has no effect; it says that this table cannot show it.
The neutral value 1/n ignores selection: a mutant with an advantage
takes over more often. The niche size of 7 comes from one study of
human colon; the blood number from one man. The table is an
unofficial transcription, and one row name (`ALL`) may differ from
the published table (not checked). The planted correlation (0.81) is
borrowed from the abstract; the share of noise given to families
(half) is a choice. The rows of the table were chosen by its authors.
With 16 families the null bar is coarse. Two verdicts at most; at 5 %
each, 0.1 false positive expected if both gates open.

## 5. Safeguards

- `--selftest`, on invented tables only: a visible planted correction
  is preferred in at least 80 % of tables and is CONFIRMED in a full
  run; a null world is flagged in at most 10 % of tables and is
  REFUTED in a full run; a correction that changes no rank has power
  0, prints "cannot be seen", and the risk column is shown not to be
  read; each failing safeguard gives "E30: UNINFORMATIVE" and no
  verdict; the registered corrections are run on an invented table
  with the registered rows; every line printed in the real run comes
  from a function exercised in the self-test.
- **K0** the table has the registered checksum. **K1** registered
  header, the 31 registered rows, positive counts, one count for the
  three colorectal rows, 1.35e8 stem cells on the two blood rows.
  A table that cannot be parsed, or any error that stops the run
  before the verdicts, is printed as a K1 failure (added by the audit
  of 22 November 2026, before the run; no verdict rule changed).
  **K2** (only behind an open gate) the transcription gives back the
  published correlation over the 31 rows: rank correlation, or
  correlation of the logs, within 0.03 of 0.81. A failing safeguard
  prints "E30: UNINFORMATIVE" and no verdict.
- One run. The log is not edited. No clinical statement. Downloaded
  files are not redistributed.

## 6. By-product: a sourced table of niche sizes

Proposed to the owner; not written into `cellmodel/tissues.json` by
this test.

| Tissue | Quantity | Value | Source | Read today |
|---|---|---|---|---|
| Colon, human | active stem cells per crypt | mean 7; 95 % credible interval 5 to 10 | Nicholson 2018, doi 10.1016/j.stem.2018.04.020 | full text |
| Colon, human | functional stem cells per crypt | 5 to 6 | Baker 2014, doi 10.1016/j.celrep.2014.07.019 | full text |
| Blood, human | stem cells actively making white cells | 50,000 to 200,000 | Lee-Six 2018, doi 10.1038/s41586-018-0497-0 | abstract |
| Blood, in the table | stem cells | 135,000,000 | transcription of Tomasetti and Vogelstein 2015, Table S1 | two cells |

## 7. Differences from the plan, declared

- The null bar uses 2,000 simulated tables, not 200: in the self-test
  a centile taken from 200 tables let up to 10.8 % of null tables
  through.
- "Preferred" is the full rule of section 1, not a merely positive
  gain. The share of planted tables with a merely positive gain is
  printed as a read-out.
- The plan speaks of "3 corrected rows" and of sensitivity 5 and 10;
  the small bowel "by analogy" is kept as a read-out of the gate
  only.
- The gate is computed on the real counts inside the real run (risk
  simulated), not in the self-test, so that the self-test touches
  nothing of the real table.
