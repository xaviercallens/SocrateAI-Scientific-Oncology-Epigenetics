# Pre-registration — E37, a panel of routine blood biomarkers and later death from cancer

**Registered 2026-11-22, before any marker of the panel was set against
a death in this test.** Loop iteration 63. Written by a language
model; not reviewed by a human. Script: `sim/biomarker_panel.py`; log:
`results/biomarker_panel_log.txt`.

**Origin.** An oral remark of the physician co-author, recorded in
`docs/RELECTURE-Dr-Maurin-2026-11-22.md` (remark 18): blood markers
exist. The owner, who was present, widened the record the same day
(section "Précision apportée ... le 22 novembre 2026"): the markers
named were examples; CRP and other markers of inflammation were
mentioned; gamma-GT was meant indirectly (it rises when the liver works
less well, for instance with alcohol); the request is to open the
examination to more biomarkers. The remark and the clarification are
opinions of people. They are not sources. They are turned here into
hypotheses, written beforehand and run once. Neither has been read by
the physician.

This test can show that a routine blood measure **goes with** later
death from cancer in these people. It cannot show a cause. **Nothing
here detects or screens a cancer**, and nothing is for a person.

**Not in this test.** The tumour markers used in clinics (PSA,
carcinoembryonic antigen, alpha-fetoprotein, CA-125) are not in the
files held. PSA exists in the public survey: the documentation page of
the 2005–2006 file `PSA_D`, read today
(https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/PSA_D.htm),
says "Male participants aged 40 years and older were tested for PSA",
with exclusions (among them a history of prostate cancer). The other
waves that hold PSA were not checked (from memory, unverified: 2001 to
2010). PSA is named as a next test; it is out of scope here.

## 0. What has been seen

**Read today on the real files, one variable at a time, no outcome.**
- Headers and non-missing counts of the eight biochemistry files
  (`LAB18`, `L40_B`, `L40_C`, `BIOPRO_D` to `BIOPRO_H`), the eight
  blood-count files (`LAB25`, `L25_B`, `L25_C`, `CBC_D` to `CBC_H`),
  the six C-reactive protein files (`LAB11`, `L11_B`, `L11_C`, `CRP_D`
  to `CRP_F`; none is held for 2011–2014) and the eight
  glycohaemoglobin files (`LAB10`, `L10_B`, `L10_C`, `GHB_D` to
  `GHB_H`). Each of the 31 measures of the panel other than CRP has
  between 5,967 and 8,952 values in every one of its eight files.
- For each marker, over all the values of its files (children
  included): smallest and largest value, 1st, 50th and 99th
  percentiles, number of zeros, skewness, median by file. These fixed
  the scale of each marker (section 1).
- Among adults of 20 and over, by wave: the number with the five
  measures that the base sample already needs (gamma-GT,
  glycohaemoglobin, albumin, red cell width, white cells), and among
  them the number with all 31 measures: 4,091 of 4,117; 4,662 of
  4,692; 4,414 of 4,449; 4,331 of 4,438; 5,264 of 5,289; 5,626 of
  5,648; 4,851 of 4,873; 5,262 of 5,319. So at most 2.4 % of a wave is
  lost by asking for the whole panel.
- Headers of two alcohol files (`ALQ`, `ALQ_D`): `ALQ120Q`, `ALQ120U`,
  `ALQ130`, `ALQ150` are there. The pre-registration of E35 lists the
  eight files and their counts.
- The reader of the panel (`read_panel` of the script) was tried on
  the people of four biochemistry files: it printed the number of
  usable values of each marker and nothing else. The analysis itself
  was **not** run on the real files. The base sample was not loaded. No marker was set against a death, a follow-up time or a
  cause.

**Read in the logs of this programme (declared).** Many markers of the
panel are not untouched. The table gives, marker by marker, what was
printed. "All waves" means that the locked control of this test
(2005–2014) was in the numbers.

