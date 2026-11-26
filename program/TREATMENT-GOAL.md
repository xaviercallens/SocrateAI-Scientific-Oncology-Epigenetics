# Goal: treatment questions put to the models (G-T track)

**Drafted 2026-11-26 by a language model, not reviewed by a human, hypothesis generation only.**
No clinical claim. No treatment recommendation to any person, in this file or in any file that follows from it.
Tiers as in `MANIFESTO.md`: [A] kernel-checked, [C] computed and audited, [L] cited, [X] unverified. Every number
below has a source in the table of section 8, or is labelled as read from this repository, or is marked "not found".

This file extends `program/GOAL.md` (G4.3: any model-derived prediction about patient data is written down before the
data are opened, with a refuting row). It does not replace it. Procedure: `program/LOOP-TREATMENT.md`.

## 1. What this track is, and is not

The question that started this track was whether the models can be used to predict, improve and understand
treatments. The honest answer, built from the critics' reports, is narrower:

> The models can test whether **one mechanistic reading** of a published effect (a lever on clonal growth g, a lever
> on initiation r, a carry-over after stopping) is compatible with the **published time pattern** of that effect,
> and report where it fails. A failure names a missing term. That is the deliverable: a map of what the models
> reproduce, what they do not, and what they would need.

It is not a ranking of drugs, not a dose, not a use statement, and not a statement about any person or group of
patients. Every test in this track is a **model-structure test against a published trial**. The words "best
treatment" do not appear in any pre-registration or ledger row written under this track.

## 2. What the models cannot do

Kept in the spirit of the synthesis, in plain words. These limits stand until a ledger row removes one.

1. The models cannot say which treatment is best for any person, or for any group of patients. C2, the dual model
   and model R are fitted to NHANES death follow-up. It holds a cause-of-death group and an age at death. It holds
   no tumour type, stage, receptor or mutation status, drug, dose or treatment line. NHANES has **no treatment
   variable**, so no treatment effect is estimated from our data.
2. g in C2 is a **pre-diagnosis** clonal growth rate (about 0.09 per year, free pooled fit 0.0906, values not
   rejected 0.081 to 0.102, ledger C-068), inferred indirectly from the age pattern of deaths. Treatment papers report
   **on-treatment** tumour dynamics. These are different quantities: a drug effect on g is an assumption of mapping,
   not a measurement. E47 already refuted that the measured blood-clone growth (0.069 per year) can replace the
   fitted g (likelihood ratio 18.64 against a bar of 3.84).
3. The models have no post-diagnosis stage, no resistance clone, no competition between sensitive and resistant
   cells, no pharmacokinetics, no toxicity, and no competing risk from treatment harm. They cannot compare two
   drugs and cannot weigh benefit against harm (for example the excess seen in people aged 70 and over in ASPREE,
   or the transient excess in sick quitters).
4. Population-level hazards are not individual probabilities. A hazard ratio of 0.6 in a trial says nothing about
   the response of one tumour.
5. The immune readings (E42 lymphopenia tail, factor 1.59 on cancer death; E46, genetically higher lymphocytes: no
   protection) are prognostic. They cannot be turned into a statement about who benefits from checkpoint blockade,
   because no control arm is available (E42 P3: lymphopenia goes as much with other deaths). In E40 the order of
   the immune phenotype ladder held and the registered size was not reached.
6. All treatment effect sizes cited in this file were read from **abstracts**, not full texts, by a literature
   agent; only the two cessation papers (PMID 32603182, 23764305) and PMID 19066370 were re-read through PubMed at
   abstract level while drafting this file. Many effects are non-randomised or surrogate (PSA, pCR, PFS).
7. A prediction counts only after a known-answer test against a published trial. **None of the tests in this track
   has been run.** Until then, nothing here is a prediction.

What the models can do is narrower, and is the content of the goals below.

## 3. Candidates considered and the decision on each

Two independent critics reviewed the six candidates. A candidate with `keep=false` from either critic is dropped
unless the critic's fix is already resolved.

