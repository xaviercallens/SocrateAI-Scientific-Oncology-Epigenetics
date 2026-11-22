# Pre-registration — E39, the shape of the T-cell arrangement in breast tumours and death from breast cancer

**Registered 2026-11-22. No feature (topological, density, marker or clinical) has been set against survival on the real
files, not even by a Kaplan–Meier curve by group.** Loop iteration 65. Written by a language model; not reviewed by a
human. Script: `sim/tissue_topology.py`. Log: `results/tissue_topology_log.txt`.

**Origin.** `docs/MODELE-RESEAU.md`, section 5, "Étage 2 — R-tissu". The hypothesis written there was approved by the
owner for this test. The owner also asked that the tissue biomarkers be added: generic ones (immune fraction, CD8
density, Ki-67) and breast-specific ones (ER, HER2, PAM50, IntClust). The test must say, by a rule fixed here, which of
them carry information on survival, and whether topology adds anything beyond both groups.

**What this test can show.** It can show whether a number that describes how T cells are arranged in a tumour sample
(rings around an empty centre, at 10–60 µm) **goes with** death from breast cancer in two archived cohorts, after
other descriptions of the same tissue and the usual clinical facts are taken into account. **It cannot show** a cause,
a mechanism of immune exclusion, or anything about a person. **No clinical or therapeutic statement is made or
allowed.**

**Two changes to the brief, forced by the data and the controls; the decision to run as written is recorded in
section 8.** (1) The Basel panel has no CD8 antibody, so replication is on all T cells. (2) The brief's statistic,
total H1 persistence, fails its own positive control: a planted ring *lowers* it. The registered statistic is therefore
the largest persistence in the window. Total persistence is kept as a read-out.

## 0. What has been seen (structure only)

Read on the real files on 2026-11-22, by `scratchpad/e39work/structure.py`, `struct2.py`, `struct3.py` and the two
loaders of the script. These read counts, labels, sizes, events and follow-up. **None of them computes a feature against
an outcome.** The outputs are kept in `scratchpad/e39work/structure_out*.txt` and `loader_counts.txt`.

**METABRIC IMC** (`SingleCells.csv` of Zenodo 7324285):
- 1,123,466 cells, 794 images, 718 patients. Images per patient: 1 (659 patients), 2 (43), 3 (15), 4 (1).
- Image extent 133 to 1,295 µm (median about 540 µm). Coordinates are in µm (1 µm pixels).
- Cells per image: 5 to 9,576 (median 1,295).
- 32 phenotype labels; their counts were read, and so was the table of phenotype against `is_epithelial`.
- CD8+ T cells per image: median 15, 75th percentile 48, 90th percentile 127. 349 images have at least 20.
  T cells (CD8, CD4, regulatory/exhausted) per image: median 28. 431 images have at least 20.
- 650 images have at least 600 cells and an extent of at least 300 µm in both directions: these are the images used
  for the geometry controls.
- The panel (`AbPanel.csv`) holds CD8a, CD4, CD3, Ki-67, ER, two HER2 clones, and others.

**METABRIC clinical.**
- 107 of the 718 IMC patients are **absent from the current cBioPortal `brca_metabric`** (import date 2026-01-05).
  97 of them are in `IMCClinical.csv`, with 35 deaths from breast cancer between them. They are lost because age is
  only in cBioPortal.
- Complete cases (age, size, positive nodes, grade, ER, HER2, PAM50 with claudin-low, IntClust, follow-up above 0):
  **581 patients, 186 deaths from breast cancer, 179 of them within 15 years**. Median follow-up of the living:
  132 months.
- On these 581 patients, the event of cBioPortal ("Died of Disease") and `IMCClinical.DeathBreast` agree for all 581.
  The times differ by less than 0.4 years (outcome against outcome only).
- Value counts of PAM50/claudin-low, IntClust, grade, stage, ER, HER2 and nodes were read.

**Basel IMC** (`Basel_SC_locations.csv`, `Basel_metaclusters.csv`, `Basel_PatientMetadata.csv`):
- 855,668 cells, of which 844,498 carry a metacluster. 381 cores.
- 289 tumour cores belong to 281 patients with `OSmonth`. Cores per patient: 1 to 4.
- Status of the tumour patients: "death by primary disease" 57, of which 55 fall within 15 years. *(Audit: the saved
  output `structure_out3.txt` says 56 within 15 years and 55 within 10 years among the 281. The 55 of the complete
  cases below, which K1 checks, comes from the loader and is not affected.)*
- Complete cases (N category known, ER known, follow-up above 0): **266 patients, 55 deaths from breast cancer
  within 15 years**. Median follow-up of the living: 85 months.
- T cells (metaclusters 3 and 5) per core: median 72. 255 cores have at least 20.
- The staining panel has **no CD8 and no CD4**.

**Zurich**: no survival (`OSmonth` empty for all 359 rows). It is not used.

**Simulations on made-up tissue** (scratch files `t2.py` to `t5.py`) compared nulls and statistics before this text
was fixed (section 3). They used no real file.

**Not seen.** No log of a run of this test exists. No real outcome was read, except the counts of events and the
follow-up times above. Other publications on these cohorts report associations of their own, for example Danenberg
et al.'s tumour-microenvironment structures with survival. Their sizes were not looked up; the gate size of section 4
is an assumption.