| Marker | Status | Where, and what was printed |
|---|---|---|
| Alanine aminotransferase (ALT) | already seen | E10-b, all waves: takes 2 % (−19 to 29) of the coefficient of obesity on cancer death. Feature of the tree models of E10 and E11. Never alone |
| Aspartate aminotransferase (AST) | **new** | — |
| Gamma-GT | already seen | E10-b, all waves: 3 % (2 to 5) of smoking, 20 % (4 to 73) of obesity. Part of the metabolic index of E14. **E35 tests it alone on all waves today; its log was not opened for this registration** |
| Alkaline phosphatase | **new** | — (but see the literature below) |
| Total bilirubin | **new** | — |
| Albumin | already seen | E9, all waves: hazard ratio 0.80 (0.71–0.89) per standard deviation. E10-b shares. E27, 1999–2004: −0.149 on cancer death, −0.261 on other deaths, label UNINFORMATIVE. Part of the inflammation composite of S |
| Total protein | **new** | — |
| Creatinine | already seen | E9, all waves: 1.06 (1.01–1.12). Feature in E10, E11 |
| Urea nitrogen | **new** | — |
| Uric acid | already seen | E10-b, all waves: 3 % (−34 to 36) of obesity. Feature |
| Glucose | already seen | E10-b, all waves: 2 % (−10 to 15) of obesity. Feature |
| Total cholesterol | already seen | E10-b, all waves: 5 % (1 to 21) of obesity. Feature |
| Triglycerides | already seen | E10-b, all waves: −11 % (−62 to 8) of obesity. Feature |
| Calcium, phosphorus, iron | **new** | — |
| Sodium, potassium, chloride, bicarbonate | **new** | — |
| Lactate dehydrogenase | already seen | E23, all waves, cell model: +0.121, likelihood ratio 15.34; first five years left out +0.092, 6.21. E27, 1999–2004: +0.124 on cancer, +0.147 on other deaths, UNINFORMATIVE |
| Haemoglobin | already seen | E9, all waves: 0.88 (0.80–0.98). E10-b share |
| Red cell distribution width | already seen | E9, all waves: 1.23 (1.16–1.32). E10: first blood measure of the tree model. E27, 1999–2004: +0.154 on cancer, +0.203 on other deaths, label SHARED. Part of the composite. **The positive control of this test (K3)** |
| Mean cell volume | already seen | E9, all waves: 1.06 (0.97–1.16). E10-b share |
| Platelets | already seen | E9, all waves: 1.01 (0.94–1.09). Feature |
| White cells | already seen | E9-b, all waves: 1.08 (0.97–1.19). E10-b shares. Part of the composite |
| Lymphocytes (number) | already seen | E9, all waves, as a percentage: 0.99 (0.93–1.05). E25, cell model, as a number: −0.026, likelihood ratio 0.31 |
| Neutrophils (number) | already seen | E10-b, all waves, as a percentage: 0 % (−1 to 1) of smoking. E25: neutrophil-to-lymphocyte ratio −0.002, likelihood ratio 0.03 |
| Monocytes, eosinophils (number) | **new** | — |
| C-reactive protein | already seen | E9, six waves: 1.17 (1.06–1.29). E10-b: 43 % (14 to 148) of obesity |
| Glycohaemoglobin | already seen | E10-b, all waves: −6 % (−32 to 8) of obesity. Part of the metabolic index of E14 |

Fourteen markers are **new**: no log of this programme prints anything
about them and no script gave them to a model. Eighteen are **already
seen**; for most of them the locked control was in what was seen. A
share in E10-b is an indirect look: its sign tells the sign of the
marker's coefficient on all waves. Markers seen only that way are
counted as already seen all the same.

**Sentence added by the audit (2026-11-22, before the real run).** E35
finished the same day, and its result (gamma-GT alone: coefficient
+0.064 on 1999–2004 and +0.190 on 2005–2014, not kept by its registered
rule) was known to the main session when E37 was registered; it was not
known to the agent that prepared this design, which states that it did
not open that log, and the audit found no trace of it in the script or
in the scratch files (the audit itself was told these two numbers and
did not open the log either).

