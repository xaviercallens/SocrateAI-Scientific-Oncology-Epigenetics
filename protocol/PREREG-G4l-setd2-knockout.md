# Pre-registration — G4l, remove the mark, keep the transcription

**Registered 2026-11-21, before any computation on the data named below.**
Loop iteration 24. Written by a language model; not reviewed by a human.

## 0. Why

G4k (C-019) could not separate two readings: (a) H3K36me3 drives the
recovery of methylation (model H, `program/MODEL-H.md`); (b) transcription
helps by another route. Only removing the mark while the gene is still
transcribed can separate them. SETD2 is the only enzyme that lays
H3K36me3. A public experiment does this.

## 1. The experiment (Li et al. 2023, *Cell Reports* 42:112016, doi
10.1016/j.celrep.2023.112016, PubMed 36662621; GEO superseries GSE198674)

Kidney cancer line 786-O, empty-vector control (EV) and CRISPR SETD2
knockout (KO, a single-cell clone; H3K36me3 loss shown by Western blot in
the paper). One 24-hour pulse of decitabine 300 nM (methods, as read by the
AI). Same laboratory, same cultures:

- Methylation, EPIC array, GSE198673, series matrix (beta values, noob,
  by the authors): EV day 0, 5, 15, 39 (GSM5954852–55); KO day 0, 5, 15,
  39 (GSM5954856–59). **One sample per time point, no replicate.**
- H3K36me3 broad peaks, day 0, two replicates per line (GSE198670:
  GSM5954784, GSM5954790 EV; GSM5954787, GSM5954793 KO). hg38.
- Total RNA-seq CPM bedgraphs, day 0, two replicates per line (GSM5954820,
  GSM5954824 EV; GSM5954828, GSM5954832 KO). hg38, the two strands
  interleaved, minus strand negative.
- Probe coordinates: EPIC hg38 manifest of the Zhou laboratory
  (InfiniumAnnotationV1). Genes: GENCODE v29 basic.

## 2. What has already been seen

- The paper's text (read by the AI in parts, by keyword search, not in
  full): methylation "slowly recovered over time" in both lines;
  "SETD2-KO cells showed higher global and gene body DNA methylation
  levels than SETD2-EV cells across all DAC treatment timepoints"; DAC
  treatment is "coupled with the loss of H3K36me3 in gene bodies ...
  regardless of SETD2 status". So the absolute level of gene-body
  methylation is higher in KO. **Our measure is different**: the fraction
  of its own loss that each probe has recovered, compared between regions.
  The paper's statement does not predict it either way, as far as the AI
  can tell.
- File formats only: number of peaks (EV 69,652 and 64,366; KO 56,144 and
  53,316: MACS2 still calls many regions in the KO, so control L1 below is
  not a formality); first lines of the bedgraphs and of the matrix; sample
  titles. No beta value, no peak position, no CPM was related to anything.

## 3. Definitions

- Probes: EPIC, both designs, mapped (CpG_chrm, CpG_beg not missing),
  autosomes and X. **Gene-body probes**: inside exactly one GENCODE
  protein-coding gene, at least 2,000 bases downstream of its start, and
  not within 2,000 bases of the start of any gene.
- Eligible in a line: no missing beta at the four days, β(day 0) ≥ 0.8,
  β(day 5) ≤ β(day 0) − 0.3. **Rule fixed now**: if either line has fewer
  than 2,000 eligible gene-body probes, the drop required becomes 0.2 for
  both lines. R39 = (β39 − β5)/(β0 − β5), primary; R15 likewise, reported.
- Mark map: union of the two EV day-0 replicates. Dose c = share of
  position ± 2,500 bases covered. MARK: c > 0; FAR: c = 0.
- Transcription T of a probe in a line: mean over the two replicates of
  that line of (sum over both strands of |CPM| × bases) / 5,001 over
  position ± 2,500. log2(1 + T).
- Stratified AUC: as G4k (pairs within strata; strata with fewer than 20
  in either group left out and counted). Strata always cross design
  (I, II).
- Intervals: 1,000 chromosome bootstraps, seed 2026.
- **Common set**: gene-body probes eligible in both lines. Q2–Q4 are
  computed on it.

## 4. Predictions (model H: the mark does the work)

- Q1 (positive control in a new line and laboratory): EV, AUC of MARK
  against FAR for R39 within ten classes of EV transcription × design,
  ≥ 0.55, lower bound > 0.5.
- Q2 (the mark's place loses its advantage without the writer): on the
  common set, the quantity of Q1 (EV map, EV transcription classes) is
  larger for EV's R39 than for KO's R39; difference > 0, lower bound > 0.
- Q3 (**decisive**): on the common set, AUC of HIGH against LOW
  transcription (own line's T, split at its median on the common set)
  within the five dose classes of G4j (EV map) × design. Model H: larger
  in EV than in KO; difference > 0, lower bound > 0. Reading (b) predicts
  no drop.
- Q4 (strong form): in KO, the quantity of Q3 ≤ 0.55.

## 5. Controls

- L1 the mark is gone: share of gene-body probes inside a KO day-0 peak
  (union of replicates) ≤ half the share inside an EV peak.
- L2 transcription persists: Spearman of EV T with KO T over gene-body
  probes ≥ 0.7.
- L3 RNA replicates: Spearman ≥ 0.9 within each line, over gene-body
  probes.
- L4 the mark follows transcription in EV: MARK share in the top third of
  EV T at least twice that in the bottom third.
- L5 size: at least 2,000 eligible gene-body probes per line after the
  rule of §3, and at least 200 MARK and 200 FAR probes in the common set.
- L6 peaks moved by 1,000,000 bases: the quantity of Q1 between 0.45 and
  0.55.

## 6. Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| Q2 and Q3 confirmed | without SETD2 the advantage of marked and of transcribed gene bodies both fall: supports the mark reading (model H) |
| Q2 confirmed, Q3 refuted | the advantage of transcription survives the loss of the mark: supports a route other than H3K36me3 |
| Q2 refuted | recovery in marked regions does not depend on SETD2: against model H |

Q1 and Q4 are reported each on their own.

One run of `sim/setd2_knockout.py`. No change after seeing the output; any
change goes to `protocol/AMENDMENTS.md` with its direction.

## 7. What a pass would not mean

- One culture per line and per day, no replicate; one clone; a kidney
  line, not the colon line of G4e–G4k.
- SETD2 has other roles (splicing, repair, PRC2); the KO is not a pure
  removal of the mark.
- The paper reports H3K36me3 lost in gene bodies after DAC in both lines;
  the day-0 map of EV may not describe the mark during recovery.
- Beta values normalised by the authors; we do not re-normalise.
- Nothing about a drug's effect in patients, nor about kidney cancer care.

Kill criterion: five hours.
