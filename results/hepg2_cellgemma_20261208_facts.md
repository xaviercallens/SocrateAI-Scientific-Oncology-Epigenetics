# CellGemma on a liver cell line (HepG2): FAIL by the owner's threshold; signatures stored for the tissue tests

Written 2026-12-08 by a language model (Claude). Not human-checked. MODEL PREDICTION. Research only, no clinical use.

- Rules: `protocol/HEPG2-T4-CELLGEMMA-SIGNATURES.md` (sha256 `0430c518…`), committed alone before the code.
- Code: `sim/t4_cellgemma_hepg2.py` (sha256 `742c70b6…`), frozen copy in `cellgemma_runs/hepg2_0617e66/frozen`.
- Run: 456 rows, 2026-12-07 19:56 UTC to 2026-12-08 18:20 UTC, in two sessions (393 rows, then 63 after two Spot
  reboots and the owner's word to stop HiveMind; see `protocol/AMENDMENTS.md`, 2026-12-08, 14:55 UTC). Rows are
  checkpointed with a fingerprint; both sessions used the same frozen code, model, prompts and seeds.
- Lowest free GPU memory: 2,871 MiB (first session), 2,973 MiB (second); floor 1,000 MiB; no breach.
- One analysis, run by the launcher at the end. Result: `hepg2_cellgemma_20261208_result.json` (sha256 `6a2b5e42…`).

## Verdict
152 of 152 knockdowns decoded three times and scored, on 8,651 measured genes (Nadig 2025, HepG2).

| comparison (Pearson r per knockdown, model = mean of 3 decodes) | mean difference | 95 % interval | share of knockdowns above |
|---|---|---|---|
| **model minus mean shift (the verdict)** | **+0.0019** | **[−0.0011, +0.0050]** | 41 % |
| model minus leave-one-out measured mean | −0.0128 | [−0.0178, −0.0078] | 33 % |
| model minus wrong-knockdown assignment | +0.0148 | [+0.0113, +0.0184] | 70 % |

**FAIL**: the interval of *model minus mean shift* includes 0.

- Mean r: model 0.332, mean shift 0.330, leave-one-out measured mean 0.345, wrong knockdown 0.317.
- Gain over the mean shift by number of decodes: 1 decode −0.0033 [−0.0064, −0.0003]; 2 decodes +0.0005
  [−0.0025, +0.0035]; 3 decodes +0.0019 [−0.0011, +0.0050]. Averaging decodes helps, as in K562, but three are not
  enough here.
- As expected by the rules, the leave-one-out measured mean was not beaten.

## What this says
- In K562 the same design passed twice (+0.0108 and +0.0089). In HepG2 the gain is about a fifth of that and not
  shown. The model's predictions are knockdown-specific (they beat the wrong-knockdown assignment clearly), but
  for HepG2 they add little to the shipped average shift.
- The control cell was rebuilt from raw counts by an approximation of the training recipe; this may cost accuracy
  and is not separated from the model.
- The HepG2 screen was very probably in the model's training data.

## Signatures
`hepg2_cellgemma_signatures.npz` (data disk, sha256 `07196566…`): 152 knockdowns × 6,449 shared genes. By the
rules they are used in the tissue tests as source `hepg2_cellgemma`, **labelled as not validated**.

## Recomputed at source (review, round REV-2026-12-08-11)
The result file is byte-identical to the one on the VM. From its per-knockdown Pearson r, the three paired differences
(model minus mean shift, minus leave-one-out mean, minus wrong knockdown), their means and the percentile bootstrap
intervals (10,000 draws, seed 0) were recomputed and agree with the file to five decimals; mean r of the model 0.3318.
The run log (including the two Spot preemptions, the refusal at 14:21 UTC and the manual resume) is
`results/hepg2_cellgemma_20261208_log.txt`.
