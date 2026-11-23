# Manifesto — checkable mathematics for cancer epigenetics

**Drafted 2026-11-17** by a language model (Claude, Anthropic) at the direction
of X. Callens. **No human had reviewed this text when it was drafted** (see the note of 2026-11-23 below). It states an intention and
a discipline. It reports no new result and makes no clinical or therapeutic
claim. Goal: [`program/GOAL.md`](program/GOAL.md). Loop:
[`program/LOOP.md`](program/LOOP.md). Sources: [`program/REFERENCES.md`](program/REFERENCES.md).

---

## 1. The horizon, and what we refuse to say about it

Cancer is the horizon this programme faces. Nothing here "solves cancer", and
no sentence in this repository may say or imply that it does. What a small
programme can do is add **knowledge that stays true**: statements about
epigenetic regulation and about the evidence used to judge epigenetic
medicine, each with a proof, an enclosure or a reproducible computation
behind it, and each labelled with exactly how far it has been checked.

We hold that this is the scarce good. A claim is cheap and a verification is
expensive, so claims accumulate. Our own record shows it:

- In this repository, 72 % of published surrogate-endpoint gradings are not
  determined by the interval printed beside them, and our own autoresearch
  loop "improved" its metric from 1.37 to 1.98 while null loops crossed the
  significance line in 38 % of runs.
- In rusty-SUNDIALS, a solver reported "within tolerance" while the true error
  on a trace species was up to 169 times `rtol·|y₂|`, and a README said
  "formally verified" over 27 occurrences of `sorry`.
- In AutoevolveAI, an internal audit found 14 components that reported success
  without doing the work.

Epigenetics is where this matters most for oncology today. Its drugs and its
methylation tests are judged almost entirely on intermediate endpoints, and
2026 tested two of them: tazemetostat was withdrawn after a safety signal in
its confirmatory trial, and the first randomised methylation-screening trial
missed its primary endpoint.

## 2. The thesis

Epigenetic memory is, mathematically, a **multistable stiff dynamical
system**: marks are written, erased and copied by enzymes present in trace
amounts, with positive feedback, on time scales spanning many orders of
magnitude. That is exactly the regime where

1. **discovery** is possible — which network structures can hold a memory,
   and which perturbations erase it, are questions with exact answers;
2. **ordinary numerics mislead** — stiffness and trace species are where a
   tolerance test passes on a wrong number;
3. **formal verification is affordable** — a steady state, a bistability
   witness or a one-step enclosure is expensive to find and cheap to check.

So the programme joins three instruments that already exist in our work, and
adds the clinical discipline of this repository as the fourth:

| Pillar | Instrument | What it contributes |
|---|---|---|
| **Discover** | AutoevolveAI / ANSE evolution lab | Hypothesis search under gates that can fail |
| **Compute** | Numerica — the evolution of rusty-SUNDIALS (Solve, Certify, Audit) | Stiff solvers, validated enclosures, exact rational certificates |
| **Prove** | Lean 4 under the strict gate | Kernel-checked statements, axiom-audited |
| **Anchor** | This repository's pre-registration practice | Verdict tables fixed before data; failures published |

The method that binds them is **Elenchus**: Socratic cross-examination applied
to our own claims. A claim is admitted only after a serious attempt to refute
it has failed.

## 3. Ten commitments

1. **Tier every claim.** [A] kernel-checked · [C] computed and audited ·
   [L] cited · [X] unverified or assumed. "Formally verified" is reserved for
   Tier A. A claim with no tier is not a claim.
2. **Pre-register before touching data.** The commit is the timestamp. The
   verdict table contains a row that proves us wrong.
3. **A gate that has never rejected anything is not a gate.** Every check
   ships with a positive control it must pass and a negative control it must
   reject.
4. **Producer is not verifier.** Whoever, or whatever, produced a result does
   not certify it.
5. **`sorry` is not a proof.** Lean acceptance means compile, `#print axioms`,
   and nothing beyond `propext`, `Classical.choice`, `Quot.sound`.
6. **A number comes with its error.** Solver output is reported with an
   enclosure or an explicit statement that none exists.
7. **A search comes with its null.** Any loop that tries many hypotheses runs
   null loops; a gain that null loops reproduce is not a gain.
8. **Prior art first.** Screen before building. Withdraw what already exists.
9. **Failures rank with successes.** Retractions and negative results are
   published at the same level, in both languages.
10. **No clinical claim without clinicians.** No diagnostic or therapeutic
    recommendation follows from this work. Models of cells are not patients.
    Nothing is described as human-reviewed until a named human has reviewed it.

## 4. What success would look like

Not a cure. A short list of statements a sceptical reader can re-check in an
afternoon:

- a small model of an epigenetic switch whose memory region is **proved**, not
  plotted;
- a solver result on that model published **with its enclosure**, including
  the cases where the fast solver was wrong;
- an audit of how epigenetic therapies and tests are judged, where each
  verdict follows from the published intervals or is marked undetermined;
- a record of everything we tried that did not work.

If the programme cannot produce the first of these within the kill criteria
set in `program/GOAL.md`, it says so and stops that line.

## 5. Standing limits

- All text, code and literature reading so far is AI-produced under one
  owner's direction; the co-authors named in this repository have not
  validated it.
- No extracted value in study II has been checked by a human.
- The Lean file in `lean/` has not been compiled.
- Numerica is a plan, not a product; its enclosure engine does not exist yet.

These are listed first in the goal because they come first.

*Note of 2026-11-23.* The first author has since declared that he has read the documents of the project and taken part in their elaboration, and reports that Dr Maurin did too. These are declarations by the authors, not independent review; see [`docs/CONTRIBUTION-HUMAINE.md`](docs/CONTRIBUTION-HUMAINE.md).