| Candidate | Critic 1 | Critic 2 | Decision |
|---|---|---|---|
| T1 cessation decay | keep (with fixes) | keep (with fixes) | **Kept**: G-T2, fixes applied |
| T2 aspirin lag | keep (with fixes) | keep (with fixes) | **Kept**: G-T3, fixes applied |
| T3 endocrine time pattern | drop | drop | **Dropped**: cannot fail as designed (free post-diagnosis module); recorded as not registrable. Fix (software first, parameters frozen from E22/E47, show distinguishability) is not done |
| T4 finasteride dissociation | keep if retrieval done | drop | **Dropped**: the fix is retrieval of prostate-specific death in PCPT. Searched on 2026-11-26 in PubMed (query on finasteride, prostate cancer mortality, long-term): **not found**. Only all-cause survival is known, which is not the target quantity. May re-enter through G-T6 if found |
| T5 I-SPY2 pembrolizumab ordering | drop | drop | **Dropped**: fails rule P0 on power by its own account (69 treated, E32 lines had power 0.19 and 0.30); outside effect size is another disease and setting; subtype order follows from the baseline under almost any monotone model; arm presence in GSE194040 not verified |
| T6 alcohol r versus g | drop | drop | **Dropped**: no usable time since stopping in NHANES, sick-quitter contamination, E20 alcohol line below its bar (3.76 against 3.84), not a treatment |

A dropped candidate is not forgotten. Its decision is to be written in `docs/PROPOSITIONS-MODELES.md` and its script,
if any, kept (LL-1). This file does not edit that document; the first iteration under G-T6 does.

Two items the critics found missing are added as goals: a mapping-validity gate (G-T4) and a negative-control
treatment test (G-T5), plus a site-mix conversion (inside G-T1).

## 4. Goals (milestones)

Order is binding. A goal opens only when the previous gate is recorded in the ledger (`program/CLAIMS.psv`). Each
registered test is carried by the `registered-test` skill, with the `p0-preflight` skill first.

### G-T1. Evidence closed before any registration (days)

The registering session may not use a number it has not retrieved.

- G-T1.1 Re-fetch, with PMID and DOI, every source of G-T2 and G-T3 and quote only what was seen.
  Done at abstract level on 2026-11-26 for PMID 32603182 and 23764305 (figures in section 8). Still to do:
  22440946, 22440947, 32778876. Anything that cannot be fetched is written "not found" and blocks its item.
- G-T1.2 Site-mix conversion. The published cessation curve is lung-cancer specific; NHANES public-use linked
  mortality is believed to give only a leading-cause group "malignant neoplasms" (not verified). Check the cause
  variables actually held, and find a published share of lung cancer among cancer deaths in smokers and former
  smokers. If neither exists, write "not found"; the target for G-T2 is then the pooled bins on all-cancer death
  with the dilution declared.
- G-T1.3 Independence table. For each test, list the numbers fitted in this repository (g 0.088 to 0.091, M 5.23,
  s 2.3 years, latency 5 years) and the published values that share a population or trials with them. NHANES US
  adults and trial populations differ in age, sex and site mix.
- G-T1.4 Check the repository prior. `docs/TRAITEMENTS-ALTERNATIFS.md` lines 30 and 91 give "x2.05" (at age 60, from
  x1.25 on g, a model output) and "x1.84 ten years after stopping". Whether 1.84 is a model output or the E17 S7
  observation is to be read from the E17 log, not from the docs line. Record which.
- **Done when:** a table of retrieved sources with "not found" where it failed, and the independence table, are
  committed. **Kill:** none; this is the price of entry.

### G-T2. Known-answer step 1: decay of the excess after smoking stops (candidate T1)

Question: when only the growth multiplier (x1.25 while smoking) returns to 1 at the stop date, does C2 give a
decay of the excess cancer-death hazard compatible with the published decay (half-life about 10 years)?
This is the calibration step for every later g-lever reading. It tests model structure; it says nothing about
whether any person should stop smoking.

- Prediction, computed from the fitted parameters only by simulation, **before any outcome by years-since-quitting
  (YSQ) is read**: share of the excess remaining at 1, 5, 10 and 15 YSQ.
- Published target (PMID 32603182, lung cancer): 81.4 %, 57.2 %, 36.9 %, 26.7 % remaining at 1, 5, 10, 15 YSQ, with
  intervals 64.1-98.2, 45.7-67.3, 28.3-47.9, 20.2-34.3. Half-life 9.93 y (9.31-10.60), 6.98 under age 50, 12.99 at 70
  and over (PMID 23764305).
