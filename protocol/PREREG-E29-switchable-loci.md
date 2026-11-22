# Pre-registration — E29, switchable loci: do sites found in both methylation states across cell lines keep a displaced state longer after a demethylating pulse, beyond what annotation already says?

**Registered 2026-11-22, before any day-21 value was set against the
predictor.** Loop iteration 55. Written by a language model;
not reviewed by a human. Rank 3 of `docs/PLAN-BOUCLE-DUAL.md`. It
replaces the draft `docs/brouillons/DRAFT-PREREG-switchable-loci.md`;
every change from the draft is listed in section 6.

This test feeds nothing into the statistical model S or the dual
model D. For the cell model M it could at most support a prior: a
class of loci keeps the memory of a perturbation in culture. A bulk
array cannot show two stable states in one cell, so the words
"bistable" and "reversion" are not used in any verdict.

**Stated first, because it decides the outcome.** A design check made
today on the predictor alone (section 0) shows that the gate of the
plan cannot be passed on this array: the mean beta across the 39
lines, which the plan puts in the baseline, already tells which probes
are "switchable". The safeguard K6 measures this on the full array
before any day-21 value is used. **Predicted result: K6 fails and E29
is UNINFORMATIVE.** If so, this is not a refutation of the hypothesis.
It is a statement about the design.

## 0. What has been seen

- **Literature (tier L), records only.** Checked today through
  Crossref or PubMed (title, authors, journal; papers not read):
  Li et al. 2014, Oncotarget 5(3):587–598, doi 10.18632/oncotarget.1782,
  PMID 24583822, source of GSE57342. Huang, Ernberg and Kauffman 2009,
  Semin Cell Dev Biol 20(7):869–876, doi 10.1016/j.semcdb.2009.07.003.
  Yang et al. 2014, Cancer Cell 26(4):577–590,
  doi 10.1016/j.ccr.2014.07.028, source of GSE51810. Chen et al. 2013,
  Epigenetics 8(2):203–209, doi 10.4161/epi.23470, PMID 23314698
  (abstract read: 6 % of the array probes may give spurious signals by
  cross-hybridisation). The owner's census of bistability
  (doi 10.5281/zenodo.24131124, record read today): 754 networks with
  a witness among 10,523, 3,891 undecided. `results/threshold_log.txt`
  (opened today): three steady states only for theta between 0.957
  and 1.037.
- **The data file, header only.** 678 columns: 338 samples, each
  followed by a detection p, one probe column and one empty column.
  The 60 columns of the annex are each found once.
- **Counts on the first 100,000 probes, mock and day-3 samples only,
  before exclusions** (computed today with the registered
  definitions): switchable 13,864; pinned 10,044; predictor undefined
  184. Eligible / eligible and switchable / eligible and pinned:
  HCT116 4,618 / 610 / 951; COLO201 19,814 / 2,268 / 5,085;
  DLD1 29,945 / 3,902 / 5,901; Lovo 16,276 / 1,519 / 3,975;
  SW620 13,495 / 1,611 / 3,010; SKCO1 9,247 / 819 / 2,015;
  CACO2 1,871 / 233 / 454. The draft gave slightly different counts
  (13,918 and 10,017; differences under 0.4 %); its code was not kept
  and its counts could not be reproduced exactly.
- **Design check on the same 100,000 probes, predictor only, outcome
  simulated.** After exclusions, switchable probes are 9 to 14 % of
  the eligible probes of a line. The mean beta across the 39 lines
  separates switchable probes from the others with an area under the
  curve of 0.90 to 0.96 by line; the mean and its square give 60 to
  70 % of the variance of S. With a simulated recovery lowered in the
  switchable class by 0.545, 0.8 and 1.2 standard deviations, the
  median gain of the gate was +0.0039, +0.0058 and +0.0074, for a bar
  of 0.02 (10 simulated outcomes each). No day-21 column was read for
  this check.
- **Manifest.** 485,577 probes; 11,648 on X or Y; 89,678 with a SNP
  flag; 3,156 not CpG probes. With the cross-reactive list, 361,944
  probes are kept before the predictor filter.