## 1. Data, cohorts and the cell types

**Discovery: METABRIC IMC.**
- Cells and phenotypes come from `SingleCells.csv`. Clinical data come from cBioPortal `brca_metabric`: age,
  `TUMOR_SIZE`, `LYMPH_NODES_EXAMINED_POSITIVE`, `GRADE`, `ER_STATUS`, `HER2_STATUS`, `CLAUDIN_SUBTYPE` (PAM50 with
  claudin-low), `INTCLUST`, `OS_MONTHS` and `VITAL_STATUS`.
- Outcome: death from breast cancer ("Died of Disease"). Other deaths are censored. Administrative censoring is at
  180 months.
- Sample: the 581 complete cases. Every complete case has at least one image.

**Replication: Basel IMC, tumour cores.**
- Outcome: `Patientstatus` = "death by primary disease"; time `OSmonth`; censoring at 180 months.
- Covariates: age, `tumor_size`, `PTNM_N` mapped to N0–N3 (an "x" is missing), grade, `ERStatus`, `HER2Status`.
- Sample: the 266 complete cases.

**Cell types.**

| | METABRIC (phenotype) | Basel (metacluster) |
|---|---|---|
| T cells (P1) | CD8+ T cells, CD4+ T cells, T_Reg & T_Ex | 3, 5 ("T cell") |
| CD8 T cells (P1-CD8) | CD8+ T cells | — (no CD8 in the panel) |
| Immune | B cells, CD38+ lymphocytes, CD4+ T cells, CD4+ T cells & APCs, CD57+, CD8+ T cells, granulocytes, macrophages, macrophages & granulocytes, T_Reg & T_Ex | 1–6 (Class "Immune") |
| Tumour | `is_epithelial` = 1 | 14–27 (Class "Tumor") |
| Ki-67 | "Ep Ki67+" among epithelial cells | 16 ("Proliferative") among tumour cells |

"CD4+ T cells & APCs" is not counted as T cells, because it mixes in antigen-presenting cells. The T-cell sets of the
two cohorts are not the same definition (phenotyping against PhenoGraph metaclusters). This is a limit (section 5).

**Model covariates, per patient.**
- Counts are pooled over the patient's images. Spatial scores are averaged over the patient's scored images. An image
  is scored for a cell type if it holds at least 20 cells of that type.
- Clinical core CC: age, log size, N category (METABRIC: 0 nodes; 1–3; 4–9; 10 or more), grade (1–3, numeric).
- Specific markers: ER, HER2, PAM50 with claudin-low (5 dummies; the reference is the largest group), IntClust
  (10 dummies; the reference is the largest group).
- Generic markers:
  - immune fraction, logit of (immune + 0.5)/(others + 0.5);
  - density of the type, log of (cells of the type + 0.5)/(all cells + 1);
  - Ki-67, logit among epithelial or tumour cells.
- Spatial baseline:
  - mixing score, log((tumour–immune pairs within 20 µm + 1)/(immune–immune pairs + 1));
  - Ripley ratio of the type at 10, 30 and 60 µm, the log of the pairs of the type within r over their exact
    expectation when the image's labels are permuted (+0.5 each);
  - an indicator "no scored image" (scores and Ripley set to 0, their null value).
- Continuous covariates are standardised within each cohort. Binary covariates and dummies are left as they are.

## 2. Topology (fixed)

- Filtration: the **alpha complex** of the centroids of the cell type. It is computed in the script by duality with
  the Delaunay triangulation: the H1 bars of a planar triangulation are the H0 bars of its dual graph in reverse order.
  It is checked against the Euler characteristic recomputed by brute force (safeguard K3).
- Scale: the distance between centroids, which is twice the alpha radius. **Window: 10 to 60 µm.**
- Statistics, from the same diagram:
  - **ring statistic** (registered): the largest persistence of an H1 bar clipped to the window;
  - **total persistence** (the brief's statistic; a read-out): the sum of all H1 bar lengths clipped to the window.
- **Null: density-matched and exchangeable.** The positions are kept. The labels are permuted within the image, inside
  square blocks of 200 µm whose offset is redrawn at each draw. This keeps the count of the type in each block, so the
  large-scale density (gradients) is kept and the arrangement at the scale of a ring is destroyed. There are 99 draws
  per image.
- **Image score:** Φ⁻¹((mid-rank of the observed value among the 99 draws + 0.5)/100). Its range is ±2.58. A score
  above 1.645 is a one-sided 5 % "flag".
- Patient score: the mean over scored images. P1 uses the T cells (`ring_t`), P1-CD8 the CD8 cells (`ring_cd8`).

## 3. Predictions and verdict rules

Models are Cox models with Breslow ties, fitted by the script itself (numpy).

**Baseline R0(x)**, for cell type x: CC + ER + HER2 + immune fraction + density of x + Ki-67 + mixing + Ripley of x at
10, 30 and 60 µm + the indicator of x. **Full F0(x)** = R0(x) + PAM50 + IntClust.

**P1 — the T-cell ring score predicts death from breast cancer beyond R0 and F0, in METABRIC, and replicates once in
Basel with frozen coefficients.**
- *Discovery holds* if the likelihood ratio of R0+ring against R0 is above 3.84, the same holds for F0+ring against
  F0, the coefficient has the same sign in both, and every fit converged. No direction is registered.
- *Replication* (Basel, once):
  - the coefficients of R0 and R0+ring fitted on METABRIC are frozen;
  - the Basel model is a Cox model with two columns, the frozen baseline score and the ring score; it gives the hazard
    ratio of the ring score per SD with a 95 % Wald interval;
  - the C-index gain is C(frozen R0+ring score) − C(frozen R0 score), Harrell, on Basel;
  - replication holds if the interval excludes 1, the sign is that of discovery, and the gain is at least 0.01.
- **CONFIRMED** if discovery and replication hold. **REFUTED** otherwise: this is the doc's rule (interval including
  1, or C-index gain below 0.01), plus a failed discovery. **UNINFORMATIVE** if gate G1 fails or a safeguard fails.