- Refuting row (fixed from the published intervals before any outcome read, not from the loose 25 to 50 % band of the
  proposal): the promotion-only reading is refuted if the predicted share at 10 YSQ, with its simulated interval,
  lies outside the published interval 28.3-47.9 % after the site-mix conversion of G-T1.2, **or** if a model with
  one free relaxation time and a permanent initiation share, with the **same number of free parameters** as the
  g-only alternative, fits NHANES better than the g-only model by more than the simulated null threshold (LL-3).
- Contamination, declared: E17 S7 already read former smokers by YSQ (observed over expected 0.91, 0.93, 1.04; ledger
  C-037), and the repository's own reading is that about 80 % of the excess remains at 10 YSQ. The outcome is not
  virgin. Register with a locked wave split (fit 1999-2004, predict later waves) and disclose S7 and the 80 % as seen.
  The 80 % already points toward refutation; the pre-registration says so.
- Confounders to model or declare: sick quitters and quitting at diagnosis (reverse causation, which PMID 23764305
  handles with its S1 and S2 analyses), misclassification of smoking status, lung-specific curve against all-cancer
  deaths.
- P0 preflight (skill `p0-preflight`): real YSQ counts and follow-up, **model-simulated** events only, an effect taken
  from PMID 32603182 and 23764305, a null world, and a world where the true curve is the permanent-excess one, to
  show that the test can fail. Power for the 10 YSQ contrast is expected below 0.80 on all-cancer deaths; pool bins
  (under 10 and 10 or more YSQ) before registration, or register as UNINFORMATIVE by design and say so.
- A result is worded "compatible or not with a g-only reading". It is not worded as advice on quitting.
- **Reading of outcomes.** Refuted: a permanent r component or outcome-mix dilution is then the mechanism result.
  Not refuted: the g lever is allowed as a calibrated yardstick for G-T3 and G-T4.
- **Kill:** two failed controls on this item, or P0 power under 0.80 after pooling with no other design: record
  "not registrable", keep the script, move to G-T3.

### G-T3. Known-answer step 2: aspirin, one multiplier on g (candidate T2)

Question: a single multiplier on g, set from one published number, does it predict the lag, the size on cancer
death and the metastasis contrast of daily aspirin, and does it fail on the opposite sign after age 70?

- Calibrate on the incidence OR 0.76 (from year 3, six primary-prevention trials, PMID 22440946). Predict without
  refitting.
- **Predicted quantities are listed before the run, split into "free" and "risky".**
  - Free (built in, not counted as risky): the onset lag, because C2 defines death at a fixed latency after the first
    malignant cell (latency 5 years, s 2.3 years); a larger absolute benefit in smokers, because the base hazard is
    higher (g x1.25).
  - Risky (counted): the ratio of the cancer-death effect to the incidence effect (published cancer-death OR 0.85
    overall and 0.63 from year 5, PMID 22440946); the metastasis contrast (distant metastasis HR 0.64, 0.48-0.84,
    PMID 22440947).
- Shared-trials caveat, declared: the incidence OR and the cancer-death OR come from the same trials, so only the
  lag and the ratio between the numbers are independent. The year-5 OR 0.63 is a post-hoc, individual-patient
  analysis of trials of mixed aspirin doses designed for vascular outcomes; critics list documented objections.
- Latency sweep: rerun with the latency varied to show whether the lag follows the latency parameter. If it does,
  the lag is a construction of the model and is reported as such.
- Refuting row: the onset of the death effect predicted under 2 or over 8 years, or the predicted year-5-and-later
  OR outside 0.49-0.82 (published interval, PMID 22440946).
- P0 precision check: the model's prediction band must be narrower than the published confidence interval;
  otherwise the test is uninformative whatever the model gives, and is registered as such or not registered.
- ASPREE (PMID 32778876: stage 4 HR 1.22, 1.02-1.45; death from stage 3 cancer HR 2.11, 1.03-4.33): reported in the
  same table as the benefit lines, as **"model cannot reproduce"** (a g-only model cannot give HR above 1). This is a
  stated limit of the model, not a refutation, and is not hidden.
- Wording: "model structure test; no dose, no use, no statement for any person".
- **Kill:** prediction band wider than the published CI after the preflight: record "not registrable".

### G-T4. Mapping-validity gate (opens only after G-T2 and G-T3 are in the ledger)

Question: does a g multiplier fitted from one exposure (smoking, x1.25) transfer to a different agent in the same
population with a known answer? Without this, every "g lever" reading is an assumption.

