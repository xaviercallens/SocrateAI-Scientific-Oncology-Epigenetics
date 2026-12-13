# CellGemma on Jurkat: three control contexts instead of three decodes (pre-registration)

*Written 2026-12-10 by a language model (Claude), on the owner's word: « 1 va sur B et propose une amélioration basée sur le premier échec ou limite », then « Ok approve ». Not human-checked. MODEL PREDICTION: the Jurkat screen of Nadig 2025 was very probably in CellGemma's training data.*

## Status
- **Registered, not run.** No output of this design exists. The blend run (`protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`) has the GPU until it ends; this run starts after it, inside the GPU window of the owner's word of 2026-12-09 06:40 UTC (HiveMind stopped until about 2026-12-13 06:40 UTC).

## The first failure this design addresses
- The first Jurkat run (`protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`, result `#334`) beat the mean shift (`+0.0207` in Pearson r, CI `[+0.0132, +0.0288]`) but **not the observed leave-one-out mean** (`+0.0049`, CI `[-0.0064, +0.0172]`). Its predictions stay close to a generic knockdown response.
- Its predicted signatures carried **no tissue signal** (thymus `p = 0.975`, `#346`). This is what a generic, non-specific prediction would give.
- It conditioned the model on **one control profile** (micro-pseudobulk 0 of 80); its three decodes varied only the sampling. Their gain was shrinking: `r = 0.2408`, `0.2466`, `0.2491` for 1, 2, 3 decodes.

## Design
- **Same as the first run:** the 152 knockdowns, decoder `jurkat`, model and quantisation, temperature, measured effects (`nadig_jurkat_pool.npz`), the genes scored, and the bootstrap (`10,000` draws, seed 0).
- **Changed:** each knockdown is decoded **once under each of three control contexts**, micro-pseudobulks **1, 2 and 3** of `jurkat_controls_v1.json` (sha256 `2eeb57d4…`), the next three in file order, chosen by that rule before any output. Seeds from base `20261214`. 456 rows, knockdown-major order.
- **Model prediction** = the mean over the three contexts of the predicted change from each context.
- **Code:** `sim/t4_cellgemma_jurkat_ctx.py`, sha256 `88f92e6b7d155d57c1e533dd06aaa8b1cee3c7414757f3b974e0a8b9dac86795`, self-test `12/12` with stand-ins.

## Verdict (one, fixed here)
- **Primary:** model minus observed leave-one-out mean, per knockdown, in Pearson r. **PASS** if the lower end of the 95 % bootstrap interval is above 0. This is the contrast the first run did not clear. Owner's word: a small gain counts; its size is reported as it is.
- **NOT_EVALUABLE** under 40 complete knockdowns.
- **Secondary, descriptive:**
  - model minus mean shift;
  - model minus the first run's model (pseudobulk 0, 3 decodes), recomputed from the first run's stored residuals (`jurkat_cellgemma_signatures.npz`, sha256 `c2a2e6d2…`) and paired by knockdown;
  - one context alone (pseudobulk 1);
  - the wrong-knockdown control.
- One analysis, after the last row or at the end of the window.

## Preflight (CPU only, measured data and the shipped mean shift; no model output), 2026-12-10
- Measured knockdowns: `152/152`; genes scored `7,941`; control pseudobulks `80`.
- Bars: mean shift `r = 0.2284` (pseudobulk 0) and `0.2275` (pseudobulks 1–3); observed leave-one-out `0.2441`.
- **The contexts differ:** the correlation of log expression with pseudobulk 0 is `0.72`, `0.80` and `0.76`. The median per-gene SD between contexts is `0.175`, about three times the median absolute knockdown effect (`0.053`).
- **Power, stated plainly:** the first run's SE for model minus leave-one-out was about `0.006`, so the gain detectable with 80 % power is about `+0.017` in r. If contexts add as much as the second and third decodes did (about `+0.008`), the expected gain is about `+0.013`, and power is about one in two. A FAIL would then mean "not shown", not "no effect".

## Run
- **Window:** from the end of the blend run, day and night, with no new row after 2026-12-13 06:10 UTC.
- **Safety, as for the blend run:** memory floor `1,000 MiB`, cap `12,900 MiB`, frozen copy checked by sha256, per-row checkpoints, boot resume and the hourly backup.
- **Expected duration:** about 16 GPU hours (about 126 s per row under the blend run's load).

## Limits
- One cell line and one screen, probably seen in training.
- The control profiles are pseudobulks rebuilt from raw counts (an approximation).
- A pass would show that the model's knockdown-specific part grows with context averaging. It would not show tissue transfer; that needs a fresh tissue dataset, never the 8 thymus sections already read.