- **Declared exposure.** G4g (seen): the area under the curve of the
  frozen STAY and BACK sets per line — HCT116 0.776, CACO2 0.610,
  COLO201 0.373, median of six other lines 0.484 — and CACO2 near
  full recovery. The HCT116 number was reproduced today with the code
  of this test (0.776; STAY 581, BACK 2,446). The breast and ovarian
  columns were read once descriptively in G4g. G4f to G4k: island
  class, gene-body mark and expression go with recovery in HCT116. The
  general claim of G4f/G4g was refuted; the prior for this test is
  low.
- **Not seen.** No day-21 value of any line was set against S, its
  classes, the mean beta or any annotation.

## 1. Harness (fixed)

**Probes.** Excluded, in this order: probes that are not CpG probes
or not in the manifest; probes on chromosome X or Y; probes with a
SNP flagged in the manifest (`Probe_SNPs` or `Probe_SNPs_10`); the
29,233 cross-reactive probes of Chen et al. 2013
(doi 10.4161/epi.23470); probes whose predictor is undefined.

**Predictor (no colorectal line).** The day-3 mock samples of 26
breast and 13 ovarian lines (annex). A value is valid if it is present
and its detection p is at most 0.01. Per probe, over the valid lines:
lo = share with beta below 0.3; hi = share above 0.7;
S = min(lo, hi); mean = mean beta. The predictor is defined if at
least 35 of the 39 lines are valid. Classes: **switchable** S ≥ 0.2;
**pinned** S = 0 and hi = 1.

**Outcome (definitions of G4g).** In colorectal line L, a probe is
eligible if its three samples are valid, beta(mock) ≥ 0.8 and
beta(day 3) ≤ beta(mock) − 0.2.
R21 = (beta(day 21) − beta(day 3)) / (beta(mock) − beta(day 3)).
"Low recovery" = R21 below the median of the line's eligible probes.
DLD1 and Lovo have a day-1 mock only (annex).

**Lines.** HCT116, COLO201, DLD1, Lovo, SW620, SKCO1. **CACO2 is in
no verdict** (ceiling seen in G4g). A line is evaluable with at least
**2,000** switchable and 2,000 pinned eligible probes.

