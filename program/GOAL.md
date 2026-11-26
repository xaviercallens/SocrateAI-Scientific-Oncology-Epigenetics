# Goal — programme "Elenchus-Epi"

**Drafted 2026-11-17** by a language model; not reviewed by a human. Working
title. Tiers as in `MANIFESTO.md`: [A] kernel-checked, [C] computed and
audited, [L] cited, [X] unverified.

## The goal in one sentence

> Produce **machine-checkable mathematical statements about epigenetic
> regulation that bear on cancer**, each computed with certified numerics
> (Numerica / rusty-SUNDIALS), proved in Lean 4 where a proof is claimed, and
> connected to clinical evidence only through pre-registered, falsifiable
> tests.

"Solving cancer" is the horizon, not the deliverable. The deliverable is the
ledger in `program/CLAIMS.psv`: the count of Tier A and Tier C rows that an
outsider has reproduced.

## Why the earlier goal is improved

The repository so far is an audit programme: it shows where others' claims,
and our own, fail. That stays. The improved goal adds a **constructive
object** — a mathematical model of epigenetic memory — so that the same
discipline produces positive, checkable knowledge and not only refutations.
The three source projects each cover one missing piece:

| Need | Source | State today |
|---|---|---|
| Stiff kinetics with a trustworthy error | SocrateAI-Numerica, rusty-SUNDIALS | Rust `cvode` port exists; enclosure engine is Python/Sage only [C]; Numerica is a plan |
| Exact, cheap-to-check certificates | Bistability census, 754 rational witnesses (Zenodo 10.5281/zenodo.24131124) | [C], independently re-verified |
| Strict Lean gate | AutoevolveAI `anse/formal/lean_runner.py` | Exists; local checkout is behind `origin` |
| Hypothesis search with gates and nulls | AutoevolveAI evolution lab; this repo's `sim/autoresearch_loop.py` | Exists; null calibration needed (38 % null exceedance here) |
| Structure-preserving integrators | `genetics.rs` in SocrateAI-Scientific-Genetic | [X] not read in this session |
| Clinical anchoring | This repo: determinacy instrument, pre-registrations | [C], inputs not human-verified |

## Milestones, each with a kill criterion

Order is binding: a milestone opens only when the previous gate is recorded
in the ledger.

### G0 — Foundations (price of entry; no kill criterion)

- G0.1 Human verification of the 40 values in `data/VERIFICATION-SHEET.md`;
  publish the agent-versus-human error rate.
- G0.2 Compile `lean/TopoStability.lean` under the strict gate. The file does
  `import Mathlib`; replace with pinned module imports. Record all 12
  `#print axioms` outputs. Until then its tier is [X], whatever its header says.
- G0.3 Reconcile documentation: `INSTRUCTIONS.md` §5 says the prostate control
  was not launched; `README.md` reports its verdict.
- G0.4 Claim ledger live and checked in CI (`python3 sim/check_ledger.py`).
  Workflow active since 2026-11-17 (`.github/workflows/ledger.yml`): it
  runs the gate self-test and the ledger check on every push. First run
  2026-11-17: success (run 44056601907). G0.4 met.

### G1 — Choose the model (weeks)

Select **one** minimal ODE model of an epigenetic switch from the published
literature (candidates in `REFERENCES.md` §4: nucleosome-modification
feedback, methylation maintenance, PRC2/H3K27me3 spreading). Requirements:
polynomial or rational right-hand side, at most about six species, a
published bistability claim, a link to a cancer-relevant enzyme.

- Prior-art screen first: has its bistability region already been proved or
  rigorously enclosed?
- **Kill:** if a rigorous treatment exists, withdraw and cite it; pick the
  next candidate. Three withdrawals in a row closes G1 with a negative note.

### G2 — Certified numerics on the model (1–3 months)

- G2.1 Exact rational steady-state witnesses, reusing the census method.
- G2.2 Trajectories with `cvode` (rusty-SUNDIALS) **and** a validated
  enclosure; report the true error against the tolerance test, per species.