- Choose one agent with a published randomised answer for which an in-repository exposure variable exists. The
  repository's own list (`docs/TRAITEMENTS-ALTERNATIFS.md`, test 2: antioxidant supplements by cotinine; known answer
  ATBC and CARET, harm in smokers) is the first option; its trial sources are **not retrieved** (a PubMed search by
  group name returned nothing on 2026-11-26), so retrieving them is the first step. The same table lists statins and
  HRT as possible alternatives; none has a retrieved source here.
- Only if the transfer is shown does any later "g lever" reading of a drug count as more than an assumption. If it
  fails, the failure is the result: the g multiplier is smoking-specific.
- **Kill:** no known-answer agent with retrievable sources and an exposure variable that passes P0: record "not
  registrable" and state that all drug readings stay assumptions.

### G-T5. Negative control: can the framework say "no effect"? (after G-T4)

Question: for an agent with a randomised null cancer effect, does the g-lever model predict null?

- Candidate known null: vitamin E and selenium in SELECT (PMID 19066370, abstract re-read 2026-11-26): prostate
  cancer HR 1.13 (99% CI 0.95-1.35) for vitamin E, 1.04 (0.87-1.24) for selenium, 1.05 (0.88-1.25) combined, and no
  significant difference in any other prespecified cancer end point. Caveats: the trial is of men only and the
  later follow-up is reported differently (repository docs quote prostate HR 1.17; **not retrieved**).
- Purpose: show that the machinery is able to return a null, not only to reproduce positive effects. Without it, a
  run of reproduced positives proves little.
- Possible mapping: the g multiplier set to 1 by assumption is a trivial prediction. The preflight must therefore
  show what a non-trivial null prediction would be (for example a predicted effect inside a band that excludes
  the observed null), or the item is not registrable.
- **Kill:** no non-trivial null prediction can be written: record "not registrable".

### G-T6. Evidence-gap map and registrability log (continuous)

- Keep a table of what blocks testing: prostate-specific death in PCPT (not found), CTT statin cancer rate ratios
  (not retrieved), ctDNA resistance dynamics (zero hits in the literature pass), a randomised adaptive-therapy
  trial (not found), time-since-stopping curves for alcohol (zero hits), PFS-to-OS pairs for CDK4/6 (OS source not
  retrieved), dose-dense chemotherapy effect sizes (not found).
- Record the decision and keep the script for each dropped candidate (section 3), in `docs/PROPOSITIONS-MODELES.md`.
- Revisit a dropped candidate only if its blocking source is found **and** a P0 preflight reaches power 0.80.
  Re-entry conditions: T4 needs the prostate-specific death result from PCPT (or its long-term follow-up) with
  PMID and DOI actually fetched, a biopsy-detected incidence target, and a two-class alternative with equal free
  parameters; T3 needs the post-diagnosis residual-clone module built as software with parameters frozen from
  E22/E47, and a simulation that reversible slowdown and clone elimination give distinguishable carry-over at the
  published standard error; T5 needs a larger same-setting arm and an effect size from a prior trial of that setting;
  T6 needs a source with time since cessation and alcohol-related cancer death.
- Levers listed in section 8 (adaptive therapy, tumour-growth-rate kinetics, EGFR and PARP inhibitors, CDK4/6,
  checkpoint blockade, statins, vitamin D, weight-loss agents, screening, epigenetic drugs) are **inputs to this map**.
  None is testable on NHANES. Several need a model extension (resistance clone, competition term, post-treatment
  residual clone) that does not exist; the extension would be a new model, and its prediction would count only
  after its own known-answer test.

## 5. Mechanism-understanding goals

These are the reason to run the tests; each test has an outcome that teaches something even when refuted.

- **M-U1, promotion against initiation by time course.** After an exposure or a drug stops, a smoothly relaxing
  excess points to g, a permanent excess points to r. Smoking cessation (G-T2) is the calibration; aspirin (G-T3)
  gives the lag contrast; alcohol stays a recorded, unregistered contrast.
- **M-U2, which term the model lacks.** Each failure should name the missing term: a post-diagnosis residual clone,
  persistent clone elimination, a resistant population, or two classes of clones, indolent and lethal. Drug
  readings that need such a term are logged in G-T6, not tested.
- **M-U3, is g the right parameter under treatment.** Whether one g lever reproduces lag, size and ordering across
  agents (G-T3, G-T4), linking the smoking multiplier x1.25 (E17, E21) to treatment. The tumour-growth-rate kinetics
  papers (PMID 18838440, 21106727) report survival correlated with log g (r -0.72) in prostate cancer, which
  supports g as an outcome-relevant quantity under therapy, but they are the same group's own analyses and no
  independent replication was found; that is a prior, not a test.
