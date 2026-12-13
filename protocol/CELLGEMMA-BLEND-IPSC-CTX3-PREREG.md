# Pre-registration (DRAFT): CellGemma blend with three control contexts per knockdown, on the iPSC screen it failed with one

Written 2026-12-12 by a language model (Claude), before any model call of this design. Not human-checked.
**Status: drafted for owner review, not registered, not run.** Registered when the owner merges the pull request.

## Owner's words this rests on
- 2026-12-12: « Expérimente les 3 [pistes] en auto-research ... puis sélectionne la meilleure approche. Même un gain faible peut être considéré comme une bonne approche ... les modèles vont évoluer ... rien que pour le savoir ... c'est déjà une bonne chose » and « Fais les 2 ».
- 2026-12-11: small gains are valid, lenient first step, GPU available.

## Hypothesis (from the exploratory round, `results/cellgemma_autoresearch_20261212_facts.md`, PR #409; not a result)
On Jurkat the model built from 3 control contexts gained +0.0144 against the observed mean (held out), vs +0.0110 with 1 context. The registered single-context iPSC test failed (-0.0093 [-0.0140, -0.0044]). Question: does **3 contexts rescue or improve** the blend on cells the single-context run already saw? A fail is a valid outcome and is reported as obtained.

## Design (fixed now; everything else as in `CELLGEMMA-BLEND-IPSC-PRIMARY-PREREG.md`)
- **Data and plan:** same bulk and controls files (sha256 `d008cfa9…`, `d2982e93…`), same hash order (tag `ipsc-blend-v1`), same bank (the next 180 after the first 150 in order). **Evaluation = the first 80 knockdowns** of the single-context evaluation set (a subset of it; the budget, not a selection by outcome).
- **Contexts:** control cells **0, 1, 2** of `ipsc_t_controls.json`, **one decode each** (temperature 0.7, seed base 20261217), decoder `vcc`: 240 rows, expected about 8.6 hours at the measured 2.15 min per row. Floor 1,000 MiB, cap 12,900 MiB, a breach stops with no resume.
- **Model arm:** signature predicted from the three contexts together (as in the Jurkat context run); **one-context arm** (context 0 only, same decode) for comparison.
- **Primary (one):** `blend = 0.2 * model + 0.8 * ref`, `ref` = mean observed delta of the bank; `d_g = r(blend, obs_g) - r(ref, obs_g)`. **PASS** if the mean `d_g` is at least **+0.0035** and the lower end of the 95 % bootstrap interval (10,000 draws, seed 0) is above 0. **NOT_EVALUABLE** under 60 complete knockdowns or a bank under 100. The weight 0.2 is fixed now (positive on both exploratory sets); the earlier 0.1 is not reused because the exploratory optimum moved with 3 contexts, and this is declared before any run.
- **Secondary, descriptive, no verdict:** the one-context blend gain at 0.2; **3 minus 1 context**; gain by weight (3 and 1 context); validation-gated blend (weight chosen by 2-fold cross-validation, held-out gain); model alone minus ref; matched null (B = 200; flag at 50 % share, read only when the gain is positive).
- **Limits written now:** the 80 knockdowns were part of the single-context run, so the two results are not independent; the weight, the subset size and the contexts were chosen from exploratory data on HepG2 and Jurkat, not from iPSC outcomes; the iPSC screen is not provably unseen by the model.

## Run (after merge)
Frozen copy of `main`; `python3 -I -B sim/t4_cellgemma_ipsc_ctx3.py --run --out-dir D --stop-new-rows-at T --expect-bulk-sha d008cfa9… --expect-controls-sha d2982e93…`, then once `--analyse` with the same pins (CPU). One run, one analysis, the output is not opened before.
