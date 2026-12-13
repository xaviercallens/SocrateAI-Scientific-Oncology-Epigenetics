# First score of CellGemma against observed data: K562 essential screen

Committed alone, 2026-12-05 about 19:35 UTC, before any model call of this
experiment. Written by a language model (Claude) on the owner's instruction
(« continue pendant la nuit tu as la GPU ... va plus loin »). Not human-checked.
Research only.

## What it measures, and what it cannot
CellGemma's predictions for knockdowns of the Replogle 2022 K562 essential screen
(figshare+ 10.25452/figshare.plus.20029387.v1), scored with Pearson delta by
`sim/score_pearson_delta.py` (observed delta = log1p of the normalised bulk minus
non-targeting; predicted delta from control cell 0 with the mean shift, as the
model card defines it). The card reports, for "Nadig/Replogle K562, unseen
perturbation", 0.45 against 0.34, but does not publish its held-out list. **These
knockdowns were probably in CellGemma's training. A high score shows fidelity on
this host, not generalisation.** Bulk averaging, gene space and perturbation list
differ from the card's, so its numbers are not reproduced here.

## Plan, fixed before any call
- Population: targets of the essential screen that have a knowledge-graph
  sentence (1,997), minus KLF1, TAL1, GATA1 and OR1A1 (their observed values have
  been seen in this session). Ordered by `hash_order(..., "obs-k562-essential-v1")`;
  the first 150, listed below. Data read from an npz export of the h5ad
  (`sim/replogle_bulk_npz.py`, the h5ad's sha256 stored inside).
- One draw each: 16-bit, temperature 0.7, 700 new tokens, control cell 0,
  seed `row_seed(row_id, 0, base=20261206)`, prompt "Gene knockdown: <sentence>",
  as the version-3 known-answer rows.
- Rows run in list order. **Whatever prefix completes is analysed**; the hash
  order makes the prefix a random sample. Out-of-memory rows are listed, not scored.
- GPU operation as version 3 with amendments 1-2: shared lease, refusal if
  another compute process holds the GPU, cap 12,900 MiB, floor 1,000 MiB, a breach
  stops the run with no resume. No new row after 03:30 UTC, hard stop 03:50 UTC.
  The floor suspension rests on the owner's message above; HiveMind's
  llama-server is down (stopped by another session's user) and is left so.

## Scoring, fixed before any call
- **Primary**: model = the first 250 distinct genes of the answer (as version 3).
  Statistic: mean over knockdowns of r(model) minus r(rival), with a 95 %
  percentile bootstrap over knockdowns (10,000 draws, seed 0), r = Pearson delta
  over all shared genes.
- Rivals, all on the same control cell and the same genes:
  1. mean shift (the card's baseline);
  2. **wrong knockdown**: the model's answer for knockdown j scored against the
     truth of knockdown i, averaged over j != i. This is the specificity test: it
     catches a generic "essential knockdown" signature;
  3. **prompt echo**: an answer listing the genes of the prompt's own
     knowledge-graph sentence, in order of first mention, all called down,
     passed through the same decoder;
  4. leave-one-out mean of the observed deltas of the whole screen (a rival
     that has seen real data; expected to be strong).
- Secondary: the full 700-token answer instead of 250 genes.
- **Every comparison is reported, not a gate.** No pass/fail threshold is set
  here; thresholds are the owner's.

## The 150 knockdowns, in run order
NDUFA6, MRPL39, GTF3C4, OGT, PRIM1, UBE2Z, THOC2, MED6, ISCU, WDR26, COX6C, SNIP1, MAD2L1, DNMT1, CDT1, MYO1H, RAD21, PSMC3, TAF1C, TEN1, RPS7, SNAPC2, ERCC3, SCAF1, NAA38, MRPS22, EXOSC8, FEN1, KRR1, UTP6, VPS29, UBQLN4, MIS18A, HNRNPM, SMARCE1, RRP1, ANAPC13, SFSWAP, SON, BRF2, GOLT1B, EP400, MSRB1, MVK, EMC1, SMG5, MRPL3, SUGT1, WNK1, NUDCD3, AIFM1, BYSL, POLR1A, SMARCB1, SEH1L, RSRC2, ANAPC1, FAF2, TSEN34, LRRC37B, GTF2A1, RPL24, WDR74, SRSF3, RPE, DDX10, TPRKB, CPSF3, DCTN3, HMGN2, WDR7, POLR2H, PSMB1, BANP, ATP6V0C, WDR18, KIF18A, PNISR, RPL21, COPS8, UBE2D3, CHAF1B, TSR1, DCTN2, CDK1, POT1, EIF3B, SSX4, DTYMK, MRPL41, TTC1, CWC15, DLD, GRPEL1, LONP1, CDC40, NUP88, BRD8, RPS13, ALG1, FAM133B, NPLOC4, YBX1, MRPS27, LSM10, GTF3C1, NAPA, NAA20, HGS, TAMM41, SRP19, TOMM40, PSME2, URB1, TIMM9, FBLIM1, GET1, PHAX, GNB1L, GLMN, SMC6, SAP130, ZNF335, MRPS16, MKRN1, MRPS25, MRPL44, MARS2, DCUN1D5, HUWE1, FRG2, U2SURP, INTS2, SSBP1, FTSJ3, LST1, LTB4R2, NRDE2, UBA2, PLK1, PPWD1, MRPL53, TRAPPC4, CEP152, PRIM2, EIF4A3, DOLK, NOC2L, WDR75, CLCC1
