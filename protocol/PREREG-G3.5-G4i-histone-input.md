# Pre-registration — G3.5 and G4i, the model with a histone mark as input

**Registered 2026-11-20, before any computation on model H and before any
look at the knockout series by histone mark.** Loop iteration 21. Written
by a language model; not reviewed by a human.

Object: `program/MODEL-H.md` (committed with this file). Screen:
`results/g3_5_histone_input_screen.md`.

## 0. What has already been seen (it bears on the data part)

- G4h, wild-type HCT116: returning probes are in H3K36me3 (23.3 %), lagging
  probes are not (0.1 %). The wild-type series of GSE51810 defined those
  sets. **Any wild-type result below is therefore not independent.**
- G4f, exploratory log (`results/which_sites_stay_explore_log.txt`), the
  two other series of GSE51810, by frozen set only, never by histone mark:
  series "1KO" median recovery at day 68 of BACK sites 1.038, of all sites
  0.555; series "3BKO" BACK 0.632, all 0.404. So we already know that the
  returning sites return less in "3BKO".
- The abstract of the source paper (Yang et al. 2014) states that
  remethylation of gene bodies requires DNMT3B.

Given these, D2 below is expected to hold. Its confirmation would be a
reproduction through the H3K36me3 map. Its refutation would be informative.

## 1. Part G3.5 — mathematics of model H at the witness

Constants W of `data/witness.json`, with `k1 → k1 + σ`, σ ≥ 0 (σ = e·s).
Range studied: 0 ≤ σ ≤ 100,000.

### Predictions

- M1. There is exactly one σ* > 0 at which the number of steady states in
  the open simplex changes: three for 0 ≤ σ < σ*, one for σ > σ*.
- M2. The steady state above σ* has m > u (methylated). In words: with
  enough mark, the unmethylated memory state does not exist.
- M3. σ* is small against the basal rate: σ* < 0.2·k1 (= 1048.6).
- M4 (dynamics, floating point). Start from the fully unmethylated state
  u = 1, m = 0. For σ > σ* let T(σ) be the first time at which m reaches
  half of its steady value. Then T grows without bound as σ decreases to
  σ*, with the square-root law of a fold: the slope of log T against
  log(σ − σ*), fitted on ten values with (σ − σ*)/σ* log-spaced from 1e-4
  to 1e-2, lies between −0.6 and −0.4.
- M5 (sensitivity variant of `MODEL-H.md`, mark also on h → m): M1 and M2
  hold again, with a threshold not larger than σ*.

M4 is the model's reading of a fact already observed (G4e: at day 68 the
lagging sites are still rising, there is no plateau). It is a
**postdiction** and will be labelled so wherever it is reported.

### Method

Exact part, `sim/histone_input.py`, same construction as
`sim/threshold.py` (elimination of m, discriminant in σ, Sturm counting,
exact count of steady states and signs of trace and determinant at one
rational sample per interval). The prose lemma of PREREG-G3.4 §3 carries
over with θ fixed at 1 and k1 + σ > 0. Independent part: floating-point
count by `steady_states` of `sim/region_check.py` on 400 values of σ,
log-spaced in [1, 100,000], plus σ = 0. M4: `scipy.integrate.solve_ivp`,
method Radau, rtol 1e-10, atol 1e-12; halving both tolerances must change
the fitted slope by less than 0.01. No validated enclosure: M4 is a fast
solver result and is reported as such.

Tier A, `lean/MethylationHistone.lean`, strict gate, both environments:
**for every σ ≥ σ0, two steady states with u > 0 coincide**, where σ0 is a
rational number chosen after the exact computation, as close to σ* as a
sign pattern of the eliminated quartic allows (a coefficient sequence with
one sign change). Choosing σ0 after computing is declared here, not a
deviation. If no such pattern exists on a half-line, this is reported as
not obtained. Three hours.

### Controls

- At σ = 0 the exact count is 3 with u = 1/2, 3/10, 1/10.
- Negative: with a = d = 0 (uniqueness proved, A-005), count 1 on every
  interval of σ.
- Agreement of exact and floating-point counts away from the threshold
  (0.1 % relative); with the threshold shifted by 5 % the test must fail.

