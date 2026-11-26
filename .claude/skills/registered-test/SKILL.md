---
name: registered-test
description: Carry one registered test (E-number) through this repository's procedure, from preflight to ledger. Use when asked to register, run, or conclude a test, or to run one iteration of program/LOOP.md.
---

# One registered test, start to finish

Source of truth: `program/LOOP.md`, `INSTRUCTIONS.md` §7, `protocol/POWER-PREFLIGHT.md`. Each step is its own commit;
the commit order is the evidence.

1. **Preflight (P0).** Use the `p0-preflight` skill. Below 0.80 power: change the plan or do not register.
2. **Pre-registration alone.** `protocol/PREREG-E<nn>-<name>.md`, with a verdict table containing a line that
   refutes the hypothesis, the preflight result, the threshold, optimiser settings and restart rule if a fit is
   involved. Commit it alone, before any script.
3. **Script with `--selftest`** in `sim/`, then an independent audit (planted faults; the agent that wrote the
   script does not audit it). Commit script, self-test and audit before the run.
4. **Pre-run amendment** in `protocol/AMENDMENTS.md`: deviations with their direction, the prediction, the exact
   command, "one run only".
5. **One run.** For anything over 30 minutes use `sim/checkpoint.py` in the script and launch with `sim/run_resilient.sh` (LL-7); the pre-run amendment says that resuming from the checkpoint is part of the one run. Log to `results/`. A failed safeguard means UNINFORMATIVE: no rerun, no outcome read.
6. **After the run.** Amendment "after the run"; rows in `program/VERDICTS.psv` and `program/CLAIMS.psv`;
   regenerate `lean/VerdictArithmetic.lean` (`sim/verdict_lean.py`); line in `program/GOAL.md` and `README.md`;
   `python3 sim/check_ledger.py` must print ACCEPTED. Refuted results rank equal with the rest.
7. **Stop at human gates**: owner decisions, medical review, anything outward-facing. Never push, publish or
   contact anyone unless the owner says so.

Wording rules: REFUTED means "no effect of the stated size", not "no effect". Anything written after the result is
exploratory. Nothing is human-reviewed without a named reviewer and a date. No clinical claim.