- **M-U4, immune lane.** Say which part of the immune-control reading is a mechanism and which part a prognostic
  marker, using E40 (order held, size not), E42 and E46. No new immune test is registered in this track: the
  candidate (T5) was dropped. Public data would need a control arm with blood counts, not found.
- **M-U5, honest map of evidence gaps.** G-T6. So that no registration slot is spent on a test rule P0 would fail.

## 6. Stop conditions

Stop and hand to the owner when any holds.

1. Two consecutive tests print UNINFORMATIVE by power or by a failed control. No third slot is opened until the owner
   decides (addition from the critics; also to be mirrored in `program/LOOP.md` terms by the owner).
2. P0 power under 0.80 for the primary line and no design change that raises it: not registered, decision logged.
3. A needed number cannot be retrieved: the item is BLOCKED with "not found". It is never filled from memory.
4. A kill criterion of section 4 fires, or the same item fails its controls twice.
5. An outcome was read before the pre-registration commit: the item is void for confirmatory use and is declared
   exploratory.
6. A result or a draft text reads as advice to a person, or the pitch "best treatment" enters a pre-registration or
   ledger row: stop and rewrite.
7. A human gate: any outward-facing statement, publication, medical review, or anything that touches a person.
8. G-T4 fails: no drug reading counts beyond an assumption, and the track ends with that statement.

## 7. Out of scope

- Treatment recommendations to any person or group; doses, schedules, indications, ranking or comparison of drugs.
- Any clinical claim, including "stop smoking" or "take aspirin" read from a model output.
- Patient-level data without governance; any claim of human review that has not happened.
- Any prediction from the models without its known-answer test beside it.
- Pre-diagnosis g used as if it were an on-treatment tumour growth rate without a stated mapping.
- Tests that would breach rule P0 (outcome counts by group before registration).

## 8. Sources cited

Status column: **re-read** means retrieved through PubMed (title, abstract, DOI) in the drafting session on
2026-11-26; **abstract (literature agent)** means taken from a literature agent's abstract read, not re-fetched and
not read in full text; the registering session must re-fetch each before use (G-T1.1). Nothing was read in full
text. PMID and DOI exactly as retrieved.

### 8.1 Sources used by the goals

| Use | Source | PMID | DOI | Status |
|---|---|---|---|---|
| G-T2 | Reitsma et al., Ann Am Thorac Soc 2020;17(9):1126-1132, lung-cancer percentage of reducible risk remaining by YSQ (81.4, 57.2, 36.9, 26.7, 19.7 % at 1, 5, 10, 15, 20 YSQ) | 32603182 | 10.1513/AnnalsATS.201909-659OC | re-read |
| G-T2 | Fry, Lee, Forey, Coombs, Regul Toxicol Pharmacol 2013;67(1):13-26, half-life of the excess lung-cancer risk 9.93 y (9.31-10.60) | 23764305 | 10.1016/j.yrtph.2013.06.001 | re-read |
| G-T3 | Rothwell et al., Lancet 2012, cancer death OR 0.85 (0.76-0.96); OR 0.63 (0.49-0.82) from 5 y; incidence OR 0.76 (0.66-0.88) from 3 y | 22440946 | 10.1016/S0140-6736(11)61720-0 | abstract (literature agent) |
| G-T3 | Rothwell et al., Lancet 2012, distant metastasis HR 0.64 (0.48-0.84); benefit greatest in smokers | 22440947 | 10.1016/S0140-6736(12)60209-8 | abstract (literature agent) |
| G-T3 | ASPREE, JNCI 2020, stage 4 HR 1.22 (1.02-1.45); death from stage 3 cancer HR 2.11 (1.03-4.33), age 70 and over | 32778876 | 10.1093/jnci/djaa114 | abstract (literature agent) |
| G-T5 | Lippman et al., JAMA 2009;301(1):39-51, SELECT: selenium and vitamin E, prostate cancer HR 1.13, 1.04, 1.05, no other cancer end point different | 19066370 | 10.1001/jama.2008.864 | re-read |
| M-U3 | Stein et al., Oncologist 2008, survival against log g r -0.72, 112 prostate cancer patients | 18838440 | 10.1634/theoncologist.2008-0075 | abstract (literature agent) |
| M-U3 | Stein et al., Clin Cancer Res 2011, log g about 10-fold lower across five NCI phase II trials; vaccine arm the exception | 21106727 | 10.1158/1078-0432.CCR-10-1762 | abstract (literature agent) |

