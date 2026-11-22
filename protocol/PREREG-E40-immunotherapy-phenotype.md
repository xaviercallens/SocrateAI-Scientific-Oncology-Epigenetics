# Pre-registration — E40, the tumour-immune phenotype and response to atezolizumab (IMvigor210)

**Written 2026-11-22. No marker, signature or phenotype has been set against response or
survival on the real data in this test.** Loop iteration 66. Written by a language model;
not reviewed by a human. Script: `sim/immunotherapy_phenotype.py`; log:
`results/immunotherapy_phenotype_log.txt`. Approved by the owner as a test; the design below
was not read by the owner or the physician before it was written.

**Origin.** Stage 3 of the third model R (`docs/MODELE-RESEAU.md`, section 5, "Étage 3"): in
R a checkpoint inhibitor multiplies immune control in the tumour, E → E(1 + μ) (the form of
Butner et al. 2021). A multiplier needs something to multiply. So response should order
**inflamed > excluded > desert**. An excluded tumour should also respond less than an
inflamed one at equal density of immune cells. Section 7 of that document names this test
E40 and leaves one condition open: whether the phenotype is in the annotations. It is (section 0).
The owner added a second question: do **generic** markers of response to immunotherapy carry
the information, or do markers **specific to bladder cancer**? And does R's phenotype add
anything beyond TMB and PD-L1?

**What this test can show.** It can show that, in one single-arm trial of atezolizumab
(IMvigor210, metastatic urothelial cancer), a phenotype read by the trial's pathologists goes
with objective response, and with survival, in R's order or not.

**What it cannot show.**
- **Prediction against prognosis.** There is no control arm, so a marker that goes with
  response "to atezolizumab" cannot be told from a marker that goes with outcome under any
  treatment.
- **A mechanism.** An ordered response is what R predicts, but other models predict it too.
  A refutation would hurt R's stage 3; a confirmation would not prove it.
- **A use for a patient.** No statement on treatment, selection or prognosis for any person.
- **Topology.** The package has no images at cell resolution, so stage 2 (Betti numbers) is
  not tested.

## 0. What has been seen (declared)

**Downloaded** (curl, User-Agent "elenchus-lit-screen", into a new directory
`/mnt/data/xdev-cache/elenchus-geo/tissue/imvigor210/`; see the README beside this file for the
URLs, sizes and sha256):
- the package `IMvigor210CoreBiologies_1.0.1.tar.gz` (73,683,703 bytes, sha256
  `890b80da…4668a`). The vignette names a file `IMvigor210CoreBiologies.tar.gz`, but that URL
  answers 404. The file comes from the `packageVersions/` index, which lists 0.1.13, 1.0.0
  and 1.0.1;
- the vignette page and that index;
- cBioPortal JSON (study `blca_iatlas_imvigor210_2017`: study record, clinical attributes,
  molecular profiles, sample lists), plus the list of all studies and the clinical attribute
  names of the ten iAtlas studies. No cBioPortal sample or patient values were downloaded.

**Licence.** The package's `LICENSE` file (identical to `LICENSE.pdf`) is the Creative Commons
legal code "Attribution 3.0 Unported". It says: "Licensor hereby grants You a worldwide,
royalty-free, non-exclusive, perpetual (for the duration of the applicable copyright) license
… a. to Reproduce the Work … c. to Distribute and Publicly Perform the Work". Section 4(a)
adds: "You must include a copy of, or the Uniform Resource Identifier (URI) for, this License
with every copy of the Work You Distribute". The file does not name the licensor. The
`DESCRIPTION` says `License: file LICENSE`, authors D. Nickles and R. Bourgon. The data are
not redistributed by this test.

**Read on the real files, without any outcome against anything.**
- The structure of `cds.RData` (a DESeq `CountDataSet`):
  - 31,286 genes × 348 samples of raw counts;
  - an annotation of 25 columns;
  - a feature table (entrez id, symbol);
  - also `fmone.RData` (Foundation Medicine panel, 392 genes × 293 samples, five channels)
    and `human_gene_signatures.RData` (20 named gene lists).
- **The immune phenotype exists.** The column is `Immune phenotype`, documented in
  `man/cds.Rd` as "tumor immune phenotype, based on IHC assessment; one of the three: inflamed
  - robust CD8+ T-cell infiltration and PD-L1 expression, excluded - T cells accumulating in
  the extracellular matrix–rich stroma, desert - paucity of infiltrating lymphocytes". No
  substitute is needed.
- Counts of one variable at a time, on the 348 samples:
  - **Immune phenotype:** desert 76, excluded 134, inflamed 74, missing 64.
  - **IC Level:** IC0 97, IC1 132, IC2+ 118, missing 1.
  - **TC Level:** TC0 275, TC1 22, TC2+ 50, missing 1.
  - **Lund2:** UroA 102, Genomically unstable 70, Infiltrated 92, UroB 18, Basal/SCC-like 66.
    The 7-level `Lund` column was also counted.
  - **TCGA Subtype:** I 118, II 95, III 69, IV 66.
  - **TMB** ("FMOne mutation burden per MB"): 272 known (0 to 62, median 8).
  - **Neoantigen burden per MB:** 245 known.
  - **Others:** sex, race, BCG, ECOG, tobacco, metastatic sites, sample age, tissue,
    platinum, `sizeFactor`.
  - **ANONPT_ID:** 347 distinct. One patient (10285) has two samples; both are excluded
    phenotype, IC1, TC0, Lund GU, with TMB 4 and 5.
  - In `fmone`: 293 samples, 274 of them patients in `cds`. FGFR3 has 53 non-empty
    `known_short` calls, 1 `likely_short`, 3 amplifications. In the design, 49 of 274
    patients are mutated.
