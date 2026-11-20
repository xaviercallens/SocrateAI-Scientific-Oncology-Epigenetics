# Model H — the G2 model with a histone mark as input

**Written 2026-11-20** by a language model, before any computation on it.
**Not checked by a human.** Extension of `program/MODEL.md`; that file's
warnings apply (our mean-field reduction of a published model,
transcription unchecked).

## Why

G4h (ledger C-015): in HCT116, 23.3 % of the probes that regain their
methylation lie in H3K36me3, against 0.1 % of the probes that lag. The
model of `MODEL.md` cannot say this: its only helpers are neighbouring CpG
sites. Published mechanism (`results/g3_5_histone_input_screen.md`, tier L,
abstracts only): H3K36me3, laid down by SETD2 behind the elongating
polymerase, recruits the de novo methyltransferase DNMT3B through its PWWP
domain.

## Equations

One more quantity, `s` in [0, 1]: the local level of H3K36me3. It is a
**constant input**: set by transcription, not changed by DNA methylation.
One more constant, `e ≥ 0`: the de novo rate added at full mark.

    du/dt = (k3 + c·u)·h − (k1 + e·s + a·m)·u
    dm/dt = (k2 + b·m)·h − (k4 + d·u)·m ,      h = 1 − u − m

Only the step u → h is changed. That is the step of a de novo enzyme; the
step h → m (completion of a hemimethylated site) is left to the
maintenance machinery. Writing `σ = e·s ≥ 0`, model H is the old model with
`k1` replaced by `k1 + σ`.

A variant used only as a sensitivity check: the mark also helps h → m, in
proportion, `k2 → k2·(1 + σ/k1)`.

## What this is and is not

- It is an **input**, not a feedback loop. No published record seen
  supports DNA methylation setting H3K36me3. A loop between histone marks
  and DNA methylation exists in the literature with other marks (Bruno,
  Williams, Del Vecchio 2022); it is cited, not rebuilt.
- It is the old model on a line of its parameter space. Every theorem of
  `lean/` that holds for all `k1 ≥ 0` (A-004 region, A-005 necessity) holds
  for model H unchanged.
- "Reader knocked out" is read as `e = 0`, whatever `s`. "Site outside the
  mark" is read as `s = 0`. In the model the two are the same system. That
  equality is a prediction, not a fact.
- Not fitted to data. The constants are those of the exact witness, chosen
  for arithmetic. Time in the model has no unit.
- Nothing here is about a drug, a dose or a patient.
