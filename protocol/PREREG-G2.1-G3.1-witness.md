# Pre-registration — G2.1 and G3.1, exact bistability witness for the G2 model

**Registered 2026-11-17, before any parameter value was searched.** Loop
iteration 12. Written by a language model; not reviewed by a human.

## 1. Object

The mean-field system of `program/MODEL.md`:

    F1(u, m) = (k3 + c·u)·(1 − u − m) − (k1 + a·m)·u
    F2(u, m) = (k2 + b·m)·(1 − u − m) − (k4 + d·u)·m

## 2. Claim

There exist **strictly positive rational** constants k1, k2, k3, k4, a, b,
c, d and three rational points P_lo, P_mid, P_hi in the open simplex
(u > 0, m > 0, u + m < 1) such that:

1. F1 = F2 = 0 exactly at each point;
2. at P_lo and P_hi the Jacobian has negative trace and positive
   determinant (linearly stable); at P_mid its determinant is negative
   (saddle);
3. P_hi is "hypermethylated" (m > u) and P_lo "hypomethylated" (u > m).

Target tier: A for items 1 to 3 as algebraic statements. The step from
"negative trace and positive determinant" to "asymptotically stable steady
state" is Lyapunov's indirect method, **imported from the literature and
not proved here**. That the Jacobian entries used are the partial
derivatives of F1 and F2 is to be proved in Lean with `HasDerivAt`; if that
proof is not obtained, the fact is checked by computer algebra only and
reported at tier C.

Stretch (does not affect the verdict): with a = b = c = d = 0 and positive
standard rates, the steady state in the simplex is unique (no collaboration,
no bistability).

## 3. Method

- G2.1 `sim/witness_search.py`: pick three rational points, solve the six
  linear equations for the eight constants in exact rational arithmetic,
  keep a strictly positive solution, check the Jacobian signs exactly.
  Seeded, logged to `results/witness_log.txt`.
- `sim/witness_check.py`: an independent exact checker (Python `fractions`
  only, no computer algebra) reading `data/witness.json`.
- G3.1 `lean/MethylationSwitch.lean`, theorems `witness_steady`,
  `witness_stable_lo`, `witness_stable_hi`, `witness_saddle_mid`,
  `witness_in_simplex`, and if obtained `jacobian_is_derivative`,
  `no_collab_unique`. Gate: `sim/lean_gate_file.py`, both environments.

## 4. Controls

- Checker positive control: the toy switch of `lean/ToySwitch.lean`, cast as
  a one-variable witness with known answer, must be accepted.
- Checker negative controls, all to be rejected: the witness with one
  constant changed by 1 %; the witness with a stable point and the saddle
  swapped; a witness with one negative constant; a point outside the simplex.
- Lean gate controls as in `sim/lean_gate.py`.
- Cross-check, not part of the verdict: a floating-point integration from
  two starting points on either side of P_mid should end near P_lo and P_hi.

## 5. Verdict table

| Outcome | Verdict | Ledger |
|---|---|---|
| A control behaves wrongly | UNINFORMATIVE | no row |
| No positive rational witness found within the budget | NOT FOUND; says nothing about non-existence | row X |
| Witness found, exact checker accepts, a required Lean theorem (first five names) missing or not clean | NOT ESTABLISHED at tier A; tier C for the exact check | row C |
| Witness, checker and the five theorems clean in both Lean environments | **ESTABLISHED** | row A-003, plus a C row for anything left at C |

Budget: two hours of work, under one core-hour of computation.

## 6. What a pass would not mean

That the published model is bistable: the object is our reduction, with
constants chosen for arithmetic convenience and no claim of biological
realism. That the transcription is right (human gate). That a cell behaves
this way. That the parameter region is known: one point is not a region.
