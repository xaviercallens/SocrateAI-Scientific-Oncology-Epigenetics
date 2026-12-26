# Socrate framework: the method in one page, and seven layers from sample to verdict (December 2026)

*English translation of `docs/FRAMEWORK-SOCRATE-2026-12.md`, written on 2026-12-13 by a language model (Claude), at the request of the head of the laboratory (Socrate AI Lab, an independent French non-profit association under the law of 1901). Not human-checked; the translation has not been checked by a human either. If the two versions differ, the French one is the reference. Research only: no diagnostic or therapeutic recommendation, no health advice. This document agrees with `docs/JOURNAL-SOCRATE-2026-12.md` (six-step loop, seven layers C0 to C6). Section 4 reports a computation made on 2026-12-12; sections 5 and 6 are proposals.*

## 1. The method in one page

**In one sentence: the rule is written before the result is looked at.**

### 1.1 The loop

| Step | What is done | What it prevents |
|---|---|---|
| 1. Rule | The question, the numerical threshold and the way to conclude are written. They are committed before the computation. | choosing the criterion afterwards |
| 2. Hash | The script is frozen by its hash (sha256: change one letter and the hash changes). | changing the test without it showing |
| 3. One run, one analysis | The run is launched once. The result file is read once. | re-running until the result pleases |
| 4. Three rivals | The result is compared with **matched chance** (a randomly drawn object that resembles the real one), with the **wrong object** (the prediction made for another gene) and with a **baseline without the model** (an observed mean, the text alone). | taking a generic effect for knowledge |
| 5. Publish | A failure is published like a success, with its numbers and its limits. | keeping only what works |
| 6. Next | What the result allows next, or what it closes, is written down. | making the same mistake twice |

### 1.2 One complete example, taken from the repository

**Question.** Does a cell model (CellGemma) help to predict the effect of silencing a gene in human stem cells (iPSC), when it is given three control cells instead of one?

| Step | In this example | File |
|---|---|---|
| 1. Rule | Prediction = 0.8 × observed mean of a bank of 180 knockdowns + 0.2 × model. Pass if the mean gain in correlation, over 80 knockdowns, is at least +0.0035 and the lower end of the 95 % interval is above 0. | `protocol/CELLGEMMA-BLEND-IPSC-CTX3-PREREG.md` |
| 2. Hash | Frozen script, sha256 `e7330f9f…` (recomputed on 2026-12-13 on the file in the repository: identical). | `sim/t4_cellgemma_ipsc_ctx3.py` |
| 3. One run, one analysis | 240 rows (80 knockdowns × 3 contexts), 8.6 h on a T4 card. Result file read once. | `results/cellgemma_ipsc_ctx3_20261212_facts.md` |
| 4. Rivals | **Baseline without the model**: the observed mean alone; the gain is measured against it. **Wrong object**: the prediction made for another knockdown gives −0.0462; the real one does better (−0.0358, p 0.005). In this test that draw also serves as **matched chance**: the two rivals are one. | same file |
| 5. Published verdict | **FAIL**: gain −0.0358, interval [−0.0488, −0.0219]. The model alone gives −0.1784. The guard (weight chosen on a validation half) picks a zero weight. | same file |
| 6. Next | Three contexts are worth +0.0066 [+0.0045, +0.0088] more than one: real, small, not enough. The same trial on primary T cells is not recommended. A technical cause was looked for first (length of the answers, decoder): none explains the failure. | `results/decode_length_diagnostic_20261213_facts.md`, `results/guard_replay_20261213_facts.md` |

**What the example shows.** The test failed, and it keeps its value: the rule, the data and the script are frozen, so the next model can be measured on the same slot. In a neighbouring test of the same family (K562 line), matched chance is a true draw: 200 randomly drawn gene priors give +0.0017 against +0.0067 for the model, that is 25 % of the gain (`results/cellgemma_blend_prior_20261210_facts.md`).

### 1.3 The same page, read by four professions

