# Pre-registration — G0.2c, pinned imports for the Lean file

**Registered 2026-11-17, before any import line was changed.** Loop
iteration 6. Written by a language model; not reviewed by a human. Closes the
remaining part of G0.2 ("replace `import Mathlib` with pinned module
imports"), left open by `PREREG-G0.2b-lean-repair.md` §2.

## 1. Claim under test

A file `lean/TopoStability_v3.lean` exists that differs from
`lean/TopoStability_v2.lean` **only in its import lines and comments**, does
not contain the blanket line `import Mathlib`, and in which the same 21
theorems are kernel-checked with no axiom beyond `propext`,
`Classical.choice`, `Quot.sound`. Target tier: A, mathematics only.

## 2. What may change

Import lines and comments. Nothing else: no statement, definition, proof
body, `variable`, `open` or namespace line. `sim/lean_gate.py` gains one
switch, `LEAN_GATE_IMPORTS_FREE=1`, which removes `import` lines from the
identity comparison and refuses a file that still contains `import Mathlib`
as a whole line; with the switch off the gate behaves as before. Proof
bodies are compared to v2 by a separate byte check on the file with import
lines and comments removed, printed in the log.

An umbrella module such as `Mathlib.Tactic` is allowed but is counted and
named in the log.

## 3. Environments, controls, run

As in G0.2b (producer `qfenv` Lean v4.34.1; examiner `lake_packages`
v4.34.0-rc2; same positive and three negative controls). One gate run:

`LEAN_GATE_SRC=lean/TopoStability_v3.lean LEAN_GATE_IMPORTS_FREE=1 LEAN_ENV_B=/mnt/data/home/<user>/lake_packages python3 sim/lean_gate.py > results/lean_gate_v3_log.txt`

## 4. Verdict table (fixed now)

| Outcome | Verdict | Ledger |
|---|---|---|
| A control behaves wrongly | UNINFORMATIVE | A-001 unchanged |
| `import Mathlib` still present, or anything but imports and comments differs from v2 | NOT ESTABLISHED | A-001 unchanged |
| Any theorem not clean in the producer gate, or the file does not compile | NOT ESTABLISHED | A-001 unchanged |
| Producer clean, examiner fails or disagrees | UNINFORMATIVE | A-001 unchanged |
| All 21 clean in both, identity holds | **ESTABLISHED** | A-001 points to v3; v2 kept |

Kill criterion: one hour of work without a compiling import list; then the
attempt is published as failed with the best list reached.

## 5. What a pass would not mean

Nothing new mathematically: the theorems are those of v2. It makes the file
cheaper to check and less exposed to unrelated library changes. Producer and
examiner are still the same agent with two toolchains; no human has read the
proofs.