- G2.3 Negative control: a deliberately broken solver or certificate must be
  rejected by the checker.
- **Kill:** if no enclosure reaches the switching time scale within the
  compute budget, publish the fast-solver results as [X] with that statement,
  and keep only the steady-state certificates.

### G3 — Lean Tier A (3–6 months)

- G3.1 Kernel-checked existence of two stable steady states at stated rational
  parameters, checked from the exact certificate.
- G3.2 Stretch: a proved parameter region of bistability, or a proved
  threshold at which inhibiting the writer enzyme removes the memory state.
- **Kill:** no sorry-free statement of G3.1 after the allotted weeks →
  release Tier C with prose proof and an independent checker; say so.

### G4 — Clinical anchor (parallel, pre-registered)

- G4.1 Apply the study II determinacy instrument to endpoints of epigenetic
  drugs and methylation tests (note III proposal).
- G4.2 Prospective re-opening of the non-benefit study with an accrual window
  fixed before counting (currently 3 eligible of 8 required).
- G4.3 Any model-derived prediction about patient data is written down before
  the data are opened, with a refuting row.
- **Kill:** verdict tables decide. An "insufficient" verdict is published as
  such.

### G5 — Discovery loop (only after G2)

Run the hypothesis-search loop of `LOOP.md` over model variants. Gate: the
harness must first detect an injected effect in at least 50 % of replicates
(the bar it missed at 36 % on the prostate control). Null loops ≥ 50 per run.

## Measures

