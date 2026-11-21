# Pre-registration — E21, the stored-zero defect corrected, and E14 to E20 run again

**Registered 2026-11-21, before the corrected sample was built or any
corrected quantity computed.** Loop iteration 46. Written by a language
model; not reviewed by a human.

Request from the owner: resolve the defect and run again.

## 0. The defect

The survey's transport files store 0 as a number near 5e-79.
`years_smoked` (written for E14, used by E14 to E20) tests "age at
starting = 0" (the survey's code for *never smoked regularly*) with an
equality that never holds. People who smoked 100 cigarettes in their
life but never regularly kept an unknown number of years smoked and
were **excluded** from the samples, instead of counting 0 year. Up to
995 people over the eight waves, before the other exclusions. Seen so
far: that count, and nothing about these people's outcomes.

## 1. The correction

- In `years_smoked`, the test becomes "absolute value under 1e-6".
  Nothing else changes: same models, same rules, same bars, same seeds.
- The correction is switched on by an environment variable
  (`ELENCHUS_ZERO_FIX=1`). Without it every script behaves as before,
  so the registered logs stay reproducible as they are.
- Under the switch, the controls that compare with the digits of an
  earlier, uncorrected run (K2 of E14 to E18 and of E20) are printed as
  "NOT COMPARED (corrected rerun)" and do not stop the run. All other
  controls stay in force.
- The seven scripts are run once each under the switch; the logs go to
  `results/zero_fix/`. The registered logs are not touched and stay the
  record of what was registered.
- `sim/zero_fix_compare.py` lists, for each test, every verdict line
  whose verdict differs between the registered log and the corrected
  one (for E17 and E19, the registered log as read with its declared
  post-hoc check), and the main numbers side by side.

## 2. Predictions

- Z1: the sample of E14–E18 gains between 200 and 995 people.
- Z2: **at most two verdict lines change** over the seven tests. The
  lines the model holds fragile, named now: E16 R2 (intensity of
  smoking, 5.40 against 3.84), E18 F3 (waist, 4.91 against 3.84), E14
  B5 (ranking gain, lower bound 0.0019).
- Z3: the lines that carry the conclusions do not change: E15 C3
  (back-test ratio containing 1), E17 S1 and S2 (promotion supported
  and leading by at least 2 units), E17 S4, E19 B2 and B4 (prostate:
  smoking not supported, heredity supported), E20 A1 and A2.
- Z4: main numbers stay close: years smoked counted as 0.20 to 0.30
  year of age each (0.250); E17 back-test ratio between 0.92 and 0.97
  (0.946); smoking on clonal growth between ×1.15 and ×1.35 (×1.25).

## 3. What follows

| Outcome | What is done |
|---|---|
| Z2 and Z3 hold | the conclusions stand; documents cite the corrected figures beside the registered ones |
| a line named in Z3 changes | the conclusion it carries is withdrawn or rewritten in every document, with its direction |
| more than two lines change | reported as such; each changed line is listed in `protocol/AMENDMENTS.md` |

Either way the registered figures remain in the ledger as registered;
a new ledger row carries the corrected ones.

## 4. What this does not repair

- The earlier defects of read-out (E17 units, E19 age at diagnosis) are
  in the scripts as registered; the corrected rerun prints the same
  defective lines, and the comparison uses the post-hoc checks, run
  again under the switch.
- Other traps of the same kind in scripts older than E14 were searched
  for by reading (equality with 0 on a survey column) and none was
  found in the scripts of E10 to E20; scripts of E1 to E9 were not
  re-read for it.
- Nothing here is new evidence: same people (plus the excluded group),
  same deaths, read again.

Kill criterion: four hours.
