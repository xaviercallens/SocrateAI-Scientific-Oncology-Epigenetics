# First CellGemma GPU pass: stopped at step S4 by its own negative control

Written 2026-12-04 by a language model (Claude) on `socreateai-agora-hermes-node1`.
Not human-checked. **MODEL PREDICTION**, never an observation. No clinical statement, no advice.

| | |
|---|---|
| Model | `google/cellgemma-e4b`, commit `6212145e0131d3744171739ea5232afc6aaa7c76` |
| Quantisation | **4-bit NF4, UNVERIFIED** (the fidelity gate cannot be run on a T4) |
| Gate file | `protocol/GATES-T4-CELLGEMMA-PHASE2.md`, committed before any call |
| Runner | `sim/t4_cellgemma_runner.py`, sha256 `dd8b45cd…fddf73a`, committed before any call |
| Output | `results/t4_cellgemma_controls_20261204.json` |
| Grade | **E0** (writer-reported). No ledger row. No slot above `PRIOR`. |

## Verdict

**The run is uninformative and stopped at its first row, as the pre-registered rule required.**

`P2N_01` is the negative control: knockdown of `OR1A1`, an olfactory receptor, in K562, where it is
not expressed. Nothing should happen. The model named **4,044 genes** (2,031 up, 2,013 down),
`max |z| = 11.94`, `max |residual| = 1.2251`, and therefore **cleared the mean-shift rival gate**.
Gate file section 3: `FALSE_POSITIVE_ALARM`, the run is uninformative and stops. It stopped. No
target row and no known-answer row was sent.

Nothing here says CellGemma is a bad model. It says **this configuration, under these gates, cannot
tell a real perturbation from a nonsense one**, so no output of it may be believed.

## What the model actually emitted, which is the interesting part

The first tokens of the response to the nonsense perturbation:

```
+HBZ -H4C3 +BLVRB -CDC45 +HBA1 -H1-4 +GYPB -IPO9 +HBG2 -H2AC12 +HBG1 -H1-3
+FAM83A -H1-5 +HEMGN -RRM2 +SLC7A8 -PRDX3 +ALAS2 -RAB27A +GSTP1 …
```

This is not noise. Up: `HBZ`, `HBA1`, `HBG1`, `HBG2` (haemoglobins), `BLVRB`, `GYPB`, `HEMGN`,
`ALAS2`, `SLC25A37` — the erythroid differentiation programme of K562. Down: `H4C3`, `H1-4`,
`H2AC12`, `H1-3`, `H1-5` (histones), `CDC45`, `RRM2` — replication and proliferation.

So the model returned a **coherent, canonical K562 differentiation signature in answer to a
perturbation that carries no information**. The most economical reading is that the response is
dominated by a prior over what K562 cells do, not by the perturbation. A negative control is
exactly the instrument that detects this, and it did.

## This also invalidates the S5 known-answer design, not only the S4 outcome

Measured on the **negative control** row:

| axis | genes scored | mean residual |
|---|---|---|
| proliferation | 10 | **-0.2517** |
| interferon | 2 | -0.0751 |
| PRC2 targets | 1 | +0.1097 |

`KA-T4-01` (gate file section 4) asked for `residual_delta_prolif < -0.15` after **MYC** knockdown,
as the positive control. The negative control already gives **-0.2517**, which satisfies that
criterion. `KA-T4-01` would therefore have "passed" on a nonsense input: it is **not diagnostic**,
and a run that had skipped S4 and gone to S5 would have recorded a false success. The sequencing
rule in the plan — controls before known answers — is what prevented that, and this is the first
time in the programme it has demonstrably prevented anything.

## Two defects in my own work, found by this run and recorded rather than repaired

**1. The rival gate as I operationalised it is too permissive to be a test.** The runner's rule is
"at least one named gene with `|z| >= 2.0` and `|residual| >= 0.15`". With 4,044 named genes and
`MAD = 0.1026`, the `0.15` floor sits at about 1.5 MAD, so some gene clears it essentially always.
The gate file left the aggregation rule open and the runner fixed it; the choice was poor. **It is
not being changed now.** The gate file says thresholds cannot move once outputs exist: changing one
voids these outputs and requires a re-run, and tuning a threshold after it has failed is the exact
defect D28 recorded and this programme exists to prevent. The fix belongs in a new, owner-reviewed
gate commit, before the next call. A sketch, for that discussion and not for use here: score the
*fraction* of named genes clearing the floor against the fraction a scrambled-target run produces,
and cap the number of genes a row may name before it is declared uninformative.

**2. The lineage-marker rank I published is not reproducible.** The gate file records `HBG1` at
rank 281 on `k562` cell 0; this run's own header reports **286**. Cause found: **23 genes share
`HBG1`'s exact expression value** (1.8823750019073486) and `np.argsort` is not stable, so `HBG1`
can land anywhere in ranks 275 to 297. The *gate verdict* is unaffected — both numbers are far
inside the top 1,000, and `HBG2` (rank 89, 2-way tie) likewise — but a programme that measures
itself by bit-reproducibility should not print an unreproducible rank. Fix: `kind="stable"`, in the
same future commit.

## What this run does not and cannot say

- **It cannot attribute the failure to CellGemma rather than to its 4-bit quantisation.** The
  fidelity gate (`r >= 0.95` against a 16-bit reference) is the instrument that would separate
  those two, and it cannot run on a T4: 16-bit weights are 14.40 GiB against ~15 GiB. A prior-
  dominated, perturbation-insensitive response is a known failure mode of aggressive quantisation.
  Until a CPU or larger-GPU 16-bit reference exists for ten reference perturbations, "the model
  does this" and "NF4 does this" are **not distinguishable here**. Every row stays labelled
  `UNVERIFIED`.
- It says nothing about any tumour, any incidence, detection or survival, or any person.

## What OrgaGemma gets from this run: nothing

`results/ext_d26_orgagemma_v0_facts.md` states that OrgaGemma v0 uses analytical baseline rules
"pending GPU execution of CellGemma-e4b (Horizon B) to populate the frozen amortized
state-transition table". **That table cannot be populated from this run.** Feeding an uninformative
pass into the tissue layer would propagate a prior dressed as a prediction, and OrgaGemma's own
recorded defect (D28: a benchmark threshold changed after it failed) is the same family of error.

OrgaGemma's blocking precondition is therefore unchanged by GPU access, and it is not a GPU
problem: freeze its benchmarks and commit its knowledge-graph file, which is still absent from the
repository, before any CellGemma-derived table is wired in.

## Hardware record

The owner authorised freeing the shared T4. `llama-server` (pid 1775, `hivemind-bee-stars`, port
8294) was stopped; `docs/T4-GPU-SERVICE-RESTORE.md` holds the exact restart command.
`/opt/hivemind/t4/` was not touched. The runner capped itself at 9,000 MiB via PyTorch, so the
`AGENTS.md` 4,300 MiB floor held with margin throughout: **minimum free VRAM observed 8,365 MiB**.
Placement: 48 modules on the GPU, the 5.65 GiB Per-Layer Embedding table gathered on the CPU, its
equivalence to the reference lookup asserted **exact** (`max_abs_diff = 0.0`) before the first call.

An earlier probe of mine, written without a cap or a watchdog, drove free VRAM to 773 MiB, below
the floor. It was stopped and `llama-server` survived intact. That is why the cap is now enforced
by PyTorch rather than requested from accelerate.