### 8.2 Sources behind dropped candidates (kept for the registrability log)

| Candidate | Source | PMID | DOI | Status |
|---|---|---|---|---|
| T3 | EBCTCG, Lancet 2011, tamoxifen recurrence RR 0.53, 0.68, 0.97 by period | 21802721 | 10.1016/S0140-6736(11)60993-8 | abstract (literature agent) |
| T3 | EBCTCG, Lancet 2015, aromatase inhibitor against tamoxifen, RR 0.64 years 0-1, 0.80 years 2-4 | 26211827 | 10.1016/S0140-6736(15)61074-1 | abstract (literature agent) |
| T3 | IBIS-I, JNCI 2007, ER-positive RR 0.66, ER-negative RR 1.00 | 17312304 | 10.1093/jnci/djk049 | abstract (literature agent) |
| T4 | PCPT, NEJM 2013, incidence RR 0.70 (0.65-0.76), high grade RR 1.17 (1.00-1.37), death HR 1.02 (all-cause). Prostate-specific death: **not found** | 23944298 | 10.1056/NEJMoa1215932 | abstract (literature agent) |
| T5 | Nanda et al., JAMA Oncol 2020, I-SPY2 pembrolizumab, estimated pCR (69 pembrolizumab, 181 control) | 32053137 | 10.1001/jamaoncol.2019.6650 | abstract (literature agent) |
| T5 | Marabelle et al., Lancet Oncol 2020, KEYNOTE-158, response 29 % in TMB-high against 6 % | 32919526 | 10.1016/S1470-2045(20)30445-9 | abstract (literature agent) |
| T6 | Korean cohort, JAMA Netw Open 2022, alcohol reduction and cancer, aHR 0.91 (0.86-0.97), transient excess 1.07 | 36001313 | 10.1001/jamanetworkopen.2022.28544 | abstract (literature agent) |
| T6 | Garaycoechea 2018, alcohol and aldehyde DNA damage (read from repository docs, not re-retrieved) | 29323295 | not retrieved | not re-retrieved |
| T6 | Yokoyama 2019 (read from repository docs, not re-retrieved) | 30602793 | not retrieved | not re-retrieved |

### 8.3 Inputs to the evidence-gap map (G-T6), none adopted as a test