- *Predicted: UNINFORMATIVE* (written after the preview of section 4b, which says that K4 and G1 will very probably
  fail on the real design). *If the run were informative, predicted: REFUTED.* Reasons:
  - our earlier topological work found that β1 measures mostly decorrelation and density, and that the topological
    advantage vanished under realistic counts;
  - here the baseline already holds density, Ripley at the same scales and mixing;
  - Basel has 55 events, so only a large effect can replicate;
  - I expect topology **not** to add beyond density;
  - if discovery holds, I expect the Basel interval to include 1.

**P1-CD8 — the brief's cell type, METABRIC only.**
- The same discovery rule, with CD8 cells. It cannot be confirmed: there is no CD8 in Basel.
- Verdicts: "HOLDS IN DISCOVERY ONLY", "REFUTED IN DISCOVERY", or UNINFORMATIVE if gate G1c fails.
- *Predicted: REFUTED IN DISCOVERY.*

**P2 — which tissue markers carry information (METABRIC; Basel read-outs).**
- *Each marker alone beyond CC* (read-out labels; seven markers): immune fraction, CD8 density, Ki-67, ER, HER2, PAM50,
  IntClust. A marker "CARRIES INFORMATION" if its likelihood ratio exceeds the chi-square quantile at 1 − 0.05/7 for
  its degrees of freedom (1, 1, 1, 1, 1, 5, 10).
- **P2a, generic beyond specific:** the block (immune fraction, CD8 density, Ki-67) added to CC + ER + HER2 + PAM50 +
  IntClust; likelihood ratio above the 0.95 chi-square quantile on 3 df. CONFIRMED / REFUTED; UNINFORMATIVE if G2a
  fails. *Predicted: CONFIRMED, weakly* (immune and CD8 density are expected to carry some information that subtype
  does not).
- **P2b, specific beyond generic:** (ER, HER2, PAM50, IntClust) added to CC + the generic block; 17 df. CONFIRMED /
  REFUTED; UNINFORMATIVE if G2b fails. *Predicted: CONFIRMED.*
- *Expected single-marker labels:* PAM50 and IntClust carry information, and so do probably Ki-67 and HER2. ER may
  not: its effect fades over 15 years, and one coefficient averages it. Immune fraction and CD8 density are uncertain.
- Basel read-outs, no verdict:
  - the generic score with frozen METABRIC weights (T-cell density in place of CD8, proliferative tumour cells in place
    of Ki-67), and the ER/HER2 score, each beside the frozen clinical score;
  - with 55 events only large effects would show.
- P1 answers "does topology add beyond both", because F0 holds both groups.

**Read-out without verdict.** The total persistence (`tp_t`) added to R0(T) in METABRIC, printed with the result of
its own geometry controls.

**At most five verdict lines:** P1, P1-CD8, P2a, P2b, and the stop line if a safeguard fails ("E39: UNINFORMATIVE (…)").
One run.

## 4. Power gates and calibration (binding; computed in the run before any real outcome is read)

**The simulated worlds.**
- Real design: the real covariates and scores of the 581 and 266 patients.
- Exponential times. The log-hazard is the sum of assumed effects:
  - age 0.10, size 0.25, nodes 0.45, grade 0.25 per SD;
  - ER −0.30, HER2 +0.40;
  - immune −0.10, T or CD8 density −0.20, Ki-67 +0.20 per SD;
  - PAM50 against Luminal A: LumB 0.5, Her2 0.7, Basal 0.7, claudin-low 0.5, Normal 0.2;
  - these effects are from memory, unverified, and used only to make worlds;
  - plus the planted ring effect.
- Censoring times are drawn from the cohort's censored follow-up times, capped at 180 months.
- The baseline rate is set so that the expected number of events equals the real count (179 and 55).
- No real association enters.

**The gates.**
- **G1 (P1):** ring log-HR 0.405 per SD (HR 1.5), **an assumption**, 400 worlds. The whole chain must give CONFIRMED
  in at least 80 %. Powers at HR 1.25 and 2.0 are printed beside it.
- **G1c (P1-CD8):** discovery holds in at least 80 % at HR 1.5.
- **G2a / G2b:** CD8 density log-HR −0.25 per SD with the assumed effects (subtypes included), 200 worlds. The
  generic and the specific block pass in at least 80 % each.
