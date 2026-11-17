# Pre-registration — G0.2b, repair of the Lean proofs

**Registered 2026-11-17, before any proof was edited.** Loop iteration 2.
Written by a language model; not reviewed by a human. Follows the verdict
"not established" of `PREREG-G0.2-lean-gate.md`.

## 1. Claim under test

A file `lean/TopoStability_v2.lean` can be produced in which the **same 21
theorem statements over the same definitions** as `lean/TopoStability.lean`
(sha256 `2dd34fff…5c2a`) are kernel-checked with no axiom beyond `propext`,
`Classical.choice`, `Quot.sound`. Target tier: **A**, mathematics only.

## 2. What may change, and what may not

- May change: the proof bodies of the theorems that fail to compile
  (`ripsSimplex_empty`, `ripsValue_le_iff`, `sqrt_not_lipschitz`,
  `sqrt_holder_half`), and of any other theorem only if it fails once those
  are fixed; comments; added `#print axioms` lines.
- May not change: any theorem statement, any definition, `variable`,
  namespace or import line. `sim/lean_gate.py` compares these mechanically
  against the original and refuses the verdict if one differs.
- The original file stays in the repository, unmodified.
- The blanket `import Mathlib` is kept in this iteration so that the import
  line is identical; pinning imports is a later item.

## 3. Environments (second disk)

| Role | Directory | Lean | Mathlib |
|---|---|---|---|
| Producer gate | `/mnt/data/xdev-cache/lean-env/qfenv` | v4.34.1 | v4.34.1 |
| Examiner | `/mnt/data/home/xavkal/lake_packages` | v4.34.0-rc2 | v4.34.0-rc2 |

The examiner environment replaces the one that proved broken in G0.2. It was
probed with one trivial theorem before this registration and answered
correctly. Producer gate: AutoevolveAI `lean_runner` at `2b39a12`. Examiner:
direct `lean` call and separate parser in `sim/lean_gate.py`.

The repair itself is produced by the same agent that wrote this protocol,
compiling in the producer environment as often as needed. That is the
producing step; the verdict comes only from the gate run below.

## 4. Gate run (once)

`LEAN_GATE_SRC=lean/TopoStability_v2.lean LEAN_ENV_B=/mnt/data/home/xavkal/lake_packages python3 sim/lean_gate.py > results/lean_gate_v2_log.txt`

Same positive control and three negative controls as G0.2.

## 5. Verdict table (fixed now)

| Outcome | Verdict | Ledger |
|---|---|---|
| Any control behaves wrongly | UNINFORMATIVE | stays X |
| A statement, definition or context line differs from the original | NOT ESTABLISHED | stays X |
| Any of the 21 theorems depends on `sorryAx` or a non-whitelisted axiom, or the file does not compile | NOT ESTABLISHED | stays X |
| All 21 clean in the producer gate, examiner fails or disagrees | UNINFORMATIVE | stays X |
| Identity holds and all 21 are clean in both environments | **ESTABLISHED** | row A-001 for the v2 file; X-002 keeps the original's failure |

Kill criterion: if no repair compiles within two hours of work, the attempt
is published as failed, with the remaining errors.

## 6. What a pass would not mean

That the original file was ever correct as shipped; that a human has read the
proofs or checked that the statements match the paper's prose; anything about
persistence-diagram stability, which the file imports from the literature;
anything biological or clinical. It holds for two Lean/Mathlib pins.