**Models.** B0 ("annotation only"): logistic model of low recovery on
island relation (island, shore, shelf; open sea as reference), probe
design type, gene region (promoter, body, 3'UTR), depth at day 3
(beta(mock) − beta(day 3)), mean, mean squared, and membership of the
STAY set of G4f. B1 = B0 + S. The gene-region indicators are not
exclusive. Columns are standardised on the training lines. A ridge of
0.001 keeps the fit defined; it changes nothing visible.

**Leave one line out.** For each evaluable line in turn, B0 and B1 are
fitted on the other lines and read on that line. No line is "locked":
every line's recovery was seen in G4g with another predictor. This
replaces the locked control (rule 6 of the loop, declared deviation).

**Metric:** the median over evaluable lines of AUC(B1) − AUC(B0) on
the held-out line.

**Null loops.** S is shuffled among kept probes inside island class ×
decile of the mean, 200 times, and the whole comparison is replayed.

## 2. Predictions and verdicts

- **G2 (is S more than tissue identity?).** Among switchable probes
  with at least 22 valid breast lines and 11 valid ovarian lines:
  the share with S ≥ 0.1 among the breast lines alone **and** S ≥ 0.1
  among the ovarian lines alone. CONFIRMED if the share is at least
  50 %. REFUTED otherwise; then G1 is UNINFORMATIVE and no day-21
  value is used. Predicted CONFIRMED.
- **G1 (the gate; the only verdict on the hypothesis).** CONFIRMED if
  the median gain is at least 0.02, **and** is above the 95th
  percentile of the 200 null loops, **and** the gain is positive in at
  least two thirds of the evaluable lines. REFUTED in every other
  case. Predicted: **not reached** (K6 fails). If it is reached:
  REFUTED.

**Read-outs without verdict** (printed only if no safeguard fails):
per line, P(R21 of a switchable probe < R21 of a pinned probe), with
an interval from 200 resamples of the chromosomes; the same on depth
(outside 0.35–0.65 the read-out is confounded with depth); CACO2,
shown apart; the same read-out with recovery at day 68 in GSE51810
(HCT116); class sizes; the share of null loops reaching 0.02.
Predictor-only read-outs, printed before the verdict: per line, how
far the mean beta tells the class; the Spearman correlation of S
between the two tissues.

## 3. Safeguards

If one fails, the script prints `E29: UNINFORMATIVE`, no verdict, and
no day-21 value is set against the predictor.

- **K1** checksums (sha256) of the five inputs: the GEO file of
  GSE57342 (7c33a357…), of GSE51810 (dbddb2d2…), the GPL13534 manifest
  (df3d5009…), the saved STAY list (f6ea8dfb…), the cross-reactive
  list (4e962d36…). Full values are in the script.
- **K5** each of the 60 columns of the annex is found exactly once,
  followed by its detection p.
- **K4** the counts of section 0 on the first 100,000 probes are
  reproduced exactly.
- **K2** G4g is reproduced: the STAY set recomputed from GSE51810
  equals the saved list; HCT116 gives STAY 581, BACK 2,446 and an
  area under the curve of 0.776 (to three decimals).
- **K3** at least four evaluable lines.
- **K6, power on the real design.** The recovery is simulated on the
  real eligible probes (annotation effects, noise, and a recovery
  lower by 0.545 standard deviation in the switchable class; this is
  an area under the curve of 0.65 between classes, the bar G4g used
  for a lag). 20 simulated outcomes. Each is judged by G1, with 19
  shuffles of its own instead of 200: there the gain must be above
  every one of the 19 shuffles, in place of the 95th percentile.
  Needed: G1 CONFIRMED in at least 16 of 20. No real day-21 value
  enters K6.
- `--selftest`, simulated data only (section 5).
- One run, one core. The log is not edited. No clinical statement.
  Tier C; literature tier L. GEO files and the probe list are not
  redistributed.

**Rule 9 of the loop.** A failure of K6 is an UNINFORMATIVE by the
test's own power gate. If the test before it ended the same way, the
loop stops.

## 4. Limits stated beforehand

- **The comparison of the hypothesis is itself a difference of mean.**
  A probe high in some lines and low in others has a lower mean beta
  than a probe high everywhere. With the mean in the baseline, the
  gate can only see what "two states" adds at equal mean, that is
  two-state probes against probes intermediate in every line. Few
  such intermediate probes are eligible on this array. A gate without
  the mean would not answer the objection "the mean seen another
  way". This is why the design is expected to be blind.
- **The gate has no sign condition, as in the plan.** It measures
  what S adds, in either direction. The hypothesis is one-sided (lower
  recovery in switchable probes). If G1 were CONFIRMED with a negative
  coefficient of S on the training lines (printed per line), the
  result would go against the hypothesis and must be reported so. The
  simulated effect of K6 is in the direction of the hypothesis.
- A site high in one line and low in another may differ for genetic
  reasons (copy number, sequence) or by tissue of origin; the
  exclusions and G2 reduce this and do not remove it.
- Bulk arrays average alleles and cells: no site is shown to have two
  states in a cell.
- Predictor and outcome come from the same laboratory and the same
  arrays. One culture per line and day, one drug, 21 days.
- The baseline has annotation only: the gene-body mark and expression
  of G4h/G4k exist for HCT116 alone. A pass would mean "adds to
  annotation", not "adds to everything known".
- The six lines are not a random sample of anything; their recovery
  was seen before with another predictor.
- The cross-reactive list is a third-party copy of the supplement of
  Chen et al. 2013 (CpG probes only; the non-CpG probes are excluded
  as a whole). It was not compared with the publisher's file.
- K6 depends on the simulated outcome: normal noise, fixed annotation
  effects, a step effect on the class. Another shape of effect could
  be easier or harder to see.
- Nothing here concerns a return towards a normal state, a tissue, a
  person, a cause of cancer or a treatment. A passed gate would
  support "the locus class predicts memory of a perturbation in
  culture" and no more. A failed gate, or an UNINFORMATIVE, leaves M
  unchanged.

## 5. What the self-test showed (simulated data only)

Numbers from `selftest.txt`.

- **A favourable design** (many probes intermediate in every line, so
  the mean does not tell the class; 100,000 synthetic probes written
  to files and read back by the real-run code). All safeguards pass.
  A planted class effect of 0.545 SD is CONFIRMED: median gain
  +0.0267, positive in 5 of 5 lines, null loops at most +0.0002. The
  planted class difference is recovered (0.66 to 0.68 for 0.65
  planted). K6 there: 20 of 20.
- **No effect.** G1 REFUTED, median gain 0.0000. In 20 further null
  worlds G1 is confirmed 0 times.
- **Class identical to an annotation class** (two-state probes are
  exactly the shore probes): REFUTED, although the class read-out
  alone reaches 0.73. The read-out is not the verdict.
- **Effect of the mean, not of the two states:** REFUTED.
- **Tissue marker** (high in one tissue, low in the other): G2
  REFUTED, G1 UNINFORMATIVE, outcome not read. The draft's rule would
  have passed this world (Spearman +0.73).
- **Floor.** Each line cut to exactly 1,000 switchable eligible
  probes: power 0.88 for 0.545 SD (40 worlds). Cut to 2,000: power
  1.00. The median gain is the same (+0.0233 and +0.0228): the floor
  changes the noise only. The floor is set at 2,000. Smaller effects
  are not seen at either floor: 0.33 SD gives a gain of +0.009, 0.45
  SD +0.016, for a bar of 0.02.
- **A design built like the real array** (few probes intermediate in
  every line; the mean tells the class with an area under the curve
  above 0.9): K6 fails, 0 of 20; median planted gain +0.0035. With
  0.8 and 1.2 SD the gain is +0.0054 and +0.0075. No class effect
  reaches the bar there. A REFUTED on such a design would say nothing;
  K6 stops the test before the outcome is read.
- A wrong checksum, a wrong K4 or K2 expectation, too few lines and a
  missing column each give `[FAIL]`, `E29: UNINFORMATIVE` and no
  verdict line.
- **Even on the favourable design the gate sees only a large effect:**
  0.545 SD and above. It does not see a third of a standard
  deviation.
- The self-test was corrected before it passed. Its first synthetic
  array let the mean tell the class; K6 failed there, and this is how
  the blindness of the design was found, then checked on the real
  predictor. Two expectations of mine were wrong and were rewritten:
  in a world without effect the class read-outs (day 21 and day 68)
  are not exactly 0.5, because the classes differ by annotation.
- Six checks of the rule G1 on gains given in advance: the bar, the
  null band and the two-thirds rule each decide alone.
- CPU time of the self-test: 9.3 minutes on one core in the kept run
  (10 to 16 minutes in earlier runs, on a loaded machine).

## 6. Changes from the draft

1. **Cross-reactive list.** The draft named none. Source found and
   checked: Chen et al. 2013, doi 10.4161/epi.23470. File: a
   third-party copy, 29,233 CpG probes
   (https://github.com/sirselim/illumina450k_filtering, file
   `48639-non-specific-probes-Illumina450k.csv`; the original address
   at the authors' hospital no longer serves it). Non-CpG probes
   (3,091) and the 65 SNP probes are excluded as a whole.
2. **Evaluability floor.** Raised from 1,000 back to 2,000 (self-test,
   section 5).
3. **The draft's floor rule is dropped.** "Raise the floor if the
   smallest effect seen is above a third of the spread of R21" cannot
   be met by any floor: the bar of 0.02 and the share of the class set
   what the gate can see, not the number of probes.
4. **Power safeguard K6 added**, on the real design, before the
   outcome (rule 4 of the loop). Planted effect: 0.545 standard
   deviation, fixed before any power was computed.
5. **G2 changed.** The draft asked for a Spearman correlation of at
   least 0.5 between S of the two tissues over all probes. A probe
   high in one tissue and low in the other has S = 0 inside each
   tissue, like most probes; it does not lower that correlation. The
   rule now counts, among switchable probes, those with both states
   inside each tissue. The Spearman correlation is kept as a read-out.
6. **G1 completed.** The draft left one case without a verdict (gain
   above the bar and the null band, positive in fewer than two thirds
   of the lines). It is REFUTED.
7. **Baseline B0.** The square of the mean is added (stricter). The
   mean was already in the draft's baseline.
8. **Predictor made exact.** Valid value, 35 valid lines of 39,
   shares over valid lines; exact columns in the annex.
9. **K4 counts replaced** by counts computed today with the registered
   definitions (the draft's could not be reproduced exactly).
10. **K1 covers five files**, not two.
11. **Sources.** Huang 2009 and Yang 2014 checked on Crossref. The
    draft's statement "Li et al.: 63 cancer cell lines" was not
    checked against the paper; the header of the file names 53 lines
    (26 breast, 14 colorectal, 13 ovarian).
12. **Run time.** A few minutes to read the file. About 10 minutes if
    K6 fails; up to about 1 hour if it passes.

13. **Added by the audit, before the run (2026-11-22).** No bar, order
    or rule was changed. (a) K6: the text now says what the script
    does with 19 shuffles (gain above every one of them). (b) Section
    4: the gate has no sign condition; how an opposite sign must be
    read. (c) Self-test: six checks of the rule G1 on gains given in
    advance, so that the bar, the null band and the two-thirds rule
    each decide alone. (d) The script writes the log even if it stops
    on an error.

## Annex — columns of `GSE57342_processed_data.txt.gz`

Predictor, breast (26): `breast_MDA231_Mock_day3`,
`breast_MDA468_Mock_day3`, `breast_MDA453_Mock_day3`,
`breast_HCC1569_Mock_Day3`, `breast_T47D_Mock_Day3`,
`breast_EFM19_Mock_Day3`, `breast_MCF7_Mock_Day3`,
`breast_BT20_Mock_Day3`, `breast_HCC38_Mock_Day3`,
`breast_SUM149_Mock_Day3`, `breast_SUM159_Mock_Day3`,
`breast_ZR7530_Mock_Day3`, `breast_HCC1500_Mock_Day3`,
`breast_MDA415_Mock_Day3`, `breast_MDA436_Mock_Day3`,
`breast_EFM192A_Mock_Day3`, `breast_HCC1419_Mock_Day3`,
`breast_MDA175_Mock_Day3`, `breast_HCC1954_Mock_Day3`,
`breast_HCC1187_Mock_Day3`, `breast_SKBR3_Mock_Day3`,
`breast_CAMA1_Mock_Day3`, `breast_BT474_Mock_Day3`,
`breast_MDA361_Mock_day3`, `breast_ZR751_Mock_dye3`,
`breast_HCC1937_Mock_day3`.

Predictor, ovarian (13): `ovarian_A2780_d3_Mock`,
`ovarian_CAOV3_d3_Mock2`, `ovarian_EF027_d3_mock`,
`ovarian_ES2_d3_mock`, `ovarian_Hey_d3_mock`,
`ovarian_Kuramochi_d3_mock`, `ovarian_OAW28_d3_mock`,
`ovarian_OV2008_d3_mock`, `ovarian_OVCAR3_d3_Mock`,
`ovarian_OVCAR5_d3_Mock`, `ovarian_OVKATE_d3_mock`,
`ovarian_SKOV3_d3_mock`, `ovarian_Tyknu_d3_mock`.

Colorectal lines (mock; day 3; day 21):

| Line | Mock | Day 3 | Day 21 |
|---|---|---|---|
| HCT116 | `colon_HCT116_Mock_D3` | `colon_HCT116_AZA_D3` | `colon_HCT116_AZA_D21` |
| COLO201 | `colon_COLO201_Mock_D3` | `colon_COLO201_AZA_D3` | `colon_COLO201_AZA_D21` |
| DLD1 | `colon_DLD1_Mock_Day1` | `colon_DLD1_AZA_Day3` | `colon_DLD1_AZA_Day21` |
| Lovo | `colon_Lovo_Mock_Day1` | `colon_Lovo_AZA_Day3` | `colon_Lovo_AZA_Day21` |
| SW620 | `colon_SW620_Mock_D3` | `colon_SW620_AZA_D3` | `colon_SW620_AZA_D21` |
| SKCO1 | `colon_SKCO1_Mock_D3` | `colon_SKCO1_AZA_D3` | `colon_SKCO1_AZA_D21` |
| CACO2 (apart) | `colon_CACO2_Mock_D3` | `colon_CACO2_AZA_D3` | `colon_CACO2_AZA_D21` |

GSE51810 (K2 and the day-68 read-out): `SAMPLE 1` to `SAMPLE 7`, each
followed by its detection p, as in G4e.
