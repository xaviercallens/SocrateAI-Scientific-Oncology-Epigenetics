# Pre-registration — E22, the growth of clones measured directly, against the growth the cell model infers

**Registered 2026-11-21, before any growth rate was computed by us on
the files below.** Loop iteration 47. Written by a language model; not
reviewed by a human.

Request from the owner: look for public data of clones or organoids
followed over time, to measure the speed of clonal growth directly.

## 0. Why, what was found, what has been seen

**Why.** In the cell model (E17, corrected in E21) the net growth of an
initiated clone, g, is never observed: it is inferred from the ages at
which people die of cancer. The values are g = 0.088 per year for death
from any cancer in a person who does not smoke (doubling time 7.8
years; about 0.110 while smoking) and g = 0.221 per year for prostate
cancer told by the men (E20, corrected). A parameter that is only
inferred can be a fitting artefact. A direct measurement of clones in
living people, even in another tissue, tells whether the inferred
value has the size of a real biological speed.

**Search (2026-11-21).** No public table was found with solid-tissue
premalignant clones, polyps or organoids followed over years in
people, measured individually: the polyp and lung-nodule follow-up
studies found do not publish individual data, and the organoid image
sets found cover days in culture, not years in a body. For blood
(clonal haematopoiesis: clones of blood stem cells carrying a mutation
also found in leukaemia), three open sources exist:

1. Fabre et al., Nature 2022, doi 10.1038/s41586-022-04785-z,
   Supplementary Table 2 (file `41586_2022_4785_MOESM5_ESM.xlsx`,
   sha256 `302e01e3…84e1ba`): the fraction of mutated reads (VAF) of
   each mutation at each visit of the SardiNIA cohort, with age and
   sex. **Primary data set.**
2. Mack, Pershad et al., Haematologica 2025 (letter), table
   `Mack_Pershad_s01.txt` of the repository `bicklab/mtp` (commit
   `9530bb5`, sha256 `e1cc15bc…f56654b9`): two measurements per clone
   in a hospital biobank (BioVU). No licence is stated in the
   repository: the table is read, cited, and not redistributed.
   **Replication data set.**
3. Robertson et al., Nature Medicine 2022, doi
   10.1038/s41591-022-01883-3 (Lothian Birth Cohorts): published
   fitness estimates only. Not computed here; cited (tier L).

**What has been seen before this registration.** Column names and
titles of the tables; while looking for the header row, three data
rows of one person in file 1 and four rows of file 2 (which include
that file's own growth column) were printed. Then design variables
only, with no growth rate computed: file 1 has 4,292 measurements,
349 people, 1,046 mutations, 2 to 5 visits per mutation (427 with 5),
ages 54.6 to 103.1, follow-up spans of about 9.5 to 14.4 years
(quartiles), 717 measurements equal to zero (not detected), VAF median
about 0.006; main genes TET2 (230), DNMT3A (201), SF3B1 (45), ASXL1
(41), PPM1D (38), TP53 (37). File 2 has 892 clones, ages 19 to 96,
intervals of 3.6 to 7.8 years (quartiles), 153 clones under 0.02 at
the first measurement, 25 at the floor value 0.001; main genes DNMT3A
(426), TET2 (237), PPM1D (53), ASXL1 (51), TP53 (37).

**What the literature already says (tier L, known before, so the
prediction is not blind to it).** Fabre et al. report about 5 % per
year for DNMT3A and TP53 clones and about twice that for the other
common genes, with a slowing in old age; Mack, Pershad et al. report
about 7 % (DNMT3A) to 25 % (splicing genes) per year. What is new
here is our own computation on the raw tables, against a band fixed
from our model before computing.

## 1. Measure

For one clone, the growth rate is the slope of ln(VAF) against age, in
years⁻¹ (the same unit as g).

- **File 1 (primary).** Least-squares slope over the visits where the
  mutation is detected (VAF > 0). Primary set: clones with at least 3
  detected visits spanning at least 5 years.
- **File 2 (replication).** ln(VAF2 / VAF1) / interval. Primary set:
  clones with VAF1 ≥ 0.02 (the usual threshold) and an interval of at
  least 1 year.

The summary is the **median** over clones, with a 95 % interval from
2,000 bootstrap resamples (of people in file 1; of clones in file 2,
which has no person identifier).

Known biases, stated before computing: requiring detection at the
start pulls the rate down (regression to the mean), requiring
detection later pulls it up; a clone near half of the cells cannot
grow in VAF (saturation); a clone in blood is not a clone in an
epithelium. Sensitivity read-outs, without verdict: at least 2
detected visits; largest VAF ≥ 0.01; growth of logit(2·VAF) instead of
ln(VAF); file 2 with all clones, and with both measurements ≥ 0.02.

## 2. Predictions

Reference: g = 0.088 per year (cell model, death from any cancer,
corrected run of E21). Band: half to twice that value, **0.044 to
0.176 per year**.

- **D1** — primary set of file 1: the median growth rate lies in the
  band. CONFIRMED if the median is inside 0.044–0.176; REFUTED
  otherwise.
- **D2** — primary set of file 2: same criterion.
- **D3** — *the single g is a simplification.* The model has one g for
  all clones; we predict that clones differ by gene. CONFIRMED if the
  Kruskal–Wallis test across genes with at least 20 clones in the
  primary set of file 1 gives p < 0.01.
- **D4** — *g does not change with age* (assumption of the model).
  Slope of the growth rate on the age at the first detected visit, per
  ten years, primary set of file 1, bootstrap by person. CONFIRMED if
  the 95 % interval contains 0; REFUTED otherwise (the direction is
  then reported). The same slope is printed for file 2, without
  verdict.

Read-outs without verdict: median by gene (genes with at least 20
clones); share of clones that shrink; share of clones growing faster
than 0.221 per year (the prostate value); median by sex in file 1;
doubling time implied by each median.

Not testable here, and said so: the effect of tobacco on clonal growth
(×1.25 in the model) — neither file gives smoking.

## 3. Safeguards

- `--selftest` on simulated clones with a planted rate, a detection
  limit, counting noise, a planted difference between genes and no
  planted age slope; **every line printed by the real run is produced
  by a function exercised in the self-test** (rule adopted after E17
  and E19).
- K1: the file checksums match those above. K2: on file 2, our rate
  transformed to the compound form, exp(rate) − 1, reproduces the
  file's own growth column (median absolute difference under 0.005).
- One run. The log is not edited. No clinical statement: a growth rate
  of blood clones in cohorts says nothing about a person.
- Tier: C (computed on published data), with the cited literature in
  tier L.
