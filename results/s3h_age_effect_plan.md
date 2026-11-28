# S3h: an age-dependent aspirin effect on clone growth, colorectal consistency read (plan and rule, frozen before the script is run)

Written 2026-11-28 by a language model, not reviewed by a human. Owner: "l'angle 4, ok" (angle 4 of `docs/ASPIRINE-NON-CONCLUANT.md`). Script `sim/s3h_age_effect.py` (self-test first). No clinical claim.

## Idea
ASPREE (age 70 and over) shows no benefit and more bleeding; the younger trials show some. One hypothesis: the effect on clone growth fades with age. The promotion multiplier becomes exp(-c w(s)), with w(s) = 1 / (1 + exp((s - A0)/2)) (logistic, width 2 years) at attained age s: full effect below A0, none above. Engine, calibration and reads as in `results/s3c_model_plan.md` (promotion slot, base of variants a and b not refitted, c calibrated on WHS overall 0.80).

## What it can and cannot do (declared before the run)
- **A0 is not identified:** it is a sensitivity axis, A0 in {65, 70, 75, 80}. No fit of A0.
- **Built-in outcome to be read honestly:** ASPREE-XT starts at age 70; with A0 at or below 70 the predicted ASPREE ratio goes to about 1.0 **by construction**, so passing the ASPREE read at those A0 is not evidence for the hypothesis. The informative parts are (i) whether the WHS after-10-years read, where participants are 55 to 80, stays inside 0.42-0.80, and (ii) whether the fragility at calibration 0.67 (ASPREE out in C-085) is removed.
- Same limit as C-085: all numbers seen, consistency not a test. A real test needs new age-stratified trial results (trial strata by age, not read here).

## Rule (frozen)
1. **Self-tests:** A0 very large (w = 1 everywhere) equals the C-085 promotion numbers; w depends on attained age (w(A0) = 0.5, w far below A0 near 1, far above near 0); c = 0 gives 1; the calibration solves 0.80 exactly.
2. **Calibration:** c such that WHS overall (0-17.5 y) = 0.80 for each A0.
3. **Reads (seen numbers):** WHS after 10 years 0.58 (0.42-0.80); ASPREE-XT 1.01 (0.84-1.21). A0 passes if both inside.
4. **Sensitivity:** calibration 0.67 and 0.97; WHS 10 y of aspirin; minimum age 40 and 50.
5. **Reading rule:** if A0 values that pass all give a late WHS ratio no nearer 0.58 than the f = 1 model (0.77 in variant a, 0.79 in b) the verdict is "age dependence fixes the ASPREE fragility only; does not explain the WHS late dip; NOT SEPARATED from the constant effect". An A0 of 70 or below passing the ASPREE read is reported as by construction.

## Declared limits
Same engine and independence limits as C-085; harm (bleeding) not modelled; ASPREE aspirin use was discontinuous; an effect that reverses (harm above A0) is not modelled.