- **Computer scientist.** It is an acceptance test whose criterion is written before the code, whose binary is pinned by its hash, and which may not be re-run until it turns green. The log keeps the failed executions.
- **Geneticist.** It is an experiment with its controls. Matched chance plays the part of the non-targeting guide. The wrong object checks that the signal is specific to the gene. The baseline without the model is what was already known without the machine.
- **Physician.** It has the spirit of a trial whose primary endpoint is registered before enrolment. The difference is large: everything here bears on public data and cultured cells. Nothing is a decision tool, and nothing applies to a patient.
- **AI specialist.** It is a held-out evaluation, with no tuning on the test set and three mandatory baselines. The guard is a weight learned on validation, zero allowed. The model is judged against an observed mean, not against itself.

## 2. The framework in seven layers

Each layer has an input, an output, and a check that can make it fail. A layer cannot silently correct the one before it. The layer names are those of the journal (part 8).

| Layer | Role | State on 2026-12-13 | Check | File |
|---|---|---|---|---|
| C0 Data | samples, perturbations, tissue sections, follow-up | public datasets only; a collection protocol is proposed, not carried out | hashes, "seen or not seen" register | `docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md` (section 5) |
| C1 Frozen bench | test slots that can be replayed on any model | 6 contexts tested (K562, HepG2, Jurkat, CD4+, iPSC, liver); the bench registry does not exist yet | rule written before, one run, one analysis | `protocol/` (one rule file per test) |
| C2 Neural knowledge | predictions and representations of a model (CellGemma) | small gains in K562 and Jurkat; four failures in a row outside these lines | matched chance, wrong object, baseline without the model | `results/cellgemma_ipsc_ctx3_20261212_facts.md` |
| C3 Structure | knowledge graph, topology, graph geometry, latent neighbourhoods | graph in place; co-mutation geometry: holds in two colorectal cohorts, fails on breast; latent space: better than chance, worse than the text | null of the statistic under test; text as a rival | `ontology/`, `results/d234_p1_third_cancer_20261213_facts.md`, `results/cellgemma_latent_probe_20261213_facts.md` |
| C4 Dynamics | equations in time, integrated by a solver | first link laid on 2026-12-12 (section 4) | proved invariants, checked at each output step | `results/switch_dynamics_20261212b_log.txt` |
| C5 Formal | Lean statements on the models and on the verdicts | 44 theorems on the epigenetic switch; 289 `theorem` declarations in all under `lean/` (detail below) | compilation, standard axioms, no `sorry` | `lean/`, `results/lean_gate_*` |
| C6 Verdict | ledger, interval, share of chance, publication | in place; AureliaDB database: 326 experiments, with passes, nulls and refutations stored the same way | review by recomputation, errata | `aureliadb/README.md`, `protocol/AMENDMENTS.md` |

**The Lean count, made on 2026-12-13.** Command: `git grep -c -E '^\s*theorem ' -- '*.lean'` on `main`. Result: 289 declarations in 19 files. No `lemma` declaration, no `axiom`, no `sorry` outside comments.

| Group | Files | Declarations |
|---|---|---|
| Epigenetic switch | `MethylationSwitch` 7, `MethylationThreshold` 3, `MethylationNecessity` 7, `MethylationRegion` 7, `MethylationHistone` 5, `MethylationInvariance` 9, `ToySwitch` 6 | 44 |
| Arithmetic of verdicts | `VerdictArithmetic` | 79 |
| Topological stability | `TopoStability`, `TopoStability_v2`, `TopoStability_v3` (21 each, same statements) | 63 |
| Dual and network models | `DualModel` 26, `NetworkModel` 8 | 34 |
| Knowledge graph | `OncoDSL/Core` 2, `OncoDSL/Data` 9, `OncoDSL/Examples` 6 | 17 |
| Discrete Ricci curvature and Hodge energy | `Geometry/DiscreteRicciAndHodgePrimitives` | 12 |
| Compatibility modules for v4.34.1 | `compat_v4341/PersistentHomologyAndPACBayes` 20, `compat_v4341/RademacherHoeffdingAndStability` 20 | 40 |