| Lever | Source | PMID | DOI | Status |
|---|---|---|---|---|
| Adaptive abiraterone, pilot | Zhang et al., Nat Commun 2017 | 29180633 | 10.1038/s41467-017-01968-5 | abstract (literature agent) |
| Adaptive abiraterone, update, non-randomised | Zhang et al., eLife 2022 | 35762577 | 10.7554/eLife.76284 | abstract (literature agent) |
| Adaptive therapy model validation | Brady-Nicholls et al., Neoplasia 2021 | 34298234 | 10.1016/j.neo.2021.06.013 | abstract (literature agent) |
| Osimertinib, PFS | Soria et al., NEJM 2018 | 29151359 | 10.1056/NEJMoa1713137 | abstract (literature agent) |
| Osimertinib, OS | Ramalingam et al., NEJM 2020 | 31751012 | 10.1056/NEJMoa1913662 | abstract (literature agent) |
| Olaparib maintenance, 7-year | DiSilvestro et al., J Clin Oncol 2023 | 36082969 | 10.1200/JCO.22.01549 | abstract (literature agent) |
| Olaparib maintenance, 5-year (abstract truncated in the read) | Banerjee et al., Lancet Oncol 2021 | 34715071 | 10.1016/S1470-2045(21)00531-3 | abstract (literature agent) |
| CDK4/6 plus endocrine therapy, meta-analysis | Messina et al., Breast Cancer Res Treat 2018 | 30054831 | 10.1007/s10549-018-4901-0 | abstract (literature agent) |
| CDK4/6 against PI3K/AKT/mTOR, network meta-analysis | Xu et al., Front Oncol 2022 | 36091147 | 10.3389/fonc.2022.956464 | abstract (literature agent) |
| TMB and ICI survival, MSK-IMPACT | Samstein et al., Nat Genet | 30643254 | 10.1038/s41588-018-0312-8 | abstract (literature agent) |
| Clonal TMB and checkpoint response | Litchfield et al., Cell 2021 | 33508232 | 10.1016/j.cell.2021.01.002 | abstract (literature agent) |
| NLR and ICI, meta-analysis | Meta-analysis of 7 studies, Onco Targets Ther 2018 | 29503570 | 10.2147/OTT.S153290 | abstract (literature agent) |
| Lymphopenia and first-line IO in mRCC | IMDC cohort, ESMO Open 2024 | 38901174 | 10.1016/j.esmoop.2024.103606 | abstract (literature agent) |
| NLR in mRCC on ICI, meta-analysis | Front Oncol 2021 | 34900692 | 10.3389/fonc.2021.746976 | abstract (literature agent) |
| Immune phenotype and TGF-beta, IMvigor210 | Mariathasan et al., Nature | 29443960 | 10.1038/nature25501 | abstract (literature agent) |
| IMvigor210 cohort 1 (not the cohort used in E40) | Balar et al., Lancet | 27939400 | 10.1016/S0140-6736(16)32455-2 | abstract (literature agent) |
| ICI and smoking, meta-analysis (conflicts with the next two) | J Thorac Dis 2021 | 33569202 | 10.21037/jtd-20-1953 | abstract (literature agent) |
| ICI and smoking, meta-analysis | J Cancer 2022 | 35069886 | 10.7150/jca.65374 | abstract (literature agent) |
| ICI and smoking, 17 phase 3 trials, no significant interaction | Front Oncol 2024 | 39439965 | 10.3389/fonc.2024.1422160 | abstract (literature agent) |
| Vitamin D, VITAL | VITAL primary report, NEJM | 30415629 | 10.1056/NEJMoa1809944 | abstract (literature agent) |
| Vitamin D, VITAL cancer analysis | J Steroid Biochem Mol Biol 2019 | 31733345 | 10.1016/j.jsbmb.2019.105522 | abstract (literature agent) |
| Vitamin D, Mendelian randomisation | Nutrients 2023 | 36678292 | 10.3390/nu15020422 | abstract (literature agent) |
| Statins, genetic proxies for HMGCR | eLife 2020 | 33046214 | 10.7554/eLife.57191 | abstract (literature agent) |
| Statins, CTT 2012 (cancer figure not retrieved) | CTT collaboration, Lancet 2012 | 22607822 | 10.1016/S0140-6736(12)60367-5 | abstract (literature agent) |
| Statins, CTT 2019 (cancer figure not retrieved) | CTT collaboration, Lancet 2019 | 30712900 | 10.1016/S0140-6736(18)31942-1 | abstract (literature agent) |
| SERM and aromatase inhibitor prevention, review | Breast 2017 | 28690107 | 10.1016/j.breast.2017.06.027 | abstract (literature agent) |
| Smoking cessation, 16 Asian cohorts | Int J Epidemiol 2022 | 34999862 | 10.1093/ije/dyab087 | abstract (literature agent) |
| Smoking cessation and life gained | NEJM 2013 | 23343063 | 10.1056/NEJMsa1211128 | abstract (literature agent) |
| Bariatric surgery, SPLENDID | JAMA 2022 | 35657620 | 10.1001/jama.2022.9009 | abstract (literature agent) |
| Bariatric surgery, matched cohort | Ann Surg 2018 | 28938270 | 10.1097/SLA.0000000000002525 | abstract (literature agent) |
| GLP-1 agonists, OneFlorida+ | JAMA Oncol 2025 | 40839273 | 10.1001/jamaoncol.2025.2681 | abstract (literature agent) |
| GLP-1 agonists, TriNetX | Ann Oncol 2026 | 42252247 | 10.1016/j.annonc.2026.04.013 | abstract (literature agent) |
| Low-dose CT screening, NLST | NEJM 2011 | 21714641 | 10.1056/NEJMoa1102873 | abstract (literature agent) |
| Azacitidine in higher-risk MDS, AZA-001 | Fenaux et al., Lancet Oncol 2009 | 19230772 | 10.1016/S1470-2045(09)70003-8 | abstract (literature agent) |
| Decitabine in older AML | Kantarjian et al., J Clin Oncol 2012 | 22689805 | 10.1200/JCO.2011.38.9429 | abstract (literature agent) |
| Tazemetostat in follicular lymphoma | Morschhauser et al., Lancet Oncol 2020 | 33035457 | 10.1016/S1470-2045(20)30441-1 | abstract (literature agent) |
| Entinostat plus exemestane, E2112 | Connolly et al., J Clin Oncol 2021 | 34357781 | 10.1200/JCO.21.00944 | abstract (literature agent) |
| Elacestrant, EMERALD | Bidard et al., J Clin Oncol 2022 | 35584336 | 10.1200/JCO.22.00338 | abstract (literature agent) |

