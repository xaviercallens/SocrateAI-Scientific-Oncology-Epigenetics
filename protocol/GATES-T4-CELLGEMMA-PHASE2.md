# Gate file for the first CellGemma GPU pass (step S2)

Fixed 2026-12-04. This file is committed **alone and before any model call**, as step S2 of
`docs/T4-EXECUTION-PLAN.md` requires. Nothing had been run against the model when it was written.

## 0. Who fixed these values, and what that means

Step S2 is an owner decision. The owner's instruction for this session was `continue in autonomie`,
given in reply to a message that listed S2 as a blocker. **That is an instruction to proceed, not a
statement that the owner reviewed each number below.** The values in sections 2 to 5 are therefore
the previous writer's proposals, carried over verbatim and dated, except where section 6 records a
change forced by something measured in the model files.

Consequence, stated plainly: this file fixes the thresholds *in time* (they cannot be moved after
outputs exist), but it does not make them owner-reviewed. **The owner should read sections 2 to 6 and
either confirm them or replace them in a new commit.** If they are changed after any run, every
output produced under this version is void and must be re-run, not re-scored.

The session that fixed these values had seen no model output, because none exists.

## 1. Pinned subject

| Item | Value |
|---|---|
| Model | `google/cellgemma-e4b` |
| Commit | `6212145e0131d3744171739ea5232afc6aaa7c76` |
| Licence | apache-2.0, ungated (re-checked 2026-12-04) |
| Hub last modified | 2026-12-01 13:21:17 UTC |
| Local copy | `<data-disk>/cellgemma_hf/cellgemma-e4b-6212145e` |
| Panel | `results/ext_d12_cellgemma_phase2_panel.psv`, 45 rows |
| Essentiality table | `results/ext_d16_depmap_essentiality_panel.psv` |
| Hardware | Tesla T4, 15,360 MiB total, shared with a running `llama-server` |

## 2. Mean-shift rival gate (carried over verbatim)

A target row **clears the rival** only if both hold:

- `|z| >= 2.0`
- `|residual log fold change| >= 0.15`

`z` and the residual are computed against the dataset-wide mean-shift prediction
(`max(0, control + mean_delta_global)`), which is the model's own baseline, not against zero.
A row that does not clear the rival is recorded as *not distinguishable from the mean shift*. It is
never reported as a negative biological finding.

## 3. Negative controls (carried over verbatim)

The four `P2N_*` rows run first, before any target row:

| id | target | decoder | alarm |
|---|---|---|---|
| P2N_01 | OR1A1 | k562 | FALSE_POSITIVE_ALARM if it clears the rival |
| P2N_02 | OR1A1 | hepg2 | FALSE_POSITIVE_ALARM if it clears the rival |
| P2N_03 | GAPDH | k562 | OFF_AXIS_LEAKAGE_ALARM if the epigenetic or antigen axis delta exceeds the axis targets |
| P2N_04 | DMSO_VEHICLE_NULL | tahoe | FALSE_POSITIVE_ALARM if it clears the rival |

**Stop rule.** If any negative control clears the gates, the run is *uninformative* and stops. The
outputs are kept and reported as a failed null, not discarded.

Known weakness, recorded rather than fixed: `GAPDH` is flagged `PAN_ESSENTIAL_CONFOUNDER` in
`ext_d16_depmap_essentiality_panel.psv` (K562 effect -1.97). A pan-essential gene is a poor null,
because a real transcriptional response to knocking it down is expected. P2N_03 is therefore read
only as an *off-axis leakage* check, never as a null that licenses the run. D99 found four of five
housekeeping controls to be proliferation-loaded; this is the same defect, and it is not repaired
here.

## 4. Known answers, fixed before any output exists (step S5)

Restricted to `k562` and `tahoe`, the only two decoders with native bundled controls in
`controls_sample.json`. Substituting another decoder's controls is forbidden (D12: it miscalibrates
the decoder's `BatchNorm1d`).

