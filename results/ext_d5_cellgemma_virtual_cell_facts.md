Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, live Hugging Face audit provenance, search record, and opposite findings for Stream D5 (`results/ext_d5_cellgemma_virtual_cell_integration.md` and `results/ext_d5_cellgemma_virtual_cell_audit.json`).
Research infrastructure and hypothesis generation only (`layers/POLICY.md`). Zero clinical guidance, zero patient risk figures, zero NHANES or real cancer outcomes touched.

# Hand-Back Facts: Stream D5 (Google DeepMind CellGemma Virtual-Cell Integration & Audit)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D5 is `blind: no` (external model/dataset audit & pre-registration-safe Prior Bridge blueprint). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `cellmodel/README.md` (line 110 virtual-cell `log_effect` on `g` integration contract)
2. `cellmodel/clonal_expansion.py` (imported read-only during synthetic bridge self-test)
3. `results/ext_d2_alphaevolve_socrateai_design.md` (Phase I Prior Grounding & Freeze Wall boundaries)
4. `layers/POLICY.md`, `program/PARALLEL-SESSION-PROTOCOL.md`, `sim/ext_pr_check.py`

Zero existing repository files or protected paths were modified; zero NHANES data were accessed.

## Deliverables written
- `results/ext_d5_cellgemma_virtual_cell_integration.md` — Architecture specification, full 13-decoder & 32-split audit tables, and SHA-256-verified Prior Bridge code proposal (`1b0563a403c0dac43786bd29e2099e4da19ccdca0cb79639f5d801a8fc25b787`).
- `results/ext_d5_cellgemma_virtual_cell_audit.json` — Complete machine-readable Hugging Face Hub metadata, 32 benchmark splits, 13 decoder audits, and 35-gene `kg_sentences.json` coverage (`[V]`).
- `results/ext_d5_cellgemma_virtual_cell_facts.md` — This hand-back provenance, search record, and counter-evidence report.

## Provenance table (`source | where | value | access | [V]/[M]`)

| Source ID | Where (Endpoint / File) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| Google DeepMind Blog (`2026-12`) | `blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/` | >564M single-cell states pretraining; ~20K whole-gene tokens; GPNMB thyroid cancer CAR-T sensitization lab validation; Apache 2.0 release | Direct HTTP GET (`200`) | `[V]` from_figure=no |
| Hugging Face Hub API (`google/cellgemma-e4b`) | `huggingface.co/api/models/google/cellgemma-e4b` & `resolve/main/config.json` | Commit `6212145e0131d3744171739ea5232afc6aaa7c76`, modified `2026-12-01T13:21:17.000Z`, `7,730,531,370` BF16 params, `vocab_size=282,240`, `42` layers, `hidden_size=2560`, `sliding_window=512`, `max_pos=131,072`, Apache 2.0, ungated | Python `urllib` (`HTTP 200`) | `[V]` from_figure=no |
| Hugging Face Model Card (`google/cellgemma-e4b`) | `resolve/main/README.md` | All 32 held-out benchmark splits (Pearson $\Delta$ ± SD for CellGemma vs Mean Shift Baseline); Stage 1 + Stage 2 `ExpressionDecoder` architecture | Python `urllib` (`HTTP 200`) | `[V]` from_figure=no |
| CellGemma Pretrained ExpressionDecoders (`13` datasets) | `resolve/main/decoders/{name}/{config.json,mean_delta_global.json}` | Exact output gene counts (`11,923`–`19,860`) and SocrateAI 35-gene coverage (`31/35` to `35/35`) across all 13 decoders | Python `urllib` (`HTTP 200`) | `[V]` from_figure=no |
| CellGemma Local Protein KG | `resolve/main/kg_sentences.json` (downloaded to external scratch dir) | `19,881` protein entries; `35/35` (`100%`) SocrateAI driver/epigenetic/immune/proliferation genes present | Python `urllib` (`HTTP 200`) | `[V]` from_figure=no |
| Prior Bridge Verification | Scratch `d5_cellgemma_bridge.py --selftest` against `cellmodel/clonal_expansion.py` | `SELFTEST PASS` (`4/4`: antiprolif+antigen clears rival; null stress shrunk to `0.0` with low-gen flag; extreme LFC clamped to `1.0`; `cellmodel` hazard verified) | Local Python 3.12.13 (`numpy 2.5.5`) | `[V]` from_figure=no |

## Search record
All live HTTP retrievals ran on `2026-12-02` with zero paywall/login/anti-bot bypasses:
1. Fetched Google DeepMind announcement page (`blog.google/.../cellgemma/`, `HTTP 200`).
2. Queried Hugging Face Hub API (`google/cellgemma-e4b`, `HTTP 200`), `config.json` (`2,754` bytes, `HTTP 200`), `README.md` (`HTTP 200`), all 13 `decoders/*/config.json` and `decoders/*/mean_delta_global.json` (`HTTP 200`), and `kg_sentences.json` (`30.79 MB`, saved strictly outside the git tree in scratch).
3. **Failed / `BLOCKED_ACCESS` probes:** (a) arXiv Atom API query `ti:"CellGemma"` returned `HTTP 403 Forbidden` (logged transparently; preprint metadata cross-referenced via DeepMind launch page and Hugging Face model card); (b) live GPU inference of the `15.6 GB` `google/cellgemma-e4b` weights was NOT executed on this CPU-only Linux container (`BLOCKED_HARDWARE`: no CUDA GPU attached). Zero model inference outputs were fabricated; the Prior Bridge was verified exclusively on synthetic planted LFC vectors.

