# Pre-Registration `NBI-DNA-1`: `JEPA-Gene` Frozen Genomic-Epigenetic Grounding Benchmark (`NV-JEPA-DNA` vs Ungrounded Backbones vs `GC/CpG/k-mer` Baseline)

- **Slot ID**: `nbi_jepa_gene_dna1`
- **Status**: `PRE-REGISTERED / PENDING_T4` (committed **before** downloading Hugging Face checkpoints or executing any GPU/CPU inference on real genomic loci)
- **Date**: 2026-12-26
- **Authoring agent**: Antigravity / Gemini (under owner direction; **not human-checked**)
- **NBI Plane & Layer**: **Plan A · `C2-DNA`** (biological genomic/epigenetic sequence model; strictly separated from Plan C `JEPA-BioLM` code model under Firewall `F1` and protected by Guard **`F3b`**)
- **Research scope**: Pure in-silico bioinformatics and epigenetic sequence methodology. **Zero clinical, diagnostic, prognostic, or therapeutic claims (Firewall `F5`).** Zero-shot clinical variant pathogenicity (`ClinVar`, `BRCA1`) is **explicitly excluded** based on the near-chance baseline (`0.527`) already reported in Larey et al. (`arXiv:2602.17162v4`, Table 1).

---

## 1. Scientific Question & Grounding Hypothesis

Does JEPA+VICReg latent grounding of genomic foundation models (**`JEPA-Gene`**, instantiated in Phase `G1` via Apache-2.0 released checkpoints `nvidia/NV-JEPA-DNA-NTv3` `100M` and `nvidia/NV-JEPA-DNA-DNABERT2` `117M`, Larey et al. `arXiv:2602.17162v4`) capture **sequence-intrinsic epigenetic and chromatin-regulatory state** on cancer-relevant human regulatory windows **beyond**:
1. a **plain model-free sequence baseline** (`GC fraction + CpG O/E ratio + canonical k-mer frequencies, k = 1..4`),
2. the **exact same ungrounded genomic backbone** (`NTv3-100M-pre` / `DNABERT-2-117M` without JEPA+VICReg), and
3. a **matched chance control** (dinucleotide-preserving sequence shuffle + `2,000` locus-label permutations)?

This mirrors the exact discipline established in `protocol/CELLGEMMA-LATENT-PROBE-PREREG.md`, where a plain character 3-gram baseline (`rho = 0.094`) outperformed CellGemma's latent space (`rho = 0.046`).

---

## 2. Primary & Secondary Benchmark Tasks (Strictly Public, Non-Clinical, Chromosome-Held-Out)

All genomic windows (`1,024 bp` centered on TSS or CpG probe coordinate, GRCh38/hg38 reference assembly) are split **strictly by chromosome** before any model fitting or hyperparameter selection:
- **`train` split**: `chr1`–`chr17`
- **`validation` split (Guard `F3b` weight selection only)**: `chr18`–`chr19`
- **`test_ext` split (locked, read once)**: `chr20`, `chr21`, `chr22` (disjoint chromosomes, zero window overlap, zero gene-family duplication across splits verified via sequence identity `< 80%`).

| Task ID | Biological Epigenetic Target | Source & Linkage to Prior Loops | Metric |
|---|---|---|---|
| **`T1` (Primary)** | **CpG methylation dynamics / promoter epigenetic susceptibility** (binary high-vs-low methylation variance / alcohol & smoking differential methylation loci vs expression-matched invariant CpG islands) | Links `cellmodel/methylation_entropy.py` (`G4e/E29`) and Loop 15 450K loci (`GSE110043` / `GSE57853` / `GSE70977`, `n = 409`) | Held-out `chr20–22` AUROC (`L2`-regularized linear probe, `C` tuned on `chr18–19` only) |
| **`T2` (Secondary)** | **Chromatin promoter activity & lineage-switch accessibility** (active `H3K4me3`/`H3K36me3` vs poised/PRC2-repressed promoter windows around Loop 20 SCLC `ASCL1`/`NEUROD1`/`EZH2` and Loop 11 DNMT1i+STING `ISG`/`MHC-I` targets, using ENCODE/Roadmap reference chromatin tracks on GRCh38) | Links Loop 11 (`GSE316865`), Loop 20 (`GSE324850` APEX cfEpigenome), and Loop 21 (`GSE330106` HDACi) | Held-out `chr20–22` AUROC |
| **`T3` (Sanity / Representation Health)** | **Anti-collapse geometry check** on `chr20–22` raw frozen embeddings | Directly tests `JEPA-DNA` `VICReg` / `diversity_loss` geometry vs ungrounded backbone | Effective rank (`RankMe`) and pairwise cosine `diversity_loss` (`sim/jepa_gene_scaffold.py`) |