| Measure | Today (2026-11-17) |
|---|---|
| Tier A rows reproduced by a party other than the producer | 0 (one Tier A row exists since 2026-11-17, checked under two toolchains by its producer) |
| Tier C rows whose script output matches the committed log | 4 (reproduced this session, see ledger) |
| Extracted values verified by a human | 0 of 40 (protocol registered for rows 1 to 10; not started) |
| Lean files passing the strict gate | original: fails; repaired `TopoStability_v2.lean`: passes; `TopoStability_v3.lean` (pinned imports): passes; `ToySwitch.lean` (G3 positive control, known result): passes; `MethylationSwitch.lean` (G3.1): passes; `MethylationRegion.lean` (G3.2): passes; `MethylationNecessity.lean` (G3.3): passes; `MethylationThreshold.lean` (G3.4): passes on the second run; `MethylationHistone.lean` (G3.5): passes |
| Pre-registered verdicts published, including negative ones | see `protocol/` |
| G1 prior-art screen (agent readings, no human reading) | **closed with a negative note, provisional**: all three families withdrawn (`results/g1c_semantic_screen.md` §5) |
| G1d narrower candidate | Bonsu et al. 2026 three-state collaborative methylation model, mean-field reduction: retained, provisional (`program/MODEL.md`) |
| G2.1 / G3.1 exact bistability witness on that model | ESTABLISHED: seven Lean theorems, independent exact checker (`lean/MethylationSwitch.lean`, `data/witness.json`); one parameter point, our reduction, transcription unchecked |
| G2.2 / G2.3 trajectories: solver against validated enclosure | ENCLOSED on a second run (first run uninformative, control redesigned); enclosure half-width below 1e-22; solver true error up to 7.8 times its tolerance test, never above 10; not a stiff test; lemma in prose |
| G3.2 proved region | ESTABLISHED for the symmetric sub-family: bistable exactly when `k1 < b` and `4·k1·k2·b < a·(b − k1)²` (`lean/MethylationRegion.lean`); a slice of measure zero of the full parameter space |
| G3.3 necessary condition, full model | ESTABLISHED: more than one steady state in the open simplex requires `a·b > 0` or `c·d > 0` (`lean/MethylationNecessity.lean`); suggested by an exploratory scan, then proved; sharp by two exact witnesses |
| G3.4 thresholds under scaling of the writer rates (witness constants) | ESTABLISHED at tier C: three steady states only for θ between about 0.9574 and 1.0372; one low-methylation state below, one high-methylation state above (`results/threshold_log.txt`); tier A: at most one steady state for every θ ≤ 2/3 (`lean/MethylationThreshold.lean`). The witness is bistable only within about 4 % of its writer rates |
| Data anchor G4d: bimodality of CpG methylation, public arrays | PARTIAL: 89.8 % of 7,270 samples, bar 90 % |
| Experimental anchor G4e: does demethylation persist after decitabine (two public HCT116 experiments) | MIXED: time course, incomplete return at day 68 (34.6 % of sites) but no plateau, the sites are still rising — the plateau prediction is REFUTED; clone dataset UNINFORMATIVE (two controls failed). Exploratory description in `results/demethylation_memory_explore_log.txt` |
| G4f which sites stay demethylated | Registered run UNINFORMATIVE (96 % of the set are design I probes; stratification impossible). Exploratory continuation on design I probes, tier X: the set lags again in two other cultures (AUC 0.99 and 0.91) and in nine clones from another laboratory (AUC 0.92); enriched in CpG islands (odds ratio 3.0) and promoters (7.4). A registered confirmation on unseen data is the next step |
| G4g confirmation on unseen data (63 cell lines, another laboratory, azacitidine) | C1 CONFIRMED: the frozen set lags again in HCT116 (AUC 0.78, also within CpG islands). C2 and C3 REFUTED: the same sites do not lag in six other colorectal lines (median AUC 0.48). The lag is site-specific and line-specific |
| G4h chromatin of the line (ENCODE maps) | K1–K4 CONFIRMED: returning sites are in H3K36me3 (23.3 % against 0.1 % of lagging sites); probes in H3K36me3 recover more in HCT116 and in Caco-2. K5 (cross-over, the decisive test) REFUTED: own map better than the other line's in HCT116 only. The chromatin reading is supported, not separated from a sequence or genetic reading |
| G3.5 model H: a histone mark as input to the de novo rate (`program/MODEL-H.md`) | ESTABLISHED at tier C on the second run: the unmethylated state disappears when the mark adds more than about 9.3 % to k1 (σ* ≈ 487.63); passage time near the threshold follows a square-root law (a postdiction of G4e). Tier A: unique, methylated steady state for every σ ≥ 500 (`lean/MethylationHistone.lean`). An input, not a feedback loop; loop models are published and cited |
| G4i the reader knocked out (three cultures of GSE51810) | D1–D4 CONFIRMED: inside H3K36me3 the recovery at day 68 is 0.98 in wild type, 1.04 in the DNMT1-impaired line, 0.51 in the DNMT3B-deficient line; the mark's advantage falls from AUC 0.87 to 0.63. D5 REFUTED: the advantage does not vanish. One culture per series; reproduces the source paper through a histone map |
| G4j does recovery follow the amount of mark (dose = share of ± 2,500 bases covered by peaks) | S1–S8 CONFIRMED: among probes outside every called peak, those with mark nearby recover 0.82 of their loss at day 42 against 0.23 (AUC 0.81); 0.19 against 0.14 without DNMT3B; found again, weaker, in another laboratory (AUC 0.61) and in Caco-2 (0.62); holds within gene bodies (0.78). Shift control passed narrowly. Reading: peak calls undercount the marked region; not causal |
| G4k the mark or the transcription (recovery against the mark at fixed gene expression, ENCODE RNA-seq) | NOT SEPARATED: T1 CONFIRMED, at equal expression the mark still goes with recovery (0.68, against 0.81 unadjusted); T2 REFUTED, expression at equal mark carries more (0.75); T3 CONFIRMED, at equal expression the mark's advantage is absent without DNMT3B (0.49); T4 CONFIRMED in another laboratory (0.61); T5 REFUTED in Caco-2 (0.548, bar 0.55) |
| G4l remove the mark, keep the transcription (786-O, SETD2 knockout, one pulse of decitabine, GSE198674) | UNINFORMATIVE: control L1 failed — the knockout still has called H3K36me3 peaks over 21.0 % of gene-body probes against 28.8 % (bar: half); peak calls without spike-in cannot show a global loss. Predictions not computed |
| G4l-b the same, control L1 replaced by the paper's Western blot (registered after the failure; weaker) | In this kidney line recovery by day 39 is small (EV 0.10, KO 0.32). Mark at fixed transcription: 0.547 in EV (Q1 REFUTED narrowly), 0.492 in KO (Q2 CONFIRMED, +0.059). Transcription at fixed mark: 0.49 in both lines (Q3 REFUTED: nothing to lose). The colon association does not carry over; the knockout recovers more overall, against model H |
| E1 do TCDD, PFOS or TBT move DNA methylation in human cells (GSE75133, relabelling within experiments) | P1 REFUTED (p = 0.42); hold-out P5 REFUTED. Low power; not evidence of no effect |
| E2 do adults' exposures follow work and income (NHANES 2005-2014) | Lead control passes (manual 0.647). Manual or factory work: W1, W2 REFUTED for the five disruptors. Income: bisphenol A and MnBP higher at low income (S1 CONFIRMED), PFOS and PFOA higher at high income (S2 CONFIRMED) |
| E3 pesticides by work and income; organic food as a proxy (NHANES) | Manual work: X1 REFUTED; farm work too few to test. Three of four pesticide measures are higher at high income (I1 REFUTED). High incomes buy organic twice as often (O1 CONFIRMED), but buyers do not carry fewer pesticides (DMTP higher, O2 REFUTED) nor fewer disruptors (O3 REFUTED) |
| E4 autoresearch-style loop: income, diet and cancer death (NHANES linked mortality, 876 cancer deaths) | Income gradient CONFIRMED (hazard ratio 0.909 per unit on the locked control). Tobacco and cotinine found and replicated; diet measures kept on development but not adding on the locked control (A4 REFUTED). The gradient is mostly not accounted for (post-hoc: 0.856 to 0.870 on all adults) |
| E5 income, epigenetic clocks and cancer death (NHANES 1999-2002 methylation biomarkers, 271 cancer deaths, 17 years) | M1-M7 CONFIRMED: lower income goes with faster GrimAge2 ageing (-0.199; -0.143 beyond tobacco); acceleration goes with later cancer death (1.482; 1.337 beyond tobacco), on both income sides; it carries 29 % of the income gradient. A marker, not a cause; may record lifetime smoking dose |
| E6 which component of the clock links income to cancer death (ten GrimAge components, 201 cancer deaths) | N1 CONFIRMED: the methylation estimate of pack-years carries most. N2, N3 REFUTED: no other component predicts cancer death at fixed tobacco; GrimAge2 falls to 1.068 [0.847, 1.345]. The E5 link is tobacco, recorded by methylation |
| E7 the clock as an indicator of future cancer death, against ordinary blood tests; tobacco as its accelerator | Tobacco: dose (+0.366), slowing after quitting (-0.360), a trace 20 years on (0.556), all five clocks: A1-A4 CONFIRMED. Prediction: neither the clock nor eleven routine tests add to age, sex and declared tobacco (B1-B3 REFUTED; +0.001 to +0.002 in concordance) |
| E8 corpulence and the clock; a tobacco-free clock and cancer death | Corpulence goes with a faster clock in never smokers, with dose, and the clock keeps a trace of the weight of ten years earlier (F1-F6 CONFIRMED). No step to cancer death is shown: body-mass index 1.127, Horvath clock 1.153, all intervals through 1 (G1-G5 REFUTED; under 200 deaths) |
| E9 pooled analysis of eight survey waves: risk factors for cancer death, diet included | UNINFORMATIVE: control K1 failed (57 cancer deaths in the last wave, bar 80) |
| E9-b the same, bar lowered to 50, registered after the failure and after the Part 1 table was seen (weaker) | Tobacco 2.88 (current), 1.47 (former); at fixed tobacco obesity 1.23, low income 1.43, red cell distribution width 1.23, albumin 0.80, CRP 1.17; no diet nutrient survives the correction (R4 REFUTED). On the locked part only tobacco improves the ranking (P1 CONFIRMED; P2, P3 REFUTED) |
| E10 blood measurements between tobacco or obesity and cancer death; elaborate models against a formula | UNINFORMATIVE: control K1 failed (563 deaths for a bar of 600), before any result |
| E10-b the same, bar 500, registered after the failure, still blind | Tobacco: cadmium accounts for 42 % of the coefficient, all blood measurements 59 %. Obesity: CRP 43 %, albumin 35 %, GGT 20 %, with very wide intervals; blood sugar measures none. Boosted trees and a neural network do no better than a formula; 34 variables do no better than age, sex and tobacco (B1-B3 REFUTED) |
| E11 measured disruptors and later cancer death; 29 epigenetic biomarkers together; properly tuned models | No chemical passes the correction (A1 REFUTED; MnBP 1.207 suggestive); the whole epigenetic set adds +0.0014 (B1, B2 REFUTED); tuned trees, a tuned neural network, curves and an ensemble do not beat a tuned formula, nor 34 variables age, sex and tobacco (C1-C5 REFUTED) |
| E12 replication of the phthalate result in waves 1999-2004 (200 cancer deaths) | REFUTED: 1.041 [0.906, 1.195]. The E11 figure is best read as chance among ten tests |
| E13 a multistage biological model written first (age power law, cadmium on early events, inflammation as promotion, hereditary factor), fitted on 1999-2004, back-tested on 2005-2014 | T1-T6 CONFIRMED: k = 5.72; observed/expected 0.908; concordance 0.853 against 0.848 for the free tobacco model; family history of prostate cancer odds ratio 1.96. A free model on the same inputs does as well; heredity not shown for all-cancer death (T7 UNINFORMATIVE) |
| E14 the decline over the years (calendar term, entry effect) and the model continued (years smoked as added biological time, metabolic promotion), fitted on 1999-2004, read on 2005-2014 | No calendar decline seen (-1.1 % a year, interval through 0, opposite sign; A4, A5 REFUTED); the over-prediction goes with time since examination (0.60 in the first two years); A3 REFUTED (registered shape too crude). theta = 0.25 years of effective age per year smoked (B1 CONFIRMED); concordance 0.8565 against 0.8511 (B5 CONFIRMED), same as a free model on the same inputs; metabolic term not shown |
| E15 the entry effect modelled (deficit of cancer deaths fading with time since examination) and a landmark version, fitted on 1999-2004, read on 2005-2014 | C1-C6 CONFIRMED: b = 0.76 [0.37, 0.95], s = 2.7 years; observed/expected 0.948 [0.857, 1.034]; landmark version 0.952 [0.852, 1.061]; theta 0.250 [0.149, 0.350]. Shape chosen after seeing E14 (not blind) |
| E16 four biological ideas added by a fixed rule (tobacco acting late, intensity, age curve by sex, unobserved susceptibility), each fitted on 1999-2004 | One kept: intensity (gamma = 0.30, likelihood ratio 5.40; R2 CONFIRMED); R1, R3, R4 REFUTED (not kept). v4: observed/expected 0.961 [0.873, 1.047] (R5 CONFIRMED); no gain in prediction on 2005-2014 (R6 REFUTED); form costs nothing (R7 CONFIRMED) |
| E17 a model written at the level of the cell (two-stage clonal expansion; smoking multiplying initiation, clonal growth or conversion), fitted on 1999-2004 | Promotion supported and leading (likelihood ratio 33.45; lead 6.31 units; S1, S2 CONFIRMED); initiation adds nothing (S3 REFUTED). Observed/expected 0.946 [0.855, 1.032] (S4 CONFIRMED); former smokers by time since stopping 0.91, 0.93, 1.04 (S7 CONFIRMED); ranking as v4 (S6 CONFIRMED); no gain in prediction, -4.94 [-11.41, +0.96] after a unit defect corrected post hoc (S5 REFUTED). Kept beside v4 |
| E18 each factor placed on a cell property (initiation, clonal growth, conversion): inflammation, cadmium, waist in everyone; nine disruptors, three epigenetic measures, family history of prostate cancer in subsamples | Sites not told apart for any factor (largest lead 1.49 units; F1, F2 CONFIRMED as registered). Waist kept on initiation (likelihood ratio 4.91; F3 CONFIRMED, against expectation); evolved model observed/expected 0.939 [0.854, 1.022] (F4 CONFIRMED), no gain on 2005-2014 (F5 REFUTED). No disruptor, epigenetic measure or heredity passes the bar for 39 tests (F6, F7, F8 REFUTED) |
| E19 weight at 25 and greatest weight as a duration of obesity in the cell model; the cell model on prostate cancer told by the man (heredity, smoking as negative control) | Obesity period and BMI at 25 not kept (A1, A3 REFUTED); waist of E18 does not hold on this sample (A4 REFUTED). Prostate: g = 0.227 per year; later waves 1.321 [1.187, 1.461] times the expected count after a defect corrected post hoc (B1 REFUTED); smoking not supported (B2 CONFIRMED); BMI at 25 not supported (B3 CONFIRMED); family history supported, likelihood ratio 11.25 to 16.56, site not told (B4 CONFIRMED) |
| E20 a detection factor from 1990 in the prostate cell model; alcohol, hepatitis B and C, HPV 16/18, country of birth and ethnic group on death from cancer | Prostate: M = 5.23 (likelihood ratio 67.18; A1 CONFIRMED); 2007-2014 observed/expected 1.054 [0.941, 1.153] (A2, A3 CONFIRMED); heredity x 1.79 (A4 CONFIRMED); ethnic group 84.17 on 4 df (A5 CONFIRMED). Cancer death: alcohol 3.76 and 1.49 (B1 REFUTED), hepatitis C 4.81 (B2 REFUTED), hepatitis B and HPV not shown; born outside the United States x 0.73 (14.85) and ethnic group (16.46) pass (B3 CONFIRMED) |
| E21 the stored-zero defect corrected (never-regular smokers counted with 0 year instead of excluded), E14 to E20 run again | 736 people regained (Z1 CONFIRMED); 0 of 56 verdict lines changes (Z2, Z3 CONFIRMED); main numbers within the registered ranges: years smoked 0.239, cell-model back-test 0.937 [0.853, 1.018], smoking x 1.25 on clonal growth (Z4 CONFIRMED) |
| E22 clonal growth measured directly in two public tables of blood clones followed over years (Fabre et al. 2022; Mack, Pershad et al. 2025), against the model's g = 0.088 per year, band 0.044 to 0.176 | File 1: median 0.069 per year [0.060, 0.076], doubling 10.0 years (D1 CONFIRMED); file 2: 0.040 [0.033, 0.048] (D2 REFUTED, 0.046 to 0.063 in sensitivity); genes differ, 0.043 to 0.102, p = 4.4e-06 (D3 CONFIRMED); no change with age (D4 CONFIRMED). A check of size in another tissue, not a validation; tobacco not testable |
| E23 new leads from the earlier work: body size and energy in the cell model (height as a power of the number of cells, resting pulse, lactate dehydrogenase, one-day energy intake); the second Betti number of the complex of co-mutated genes in 10,336 tumours against a null stratified by cancer type | Lactate dehydrogenase passes (x1.13 per standard deviation, likelihood ratio 15.3; 6.2 with the first five years left out, just under the bar: reverse causation possible) (A3 CONFIRMED); height not shown, power +0.8 [-0.7, +2.3] (A1 REFUTED, A2 CONFIRMED); pulse under the bar (A4 REFUTED); energy intake nothing (A5 CONFIRMED). beta_2 = 53 against 18 +/- 9, z +3.8 (T1 CONFIRMED) but the plain count of quadruples has z -5.0 (T2 REFUTED as predicted: the gate of Part I is not cleared); T3 REFUTED by degeneracy (all 435 pairs are faces, the registered measure cannot move; ignoring the cancer type inflates the other departures, beta_2 z +9.3 against +3.8) |
| E24 the cell model organ by organ on cancers told by the person; stem-cell numbers of Tomasetti and Vogelstein (unofficial transcription); one more stage | UNINFORMATIVE: safeguard K2 failed (prostate g 0.129 for a range of 0.18 to 0.27, written in another parametrisation); four fits on a bound. Read-outs only: detection factor above 1 in 8 of 10 organs; rank correlation with lifetime stem-cell divisions +0.55 over eight organs (p 0.085) |
| E24-b the same with the conversion rate profiled per organ (not blind: E24's log had been read) | O1 CONFIRMED (seven organs kept differ in g, 0.048 to 0.198 per year; likelihood ratio 196.85, bar 12.59); O3 CONFIRMED (detection factor in 6 of 7); K1 REFUTED (+0.55, p 0.085, eight organs); K2 UNINFORMATIVE (slope +0.26 [-0.10, +0.62]); K3 REFUTED (both constraints rejected; stem cells alone better by 63.48, against the expectation); S1 UNINFORMATIVE (K4 failed for melanoma). Cervix, uterus, ovary set aside by rule |
| E25 coupling the cell model with models built from below, six hypotheses in an autoresearch-style loop (thymic decline on conversion, lymphocyte count, neutrophil-to-lymphocyte ratio, clonal slowing after 70; measured telomere length and a methylation counter of divisions on 1999-2002) | None kept: every likelihood ratio under 1 on development (bar 6.24), under 2.5 on the locked control; the thymic rate 0.044 per year is rejected (likelihood ratio 45). A1, A3, A4, A6, B1, B2 REFUTED (A4 against the prediction); A2 REFUTED; A5 UNINFORMATIVE. Engine cross-checked against the R package msce |
| E26 a dual model: a statistical model from the top (Poisson on intervals of follow-up, spline of age) beside the cell model, a dual model with the cell model as offset, and a wave-by-wave self-adjustment of the level | Out of sample 2005-2014: observed/expected 0.937 (cell), 0.929 (statistical), 0.940 (dual); concordance 0.794, 0.796, 0.790. The two constructions agree (V2 CONFIRMED); the dual model does not beat them (V1 REFUTED as predicted); the statistical layer finds nothing missing (V3 REFUTED, little power); self-adjustment had no drift to correct (V4 REFUTED; V5 CONFIRMED) |
| E27 specificity of each factor, cancer death against other deaths (loop, rank 1; 1999-2004) | S4 CONFIRMED (inflammation, red cell distribution width, tobacco dose are shared); S3 REFUTED against the prediction (tobacco score stronger for cancer, +0.127 [+0.046, +0.206]; not robust); S1, S2 UNINFORMATIVE; S5 REFUTED as predicted |
| E28 competition between blood clones (loop, rank 2) | UNINFORMATIVE by its power gate (0.414 for 0.80); real slope not computed |
| E29 switchable CpG sites and recovery after a pulse (rank 3) | UNINFORMATIVE: K6 failed (0 of 20 planted worlds); no real outcome read. Stop rule applied: E30, E31 registered, not run |
| E32 the loop on a trial whose answer is published (I-SPY2; rank 6, owner's decision) | KA CONFIRMED (19.07, bar 3.84); H1 REFUTED (4.70, bar 5.73); H0' and H2 UNINFORMATIVE (power 0.19, 0.30); nothing kept; null loops 17.0 % without bars, 1.7 % with |
| E33 threshold at 15 cigarettes a day (from the physician's remarks) | T1, T2 UNINFORMATIVE (step added to graded 0.12, graded added to step 1.46, bar 3.84) |
| E34 dose shape of disruptors, mixture | D1, D2 UNINFORMATIVE (4 of 9 chemicals readable, none passing; mixture power 0.54) |
| E35 gamma-GT and cancer death | G1 REFUTED by the rule (development +0.064, LR 1.94; locked +0.190, LR 16.44; five-year exclusion and alcohol clauses hold); G2, G3 not read |
| E36 organic buying at equal fruit-and-vegetable proxy | A1, A2 CONFIRMED; A3 REFUTED (buyers' excess +25 % to +14 %, not reversed) |
| E37 panel of 32 routine blood markers | P1, P2, P3 REFUTED (no new marker kept; liver group LR 8.04 < 11.07; red cell distribution width shared) |
| E38 transplant and HIV SIRs as known answers for R-pop | A1 REFUTED; A2 CONFIRMED; V REFUTED; W UNINFORMATIVE; B1 REFUTED; B2 SURVIVES |
| E39 tissue topology of T cells (METABRIC IMC, Basel) | K4 FAIL as foreseen; P1, P1-CD8 UNINFORMATIVE; P2a REFUTED; P2b CONFIRMED |
| E40 immune phenotype and atezolizumab (IMvigor210) | KA1-KA4 RECOVERED; P1 REFUTED (order seen 20/25/31 %, trend OR 1.32, p 0.17); P2 UNINFORMATIVE |
| E42 lymphopenia and cancer death (NHANES) | P1 CONFIRMED (Warny recovered, 1.59); P2 CONFIRMED (tail, not line); P3 UNINFORMATIVE (read-out SHARED) |
| E43 factors against immune markers (NHANES) | count: 6 REFUTED; lymphopenia: CRP CONFIRMED; methylation shares compositional |
| E45 depressive symptoms and lymphocytes (NHANES) | 4 lines CONFIRMED, small (0.015 to 0.107 SD); lymphopenia read-out |
| E44 PFAS and vaccine antibody (NHANES) | C1 rubella CONFIRMED (-8.8 % per doubling); C2 hepatitis B REFUTED |
| E46 Mendelian randomisation, lymphocytes against immune-controlled cancers | REFUTED: contrast +0.056 (SE 0.055); an effect of 0.84 excluded |
| E50 topology of T cells beyond density (redesign of E39) | REFUTED for HR >= 1.25 per SD: 0.987 [0.870, 1.119]; safeguards passed |
| E47 cell model with the measured clone growth (0.069) instead of the fitted one | REFUTED: likelihood ratio 18.64 (bar 3.84); g not rejected 0.081 to 0.102; within C2 the blood-clone value cannot replace the fitted g |

## Out of scope

Treatment recommendations; patient-level data without governance; any claim
of human review that has not happened; new features in Numerica before its
Phase 0; "formally verified" for anything below Tier A.

## Decisions the owner must make

1. ~~Which candidate model family for G1.~~ **Decided 2026-11-17 (owner):
   the loop screens all three families** (nucleosome-modification feedback,
   methylation maintenance, PRC2/H3K27me3 spreading), one prior-art screen
   per iteration, in that order.
2. ~~Whether the co-authors agree to this extension.~~ **Recorded 2026-11-17:
   the owner states that the co-authors agree to the extension.** This is
   agreement to the direction, not a review: no text is thereby validated.
   Dr Maurin is kept informed by the memo in `docs/MEMO-Dr-Maurin.md`.
   Aurélia Callens, a biology student, learns with the project through the
   course in `cours/` and contributes readings and checks recorded as a
   student's (`REFERENCES.md` §3b). Verdicts that depend on them stay
   provisional until a qualified person confirms.
3. Compute budget for G2 enclosures (the Robertson run took 8.31 core-hours).
4. ~~Who performs G0.1; it cannot be an AI agent.~~ **Decided 2026-11-17
   (owner):** Aurélia Callens checks rows 1 to 10, Dr Maurin re-checks rows
   1 to 4, blind to each other; this counts as the required human
   verification for the rows covered (10 of 40). Protocol:
   `protocol/PREREG-G0.1-human-verification.md`. Not started.
6. **After G1 (2026-11-17).** All three families are withdrawn,
   provisionally. The owner chooses between: (a) a formal-certificate track,
   kernel-checking the published bistability conditions (Micheelsen 2010,
   Jost 2014), described as certificates of known results; (b) screening
   one of the narrower models of `results/g1c_semantic_screen.md` §7;
   (c) keeping the programme an audit programme. G2 does not open until
   this is decided.
5. G1 (opened 2026-11-17): the choice of the model, after a human reading
   of the papers listed in `docs/ETUDE-BIOLOGIQUE-G1.md` §6. The screen in
   `results/g1_prior_art_screen.md` is provisional and decides nothing.
