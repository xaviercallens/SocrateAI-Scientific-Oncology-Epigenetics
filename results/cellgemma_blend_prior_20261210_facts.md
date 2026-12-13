# CellGemma as a prior blended with the observed mean (K562, 150 knockdowns): PASS, small gain (+0.0067 in Pearson r)

*Written 2026-12-10 by a language model (Claude). Not human-checked. MODEL PREDICTION: the Replogle 2022 K562 screen was probably in CellGemma's training data. Research only.*

- **Rules:** `protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md` (sha256 `e768b8b1…`), registered before the run (#316).
- **Code:** `sim/t4_cellgemma_blend.py` (sha256 `ae67a7b2…`), frozen copy checked by the launcher.
- **Run:**
  - T4 GPU, 2026-12-09 20:52 UTC to 2026-12-10 12:22 UTC, 450 of 450 rows (150 knockdowns × 3 decodes).
  - Model `cellgemma-e4b` at `6212145e`, bfloat16, temperature 0.7.
  - Free memory never below `2,973 MiB` (floor `1,000`); no breach.
- **Analysis:** one analysis, 2026-12-10 12:23 UTC, on CPU from the frozen copy. Result in `cellgemma_blend_prior_20261210_result.json`, log in `cellgemma_blend_prior_20261210_log.txt`.

## Verdict (pre-registered): PASS
- The prediction is `(1 − w) ×` the observed mean of 180 reference knockdowns `+ w ×` CellGemma, with `w = 0.1` fixed beforehand.
- The gain is the mean, over the 150 knockdowns, of Pearson r against the measured effect, compared with the observed mean alone. The interval is a 95 % bootstrap.
- **Gain `+0.0067`, CI `[+0.0039, +0.0095]`.** The goal was `+0.0035` with the lower bound above 0: both are reached. `55 %` of knockdowns improve.
- **Matched null** (200 random-gene prior shuffles): mean `+0.0017`, SD `0.0002`, empirical `p = 0.005`. Random priors reproduce `25 %` of the gain, under the `50 %` flag.

## Descriptive, not part of the verdict
| w | 0 | 0.1 | 0.2 | 0.3 | 0.5 | 0.7 | 1.0 |
|---|---|---|---|---|---|---|---|
| gain in r | 0 | +0.0067 | +0.0093 | +0.0097 | +0.0082 | +0.0057 | +0.0023 |

- **Model alone minus reference:** `+0.0023`, CI `[−0.0080, +0.0127]`, which is not shown to differ from zero.
- The model is useful **as a small correction** to the observed mean, not as a predictor on its own.
- The best weight here (`0.3`) was chosen after seeing the data. It may be registered for a new test, never used to re-read this one.

## Limits
- One cell line and one screen, probably seen in training.
- The gain is small in absolute terms; it has not been tested on another line.
