# Pre-registration — E31, avoided combination: does carrying a combination of mutated genes that the cohort avoids say more about the site of the sequenced sample than carrying a rare combination?

**Registered 2026-11-22, before the sample site (primary or
metastasis) was set against any of the variables below.** Loop
iteration 57. Written by a language model; not reviewed by a
human. Rank 5 of `docs/PLAN-BOUCLE-DUAL.md` (`avoided-combination`,
former proposal "T-A", revised).

This is **not a dual model**. The tumour table has no link with
NHANES and no age. It is a regression at the level of the tumour, with
adjustment terms. Nothing enters the cell model M, whatever the
result.

**Predicted result: UNINFORMATIVE**, stopped by safeguard K3 before
the sample site is opened. The run is short and is made to write this
in the register.

## 0. What has been seen

- **The plan** (rank 5) and its numbers: 9,822 patients without
  glioma; 4,456 metastatic first samples of 10,336 (a marginal count
  of the outcome, 43 %); "463 carriers of A > 0, 487 of R > 0, 24
  tumours where the two differ, for a floor of 200".
- **E23 Part B** (`results/comutation_topology_log.txt`, read today):
  10,336 tumours, the 30 genes mutated in the most patients; at 5
  tumours: 435 pairs (all of them), 3,899 triples, 21,128 quadruples,
  161 avoided triples, 3,301 avoided quadruples.
- **Counts made today on the real table, none of which involves the
  sample site** (the column `SAMPLE_TYPE` was not read):
  10,945 sample rows, 10,336 patients; 514 gliomas, so 9,822 tumours
  analysed; panel 341 genes 2,646 first samples, panel 410 genes
  7,690; purity present for 9,889 of 10,336, mutation burden for
  10,335; among the 9,822, tumours with 0, 1, …, 8, 9 or more of the
  30 genes mutated: 2,202, 2,522, 2,061, 1,358, 698, 394, 184, 116,
  77, 210.
- **The count the plan calls decisive, recomputed with the definitions
  of section 1.** Complex built on the 9,822 tumours: 217 avoided
  triples and 3,295 avoided quadruples carried by 1 to 4 tumours;
  6,796 rare combinations; **417 tumours carry an avoided combination,
  417 carry a rare one, and they are the same tumours: 0 discordant.**
  With the complex of E23 (all 10,336 tumours) and the carriers counted
  among the 9,822: 372, 372, 0.
- **The plan's 463 / 487 / 24 were not reproduced.** The earlier
  proposal's exact definition was not found. Under the definitions
  below the count is 0, and there is a reason, not an accident: at 5
  tumours every pair of the 30 genes is a face (435 of 435). A rare
  triple then has all its pairs as faces: it is avoided. A rare
  quadruple either has all its triples as faces (avoided) or contains
  a rare triple (avoided). So a tumour that carries a rare combination
  always carries an avoided one. In 0/1 coding A and R are the same
  variable on this table. Either count, 0 or 24, is under the floor.
- The sample site has not been tabulated, plotted or modelled against
  the number of mutated genes, A, R, or any topological variable.

## 1. Harness (fixed)

**Data.** MSK-IMPACT 2017 (Zehir et al. 2017, doi 10.1038/nm.4333),
cBioPortal datahub, Open Database License; files of E23, same
checksum. First sample of each patient; the 341 genes of the first
panel; variant classes of E23. Tumours of type "Glioma" are left out
(the plan: a glioma has no metastatic sample). Cancer types with fewer
than 20 analysed tumours are pooled as "other".

**Complex.** The 30 genes of E23. A set of genes is a face when at
least 5 analysed tumours carry all of them (code of
`sim/comutation_topology.py`, reused).

**Variables, per tumour.**
- *Avoided combination:* a triple or quadruple of genes carried by 1
  to 4 tumours, every sub-combination one gene smaller being a face (a
  minimal non-face of the complex, carried by at least one tumour).
- *Rare combination:* a triple or quadruple carried by 1 to 4
  tumours, with no condition on its sub-combinations. This is the
  simple competitor.
- a, r: the numbers of avoided and of rare combinations the tumour
  carries. **0/1 coding:** a > 0, r > 0. A tumour is **discordant**
  when the two disagree.