Three remarks. (a) This counts declarations, not distinct statements: the three versions of `TopoStability` carry the same 21 statements. (b) `TopoStability.lean` (version 1) did not compile under Lean v4.34.1; six proof errors were repaired on 2026-12-13 without changing the statements (commit `5a365ab`, PR #448). The Ricci and Hodge module was added the same day (commit `0f356a1`). For these two files, compilation is as reported by the commit messages: there is no gate log in `results/`, and this revision did not recompile them. (c) `VerdictArithmetic` checks a comparison of numbers; it checks neither that the numbers are right, nor that the comparison is the registered rule (header of the file).

**What dynamics adds.** The tests of layers C1 to C3 compare states: before and after, with and without. Layer C4 adds **time**: how long a mark holds, at which threshold it flips. It is a simulation. It is worth only what the equations and their constants are worth. Only a measurement can confirm it.

### 2.1 Agent-side tool models: JEPA-BioLM and JEPA-LeanLM (added 2026-12-17)

Neither `JEPA-BioLM` nor `JEPA-LeanLM` is an eighth layer. Both are **cross-cutting neural tools for agents** (**Plane C** in the global Neuro-Bio-Informatics architecture), never biological predictors:

- **`JEPA-BioLM`** (`HiveMind`, `Qwen2.5-Coder-7B` 4-bit LoRA): drafts/checks bioinformatics Python code, gated by `python3 -I` / `pytest` and the `d3e0aeb` contamination list (NBI rule **`F1`**). Cannot improve `CellGemma`. Start checkpoint `85.48`; B1 `78.30` (**FAIL / `NOT_MET`**, unpromoted); B2 36-task post-`d3e0aeb` bank merged in `HiveMind#1183`. See [`docs/JEPA-BIOLM-INTEGRATION-2026-12.md`](JEPA-BIOLM-INTEGRATION-2026-12.md).
- **`JEPA-LeanLM`** (`HiveMind`, `1.54B Q8_0` / `7.6B Q4_K_M`, **CPU-only `0 MiB` VRAM** via Ollama `:11434` / FastAPI `:8094`): drafts Lean 4 proof tactics and ranks formal traps, gated by `lake env lean` + `#print axioms` + SHA-256 statement-lock + human review (NBI rule **`F2`**). `HiveMind` (`bdcf84ec`) receipts: Trap v3 AUROC `0.638` `[0.582, 0.693]` (`tactic_reverse` `0.493`, chance), MiniF2F-Test `pass@1` `12.5%` (`6/48`, `0 sorry`); no Oncology `lean/` run yet. See [`docs/JEPA-LEANLM-INTEGRATION-2026-12.md`](JEPA-LEANLM-INTEGRATION-2026-12.md) and [`sim/jepa_leanlm_bridge.py`](../sim/jepa_leanlm_bridge.py).
- **Full unified architecture:** [`docs/NBI-ARCHITECTURE-2026-12-EN.md`](NBI-ARCHITECTURE-2026-12-EN.md) and [`sim/nbi_architecture.py`](../sim/nbi_architecture.py).

### 2.2 Biological DNA/epigenetic sub-layer: `JEPA-Gene` (`C2-DNA`, added 2026-12-26)

Unlike `JEPA-BioLM` (Python code) and `JEPA-LeanLM` (Lean 4 tactics) in **Plane C**, **`JEPA-Gene`** sits inside biological **layer `C2` (`C2-DNA`, Plane A)**. Grounded in open Apache-2.0 `JEPA-DNA` checkpoints (Larey et al., `arXiv:2602.17162v4`, `NVIDIA-BioNeMo/JEPA-DNA`), it operates on **DNA sequences and CpG/chromatin windows** (`< 500 MiB` FP16 frozen embeddings; `<= 4–6 GiB` `NTv3_8M` LoRA). It is governed by Firewall Guard **`F3b`**: mandatory zero downstream weight whenever it fails to beat the plain `GC + CpG O/E + k-mer` baseline on held-out chromosomes (`chr20–22`), with zero-shot clinical variant scoring (`ClinVar`/`BRCA1`) explicitly excluded (`F5`). See [`docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`](JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md), [`protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`](../protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md), [`sim/jepa_gene_scaffold.py`](../sim/jepa_gene_scaffold.py), and [`lean/JepaGeneInvariants.lean`](../lean/JepaGeneInvariants.lean).

## 3. How a weak result feeds the framework

| Positive result, even weak | Layer | What it allows next | File |
|---|---|---|---|
| gene-specific information in three cell lines: +0.021 (K562), +0.015 (HepG2), +0.047 (Jurkat) against the wrong gene | C2 | give C4 a first estimate of the effect of a knockdown, to be checked | `results/t4_confirm_k562_20261207_facts.md`, `results/hepg2_cellgemma_20261208_facts.md`, `results/jurkat_cellgemma_20261209_facts.md` |
| blend +0.0067 on K562, +0.0086 on Jurkat | C2 | a recipe for guarded use, portable to the next model | `results/cellgemma_blend_prior_20261210_facts.md`, `results/cellgemma_blend_secondary_jurkat_first_run_20261210_facts.md` |
| three contexts are worth +0.0066 more than one (iPSC), inside a test that fails | C2 | a usage setting to keep, without presenting it as a pass | `results/cellgemma_ipsc_ctx3_20261212_facts.md` |
| latent space: rho +0.046, better than chance, below the text (0.094) | C3 | the text becomes the rival to beat in every latent test | `results/cellgemma_latent_probe_20261213_facts.md` |
| colorectal replication in SYSUCC (p 0.015 against random panels) | C3 | a first candidate graph on which to put a dynamics | `results/d234_p1_panel_null_20261212_facts.md` |
| OrgaGemma v5: +0.029 AUROC on held-out patients | C2, C3 | a score to link to the statistical model (follow-up) | `results/orgagemma_v5_holdout_d235_20261210_facts.md` |
| switch: at most one steady state for θ ≤ 2/3, proved | C5 | a qualitative prediction that C4 reproduces (section 4) and that an experiment could test | `lean/MethylationThreshold.lean` |

**Negative results feed the framework in the same way.** Breast fixes a limit of the co-mutation geometry: difference 0.000, p 1.0, because none of the edges chosen on one half of the patients exists in the other half (`results/d234_p1_third_cancer_20261213_facts.md`). Primary cells fix the limit of the model (`results/cellgemma_cd4_blend_20261211_facts.md`). Each remains a slot of the bench.

**Replaying other people's papers goes through the same loop.** Two papers of 2026 were replayed on their public data. First paper (bacteria and MR1): five genes confirmed against chance (p 0.0001); figure reproduced with a negative-binomial test (98 genes); the statement "MR1 mRNA expression was not affected" is not confirmed (log2 −0.454, about 27 % less) (`results/mait_enterococcus_replay_20261212_facts.md`, `results/mait_nb_replay_20261213_facts.md`). Second paper (neural signature, lung cancer): score 0.741 against 0.530 for 10,000 random panels, share 0.0004 (`results/nrts_replay_20261213_facts.md`). These are statements about datasets, not about care.

## 4. First link of the dynamics layer (computation of 2026-12-12)

**Object.** The three-state methylation model of the repository, with a factor θ on the four methylation rates (θ < 1: writer enzymes reduced).

**Solver.** `numerics/cvode_switch_dynamics`: CVODE (BDF method) from the Rust port rusty-SUNDIALS, version `122b6e8`, like the example `numerics/cvode_methylation`.

**Lean module.** `lean/MethylationInvariance.lean`, 9 theorems, compiled on Lean 4.34.1 (0 error, standard axioms). On each face of the domain, the velocity does not point outwards. There is no steady state on two of the faces. Each component of the velocity is bounded. This module **does not prove** that the domain is invariant under the flow (Nagumo's tangency theorem, taken from the literature).

**Four run-time checks**, each backed by a Lean statement:

| Check | Lean statement | Result |
|---|---|---|
| the trajectory stays in the domain | `inward_u`, `inward_m`, `inward_h` | passes (smallest coordinate +0.00057) |
| the velocity stays within its bounds | `F1_bounds`, `F2_bounds` | passes |
| at θ = 1, arrival at the two proved states | `witness_steady` | passes (gaps 1.3e-9 and 6.0e-9) |
| at θ ≤ 2/3, both starts arrive at the same state | `unique_low_writer` | passes (5 values of θ) |

**What the simulation shows in addition.** Two final states at θ = 1.03, 1.00 and 0.97; one at 0.95 and below. This is consistent with the exact computation in the repository: flips near θ ≈ 0.9574 and 1.0372 (`results/threshold_log.txt`). In this model, memory holds only in a narrow window of θ. It is a property of these equations with these constants, chosen for exact arithmetic and not for realism.

**A limit found on the solver.** At relative tolerance 1e-8 and tighter, the first simulation stopped on a solver error (`ErrTestFailure`, `results/switch_dynamics_20261212_log.txt`). Diagnosis the same day: the solver's output mode shortens the step at each output time. With interpolated output, the simulation completes at 1e-10 and the four checks pass (`results/switch_dynamics_20261212b_log.txt`). The solver itself is not fixed. A limit already known: the real error reached 7.8 times the tolerance on this model (`results/solver_error_log.txt`).

## 5. Towards a next-generation solver: proposed steps

| Step | Content | Criterion | State |
|---|---|---|---|
| D1 | 2-variable switch, Lean checks at run time | 4 checks pass, identical output on two executions | done |
| D2 | diagnose the failure at tight tolerance; fix the solver; compare with an independent integrator | same answer at 1e-6, 1e-8, 1e-10 | partly: diagnosis and workaround done; solver fix and independent integrator to do |
| D3 | a posteriori enclosure: a computed error bound, with the lemma that justifies it proved in Lean (used in prose today) | the bound contains the reference solution | to do |
| D4 | link C2 to C4: translate the predicted effect of silencing a writer enzyme into a value of θ, register the prediction, then compare it with a public measurement | test registered before | to do |
| D5 | tissue: the same switch on a graph of neighbouring cells (large stiff system, sparse Jacobian) | per-cell invariants checked | to do |
| D6 | population: link the flip time to the cell model of the statistical track (r, g, rho) | one parameter fixed from outside, registered test | to do |

**General rule (rule A10 of the addendum in the Organon repository, `protocol/ORGANON_PROTOCOL_ADDENDUM_2026-12.md` in that repository).** Every dynamic simulation carries run-time checks backed by proved statements. A check that fails points to a solver or transcription error, never to a result.

## 6. Split between the three repositories (all public on 2026-12-13)

- **Oncology and epigenetics** (this repository): this document, the solver program, the log of the computation, the results.
- **Genetic**: the seven Lean modules of the switch, including `MethylationInvariance.lean` (folder `formal/Epigenetics/` of that repository).
- **Organon**: rule A10 and rules A1 to A9.

## 7. Limits

Two variables, a single model, unrealistic constants. "Closer to the living" remains an aim: nothing in layer C4 has been compared with a measurement. Steps D3 to D6 are not started; D2 is only partly done. The bench registry (C1) does not exist. The example of section 1 is a single test. It is not known whether the model saw this iPSC dataset during training: it was deposited before the model's release, and the files of the repository do not agree on this point (`results/cellgemma_ipsc_blend_20261212_facts.md`: "unseen by us", not proven unseen by the model; `results/cellgemma_latent_probe_20261213_facts.md`: "probably seen"). The Lean proofs have been read by no human. Written by the model that made part of the computations: this is not an outside view.