---

## 3. Mandatory Three Rivals (Evaluated on Identical `chr20–22` Loci)

1. **Rival A — Plain Model-Free Baseline (`PLAIN_GC_CPG_KMER`)**:
   - Deterministic features computed by `sim/jepa_gene_scaffold.py`: `GC fraction`, `CpG O/E ratio`, and canonical `k`-mer frequencies (`k = 1..4`, `136` canonical features for `k=4` + `32` for `k=3` + `10` for `k=2` + `2` for `k=1`).
   - Identical `L2` logistic regression probe (`C in {0.01, 0.1, 1.0, 10.0}` chosen strictly on `chr18–19` validation).
2. **Rival B — Ungrounded Foundation Backbone (`ORIG_NTv3` / `ORIG_DNABERT2`)**:
   - Identical parameter count, tokenizer, pooling (mean-pool over sequence tokens), and `L2` linear probe protocol, isolating the **causal effect of JEPA + VICReg grounding**.
3. **Rival C — Matched Chance / Wrong Object (`DINUC_SHUFFLE` & `LABEL_PERM`)**:
   - **Dinucleotide-preserving shuffle** (exact Markov-1 / Eulerian shuffle preserving every 2-mer count, GC content, and CpG count!) fed into the frozen `JEPA-Gene` encoder — tests whether the model relies on higher-order motif grammar rather than trivial base/CpG composition.
   - **`2,000`-draw locus-label permutation** for exact one-sided empirical `p_perm`.

---

## 4. Pre-Registered Hypotheses (`DNA1`–`DNA5`), Decision Rules & Kill Criteria

| ID | Pre-Registered Claim | Exact Confirmation Rule (on held-out `chr20–22`) | Refuting / Failure Row |
|---|---|---|---|
| **`DNA1` (Primary Gate)** | `JEPA-Gene` (`NV-JEPA-DNA-NTv3` or `NV-JEPA-DNA-DNABERT2`) beats the plain `GC/CpG/k-mer` baseline on `T1` | `delta_AUROC(JEPA-Gene - PLAIN_GC_CPG_KMER) >= +0.030`, paired bootstrap 95% CI lower bound `> 0.000` (`2,000` locus draws), AND `p_perm < 0.01` | If `delta_AUROC < +0.030` OR 95% CI includes `0`: **`FAIL`**, Guard `F3b` sets downstream weight **`w = 0.0`** |
| **`DNA2` (JEPA Causal Ablation)** | JEPA+VICReg grounding beats its exact ungrounded backbone on `T1` | `delta_AUROC(NV-JEPA-DNA - ORIG_BACKBONE) > 0.000` with paired bootstrap 95% CI lower bound `> 0.000` (`p_boot_1s < 0.025`) | If CI includes `0` or negative: JEPA grounding provides **no measurable advantage** over raw MLM on this epigenetic task |
| **`DNA3` (Grammar vs Composition Control)** | `JEPA-Gene` real sequences strictly beat dinucleotide-shuffled versions of the exact same loci | `delta_AUROC(REAL_SEQ - DINUC_SHUFFLE) >= +0.050` (`p_boot_1s < 0.005`) | If `DINUC_SHUFFLE` reproduces `>= 80%` of the gain (`random_share >= 0.80`): signal is composition-driven, not motif grammar |
| **`DNA4` (Secondary Chromatin Transfer `T2`)** | `JEPA-Gene` beats `PLAIN_GC_CPG_KMER` on `T2` promoter chromatin activity (`chr20–22`) | `delta_AUROC(JEPA-Gene - PLAIN_GC_CPG_KMER) >= +0.020` with 95% CI `> 0.000` | Logged honestly as `NOT_CONFIRMED` if CI crosses `0` |
| **`DNA5` (Anti-Collapse & Hardware Fidelity)** | Non-collapsed latent geometry + verified hardware receipt (`< 1,024 MiB` VRAM FP16 or CPU; zero silent fallback) | `RankMe(chr20–22) > 20.0`, `diversity_loss < 0.25`, pinned HF revision commit SHA + SHA-256 of extracted feature table | Any `cpu_fallback` mislabeling or unpinned checkpoint marks run `UNINFORMATIVE` (Firewall `F7`) |