- A, R (used in the regression): log(1 + count) minus the mean of the
  same quantity for the same row over 200 random tables ("curveball",
  E23) that keep each tumour's and each gene's number of mutations
  within cancer type; the whole pipeline is redone on each random
  table. Each is divided by its standard deviation (SD).

**Outcome.** 1 if `SAMPLE_TYPE` is "Metastasis", 0 otherwise. It is
the site of the sequenced sample. It is not stage.

**Adjustment terms (the plan's "offset"), in both models:** cancer
type, panel, exact number of the 30 genes mutated (0 to 8, 9 or more),
log(1 + mutation burden), purity with an indicator for a missing
value. Logistic regression; a ridge penalty of 1 on the adjustment
terms only (the same in both models), so that small cancer types
cannot separate.

**Split.** 60 % development, 40 % locked control, at random within
cancer type (seed 31), drawn without the outcome.

**Metric (one number):** the likelihood ratio of the model with R and
A against the model with R, on the locked control.

**Order of the run, fixed.** K1, K2, then the count of discordant
tumours (K3), then the excess variables and the power on the real
design (K5). The column that holds the sample site is opened only
after these four pass. Then K6, the two fits, the null loops, K4, the
verdict.

## 2. Prediction and verdict rule

**X1 — carrying an avoided combination adds to carrying a rare one.**
- If any safeguard fails: the script prints `E31: UNINFORMATIVE` and
  no verdict.
- CONFIRMED if the likelihood ratio of A added to R is at least 3.84
  on development, at least 3.84 on the locked control, with the same
  sign of the coefficient of A in both, and if the locked-control
  value is above the 95th percentile of the null loops.
- REFUTED otherwise. A tie with the simple competitor is a failure.
- No sign is registered: the hypothesis says "differs".

**Predicted: `E31: UNINFORMATIVE`, by K3** (0 discordant tumours for a
floor of 200). The sample site is then never opened.

Read-outs without verdict, only if the outcome is opened: R alone and
A alone against the adjustment terms; the coefficient of A; the odds
ratio it implies for one avoided combination against none.

## 3. Null loops

A and R are shuffled together between tumours of the same cancer type
and the same class of number of mutated genes (0–2, 3–4, 5–8, 9 or
more); both fits are redone; 200 loops. Reported: the number of loops
that would keep A, and the 95th percentile on the locked control.

## 4. Limits stated beforehand

- No cause, no prognosis, no target. The site of the sample is not the
  stage, and it depends on what was accessible to biopsy.
- A combination that is absent or rare is not shown to be lethal for
  the cell (van de Haar et al. 2019, doi 10.1016/j.cell.2019.05.005:
  existence and title checked on Crossref today; content from memory,
  unverified).
- "Avoided" means carried by fewer than 5 tumours of this cohort, with
  these 30 genes and this threshold. Each avoided combination is
  carried by at most 4 tumours, so the carriers are spread over
  thousands of different combinations.
- Carriers have many mutated genes. The exact strata of the number of
  genes leave little to compare except the discordant tumours: they
  are the effective sample. That is why the floor is on them.
- One hospital, one panel family, a cohort enriched in advanced
  disease. One sample per patient. No survival, sex or tobacco: the
  patient file is not held.
- The floor of 200 comes from the plan. The self-test shows it is
  necessary and far from sufficient (section 6).
- If X1 were ever confirmed it would allow one line in the register at
  the level of this test, and no entry in M.

## 5. Safeguards

- `--selftest`, simulated tumours only: the definitions on a table
  built by hand; the logistic fit against a closed form; the gate on two correlated
  variables (the outcome made from R only: A alone passes, A added to
  R does not); the verdict rule on made-up fits; a planted
  effect kept and of the right sign; a world with nothing planted on A
  not kept; the false-positive rate of the bar; the power; the three
  ways of stopping without a verdict, with a check that the outcome is
  not opened. Every line of the real run comes from a function
  exercised there.
- **K1** the mutation table has the checksum of E23
  (sha256 2623a33b…bbb3e; recomputed today, equal).
- **K2** the complex of E23 is reproduced on the 10,336 tumours: 435
  pairs, 3,899 triples, 21,128 quadruples, 161 avoided triples, 3,301
  avoided quadruples at 5 tumours.
- **K3** at least 200 discordant tumours among those analysed. Counted
  before the outcome is opened.
- **K5** power at least 0.8 on the real design, for the registered
  effect: odds of a metastatic sample multiplied by 1.5 in the
  carriers of an avoided combination (the plan's rough floor), base
  share 0.43, 200 simulated outcomes, "kept" meaning the bar passed on
  development and on the locked control with the same sign. Computed
  before the outcome is opened (rule 4 of the loop).
- **K6** the number of metastatic first samples among all patients is
  4,456, as in the plan (guards the spelling of the outcome value,
  which was not looked at).
- **K4** at most 10 % of the 200 null loops pass the bar on
  development (5 % expected).
- One run. The log is not edited. No clinical statement. Downloaded
  files are not redistributed.

## 6. What the self-test showed, before the real run

- **Discordance is rare by construction.** In simulated tables,
  discordant tumours appear only where some pairs of genes are found
  together in fewer than 5 tumours. Each such pair gives at most 4
  tumours. A table of 20,000 tumours and 40 genes built for the
  purpose gave 212.
- **Power on that table (212 discordant, 1,729 carriers), 100
  simulated outcomes each.** Odds ratio 1.5: 0.09 (locked control
  alone 0.21). Odds ratio 2: 0.53. Odds ratio 3: 0.90. Odds ratio 4:
  1.00. With nothing planted: kept 0.00; locked control alone 0.01.
  **So at the floor of 200 the smallest effect seen four times in five
  is an odds ratio near 3, not 1.5.** A real table with exactly 200
  discordant tumours would pass K3 and stop at K5.
- **Planted effect.** The self-test worlds are too small for the
  registered 1.5, so they plant an odds ratio of 4 and read the power
  safeguard at 4. This is declared and is for the self-test only; the
  real run reads K5 at 1.5. With 4 planted: kept (likelihood ratio
  40.3 on development, 5.5 on the locked control; null 95th percentile
  3.6). The implied odds ratio is shrunk (2.8 and 1.7): the variable
  is a logarithm of a count, the effect was planted on carriage.
- **A chance failure, kept on record.** With the outcome drawn from
  the main random stream, the planted world failed on the locked
  control (likelihood ratio 0.90 with an odds ratio of 3, then 3.37
  with 4; the two draws share their random numbers). With 40 other
  seeds the planted odds ratio of 4 was kept 39 times (median
  likelihood ratio on the locked control 16.9, smallest 1.2). The
  planted outcome now has its own seed. The power printed by the
  script (1.00) is therefore a little optimistic for a world that also
  has effects of cancer type and of the number of genes.
- **Nothing planted on A** (odds × 2 in the carriers of a rare
  combination): not kept (3.08 and 2.85, opposite signs). Null loops
  passing the bar on development: 4.0 % and 7.0 %.
- CPU time of the self-test: about 8 minutes on one core of a loaded
  machine.

## 7. Deviations from the plan, all decided before the run

1. The plan's counts (463, 487, 24) are replaced by the counts of the
   registered definitions (417, 417, 0). Same side of the floor.
2. The plan's "offset" is implemented as adjustment terms fitted in
   both models, with a small ridge penalty, not as a frozen offset.
3. A power safeguard (K5) is added before the outcome is opened, as
   rule 4 of the loop asks. Direction: more ways to stop, none to
   confirm.
4. The locked control holds 40 % of the tumours, as in the plan; the
   split is stratified by cancer type only, because the outcome is
   not read before the safeguards.
5. Null loops shuffle A and R together, not the outcome, so that the
   link between the outcome and the adjustment terms is kept.

## 8. Sources

- Zehir et al. 2017, Nat Med: https://doi.org/10.1038/nm.4333 (title
  checked on Crossref today).
- Strona et al. 2014, the "curveball" algorithm:
  https://doi.org/10.1038/ncomms5114 (title checked on Crossref today;
  that E23's code follows it exactly is not verified).
- Canisius et al. 2016: https://doi.org/10.1186/s13059-016-1114-x
  (title checked on Crossref today; not read).
- van de Haar et al. 2019: https://doi.org/10.1016/j.cell.2019.05.005
  (title checked today; content from memory, unverified).
- In the repository: `docs/PLAN-BOUCLE-DUAL.md`,
  `sim/comutation_topology.py`,
  `protocol/PREREG-E23-size-energy-topology.md`,
  `results/comutation_topology_log.txt`.
