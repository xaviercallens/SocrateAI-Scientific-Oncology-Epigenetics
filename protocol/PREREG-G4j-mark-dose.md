# Pre-registration — G4j, does recovery follow the amount of mark?

**Registered 2026-11-20, before any computation relating a graded measure
of H3K36me3 to recovery, and before any look at day 42 by histone mark.**
Loop iteration 22. Written by a language model; not reviewed by a human.

Object: `program/MODEL-H.md`. In model H the mark enters as a level
`s` in [0, 1], and the return to the methylated state is faster when `s`
is larger. G4h and G4i only used a yes/no reading (probe inside a called
peak or not). This file registers a graded reading.

## 0. What has already been seen

- G4h, G4i: probes inside a called H3K36me3 peak recover more (wild-type
  HCT116 of GSE51810 at day 68: median R 0.98 inside, 0.54 outside;
  GSE57342 at day 21, HCT116 and Caco-2, AUC ≥ 0.60 each with its own
  map). **Any contrast "inside a peak against outside" is therefore not
  new.**
- G4i: in the DNMT3B-deficient series the inside/outside contrast is
  smaller (AUC 0.63 against 0.87).
- Not seen: recovery among the probes that are **outside** every called
  peak, sorted by how much mark lies around them; recovery among the
  probes inside a peak, sorted in the same way; day 42 by mark in any
  series.
- The peak files themselves have been opened (format, number of lines:
  72,467 and 97,868 for HCT116, 39,152 for Caco-2; peaks a few hundred
  bases wide). No relation to methylation was computed.

## 1. Definitions

- Probes: design I, with a position (as G4h, G4i).
- Peaks: the merged union of the files of G4h (HCT116: ENCFF108HPY,
  ENCFF506OSH; Caco-2: ENCFF190DNT).
- **Dose** `c` of a probe: the fraction of the 5,000 bases centred on the
  probe (position ± 2,500) covered by the merged peaks. `c` is in [0, 1].
- IN: the probe is inside a peak (as before). NEAR: not IN and `c` > 0.
  FAR: `c` = 0.
- GSE51810, three series, columns as in G4i plus day 42: wild type SAMPLE
  1 (control), 2 (day 5), 5 (day 42), 7 (day 68); "1KO" 8, 9, 12, 14;
  "3BKO" 15, 16, 20, 22. Detection p ≤ 0.01 in the four columns.
  Eligible: β(control) ≥ 0.8 and β(day 5) ≤ β(control) − 0.3.
  **R42** = (β(day 42) − β(day 5)) / (β(control) − β(day 5)). Day 42 is
  the primary outcome because day 68 is saturated inside the mark in the
  wild type (median 0.98). R68 is reported beside it.
- GSE57342 (another laboratory, azacitidine), HCT116 and Caco-2, columns
  and eligibility of G4h (mock ≥ 0.8, day 3 ≤ mock − 0.2), R21.
- AUC(A against B) = probability that R of a probe of A exceeds R of a
  probe of B. ρ = Spearman rank correlation. Intervals: 1,000 chromosome
  bootstraps, seed 2026.
- Gene-body probes: annotation "Body" and none of TSS200, TSS1500, 5'UTR,
  1stExon (as G4h).

## 2. Predictions

- S1 (not independent, positive control): wild type, all eligible probes,
  ρ(c, R42) ≥ 0.10, lower bound > 0.
- S2 (**new**, beyond the peak calls): wild type, eligible probes that are
  not IN: AUC(NEAR against FAR) of R42 ≥ 0.55, lower bound > 0.5.
- S3 (**new**, graded inside): wild type, eligible IN probes:
  ρ(c, R42) > 0, lower bound > 0.
- S4 (reader): on the probes eligible in wild type and in "3BKO" and not
  IN, AUC(NEAR against FAR) of R42 is larger in wild type than in "3BKO",
  lower bound of the difference > 0.
- S5 (specificity): the same with "1KO" in place of wild type.
- S6 (another laboratory): GSE57342, HCT116, eligible probes not IN:
  AUC(NEAR against FAR) of R21 ≥ 0.55, lower bound > 0.5.
- S7 (another line, its own map): the same for Caco-2 with the Caco-2 map.
- S8 (not merely "gene body"): S2 restricted to gene-body probes:
  AUC > 0.5 with lower bound > 0.5.

S2 is the main prediction. If the yes/no effect of G4h came only from
what makes a region a called peak, NEAR and FAR probes would recover
alike.

Descriptive, tier X, no prediction: median R42 and R68 in five dose
classes (c = 0; 0–0.1; 0.1–0.25; 0.25–0.5; above 0.5) for the three
series; S2 with a window of ± 1,000 and ± 5,000 bases.

## 3. Controls

- Coordinates, as G4h.
- Peaks moved by 1,000,000 bases: for the wild type, AUC(NEAR against FAR)
  between 0.45 and 0.55 and |ρ(c, R42)| ≤ 0.05 on all eligible probes.
- Sizes: at least 200 eligible NEAR probes in each set used by S2, S4,
  S5, S6, S7, S8. A prediction whose set is too small is reported
  UNINFORMATIVE alone; the others stand.
- Stated weakness, unchanged: one culture per series in GSE51810.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| A coordinate or shift control fails | UNINFORMATIVE |
| S2 and S6 confirmed | recovery follows the mark beyond the called peaks, in two laboratories |
| S2 confirmed, S6 refuted | seen in one culture only; not reproduced |
| S2 refuted | the association is confined to called peaks; the graded reading of `s` is not supported |

S1, S3, S4, S5, S7, S8 are reported each on its own. S4 refuted with S2
confirmed would mean that the graded effect does not need the reader:
against model H's reading.

One run of `sim/mark_dose.py`. No change after seeing the output; any
change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- Not causal: no experiment here changes the mark. Dose is a property of
  the neighbourhood, and neighbourhoods differ in many ways (transcription,
  replication timing, CpG density). S8 removes one of them only.
- The dose is built from called peaks, not from the sequencing signal; it
  is a coarse measure.
- The maps are of untreated cells.
- Model H predicts a threshold in `s`; arrays average over cells, so a
  smooth curve here neither supports nor contradicts a threshold.
- Nothing about a drug, a dose of drug, or a patient.

Kill criterion: four hours.
