Pre-registered negative result. No biological data, no clinical recommendation.
All empirical results come from simulation.

## The gate is not cleared

Version 2 set a gate: before touching real data, demonstrate one effect regime
where a persistent-homology descriptor beats a baseline that uses no topology.

| Effect class, realistic counts | Topology | Topology-free baseline |
|---|---|---|
| Module strength (70 % reactivated) | 0.07–0.27 | **0.88** |
| Loop (18 % disrupted, 120 studies) | 0.74 | 0.72 |

Clearly dominated on module-strength effects — the class to which gene
reactivation by a hypomethylating agent belongs. Statistically indistinguishable
on loop effects (difference +0.03, SE of the difference 0.065).

Version 2 had reported detection from 4 % disruption against 18 % for the
baseline. That advantage was an artefact of the Gaussian generative model.

This is **non-superiority**, not inferiority.

## The diagnostic chain

43 % false positives under the null at a nominal 5 % level. Three hypotheses:

- **H-A** batch effect confounded with arm — **refuted** (0.48 without batch vs 0.43 with)
- **H-B** per-arm normalisation — **refuted** (all three variants invalid, gold standard included)
- **H-C** the simulation's null was not a null — **confirmed** (shared plane 0.03, independent 0.55)

> A generative model whose two arms differ by construction produces an
> appearance of invalidity in the method under test. Undetectable without an
> explicit calibration check.

This invalidates §5.4 of version 2.

## What survives

- Lean 4 formal layer: Vietoris–Rips input stability, no `sorry`, no added axiom; includes a proof that no Lipschitz constant exists for the √ conversion (exact modulus √ε, up to 44× amplification near ρ = 1)
- β₁ refuted as a dysregulation index across all 108 configurations swept
- Class-1 domination confirmed on realistic counts

## Both language editions

- `paper/en/tda_oncogenomics_v3_en.pdf` — 11 pages
- `paper/fr/tda_hma_positioning_v3.pdf` — 12 pages

Same figures, same numbers; both read the same `results/*.json`.

## Why pre-release

1. **The Lean proofs are not compiled.** Statements passed randomised
   counterexample search (4.5 × 10⁵ draws, no counterexample, both constants
   attained) — that is not verification. Procedure and acceptance criteria in
   `docs/README-depot-zenodo.md`.
2. **Dr Maurin has not signed off** the non-therapeutic scope callout.
3. **Contributions and generative-AI declaration** incomplete.

Promote to a full release once all three are closed.
