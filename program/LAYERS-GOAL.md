# Goal: six layers from general biology to prevention, built as fillable structure (G-L track)

**Drafted 2026-11-28 by a language model, not reviewed by a human.** Owner request (2026-11-28): build layers that can be filled in the future, even without data or certainty: (1) a general biological model, (2) models of how cancer works by type and organ, (3) treatments, conventional, traditional and alternative, (4) diagnostics, biomarkers and analyses, (5) cancer-specific probability estimates, (6) lifestyle, behaviours and diagnostics to prevent or detect early; and a way to invite new data, analyses, cohorts and protocols. Policy: `layers/POLICY.md` (binding). Procedure: `program/LOOP-LAYERS.md`. Extends `program/GOAL.md`; replaces nothing. No clinical claim.

## What this track is
Infrastructure: a typed, validated registry of slots, each with an honest status (EMPTY, DESIGNED, PRIOR, FITTED, VALIDATED_INTERNAL, VALIDATED_EXTERNAL), connected by dependencies, so that any future cohort, assay or analysis has an obvious place to go and an obvious acceptance rule. Existing results (C2 core, colorectal model, aspirin track, treatment reviews) are mapped in as the first filled slots.

## What it is not
Not a risk calculator, not a treatment guide, not a prevention plan for a person. Layers 5 and 6 stay specifications and population scenarios until VALIDATED_EXTERNAL (policy rule 4). Models in layers 1 and 2 are mechanistic readings tested against published patterns, as in G-T.

## Milestones (mechanical, checked by `python3 -P layers/core/validate.py`)
- **GL0** skeleton: manifests for 6 layers and intake, validator and self-test, status page. Done 2026-11-28.
- **GL1** every slot has at least DESIGNED (inputs, outputs, acceptance written) and every cancer in the list has an L2, L4, L5 and L6 card.
- **GL2** PRIOR where sources exist: sources retrieved (PMID or DOI), tier recorded, abstract-only stated.
- **GL3** intake ready: cohort, protocol and analysis templates usable, `layers/intake/*.psv` registries, a value-of-information ranking of open data requests.
- **GL4** (not autonomous) first FITTED slot beyond colorectal, through a registered test (`registered-test` skill), owner gate.
- **GL5** (not autonomous) first VALIDATED_EXTERNAL slot, with an independent human reviewer.

## Owner gates (the loop halts and asks)
Any status above PRIOR; any ledger row; registering a test; contacting a cohort or investigator; any data containing personal information; anything published or pushed; changing `layers/POLICY.md`; releasing any layer-5 or layer-6 output as other than a specification.

## Method families the layers are built to accept
Mechanistic clonal models with ML hybrids (neural or universal differential equations, simulation-based inference); multistate and competing-risk survival; penalised Cox, gradient boosting, deep and random survival models; Bayesian hierarchical and partial-pooling models; conformal prediction for uncertainty; causal inference (target trial emulation, g-methods, TMLE, Mendelian randomisation); multi-cancer early-detection classifiers on cfDNA methylation and fragmentomics; imaging and digital-pathology models; Bayesian experimental design and active learning for new data; federated analysis and differential privacy for cohorts. Each has a declared failure mode in `layers/L5_risk_estimation` before use.
