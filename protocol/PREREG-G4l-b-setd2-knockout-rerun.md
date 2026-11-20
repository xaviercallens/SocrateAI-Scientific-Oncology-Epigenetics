# Pre-registration — G4l-b, the same test after a failed control

**Registered 2026-11-21, after the G4l run that stopped at control L1 and
before any computation of Q1–Q4.** Written by a language model; not
reviewed by a human.

## What changes, and why

G4l (`protocol/PREREG-G4l-setd2-knockout.md`) was UNINFORMATIVE: control
L1 asked that the knockout's called H3K36me3 peaks cover at most half the
gene-body probes that the control line's peaks cover; they cover 21.0 %
against 28.8 %. Peaks are called against the input of the same cells,
without spike-in, so a global loss need not show as fewer peaks. The
loss of H3K36me3 in this knockout is shown in the paper by Western blot
(Li et al. 2023, tier L, not checked by us).

**Only change**: L1 is replaced by that statement of the paper. It is a
weaker control — we cannot check it — and every result of G4l-b inherits
that weakness. Everything else (data, definitions, Q1–Q4, other controls,
verdict table) is that of G4l, word for word. The script is run with the
option `--l1-from-paper`, which skips L1 and prints this reason; no other
line of the script is changed.

This re-registration exists because G4l failed. Its direction: it makes a
verdict possible where the registered plan gave none. A reader should give
it less weight than a test whose controls passed as registered.

## What has been seen since G4l was registered

From the G4l log: controls L2–L6 passed; medians of β on eligible
gene-body probes at day 0 / 5 / 15 / 39: EV 0.932 / 0.497 / 0.562 / 0.545,
KO 0.938 / 0.532 / 0.624 / 0.653. So the knockout recovers more overall.
That is a statement about each line as a whole. Q1–Q4 compare regions
within and between lines and have not been computed. Under model H the
overall difference is unexpected (no mark should mean less de novo
methylation); it is recorded here as a fact already seen, against the
model, not as a test.

One run. Kill criterion: one hour.