Other things read: `results/dual_model_log.txt` (E26: 11,490 people and
569 cancer deaths in 1999–2004, 19,785 and 466 in 2005–2014, the twelve
coefficients of S); `results/specificity_log.txt` (E27: 2,232 other
deaths in 1999–2004; some factor among eleven was labelled "stronger
for cancer" in 20.5 % of null loops); the pre-registration of E35
(754 cancer deaths later than five years; alcohol answers missing for
about 7 %; the loader takes 15 minutes).

**Literature (tier L; abstracts only, read today on PubMed).**
- Wu et al. 2025, BMC Cancer, doi 10.1186/s12885-025-14533-x: the same
  survey, 2003–2016, 21,698 adults, deaths to 2017. Top against bottom
  quarter of alkaline phosphatase: hazard ratio of death from cancer
  1.40 (1.02–1.91), of death from all causes 1.81 (1.55–2.12).
  Conversion made by this model, not found in the paper: if the
  measure is normal, the two quarters are 2.54 standard deviations
  apart, so 1.40 is about **0.13 per standard deviation**. **These are
  in part the same people as here.** A result on alkaline phosphatase
  would repeat this paper; it would not be a discovery.
- Nguyen et al. 2021, Lancet Healthy Longev, doi
  10.1016/s2666-7568(21)00212-9: the same survey, 1999–2014, 27
  physiological indicators against death from **all causes**; 25 of 27
  have a curved, not a straight, relation. Cancer death is not in the
  abstract.
- The three papers on gamma-GT quoted in the pre-registration of E35
  (about 0.13 to 0.20 per standard deviation after conversion).
- Nothing else was opened. No systematic search was made. Other
  markers of the panel may have published results on these same people.

## 1. Harness (fixed)

**Base sample.** The E14–E18 sample after the correction of E21
(`ELENCHUS_ZERO_FIX=1`), built by `e23.base`: 31,275 adults, 1,035
deaths from cancer, unweighted, public linked mortality to 2019.

**Waves.** All eight, 1999–2014. **Development:** people examined in
1999–2004. **Locked control:** people examined in 2005–2014. These
control people have been read for many other questions (E9 to E36) and,
for the eighteen markers already seen, for this one.

**The panel: 32 markers,** fixed from file headers and counts alone.
Every measure of the list below that is held in all eight waves, plus
C-reactive protein, held in 1999–2010 only (it was named in the
request; it is already seen and cannot count).
- Liver and proteins: ALT, AST, alkaline phosphatase, gamma-GT, total
  bilirubin, albumin, total protein.
- Kidney: creatinine, urea nitrogen, uric acid.
- Metabolism: glucose, total cholesterol, triglycerides,
  glycohaemoglobin.
- Minerals: calcium, phosphorus, iron, sodium, potassium, chloride,
  bicarbonate.
- Lactate dehydrogenase.
- Blood count: haemoglobin, red cell distribution width, mean cell
  volume, platelets, white cells, and the numbers of lymphocytes,
  neutrophils, monocytes and eosinophils.
- C-reactive protein.

Left out, by a rule and not by a look: globulin and osmolality (computed
from other measures of the panel); red cell count, haematocrit, mean
cell haemoglobin and its concentration (bound to haemoglobin and cell
volume); mean platelet volume and basophils (not in the list of the
request); creatine kinase (two waves); hormones (few people).

**Panel sample.** The people of the base sample for whom all 31
measures other than C-reactive protein are known. Every marker is then
read on the same people. C-reactive protein is read on those of them
who have it (its control is 2005–2010).

**Scale of each marker,** fixed on the marginal distributions of
section 0: the natural logarithm if the skewness of the raw values is
above 1; if moreover some values are zero, the logarithm of the value
plus 0.1 (the step of the count); the raw value otherwise.
- Logarithm: ALT, AST, alkaline phosphatase, gamma-GT, bilirubin,
  creatinine, urea nitrogen, glucose, triglycerides, lactate
  dehydrogenase, red cell width, white cells, lymphocytes, neutrophils,
  C-reactive protein, glycohaemoglobin.
- Logarithm of (value + 0.1): monocytes, eosinophils.
- Raw: albumin, total protein, uric acid, cholesterol, calcium,
  phosphorus, iron (skewness 0.98), sodium, potassium, chloride,
  bicarbonate, haemoglobin, mean cell volume, platelets (0.97).

Then z = the value on that scale, minus the mean of the person's
two-year wave, over the standard deviation of that wave, clipped at −4
and +4. Centring by wave removes changes of laboratory method (the
medians of several markers shift in 1999–2000). It uses no outcome.

**Model.** The Poisson layer of `cellmodel/dual.py` as in E26:
one-year intervals since the examination; level; restricted cubic
spline of attained age; sex; former smoker; current smoker; tobacco
dose; years smoked; two indicators of time since the examination.
**The inflammation composite of E26 is taken out**: it is made of
three markers of the panel (white cells, red cell width, albumin).
Each marker is one more column, alone. a is its coefficient: the
logarithm of the rate ratio of death from cancer per standard
deviation. The metric is the likelihood ratio of the model with the
marker against the model without.

**Clauses for one marker.**

| Clause | People and model | Bar |
|---|---|---|
| (a) development | 1999–2004 | likelihood ratio above the larger of 10.00 (0.05 over 32 markers) and the 95th percentile of the null loops (section 3). Either sign |
| (b) locked control | 2005–2014, fitted there alone | same sign as on development and likelihood ratio above 3.84 |
| (c) reverse causation | all waves; only the intervals from five years after the examination; the two entry terms dropped | same sign as on development and likelihood ratio above 3.84 |

Clauses (b) and (c) are read **only** for the markers that hold (a).
A marker is **kept** if (a), (b) and (c) hold.

**Clauses for the liver group** (ALT, AST, gamma-GT, alkaline
phosphatase, bilirubin, five columns at once).

| Clause | People and model | Bar |
|---|---|---|
| (a) development | 1999–2004 | likelihood ratio for five coefficients above the larger of 11.07 and the 95th percentile of the null loops |
| (b) locked control | 2005–2014. The score = the five markers weighted by their development coefficients, frozen | coefficient of the score above 0 and likelihood ratio above 3.84 |
| (c) reverse causation | all waves, from five years on | likelihood ratio for five coefficients above 11.07, and coefficient of the frozen score above 0 |
| (d) alcohol | all waves; people with the alcohol answers; drinks per week now (log of 1 + x) and "ever five or more drinks a day almost every day", built as in E20, in both models | as (c) |

Clauses (b), (c), (d) are read only if (a) holds.

## 2. Predictions and verdict rules

- **P1 — at least one marker never tested before in this programme is
  kept.** Read only if the power gate G1 passes (section 4).
  CONFIRMED if at least one of the fourteen new markers is kept.
  REFUTED otherwise. UNINFORMATIVE if G1 fails: the development lines
  are then printed as read-outs and the locked control is not read.
  Kept markers that were already seen are printed and do not count.
  *Predicted: REFUTED, weakly.* Reason: the one published size found
  for a new marker is about 0.13, where this bar keeps a marker in
  about a third of simulated worlds. If one is kept, the guess is alkaline
  phosphatase.
- **P2 — the liver markers, as a group, add to the model.** Read only
  if the power gate G2 passes. CONFIRMED if clauses (a) to (d) of the
  liver group all hold. REFUTED otherwise. UNINFORMATIVE if G2 fails.
  *Predicted: CONFIRMED, weakly.* Reason: E10-b implies a coefficient
  of gamma-GT above zero on all waves, and the literature gives one
  for alkaline phosphatase. This group is not untouched.
- **P3 — the kept markers are specific to death from cancer.** A
  read-out with a label; it gates nothing. For each kept marker (new or
  already seen): the coefficient on death from any other cause,
  development, same model; the difference "cancer minus other"; the
  label of the rule of E27 with model-based intervals. CONFIRMED if
  every kept marker is labelled STRONGER FOR CANCER. REFUTED if at
  least one is labelled SHARED. UNINFORMATIVE otherwise, and if no
  marker is kept. *Predicted: UNINFORMATIVE or REFUTED* (E27: red cell
  width and the composite go as much with other deaths).

If a safeguard K1 to K6 fails, the script prints "E37: UNINFORMATIVE"
and no verdict line. Three verdict lines at most. One run.

**What the verdicts may be read as.**
- P1 REFUTED means "no new marker kept under this bar". The bar sees
  0.20 per standard deviation (section 4). It does **not** rule out
  sizes near 0.13.
- P1 CONFIRMED means "an association that held three times". It is not
  a cause. It may be general frailty (P3 is there to say so). If the
  marker is alkaline phosphatase it repeats a published result on
  partly the same people.
- With 32 markers, the development lines of the markers that do not
  pass are read-outs. No list of "nearly passing" markers will be made
  from them.

**Read-outs without verdict.** For every marker: number of people,
mean and spread by wave, number clipped. For every marker: the
development line. For each kept marker: the same marker with the
inflammation composite put back into S. For the liver group: the five
development coefficients; on the control, the five coefficients
refitted there.

## 3. Null loops

The outcome of each development person (follow-up time and death from
cancer, together) is exchanged with that of another development person
of the same sex, ten-year age band and wave, 200 times (seed 37). The
markers and the other columns stay with the person. Each time the
development step is replayed for the 32 markers and for the liver
group.
- The 95th percentile of the **largest** likelihood ratio of the panel
  enters the bar of clause (a) for one marker. This keeps the
  correlations between markers.
- The 95th percentile of the likelihood ratio of the liver group enters
  the bar of its clause (a).
- Safeguard K4: some marker passes 10.00 in at most 18 of 200 loops,
  and the liver group passes 11.07 in at most 18 (the 99th percentile
  of a count at a rate of 5 %); neither percentile lies more than 3
  above its chi-square bar.

The exchange breaks the link between tobacco and the outcome inside a
loop. The loops therefore test "no link at all given sex, age and
wave", which is a little wider than "no link beyond tobacco".

## 4. Power gates (binding, computed in the run before any marker is set against a real death)

**The size: 0.20 per standard deviation. It is an assumption.** It is
the size of the strongest routine markers already seen on these people
(E9: red cell width 1.23, that is 0.21; albumin 0.80, that is 0.22;
E27 in the model S: 0.15). The question asked is: "is there a marker,
not yet tested here, as strong as the best ones already known?" The
one published size found for a new marker (alkaline phosphatase,
about 0.13) is smaller; the power at 0.13 is printed beside the gate.

**How.** On the real people, with their real follow-up and their real
marker values, outcomes are simulated from the model without markers
(fitted on development and on the control apart), times exp(size × z)
for one marker. The three clauses are then replayed. No real
association between a marker and death enters. In these worlds the
development bars are the plain 10.00 and 11.07; K4 keeps the real bars
close.
- **G1 (for P1):** each of the fourteen new markers in turn, 100
  worlds at 0.20: the planted marker must be kept in at least 80 %.
  50 worlds at 0.13 are printed, without a gate.
- **G2 (for P2):** 0.20 planted on gamma-GT alone, 60 worlds: the four
  clauses of the liver group must hold in at least 80 %.

**Read in the self-test of 2026-11-22, on simulated people of the real
sizes** (11,490 and 19,785; 569 and 466 cancer deaths; a panel of 32
correlated measures; another laboratory method in the first wave;
C-reactive protein missing in the last two waves):

| What is planted | Worlds | Result |
|---|---|---|
| 0.20 on one new marker, each in turn (**gate G1**) | 100 | the marker is kept in **91 %** |
| 0.13 on one new marker (the published size) | 50 | kept in 32 % |
| 0.20 on gamma-GT alone (**gate G2**) | 60 | the liver group is confirmed in **90 %** |
| nothing | 40 | some marker is kept in 2.5 % (1 world); the liver group is confirmed in 0 %; some marker passes on development alone in 2.5 % |
| one new marker acts in the first five years only (+1.00: a hidden tumour) | 15 | kept in 0 % |
| alcohol alone acts (+0.45), raises gamma-GT (correlation 0.55), told almost without error | 12 | the liver group is confirmed in 17 % (2 worlds) |

The first three lines come from the function that the real run uses,
applied to one simulated design (548 and 462 cancer deaths; the
simulated outcomes had 517 and 446 on average, a little under the real
569 and 466). The last three come from separate simulated worlds. In
the same self-test a whole run on a simulated world kept a planted new
marker (+0.25), did not keep a marker acting only in the first five
years although it passed development and control, and labelled a
planted frailty marker SHARED.

**The real gates are those computed in the run.** If G1 gives less
than 0.80 on the real design, P1 is UNINFORMATIVE whatever this table
says.

The numbers of worlds are small: a share of 0.9 on 100 worlds is known
to within about ±6 points, a share on 15 worlds to within ±20.

## 5. Limits stated beforehand

- **One blood sample**, on one day. A person's usual level is not
  known.
- **Death, not diagnosis.** A marker that goes with death from cancer
  may go with late detection, with survival after diagnosis, or with
  the cancer itself. The public file gives no date of diagnosis.
- **All cancers together.** The public file gives no organ. A marker
  tied to one organ is diluted.
- **Reverse causation.** A tumour not yet found can change blood tests
  (from memory, unverified, for most markers of the panel). Clause (c)
  leaves out the first five years; a slow tumour can act beyond.
- **General frailty.** E27 showed that the inflammation composite and
  red cell width go as much with other deaths as with cancer death. A
  marker that passes here is an association, possibly of general ill
  health. P3 says which, when it can.
- **Straight-line effects only.** Each marker enters by one
  coefficient. Nguyen et al. (section 0) report curved relations with
  death from all causes for most indicators. A marker harmful at both
  ends is invisible here.
- **Confounders not in the model:** body weight, diabetes, kidney and
  liver disease, medicines, income, alcohol (except in clause (d) of
  the liver group). Tobacco is in the model but imperfectly measured.
- **Alcohol** is told by the person. Clause (d) removes only what the
  answers carry. In simulated worlds where alcohol alone acts and is
  told almost without error, the liver group was still confirmed in
  2 of 12 worlds.
- **The liver score of clauses (c) and (d)** is fitted on development
  and read on all waves, development included: its sign there is
  partly known in advance. Only clause (b) is clean for the score.
- **Not untouched.** Eighteen markers were already seen, most of them
  on the control waves. Gamma-GT is tested alone by E35 today. The
  design of this test was fixed without the result of E35.
- **Choices of scale** (logarithm or not, clipping at 4) were made by
  a rule on marginal distributions. Another rule could change a result
  near the bar.
- **The gate size is an assumption**; at the published size the test
  is weak. A strict bar on 32 markers is the price of looking widely.
- The laboratory method changed between waves for several markers.
  Centring by wave removes a shift; it does not make two methods the
  same measure.
- Some causes of death and follow-up times in the public file are
  synthetic (declared in E27).
- United States, unweighted. Markers chosen after a physician's
  remark, by a language model. **No statement on prevention,
  diagnosis, screening, follow-up or treatment.**

## 6. Safeguards

- `--selftest` on simulated people only; it writes no log. It shows: a
  planted new marker recovered and kept; a marker that acts only in
  the first five years (a hidden tumour) passes development and
  control and is **not** kept; a panel with nothing planted keeps
  nothing in at least 95 % of worlds; power computed; the likelihood
  is that of `cellmodel/dual.py`; each clause reads the right people;
  the locked control is read only for markers that pass on
  development; the null percentiles enter the bars; every verdict rule
  on hand-made numbers; every stop path (K1 to K6, both gates, an
  error in the middle of the run). Every line printed in the real run
  comes from a function exercised in the self-test.
- **K1** the zero-fix flag is set; 31,275 adults and 1,035 cancer
  deaths; **11,490 and 569 in 1999–2004**; 19,785 and 466 in
  2005–2014; g = 0.088 per year and observed/expected 0.937 (E21, E23,
  E26).
- **K2** the twelve coefficients of S on cancer death, development,
  composite included, no marker added, reproduce those printed by E26,
  each within 0.0006.
- **K3** positive control, already seen: red cell distribution width
  passes clause (a) with a > 0 (E9, E27).
- **K4** section 3.
- **K5** the panel sample keeps at least 97 % of the adults and 95 %
  of the cancer deaths, in development and in the control.
- **K6** every marker is known and varies in every wave where it is
  held; C-reactive protein is known for at least 90 % in 1999–2010 and
  absent after.
- **G1, G2** section 4. A failed gate is not a failed safeguard: the
  verdict it gates reads UNINFORMATIVE.
- Order of the run: K1, K2, K5, K6, the gates, the null loops (K4),
  K3, then the markers. K1, K2, K5, K6 and the gates use no marker
  against a real death. If K3 or K4 fails, no other marker is read.
- If the run stops on an error, the lines printed so far are written
  to the log with a line saying so, and no verdict follows.
- One run, one core: about 30 minutes of processor time (the loader
  alone takes 15). The log is not edited. Tier C; literature tier L;
  the physician's remark and the owner's clarification tier X.
  Downloaded files are not redistributed.

## 7. Choices the brief left open, made here

1. **Thirty-two markers**; the left-out measures and the reason are in
   section 1. Differential counts as numbers, not percentages.
2. **C-reactive protein kept in the panel** although it is held in six
   waves only: it was named in the request. It counts in the 32 of the
   bar. It cannot count for P1.
3. **Markers seen only indirectly** (a share in E10-b, a feature of a
   tree model, a part of an index) are labelled already seen. This
   leaves fourteen new markers.
4. **The inflammation composite is out of the model**, because it is
   made of three markers of the panel. K2 still checks S with it.
5. **One panel sample** (all 31 measures known) instead of one sample
   per marker.
6. **Scale by a skewness rule; centring by wave; clipping at ±4.**
7. **Either sign on development**, the same sign after. No direction
   is registered for any marker.
8. **The null percentile is that of the largest likelihood ratio of
   the panel**, not one percentile per marker.
9. **Clause (c) on all waves together**, as in E35: on the control
   alone it would have too few late deaths.
10. **If a gate fails the locked control is not read** for what it
    gates. The brief asked for read-outs only; the development lines
    are those read-outs.
11. **The liver group is replicated by a frozen score** on the control
    (one coefficient, a sign), and by the five coefficients together
    in clauses (c) and (d).
12. **The gate size 0.20 is an assumption** (section 4); 0.13 is
    printed beside it.
13. **P3 has three states** from the labels of E27; it is a read-out.
14. **Power is computed in the run on the real design**; the self-test
    numbers are for information and are printed beside it.

## 8. Changes made by the audit (2026-11-22, before the real run)

Made by a second language-model agent. **No registered rule, bar,
seed, size, panel, scale or order was changed.** The audit set no
marker against a death, a follow-up time or a cause on the real files;
it never ran the script without `--selftest`.

**Blindness.** The three scratch scripts and the three saved outputs
of the preparer were read: two scripts use simulated people only; the
third reads laboratory files and prints counts of usable values; the
outputs are self-test outputs. Nothing on disk sets a marker against an
outcome on real data, and no real log of E37 exists. The scripts that
produced the marginal figures of section 0 were not kept; the audit
recomputed three of these figures (below) and they agree.

**Script (`biomarker_panel.py`).**

1. **One run only.** The real run now creates its log at the start
   (heading and a line "THE RUN HAS STARTED") and rewrites it at the
   end; a launch that finds the log there stops with exit code 3 and
   computes nothing. Before, a second launch overwrote the log. A run
   that is killed therefore leaves a log of two lines, and a new launch
   needs a human decision (move the log away, and say so).
2. The real run now checks, before any computation, that it was given
   one existing directory and that `results/` is beside `sim/`.
3. The read-out promised in section 2, "on the control, the five
   coefficients refitted there", was not printed (only their likelihood
   ratio was). It is printed now.