| id | perturbation | decoder | expected direction | basis |
|---|---|---|---|---|
| KA-T4-01 | MYC knockdown | k562 | proliferation/ribosome-biogenesis residual **down**, `residual_delta_prolif < -0.15` | Replogle 2022 K562 CRISPRi; already the panel's `P2C_05` hard sanity check |
| KA-T4-02 | JAK1 knockdown | k562 | interferon-response genes (incl. `STAT1`) **down** | canonical JAK-STAT dependency; panel `P2B_09` |
| KA-T4-03 | EZH2 knockdown | k562 | PRC2 target genes **up** (de-repression) | PRC2 loss-of-function; panel `P2A_03` |
| KA-T4-04 | Panobinostat 0.5 uM | tahoe | `CDKN1A` **up** | HDAC inhibition induces p21; the model card's own worked example |
| KA-T4-05 | Decitabine | tahoe | sign concordant with DNMT1 knockdown (`P2A_06`) | both reduce DNMT1 activity; panel `P2A_17` concordance pair |

**Pre-set pass number: 4 of 5.** Fewer than 4 recovered: the run is *uninformative* and stops at S5.
The remaining panel rows are not sent.

This list was fixed by the same session that writes the runner, which the plan's step S5 asks to
avoid ("fixed in advance by a session that has not seen the outputs"). The session has seen no
outputs, so the *temporal* condition holds; the *independence* condition does not. Recorded as a
known weakness of this run, not as a satisfied requirement.

## 5. Lineage-marker check (carried over, made concrete)

The bundled `k562` control cell must look like K562 (erythroleukemia) before any prediction is
trusted. Measured on cell 0 of `controls_sample.json`, 2026-12-04, before any model call:

- `HBG2` rank 89 of 18,238, expression 3.123
- `HBG1` rank 281, expression 1.882
- `GATA1` rank 2,859, expression 0.607 — **outside** the top 1,000 sent in `Source:`

Gate: both `HBG1` and `HBG2` must appear in the top 1,000 ranked baseline genes. They do.
`GATA1` is *not* part of the gate, because it is not in the top 1,000 and so is not in the prompt.

## 6. Quantisation fidelity: NOT RUNNABLE on this hardware

> **CORRECTION APPENDED 2026-12-04, after the S4 outputs existed.** The heading and the paragraphs
> below are left exactly as pre-registered, because a pre-registered file is a record of what was
> decided and when, not a document to tidy up. But its conclusion **no longer holds**, and the
> write-up of any later pass must say so.
>
> The arithmetic below is not wrong. What changed is a **premise**, by owner decision. Section 6
> computes a usable budget of about **5,790 MiB** from two conditions: the T4 is shared with a
> running `llama-server` holding 4,821 MiB, and `AGENTS.md` requires 4,300 MiB free at all times.
> Under those conditions 16-bit was genuinely impossible, and this section was right.
>
> On 2026-12-04 the owner authorised stopping the HiveMind inference services for this work. With
> the GPU freed, the budget is about **14.5 GiB** rather than 5,790 MiB. Combined with this
> section's own key finding — that the 5.65 GiB Per-Layer Embedding table can live on the CPU with
> a gather proved *exactly* equivalent — the weights that must be resident are
> `7,730,531,328 - 3,034,644,480 = 4,695,886,848` parameters, **8.75 GiB in 16-bit**, which fits.
>
> So the gate **is** runnable, as `--device gpu-bf16` in `sim/t4_cellgemma_fidelity.py`. The
> v2.0.0 release notes repeat the "cannot be run on the T4" claim and are **superseded** on this
> point. Two honest caveats: the comparison had not completed at the time of writing, because the
> T4 is shared with other tenants that are not HiveMind and must not be stopped; and the 16-bit
> run requires the `AGENTS.md` floor to be suspended, which is permitted only with a stated reason
> and only while no other process holds the GPU, both checked in code.
>
> Consequences 1 to 4 below stay in force for **every S4 output of this run**, which was produced
> in 4-bit with no reference. They are not retroactively lifted by a later comparison.

The proposed gate was `r >= 0.95` against a 16-bit reference on ten reference perturbations. It
**cannot be run here**, and no substitute is accepted.

Arithmetic re-done against the downloaded files rather than carried over:

- **The plan's parameter count is correct. An earlier version of this section said it was wrong;
  that claim was mine and it was false.** Instantiating the config under
  `accelerate.init_empty_weights` and summing `named_parameters()` gives **7,730,531,328**
  parameters, which is the plan's 7,730,531,370 to within 42 (one per layer, a counting detail).
  At 7,730,531,328 parameters the shards are **exactly 2.000 bytes per parameter**
  (7,730,531,328 x 2 = 15,461,062,656 against a reported `total_size` of 15,461,062,740, an
  84-byte header difference). The plan's 14.40 GiB is right, and right for the right reason.
- What misled me: `model.safetensors.index.json` reports `total_parameters = 8,453,065,728`. The
  excess over the instantiated count is **722,534,400, exactly the size of `model.embed_tokens`**.
  `tie_word_embeddings` is `true`, so the index counts the tied embedding twice, once as the
  embedding and once as the head. Dividing the byte total by that inflated count is what produced
  the bogus "1.83 bytes per parameter". The lesson is the ordinary one: an index field is a claim
  about a file, not a measurement of a model.
- 14.40 GiB of 16-bit weights does not fit a T4's ~15 GiB with activations. Unchanged.
- On this host the T4 is **shared**: 4,821 MiB are held by a running `llama-server`, and
  `AGENTS.md` requires at least 4,300 MiB free at all times. The usable budget is therefore about
  **5,790 MiB**, not 15 GiB. This is tighter than the plan assumed, and tighter than 4-bit
  weights plus un-quantised embeddings.
- **The binding constraint is not the weight total but one module.**
  `model.embed_tokens_per_layer` is 3,034,644,480 parameters = **5.65 GiB in 16-bit**, and
  `model.embed_tokens` a further 1.35 GiB. bitsandbytes quantises `nn.Linear`, not embeddings, so
  those 7.0 GiB stay 16-bit whatever the quantisation setting. 5.65 GiB alone exceeds the
  5,790 MiB budget, and the table is in `_no_split_modules`, so it cannot be divided.
  Consequence: `device_map="auto"` places **the entire model on the CPU** (measured:
  `infer_auto_device_map` returns `cpu` for every module at both a 5,000 MiB and a 4,000 MiB cap).
  An explicit device map is therefore required: the Per-Layer Embedding table on the CPU, the 42
  decoder layers and the head on the GPU in NF4. Per-layer lookups transfer about 21 KiB per
  decode step, which is negligible; the alternative, running the decoder layers on the CPU, is not
  a GPU run at all.

Consequences, binding on every output of this run:

1. Every output file and every row carries `quantisation: 4-bit NF4, UNVERIFIED`.
2. No output may be compared to any 16-bit number, including the model card's benchmark table.
3. A VRAM watchdog stops the run if free memory falls below 4,300 MiB. The plan's "two
   out-of-memory events" rule is replaced by **any headroom breach stops the run**.
4. The fidelity gate stays open. Closing it needs a CPU or larger-GPU 16-bit reference, which is
   a separate owner decision.

## 7. Rows that are not sent

- The 7 rows flagged `perturbation_type_matches_decoder == False` (`P2B_03` to `P2B_08`, `P2B_11`).
  Independently re-confirmed 2026-12-04 against the downloaded `controls_sample.json`: `B2M` and
  `HLA-A` are **not in the k562 gene list at all**.
- The 2 rows flagged `UNVERIFIED` (`P2B_02`, `P2B_12`).
- Any row whose decoder has no native bundled controls (`hepg2`, `parse`, `tisch`, `sciplex`,
  `emeraldbay`) until a native pseudobulk baseline is supplied. This currently includes the
  negative control `P2N_02` (OR1A1 on hepg2), so section 3 runs with 3 of its 4 controls.
- `DNMT1`, `UHRF1`, `MYC` and `GAPDH` are flagged `PAN_ESSENTIAL_CONFOUNDER` and are excluded from
  any calibration. `MYC` is still used as the KA-T4-01 known answer, which is a deliberate
  exception: it is a direction check, not a calibration.

## 8. Status of anything produced under this file

Grade E0 (writer-reported) until another session reproduces it from the S7 manifest. No ledger row,
no slot above `PRIOR`, entry into the layers only as a data request. Every output opens with
`MODEL PREDICTION`, the model id and commit, the quantisation, the decoder and the date. A
prediction is never called an observation.
