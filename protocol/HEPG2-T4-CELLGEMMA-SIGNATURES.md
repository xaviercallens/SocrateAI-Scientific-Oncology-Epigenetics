# Pre-registration: CellGemma on a liver cell line (HepG2), accuracy and signatures

Written 2026-12-07 by a language model (Claude), before any HepG2 output of the model. Not human-checked.
Research only. The owner asked for « des signatures CellGemma recalculées pour des cellules du foie ».

## Why
Loops 1 and 2 of the OrgaCell bridge used K562 (leukaemia) signatures on liver-metastasis tissue and found no
transfer. This run produces CellGemma signatures for a liver line, with the model's `hepg2` decoder, and checks
them against measured HepG2 knockdown effects before they are used on tissue.

## Inputs, all fixed before the run
- **Model:** `google/cellgemma-e4b` at commit `6212145e`, 16-bit, memory cap 12,900 MiB, temperature 0.7,
  700 new tokens, first 250 distinct genes: the settings of the confirmatory and replication runs.
- **Knockdowns:** the 152 symbols of `signatures_3lines_v1.npz` (sha256 `7fffcb3c…`), in file order.
  - They are the confirmatory run's 180 K562 knockdowns that also have at least 25 cells in the HepG2 and
    Jurkat screens of Nadig 2025.
  - Built by `sim/perturb_signatures.py`; no model output and no spatial data entered the choice.
- **Control cell:** micro-pseudobulk 0 of `hepg2_controls_v1.json` (sha256 `5d6cf8fd…`), built by
  `sim/hepg2_controls.py`.
  - It is the sum of 3 non-targeting HepG2 cells of gem group 11, from the raw matrix of GEO GSE264667
    (sample `hepg2_1`), over the decoder's 18,238 genes, scaled to 12,142, log1p.
  - The model ships no HepG2 control. This one approximates the published recipe: nearest-neighbour triplets
    in 50-PC space, not balanced k-means. 439 renamed genes are matched through Ensembl ids; 7 stay at zero.
- **Measured effects:** Nadig 2025 HepG2, scPerturb copy (Zenodo 13350497, CC BY 4.0), pooled per knockdown
  in `nadig_hepg2_pool.npz` (sha256 `6f8b256f…`); 8,651 genes scored; "anchored" normalisation, as for K562.
- **Decodes:** 3 per knockdown (decodes 0, 1, 2), seeds from base 20261210, knockdown-major order. 456 rows,
  about 110 s each, about 14 hours.

## Preflight, done before this file was written (no model output)
`python3 -I -B sim/t4_cellgemma_hepg2.py --preflight`, on the 152 knockdowns:
- mean shift (the model's shipped `mean_delta_global`, applied to the control cell): mean r = 0.330;
- leave-one-out mean of the measured effects of the other 2,392 knockdowns: mean r = 0.345;
- leave-one-out minus mean shift: +0.0147, 95 % CI [+0.0105, +0.0187].

Power, from outside this data: in K562 the gain of a 3-decode average over the mean shift was +0.0108 (180
knockdowns) and +0.0089 (64 fresh knockdowns), with a spread between knockdowns of about 0.022. With 152
knockdowns and the same spread, a true gain of +0.005 or more is detected with power of about 0.80. The spread
in HepG2 is not known; this is an assumption.

## Verdict, by the owner's threshold (unchanged)
- **PASS** if the 95 % paired bootstrap CI (10,000 draws, seed 0) of *model minus mean shift* is above 0.
  The model is the average of the 3 decodes. The metric is the Pearson correlation between predicted and
  measured change, per knockdown.
- **FAIL** otherwise. **NOT_EVALUABLE** under 40 complete knockdowns.
- Reported first, whatever the verdict: model minus the leave-one-out measured mean, then model minus the
  wrong-knockdown assignment. Then the gain by number of decodes (1, 2, 3).
- Expected: PASS on the owner's threshold is plausible; beating the leave-one-out mean needs +0.0147 and is
  not expected (the K562 runs stayed below it).

## Second output: signatures
- The 3-decode mean predicted change on the 6,449 shared genes is stored for every fully decoded knockdown
  (`hepg2_cellgemma_signatures.npz`), whatever the verdict.
- These become the source `hepg2_cellgemma` of the tissue-matched test. If the verdict is FAIL or
  NOT_EVALUABLE, that source is still run but labelled as not validated.

## Labels and limits
- MODEL PREDICTION. The HepG2 screen of Nadig 2025 was very probably in the model's training data, except its
  held-out knockdowns; this run does not separate the two.
- The control cell is rebuilt by an approximation of the training recipe.
- One control cell, 3 decodes: the design that passed in K562 (`protocol/REPLICATE-T4-CELLGEMMA-CELL0.md`).

## GPU and safety
- The 16-bit load leaves about 3,000 MiB free, below the 4,300 MiB rule of `AGENTS.md`. The run starts only
  after the owner writes « oui marge » **for this run** (file `OWNER_FLOOR_OK` in the run directory). The
  owner's earlier « oui marge » was for the replication run and is not reused.
- The shared GPU lease is taken; other projects' processes are not stopped; `/opt/hivemind/t4/` is not touched.
- Spot VM: one checkpoint per row with a fingerprint, an `@reboot` resume line removed after the run, a
  reading every hour. A memory breach is never resumed.
- No new row starts after 2026-12-09 05:30 UTC (the GPU grant ends near 05:56 UTC). Knockdowns left
  incomplete are not scored.

## Order
1. This file is committed alone.
2. The code `sim/t4_cellgemma_hepg2.py`, `sim/hepg2_controls.py` and `sim/perturb_signatures.py`, with their
   self-tests, is committed.
3. A frozen copy is made; a dry run checks every guard without loading the model.
4. One run, after the owner's word. The facts file is written whatever the result.
