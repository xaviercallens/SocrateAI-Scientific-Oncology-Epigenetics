# Pre-registration — G3.3, a necessary condition for bistability in the full model

**Registered 2026-11-17, before any proof was compiled.** Loop iteration 15.
Written by a language model; not reviewed by a human.

## 1. Origin of the claim — exploratory

`results/necessity_scan_log.txt` (not pre-registered, 20,000 random constant
sets per pattern, full eight-constant model): three steady states were found
with any single collaborative constant set to zero, and with the pairs
(a, b) or (c, d) set to zero; none was found with (a, c), (a, d), (b, c) or
(b, d) set to zero. A zero count is not a proof. This iteration tries to
prove what the scan suggests. Proof sketches were worked out by hand in the
agent's reasoning before this registration; nothing was compiled.

Reading of the constants (`program/MODEL.md`): a and b are the two steps by
which **methylated** sites recruit methylation (u → h, then h → m); c and d
are the two steps by which **unmethylated** sites recruit demethylation
(h → u, and m → h).

## 2. Claim (full model, no symmetry)

With k1, k2, k3, k4 > 0 and the collaborative constants ≥ 0:

- `unique_of_a_d_zero`, `unique_of_b_c_zero`, `unique_of_a_c_zero`,
  `unique_of_b_d_zero`: if the named pair is zero, two steady states (u, m)
  and (u', m') with u, m, u', m' > 0, u + m < 1, u' + m' < 1 are equal.

Hence: **more than one steady state in the open simplex requires a·b > 0 or
c·d > 0** — both steps of recruitment by the same kind of site.

Sharpness, by exact rational witnesses:

- `witness_cd_zero`: constants with c = d = 0 and a, b > 0, and two distinct
  points of the open simplex that are steady states with negative trace and
  positive determinant of the Jacobian;
- `witness_ab_zero`: the same with a = b = 0 and c, d > 0.

Target tier: A. Jacobian entries as in `lean/MethylationSwitch.lean`
(definitions repeated verbatim). "Negative trace and positive determinant
imply stability" is imported, as before.

## 3. Method and controls

`lean/MethylationNecessity.lean`; gate `sim/lean_gate_file.py`, both
environments, usual controls; every theorem carries its audit line; every
gate log is kept. Witnesses found by `sim/witness_search2.py` (two rational
points, exact linear algebra) and re-checked by exact fractions in the same
script with one corrupted variant that must be rejected.

## 4. Verdict table

| Outcome | Verdict |
|---|---|
| A control behaves wrongly | UNINFORMATIVE |
| A uniqueness statement turns out false (a counterexample is found) | REFUTED for that pattern; published |
| Some of the six theorems not clean in both environments | PARTIAL: tier A for those proved; the others remain conjectures supported by the exploratory scan (tier X) |
| All six clean in both environments | **ESTABLISHED** |

Kill criterion: three hours of work.

## 5. What a pass would not mean

A necessary condition is not a sufficient one: a·b > 0 does not give
bistability by itself. Steady states on the boundary of the simplex are not
covered. Our reduction of a published model, transcription unchecked;
nothing about a cell. The result echoes a known theme (cooperativity is
needed for bistability; Dodd et al. 2007; Micheelsen et al. 2010) and is not
claimed as new.
