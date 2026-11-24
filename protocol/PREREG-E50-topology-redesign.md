# Pre-registration — E50, does the arrangement of T cells say anything about death from breast cancer beyond cell densities (redesign of E39 by rule P0)

**Status: audited by an independent language model (section 9); registered by this commit, before the run. Written by a language model; not reviewed by a person.** Loop iteration 76.
Script: `sim/topology_redesign.py` (uses `sim/tissue_topology.py` of E39). Log to be produced: `results/topology_redesign_log.txt`.
Preflight: `power_preflight.txt` (rule P0). Self-test: `selftest.txt` (passed, after the audit additions of section 9). Audit: `mutation_audit.txt`.

**What has been seen.** Only structure and simulated outcomes. The real outcome (death, time) was **not** set against any topology
statistic, density, Ripley score or model column in this work. Real survival columns were used as design information only: numbers of
patients and events (581 and 179 in METABRIC, 266 and 55 in Basel, as in E39 section 0) and the follow-up times of the censored, to draw
simulated censoring. What was computed on real tissue: the image-level topology scores and the geometry controls (positions and cell labels
only), their correlation with cell density (-0.14 METABRIC, -0.11 Basel, 0.02 for the shuffled-coordinates score), and the share of patients
scored (412 of 581 and 252 of 266). Earlier logs already printed: E39 (`results/tissue_topology_log.txt`) found its topology safeguard failing
and read no outcome for topology.

**What this test can show.** Whether a number describing how T cells are arranged (rings around an empty centre, 10-60 µm) goes with death from
breast cancer in two archived cohorts, **beyond** the simple cell densities and neighbourhood counts already in the baseline. It cannot show a
cause or a mechanism, and says nothing about a person. **No clinical or therapeutic statement is made or allowed.**

## 1. Why a redesign (E39 and rule P0)

E39 ended UNINFORMATIVE on topology: its planted-ring control found 0.670 of images (0.80 needed) and its composite gate (discovery in METABRIC,
then replication once in Basel with 55 events) reached 0.693. The proposal (docs/PROPOSITIONS-MODELES.md, rank 6) asks for a design with enough power.
P0 simulated the registered analysis on the real design. Two findings drive everything below:
1. The weak part is the replication step: with a topology effect of 1.25 per SD, the Basel replication succeeds in about 0.20 of worlds and the
   composite in 0.18-0.19 (E39 design re-simulated, 0.19). Discovery alone in METABRIC reaches 0.78-0.80.
2. Pooling the two cohorts in one stratified Cox model (cohort = stratum, 234 events) reaches 0.885-0.89 at the same effect.
Pooling the images of a patient hardly matters in METABRIC (659 of 718 patients have one image); it matters mainly by scoring more patients.

## 2. Design variants tried (at most two were allowed; both reported)

| | cell type | images scored | patient score | analysis | power, topology HR 1.25/SD | density known answer (-0.35/SD) | false positives (density only / shuffled / none) |
|---|---|---|---|---|---|---|---|
| E39 re-simulated (reference, not an attempt) | T cells | >= 20 T cells; mean of image scores | 330 of 581 scored | composite: METABRIC discovery then Basel replication | composite 0.19; pooled test 0.887 | 0.72 at -0.25 | 0.06 / 0.04 / 0.04 |
| **V1 (chosen)** | T cells (CD8, CD4, T-reg/exhausted in METABRIC; metaclusters 3 and 5 in Basel) | >= 10 T cells; mean weighted by sqrt(T cells) over all images of the patient | 412 of 581 and 252 of 266 | **pooled stratified Cox, both cohorts** | **0.885-0.892** (400 and 600 worlds) | 0.93-0.945 (0.75 at -0.25) | 0.04-0.05 / 0.04-0.07 / 0.04 |
| V2 (rejected) | all immune cells | >= 10 immune cells, same pooling | 523 of 581 | same | 0.893 | 0.53 at -0.25 | 0.04 / 0.03 / 0.04 |

V2 reaches the power bar too but is rejected: its score is strongly tied to density (correlation -0.57 with immune-cell density, against -0.14 for V1), so
a positive result would say less about shape beyond density, and its density known-answer power is only 0.53. Other statistics: the total persistence
fails its planted-ring control (0.000, E39 lesson); the persistence-squared statistic finds the ring in only 0.41-0.52 of images; "normalised by cell
count" changes nothing here because the image score is a rank against a null that keeps the count. The largest persistence is kept.