### Guard `F3b` Automatic Gate Rule
A validation-learned blend weight $w \in \{0.0, 0.1, 0.2, 0.3, 0.5, 1.0\}$ combining `PLAIN_GC_CPG_KMER` and `JEPA-Gene` probabilities is selected strictly on `chr18–19`. If validation `AUROC(JEPA-Gene) <= AUROC(PLAIN_GC_CPG_KMER)` (or if `DNA1` fails), Guard `F3b` **mandates $w = 0.0$** and blocks any downstream propagation to `CellGemma`/`OrgaCell`/`OrgaGemma` (`sim/nbi_architecture.py --check-edge --src jepa_gene --dst ...`).

---

## 5. Power Preflight (`P0`) & Compute Budget

- **Required held-out locus count (`P0`)**: On `chr20–22`, require at least `N_test >= 600` balanced loci (`>= 300` positive, `>= 300` negative) so that a paired AUROC difference of `+0.030` (DeLong SE `~0.010` at correlated baseline AUROC `~0.75`) achieves statistical power **`>= 0.85`** at one-sided `alpha = 0.025`. If fewer than `600` non-overlapping `chr20–22` loci pass QC, the run is marked **`UNINFORMATIVE / UNDERPOWERED`** before reading test AUROC.
- **Compute & VRAM budget (for `AgoraSwarmHermes` T4 queue)**:
  - Model size: `100M` (`NTv3`) / `117M` (`DNABERT-2`) frozen inference only (`torch.no_grad()`, `fp16` on Tesla T4 or `fp32` on CPU).
  - Peak VRAM: **`< 500 MiB`** (strictly honoring `>= 4,300 MiB` free VRAM floor on `socreateai-agora-hermes-node1`).
  - Wall-clock time: **`< 15 minutes`** for `~6,000` `1,024 bp` windows (`train + val + test + dinuc_shuffle`).
  - **No training of 100M+ models is authorized in `NBI-DNA-1`** (full continual pretraining requires `49.4–71.8 GiB` VRAM per `arXiv:2602.17162v4` Table 4).

---

## 6. Frozen CPU Scaffold & Ledger Anchors

- Deterministic CPU scaffold & self-test: [`sim/jepa_gene_scaffold.py`](../sim/jepa_gene_scaffold.py) (`python3 -I -B sim/jepa_gene_scaffold.py --selftest`)
- Uncompiled formal invariants draft (Tier X): [`lean/JepaGeneInvariants.lean`](../lean/JepaGeneInvariants.lean)
- Architecture & firewall audit: [`sim/nbi_architecture.py`](../sim/nbi_architecture.py) (`F1`, `F3b`, `F5`, `F6`, `F7`)
- Target facts file upon single execution: `results/jepa_gene_dna1_facts.md` (to be ingested into `AureliaDB` & `OncoGraph` whether **`PASS`**, **`PASS_BELOW_RIVAL`**, or **`FAIL`**).