- **The outcome, marginally only** (allowed for power planning):
  - Best confirmed response: CR 25, PR 43, SD 63, PD 167, NE 50. So **68 responders among
    298 evaluable samples**.
  - **232 deaths** among the 348 samples (`censOS`).
  - `os` from 0.197 to 24.5 months, median 8.05.
- **An unplanned look, declared.** The first structural dump of `cds.RData` printed the
  first five values of every annotation column. For five samples this put phenotype,
  response class, `os` and `censOS` side by side. Two of them read excluded / responder /
  24.2 months alive and excluded / responder / 24.5 months alive. The values shown for the
  other three rows are not restated here (they were on screen; the audit did not look at
  them). Five rows of 348 carry very little information about the ordering (at most five of
  about 243 patients in P1, and only two of them described), but the look was not planned and
  these five rows stay in every line; no sensitivity analysis without them is registered.
  After it, every read printed marginal counts only.
- **Missingness of the outcome against the phenotype and TMB**, read before writing this text
  (needed for K2 and for power):
  - evaluable and phenotyped samples: 244;
  - evaluable, phenotyped and TMB known: desert 57, excluded 92, inflamed 56.
  - Which evaluable samples responded was not read.
- **The power of every line**, computed on the real design (real phenotype, PD-L1, TMB,
  signatures, Lund, TCGA, FGFR3 and evaluable flags) with **simulated** outcomes (section 4).
  The function that reads the outcome was not called; the log of events is
  `['evaluable']`. Correlations among markers, no outcome:
  - CD8 T-effector score with the phenotype step: +0.65;
  - CD8 T-effector score with PD-L1 IC: +0.61;
  - phenotype step with PD-L1 IC: +0.55;
  - TMB with the phenotype step: +0.12;
  - Pan-F-TBRS with the phenotype step: +0.15.
- The package's analysis code was read for its method (`Figure1.Rmd` lines 40–100,
  `R/customFunctions.R`: `filterNvoom`, `mySimpleVoom`, `gsScore`). The code holds
  statistical calls but no printed results. The figures were not rendered (R is not
  installed).