4. The printed note on gamma-GT read "E35 running"; it reads "E35
   (alone, the same day)".
5. Added to the self-test, all on simulated people or made-up tables:
   - the reader and the loader, which the self-test could not reach,
     on made-up tables in place of the files (32 markers, 8 waves, the
     second variable names of 2001–2002, C-reactive protein absent from
     the last two waves, rows in another order, a person in no file, a
     person with no follow-up), against a list of variable names
     written a second time by hand;
   - the refusal of a second launch, in a temporary folder;
   - the order of the run taken from the calls themselves, not from
     the printed lines: every call that sets a marker against an
     outcome outside the power worlds and the null loops is recorded;
     the first must be the positive control, after the gates and the
     null loops; then development for the 32; then control and
     five-year clause for the markers that pass and for no other;
   - the positive control at the development bar when the null loops
     raise it (K3 must stop the run);
   - gate G2 failed with G1 passed, in a world where the liver group
     passes on development: P2 UNINFORMATIVE, control not read for the
     group;
   - in each stop path (K2, K4, K5, K6) no marker is set against an
     outcome; after K3 only the positive control was.
6. Why. On copies of the script with fewer power worlds (2.3 minutes
   each; one check, "recorded", then fails by construction and was
   ignored), twelve mutations were tried. Caught by the earlier checks:
   the five-year clause dropped from the kept rule; 3.84 in place of
   the development bar for the list of passing markers; the control
   read for every marker; the null percentile not wired into the bar.
   **Not caught before, caught now:** the control computed for every
   marker but shown for the passing ones only; the names of ALT and AST
   exchanged in the panel; two columns exchanged in the reader; former
   and current smoker exchanged in the loader; the positive control
   read before the gates; the positive control held to 3.84; the
   control of the liver group read although G2 failed.
