# v1.5.0 — G-T7 round 3, logage preflight, improvement proposals

Not peer-reviewed. Prepared by a language model at the owner's request; no independent person has read the scripts, proofs or logs line by line. No clinical claim, no treatment advice.

- **G-T7 round 3 (C-072):** three more extensions of cell model C2 (logage, freeze, durscale). None survives the pass rule. `logage` (decay of the smoking excess at a rate falling with attained age) lands inside all three held-out targets but is a descriptive curve, chosen after earlier failures were seen, with one unidentified number and an equal-fit rival. Report `results/gt7_round3.md`; synthesis of all ten mechanisms with targets, results, interpretation, reproduction and leads: `docs/GT7-SYNTHESIS.md`.
- **Logage preflight (rule P0, C-073):** 100 null and 100 logage worlds simulated on the design of the pooled NHANES 1999-2014 sample (outcome not read): type I error 0.03, power 0.70, below the bar of 0.80. **Not registrable on that sample**; no pre-registration written. `sim/logage_preflight.py`, `results/logage_preflight_log.txt`.
- **Improvement proposals** (proposals, not results): `docs/AMELIORATIONS-VUE-GLOBALE.md` (French).
- **Workflow:** `.claude/workflows/gt7-mechanism-loop.js` accepts `startRound` and `prior`.
- Ledger: A 10, C 73, L 5, X 7, `VERDICT: ACCEPTED`. Data are not in the repository; see `docs/DONNEES-CONSERVEES.md`.
