# Pre-registration — G0.2, strict Lean gate on `lean/TopoStability.lean`

**Registered 2026-11-17, before the file was ever compiled in this
programme.** Loop iteration 1 (`program/LOOP.md`). Written by a language
model; not reviewed by a human. `sim/lean_gate.py` is committed with this
file and has not been run.

## 1. Claim under test

The header of `lean/TopoStability.lean` states: no `axiom`, no `sorry`, no
`admit`, and every `#print axioms` returns exactly
`[propext, Classical.choice, Quot.sound]`. The ledger holds this as X-002.
Target tier if it survives: **A**, for the mathematical statements in the
file only. Nothing biological or clinical is in scope.

## 2. What is already known before the run (read from the source, not compiled)

- sha256 of the file: `2dd34fff8f07aac87997b05bd88ee0fadbcbed586aba2934511a1739d0285c2a`.
- It declares **21** theorems and prints axioms for **11**. `README.md` says
  12. So 10 declared theorems have no axiom audit as shipped.
- It uses a blanket `import Mathlib`.
- No Lean or Mathlib version is pinned anywhere in this repository.

## 3. Environment (second disk, `/mnt/data`)

| Role | Directory | Lean | Mathlib |
|---|---|---|---|
| Producer gate | `/mnt/data/xdev-cache/lean-env/qfenv` | v4.34.1 | tag v4.34.1 |
| Examiner | `/mnt/data/home/<user>/lean-builds/anse-formal-lake` | v4.34.0-rc2 | that build's pin |

Producer gate: AutoevolveAI `anse/formal/lean_runner.py` (`verify_file`), local
checkout `2b39a12`. Examiner: a direct `lake env lean` call in the second
environment, parsed by code in `sim/lean_gate.py` that shares nothing with
`lean_runner`. LeanMaster's MCP server is not used: its launcher script is
absent from this machine's checkout.

## 4. Procedure

1. **Positive control.** A trivial true theorem with its `#print axioms`
   must be accepted by the gate.
2. **Negative controls**, each must be rejected: (N1) a theorem proved by
   `sorry`; (N2) a theorem resting on an added `axiom`; (N3) a theorem with
   no `#print axioms` line.
3. **File as shipped**, byte-identical. Reported whatever it gives.
4. **Audit copy**: the shipped bytes plus `#print axioms` lines for the 10
   unprinted theorems, inserted before the final `end HoloAlg.TDA`. No other
   byte changes. No proof is edited, in this iteration, for any reason.
5. **Examiner**: the audit copy compiled in the second environment.

## 5. Verdict table (fixed now)

| Outcome | Verdict | Ledger |
|---|---|---|
| Any control behaves wrongly | UNINFORMATIVE | X-002 stays X |
| The file does not compile in the producer environment | NOT ESTABLISHED at this pin; the header's audit claim is unsupported as shipped | stays X |
| It compiles and any of the 21 theorems depends on `sorryAx` or a non-whitelisted axiom | **REFUTED** | stays X, note says refuted |
| It compiles, all 21 clean in the producer gate, examiner fails or disagrees | UNINFORMATIVE | stays X |
| It compiles, all 21 clean in both | **ESTABLISHED** | new row A-001, X-002 retired |

Under any ambiguity the less favourable row applies. A compile failure caused
by Mathlib drift is not repaired here: repairing it is a new iteration with
its own registration, and the repaired file is a different file.

Whatever the verdict, three facts are reported: that the shipped file audits
11 of 21 theorems, that README says 12, and that the result holds for one
Lean/Mathlib pin only.

## 6. Budget and stop

Six compilations, 30 minutes each at most. One run. Output:
`results/lean_gate_log.txt`, not edited by hand.

## 7. What a pass would not mean

It would not mean a human has read the proofs or that the statements say
what the papers say they say. It would not touch the stability theorem for
persistence diagrams, which the file's own header lists as imported from the
literature. It would not make any biological statement.
