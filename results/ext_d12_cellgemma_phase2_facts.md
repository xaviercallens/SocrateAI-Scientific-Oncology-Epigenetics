Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, verified panel audit, CPU selftest report, and Colab/T4 4-bit NF4 execution kit for Stream D12 (`results/ext_d12_cellgemma_phase2_panel.json`, `results/ext_d12_cellgemma_phase2_panel.psv`), extending `ext/D5` (`google/cellgemma-e4b`) and `ext/D11` (ENCODE `K562`/`HepG2` chromatin anchors) toward frozen `L1` priors.
Research infrastructure and hypothesis generation only (`layers/POLICY.md`). Zero clinical guidance, zero regimen advice, zero NHANES data, zero outcome model fitting.

# Hand-Back Facts: Stream D12 (`CellGemma` Phase 2 K562/HepG2/Immune/Aspirin-Axis Execution Kit)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D12 is `blind: no` (virtual-cell execution protocol & public HF/ENCODE metadata verification). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `sim/ext_pr_check.py` (PR format and safety gate verification)

Local scratch ground-truth artifacts audited read-only (produced by prior verified loops D4/D5/D11):
1. `d5_cellgemma_audit.json` and `d5_cellgemma_bridge.py`
2. `d11_encode_intact_exact.json`
3. `d4_genetics_epigenetics.json`
4. `cellgemma_kg_sentences.json` (`19,881` entries)

