# Pre-registration — G3.2, a proved region of bistability (symmetric sub-family)

**Registered 2026-11-17, before any proof or numerical scan.** Loop
iteration 14. Written by a language model; not reviewed by a human. The
candidate condition below was derived by hand in the agent's reasoning
before this registration; nothing was computed or compiled.

## 1. Object

The model of `program/MODEL.md` restricted to the **symmetric sub-family**
k3 = k2, k4 = k1, c = b, d = a (exchanging u and m maps the system to
itself). Four free constants k1, k2, a, b > 0:

    S1(u, m) = (k2 + b·u)·(1 − u − m) − (k1 + a·m)·u
    S2(u, m) = (k2 + b·m)·(1 − u − m) − (k1 + a·u)·m

## 2. Claim

Let **R** be the set: `k1 < b` and `4·k1·k2·b < a·(b − k1)²`.

1. `region_asym_exists`: in R there are u > m > 0 with u + m < 1 such that
   (u, m) and (m, u) are both steady states.
2. `asym_stable`: for any positive constants, a steady state with u, m > 0
   and u ≠ m has a Jacobian with negative trace and positive determinant.
3. `diag_exists`: for any positive constants there is x in (0, 1/2) with
   (x, x) a steady state.
4. `diag_saddle`: in R, the Jacobian at any diagonal steady state (x, x),
   x > 0, has negative determinant.
5. `no_asym_outside`: if `b ≤ k1` or `a·(b − k1)² ≤ 4·k1·k2·b`, every steady
   state with u, m > 0 has u = m.
6. `diag_unique`: two diagonal steady states with positive coordinates
   coincide.

Together: within the symmetric sub-family, the system has two stable
off-diagonal steady states and a saddle between them **exactly** in R, and a
single positive steady state otherwise. Target tier: A for the six
statements. As in G3.1, "negative trace and positive determinant imply
stability" is imported, and the Jacobian entries are those proved to be the
partial derivatives in `lean/MethylationSwitch.lean` (definitions repeated
verbatim; the repetition is checked by the script of §3).

If a statement is false as written it is reported false, with a
counterexample, and not silently changed.

## 3. Method and controls

- `lean/MethylationRegion.lean`, gate `sim/lean_gate_file.py`, both
  environments, usual Lean controls. One or more gate runs; every run's log
  is kept.
- `sim/region_check.py`, independent numerical scan, **not** using the
  claimed condition to find steady states: for 2,000 random rational
  symmetric constant sets (seed 2026), eliminate m, find the roots of the
  resulting polynomial in u in floating point, count steady states in the
  open simplex, and compare with membership in R. Constant sets within 1 %
  of the boundary of R are counted apart.
- Scan controls: the non-symmetric witness of `data/witness.json` must give
  three steady states; a set with a = b = 0 must give one. The script also
  checks that the definitions in the two Lean files are textually identical.

## 4. Verdict table

| Outcome | Verdict |
|---|---|
| A control behaves wrongly | UNINFORMATIVE |
| The scan disagrees with R away from the boundary | the claim is **REFUTED** as stated; the disagreement is published |
| Scan agrees; some of the six theorems not clean in both environments | PARTIAL: tier A for those proved, the rest tier C by the scan |
| Scan agrees and the six theorems are clean in both environments | **ESTABLISHED** |

Kill criterion: three hours of work.

## 5. What a pass would not mean

- The symmetric sub-family is a four-dimensional slice of an
  eight-dimensional space: R is open in the slice and of measure zero in the
  whole. The witness of G3.1 is not in the slice.
- Symmetry between methylation and demethylation rates is a mathematical
  convenience with no biological justification.
- The analysis is elementary and of the same kind as published pitchfork
  analyses of three-state chromatin models (Jost 2014). It was not found for
  this model in the literature screened; that is not a claim of novelty.
- Our reduction, transcription unchecked, nothing about a cell.