**Literature retrieved today (PubMed tools).**
- **Mariathasan et al. 2018**, Nature 554:544–548, PMID 29443960, doi
  [10.1038/nature25501](https://doi.org/10.1038/nature25501), full text PMC6028240. The
  sentences used are quoted in section 3. Of note:
  - "a significant proportion of tumours (47%) exhibited the excluded phenotype, whereas
    desert and inflamed tumours comprised only 27% and 26%";
  - "Average signal for the CD8+ Teff signature was lowest in desert, intermediate in
    excluded, and highest in inflamed tumours".
  - **The article reports no response rate by phenotype in the text retrieved.** Figure 2b is
    the distribution of phenotypes; the response shares by phenotype were not found.
- **Rosenberg et al. 2016**, Lancet 387:1909–20, PMID 26952546, doi
  [10.1016/S0140-6736(16)00561-4](https://doi.org/10.1016/S0140-6736(16)00561-4), abstract.
  It reports objective response rates of 26 % (IC2/3), 18 % (IC1/2/3) and 15 % (all 310),
  and: "Exploratory analyses showed The Cancer Genome Atlas (TCGA) subtypes and mutation load
  to be independently predictive for response".
- From memory, unverified, not used: later analyses of this cohort reporting response by
  phenotype.

**Replication cohort: not feasible as registered.**
- The ten iAtlas studies in cBioPortal have no pathologist phenotype and no PD-L1 IHC.
- Their `IMMUNE_SUBTYPE` attribute (Liu 2019, IMmotion150, three others) is a transcriptomic
  immune class, not inflamed/excluded/desert.
- The iAtlas copy of IMvigor210 has response, survival, TMB and neoantigens, but no
  phenotype.
- A substitute replication (a CD8 signature in melanoma or kidney cohorts) would test another
  question, under other drugs; it is not part of E40. The reuse terms of those cohorts were
  not read.

## 1. Harness (fixed)

**Unit.** One sample per patient: 347 patients. For patient 10285 the first sample in file
order is kept (decided on its non-outcome fields alone; both are alike). Counts and the
signature scores are computed on all 348 samples, as in the package; the duplicate is
dropped afterwards.

**Outcome.**
- **Objective response:** CR or PR = 1, SD or PD = 0, NE = not evaluable (out of every
  response line). This is the article's `binaryResponse`.
- **Overall survival:** `os` (months) and `censOS` (1 = death).

**Markers** (all fixed before any outcome is opened).
- **Phenotype step:** desert 0, excluded 1, inflamed 2.
- **PD-L1:** IC0/1/2+ coded 0/1/2; TC0/1/2+ coded 0/1/2.
- **TMB:** log2(1 + mutations per Mb), standardised over the patients.
- **Neoantigen burden:** natural log, standardised.
- **CD8 T-effector and Pan-F-TBRS scores** (the package's method, reimplemented):
  - genes with CPM ≥ 0.25 in at least a tenth of the samples;
  - edgeR TMM factors (reference = upper quartile nearest the mean, trims 0.3 / 0.05,
    weighted);
  - voom log2-CPM, each gene centred and scaled;
  - score = first principal component of the signature genes, signed like their mean;
  - then standardised.
  - Gene lists: those of the package (`CD 8 T effector`, 8 genes; `gene19`, the Pan-F-TBRS,
    19 genes). All 27 genes pass the filter.
- **FGFR3 expression:** the scaled voom value of FGFR3, standardised.
- **FGFR3 mutation:** 1 if `known_short` or `likely_short` holds a call for FGFR3 in the
  patient's FMOne sample; 0 otherwise; missing if the patient has no FMOne sample.
  Amplifications are not counted.
- **Lund2** (reference UroA) and **TCGA subtype** (reference I) as factors.

**Generic and specific, fixed here.**
- **Generic** markers of response to checkpoint inhibitors: TMB, neoantigens, PD-L1 IC,
  PD-L1 TC, CD8 T-effector, Pan-F-TBRS.
- **Bladder-specific:** FGFR3 mutation, FGFR3 expression, Lund and TCGA subtypes.

**Models.**
- Response: logistic regression with an intercept.
- Survival: Cox partial likelihood, Breslow ties (R's `coxph` uses Efron; the difference is
  small with these ties and no verdict sits near it, section 5).
- Every test is a likelihood ratio test of the tested terms, adjustment terms in both
  models.
- Each line uses the patients with every variable it needs (and an evaluable response for
  response lines). There are no other covariates.

**Order of the run, fixed.**
1. K0 (checksums).
2. Load the design without the outcome columns (they are removed in the reader).
3. K1 (counts, gene lists).
4. The evaluable flag (missingness only) and K2.
5. Power of every line on the real design, simulated outcomes.
6. **Then the outcome is opened.**
7. K3 (outcome counts).
8. **KA1–KA4 (known answer)**. One failure stops the run: E40 UNINFORMATIVE.
9. P1, then P2 if P1 is confirmed.
10. The secondary lines whose power passed, with Holm.
11. Read-outs.

## 2. Known answer first (positive control, like E32)

On the same data and with the article's own tests, four published associations must be
recovered: p < 0.05 and the published direction. If any is not, the run prints
`E40: UNINFORMATIVE` and computes nothing else. A failure would mean that the reader, the
normalisation or the coding differ from the article's, so nothing else could be trusted.

| Line | Published, quoted from Mariathasan 2018 | Test here |
|---|---|---|
| KA1 | "TMB is positively associated with response to atezolizumab (two-tailed t test p = 6.9 × 10^−7)" | Welch t test of raw TMB, responders minus non-responders > 0 |
| KA2 | "PD-L1 IC was associated with response (two-sided Fisher exact test p = 0.0038)" | exact test on the 3 × 2 table of IC0/1/2+ by response; responder share IC2+ > IC0 |
| KA3 | "CD8+ Teff signature score is positively associated with response (two-tailed t test p = 0.0087)" | Welch t test of the score |
| KA4 | "Pan-F-TBRS is significantly associated with response only in the excluded phenotype (two-tailed t test p = 0.0066)" and, in the text, "associated with non-response in excluded tumours" | Welch t test of the score among excluded tumours, responders minus non-responders < 0 |

Not a gate, printed as published fact: "PD-L1 protein expression on tumour cells (TC) … was
not associated with response (two-sided Fisher exact test; p = 0.72)".

*Predicted: all four RECOVERED.* These are the same data, and the article's numbers are
far from 0.05, except KA3 and KA4 (0.0087, 0.0066). KA4 is the least safe:
- the subgroup is small (about 113 evaluable excluded patients);
- (audit) the normalisation was checked against R before the run and is identical to machine
  precision (section 11), so this risk is removed;
- the article kept both samples of the one duplicated patient.

## 3. Predictions and verdict rules

**P1 — PRIMARY (R, stage 3).**
- **Rule.** Among evaluable patients with a phenotype (about 243), logistic regression of
  response on the phenotype step.
- **CONFIRMED** if all three hold:
  - the coefficient is > 0;
  - the likelihood ratio p is < 0.05;
  - the three response shares are **strictly** ordered inflamed > excluded > desert.
- **REFUTED** otherwise. The line says why: no positive trend, or a positive trend but the
  shares not ordered.
- **UNINFORMATIVE** if its power is under 0.80.
- *Predicted: CONFIRMED, with moderate confidence (about 60 %).*
  - For: the article shows CD8 T-effector signal ordered desert < excluded < inflamed, and
    that signal goes with response (KA3). PD-L1 IC goes with response (KA2) and correlates
    +0.55 with the phenotype step here. The article says "Data, largely from melanoma, have
    suggested that inflamed tumours are most responsive to checkpoint blockade".
  - Against: excluded tumours carry the Pan-F-TBRS signal tied to non-response, so excluded
    and desert may not separate. Strict ordering is then the likeliest way to fail.
- **What a refutation would mean.** The multiplier form of stage 3 does not hold as a
  monotone ordering in this trial. It would not touch stages 1 and 2.

**P2 — KEY SECONDARY, fixed sequence (read only if P1 is CONFIRMED; then at 0.05).**
- **Rule.** The phenotype step adds to TMB and PD-L1 IC on response: likelihood ratio on
  1 df, p < 0.05 and coefficient > 0.
- Reading it only after P1 keeps the family-wise error of {P1, P2} at 0.05.
- **Power on the real design: 0.69, under the gate** (section 4), because phenotype and PD-L1
  IC are correlated (+0.55). The real run recomputes it.
- *Predicted: UNINFORMATIVE by the gate.* If the gate passed in the run: REFUTED, weakly
  (IC holds much of the same information).
- NOT TESTED if P1 is not confirmed.

**Secondary family S1–S25: Holm at 0.05 over the lines whose power passes.**
- **Bars.** Power is computed at 0.05 / 25, which is conservative for Holm. A line "HOLDS"
  if Holm rejects it **and** its sign is the registered one, where a direction is
  registered. A rejected line with the wrong sign prints "WRONG SIGN".
- **Reading rule.** These lines answer the owner's question 2 descriptively. None of them
  can change P1.

| Line | Question | Direction | Power, real design | Predicted |
|---|---|---|---|---|
| S1 | phenotype trend, survival | HR < 1 | 0.83 | HOLDS, weakly |
| S2 | phenotype beyond TMB and IC, survival | HR < 1 | 0.46 | UNINFORMATIVE |
| S3 | inflamed vs excluded at equal CD8 signal, response (R's second clause) | + | 0.10 | UNINFORMATIVE |
| S4 | TMB, response | + | 0.89 | HOLDS (known answer) |
| S5 | neoantigens, response | + | 0.82 | HOLDS (published p = 2.7e-9) |
| S6 | PD-L1 IC, response | + | 0.76 | UNINFORMATIVE |
| S7 | PD-L1 TC, response | + | 0.82 | DOES NOT HOLD (published p = 0.72) |
| S8 | CD8 T-effector, response | + | 0.95 | DOES NOT HOLD (published p = 0.0087, above the Holm bar) — uncertain |
| S9 | Pan-F-TBRS, response | − | 0.97 | DOES NOT HOLD (association published only within excluded) |
| S10 | FGFR3 mutation, response | none | 0.29 | UNINFORMATIVE |
| S11 | FGFR3 expression, response | none | 0.92 | DOES NOT HOLD |
| S12 | Lund subtype, response | none | 0.35 | UNINFORMATIVE |
| S13 | TCGA subtype, response | none | 0.55 | UNINFORMATIVE |
| S14 | TMB, survival | HR < 1 | 0.99 | HOLDS (published LRT p = 2.0e-5) |
| S15 | neoantigens, survival | HR < 1 | 0.98 | HOLDS (published p = 0.00015, quartiles) |
| S16 | PD-L1 IC, survival | HR < 1 | 0.94 | DOES NOT HOLD — uncertain |
| S17 | PD-L1 TC, survival | HR < 1 | 0.86 | DOES NOT HOLD |
| S18 | CD8 T-effector, survival | HR < 1 | 1.00 | DOES NOT HOLD (published p = 0.0092, quartiles) — uncertain |
| S19 | Pan-F-TBRS, survival | HR > 1 | 1.00 | DOES NOT HOLD — uncertain |
| S20 | FGFR3 mutation, survival | none | 0.63 | UNINFORMATIVE |
| S21 | FGFR3 expression, survival | none | 1.00 | DOES NOT HOLD |
| S22 | Lund subtype, survival | none | 0.57 | UNINFORMATIVE |
| S23 | TCGA subtype, survival | none | 0.79 | UNINFORMATIVE (just under) |
| S24 | bladder-specific block beyond the generic block, response | none | 0.86 | DOES NOT HOLD |
| S25 | the same, survival | none | 1.00 | DOES NOT HOLD |

The powers are those of the blind dry check (section 4). The run's own values bind, and a
value near 0.80 (S6, S23, S5, S7, S1) may fall on either side.

**Q2 prediction in words.** The generic markers carry the information: TMB and neoantigens
most clearly, on both outcomes. The bladder-specific markers add nothing measurable beyond
the generic block. The Lund genomically unstable class goes with response in the article
("significantly higher response rate (two-sided Fisher exact test p = 1.6 × 10^−5)"), but its
line here is underpowered at 4 df (S12 UNINFORMATIVE expected). Whether R's phenotype adds
beyond TMB and PD-L1 (P2, S2) will most likely stay unanswered at this size.

**Verdict lines.** At most KA1–KA4, P1, P2, S1–S25, then a Q2 read-out without verdict. If a
safeguard fails: `E40: UNINFORMATIVE` and no verdict. One run.

**What the verdicts may be read as.**
- **Association in one trial.** P1 CONFIRMED means an association in R's direction in one
  single-arm trial, with a phenotype read by the sponsor's pathologists. It is not evidence
  that atezolizumab works better in inflamed tumours than another treatment would.
- **Already explored.** These data have been explored by the authors and by others. Only P1
  and S3 are R's own; the rest repeat, with a correction, what is largely published.

## 4. Power gates (binding, computed in the run before the outcome is opened)

**How.**
- On the real design: the real marker values, real missingness, real evaluable set. Outcomes
  are **simulated**:
  - response share 68/298;
  - survival exponential, with the hazard set so that 232/348 die under uniform censoring
    between 18 and 25 months.
- Power is the share of worlds in which the line reaches its verdict rule (P1: CONFIRMED;
  P2: p < 0.05 with the right sign; S lines: p < 0.05/25 with the right sign).
- 2,000 worlds for P1, 400 per other line.
- **Under 0.80: the line is UNINFORMATIVE and its real result is not computed.**

**Sizes (assumptions, not estimates).**
- **P1:** odds ratio 2.0 per phenotype step, about 12 %, 21 % and 35 % responders by step
  around the trial's 23 %. This is the size at which "inflamed > excluded > desert" would
  matter. P1 at 1.5 is printed beside it without a gate.
- **P2:** the same 2.0 on the phenotype, with TMB and IC planted at half that size (odds
  ratio 1.41).
- **Response lines:** odds ratio 2.0 per SD or per step; 2.5 for FGFR3 mutation; 3.0 for one
  subtype level (the first non-reference level). Adjustment terms are planted at half size.
- **Survival lines:** hazard ratio 1/1.5 per SD or step (1.5 for the Pan-F-TBRS); 0.5 for
  FGFR3 mutation and for one subtype level.

**Read on the real design with simulated outcomes (blind dry check, 2026-11-22; seed 40):**
P1 **0.893** (gate passed); P1 at 1.5: 0.476; **P2 0.688 (under the gate)**; S lines as in the
table of section 3. On the simulated design of the self-test the values were close (P1 0.897,
P2 0.745). **The real gates are those computed in the run.**

## 5. Limits stated beforehand

- **No control arm** (section 0, "What it cannot show").
- **One phenotype reading per tumour** by the trial's pathologists; its reproducibility is
  not known here. The phenotype is missing for 64 of 348 samples, perhaps not at random
  (missing tissue).
- **The archival sample** is not always from the time of treatment ("Sample age": 73 samples
  more than two years old). The phenotype may have changed.
- **R predicts an order, not a size.** The odds ratio 2.0 of the gate is an assumption.
  A refutation at this size says nothing about smaller effects (power at 1.5 is about 0.48).
- **Normalisation reimplemented** in Python (TMM, voom, PC1). (Audit, section 11: compared
  with the package's own functions run in R 4.3.3 with edgeR 4.0.16 and limma 3.58.1 on the
  counts only; same 17,659 genes kept, TMM factors, both scores and FGFR3 equal within 3e-14.)
  Breslow ties instead of Efron.
- **The single-gene FGFR3 expression, the FGFR3 mutation coding and the scales** (log, ordinal
  codes) are this test's choices.
- **Multiplicity is controlled** within P1/P2 (fixed sequence) and within S (Holm), not
  across the two together. KA is a gate, not a test.
- **Response by RECIST v1.1 on independent review** (per `man/cds.Rd`). Survival from start
  of treatment, at most 24.5 months.
- The duplicate patient: the first sample is kept; the article used samples.
- **Not untouched.** The data were analysed by the authors and many others. Five rows were
  seen jointly (section 0).
- **No clinical or therapeutic statement.**

## 6. Safeguards

- **K0** sha256 of the three data files, as registered (section 10 of the README).
- **K1** the counts of section 0, one variable at a time:
  - 348 samples, 347 patients, 31,286 genes;
  - phenotype, IC, TC, Lund2, TCGA;
  - TMB 272, neoantigens 245;
  - FMOne 293 samples, 274 patients in `cds`;
  - the two gene lists equal to the package's, every gene present, FGFR3 present.
- **K2** before the outcome is opened, missingness only:
  - evaluable samples 298;
  - evaluable and phenotyped 244 (the article's "immune phenotype (n = 244)");
  - evaluable, phenotyped, TMB known, by phenotype, within 1 of the article's
    57 / 91 / 56 (Fig. 2f).
- **K3** after it is opened: 68 responders among 298 evaluable samples, 232 deaths, all
  survival times > 0.
- **KA1–KA4** section 2.
- **Gates** section 4. A failed gate is not a failed safeguard: the line reads
  UNINFORMATIVE.
- **One run.** The log is created at the start ("THE RUN HAS STARTED"); a launch that finds it
  stops with exit code 3. An error in the middle writes the lines so far and a line saying so;
  no verdict follows.
- **The real run never runs without the file checksums.** The outcome reader is called once,
  after the gates.
- **Tier and handling.** Tier C; literature tier L. Downloaded files are not redistributed.

## 7. Choices the brief left open, made here

1. **The primary is the trend with strict ordering**, not one of the two pairwise contrasts.
   The pairwise read-outs are printed (shares and counts by phenotype).
2. **"Does the phenotype add beyond TMB and PD-L1?"** is P2, in fixed sequence after P1,
   because it is the owner's explicit question. Its survival version is S2.
3. **R's second clause** ("excluded responds less than inflamed at equal density") is S3,
   with the CD8 T-effector signal as the density. It is expected to be underpowered (0.10).
4. **Generic and specific lists** as in section 1. Pan-F-TBRS is counted as generic (stroma,
   not bladder).
5. **Response lines exclude NE**; survival lines use all patients.
6. **Holm over the lines that pass their gate**, with power computed at the Bonferroni bar.
7. **No adjusted read-outs** (ECOG, liver metastases), to keep the printed lines few. Named as
   a limit.
8. **No replication cohort** (section 0).

## 8. What the self-test showed (simulated data only; writes no log)

`python3 -P sim/immunotherapy_phenotype.py --selftest` → **PASS, 25 checks, 0.6 minutes of
processor time** (output `selftest.txt`).
- **The statistics** against independent computations:
  - logistic and Cox (with heavy ties) against direct numerical optimisation;
  - the exact 3 × 2 test against scipy's 2 × 2 test;
  - Holm on hand-made p values.
- **TMM:** a sample at twice the depth gets the same factor (1.000); fifty genes up eightfold
  lower it (0.652). The score is signed like the mean.
- **The reader, against a writer of the same format, on a simulated package of the real
  sizes:**
  - xz-compressed S4 objects, an environment holding the count matrix, factors with NA, and
    repeated symbols written as references;
  - one patient with two samples;
  - FMOne channels on fewer samples.
  - Counts, sample names, factors, NA and mutation calls are read back. The signature scores
    follow the planted signals (r = 0.99). The outcome columns are not in the design.
- **World A (published associations and R's order planted, odds ratio 2.5):**
  - full path from files to verdicts;
  - the outcome is opened after the gates (`['evaluable', 'outcome']` in that order);
  - KA1–KA4 RECOVERED, P1 CONFIRMED, P2 read and CONFIRMED;
  - every S line printed, and the Q2 read-out printed.
- **Stops without verdict:**
  - a wrong checksum (K0) and a wrong count (K1): the outcome is never touched;
  - a wrong published size (K2): only the evaluable flag was read;
  - a wrong outcome count (K3): no KA line.
- **World B** (no TMB, PD-L1 or signature effect): KA NOT RECOVERED, the run stops before P1.
- **World C** (phenotype acting as inflamed > desert > excluded): P1 REFUTED ("trend
  positive, but the three shares are not strictly ordered"), P2 NOT TESTED.
- **World D** (gates failed by hand): P1, P2 and all 25 S lines UNINFORMATIVE, none computed.
- **World E** (three S gates passed): Holm over exactly those 3 lines; P2 UNINFORMATIVE.
- **Calibration:**
  - no phenotype effect: P1 confirmed in 1 of 200 worlds (0.5 %);
  - nothing planted: some S line holds in 1 of 100 worlds.
- **Guards:** a second launch is refused; bad arguments are refused; an error path writes its
  line.
- **Earlier failed self-tests, kept:**
  - `selftest_try1_failed.txt` (a key error; world C: a known answer failed by chance at the
    weaker simulated TMB size);
  - `selftest_try2_failed.txt` (worlds D and E: KA2 failed by chance at the weaker simulated
    PD-L1 size; the simulated sizes of TMB, IC and CD8 were then raised; no registered bar or
    size changed);
  - `selftest_try3_before_K2_fix.txt` (PASS, before the K2 correction of section 9).
- **Not exercised by the self-test** (before the audit): the few lines of `main()` that open
  the log for the real run and write it at the end. Since the audit they are in `launch()`,
  which the self-test runs on a simulated package (section 11).

## 9. Correction made before registration (from the blind dry check)

The first version registered K2 as "evaluable and phenotyped = 204 ± 2", reading the "n = 204"
of Extended Data Fig. 2g. The blind dry check on the real files (missingness only) found 244,
and K2 failed. The article's Extended Data Fig. 1a gives "immune phenotype (n = 244)" for this
set. 204 (57 + 91 + 56) is the set that also has TMB (the models of Fig. 2f use TMB). K2 now
checks both: 244 exactly, and 57 / 91 / 56 within 1 with TMB known (found 57 / 92 / 56). No
outcome value was read to make this correction.

## 10. Sources

- Mariathasan S, et al. Nature 2018;554:544–548. PMID 29443960.
  https://doi.org/10.1038/nature25501 (full text PMC6028240, read today).
- Rosenberg JE, et al. Lancet 2016;387:1909–20. PMID 26952546.
  https://doi.org/10.1016/S0140-6736(16)00561-4 (abstract, read today).
- Butner et al. 2021, eLife, https://doi.org/10.7554/eLife.70130, as cited in
  `docs/MODELE-RESEAU.md` (not reopened today).
- Data: http://research-pub.gene.com/IMvigor210CoreBiologies/ (vignette, package 1.0.1,
  LICENSE); cBioPortal API, study `blca_iatlas_imvigor210_2017` (metadata only).
- In the repository: `docs/MODELE-RESEAU.md`, `protocol/PREREG-E32-known-answer-trial.md`,
  `protocol/PREREG-E37-biomarker-panel.md`.

## 11. Changes made by the audit (2026-11-22, before the run)

An independent audit (a second language-model agent, not a human) read the rules, the code, the
self-test and the texts before the single run. **It set no marker or phenotype against response
or survival, and never called the outcome reader.** On the real files it read only what the
blind dry check reads (checksums, design, the evaluable flag, power with simulated outcomes;
`tools/dry_blind.py` was read first: it calls `evaluable_of` and never `outcome_of`) and, for
the reader check, the design objects (counts, gene ids, symbols, the 21 non-outcome annotation
columns, FMOne, gene lists). Work files: `loop/E40_audit/`. **No rule, bar, size, seed, gene
list or registered count was changed.** Originals kept as `*_before_audit.*`.

**(a) Rules against code and against the article.**
- The four known answers, checked today in the full text of Mariathasan 2018 (PMC6028240;
  PubMed tools). Every quotation in section 2 is exact.
  - KA1, TMB higher in responders, "two-tailed t test p = 6.9 × 10^−7" (Fig. 1d–e). Article
    population: the FMOne set, n = 251 (Extended Data Fig. 1a). Here: evaluable patients with
    TMB in `cds`, so not exactly the same set.
  - KA2, PD-L1 IC with response, Fisher p = 0.0038 (Fig. 1a). The direction (IC2+ above IC0) is
    not stated in those words; it follows from "IC2+ tumours had a significantly higher CR
    rate" and from Rosenberg 2016. Population: evaluable samples with IC (`Figure1.Rmd`), the
    same as here.
  - KA3, CD8 T-effector higher in responders, p = 0.0087 (Fig. 1b). Population: the 298
    evaluable RNA-seq samples, the same as here, at patient level.
  - KA4, Pan-F-TBRS "associated with non-response in excluded tumours only" (text), p = 0.0066
    (Fig. 2d). Population: evaluable, phenotyped samples, excluded only, the same as here.
    `Figure2.Rmd` prints both the raw t-test p values and the same multiplied by 3; which one
    the legend gives is not stated. Either way the bar here (raw p < 0.05) is the weaker one.
  - Also exact: TC p = 0.72, 47 / 27 / 26 %, n = 244, n = 204, 57 / 91 / 56, 68 against 230,
    TNB p = 2.7e-9 and 0.00015, TMB survival 2.0e-5, CD8 survival 0.0092, Lund GU 1.6e-5.
    Rosenberg 2016 (PMID 26952546) and Butner 2021 (PMID 34749885,
    doi 10.7554/eLife.70130) metadata checked.
- Code against the rules: the P1 trend and strict ordering, P2 read only when P1 is confirmed,
  Holm over the lines read, the 0.80 gates computed before the outcome is opened, one sample per
  patient (first in file order; for patient 10285 rows 256 and 257, the first kept), the
  evaluable set (CR, PR, SD, PD; NE out), and K2 (244 exactly; 57 / 91 / 56 within 1) all
  match sections 1–6. Survival lines use all patients.
- **The gates are deterministic.** The run draws them from seed 40 in the same order as the
  blind dry check. The audit's rerun of that check with the audited script gave the same
  powers to the third decimal: P1 0.893 (passes), P2 0.688 (under), and S1, S4, S5, S7, S8,
  S9, S11, S14–S19, S21, S24, S25 at or above 0.80. S23 at 0.792 stays under.
- One wording remark, no change: when P1 is not confirmed **and** P2 is under its gate, the line
  prints "UNINFORMATIVE" and not "NOT TESTED". Nothing is computed in either case.

**(b) Reader and normalisation, checked on design objects only.**
- **Second reader.** `rdata` 1.1.0, installed again in the audit folder, parsed the same files.
  The counts (31,286 × 348), gene ids, sample names, feature symbols (65 missing), the 21
  non-outcome annotation columns, the five FMOne channels with `ANONPT_ID`, and the 20 gene
  lists are all **identical**. No discrepancy.
- **Normalisation in R.** The package's own `filterForVoom`, `mySimpleVoom`, the scaling and
  `gsScore`, copied from `R/customFunctions.R` and `Figure1.Rmd`, were run in R 4.3.3 with
  edgeR 4.0.16 and limma 3.58.1, on the counts only:
  - the same 17,659 genes are kept;
  - TMM factors differ by at most 4.9e-15;
  - CD8 T-effector and Pan-F-TBRS scores differ by at most 2.5e-14 (r = 1, same sign);
  - scaled FGFR3 differs by at most 5.3e-15;
  - no signature gene symbol is duplicated.
  - The sentences of sections 2 and 5 that called the normalisation approximate were changed.
- Marginal facts: no neoantigen value is 0, so the log is finite. TMB has one 0 (log2(1 + x)
  is used). The FMOne set has no duplicated patient.

**(c) Strength of the self-test: mutation test.** Each mutant is a copy of the script with one
edit; the self-test runs on it. "Caught" means it does not PASS.

| Mutant | Before the audit | After |
|---|---|---|
| M01 phenotype levels swapped (desert 1, excluded 0) | **missed** | caught |
| M02 responder coding inverted (outcome reader) | caught | caught |
| M03 Holm replaced by no correction inside the run | **missed** | caught |
| M04 the Holm function replaced by no correction | caught | caught |
| M05 P2 read when P1 fails | caught | caught |
| M06 secondary gate not wired | caught | caught |
| M07 P1 gate not wired | caught | caught |
| M08 KA4 direction flipped | caught | caught |
| M09 KA1 direction flipped | caught | caught |
| M10 known-answer stop not wired | caught | caught |
| M11 duplicate sample kept | caught | caught |
| M12 survival time and event swapped in the fit | caught (by chance, calibration) | caught |
| M13 survival time and event swapped in the reader | caught | caught |
| M14 NE counted as evaluable | caught | caught |
| M15 strict ordering made non-strict | **missed** | caught |
| M16 S-line power at 0.05 instead of 0.05/25 | **missed** | caught |
| M17 outcome opened before the gates | caught | caught |
| M18 one-run guard disabled | caught | caught |
| M19 K3 not wired | caught | caught |
| M20 registered sign of S lines ignored | **missed** | caught |
| M21 survival lines restricted to evaluable patients | **missed** | caught |
| M22 exception not caught | caught | caught |
| M23 error not marked UNINFORMATIVE in the log | (new code) | caught |
| M24 unknown option dropped silently (the old argument rule) | (old behaviour) | caught |
| M25 PD-L1 IC levels swapped | — | caught |
| M26 last sample of the duplicated patient kept | — | caught |
| M27 log write moved out of `finally` | — | not caught: equivalent (the `except BaseException` already writes) |
| M28 "WRONG SIGN" read as "HOLDS" | — | caught |

- **Why M01 was missed.** The simulated world built its phenotype step from the script's own
  `PHENO` map, so a wrong map moved the planted effect with it. The simulation now uses a
  literal map. It draws the same numbers, so every earlier self-test value is unchanged.
- **Checks added** (`audit …` in the self-test). They use their own random generator (4041),
  so every line of the earlier self-test output is unchanged apart from processor time.
  - Holm in the run: equal to Holm computed independently, in 80 simulated worlds; in 7 of
    them, no correction would have changed a verdict.
  - Phenotype coding read against the labels.
  - Survival: S14 holds in world A with hazard ratio < 1; the likelihood ratio equals a direct
    Cox fit; all patients are used.
  - Direction: wrong-sign data give a wrong sign, and a run prints "WRONG SIGN" for them.
  - Strict ordering on a tie: a significant trend with 30 % = 30 % < 80 % is not confirmed.
  - The power bar: S3 at 0.05/25 has less power than at 0.05.
  - Launch and log (below).
- `--selftest` now: **PASS, 33 checks, 1.4 minutes of processor time** (`selftest.txt`; the
  earlier output is `selftest_before_audit.txt`).

**(d) Robustness of the real run (code changed).**
- **Arguments.** Before the audit, any argument starting with "-" was dropped silently. So
  `--selftset PKG` or `--dry PKG` would have started the one real run. Now the script accepts
  exactly `--selftest`, or exactly one folder that holds `data/cds.RData`. Anything else
  prints the usage and exits with code 2, before the log is created.
- **Errors.** An exception now also writes `E40: UNINFORMATIVE`. The run moved from `main()`
  into `launch()`, which:
  - writes the log in a `finally` block;
  - also catches an interruption (KeyboardInterrupt) and logs it as UNINFORMATIVE.
- **The self-test now exercises the real launch** on a simulated package, each time with a log
  in a temporary folder (`results/` is never touched, even by a mutant):
  - a wrong checksum: the K0 failure is written to the log, which ends with UNINFORMATIVE;
  - an error: written to the log, which ends with UNINFORMATIVE, exit code 1;
  - an interruption: written to the log, which ends with UNINFORMATIVE;
  - a second launch: refused with code 3, and the log is unchanged.
- The text "not exercised by the self-test" (section 8) was updated.

**(e) Texts.**
- No clinical claim found. The script's docstring said "S1-S26"; it now says S1–S25.
- **The five-row slip** was described for two rows of five only. Section 0 now says so, says the
  five rows stay in every line, and says no sensitivity analysis without them is registered.
  The audit did not view these rows.
- No personal name or home path was found in the deliverables. The README now gives
  `python3 -P` (with `-I`, numpy is not found on this machine) and lists the audit's tools.

**Real run, unchanged in substance.** First copy `immunotherapy_phenotype.py` to `sim/` and this
file to `protocol/`, and commit. Then, from the repository root:
`python3 -P sim/immunotherapy_phenotype.py /mnt/data/xdev-cache/elenchus-geo/tissue/imvigor210/extracted/IMvigor210CoreBiologies`.
The expected time is about 2.5 minutes of wall clock: reading and normalising about 30 s, the
gates about 95 s of processor time, the rest seconds.
