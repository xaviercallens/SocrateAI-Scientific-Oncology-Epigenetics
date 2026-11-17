# Pre-registration — G3 positive control: kernel-checked toy switch

**Registered 2026-11-17, before any proof was written.** Loop iteration 8.
Written by a language model; not reviewed by a human.

## 1. Status of this item

Not milestone G3: no model has been chosen (G1 is open). This is the
**positive control of the G3 pipeline**, run early because it depends on no
human gate: can the toolchain take a bistability statement about a
polynomial switch from exact arithmetic to a kernel-checked theorem? The
mathematics is known and elementary (same form as Micheelsen et al. 2010,
condition F > 4). Nothing new is claimed; the product is a formal artefact
and a teaching object for `cours/04-interrupteur.md`.

## 2. Statements, frozen now

With `f a b m = a * m^2 * (1 - m) - b * m` over the reals:

1. `toy_zeros`: `f 16 3 m = 0 ↔ m = 0 ∨ m = 1/4 ∨ m = 3/4`.
2. `toy_neg_low`: `0 < m → m < 1/4 → f 16 3 m < 0`.
3. `toy_pos_mid`: `1/4 < m → m < 3/4 → 0 < f 16 3 m`.
4. `toy_neg_high`: `3/4 < m → f 16 3 m < 0`.
5. `no_memory_below`: `0 ≤ a → 0 < b → a < 4 * b → 0 < m → f a b m < 0`.
6. `memory_above`: `0 < b → 4 * b < a → ∃ m₁ m₂, 0 < m₁ ∧ m₁ < m₂ ∧ m₂ < 1 ∧ f a b m₁ = 0 ∧ f a b m₂ = 0`.

Statements 2 to 4 give: 0 and 3/4 attract, 1/4 repels (in one dimension the
sign of the velocity on each side decides). Statements 5 and 6 give the
threshold a = 4b. If a statement turns out false as written, it is reported
as false and not silently altered; a corrected statement needs an amendment.

## 3. Gate

File `lean/ToySwitch.lean`, pinned module imports, `#print axioms` for each
theorem. `sim/lean_gate_file.py` (new, generic): the same positive and three
negative controls as `sim/lean_gate.py`; producer gate (AutoevolveAI
`lean_runner`, env `qfenv`, Lean v4.34.1); examiner (direct `lean`, env
`lake_packages`, v4.34.0-rc2, separate parser); and a check that the six
theorem names of §2 are all present. One verdict run, output in
`results/lean_gate_toy_log.txt`.

## 4. Verdict table

| Outcome | Verdict | Ledger |
|---|---|---|
| A control behaves wrongly | UNINFORMATIVE | no row |
| A theorem of §2 missing, not compiling, or using `sorryAx` or a non-whitelisted axiom | NOT ESTABLISHED | row X with the failing statement |
| Producer clean, examiner fails or disagrees | UNINFORMATIVE | no row |
| All six clean in both | **ESTABLISHED** | row A-002, "known result, formal artefact" |

Kill criterion: ninety minutes without all six proved; then the proved
subset is published with the list of failures.

## 5. What a pass would not mean

Nothing about a cell: the equation is a teaching toy. Nothing new in
mathematics. Statement-versus-prose fidelity is checked by no human. The
stochastic part of the course exercise is not covered.