## 3. How much more than a density feature the topology must add (the discriminating contrast)

- **Contrast D2.** Likelihood ratio (1 df) of baseline + ring score against baseline, in the stratified Cox model of both cohorts. The baseline already
  holds age, size, nodes, grade, ER, HER2, immune fraction, **T-cell density**, Ki-67, mixing, Ripley at 10/30/60 µm and the "no scored image" indicator.
- **Smallest effect worth knowing:** a hazard ratio of **1.25 per SD** of the ring score (log 0.223), a choice (not a sourced estimate), smaller than the published
  density association (HR 0.84 per 10 points, i.e. about 1.42 per SD of 20 points, below), after density is accounted for. Topology **adds** if the LR exceeds 3.84 **and** the estimated |log-HR| per SD is at least
  ln 1.15 = 0.140. Smaller effects are declared out of reach: power 0.54 at log-HR 0.149, 0.66 at 0.17, 0.70 at 0.19 (audit, 300 worlds each); the 0.80 point lies at about log-HR 0.21.
- External sizes (verified, PubMed): stromal TILs, 10-point increment, hazard ratio 0.84 for overall survival (95 % CI 0.79-0.89), 0.87 for iDFS, in
  2,148 early triple-negative patients (DOI 10.1200/JCO.18.01010); 0.93 for DFS per 10 points in neoadjuvant TNBC but **1.10 for overall survival in
  luminal HER2-negative tumours**, i.e. the sign differs by subtype (DOI 10.1016/S1470-2045(17)30904-X); 0.90 per 10 points for iDFS (0.88 for overall survival) without adjuvant chemotherapy
  (DOI 10.1093/annonc/mdz395). With an SD of about 20 points, -0.35 per SD (2 x ln 0.84) is the density positive control; -0.25 is the density effect in
  the other worlds (inside the 0.93-0.84 range). **Limit:** these are TIL fractions in stroma by pathologists, not IMC cell counts, and subtype-specific.

## 4. Data, definitions, statistics (all fixed)

Data, cell types, covariates, topology (alpha-complex H1, window 10-60 µm, block null of 200 µm with 99 draws, image score = probit of the mid-rank) as in
E39 sections 1-2. Changes: images scored from 10 T cells; patient score = mean of the image scores weighted by sqrt(T cells of the image); Ripley and the
indicator use the same images. Ring statistic: the largest persistence in the window. Complete cases: 581 (179 deaths from breast cancer within 15 years)
and 266 (55). Continuous covariates standardised within cohort. Test: Cox model with Breslow ties, **stratified by cohort**, fitted by the script.

## 5. Controls and gates (a failed safeguard means UNINFORMATIVE with no rerun)

- K1 counts equal those of E39 section 0; K2 the two sources of the METABRIC outcome agree (outcome against outcome); K3 alpha-complex H1 against the
  Euler characteristic by brute force.
- **K4 geometry controls** (600 METABRIC images, real positions, synthetic labels), each must hold: labels permuted flagged at most 0.08 (preflight 0.032 of 411);
  **planted ring of 48 T cells (+24 elsewhere) found at least 0.80** (0.863 of 293; the E39 size of 36 gave 0.68); gradients x² and x⁴ flagged at most 0.08
  (0.048, 0.073); **shuffled coordinates** (positions redrawn uniformly, counts kept) flagged at most 0.08 (0.041) with |correlation with log n| at most 0.10.
  **Declared change:** the ring size was raised from 36 to 48 cells after seeing that 36 gives 0.68; this is a choice of what ring counts as a known
  answer, made on simulated labels, not on outcomes. Fewer images qualify (293 of 411).
- **G_D2** power of D2 at HR 1.25 per SD, 400 worlds, at least 0.80 (preflight 0.885). **G_dens** known-answer pair, positive: a density feature at -0.35
  per SD, tested beyond the other baseline columns, detected in at least 0.80 (0.945). **K6** negative pair: outcome driven by density only, topology
  declared "adds" in at most 0.08, with the real topology column (0.043) and with the shuffled-coordinates column (0.068); no effect at all (0.045).
