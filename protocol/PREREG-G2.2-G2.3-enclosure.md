# Pre-registration — G2.2 and G2.3, trajectories: fast solver against a validated enclosure

**Registered 2026-11-17, before any enclosure or solver run.** Loop
iteration 13. Written by a language model; not reviewed by a human.

## 1. Object and question

The model of `program/MODEL.md` at the constants of `data/witness.json`.
Two trajectories on [0, 0.02], starting on either side of the saddle:
T_lo from (8/25, 9/50) and T_hi from (7/25, 11/50), the points P_mid ± (1/50, −1/50).
Question: what is the **true** error of the Rust port of CVODE
(rusty-SUNDIALS) on these trajectories, compared with the tolerance it is
given, per species (u, m, and h = 1 − u − m)?

## 2. Enclosure method (`sim/enclosure.py`), exact rational arithmetic

- Approximate solution: piecewise polynomial, on each of N equal steps the
  degree-P Taylor polynomial of the model through the current node, computed
  by exact recurrence; nodes rounded to multiples of 2^-160, the jump being
  added to the error.
- Defect d = p' − f(p): an exact polynomial on each step, bounded by the sum
  of the absolute values of its terms at the step length.
- Error bound by the logarithmic-norm lemma (Dahlquist; Söderlind 2006):
  in the norm |T⁻¹·|∞, with μ an upper bound of the logarithmic norm of the
  Jacobian over a tube of radius R around p, the error e obeys
  e' ≤ μ·e + |d|. Discretised with rational upper bounds of the exponential
  (1/(1 + |μ|h) for μ ≤ 0; 1/(1 − μh) for 0 < μh < 1). T is a fixed rational
  matrix close to the eigenvectors of the Jacobian at the destination.
- The bound is valid only if it stays strictly below R on the whole
  interval (continuity argument); the script checks this and otherwise
  reports **no enclosure**.
- **The lemma is used in prose. It is not proved in Lean.** Tier C at most.

## 3. Fast solver

rusty-SUNDIALS at commit `122b6e8` exported with `git archive` (the local
checkout has uncommitted changes and is not used), CVODE BDF, analytical
Jacobian, rtol in {1e-4, 1e-6, 1e-8}, atol = rtol/1000, outputs at ten
equally spaced times. Program in `numerics/cvode_methylation/`.

## 4. Controls (G2.3)

- Positive 1: starting exactly at P_hi the enclosure must contain P_hi at
  every output time.
- Positive 2: an independent 40-digit Taylor integration (`mpmath.odefun`)
  must lie inside the enclosure at every output time, both trajectories.
- Negative 1, broken solver: the same 40-digit integration with the constant
  `a` wrong by 0.1 % must fall **outside** the enclosure at one output time
  at least.
- Negative 2, broken certificate: with one Taylor coefficient corrupted and
  the defect honestly recomputed, the script must report a width above the
  target or no enclosure.
- Negative 3, dropped defect term: with the defect forced to zero on the
  corrupted certificate, the resulting (invalid) enclosure must **exclude**
  the 40-digit reference at one output time at least. This shows what the
  defect term protects against.
If a control fails the verdict is UNINFORMATIVE.

## 5. Targets and verdict table

Target enclosure half-width: at most 1e-10 at every output time, each
species.

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| No valid enclosure, or half-width above 1e-10, within one core-hour | KILL per GOAL G2: solver results published as tier X, steady-state certificates kept |
| Valid enclosure at target width | **ENCLOSED**; the true-error table of the solver is reported at tier C |

The solver is measured, not judged: the table gives, per tolerance and
species, the largest ratio of true error to (rtol·|y| + atol), as a rigorous
bracket. One line states whether that ratio exceeds 1 and whether it
exceeds 10. No threshold is called a failure of the solver in advance.

## 6. What this cannot establish

The system at these constants is at most mildly stiff (eigenvalue ratio
about ten): this is **not** a stiff test and says nothing about the solver
on stiff problems. Two trajectories, one parameter point. Rust port, not C
CVODE. The lemma is not formalised.
