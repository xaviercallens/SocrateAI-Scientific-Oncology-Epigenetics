# Loop G-T7: from a gap in the model to a mechanism that survives

Drafted 2026-11-26 by a language model, not reviewed by a human. Extends `program/LOOP-TREATMENT.md` and `program/LOOP.md`. No clinical claim.

```
  0 READ     targets and pass rule of TREATMENT-GOAL.md section 9 (fixed; never edited by the loop)
  1 DESIGN   propose mechanisms (new ones allowed), each with a biological reading, parameters, and a rival with fewer numbers
  2 BUILD    one script per mechanism: sim/gt7_<key>.py with --selftest (limits equal C2, extra numbers off = C2), fit on calibration targets only
  3 HOLD-OUT read the held-out targets once, after the fit is frozen and written to the log
  4 REFUTE   a different agent, from the code and log only, tries to break it: circularity, flat profile, equivalence with a rival, selftest gaps
  5 JUDGE    pass rule applied mechanically (survives / refuted as description / unidentifiable / unreachable)
  6 RECORD   results/gt7_round<n>.md; main session: ledger rows (tier C, structure statements only), amendment, commit
  7 NEXT     survivor -> HALT for the owner (rule P0 then pre-registration on unseen data); no survivor -> redesign from the failure reasons; two dry rounds or the round cap -> HALT
```

Rules: (1) the held-out targets are read once per mechanism and never used to choose among parameter values; (2) every mechanism is run with the same number of extra free
numbers as its rival or the difference is reported; (3) every long run uses `sim/checkpoint.py` and `sim/run_resilient.sh` (LL-7); (4) a failure is recorded with its reason and
kept; (5) nothing is pushed or published by an agent; (6) a survivor is a candidate, never a conclusion; wording follows the registered-test skill (compatible, not confirmed).

Stop conditions: a survivor; two consecutive rounds with no mechanism passing calibration; the round cap (2 per workflow run); any control that fails (then UNINFORMATIVE for that mechanism).
Owner gates: registration of a survivor; any statement outside the repository.