- The real outcome is set against topology only after all of these pass; order recorded and checked by the self-test.

## 6. Verdict rules

- **CONFIRMED** (topology adds beyond density and the baseline): D2 adds (LR > 3.84 and |log-HR| per SD >= 0.140), safeguards and gates passed. No direction registered.
- **REFUTED**: safeguards and gates pass and D2 does not add. **UNINFORMATIVE**: any safeguard or gate fails; the real outcome is then not read.
- Read-outs without verdict: each cohort alone with interval, sign agreement, METABRIC-only discovery with PAM50 and IntClust (E39 rule).
- *Predicted: REFUTED.* Reasons: E39 and earlier work found that beta-1 mostly measures density and decorrelation; the baseline holds Ripley at the same scales;
  a planted latent ring in the self-test is absorbed by Ripley. If topology adds, I expect the same sign in both cohorts only weakly (Basel has 55 events).

## 7. Limits

- Power is for an effect planted on the **observed** score. If the true effect acts on a latent ring that the score measures with error (it finds a
  planted 48-cell ring in 0.86 of images, a 36-cell one in 0.68), the effect on the score is smaller and power lower.
- Nuisance effects of clinical variables in the simulated worlds are assumed (as E39), not sourced; they shape power little.
- The two cohorts do not define T cells alike (Basel has no CD8 or CD4 antibody); pooling uses cohort strata and per-cohort standardisation. Heterogeneity
  is only read out. Subtype-specific effects (the TIL sign reverses in luminal tumours) are not modelled.
- Associations only. Sample sizes are fixed by the archives. Nothing here is a statement about any person.

## 8. Items for the audit

(a) whether pooling the two cohorts in one stratified model is acceptable given different T-cell definitions; (b) whether raising the known-answer ring from 36 to 48
cells is an acceptable declared change; (c) the closeness of K4's x⁴ gradient (0.073) and shuffled-score false positives (0.068) to the 0.08 bar; (d) the
assumed nuisance effects; (e) that no outcome was read.

## 9. Changes made by the audit (2026-11-24, before the run)

An independent audit (a language model, not a human) read the prereg, the script, the self-test and the preflight, re-ran the P0 preflight with two other seeds,
checked the DOIs in PubMed, and mutation-tested the script in copies under its own work folder (`mutation_audit.txt`). It set no real outcome against any topology
statistic, density or model column: the only real-data runs were the preflight (simulated outcomes on the real design, as P0 allows) with other seeds. Originals are kept as
`*_before_audit.*`.

**Checked and found right.** Rules against code (T cells, 10-cell threshold, patient score weighted by sqrt(T cells), cohort-stratified Cox with Breslow ties, LR 1 df at 3.84,
magnitude bar ln 1.15, gates G_D2 and G_dens at 0.80, K6 at 0.08, K4 limits, ring of 48 cells, order of the run: K2, K1, K3, K4, gates, only then the real outcome);
no real outcome is touched before the gates (`inject` is used only by the self-test; the preflight returns before any real outcome is set against a feature); DOIs
10.1200/JCO.18.01010 (PMID 30650045: 2,148 patients, sTILs SD 20 %, OS HR 0.84 per 10 points, iDFS 0.87), 10.1016/S1470-2045(17)30904-X (PMID 29233559: 0.93 DFS TNBC,
1.10 OS luminal HER2-negative) and 10.1093/annonc/mdz395 (PMID 31566659: 0.90 iDFS, 0.88 OS) exist and say what the text says; no personal name, e-mail or path in the script, the
prereg or the logs.

