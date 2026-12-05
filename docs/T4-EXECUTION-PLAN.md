# Preparing a first GPU run (T4, 16 GB) with CellGemma: plan, gates and place in the layers

*Drafted 3 December 2026 by a language model (Claude) at the owner's request. Not reviewed by a human.
Preparation only: nothing in this file has been run. No clinical statement, no dose, no advice.
Spending money on a GPU, registering a test and running one are owner decisions.*

Readiness check (CPU only, no network, no model call): `python3 -P sim/t4_readiness_check.py`.

## 1. What exists and what does not

| Item | State | Source |
|---|---|---|
| Model audited | `google/cellgemma-e4b`, Hugging Face commit `6212145e…`, licence apache-2.0, ungated, `Gemma4ForCausalLM`, 7,730,531,370 parameters stored in BF16, 42 layers, 13 expression decoders | `results/ext_d5_cellgemma_virtual_cell_integration.md` (audit of 2 Dec 2026; **re-check the commit on the day of the run**) |
| Usable prompt length | 16K tokens (the model card). 131,072 is a configuration field, not the usable length | D5 corrections |
| Perturbation panel | 45 rows: 36 flagged runnable, 7 flagged **do not run** (gene perturbation sent to a cytokine or clinical decoder), 2 unverified | `results/ext_d12_cellgemma_phase2_panel.psv`, D12 corrections |
| Essentiality guard | 4 of 29 genes pan-essential (excluded from any calibration) | `results/ext_d16_depmap_essentiality_panel.psv` |
| Runner script | **Does not exist in the repository.** The earlier "runner" and its 7/7 self-test stayed in a writer's scratch folder | D12, D19 corrections |
| Any inference run | **None, ever.** Time "15 to 25 minutes" and cost figures are unmeasured estimates | D19 corrections |
| OrgaGemma network | A synthetic lattice model (225 cells per organ); its knowledge-graph file is not in the repository; one benchmark threshold was used to change the model after it failed | D26 to D28 corrections |

The inference code is deliberately **not** written here. The model's calling interface was not verified in this
session, and a runner written from memory would be the defect this programme exists to prevent. It is written on
the GPU machine against the model card of the pinned commit, then committed before the first real call (step S3).

## 2. Hardware arithmetic (computed, not measured)

- BF16 weights: 7,730,531,370 x 2 bytes = 15.46 GB = 14.40 GiB. A T4 exposes about 15 GiB. With activations and
  the decoders this does **not** fit safely.
- 4-bit (NF4) weights: about 3.9 GB if every tensor is quantised, more if embeddings stay in 16 bits. Fits.
- Consequence: the planned "NF4 against BF16 fidelity gate" cannot be run on the T4 alone. The BF16 reference for
  the ten reference perturbations must come from CPU (slow) or from a larger GPU. Until it exists, every T4 output
  is labelled *unverified quantisation*.

**Correction, 2026-12-05 (owner-approved).** The two statements above about the T4 were wrong in practice. PR #142
ran the 16-bit model on the T4 holding about 11.7 GiB (not "does not fit"), and its fidelity gate **ran and
failed** (r 0.359 against the 0.95 required). The "cannot be run on the T4 alone" consequence is therefore
withdrawn: the gate can be run, and it did not pass. The arithmetic in this section stays as a computed lower
bound, not a measurement.

## 3. Rules fixed before the run (method v2)

1. **Data kind stated first (M1).** Every output file opens with: MODEL PREDICTION, model id and commit,
   quantisation, decoder, date. A prediction is never called an observation.
2. **Thresholds have a date (M9).** The gates below are committed, alone, before the first real call:
   mean-shift rival (|z| >= 2.0 and |residual log fold change| >= 0.15), quantisation fidelity (r >= 0.95 on ten
   reference perturbations), pan-essential exclusion, lineage-marker check. These values are the earlier writer's
   proposals; the owner fixes or changes them at that commit, not after.
3. **A null that can fail (M2, M5).** Before any target row: the 4 negative-control rows and a set of scrambled
   or non-expressed targets are run. The run continues only if the gates **reject** them. If a negative control
   passes the gates, the run is *uninformative* and stops.