### 8.4 Repository sources (not literature)

`program/CLAIMS.psv` rows C-037 (E17 cell model, smoking multiplier, S7 by years since stopping), C-040 (E20
prostate and screening era; alcohol line 3.76 against 3.84), C-059 (E40), C-068 (E47, refuted, free g 0.0906);
`docs/TRAITEMENTS-ALTERNATIFS.md` lines 30, 44, 91 and 133 (mechanisms table, antioxidants row, candidate test 2).
The figures "x2.05" and "x1.84" are readings of the docs, not re-run (see G-T1.4).

### 8.5 Searched and not found (2026-11-26)

- Prostate-specific mortality in the PCPT finasteride trial: PubMed search returned PMID 23944298 and unrelated
  items; no paper with the prostate-specific death figure was identified. Not found.
- ATBC and CARET trial papers: a PubMed search by study-group name returned zero hits. Not found; the repository
  figures (lung +18 %, RR 1.28) are docs-recorded only.
- Site mix of cancer deaths for the lung-to-all-cancer conversion: not searched in this session; not found.

## 9. Track G-T7 — a mechanism on initiated clones (opened 2026-11-26, owner's decision)

**Why.** G-T2 and G-T3 (claims C-069, C-070) show that growth-only action with a fixed 5-year lag reproduces neither the decay of the smoking excess after stopping
(model about 80 % at 10 years, published 36.9 %) nor the size and timing of the aspirin effect on cancer death (model OR 0.925 from year 5, published 0.63). Both gaps point
to the same missing piece: something that acts on initiated clones or on the time to death after the exposure changes.

**Goal G-T7.** Find the smallest extension of C2 (at most two extra free numbers) that reproduces both calibration targets and then predicts the held-out targets, and
say which mechanism, if any, the published curves support. Candidate mechanisms (the workflow may add others, each with a one-line biological reading):
M-a clearance of initiated clones after the exposure stops (clones decline at rate d; "regression"); M-b a fraction f of initiated clones is promotion-dependent and dies out
without the promoter; M-c a distribution of lags (death time after the first malignant cell) instead of the fixed 5 years; M-d the exposure also acts on conversion rho, not only g.

**Targets fixed now, before any mechanism is fitted (so none can be tuned after the fact).**
- *Calibration (may be fitted):* share of the smoking excess remaining 1, 5, 10, 15 years after stopping: 81.4, 57.2, 36.9, 26.7 % (PMID 32603182); aspirin incidence OR 0.76 from
  year 3 and cancer-death OR 0.85 overall (PMID 22440946).
- *Held out (never fitted; read once per mechanism):* half-life of the excess by age at stopping, 6.98 years under 50 and 12.99 at 70 and over (PMID 23764305); aspirin cancer-death OR
  from year 5, 0.63 (0.49-0.82) (PMID 22440946); NHANES former-smoker observed/expected by years since stopping in E17 S7 (0.91, 0.93, 1.04; already seen, so it counts only as a
  consistency check, not as a test).
- *Pass rule (a mechanism "survives"):* every calibration target inside its published interval, every held-out published target inside its interval, extra free numbers at most two,
  identifiable (profile not flat), and not matched equally well by a 1-number null rival (a lag-only change). A mechanism that fits calibration and fails a held-out target is reported as
  REFUTED as a description. A survivor is **not** a validated mechanism: it is a candidate that goes to rule P0 and, with the owner's decision, to pre-registration on data not yet seen.
- No clinical claim, no recommendation; a surviving mechanism says what the models need, not what anyone should take.

**Loop and workflow.** `program/LOOP-GT7.md`; workflow `.claude/workflows/gt7-mechanism-loop.js` (design, implementation, independent refutation, synthesis; rounds until a survivor,
two dry rounds, or the round cap). Agents write `sim/gt7_<key>.py`, `results/gt7_<key>_log.txt` and a round report in `results/gt7_round<n>.md`; they never commit, push or edit
earlier results. The main session reviews, runs the ledger check and commits.