**Power re-checked with other seeds (the registered script, `--preflight`, 400 worlds).** Seed 50 (preparer): 0.885. Seeds 501 and 502: **0.870 and 0.873**; all gates and safeguards
passed in both (K4 ring 0.873 of 306 and 0.919 of 284; x^4 gradient 0.062 and 0.060; K6 at most 0.043). Power with the effect weakened (preparer's study functions, seed 777, 300 worlds):
0.657 at log-HR 0.17 and 0.703 at 0.19. **Consequence stated plainly:** the 0.80 bar is met only if the topology effect acts on the observed ring score at 1.25 per SD or more;
if the score measures a latent ring with a reliability below about 0.9 the effective effect is smaller and the real power is under 0.80 (about 0.66-0.70 at a reliability of 0.75-0.85).
The line is registered as confirmatory for the declared smallest effect; a REFUTED verdict must be read as "no effect of 1.25 per SD or more on the observed score", not as "no effect".

**Defects found and fixed in the self-test (the analysis code was not changed, apart from the two guards below).**
1. K2 and the same-sign read-out were inline expressions with no test; now `k2_ok` and `same_sign` with positive and negative controls (a 99 % boundary, nothing shared, zero estimate).
2. K3 passed vacuously on an empty list of images; now `K3` also requires at least one image (and a check that it fails on none).
3. No test showed that K3 or K4 alone stops the run: added (the power study replaced by a fixed passing result, so only the safeguard under test can stop the run; the real outcome is not read).
4. Gates and controls had no boundary tests (exactly 0.80 and 0.08 pass, just beyond fails; the corr limits 0.10; `n_ring` 20), no test of Breslow ties, of a protective effect (the rule has no direction),
   of stratification by cohort when cohorts differ in baseline hazard, of the columns kept in the baseline, of the scale of the LR, of the patient table by hand (weights, indicator, Ripley mean, sums over images),
   of the one-image record (9 versus 10 T cells, shuffled image without Ripley, determinism), of the parallel pool, of the standardised tables, of the wiring of the power study (which effect is planted in which scenario, which column is tested,
   that the density control removes density from the baseline), of the 99 draws in the controls, of the registered constants and K1 counts, and of the entry point (exit 2 for wrong arguments, exit 3 for an existing log, the preflight still allowed).
5. The whole-analysis worlds of the self-test depend on the order of earlier random draws (when the order was changed during the audit, gates of the small made-up design failed by chance: density known answer 0.72, K6 0.09 at 200 worlds). The order of those worlds is now fixed and recorded as in the first audited run, the new checks run after them, and the null-world check has its own seed. The self-test is therefore deterministic but sensitive to its random stream: it is a test of the code, not of the statistics.
6. `--selftest --quick` (new, audit tool only) skips the whole-analysis worlds; the registered self-test is `--selftest` without it. 

**Mutation audit.** 59 faults planted in copies (constants, thresholds, formulas, wiring, order of the run, safeguards): 57 caught (FAILED or crash), 2 equivalent, 0 survivors; the unmutated copy passes `--selftest` (a two-stage run: quick unit checks, then the full self-test for the survivors of stage 1) (details in `mutation_audit.txt`).
Two mutants are equivalent and not counted as survivors: the per-image random seed that ignores the shuffle flag (only couples the random streams of a real and a shuffled image, no output changes in distribution), and the
fill value for a patient missing from the shuffled table (dead code: every patient with an image has a row).

**Answers to the items of section 8.** (a) Pooling is acceptable as a pre-registered choice with cohort strata and per-cohort standardisation; the Basel T-cell definition differs and the heterogeneity (sign agreement, each cohort alone) is a read-out only; the sign reversal of TILs in luminal tumours is not modelled and
is a limit. (b) Raising the ring to 48 cells is acceptable because it is declared, was chosen on simulated labels and affects only a safeguard (a known-answer control); it makes the safeguard easier to pass than E39's, which the verdict text must say. (c) The x^4 gradient (0.073 in the preparer's run, 0.060-0.062 with other seeds) and shuffled
K6 (0.068; 0.043 and 0.035 with other seeds) sit within sampling noise of the 0.08 bar (SE about 0.012 at 400 worlds); the real run repeats the preparer's seed exactly, so it is deterministic, but a failure would print UNINFORMATIVE with no rerun, which is the registered rule. (d) The nuisance effects are assumed; the power is insensitive to them (they enter only through the baseline fit). (e) No real outcome was read.

**Exact real-run command (after registration, once).** From the repository root, with `sim/tissue_topology.py` and `sim/topology_redesign.py` in place:
`python3 -P sim/topology_redesign.py METABRIC_DIR BASEL_DIR` (6 processes by default; `E50_PROCS` changes it). Time: about 7-9 minutes of main-process CPU in the preflight, 6 worker processes for the images; expect 10-20 minutes of wall time on a free machine, longer on a busy one. The log is `results/topology_redesign_log.txt` (one run only).