## Opposite findings
Counter-evidence, benchmark weaknesses, and biological translation gaps arguing **against** uncritical adoption of CellGemma predictions in SocrateAI:
1. **Substantial low-accuracy and overlapping-error regimes across the 32 official benchmarks:** While CellGemma beats Mean Shift Baseline on average (`0.4266` vs `0.2859`), **`7/32` splits show 1-SD band overlap with the Mean Shift Baseline** (`L1000:Unseen Cell Line` `0.15 ± 0.01` vs `0.13 ± 0.01`; all four `Dong` cytokine splits; `Norman:One Gene Seen` `0.49 ± 0.02` vs `0.46 ± 0.02`; `Norman:Both Genes Unseen` `0.55 ± 0.03` vs `0.48 ± 0.05`), and **`10/32` splits have absolute Pearson $\Delta < 0.30$** (including `SciPlex` `0.23–0.28`, `VCC` `0.16`, `Parse:Unseen Perturbation` `0.16`, `L1000:Unseen Cell Line` `0.15`, and **`TISCH:Cross-Study` `0.28 ± 0.02`** — precisely the cross-cohort patient-tumor regime most relevant to clinical oncology!).
2. **Transcriptional LFC is NOT clonal net growth rate `g` (`yr^-1`):** CellGemma predicts acute in-vitro/ex-vivo transcriptional residual log-fold changes, whereas SocrateAI's `cellmodel` requires long-horizon somatic clonal net growth rate `g = alpha - beta` in units of `year^-1`. The mapping slope `calibration_slope_alpha` in the Prior Bridge is an uncalibrated biological assumption that MUST be anchored on non-cancer ex-vivo doubling assays or treated strictly as a sign/rank hypothesis — never a literal rate forecast.
3. **Dataset-specific `ExpressionDecoder` calibration lock-in:** As the official Hugging Face model card warns, Stage 2 continuous LFC reconstruction requires a dataset-matched MLP decoder; applying an existing decoder (`tahoe`, `tisch`, etc.) to a new single-cell assay with different normalization without retraining produces biased magnitudes.
4. **Missing key SocrateAI genes in specific decoders:** Although `tahoe`, `emeraldbay`, `sciplex`, `parse`, and `tisch` cover `35/35` tracked genes, `l1000` misses `4/35` (`TET2`, `SRSF2`, `TET1`, `CD274`), `dong` misses `1/35` (`FAT1`), and the 6 CRISPR decoders (`hepg2`/`jurkat`/`k562`/`rpe1`/`vcc`/`norman`) each miss `2/35` (`B2M` and `HLA-A`; `vcc` instead `SETD2` and `HLA-A`; `norman` `B2M` and `HLA-A`). These lists equal the integration table in `ext_d5_cellgemma_virtual_cell_integration.md`.
5. **Single wet-lab oncology case study & non-clinical boundary:** The published lab validation (GPNMB CAR-T sensitization in thyroid cancer cell lines) is a preclinical proof-of-concept in cultured cell lines, not in-vivo survival or randomized clinical efficacy; per both Google DeepMind's model card and `layers/POLICY.md`, zero clinical recommendations follow.

## Exploratory
Not requested, exploratory (cannot change any frozen rule):
- **Concrete next experiment on a GPU workstation (after owner approval):** Run `google/cellgemma-e4b` locally (Apache 2.0, 1× 24 GB GPU) on K562 (`decoders/k562`) and colorectal/epithelial contexts (`decoders/tahoe`, `decoders/tisch`) to generate a frozen Phase I perturbation-prior table for: (i) `DNMT3B`/`SETD2`/`EZH2`/`TET2` knockdowns (testing concordance with SocrateAI's `MODEL-H` & `setd2_knockout_b_log.txt`), (ii) `PTGS1`/`PTGS2` & aspirin perturbations (testing `S3`/aspirin mechanisms), and (iii) antigen-presentation sensitization (`B2M`/`HLA-A`/`GPNMB`) for Network Model `R` (`l1_immune_layer`), always archiving paired CellGemma vs Mean-Shift Baseline outputs before any pre-registered test.

## Corrections after review (2026-12-02)
- Opposite finding 4 (missing genes per decoder) rewritten to match the integration table; the earlier list (`NOTCH2`, `FAT1`, `IFNG`, `PTGS2`) was wrong. A reviewer's live check of the Hugging Face decoder gene files (2026-12-02) confirmed: `l1000` lacks `TET2`, `SRSF2`, `TET1`, `CD274` (`NOTCH2`, `FAT1`, `IFNG` are present).
- Context length: the model card states 16K tokens; the `131,072` in the integration file is `max_position_embeddings` from `config.json`. They are different quantities; do not use 131,072 as the usable prompt length.
- The proposed bridge code contains a hard-coded default path under a home directory; replace it before use. It was not edited here so that the stated SHA-256 of the code block stays valid.
