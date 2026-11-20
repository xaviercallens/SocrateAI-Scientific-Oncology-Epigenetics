# Pre-registration — G3.4, thresholds of the memory under scaling of the writer rates

**Registered 2026-11-20, before any computation.** Loop iteration 16.
Written by a language model; not reviewed by a human. The argument of §3 was
worked out by hand in the agent's reasoning before this registration;
nothing was computed or compiled.

This is the second form of the G3.2 stretch goal of `program/GOAL.md`: "a
proved threshold at which inhibiting the writer enzyme removes the memory
state".

## 1. Object

The model of `program/MODEL.md` (our mean-field reduction; transcription
unchecked by a human) at the constants W of the G3.1 witness
(`data/witness.json`), with the four **methylation** rates multiplied by one
factor θ > 0 and the four demethylation rates left unchanged:

    k1 → θ·k1,  k2 → θ·k2,  a → θ·a,  b → θ·b ;   k3, k4, c, d fixed.

θ = 1 is the witness (three steady states, A-003). θ < 1 is a uniform loss
of writer activity, θ > 1 a uniform gain. Range studied: 0 < θ ≤ 10.

"Writer" is a reading of the equations. Nothing here is about a drug, a
dose, a cell or a patient.

## 2. Predictions (written before computing)

- P1. There is exactly one θ_lo in (0, 1) at which the number of steady
  states in the open simplex changes; below it there is exactly one.
- P2. The steady state that survives below θ_lo has m < u (the continuation
  of the low-methylation state), i.e. the **methylated** memory state is the
  one lost.
- P3. There is exactly one θ_hi in (1, 10] at which the number changes
  again; above it there is exactly one steady state, with m > u.

Each prediction is reported confirmed or refuted on its own. A refuted
prediction is published as such; the computed picture replaces it.

## 3. Method

Exact part (`sim/threshold.py`, sympy, rational arithmetic only):

1. F1 = 0 is linear in m: m = N(u)/D(u), with
   N = (k3 + c·u)(1 − u) − θ·k1·u and D = k3 + c·u + θ·a·u > 0 for u ≥ 0.
   Substituting in F2·D² gives p_θ(u), a polynomial in u with coefficients
   in ℚ[θ].
2. Δ(θ) = discriminant of p_θ in u. Its real roots in (0, 10] are counted by
   Sturm sequences and isolated in rational intervals of width < 1e-9.
3. Between consecutive roots of Δ (and at the two ends), at one rational
   sample θ, the steady states in the open simplex are counted exactly:
   real roots of p_θ in (0, 1) are isolated, and each is kept if N > 0 on
   its isolating interval (refined until the sign of N is decided).
4. For each kept root, the signs of the trace and determinant of the
   Jacobian are decided in exact interval arithmetic.

Prose lemma (tier C, not in Lean): for θ > 0 the count of steady states in
the open simplex is constant on any θ-interval where Δ ≠ 0 and the leading
coefficient of p_θ is non-zero. Reasons: (i) a steady state of the open
simplex corresponds to exactly one root u in (0, 1) of p_θ with N(u) > 0,
because u + m < 1 is then automatic ((1 − u)·D − N = θ·u·(a(1 − u) + k1) > 0);
(ii) there is no steady state on the boundary of the simplex when all four
k's are positive (u = 0 forces h = 0, m = 1, where F2 = −k4 ≠ 0; m = 0
forces u = 1, where F1 = −θ·k1 ≠ 0; h = 0 forces u = 0), so no root can
enter or leave through N = 0 or u = 0, and N(1) < 0; (iii) real roots of a
polynomial of fixed degree depending continuously on θ appear or disappear
only at multiple roots. The script checks the hypotheses it can: leading
coefficient, p_θ(0) ≠ 0.

Independent part: floating-point count by `steady_states` of
`sim/region_check.py` (no discriminant) on 400 values of θ, log-spaced in
[0.01, 10]; must agree with the exact piecewise count for every θ farther
than 0.1 % (relative) from a root of Δ.

Stretch, tier A (`lean/MethylationThreshold.lean`, gate
`sim/lean_gate_file.py`, both environments): at one rational θ below θ_lo,
two steady states of the open simplex coincide. Two hours; if not obtained,
it is reported as not obtained.

## 4. Controls

- Positive: at θ = 1 the exact count is 3 and the three isolating intervals
  contain u = 1/2, 3/10, 1/10.
- Known answer: the same discriminant-and-Sturm code applied to the toy
  switch a·m²(1 − m) − m (A-002, threshold proved at a = 4) must return
  exactly one threshold, a = 4, with 0 positive steady states below and 2
  above.
- Negative: with a = d = 0 (uniqueness proved, A-005) and the other
  constants of W, the count must be 1 on every interval of θ.
- Sensitivity of the comparison: with the exact thresholds deliberately
  shifted by 5 %, the agreement test against the floating-point grid must
  fail.

## 5. Verdict table

| Outcome | Verdict |
|---|---|
| A control behaves wrongly, or the leading coefficient or p_θ(0) vanishes inside the range and is not handled | UNINFORMATIVE |
| Exact piecewise count and floating-point grid disagree away from the thresholds | REFUTED as a computation; the disagreement is published |
| Controls pass, the two counts agree | **ESTABLISHED at tier C**: the piecewise count on (0, 10] with the thresholds enclosed; P1–P3 each marked confirmed or refuted |
| In addition the Lean statement is clean in both environments | that statement at tier A |

Kill criterion: three hours of work in total.

## 6. What a pass would not mean

- One path (uniform scaling of four rates) through one parameter point of
  an eight-dimensional space, in our reduction of a published model.
- Counting steady states says nothing about how long a cell would take to
  leave a state that has disappeared, nor about noise.
- Fold bifurcations under variation of a rate are textbook behaviour for
  bistable models; the existence of thresholds is not new. Only the exact
  enclosure for these constants is computed here. No novelty is claimed.
- No statement about hypomethylating agents, doses, or patients follows.