7. New self-test: PASS, 45 checks (39 before), 7.1 minutes of
   processor time. Every line of the earlier output is reproduced
   unchanged, except the lines of points 3 and 4; the power read
   (0.91, 0.32, 0.90) is the same. The earlier output is kept as
   `selftest_before_audit.txt`.

**The reader on the real files (headers, labels, counts, one marker at
a time; no mortality file opened).**

- In each of the 30 laboratory files the variable taken for each marker
  carries the label of that marker (for instance `LBXSATSI` "ALT",
  `LBXSASSI` "AST"); no file holds both names of a marker that has
  two; no variable is missing; no C-reactive protein file is asked for
  2011–2014.
- Medians by wave are of the expected order for every marker (for
  instance sodium 139 to 140, albumin 4.2 to 4.4, platelets 229 to
  268).
- Adults with all 31 measures, by wave: 4,091; 4,662; 4,414; 4,331;
  5,264; 5,626; 4,851; 5,262: the numbers of section 0. C-reactive
  protein is known for more than 99.9 % of them in 1999–2010.
- The scale rule of section 1, recomputed on all the values of each
  marker: the 32 scales of the script follow from it (iron 0.98 and
  platelets 0.97, just under the limit of 1; zeros only for monocytes
  and eosinophils). The counts "5,967 to 8,952 values per file" are
  found again.
