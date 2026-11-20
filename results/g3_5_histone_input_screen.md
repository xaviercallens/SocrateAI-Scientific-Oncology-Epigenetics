# G3.5 — prior-art screen before extending the model with a histone mark

**2026-11-20.** Written by a language model from PubMed records (titles and
abstracts only, no full text read); not reviewed by a human. Tier L for the
citations, tier X for the judgement drawn from them.

## 1. Question

G4h (C-015) found that probes inside H3K36me3 recover their methylation and
that lagging probes are almost never inside it. The model of
`program/MODEL.md` has no histone mark. Before adding one:

- (a) is the biological mechanism published, and in which direction does it
  act?
- (b) does a mathematical model of DNA methylation coupled to histone marks
  already exist, with its bistability analysed?

## 2. Queries (PubMed, 2026-11-20)

1. `(mathematical model OR kinetic model OR stochastic model) AND DNA
   methylation AND (H3K36me3 OR H3K4me3 OR histone modification) AND
   (bistab* OR feedback OR crosstalk)` — 53 records, first 25 looked at.
2. `(Del Vecchio D[Author] OR Bruno S[Author]) AND chromatin modification
   circuit AND DNA methylation` — 4 records.
3. Title searches for the two mechanism papers below.
4. One semantic search (Consensus) for a model coupling methylation
   dynamics to H3K36me3 recruitment of DNMT3B: 3 records, none a model of
   that coupling.

## 3. What the records say

**(a) Mechanism — published, and it is an input, not a loop.**

- Baubec et al. 2015, *Nature* 520:243–7, doi 10.1038/nature14176
  (PubMed 25607372). Abstract: selective binding of DNMT3B to the bodies of
  transcribed genes, leading to their preferential methylation; this
  targeting "requires SETD2-mediated methylation of lysine 36 on histone H3
  and a functional PWWP domain of DNMT3B". Mouse stem cells.
- Neri et al. 2017, *Nature* 543:72–77, doi 10.1038/nature21373
  (PubMed 28225755). Abstract: Dnmt3b function "dependent on its enzymatic
  activity and recruitment to the gene body by H3K36me3"; the chain is
  elongating RNA polymerase II → SetD2 → H3K36me3 → Dnmt3b → DNA
  methylation. Mouse embryonic stem cells.
- Cho et al. 2025, *Science Advances* (seen through Consensus, no DOI
  retrieved): a histone H3 peptide carrying K36me3 moves DNMT3B from an
  auto-inhibited to an active conformation.
- Yang et al. 2014, *Cancer Cell*, doi 10.1016/j.ccr.2014.07.028
  (PubMed 25263941) — **the source of our time course GSE51810.** Abstract:
  after 5-aza-2'-deoxycytidine, "restoration of high levels of expression
  requires remethylation by DNMT3B" of gene bodies.

In all of these the mark is set by transcription and read by the enzyme.
None of the abstracts states that DNA methylation in turn sets H3K36me3.
On this reading the mark is an **input** to the methylation system, not
one arm of a feedback loop.

**(b) Models with a real loop between histone marks and DNA methylation —
published.**

- Bruno, Williams, Del Vecchio 2022, *PLoS Comput Biol* 18:e1009961,
  doi 10.1371/journal.pcbi.1009961 (PubMed 35385468): a circuit "among
  histones and DNA modifications"; bistability and hysteresis from
  time-scale separation; cross-catalysis between repressive histone
  modifications and DNA methylation.
- Bruno, Schlaeger, Del Vecchio 2024, *NPJ Syst Biol Appl* 10:3,
  doi 10.1038/s41540-023-00326-0 (PubMed 38184707): the same circuit in a
  gene network, with recruitment of DNA methylation by H3K9me3.
- Briffa, Menon et al. 2024, *Annu Rev Plant Biol*,
  doi 10.1146/annurev-arplant-070523-041445 (PubMed 38424070): review of
  computational models of epigenetic memory, including DNA methylation and
  histone modifications.

No record was found of a model in which H3K36me3 enters a three-state
collaborative CpG model. That absence is the result of four queries, not a
proof of absence.

## 4. Decision

1. **A loop between a histone mark and DNA methylation is not added.** The
   loop that the literature supports (repressive marks and DNA methylation
   catalysing each other, opposed by activating marks) is the published
   circuit of Bruno et al. 2022, with its bistability analysed. By the rule
   of G1 (`program/GOAL.md`: "if a rigorous treatment exists, withdraw and
   cite it") we cite it and do not rebuild it.
2. **What is added is what G4h asked for: H3K36me3 as an input** that
   raises the de novo methylation rate (`program/MODEL-H.md`). This is the
   owner's request ("a histone-mark feedback") narrowed to what the
   records support; the narrowing is ours and is reported as such.
3. Mathematically the extension is the old model with one rate shifted.
   It is a one-parameter family of a model already studied here, not a new
   class of model. No novelty is claimed for it.
4. One consequence of the model can be tested on data not yet looked at in
   this way: the DNMT3B-deficient series of GSE51810. The source paper
   already reports that gene-body remethylation requires DNMT3B, so a
   confirmation would be a **reproduction** through the H3K36me3 map, not a
   discovery.

## 5. Owed

A human reading of Baubec 2015, Neri 2017 and Bruno 2022 (full texts), and
of the methods of Yang 2014 for the exact nature of the two knockout lines.