- **K6, calibration under H0** (ring effect 0, 400 worlds): discovery holds in at most 8 % (T and CD8), and P1 is
  CONFIRMED in at most 8 %. Otherwise the test is UNINFORMATIVE.

**Read in the self-test of 2026-11-22** (`selftest.txt`, PASS, 24 checks). Made-up design: 520 METABRIC-like
patients with 217 events, 466 Basel-like patients with **298** events, made-up tissue, 60 worlds per gate:

| What is planted | Result |
|---|---|
| ring score log-HR 0.405 (gate G1) | CONFIRMED in 0.82 (discovery 0.95; Basel interval excludes 1 in 1.00; C gain ≥ 0.01 in 0.85) |
| ring score log-HR 0.223 / 0.693 | 0.07 / 1.00 |
| CD8 ring score 0.405, discovery only (G1c) | 0.92 |
| CD8 density −0.25 (G2a / G2b) | generic block 0.87, specific block 0.97 |
| nothing (K6) | discovery 0.05 (T) and 0.05 (CD8); CONFIRMED 0.00 |
| nothing, 100 more worlds | discovery 0.04; CONFIRMED 0.00 |
| log-HR 0.7 on the ring score, one world | discovery HR 1.80 [1.48, 2.19]; Basel 1.52 [1.35, 1.71], C gain +0.040: CONFIRMED |

**A lesson from the made-up files, written here because it bears on the prediction.** In the made-up tissue the hazard
was raised by a *ring in the tissue* (HR 3.3, 40 % of patients). The ring score then added **nothing** beyond the
baseline: discovery HR 1.03 [0.85, 1.24], P1 REFUTED. The planted ring also raises Ripley's ratio at 30 µm (its
correlation with the ring score is 0.57), and Ripley is in the baseline. A ring is a cluster at the scale of its own
width. The test asks for the *loop* beyond the *clustering*. That is the right question, but it is hard to pass.

The made-up design had 298 Basel events. **The real Basel has 55**; see section 4b.

**The real gates are those computed in the run.**

## 4b. Preview on the real design (outcomes simulated; done during preparation, declared)

`scratchpad/e39work/gate_preview.py` ran the functions of the script on the real files. It used a different seed (3939)
and never called `run()` or `analyse()`.
- It read real positions, real cell labels and real covariates. It also read the number of real events and the
  censored follow-up times, which `simulate()` uses.
- Every outcome entering a fit was simulated. **No feature was set against a real outcome.**
- It took 45.5 minutes of processor time, including 200 extra worlds at HR 2.
- Output: `scratchpad/e39work/gate_preview_out.txt`.

`ring_real.py` varied the strength of the planted ring on 120 real images. It used positions only, with synthetic
labels.

