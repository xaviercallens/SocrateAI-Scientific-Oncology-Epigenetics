# CellGemma quantisation fidelity, 4-bit NF4 against 16-bit, 2026-12-04

Grade E0. Model outputs are MODEL PREDICTIONS, not observations. Code at commit `f64372f`,
fidelity script sha256 `6750eca19d420b0c4e96001ccf3b93174ca077a8d6bfdfe715cd989ccfa8456f`.

## Verdict: the pre-registered gate FAILED

| gate (committed, v1 section 6) | threshold | measured | result |
|---|---|---|---|
| median Pearson r of residual vectors, 4-bit vs 16-bit, 10 prompts | >= 0.95 | **0.359** (range 0.166 to 0.562) | **FAIL** |

Every 4-bit NF4 output, including the whole S4 run, keeps the label **"4-bit NF4, UNVERIFIED"**.
Nothing below changes that verdict or re-scores it.

## Limits of this measurement

- **Truncated decode.** All 20 rows stopped at the 256-token greedy limit (128 genes named in
  each), and no row's text is identical across precisions. The metric measures free-running drift
  over truncated lists, not damage per decoding step.
- **Different regime from the runner.** The runner samples at temperature 0.7 for up to 8,192
  tokens. The gate was measured greedy at 256.
- **The same-code guard was vacuous.** `runner_sha256` is absent from both headers, so `compare`
  passed it on `None == None`. No file under `sim/` was edited between the two sides, but the
  recorded outputs do not prove it. Fixed after this run.
- **Symmetric KL was not computed.** The field is null with 0 of 640 positions aligned: a fault in
  the aligned-support logic, not a measurement.
- **No 16-bit self-repeat was run.** Greedy 16-bit reproducibility is assumed, not measured.

## Reported, not gates

Teacher-forced on the same tokens (640 positions): top-1 agreement 0.745 (proposed, unadopted
threshold 0.90); the 16-bit argmax is inside the 4-bit top 64 at every position; median rank 1,
maximum 33.

## Exploratory (post hoc, no threshold)

- 16-bit top1-minus-top2 logit margin: median 0.25 at the 163 positions where 4-bit disagrees
  (79 % below 0.5), against 26.4 at the 477 where it agrees (15 % below 0.5). Disagreements
  concentrate on near-ties.
- Residual r between *different* prompts at the same precision: median 0.048 (16-bit) and 0.064
  (4-bit), against 0.359 for the same prompt across precisions. Median Jaccard of named genes:
  0.45 same prompt, 0.20 and 0.18 different prompts. This is context only, and is not a preview of
  `rho_null` or `rho_repeat`, which are defined in a different decode regime.

## Resources

The 16-bit side ran with the `AGENTS.md` 4,300 MiB floor suspended to 1,000 MiB by owner
instruction, with no other process on the GPU. Per row: 16-bit generation 51 to 73 s, 4-bit 63 to
82 s. 4-bit was not faster here.

Files: `t4_fidelity_gpu_bf16_20261204.json`, `t4_fidelity_gpu_nf4_20261204.json`,
`t4_fidelity_compare_20261204.json`.

## Correction, 2026-12-05: symmetric KL now computed

The aligned-support logic required identical ORDERED top-64 lists (true at 0 of
640 positions). `sim/t4_cellgemma_fidelity.py` now takes the KL on the tokens
present in both lists, aligned by token id and renormalised on that set (three
new self-test checks, 35/35). Recomputed from the two recorded GPU outputs with
`sim/t4_fidelity_kl_recompute.py`, CPU only, into
`t4_fidelity_kl_recomputed_20261205.json`; the recorded comparison is unchanged.
Median symmetric KL 0.057 nats over 640 positions (median 51 of 64 tokens shared);
top-1 agreement 0.745, as recorded. Reported, not a gate; it ignores the
probability mass outside the shared tokens. The 4-bit verdict (failed on residual
correlation) does not change.
