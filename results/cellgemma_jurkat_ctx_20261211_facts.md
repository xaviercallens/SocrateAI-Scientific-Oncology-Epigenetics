# CellGemma Jurkat "context" run: three control contexts instead of three decodes (2026-12-11)

*Written 2026-12-11 by a language model (Claude). Not reviewed by a human. Numbers are the scripts' output, read once after the last row. MODEL PREDICTION against the Nadig 2025 Jurkat screen, which the model very probably saw in training.*

**Run:** `sim/t4_cellgemma_jurkat_ctx.py` (sha256 `88f92e6b…`), frozen copy of `main` at `b7dff77`, pre-registration `protocol/JURKAT-CONTEXT-CELLGEMMA-PREREG.md`. The same 152 Jurkat knockdowns as the first run, each decoded once under three control pseudobulks (1, 2, 3): **456 rows, all done**, 2026-12-10 12:24 UTC to 2026-12-11 04:06 UTC, **no memory breach**. One analysis, after the last row.

## Registered primary: FAIL
Model minus the observed mean leave-one-out: **+0.0088, 95 % interval [−0.0023, +0.0206]** (152 knockdowns; share of knockdowns above 0: 37.5 %). The interval contains 0, so the verdict is **FAIL** under the registered rule (interval above 0). Not changed.

## Other arms (secondary, as pre-registered; mean Pearson r)
| Arm | mean r | model minus arm |
|---|---|---|
| model (3 contexts) | 0.2529 | |
| observed mean leave-one-out | 0.2441 | +0.0088 [−0.0023, +0.0206] |
| mean shift (no model) | 0.2275 | **+0.0254** [+0.0181, +0.0337] |
| model with 1 context | 0.2384 | **+0.0145** [+0.0116, +0.0175] |
| first run (context 0, 3 decodes) | 0.2491 | **+0.0038** [+0.0018, +0.0059] |
| model of a wrong knockdown | 0.2068 | **+0.0461** [+0.0375, +0.0554] |

## Blend secondary (registered in `AMENDMENTS` before this run; `sim/t4_cellgemma_blend_secondary.py`, sha256 `1b9ec46b…`, on a copy)
Blend `0.1 × model + 0.9 × leave-one-out mean` minus leave-one-out: **+0.0084 [+0.0057, +0.0114]**, goal +0.0035 → **PASS** (share of knockdowns above 0: 54.6 %).
- With the model of a *wrong* knockdown in the blend the gain is **−0.0010** [−0.0025, +0.0007]; the part specific to the knockdown is **+0.0094** [+0.0074, +0.0116].
- The primary above is unchanged by this secondary (`registered_primary_unchanged`).

## Reading
1. **As a stand-alone predictor the model still does not beat the observed leave-one-out mean:** the point estimate is positive (+0.0088) but the interval contains 0, and in most knockdowns (62.5 %) it is below. Registered FAIL.
2. **Three contexts help.** Against one context +0.0145 and against the first run's design +0.0038, both with intervals above 0. The averaged contexts are the best model arm so far, but the gain over the first design is small.
3. **The information is specific to the knockdown:** the model clearly beats the model of a wrong knockdown (+0.0461) and the mean shift (+0.0254).
4. **The blend works again, at +0.0084**, with the null at about −0.001 and a specific part of +0.0094. Together with K562 (+0.0067) and the first Jurkat run (+0.0086), the blend gain is stable around +0.007 to +0.009.

## Limits
- **Not independent of the first Jurkat run:** same 152 knockdowns, same screen. The blend result here is a re-reading with a different decoding design, not a new replication.
- **Probably seen in training** (as for K562 and Jurkat in `protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`): a gain on seen data says the model helps as a prior there, not that it generalises. The CD4+ primary T cell test (pre-registered, `#381`/`#383`) is the first test outside the named training datasets.
- The registered test was the stand-alone contrast (model minus leave-one-out); the blend is a secondary and the verdict of the run stays FAIL.