4. **Known answers first (M3).** A short list of perturbations with a published measured response in the same
   cell line is fixed in advance by a session that will not see the outputs first; the run is informative only if
   the model recovers their direction. This is the positive control.
5. **Count the tests (M7).** The manifest states how many rows were sent, how many returned, how many passed each
   gate. Nothing is dropped silently.
6. **Rows flagged False are not sent.** The 2 unverified rows are sent only after the decoder documentation is read
   and the flag is changed in a commit.
7. **No NHANES outcome is read (rule P0).** No output is fitted against pooled survey outcomes.
8. **Status.** Outputs are grade E0 (writer-reported) until another session reproduces them from the manifest (E2).
   They never create a ledger row, never raise a slot above PRIOR, and enter the layers only as a data request.

## 4. Steps

| Step | What | Who decides | Stop rule |
|---|---|---|---|
| S0 | `sim/t4_readiness_check.py` on the laptop: panel hash, runnable rows, arithmetic | main session | any FAIL |
| S1 | Re-audit the model card: commit, licence, decoder list, prompt format; note differences from 2 Dec | main session | commit changed and interface differs: return to the owner |
| S2 | Commit the gate file (thresholds, controls, known answers), alone | **owner** | none |
| S3 | On the GPU machine: write the runner against the model card; commit it with its hash before any real call; run its self-test on mock data | main session | self-test fails |
| S4 | Negative controls and scrambled targets | **owner** authorises spend | a control passes the gates: uninformative, stop |
| S5 | Known answers | | fewer than the pre-set number recovered: uninformative, stop |
| S6 | The runnable rows of the panel, one decoder at a time | | out-of-memory twice: stop, report |
| S7 | Manifest (inputs, hashes, counts), then an independent session re-runs a sample from the manifest | main session | mismatch: outputs stay E0 |

Colab or a cloud VM are both possible; the choice, the account and the cost are the owner's.

## 5. Where the outputs would go: five levels, six layers

| Level | Instrument today | Layer | Honest status |
|---|---|---|---|
| Molecular | Methylation switch (kernel-checked at one point and on a symmetric slice); CellGemma predictions (planned) | L1 `l1_epigenetic_state` | model not fitted to data; predictions not yet run |
| Cell and clone | Two-stage model C2; test E51 registered, not run | L1 `l1_clonal_core` | fitted, not a mechanism; 0 of 10 unit validations pass |
| Tissue network | OrgaGemma lattice | L2 (proposal) | simulated; needs benchmarks frozen before the model is touched |
| Organ | 40 cancer cards; colorectal fitted | L2 | 33 cards from abstracts, unread by a human |
| Population | Registered tests on public surveys and trials; exploratory cohort reads (TCGA, METABRIC, CPTAC, MSK-MET, treated cohorts, cell lines) | L5, intake | mostly negative; exploratory reads uncorrected |

Formal proofs (Lean) serve one purpose here: to check properties of a model's formulas (existence of steady
states, monotonicity, identifiability). A theorem that restates a retrieved number checks arithmetic only. Only
model properties, compiled in two environments, can become tier A.

**Understand, detect, prevent, act.** The four aims map to the layers, and each has a gate that is not yet passed:

- *Understand* (L1, L2): a mechanism counts as tested only after a unit validation passes; none has.
- *Detect* (L4): one intended use per test; predictive values only with their prevalence; catalogues are designed,
  not filled.
- *Prevent* (L6): specification only until layer 5 is validated on an independent cohort with a human reviewer.
- *Act* (L3): the survey data hold no treatment variable; treatment entries carry no dose and no rank; the
  mapping of a treatment to a model lever has not passed its validity gate.

A GPU run can add predictions at the molecular level. It cannot, by itself, move any of these four gates.

## 6. What a first run could and could not show

Could show: whether the quantised model separates negative controls from targets under gates fixed in advance;
whether it recovers known perturbation responses in its own training cell lines; which panel rows are worth a
wet-lab or public-data comparison.

Could not show: that a predicted expression change occurs in a tumour; any effect on incidence, detection or
survival; anything about a person.