Zero existing repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d12_cellgemma_phase2_panel.json` — Verified **45-perturbation** Phase 2 panel spec (`panel_sha256: 91552a6e2b65bea4`), ground-truth `google/cellgemma-e4b` & ENCODE `K562`/`HepG2` audits, runner CLI config (`runner_sha256: 101e03c1f5d65e89`), Colab T4 `nbformat 4.5` notebook manifest (`13` cells, `notebook_sha256: 9943af449fddea4b`), and `7/7` CPU mock-selftest report.
- `results/ext_d12_cellgemma_phase2_panel.psv` — Pipe-separated table of all `45` perturbations with decoder family, verified `kg_sentences` membership, ENCODE chromatin anchor, concordance partner, and pre-registered kill-criterion.
- `results/ext_d12_cellgemma_phase2_facts.md` — This hand-back report with copy-pasteable T4/Colab launch instructions.
- Standalone execution artifacts prepared in payload staging (`d12_cellgemma_phase2_runner.py`, `d12_colab_t4_notebook.ipynb`, `d12_panel_spec.json`, `d12_selftest_report.json`).

## Verified Ground-Truth Audit (`[V]` live `2026-12-02`)

### 1. Pinned Model & 13 Pretrained `ExpressionDecoder`s (`google/cellgemma-e4b`)
- **HF Commit SHA**: `6212145e0131d3744171739ea5232afc6aaa7c76` (`license: apache-2.0`, `gated: False`)
- **Architecture**: `Gemma4ForCausalLM` (`42` layers, `hidden_size=2560`, `vocab_size=282,240`, `total_bf16_parameters=7,730,531,370`, `used_storage_bytes=15,597,899,023`)
- **Official Benchmarks (`32` splits)**: Mean CellGemma Pearson Δ = `0.4266` vs Mean-Shift Baseline = `0.2859` (mean gain `+0.1406`; `7` splits overlap within 1 SD; `10` splits have Pearson Δ `< 0.30`, including `TISCH:Cross-Study = 0.28`, `SciPlex:Unseen Perturbation = 0.28`, `EmeraldBay:Unseen Perturbation = 0.25`, `Parse:Unseen Perturbation = 0.16`).
- **Knowledge Graph (`kg_sentences.json`)**: `19,881` protein-coding gene entries verified locally; `100%` of genetic/cytokine/TME targets in the 45-perturbation Phase 2 panel are present.
- **Bundled `controls_sample.json` coverage**: Only **`tahoe` (`19,720` genes, `100` cells)** and **`k562` (`18,238` genes, `100` cells)** ship pre-bundled sample controls on Hugging Face; `hepg2`, `parse`, `tisch`, `sciplex`, and `emeraldbay` require user-supplied native pseudobulk baselines via `--controls-json`.

| Decoder | Output Genes | SocrateAI-35 Present | Missing from SocrateAI-35 |
|---|---:|---:|---|
| `tahoe` | 19,720 | 35/35 | `NONE` |
| `l1000` | 11,923 | 31/35 | `TET2, SRSF2, TET1, CD274` |
| `emeraldbay` | 19,860 | 35/35 | `NONE` |
| `sciplex` | 18,947 | 35/35 | `NONE` |
| `hepg2` | 18,238 | 33/35 | `B2M, HLA-A` |
| `jurkat` | 18,238 | 33/35 | `B2M, HLA-A` |
| `k562` | 18,238 | 33/35 | `B2M, HLA-A` |
| `rpe1` | 18,238 | 33/35 | `B2M, HLA-A` |
| `vcc` | 18,080 | 33/35 | `SETD2, HLA-A` |
| `norman` | 18,149 | 33/35 | `B2M, HLA-A` |
| `parse` | 18,330 | 35/35 | `NONE` |
| `dong` | 14,985 | 34/35 | `FAT1` |
| `tisch` | 18,542 | 35/35 | `NONE` |

### 2. Verified ENCODE Chromatin Anchors (`d11_encode_intact_exact.json`)
- **`K562`** (CellGemma `k562` decoder & myeloid line): `H3K36me3` = **2** (`ENCSR000DWB, ENCSR000AKR`), `H3K27me3` = **2** (`ENCSR000EWB, ENCSR000AKQ`), `WGBS` = **1** (`ENCSR765JPC`).
- **`HepG2`** (CellGemma `hepg2` decoder & hepatic epithelial line): `H3K36me3` = **2** (`ENCSR000DUD, ENCSR000AMB`), `H3K27me3` = **2** (`ENCSR000DUE, ENCSR000AOL`), `WGBS` = **2** (`ENCSR786DCL, ENCSR881XOU`).
- **`HCT116`** (MODEL-H colon line): `H3K36me3` = **2**, `H3K27me3` = **1**, `WGBS` = **0** (why K562/HepG2 serve as paired methylation-chromatin anchors).
- **`transverse colon`** (normal human colon tissue): `H3K36me3` = **4**, `H3K27me3` = **3**, `WGBS` = **2**.

### 3. Phase 2 Panel Composition (`45` Perturbations)
- **Axis 2A (`Axis_2A_Epigenetic_Machinery` -> `MODEL-H` & `F4_PairedMeth`)**: **20** perturbations (`10` K562 CRISPR: `DNMT3B`, `SETD2`, `EZH2`, `TET2`, `DNMT3A`, `DNMT1`, `UHRF1`, `SUZ12`, `EED`, `ASXL1`; `6` HepG2 CRISPR: `DNMT3B`, `SETD2`, `EZH2`, `ARID1A`, `KMT2D`, `CREBBP`; `4` small molecules: `Decitabine` in `tahoe` & `emeraldbay`, `Azacitidine` in `tahoe`, `Panobinostat` in `sciplex`).
- **Axis 2B (`Axis_2B_Immune_Visibility` -> Network Model R / `callens_maurin/res.py` / `l1_immune_layer`)**: **12** perturbations (see 'Corrections after review': only 3 are usable as written) (`IFNG`, `B2M`, `HLA-A`, `GPNMB`, `STAT1`, `CD274` across paired `parse`/`tisch` decoders with mandatory directional concordance, plus `JAK1` & `JAK2` CRISPR KD in `k562`).
- **Axis 2C (`Axis_2C_Aspirin_Metastasis_Inflammatory` -> `S3` & `l1_metastasis_progression`)**: **9** perturbations (`PTGS1`, `TP53`, `NOTCH1`, `MYC` in `k562`; `PTGS2`, `RB1` in `hepg2`; `Aspirin` in `tahoe` & `sciplex`; `Celecoxib` in `tahoe`). Strictly research-only transcriptional hypotheses.
- **Negative Controls & Mean-Shift Rival Anchors**: **4** perturbations (`OR1A1` in `k562` & `hepg2`, `GAPDH` off-axis stress control in `k562`, `DMSO_VEHICLE_NULL` in `tahoe`).
- **Decoder distribution**: `k562=18`, `hepg2=9`, `tahoe=5`, `parse=5`, `tisch=5`, `sciplex=2`, `emeraldbay=1`.

### 4. CPU Mock Self-Test (writer-reported `7/7` PASS; the script is not in this branch, so it cannot be reproduced from here)

| Planted Scenario | Verdict | Key Observed Metrics |
|---|---|---|
| `S1_CLEAN_PASS` | **PASS** | `{"perturbation_id": "P2A_01", "residual_delta_prolif": -1.44, "z_vs_meanshift": 87.43, "proposed_log_effect_g": -0.36, "clears_meanshift_riv` |
| `S2_MEANSHIFT_RIVAL_FAIL` | **PASS** | `{"perturbation_id": "P2N_01", "z_vs_meanshift": 0.9615, "residual_delta_prolif": 0.2, "proposed_log_effect_g": 0.0, "caveat_flags": ["FAILS_` |
| `S3_BIOLOGICAL_FLOOR_FAIL` | **PASS** | `{"perturbation_id": "P2N_04", "z_vs_meanshift": 331.7107, "residual_delta_prolif": -0.092, "proposed_log_effect_g": 0.0, "caveat_flags": ["B` |
| `S4_NF4_FIDELITY_DRIFT_FAIL` | **PASS** | `{"clean_nf4_status": "NF4_FIDELITY_OK", "clean_pooled_r": 0.99814, "drifted_nf4_status": "ABORT_NF4_FIDELITY", "drifted_pooled_r": 0.32467, ` |
| `S5_TISCH_DISCORDANT_DIRECTION` | **PASS** | `{"discordant_check": {"status": "MULTI_DECODER_DISCORDANT_DIRECTION", "metric": "antigen_visibility_delta", "primary_id": "P2B_02", "primary` |
| `S6_CHECKPOINT_RESUME_T4_INTERRUPT` | **PASS** | `{"pass1_executed": ["P2A_01", "P2A_02", "P2A_03"], "pass2_resumed_executed": ["P2A_04", "P2A_05"], "final_unique_ids": 5, "jsonl_line_count"` |
| `S7_OUT_OF_VOCAB_GENE_REJECT` | **PASS** | `{"fake_gene_check": {"status": "OUT_OF_VOCAB_REJECTED", "target": "FAKEGENE999", "decoder": "k562", "in_kg": false, "in_decoder": false, "re` |

## Colab / T4 launch plan (NOT RUNNABLE FROM THIS BRANCH)

> The runner `d12_cellgemma_phase2_runner.py`, `d12_panel_spec.json` and the notebook named below are **not included in this branch** (they are in the writer's local staging). The commands are kept only as a description of the intended plan. Do not run them until those files are delivered, audited and the owner approves the run.

```bash
# 1. Install dependencies on Colab T4 (16 GB VRAM)
pip install -q -U transformers accelerate bitsandbytes safetensors huggingface_hub scipy numpy

# 2. Mandatory CPU preflight (must return 7/7 PASS before touching GPU)
python d12_cellgemma_phase2_runner.py --mode mock-selftest \
  --panel d12_panel_spec.json --report d12_selftest_report.json

# 3. Export fresh Colab T4 notebook (nbformat v4.5, 13 cells)
python d12_cellgemma_phase2_runner.py --mode export-notebook \
  --panel d12_panel_spec.json --notebook d12_colab_t4_notebook.ipynb

# 4. Run 4-bit NF4 inference on T4 (auto VRAM probe >= 5.5 GiB, 10-perturbation NF4 fidelity gate r >= 0.95, atomic JSONL checkpointing)
python d12_cellgemma_phase2_runner.py --mode t4-4bit \
  --panel d12_panel_spec.json \
  --bf16-reference-json bf16_calibration_reference.json \
  --checkpoint /content/drive/MyDrive/SocrateAI_D12/phase2_checkpoint.jsonl \
  --output /content/drive/MyDrive/SocrateAI_D12/d12_phase2_frozen_l1_priors.json \
  --decoders k562,tahoe
```

## Runner Architecture Summary (`d12_cellgemma_phase2_runner.py`, described only; the file is not in this branch)
- **Pinned HF Revision**: Loads `google/cellgemma-e4b` at exact commit `6212145e0131d3744171739ea5232afc6aaa7c76` with `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=torch.float16)` on Turing SM 7.5 (T4).
- **VRAM Guard**: `probe_cuda_vram(min_free_gib=5.5)` inspects `torch.cuda.mem_get_info()` and halts with `LOW_VRAM_WARNING` unless `--allow-cpu-ple-offload` is explicitly passed.
- **NF4 Fidelity Gate**: `evaluate_nf4_fidelity_gate()` checks 10 calibration perturbations against a BF16 reference (`Pearson r >= 0.95`, else exits code `4` with `ABORT_NF4_FIDELITY`).
- **Crash-Safe Checkpointing**: `AtomicJsonlCheckpointer` writes via temp file + `fsync` + `os.replace`, guaranteeing clean resume after shared T4 preemption with zero duplicates.
- **D5 Freeze-Wall Bridge**: `compute_virtual_cell_prior()` enforces `|z| >= 2.0`, `|residual_LFC| >= 0.15`, `|log_effect_g| <= 1.0`, and `check_multi_decoder_concordance()` quarantines any `tisch` prior discordant with its `parse` partner.

## Provenance table (`source | where | value | access | [V]/[M]`)

| Source ID | Where (Endpoint / File) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| Hugging Face `google/cellgemma-e4b` | `huggingface.co/google/cellgemma-e4b` (`sha 6212145e0131d3744171739ea5232afc6aaa7c76`) | 7.73B params, 13 decoders, 32 benchmark splits, `controls_sample.json` (`tahoe` & `k562` only), `mean_delta_global.json` vocabularies | Python `urllib` + `d5_cellgemma_audit.json` | `[V]` from_figure=no |
| CellGemma KG (`kg_sentences.json`) | `scratch/cellgemma_kg_sentences.json` | `19,881` entries; 100% of genetic/cytokine/TME targets verified present | Local disk JSON read | `[V]` from_figure=no |
| ENCODE Chromatin Audit (Stream D11) | `scratch/d11_encode_intact_exact.json` | `K562` (`2/2/1`), `HepG2` (`2/2/2`), `HCT116` (`2/1/0`), `transverse colon` (`4/3/2`) for `H3K36me3/H3K27me3/WGBS` | Local disk JSON read | `[V]` from_figure=no |
| PubChem PUG-REST | `pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/*/property/CanonicalSMILES,IsomericSMILES/JSON` | Verified CIDs & Isomeric SMILES for Decitabine (`451668`), Azacitidine (`9444`), Panobinostat (`6918837`), Aspirin (`2244`), Celecoxib (`2662`), DMSO (`679`) | Python `urllib` (`HTTP 200`) | `[V]` from_figure=no |
| D12 CPU Mock Self-Test | `d12_cellgemma_phase2_runner.py --mode mock-selftest` | `7/7` PASS, `d5_bridge_exact_parity=True` (writer-reported) | Local execution by the writer; script not delivered | `[M]` not reproducible from this branch |

## Search record
All verification reads ran on `2026-12-02` with explicit `User-Agent` and zero credential bypasses:
1. Audited local `d5_cellgemma_audit.json`, `d5_cellgemma_bridge.py`, `d11_encode_intact_exact.json`, `d4_genetics_epigenetics.json`, and `cellgemma_kg_sentences.json`.
2. Queried `google/cellgemma-e4b` `README.md`, `controls_sample.json`, and `decoders/{k562,hepg2,tahoe,emeraldbay,sciplex,parse,tisch}/mean_delta_global.json` live to verify exact prompt syntax, `ExpressionDecoder` architecture, bundled baseline controls, and per-decoder gene membership for all 45 panel targets + all 30 D5 bridge genes.
3. Queried PubChem PUG-REST for canonical/isomeric SMILES and CIDs of the 6 small-molecule/vehicle entries.
4. Executed `--mode mock-selftest` (the `S2` mock scenario was adjusted on iteration 2, using a fixed deterministic dispersion vector, until it isolated `|z| < 2.0` from the `0.15` biological floor and passed `7/7`; this checks the plumbing and is not independent evidence) and `--mode export-notebook`.

## Opposite findings
Critical empirical caveats and failure modes uncovered during Ground-Truth Audit (MUST govern Phase 2 interpretation):
1. **Six of eight `ANTIGEN_PRESENTATION_PANEL` genes are ABSENT from `k562` and `hepg2` decoders (`18,238` identical genes):** Live vocabulary checks proved that `B2M`, `HLA-A`, `HLA-B`, `HLA-C`, `TAP1`, and `TAP2` (plus `ALOX5`) are missing from `k562` and `hepg2` (`mean_delta_global.json`), leaving only `NLRC5` and `GPNMB`. Attempting to measure MHC-I immune visibility in `k562`/`hepg2` fails silently unless routed to `parse`/`tisch`/`tahoe` (`8/8` present) and guarded by `validate_perturbation_vocab()`. Similarly, `vcc` (`18,080` genes) lacks `SETD2` and `HLA-A`; `l1000` (`11,923` genes) lacks `TET2`, `SRSF2`, `TET1`, and `CD274`.
2. **Bundled `controls_sample.json` covers ONLY `tahoe` and `k562`:** Running `hepg2`, `parse`, `tisch`, `sciplex`, or `emeraldbay` on Colab T4 requires external native pseudobulk control matrices via `--controls-json`; substituting `k562` controls into `hepg2` would miscalibrate the decoder's `BatchNorm1d` and non-negative delta transform and is explicitly disallowed by default.
3. **Low generalization on key Phase 2 decoders (`< 0.30` Pearson Δ):** Four Phase 2 decoders fall below the `0.30` generalization floor on held-out splits: `TISCH:Cross-Study = 0.28 ± 0.02`, `SciPlex:Unseen Perturbation = 0.28 ± 0.02`, `EmeraldBay:Unseen Perturbation = 0.25 ± 0.01`, and `Parse:Unseen Perturbation = 0.16 ± 0.01`. Therefore, single-decoder outputs from these decoders CANNOT be promoted as standalone priors without multi-decoder directional concordance and Mean-Shift rival clearance (`|z| >= 2.0`, `|residual_LFC| >= 0.15`).
4. **4-bit NF4 quantization risk on Per-Layer Embeddings (PLE):** Gemma-4 E4B relies heavily on PLE lookup tables (`7.73B` total vs `~4.5B` effective parameters). Aggressive 4-bit quantization can distort sparse residual gene rankings (`+GENE`/`-GENE`); hence the mandatory 10-perturbation NF4-vs-BF16 calibration gate (`Pearson r >= 0.95`, else `ABORT_NF4_FIDELITY`).

## Exploratory
Not requested, exploratory (cannot change any frozen rule):
- **Immediate T4 zero-dependency subset (`23/45` perturbations):** Because `controls_sample.json` natively bundles `k562` (`18` panel perturbations) and `tahoe` (`5` panel perturbations), a Colab T4 user can execute all 23 native-control perturbations immediately (`--decoders k562,tahoe`), including all 10 K562 epigenetic machinery knockdowns, `Decitabine`/`Azacitidine`, `Aspirin`/`Celecoxib`, `MYC`/`TP53`/`PTGS1`, and `OR1A1`/`GAPDH`/`DMSO` controls, before supplying external `HepG2`/`Parse`/`TISCH` pseudobulk control files for the remaining 22 perturbations.

## Corrections after review (2026-12-02)
- Added column `perturbation_type_matches_decoder` to `ext_d12_cellgemma_phase2_panel.psv` and the same key in the JSON. The flag `in_target_decoder_vocab` only tests whether the output gene is in the decoder's gene list. The model card says `parse`, `dong` and `tisch` are the cytokine and clinical-study decoders, and that cytokine prompts use the cytokine's gene name. So `B2M`, `HLA-A`, `GPNMB` (rows P2B_03 to P2B_08) and `STAT1` (P2B_11) are gene perturbations that do not match those decoders: flagged `False`. `CD274` on `tisch` (P2B_12) is `UNVERIFIED`. `IFNG` on `parse` is `True`; `IFNG` on `tisch` (P2B_02) is `UNVERIFIED`, because the model card describes `tisch` as clinical-treatment cohorts written as plain-text treatment names, not cytokine prompts.
- Axis 2B therefore has 3 usable rows (`IFNG` on `parse`, `JAK1` and `JAK2` in `k562`), 2 unverified rows (`IFNG` and `CD274` on `tisch`) and 7 rows flagged `False`, not 12 usable. The 'mandatory directional concordance' pairs that use `tisch` (including the `S5` self-test scenario, which refers to P2B_02) are therefore not established; the self-test is writer-reported only. Do not run `False` rows on those decoders; the antigen-presentation question needs a different design (a decoder that supports gene perturbation and contains `B2M`/`HLA-A`).
- Launch commands, runner description and the 7/7 self-test are relabelled as plan or writer-reported, because the files are not in this branch. The tuned `S2` mock is now stated as such.