| What | Real design |
|---|---|
| K4, negative control (real T labels permuted), 188 images | flagged 0.043 (≤ 0.08: pass) |
| K4, positive control, registered ring (36 + 24 cells), 271 images | **found 0.683 (≥ 0.80: FAIL)** |
| K4, gradients x² / x⁴, 300 images | flagged 0.067 / 0.050 (pass) |
| K4, ring score against log count under permutation | r = −0.029 (pass); raw largest persistence r = +0.910 |
| total persistence (the brief's statistic), positive control | found 0.000 |
| G1, HR 1.5, 400 worlds | **CONFIRMED 0.672 (FAIL)**: discovery 0.995, Basel interval excludes 1 in 0.770, C gain ≥ 0.01 in 0.725 |
| G1 at HR 1.25 / HR 2.0 | 0.190 / 0.990 (and 0.98 in 200 more worlds) |
| G1c, CD8, HR 1.5 | 0.998 (pass) |
| G2a / G2b | 0.800 (pass, at the floor) / 0.895 (pass) |
| K6 under H0, 400 worlds | discovery 0.043 (T), 0.055 (CD8); CONFIRMED 0.000 (pass) |
| ring_real: 48 ring + 12 other cells | found 0.97 (only 67 of 120 images have 48 cells in the annulus) |
| ring_real: 36 + 24 cells, annulus 50–60 µm | 0.86 (7 images) |
| ring_real: 30 + 30 cells, annulus 25–40 µm | 1.00 (18 images) |

Also read, without outcome:
- 330 of 581 METABRIC and 238 of 266 Basel patients have a scored image for T cells; 272 of 581 have one for CD8.
- The ring score correlates with T density at −0.13 and with Ripley 30 µm at −0.09.
- The mean ring score of scored patients is −0.12 (METABRIC) and −0.15 (Basel): real T cells are slightly *less*
  ring-like than labels permuted inside 200 µm blocks.
- Real tissue holds a median of 44 cells per 100 × 100 µm, against 69 in the made-up tissue. The registered ring is
  sparser there, which is why it is found less often.

**Consequence, written before the run.** As registered, **the run will very probably label P1 and P1-CD8
UNINFORMATIVE**, through K4 (the ring control fails on real geometry) and, for P1, through G1 (55 Basel events are too
few at HR 1.5). Their real outcome will then not be read. P2 does not depend on topology and is read (G2a at its
floor). **No parameter was changed after this preview.** The options for the owner are in section 8.

## 5. Limits stated beforehand

- **Different T-cell definitions** in the two cohorts (phenotypes against metaclusters; no CD8 in Basel). A failure to
  replicate may come from the definition, not from biology. Within-cohort standardisation and a free slope on the
  frozen baseline soften, but do not remove, the difference between the panels.
- **One or a few small tissue samples** (TMA cores, images about 0.5 mm wide) per tumour. Rings larger than the image
  are not seen. The window is 10–60 µm: nests of hundreds of µm contribute only the part of their bar inside the
  window.
- **The null fixes positions.** It asks whether the T cells are arranged differently from other cells at the same
  places within 200 µm. Exclusion from tumour compartments larger than 200 µm is kept in the null and is not scored.
- **The ring statistic was chosen after simulations** of made-up tissue, which showed that total persistence fails the
  positive control and that a global permutation flags gradients. The choice used no real data. It is still a choice
  made with sight of a control.
- 97 METABRIC IMC patients (35 events) are lost because the current cBioPortal study lacks them (age unknown).
- Death from breast cancer as recorded by the cohorts. Treatment changed across the years of these cohorts and is not
  in the model.
- Proportional hazards are assumed over 15 years. ER is known to violate it (from memory).
- Many covariates for 179 events (about 30 in F0): the discovery likelihood ratio is valid in large samples; K6
  checks its calibration on the real design.
- METABRIC: Cambridge and other UK and Canadian centres; Basel: one Swiss hospital (from memory, unverified).
- **No statement on diagnosis, prognosis for a person, screening or treatment.**

## 6. Safeguards

- `--selftest` uses simulated tissue and outcomes only. It writes no log of the real run (its own made-up run writes
  into a temporary folder under `TMPDIR`). Every line printed in the real run comes from `analyse()`, `run()` or the
  loaders, which the self-test drives on made-up files with the real names and columns.
- **K1** counts: 1,123,466 cells, 794 images, 718 patients; 581 complete cases and 179 events within 15 years; Basel
  289 tumour cores, 281 patients, 266 complete cases, 55 events.
- **K2** cBioPortal and `IMCClinical.csv` give the same event for at least 99 % of shared complete cases, and times
  within half a year for 99 %.
- **K3** alpha H1 against the brute-force Euler characteristic, on the T cells of 4 real images, at 6 radii.
- **K4 geometry controls**, on up to 300 real images (positions real, labels synthetic or permuted):
  - **negative control** (the image's real T labels permuted at random): flagged in at most 8 %;
  - **positive control** (a planted ring of 36 cells between 45 and 65 µm from a random centre, plus 24 cells
    elsewhere): flagged in at least 80 %;
  - **specificity** (60 cells drawn with weight x² and x⁴ across the image, no ring): flagged in at most 8 % each;
  - **density**: |correlation of the ring score with log count| at most 0.10 under permuted labels.
  - The same numbers are printed for the total persistence. Its failure does not stop the run; it labels the read-out.
- **K5** every complete case has at least one image.
- **K6** section 4.
- **Which safeguard stops what.**
  - K1, K2 and K5 concern the data. They stop the whole run ("E39: UNINFORMATIVE (…)").
  - K3, K4 and K6 concern the topology. They make P1 and P1-CD8 UNINFORMATIVE, and those two are then not read on the
    real outcome. P2, which needs no topology, goes on.
  - This split was made after the preview of section 4b showed that K4 would otherwise stop P2 as well. It changes no
    bar.
- **G1, G1c, G2a, G2b** section 4. A failed gate is not a failed safeguard: the verdict it gates reads UNINFORMATIVE,
  and its real outcome is not read.
- **Order of the run:**
  - K1, K2, K3, K4, the features, K5, the gates and K6;
  - then the real outcome: P1 discovery, P1 replication, P1-CD8, P2, the Basel read-outs, the total-persistence
    read-out.
  - Every call that sets a feature against a real outcome is recorded. The self-test checks that none happens before
    the gates, none when K1 or K2 fail or all gates fail, and no P1 call when K4 fails (P2 is then still read).
- **One run:** the log is created at the start ("THE RUN HAS STARTED"). A launch that finds it stops with exit code 3
  and computes nothing. If the run stops on an error, the lines so far are written with a line saying so, and no
  verdict follows.
- Random generator: one, seed 39. Controls draw first, then features, gates, H0 worlds.
- **Processor time** (one core):
  - self-test: 7.7 minutes after the audit (PASS, 35 checks; `selftest.txt`; the preparer's version took 4.2 minutes for 24 checks). Its simulated negative control flagged 0.080 of 150 images, exactly at the bar: the bar has little margin;
  - real run: about 40 minutes, from the preview: 0.2 to load, 3.5 for the controls, 6.4 for the features, about 30
    for the gates and the H0 worlds, under a minute for the real fits. If K4 fails, the topology worlds are still
    computed; their lines are read-outs.
  - Tier C. Downloads are not redistributed (licences in `README-downloads.md`).

## 7. Choices the brief left open, made here

1. Alpha complex rather than Vietoris–Rips (both were allowed). It is exact in the plane and fast. gudhi could not be
   installed (system pip refuses, PEP 668); ripser 0.6.15 is installed but not used.
2. Window in distance between centroids (10–60 µm), that is alpha radius 5–30 µm.
3. **Ring statistic = largest persistence in the window** in place of total persistence (section 8).
4. **Block-stratified permutation, 200 µm**, in place of a permutation over the whole image (section 8). It is still a
   within-image permutation of labels with positions kept.
5. 99 null draws per image; score by probit of the mid-rank; at least 20 cells of the type to score an image.
6. Patients: counts pooled over images; scores averaged; an indicator for "no scored image".
7. Outcome from cBioPortal (as the brief says); `IMCClinical.csv` used only for K2.
8. Censoring at 15 years in both cohorts.
9. Stage taken as size and N category (stage is missing for 18 METABRIC patients and is coded differently in Basel).
10. Within-cohort standardisation; the Basel replication model has a free slope on the frozen baseline score.
11. Gate size HR 1.5 per SD for the ring score, an assumption.
12. P2 by likelihood ratios: single markers with a Bonferroni bar over 7 (labels), two blocks with a 0.05 bar
    (verdicts).

## 8. Departures from the brief, for the owner's decision before the run

1. **CD8 → T cells for replication.** The brief asked for CD8. Basel has no CD8 antibody in its panel, so no file of
   Zenodo 4607374 can give CD8 cells there (the 36.8 GB file was therefore not needed and not downloaded). The test
   keeps CD8 in METABRIC as P1-CD8 (discovery only) and replicates the T-cell version (P1). The other route would be a
   cohort with CD8 and survival. None was looked for.
2. **Total persistence → largest persistence.** On made-up tissue (self-test and `t3.py`–`t5.py`):
   - a planted ring is **never** flagged by total persistence (0 of 150 images in the self-test). The ring removes
     many small loops between scattered cells, so the total goes down;
   - the largest persistence finds the ring in at least 80 %;
   - with a permutation over the whole image, both statistics flag a density gradient in 30–90 % of images (the D2
     lesson again);
   - with 200 µm blocks the gradient is flagged near the nominal 5 %.
   The brief's statistic is computed and printed as a read-out.

If the owner refuses either change, the run should not be launched as registered.

3. **What the preview implies (section 4b): the owner's choice, before the run.**
   - **(a) Run as registered.** P1 and P1-CD8 are expected UNINFORMATIVE (K4, and for P1 also G1); P2 is read. Cost
     about 40 minutes.
   - **(b) Change the ring of the positive control** to a denser one (for instance 48 + 12 cells, found 0.97 on real
     geometry). This change would be made *after* seeing that the registered control fails on real tissue. It must be
     written as an amendment, with this preview quoted. It does not touch G1.
   - **(c) Change G1**, for instance by keeping the doc's rule but setting the gate size at HR 2.0 (power 0.99). That
     amounts to saying that only an effect of HR 2 per SD can be refuted here.
   - **(d) Add a cohort** with CD8 or T cells and more deaths, which would fix both problems. None is in hand.
   - The preparer recommends (a), or (b) + (c) written as a dated amendment. Choosing (b) or (c) silently would be a
     forking path.

**Decision, recorded 2026-11-22 before the run: (a), the test runs as written.**
- Departures 1 and 2 above stand as registered. Nothing in sections 1–7 is changed: not the ring of the positive
  control (36 + 24 cells between 45 and 65 µm), not the gate size (HR 1.5 per SD), not any bar, window, null, count,
  seed or order.
- **Option (b) is not taken.** The registered ring was found in 0.683 of real images in the preview. A denser ring
  would be chosen *because* it passes on the real geometry. A control tuned until it passes no longer tests anything:
  its purpose is to be able to fail.
- **Option (c) is not taken** for the same reason. G1 was computed on the real design and gave 0.672. Moving the gate
  size until the power reaches 0.80 would turn the gate into a description of the design. A gate that is moved after
  its power is seen does not gate anything.
- Option (d) is not available: no other cohort is in hand.
- **What follows, by the rules of sections 3 and 6, if the run reproduces the preview.**
  - K4 fails, so P1 **and P1-CD8** read UNINFORMATIVE, and neither is set against a real outcome. This holds although
    G1c passed in the preview: K4 is a safeguard of the topology, and section 6 lets it block both topological
    predictions. P1-CD8 is read only if K4, K3 and K6 all pass in the run itself.
  - P1 would also be UNINFORMATIVE through G1, even if K4 passed.
  - P2 needs no topology and is read if G2a or G2b passes. In the preview G2a stood at its floor (0.800). If it falls
    below 0.80 in the run, P2a reads UNINFORMATIVE, while P2b and the single-marker labels are still read.
  - This outcome was foreseen in section 4b and is accepted: a test that says "uninformative" when the design cannot
    answer is doing its job.
- The two departures were written for the owner's decision. This text records the decision taken for the programme
  on 2026-11-22. It does not record a separate written approval by the owner.

## 9. Changes made by the audit (2026-11-22, before the run)

Made by a second language-model agent. **No registered rule, bar, seed, size, window, null, panel, count or order
was changed.** In particular, neither the ring of the positive control nor the gate size was touched (section 8).
The audit never ran the script without `--selftest` and never set a feature against a real outcome. On the real
files it read only cell positions and phenotypes (part (b) below), and it re-read the preparer's saved outputs. The
originals are kept as `tissue_topology_before_audit.py`, `PREREG-E39-metabric-topology_before_audit.md`,
`selftest_before_audit.txt` and `README-downloads_before_audit.md`.

**(a) Rules against code.** Every bar, gate and rule of sections 2–4 and 6 is in the code as written:
- the window is 10–60 µm in distance;
- the ring statistic is the largest clipped H1 persistence;
- the null permutes labels inside 200 µm blocks with a random offset (99 draws), and the score is the probit of the
  mid-rank;
- R0 and F0 hold the registered adjustment set (density of the type, immune fraction, Ki-67, mixing, Ripley at 10,
  30 and 60 µm, the "no scored image" indicator, age, size, N category, grade, ER and HER2; F0 adds PAM50 and
  IntClust);
- the discovery, replication and P2 bars, G1/G1c/G2a/G2b, K1–K6 and the order of section 6 are as written;
- the Basel replication applies the frozen METABRIC coefficients of R0 and R0+ring;
- complete cases are 581 and 266;
- a failed K3, K4 or K6 blocks P1 and P1-CD8 only.

Precisions, with the text left as written:
- **P1-CD8 and K4.** K4 blocks P1-CD8 as well as P1. If K4 fails in the run as it did in the preview, P1-CD8 reads
  UNINFORMATIVE even though G1c passes. This follows from section 6 and is now stated in section 8. Reading P1-CD8
  after a failed K4 would break the registered rule.
- **The Basel hazard ratio of the ring score.** It comes from a two-column Cox fit on Basel (the frozen baseline score
  with a free slope, and the ring score), as sections 3 and 7.10 say. Only the C-index gain uses the frozen ring
  coefficient itself. The doc's "coefficient figé" therefore holds for the C-index part of the refutation rule. For
  the interval part, the ring slope is refitted beside a frozen baseline.
- **A fit that does not converge.** Discovery then fails, or replication then fails, so the verdict reads REFUTED, not
  UNINFORMATIVE. This is what section 3 writes ("every fit converged" is part of the discovery rule).
- **The total-persistence read-out** is printed only when G1 passes and K3, K4 and K6 pass. Its own positive control
  fails anyway (0.000 in the preview).
- **The order of the random draws.** K3 draws from the generator (its choice of images and its jitter) before the
  controls draw.
- **The weights of the Basel P2 read-out.** The generic score is fitted in METABRIC with T-cell density, not CD8
  density, and then applied to Basel.
- **Section 0, Basel.** The saved output gives 56 deaths within 15 years among the 281 patients, not 55. A note was
  added there. The 55 of the complete cases is unaffected.
- **The doc counts 693 tumours.** That is the abstract of Danenberg et al. The files hold 718 patients and 794 images.
  The test uses the counts of the files.

**(b) The alpha-complex code against an independent implementation.** gudhi 3.13.0 was installed for the audit only
(`pip install --target`, scratch folder). Its `AlphaComplex` H1 diagrams were compared with `h1_alpha` on 154
clouds:
- 30 uniform, 15 ring + noise and 15 clustered simulated clouds, plus 5 near-regular grids;
- the T cells of 40 real METABRIC images, and all cells of 19 real images (up to 3,117 cells);
- positions only.

Results:
- **Bar endpoints agree to within 6e-13 µm** on every non-degenerate cloud, and so do the two window statistics.
- On grids and on some dense real clouds, a few bars shorter than 1e-6 µm differ in count. This comes from the
  comparison's filter on zero-length bars. Once both sides are filtered alike, the counts and lengths agree to 2e-14.
- Ripser (Vietoris–Rips, a different filtration) gives a largest persistence of about 0.84–0.93 of the alpha value in
  distance units. Its correlation with the alpha value is 0.97–0.99, except on clustered clouds, where both values
  are small.
- **No discrepancy was found.** The comparison scripts and their outputs are in the audit folder
  (`h1_compare.py`, `h1_compare_out.txt`, `h1_grid_detail.py`).

**(c) Self-test strength: 20 mutants.** Each mutant was made on a copy of the script and run with the full
`--selftest`. "Before" is the self-test of the preparer (24 checks). "After" is the self-test with the audit's checks
(35 checks).

| Mutant | Before | After |
|---|---|---|
| m01 null permuted over the whole image | caught | caught |
| m02 density normalisation dropped (raw persistence as score) | caught | caught |
| m03 Ripley dropped from R0 | **missed** | caught (A2) |
| m04 Basel coefficients refitted instead of frozen | caught only by chance (G1 failed in the made-up world) | caught (A3, A4) |
| m05 C-index bar wrong (gain ≥ −0.01) | **missed** | caught (A4) |
| m06 gate G1 not wired | caught | caught |
| m07 real outcome fitted before the gates (outside `real()`) | **missed** | caught (A6) |
| m08 event and time swapped in `fit()` | caught | caught |
| m09 replication run on METABRIC instead of Basel | **missed** | caught (A3) |
| m10 180-month censoring dropped in the loader | **missed** | caught (A7) |
| m11 K4 not wired into the topology safeguard | **missed** | caught (A9b) |
| m12 total persistence used as the ring score | caught only by chance | caught (A8) |
| m13 PAM50 and IntClust missing from F0 | **missed** | caught (A2) |
| m14 P2 single-marker bar 0.05 in place of 0.05/7 | **missed** | caught (A5) |
| m15 CI rule broken (interval allowed to include 1) | **missed** | caught (A4) |
| m16 a failed topology safeguard also blocks P2 | caught | caught |
| m17 alpha edge values wrong (Gabriel only) | caught | caught |
| m18 DC_MIN 0.001 | caught | caught (also A1) |
| m19 P1-CD8 reads the T-cell score | **missed** | caught (A2) |
| m20 ER dropped from R0 | **missed** | caught (A2) |

Eleven mutants were missed before and two were caught only by chance. All 20 are caught now.

Checks added (`audit_checks()`; simulated tissue and outcomes only). They draw from the self-test's generator only
after every earlier check, so every earlier line is reproduced unchanged, apart from processor times and the new
usage text.
- **A1** the registered constants, written a second time by hand.
- **A2** R0 and F0 against the hand-written lists of section 3, and the lines P1 and P1-CD8 recomputed from them.
- **A3** the replication: C-indices and hazard ratio recomputed from the frozen METABRIC coefficients on the Basel
  table.
- **A4** the replication rule through `p1_replication` itself, on five hand-made tables: an interval including 1, a
  C gain below 0.01, an opposite sign, and a small table where the interval includes 1 although the gain is above
  0.01.
- **A5** the P2 bars, degrees of freedom and block contents.
- **A6** a clock on every Cox fit of the made-up run. No fit uses the run's own outcome before the K6 line. This
  holds whether or not the call goes through `real()`.
- **A7** the loaders' time and event against the made-up files, with censoring at 180 months, and `fit()` passing
  them to `cox()` in that order.
- **A8** the patient ring score is the image's largest-persistence score; the density and Ripley values are as
  registered.
- **A9** G1 failing alone: P1 is not read; P1-CD8 and P2 are read.
- **A9b** K4 failing alone, with the gates and K6 passing: P1 and P1-CD8 are not read; P2 is read.
- **A10** strict arguments (parsing only).
- The earlier check "an error stops with a line and no verdict" was adapted to the new traceback lines.

**(d) Real-run robustness.**
- `main()` now parses its arguments strictly. It accepts exactly `--selftest` alone, or exactly two existing,
  distinct directories and no option. The first must hold `extracted/MBTMEIMCPublic/SingleCells.csv`, the second
  `singlecell_locations/Basel_SC_locations.csv`. The script must sit in `sim/` beside `results/`. Before, an unknown
  option was ignored silently, and two swapped directories reached the loaders.
- The one-run guard is unchanged: the log is opened with `open(…, "x")`, and a second launch exits with code 3.
- A failed safeguard is written as UNINFORMATIVE (checked for K1, K2, K4, the gates, G1 alone and K4 alone).
- An exception now also logs its last four frames, as file name, line and code. No folder path is written, so no
  home path can enter the log.
- `ASSUMED` (the effects of the simulated worlds) now carries a comment: assumptions from memory, unchecked.
- Self-test: PASS, 35 checks, 7.7 minutes of processor time on a loaded machine (13.7 minutes of wall time). The
  earlier figure was 4.2 minutes for 24 checks.
- Real run: about 40–45 minutes of processor time on one core, from the preview (45.5 minutes including 200 extra
  worlds). Allow about an hour of wall time.

**(e) Text.**
- No clinical claim was found. The heading and section 5 exclude statements on diagnosis, prognosis for a person,
  screening and treatment.
- Citations checked on PubMed:
  - Danenberg et al., Nat Genet 2022;54:660–669, doi:10.1038/s41588-022-01041-y;
  - Jackson et al., Nature 2020;578:615–620, doi:10.1038/s41586-019-1876-x (281 patients with survival, as used here);
  - Curtis et al., Nature 2012;486:346–352, doi:10.1038/nature10983;
  - Pereira et al., Nat Commun 2016;7:11479, doi:10.1038/ncomms11479;
  - Rueda et al., Nature 2019;567:399–404, doi:10.1038/s41586-019-1007-8.
  - All agree with the text.
- The two Zenodo licences were re-read from the API: `cc-by-4.0` and `cc-by`.
- No personal name or home path was found in the deliverables. The data paths named in `README-downloads.md` are
  on the data disk.
- Statements from memory are marked as such: the assumed effects (section 4 and now the code), ER and proportional
  hazards, and the centres of the cohorts. The gate size is marked as an assumption.
- Left open by the audit, closed by the preparer before registration: "Loop iteration 65" is correct (E37 = 63,
  E38 = 64, E39 = 65, E40 = 66), and section 6 now quotes the current self-test figures.

**Exact command of the one real run** (after copying `tissue_topology.py` to `sim/` and this text to `protocol/`;
`results/tissue_topology_log.txt` must not exist):

```
cd <repository root> && TMPDIR=/mnt/data/xdev-cache/tmp python3 -P sim/tissue_topology.py \
  /mnt/data/xdev-cache/elenchus-geo/tissue/metabric_imc /mnt/data/xdev-cache/elenchus-geo/tissue/basel_zurich_imc
```