- The base sample and the alcohol answers come from the same two
  functions, called in the same way, as in E35, which ran to its end
  today on the same files.

**Precisions to the text above (text left as written).**

- Section 1: the bar "10.00" is 10.0034.
- Section 1, clause (d) of the liver group: "as (c)" means the bars of
  (c). The model of (d) keeps all the intervals, the first five years
  included, and the two entry terms, as the alcohol clause of E35 does.
- Section 2, read-outs: "mean and spread by wave" are printed as the
  smallest and the largest over the waves, not wave by wave.
- Section 3: the run has one random generator, seeded with 37. The
  power worlds draw from it first, the null loops after.
- Section 6, order: K2 fits S with the inflammation composite, which is
  made of three markers of the panel, on real deaths, before the gates.
  It reproduces numbers printed by E26. No single marker is set
  against a real death before the gates and the null loops; the first
  one is the positive control (K3).
- Section 6: "every line printed in the real run comes from a function
  exercised in the self-test" was not true of the reader and the
  loader before this audit. It is still not true of the few lines of
  `main()` that check the arguments and write the log.
- The sentence "the tumour markers used in clinics (PSA, ...)" is from
  memory, unverified.
- Checked by the audit: the two abstracts of section 0 on PubMed
  (hazard ratios 1.40 and 1.81, 21,698 adults, 2003–2016; 25 of 27
  indicators), the sentence quoted from the page of `PSA_D`, and 24
  numbers of the table of section 0 against the logs of E9, E9-b,
  E10-b, E23, E25, E26 and E27. All agree. The other lines of the
  table were not checked.
- Still open: the words "Loop iteration ITERATION" at the top are a
  placeholder.
