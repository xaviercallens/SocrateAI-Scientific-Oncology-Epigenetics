# Release Notes — `v2.8.0` (2026-12-26)

> **Research pre-release — Not peer-reviewed — Not human-checked — No clinical content.**
> Drafted by AI coding agents under the direction of X. Callens. All positive, mixed, and null
> outcomes are reported identically. No diagnostic, prognostic, or therapeutic recommendation
> follows from any file in this archive.

## Highlights (`v2.6.0` / `v2.7.0` → `v2.8.0`)

1. **Updated Founding & Vision Papers (EN & FR) for Zenodo Version 7**:
   - `paper/vision/en/vision_en.pdf` (24 pages) & `paper/vision/fr/vision_fr.pdf` (24 pages): updated through **Loops 1–21** (Loops 1–20 merged on `main`, Loop 21 open in `PR #539`), adding **Track 11 / Piste 11** (`JEPA-Gene` Plan A · `C2-DNA` and `JEPA-DNA` / `HiveMind` `JEPA-X²` / `LeJEPA` convergence), live memory totals, and `paper/vision/NUMBERS.md` Section 12.
   - `paper/foundation/en/foundation_en.pdf` (16 pages) & `paper/foundation/fr/foundation_fr.pdf` (16 pages): preserves the 3 December 2026 foundation text verbatim and adds the **26 December 2026 Addendum** (NBI 3-plane architecture with 7 canonical components, Loops 1–21 empirical balance, `JEPA-Gene` `C2-DNA` vs `JEPA-BioLM` separation, and `HiveMind` / `AgoraSwarmHermes` convergence).
   - Paired with Student Books 1 & 2 (EN & FR) in the Zenodo Version 7 archive.

2. **`JEPA-Gene` (Plane A · `C2-DNA`) Foundation & Firewall Guard `F3b`**:
   - Grounded in Larey et al. (*JEPA-DNA*, `arXiv:2602.17162v4`, Apache-2.0 `NVIDIA-BioNeMo/JEPA-DNA`), strictly separated from Plane C **`JEPA-BioLM`** (bioinformatics Python code model) under Firewall **`F1`** and protected by new Guard **`F3b`** (`sim/nbi_architecture.py`, `26/26` checks).
   - Deliverables:
     - [`docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`](JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md) (Phases `G0` → `G3`, VRAM matrix `< 500 MiB` FP16 frozen / `<= 4–6 GiB` `NTv3_8M` LoRA vs `49.4–71.8 GiB` full pretraining)
     - [`protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`](../protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md) (chromosome-held-out `chr20–22` benchmark vs plain `GC/CpG/k-mer`, ungrounded backbone, and dinucleotide shuffle; zero-shot clinical variant scoring excluded)
     - [`sim/jepa_gene_scaffold.py`](../sim/jepa_gene_scaffold.py) (pure stdlib CPU scaffold, `12/12` positive/negative controls passing under `python3 -I -B`)
     - [`lean/JepaGeneInvariants.lean`](../lean/JepaGeneInvariants.lean) (`15` algebraic theorems, `0 sorry`, writer-reported **uncompiled** draft on this CPU VM — Tier X)
   - Companion evolution & integration PR opened on `xaviercallens/AgoraSwarmHermes` plus Axe 1 transfer brief for `xaviercallens/HiveMind` (`VICReg` + pairwise cosine `diversity_loss` + `freeze_encoder_steps` + `SGDM` + `LeJEPA` targeting `E17_good_views` and `M4.2 RankMe > 20`).

3. **Empirical Loops 17–21 Balance**:
   - **Merged on `main`**: Loop 17 (`GSE341672` MEDIOLA-WOO PARPi+ICB), Loop 18 (`GSE325315` CAR-T plasma cfRNA, 3 cohorts), Loop 19 (`GSE350364` PRGN-2009 HPV vaccine ± pembrolizumab, `468,930` scRNA cells), Loop 20 (`GSE324850` SCLC tarlatamab APEX cfEpigenome, `MIXED 6/10`).
   - **Open awaiting owner merge (`PR #539`)**: Loop 21 (`GSE330106` 144-library 4-HDACi audit, `NOT_CONFIRMED_SCIENTIFIC 0/8 | H10 QC CONFIRMED`).

## Live Repository State (`2026-12-26`)

- **AureliaDB**: `360` experiments, `2,575` edges
- **OncoGraph**: `569` concepts (incl. `onco:Model_JEPA_Gene`), `99` cohorts, `76` claims, `65` external results (incl. `ext:larey2026jepadna`), `1,577` edges (`validate` PASS, `0` errors)
- **Frozen-Bench Registry (`protocol/NBI-BENCH-REGISTRY.psv`)**: `49` slots (`46` SHA-256 digests verified)
- **Claim Ledger (`program/CLAIMS.psv`)**: `132` rows (`A:10, C:99, L:5, X:18`, `ACCEPTED`)
- **Lean 4 (`lean/`)**: `23` files (`376` theorem declarations, `0 sorry`; `4` December 2026 drafts uncompiled on CPU VM, Tier X)
- **Zenodo Version 7 DOI**: [`10.5281/zenodo.25652482`](https://doi.org/10.5281/zenodo.25652482) ([record](https://zenodo.org/records/25652482); Concept DOI: [`10.5281/zenodo.24307466`](https://doi.org/10.5281/zenodo.24307466); published 2026-12-26 with updated Founding & Vision PDFs EN/FR, all 4 Student Books, `JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`, and `repository-snapshot-6a7d118.zip`)