### Verdict

| Outcome | Verdict |
|---|---|
| A control behaves wrongly | UNINFORMATIVE |
| Exact and floating-point counts disagree | REFUTED as a computation |
| Controls pass, counts agree | ESTABLISHED at tier C; M1–M5 each confirmed or refuted |
| Lean statement clean in both environments | that statement at tier A |

## 2. Part G4i — the reader knocked out (GSE51810, series 3)

Model H reads "site in H3K36me3" as σ > 0 and "DNMT3B absent" as e = 0. It
therefore predicts that **the advantage of the mark disappears, or
shrinks, when the reader is absent**, and not when another
methyltransferase is impaired.

### Data and definitions

- GSE51810, three series, columns as used in G4f and not re-examined:
  wild type SAMPLE 1 (control), 2 (day 5), 5 (day 42), 7 (day 68); "1KO"
  SAMPLE 8, 9, 12, 14; "3BKO" SAMPLE 15, 16, 20, 22. The labels and the
  days are our reading of the GEO record; the exact nature of the two
  lines is to be read in the paper by a human.
- Design I probes only (as in G4h), with a position, detection p ≤ 0.01 in
  the four columns of the series.
- Eligible in a series: β(control) ≥ 0.8 and β(day 5) ≤ β(control) − 0.3
  in that series. R = (β(day 68) − β(day 5)) / (β(control) − β(day 5)).
- Mark: inside a replicated H3K36me3 peak of untreated wild-type HCT116
  (ENCODE files ENCFF108HPY, ENCFF506OSH, as in G4h). The map is of the
  wild type; no map of the knockout lines is used.
- AUC(series) = probability that R of an eligible probe inside the mark
  exceeds R of an eligible probe outside. Intervals: 1,000 chromosome
  bootstraps, seed 2026.
- Common set for a comparison of two series: probes eligible in both.

### Predictions

- D1 (not independent, positive control of the pipeline): wild type,
  AUC ≥ 0.60.
- D2: on the probes eligible in wild type and in "3BKO",
  AUC(wild type) − AUC(3BKO) > 0 with the 95 % interval above 0.
- D3 (specificity): on the probes eligible in "1KO" and in "3BKO",
  AUC(1KO) − AUC(3BKO) > 0 with the interval above 0.
- D4 (same question without ranks): on the wild-type/3BKO common set,
  median over probes of R(wild type) − R(3BKO) is larger inside the mark
  than outside by at least 0.10, interval of the difference above 0.
- D5 (the strong form, expected to fail): in "3BKO", AUC ≤ 0.55, that is
  the advantage is gone and not merely smaller. DNMT3A also reads
  methylated H3K36, so a remaining advantage would not be surprising.

### Controls

- Coordinates: as in G4h (H3K4me3 at TSS200 at least three times the gene
  body; H3K36me3 higher in gene body than at TSS200).
- Peaks moved by 1,000,000 bases: wild-type AUC between 0.45 and 0.55.
- Size: at least 200 eligible probes inside the mark in each series and in
  each common set.
- Shuffled series labels cannot be done with one sample per series; this
  absence is a stated weakness: **there is one culture per series, no
  replicate**, so a difference between series is a difference between two
  cultures, of which the genotype is one difference among others.

### Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| D2 and D3 confirmed | the mark's advantage depends on the reader, in these three cultures; model H not refuted |
| D2 confirmed, D3 refuted | the advantage shrinks in both impaired lines: not specific to the reader |
| D2 refuted | model H's reading of the mark is REFUTED for these data |

D1, D4, D5 are reported each on its own.

One run of `sim/histone_reader_ko.py`. No change after seeing the output;
any change goes to `protocol/AMENDMENTS.md` with its direction.

## 3. What a pass would not mean

- Three cultures, no replicate, one laboratory, one cell line.
- A reproduction of a result stated in the source paper, seen through a
  histone map; not a discovery.
- An association with a map of untreated wild-type cells; no experiment
  here removes the mark.
- A model that was extended after seeing G4h and then agrees with G4h has
  shown nothing by that agreement.
- No statement about hypomethylating agents, doses, or patients.

Kill criterion: six hours of work in total.
