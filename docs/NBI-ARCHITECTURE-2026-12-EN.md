# Global Neuro-Bio-Informatics (NBI) Architecture: Vision, Contracts, Epistemic Firewall, and Roadmap (December 2026)

*Written 2026-12-17 by a language model (Antigravity / Gemini), at the request of the head of the laboratory (Socrate AI Lab, an independent French non-profit association under the law of 1901). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. **Research only: no diagnostic, prognostic, or therapeutic recommendation, no health advice.** This document is an architecture, vision, and roadmap specification: **it reports no new biological result and executed no new GPU training run.** Every historical number cites a verified file in this repository (or a commit-pinned companion repository). Future milestones (Section 8) are falsifiable proposals, not promises. French reference: [`docs/NBI-ARCHITECTURE-2026-12.md`](NBI-ARCHITECTURE-2026-12.md) (if the two versions differ, the French version is the reference).*

---

## 1. Summary: Why an NBI Architecture?

The Socrate AI oncology programme now combines six major components — **`CellGemma`**, **`OrgaCell`**, **`OrgaGemma`**, **`OncoGraph`** (paired with **`AureliaDB`**), **`JEPA-BioLM`**, and **`JEPA-LeanLM`** — layered over its mechanistic, statistical, and formal substrate (`cellmodel/`, `callens_maurin/`, `numerics/`, `lean/`).

Without a unified architecture, two failure modes emerge:
1. **Fragmentation**: each component is judged in isolation under slightly different conventions, with no single SHA-256-pinned frozen-bench registry or verified feedback loop.
2. **Plane confusion**: conflating models trained on biological data (`CellGemma`, `OrgaGemma`), spatial/topological operators (`OrgaCell`), an evidence graph (`OncoGraph`), a **code** model (`JEPA-BioLM`), and a **Lean 4 proof-tactic** model (`JEPA-LeanLM`) — risking presenting an engineering-tool gain as a biological discovery.

The **Neuro-Bio-Informatics (NBI)** architecture addresses both by organizing all six components into **three strictly separated planes**, aligned with the **seven layers `C0`–`C6`** of [`docs/FRAMEWORK-SOCRATE-2026-12-EN.md`](FRAMEWORK-SOCRATE-2026-12-EN.md) and enforced by **seven epistemic firewall rules (`F1`–`F7`)** implemented fail-closed in [`sim/nbi_architecture.py`](../sim/nbi_architecture.py):

- **Plane A — Biological & Empirical Models (`C2`–`C4`)**: `CellGemma` (cell / perturbation), `OrgaCell` (tissue / spatial / topology), `OrgaGemma` (organ / metastasis), anchored on the mechanistic-statistical backbone (`cellmodel/`, `callens_maurin/`, `numerics/`). Always judged against the **three mandatory rivals**: matched chance, wrong object, and baseline without the model.
- **Plane B — Symbolic Evidence, Formal Kernel & Verdict Memory (`C3`, `C5`, `C6`)**: `OncoGraph` (`ontology/` + `lean/OncoDSL/`), the `lean/` formal kernel (`289` `theorem` declarations in `19` files, `0 sorry` outside comments), and the `AureliaDB` verdict store (`aureliadb/`, `345` experiments on `main` `fddc8f5`).
- **Plane C — Cross-Cutting Agent Tool Models (not `C7`/`C8`)**: `JEPA-BioLM` (bioinformatics Python code, judged by `pytest` / deterministic oracles) and `JEPA-LeanLM` (Lean 4 proof tactics, judged by `lake env lean` + `#print axioms`). **Neither is a biological predictor.**

---

## 2. Programme Vision

> **Vision statement (NBI).** Build an open, verifiable, falsifiable research chain running from **cellular perturbation** to **spatial tissue**, **organ**, **public clinical cohort**, and **formal proof**, in which every neural component (biological or engineering) is subordinated to an independent oracle, a model-free baseline, and a cumulative memory that stores successes, nulls, and refutations on an equal footing.

**What the vision targets (2027+ horizon):**
1. **A model-agnostic, frozen multiscale bench** ([`protocol/NBI-BENCH-REGISTRY.psv`](../protocol/NBI-BENCH-REGISTRY.psv)): whenever a stronger cell, tissue, organ, code, or proof model is released, one command measures it on the exact same SHA-256-pinned slots.
2. **Traceable continuity `cell → tissue → organ → cohort → theorem`**: every hypothesis surviving filters across independent public studies (such as the `CYT_8` / `WNT_9` axis in Loops 5 and 7, or the pending Loops 8–10 results) is linked inside `OncoGraph` with populations, overlap labels (`R1`–`R3`), and explicit limits.
3. **Self-hardening scientific engineering without self-confirmation**: `JEPA-BioLM` accelerates drafting/auditing pure Python helpers and `JEPA-LeanLM` accelerates drafting Lean 4 proofs, **while** producer is never verifier (`pytest`, `lake env lean`, Tri-Axial audit, human review). Tasks extracted from oncology loops feed back into training strictly on the isolated `train` split (`HiveMind` / `AgoraSwarmHermes`).
4. **Opening up to external human critique**: neither clinical validation nor data collection can happen without physician investigators, external bioinformaticians, ethics committees, and consenting participants ([`docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12-EN.md`](FEUILLE-DE-ROUTE-GLOBALE-2026-12-EN.md) §5).

**What the vision explicitly refuses:**
- Claiming to "cure" or "solve" cancer.
- Issuing any diagnostic, individual prognostic, or therapeutic recommendation.
- Presenting a `JEPA-BioLM` or `JEPA-LeanLM` score as a biological gain or as an improvement to `CellGemma`.
- Calling an LLM-generated proof "formally verified" (Tier A) without `lake env lean` compilation, `#print axioms` verification (`propext`, `Classical.choice`, `Quot.sound` only), and human review of statement adequacy.
- Treating a synthetic CPU fallback (e.g., `cpu_fallback` toy metrics) as a real 7B result.

---

## 3. Global NBI Architecture Diagram

```mermaid
flowchart TD
    subgraph Gov["Human Sovereignty & Protocol (C0–C1)"]
        H["Humans: owner, physicians, external reviewers"]
        PREREG["Pre-registrations + P0 power + NBI-BENCH-REGISTRY.psv"]
        DATA["C0 Public data (Perturb-seq, Visium, GEO, cBioPortal, TCGA) — SHA-256 pinned"]
        H --> PREREG
        DATA --> PREREG
    end

    subgraph PlaneA["PLANE A — Biological & Empirical Models (C2–C4)"]
        CG["1. CellGemma (C2/C3)<br/>Perturbations & latent space<br/>(validation-guarded, zero weight allowed)"]
        OC["2. OrgaCell (C3/C4)<br/>Spatial bridge & OrgaSim-Topo<br/>(A2, Ricci, O(d) sheaf, Hodge)"]
        OG["3. OrgaGemma (C2/C3)<br/>Organ / metastatic tropism<br/>(MSK-MET holdout, random-panel share)"]
        CORE["Mechanistic & statistical backbone (C4)<br/>cellmodel (MSCE, CpG entropy) · callens_maurin (M/R/D/S) · CVODE"]
        CG -->|"signatures & latents (guard F3)"| OC
        OC -->|"tissue structure & topology"| OG
        CORE -.->|"model-free baseline & invariants"| OG
    end

    subgraph OraclesBio["Independent Gates (3 Rivals)"]
        RIV["Matched chance · Wrong object · Model-free baseline<br/>One run, one analysis, SHA-256-frozen script"]
    end

    subgraph PlaneB["PLANE B — Symbolic Memory, Proof & Verdict (C3, C5, C6)"]
        ONG["4. OncoGraph (C3)<br/>OLS4/NCBI ontology graph<br/>R1/R2/R3 anti-leak + strict rollup"]
        LEAN["Lean 4 Kernel (C5)<br/>19 files · 289 theorems · 0 sorry<br/>OncoDSL · Switch · VerdictArithmetic · Ricci"]
        ADB["AureliaDB / LiaDB (C6)<br/>345 experiments (main) · positive, null, refuted<br/>+ program/CLAIMS.psv"]
        ONG <-->|"R1–R3 rules (OncoDSL)"| LEAN
        ONG --> ADB
        LEAN -->|"verdicts & invariants (Tier A)"| ADB
    end

    subgraph PlaneC["PLANE C — Agent Tool Models (not C7/C8, non-biological)"]
        BIO["5. JEPA-BioLM (HiveMind)<br/>Qwen2.5-Coder-7B LoRA<br/>Bioinformatics Python code"]
        LLM["6. JEPA-LeanLM (HiveMind)<br/>1.54B Q8_0 / 7.6B Q4_K_M CPU<br/>Lean 4 tactics & trap ranking"]
        AGORA["HiveMind + AgoraSwarmHermes<br/>Tesla T4 PR queue (>= 4,300 MiB free)<br/>Train-only Dream split (Lesson I4)"]
        AGORA --> BIO
        AGORA --> LLM
    end

    subgraph OraclesEng["Deterministic Engineering Oracles"]
        PYTEST["python3 -I + pytest + d3e0aeb contamination audit"]
        KERNEL["lake env lean + #print axioms + Tri-Axial + statement-lock"]
    end

    PREREG --> PlaneA
    PlaneA --> RIV --> ONG
    RIV --> ADB
    ADB -->|"memory of dead ends & surviving signals"| PREREG

    BIO --> PYTEST -->|"verified analysis helpers (never a bio result, F1)"| PREREG
    LLM --> KERNEL -->|"candidate proofs certified by kernel (F2)"| LEAN
    LEAN -->|"statements only, held-out proofs stripped (F6)"| AGORA
    PREREG -->|"pure post-d3e0aeb helpers, train only (F6)"| AGORA
    AGORA -->|"SHA-256 sealed T4/CPU receipts (never cpu_fallback, F7)"| ADB
```

> **Reading note.** `JEPA-BioLM` and `JEPA-LeanLM` have **no direct arrow** into `CellGemma`, `OrgaCell`, `OrgaGemma`, or `AureliaDB` as biological results. Every edge leaving Plane C must cross a deterministic oracle (`pytest` or `lake env lean`) and a firewall rule (`F1`, `F2`, `F6`, `F7`).

---

## 4. Six-Component Contract & Audited Baseline (2026-12-17)

Unless explicitly marked `pending` in an open PR, counts below reflect `main` (`fddc8f5`) of this repository and `main` (`bdcf84ec`) of `xaviercallens/HiveMind`.

| # | Component | Plane & Layer | Repo / Key Paths | Runtime & Hardware | Exact Role | Mandatory Oracle / Rival | Honest Audited State (2026-12-17, with sources) |
|---|---|---|---|---|---|---|---|
| 1 | **`CellGemma`** | Plane A · `C2` (`C3` latent) | External `google/cellgemma-e4b` (`6212145e`); `sim/t4_cellgemma_*.py`, `sim/cellgemma_latent_probe.py` | 16-bit T4 GPU inference (not trained here); CPU analysis | Gene-knockdown perturbation prior and gene-sentence latent embeddings | Leave-one-out measured mean, wrong gene, matched chance, text-only (latent); validation guard (zero weight allowed) | **PASS** blend `K562` `+0.0067` (`[+0.0039, +0.0095]`, 25% chance share) and `Jurkat` `+0.0086`; `Jurkat G4` 5-vs-3 decodes **PASS** `+0.0012` (`[+0.0001, +0.0022]`, does not beat leave-one-out measured mean `+0.016 [-0.006, +0.040]`). **FAIL** outside likely-seen lines: primary `CD4+` `−0.0069` (101% chance), `iPSC` 1-ctx `−0.0093`, `iPSC` 3-ctx `−0.0358` (guard `= 0`). Latent probe: `rho +0.046` (registered PASS, **below** text-only `0.094`). 4-bit vs 16-bit fidelity: `r = 0.359` (0.95 gate missed). |
| 2 | **`OrgaCell`** | Plane A · `C3`–`C4` | `orgacell/topological_organ_simulator.py`, `orgacell/ricci_and_complex_primitives.py`, `sim/orgacell_*.py`, `sim/run_d234_*.py` | Deterministic CPU (stdlib for `OrgaSim-Topo`, `--selftest` `10/10`); future GPU hooks | Projecting cellular signatures onto spatial tissue sections; discrete geometry/topology (`A2`, Balanced Forman Ricci, `O(d)` sheaf, Hodge `B1·B2 = 0`) | **Whole-set** gene-name permutation (`199` copies), mismatched cell line, size/length-matched random panels | **Measured** signatures: `HepG2` liver metastasis **PASS** (`p = 0.015`), fresh-donor bridges **PASS** (`p = 0.005`), `K562` marrow **FAIL**. `CellGemma`-**predicted** signatures: **no tissue signal** (thymus `p = 0.975`, liver `p = 0.25`, `4.4%` of measured lead). Autoresearch: `0/5` kept. Co-mutation geometry `D234`: colorectal 2/2 (`SYSUCC p = 0.015`, `TCGA p = 0.060`), **breast FAIL** (diff `0.000`, `p = 1.0`). |
| 3 | **`OrgaGemma`** | Plane A · `C2`–`C3` | `orgagemma/v4_confidence_gated_pipeline.py`, `sim/orgagemma_v*.py`, `sim/run_d235_holdout.py` | CPU (`numpy`/`scipy`/`sklearn`); `MSK-MET` holdout (`n = 4,675` patients) | Patient-level organ / metastatic-site tropism with confidence-gated epistatic residual | Model-free registry, plain linear baseline, matched random panels (`D235`) | `v3` sites vs autopsy registry: **FAIL** (`+0.003 [-0.034, +0.040]`). `v4` subtype: **PASS** (`+0.042 [+0.035, +0.049]` within-primary AUROC; generic-label share unmeasured). `v5` instability: **PASS** (`+0.029 [+0.020, +0.039]`, `D235`: median `26.7%` random-panel share). |
| 4 | **`OncoGraph`** *(+ `AureliaDB`)* | Plane B · `C3` *(+ `C6`)* | `ontology/oncograph.py`, `ontology/data/*.psv`, `ontology/stores.py`, `lean/OncoDSL/`, `aureliadb/` | Pure CPU (stdlib `oncograph.py`, DuckDB/Parquet `AureliaDB`) | Ontology-grounded evidence graph (OLS4 / NCBI Gene), cohort-overlap and leakage checks, replication tracking; paired with local Chroma latent index (outside public repo) and `AureliaDB` | `oncograph.py validate`, `leak-check` (`R1`/`R2`/`R3`), strict `rollup`, `lean/OncoDSL/Core.lean` (`17` theorems) | On `main` (`fddc8f5`): **`486`** concepts, **`39`** program slots, **`68`** populations, **`73`** cohorts, **`50`** claims, **`29`** external results, **`994`** edges (`VALIDATE: PASS`). `AureliaDB`: **`345`** experiments (`201` NULL, `57` FORMAL_PROOF, `32` MIXED, `30` FALSIFIED, `13` POSITIVE, `9` PROPOSAL_UNRUN, `3` RECOVERY). *(Pending in `PR #490`: `491` concepts, `1,164` edges, `348` experiments.)* |
| 5 | **`JEPA-BioLM`** | Plane C · cross-cutting | `HiveMind` (`callensxavier/jepa-biolm-v1`); `docs/JEPA-BIOLM-INTEGRATION-2026-12.md`; `sim/jepa_biolm_loop_bridge.py` *(PR `#491`)* | T4 4-bit NF4 LoRA training (`HiveMind`); CPU oracles & scoring (`0 MiB` VRAM) | **Code model** (`Qwen2.5-Coder-7B`): drafts/checks bioinformatics Python helpers. **Predicts no biology.** | `python3 -I`, `pytest`, permanent exclusion of 11 `d3e0aeb` functions, length deconfounding (`\|AUROC_len − 0.5\|`), paired 5-seed scoring | Start `85.48` (5-seed, 8 historical tasks); Amendment **B1** `78.30` (**FAIL / `NOT_MET`**, unpromoted, 3-task validation overfit). **B2** (`36` pure-stdlib post-`d3e0aeb` tasks, `12/12/12`, `tasks_sha256 = c3d6ea49…`) **merged** in `HiveMind#1183` (`2295a2f5`); `AgoraSwarmHermes#11` and `Oncology#491` open (green CI). Awaiting T4 execution. |
| 6 | **`JEPA-LeanLM`** | Plane C · cross-cutting | `HiveMind` (`jepa-leanlm:v3` `1.54B Q8_0`, `jepa-leanlm-7b:v3` `7.6B Q4_K_M`); `docs/JEPA-LEANLM-INTEGRATION-2026-12.md`; `sim/jepa_leanlm_bridge.py` | **CPU-only** inference Ollama `:11434` / FastAPI `:8094` / Cloud Run (`min-instances=0`, `0 MiB` VRAM); T4 training (`HiveMind`) | **Lean 4 tactic model**: proposes proof bodies and ranks formal traps. **Certifies nothing on its own; proves no biology.** | `lake env lean`, `#print axioms` (`propext`, `Classical.choice`, `Quot.sound`), Tri-Axial audit (`0 sorry`/`admit`/`axiom`/`native_decide`), SHA-256 statement-lock | `HiveMind` (`bdcf84ec`) receipts: Trap v3 overall AUROC **`0.638`** `[0.582, 0.693]` on `192` unseen traps (`tactic_reverse` `0.493` [chance], `lemma_subst` `0.613` — Run 4 `mean_last_hybrid` fix in flight); MiniF2F-Test greedy/2-turn `pass@1` **`12.5%`** (`6/48`, `0 sorry`); CPU validation `5/5` non-empty (`8.14 tok/s` 1.54B, `3.28 tok/s` 7.6B), `5/5` adversarial controls blocked (with 1 placeholder on 7.6B and 1 hallucinated lemma on 1.54B). **No benchmark run yet on this repo's `19` `lean/` files.** |

**Supporting backbone (unchanged, `C4`–`C5`):**
- `cellmodel/` (MSCE engine + CpG methylation Shannon entropy added in `PR #489`) and `callens_maurin/` (`M → R → D → lia` + `S`; `E26` concordance `0.7935`–`0.7956`, `O/E` `0.929`–`0.940`).
- `numerics/cvode_switch_dynamics` (Rust CVODE with 4 Lean invariants checked at runtime; observed true error up to `7.8×` tolerance).
- `lean/`: `289` `theorem` declarations in `19` files (`247` after deduplicating the `21` repeated statements in `TopoStability`, `_v2`, `_v3`), `0` `lemma`, `0` `axiom`, `0` `sorry` outside comments. No proof has been read by a human.
- Merged empirical cross-cohort syntheses on `main` (`PR #485`, `31891a3`): Loop 5 (`n = 727` human CRCs, `S_cross` AUROC `0.861`–`0.905`, negative random-panel null share `−16.6%` to `−3.5%`, `4/4` frozen L2 transfers `0.891`–`0.916`) and Loop 7 (microarray → RNA-seq/MS proteomics transfer + `STROMA_6`/CMS4 control). *(Pending in `PR #490`: Loops 8–10 — human ICB-treated cohorts, single-cell `107,394` cells, clinical/pan-cancer meta-analysis `n = 3,071` — plus external review brief.)*

---

## 5. Seven Epistemic Firewall Rules (`F1`–`F7`)

Enforced **fail-closed** by [`sim/nbi_architecture.py`](../sim/nbi_architecture.py) (`--check-edge`).

| ID | Forbidden Flow | Authorization Condition (if any) | What It Prevents |
|---|---|---|---|
| **`F1`** | `JEPA-BioLM` → biological model (`C2`) or biological verdict (`C6`) | Never as a biological result; allowed into the bench (`C1`) only with `--oracle-verified` (`pytest` + zero contamination) | Turning a code-model gain into a fake biological claim or `CellGemma` improvement |
| **`F2`** | `JEPA-LeanLM` → `lean/` (`C5`) Tier A or biological model | Into `C5` only with `--oracle-verified` (`lake env lean` + `#print axioms` + statement-lock); never into biology | Calling an uncompiled or `sorry`/substituted LLM tactic "proved" |
| **`F3`** | Raw `CellGemma` → `OrgaCell` / `OrgaGemma` / downstream use | Only with `--guard-verified` (validation-learned weight, `0` allowed) and 3-rival record | Propagating degradation outside seen lines (`CD4+`, `iPSC`) |
| **`F4`** | `C2`/`C3`/`C4` score → `OncoGraph` as unverified replication | Only after `R1`/`R2`/`R3` check (`--oracle-verified` = `leak-check` `0` errors) and no silent rollup | Double-counting cohorts or silently generalizing subtypes |
| **`F5`** | Any NBI component → clinical output (`diagnosis`, `prognosis`, `treatment`, `clinical_advice`) | **Strictly forbidden** (no override in code) | Research-only scope; zero medical validation |
| **`F6`** | `validation` / `test_ext` / `heldout` split (or `d3e0aeb` function) → `JEPA-BioLM` / `JEPA-LeanLM` training or Dream | Only strictly decontaminated `split = train` | Hold-out leakage (Lesson I4) |
| **`F7`** | `cpu_fallback` / synthetic toy metric → `AureliaDB` as a 7B score | **Strictly forbidden** (keep explicitly tagged `toy_smoke` outside 7B ledgers) | Confusing `AgoraSwarmHermes` 64-dim smoke tests with real T4 7B runs |

---

## 6. End-to-End NBI Research Loop (Loop 11+)

1. **Query memory (`OncoGraph` + `AureliaDB`)**: check prior tests/refutations and population overlaps (`R1`–`R3`).
2. **Pre-register & check power (`C0`–`C1`)**: commit protocol, thresholds, refuting rows, and `P0` preflight before opening target outcomes.
3. **Draft & freeze code (optional: `JEPA-BioLM` under `F1`)**: `JEPA-BioLM` may draft pure helpers, verified by `python3 -I -B <script> --selftest` and pinned by SHA-256.
4. **Run once against the three rivals (Plane A)**: `CellGemma` (under guard `F3`), `OrgaCell`, `OrgaGemma`, or empirical replay; retain raw outputs, seeds, and hidden states.
5. **Formalize invariants & verdict arithmetic (`C5`, optional: `JEPA-LeanLM` under `F2`)**: `sim/verdict_lean.py` + `sim/jepa_leanlm_bridge.py` (CPU-drafted tactics, accepted only via `lake env lean` + `#print axioms` + statement-lock).
6. **Record positives, nulls, and refutations (Plane B)**: update `protocol/NBI-BENCH-REGISTRY.psv`, `OncoGraph` (`validate` + `leak-check`), `AureliaDB` (`ingest-results` + `export-parquet`), and `program/CLAIMS.psv`.
7. **Feed back to engineering models (Plane C, `train` only under `F6`)**: extract new post-`d3e0aeb` pure helpers (`sim/jepa_biolm_loop_bridge.py --extract-candidate`, PR `#491`) and Lean 4 statements (`sim/jepa_leanlm_bridge.py --export-tasks`), open disjoint PRs into `HiveMind` / `AgoraSwarmHermes`, and ingest sealed T4/CPU receipts back into `AureliaDB`.

---

## 7. Expanded Five-Repository Ecosystem & Hardware Contract

| Repository (`xaviercallens/...`) | NBI Plane | Role | Provides to NBI | Receives from NBI |
|---|---|---|---|---|
| `SocrateAI-Scientific-Oncology-Epigenetics` *(this repo)* | A + B (field) | Biological models, `OncoGraph`, `AureliaDB`, `lean/`, `NBI-BENCH-REGISTRY.psv`, protocols, results | Real defects, post-`d3e0aeb` code tasks, Lean 4 statements (proofs stripped), published verdicts | Rules (`Organon`), theorems (`Genetic`), sealed receipts (`HiveMind`), orchestration (`AgoraSwarmHermes`) |
| `SocrateAI-Scientific-OrganonBiosymbolicum` | Method (`C1`) | Generic `A1`–`A10` rules, anti-leak probes, upstream geometry primitives | Protocol templates, domain-agnostic benches | Field testing and new failure modes |
| `SocrateAI-Scientific-Genetic` | B (`C5`) | Generic formal biology in Lean 4 | Reusable checked modules (e.g., epigenetic switch) | Statements to formalize from oncology |
| `HiveMind` | C (models) | T4 training & distribution of `JEPA-BioLM` (PR `#1183` merged) and `JEPA-LeanLM` (`bdcf84ec`) | Weights, 5-seed harnesses, honest AUROC (`N >= 48`), CPU endpoint `:11434` / `:8094`, SHA-256 receipts | Decontaminated `train`/`validation`/`test_ext` banks & external audits |
| `AgoraSwarmHermes` | C (control) | Multi-agent orchestration, Elenchus gate (`44` Lean 4 theorems), Dream/T4 queue (`PR #11` open) | `Lesson I4` Dream catalogs, `>= 4,300 MiB` T4 guard, `10→40%` open-weight cascade | NBI manifests (`sim/nbi_architecture.py --manifest`) & sealed `train` shards |

**Shared hardware & FinOps contract:**
- **This repository** runs all audits and bridges on **CPU** (no model weights or third-party raw matrices in git).
- **Shared T4 GPU** (`socreateai-agora-hermes-node1`): training only, exclusive lease, `>= 4,300 MiB` free VRAM floor, zero direct writes to host system directories. `CellGemma` runs remain paused absent explicit owner approval.
- **`JEPA-LeanLM` inference & oracles**: **CPU-only (`0 MiB` VRAM)**; on GCP Cloud Run, `min-instances = 0` (`$0` idle).

---

## 8. Phased NBI Roadmap (Falsifiable Gates & Kill Criteria)

| Milestone | Indicative Horizon | Concrete Deliverables | Success Criterion (Falsifiable) | Stop / Fallback Criterion | State (2026-12-17) |
|---|---|---|---|---|---|
| **`NBI-0` Foundation & contracts** | Done / immediate | `docs/NBI-ARCHITECTURE-2026-12*.md`, `docs/JEPA-LEANLM-INTEGRATION-2026-12.md`, `protocol/NBI-BENCH-REGISTRY.psv`, `sim/nbi_architecture.py`, `sim/jepa_leanlm_bridge.py`, `sim/test_nbi_architecture.py`, links in `README` & roadmaps | `--audit` `PASS`, `100%` SHA-256 verified, `F1`–`F7` denied by construction, `0` overlap with PR `#490`/`#491` | Any broken digest or leak blocks merge | **Done** (this PR) |
| **`NBI-1` Engineering loop T4/CPU** | 0–1 month | Owner merge of `PR #490`, `PR #491`, `AgoraSwarmHermes#11`; run `T4_biolm_b2_oncology_queue.json`; first CPU `JEPA-LeanLM` bench on `test_ext` split of `lean/`; add model/version nodes to `OncoGraph` | Sealed receipts ingested into `AureliaDB`; `JEPA-BioLM` B2 beats `85.48` & `AUROC >= 0.78` (`N >= 48`); `JEPA-LeanLM` `pass@1` measured at `0 sorry` | If `B2 < 85.48`: log `FAIL`/`NOT_MET`, do not promote; if `JEPA-LeanLM` trails baseline: keep as Turn-1 drafter only | `HiveMind#1183` **merged**; `#490`, `#491`, `#11` **open (green CI)**; runs **pending** |
| **`NBI-2` Biological & formal couplings** | 1–3 months | Formalize decision rules themselves in Lean 4 (beyond `VerdictArithmetic` inequalities); `CellGemma` latent-neighbour test vs text (`0.094`); `OrgaCell` geometry on a high-TMB cancer (lung/melanoma); Loop 11+ (`B2M`-low/`LICENSE_4` under ICB + Smart-seq2 detection-rate control) | Each test pre-registered with `P0 >= 0.80` and 3 rivals; `JEPA-LeanLM` Run 4 `tactic_reverse >= 0.62`; verdict rules compile `0 sorry` | If `D234` fails on lung/melanoma too: close line cleanly; if latent stays `<= 0.094`: keep text baseline | **Pending** (after `NBI-1`) |
| **`NBI-3` Next-gen models & GPU** | 3–12 months | Replay **every** slot in `NBI-BENCH-REGISTRY.psv` on next-generation cell/tissue models at full precision (`> 16 GB` VRAM card); `CellGemma → OrgaCell` bridge; `OrgaGemma` + `OncoGraph` multi-cohort integration | Second point on progress curve: `CellGemma` `95% CI > 0` on `iPSC` or `CD4+`; predicted `OrgaCell` `p < 0.025`; numerical fidelity verified | Keep `CellGemma` weight at `0` wherever guard fails | **Pending** (depends on larger GPU) |
| **`NBI-4` External human review & data** | 6–18+ months | Human-verified dispatch of external critique briefs (oncologists/bioinformaticians); human check of 40 rows in `data/VERIFICATION-SHEET.md`; potential clinical partner for paired collection protocol (perturbation + spatial section + follow-up) | Human-vs-AI error rate published; `>= 1` independent third-party replication; ethics/GDPR approval before any collection | Without clinical partner: remain strictly on public data | **Pending** (depends on external partners) |

---

## 9. Limits & Open Items

1. **No human review** of this document, `sim/nbi_architecture.py`, `sim/jepa_leanlm_bridge.py`, or `lean/`.
2. **`NBI-1` update (2026-12-17, post-merge):** `Oncology#490` (`d09475c`), `Oncology#491` (`e0c876f`), `Oncology#492` (`f75836d`), `AgoraSwarmHermes#11` (`8097d6b`), and `HiveMind#1183` (`2295a2f5`) are all **merged**. `AureliaDB` holds **`348`** experiments (`201` NULL, `57` FORMAL_PROOF, `35` MIXED, `30` FALSIFIED, `13` POSITIVE, `9` PROPOSAL_UNRUN, `3` RECOVERY). `NBI-BENCH-REGISTRY.psv` holds **`29` slots** (`26` verified SHA-256 digests, Loops 8–10 included). The 168-task Lean 4 list ([`JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md`](../protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md)) and pre-registration ([`JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md`](../protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md), `test_ext n = 41`) are published. Remaining executions on target hardware: the T4 `JEPA-BioLM` B2 queue and the first CPU `JEPA-LeanLM` benchmark.
3. **Model/version nodes inside `OncoGraph`: done** → `7` `onco:NBI_Architecture` / `onco:Model_*` nodes + `27` edges added (`498` concepts, `1,191` edges, `0` errors/warnings).
4. **Local `lake env lean` execution**: the Lean 4 toolchain (`elan`/`lake`) is not installed on this CPU VM; `sim/jepa_leanlm_bridge.py` performs static Tri-Axial auditing, SHA-256 statement-lock checks, and `#print axioms` output checks, and never substitutes for real Lean 4 kernel compilation.

---

## 10. Lean 4 Base, CVODE Solver, and Domain Layers Integration (2026-12-17)

*Addendum added 2026-12-17 (stacked on `PR #493`). **Not human-checked.** Research only.*

### 10.1 Explicit Distinction Between Three Layer Axes

| Axis | Values | Role | Examples |
|---|---|---|---|
| **NBI planes** | `A`, `B`, `C` | Epistemic boundary separating biological models, symbolic/formal/verdict, and agent tools | `A`: `CellGemma`/`CVODE`; `B`: `OncoGraph`/`Lean`/`layers/`; `C`: `JEPA-BioLM`/`JEPA-LeanLM` |
| **Socrate epistemic layers** | `C0`–`C6` | Methodological evidence chain ([`FRAMEWORK-SOCRATE-2026-12-EN.md`](FRAMEWORK-SOCRATE-2026-12-EN.md)) | `C0` data, `C1` protocol, `C2`–`C4` models, `C5` formal proof, `C6` verdict store |
| **Domain layers (`layers/`)** | `L1`–`L6` + `intake` | Oncology domain-slot taxonomy of **`261` slots** ([`layers/STATUS.md`](../layers/STATUS.md)) | `L1` biology (`19`), `L2` organs (`41`), `L3` treatments (`46`), `L4` diagnostics (`45`), `L5` risk (`44`), `L6` prevention (`52`), `intake` (`14`) |

### 10.2 Actual Lean 4 Gate-Log Coverage (`results/lean_gate_*.txt`)

`audit_lean_gate_logs` in [`sim/nbi_architecture.py`](../sim/nbi_architecture.py) checks all **`21`** `results/lean_gate_*.txt` files against the **`19`** `lean/**/*.lean` files using **exact on-disk SHA-256 matching** (no local `lake` compilation was executed on this CPU VM):

- **`16` `ESTABLISHED` logs** (producer `v4.34.1` + examiner `v4.34.0-rc2`, `1` positive + `3` negative controls `N1 sorry` / `N2 axiom` / `N3 no axioms line`), of which **`10` distinct `.lean` files** match their **current on-disk SHA-256**: `DualModel`, `MethylationHistone`, `MethylationNecessity`, `MethylationRegion`, `MethylationSwitch`, `MethylationThreshold`, `NetworkModel`, `ToySwitch`, `TopoStability_v2`, `TopoStability_v3`.
- **`1` file with stale `ESTABLISHED` logs**: `lean/VerdictArithmetic.lean` (`v1`–`v6` all record `ESTABLISHED`, yet `v6` logs SHA-256 `65552577bb…` vs `0bbb53c3f1…` currently on disk → requires a `v7` Lean 4 re-gate). The Python generator [`sim/verdict_lean.py`](../sim/verdict_lean.py) passes `--selftest` **`9/9`** live.
- **`1` superseded `NOT ESTABLISHED` file**: `lean/TopoStability.lean` (`lean_gate_log.txt` + `lean_gate_diagnostic.txt`), superseded by `_v2` and `_v3`.
- **`3` historical `NOT ESTABLISHED` and `1` `UNINFORMATIVE` logs** retained honestly.
- **`7` `.lean` files with no `results/lean_gate_*.txt` file**: `lean/MethylationInvariance.lean`, `lean/OncoDSL/{Core,Data,Examples}.lean`, `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean`, `lean/compat_v4341/{PersistentHomologyAndPACBayes,RademacherHoeffdingAndStability}.lean` *(the last three carry writer-reported `ext/D*` artifacts, distinct from producer+examiner `lean_gate_*.txt` logs)*.

### 10.3 Rust CVODE Solver & Exact Rational Checkers (`cvode_solver`, Plane A · `C4`)

- **Rust crates**: `numerics/cvode_methylation` and `numerics/cvode_switch_dynamics` depend on an external `rusty-sundials @ 122b6e8` checkout **not present on this VM** (`local_build_possible = false`; no local Rust build claimed).
- **Recorded log [`results/switch_dynamics_20261212b_log.txt`](../results/switch_dynamics_20261212b_log.txt)**: **`4/4` Lean-backed runtime checks pass** (`C1` simplex, `C2` velocity bounds, `C3` witness at `theta = 1`, `C4` uniqueness for `theta <= 2/3`), `rtol = 1e-10`, `atol = 1e-13`, interpolated `Task::OneStep + get_dky` output (working around `Task::Normal` `ErrTestFailure` at `rtol <= 1e-8`). Model equations only.
- **Exact checkers**:
  - [`sim/witness_check.py`](../sim/witness_check.py) (re-run live): **`1` positive + `4` negative controls `[PASS]`**, `ACCEPTED`.
  - [`sim/solver_error.py`](../sim/solver_error.py) (re-run live): max true error / tolerance ratio **`7.824`** (`T_lo`, `rtol = 1e-8`, species `m`; `exceeds 1: True`, `exceeds 10: False`; logarithmic-norm lemma in prose, **Tier C**).
  - [`sim/enclosure.py`](../sim/enclosure.py) (not re-run in full: `1,822 s` wall time + requires `numpy`; verified via [`results/enclosure_log.txt`](../results/enclosure_log.txt)): **`3` positive + `3` negative controls `[PASS]`**, max half-width `4.833e-26` (`T_lo`) and `6.320e-23` (`T_hi`) vs `1e-10` target (**Tier C**, prose lemma).

### 10.4 Honest State of Domain Layers `layers/` (`261` Slots)

- **Structure (`layers/STATUS.md`)**: `7` layers, `261` slots (`0` `EMPTY`, `126` `DESIGNED`, `132` `PRIOR`, `3` `FITTED` [`l1_clonal_core`, `l2_colorectal`, `l3_repurposed_aspirin_nsaid`, each with explicit caveats], **`0` `VALIDATED_INTERNAL`**, **`0` `VALIDATED_EXTERNAL`**).
- **L1 non-cancer unit-validation gate ([`layers/unit_validation/GATE.md`](../layers/unit_validation/GATE.md))**: **`0/19` `TESTED-PASS`**, **`6` `TESTED-FAIL`** (`U0/U1/U2/U4/U5/U6/U9`), **`1` `TESTED-INCONCLUSIVE`** (`U3`), **`12` `UNTESTED`**.
- **Automated positive/negative control suite (`--with-controls`)**: `layers/core/validate.py` (`--selftest` + `ACCEPTED`), `extra_lint.py` (`14/14` + `CLEAN`), `sim/layers_schema_check.py` (`17` valid + `101` invalid fixtures; `21` unit tests; `664/672` mutants killed, `8` equivalent, `0` survivors), `sim/layers_intake_validate.py` (`--selftest` + `ACCEPTED`: `38` cohorts incl. `11` tier `X` only, `17` resources, `55` fields), `sim/layers_citation_audit.py` (`5/5` + `802/802` PMIDs registered; `1` retracted `PMID:35912147` **already flagged and excluded** in both cards), `sim/check_ledger.py` (`1` positive + `8` negative + `ACCEPTED` `132` rows), `sim/t4_readiness_check.py` (`--selftest` `8/8`), and `ontology/oncograph.py selftest` (`14/14`).
- **Updated registry & `OncoGraph`**: `OncoGraph` now holds **`508` concepts** (`+3` substrate + `+7` `onco:Layer_*` nodes) and **`1,213` edges** (`+22` edges, `0` errors/warnings). `protocol/NBI-BENCH-REGISTRY.psv` holds **`44` slots** (`41` verified SHA-256 digests). Tesla T4 GPU and CPU/Mathlib resource needs are declared to `AgoraSwarmHermes` via a dedicated PR (`docs/ONCOLOGY_T4_GPU_REQUIREMENTS_2026_12_17.md` + `workflows/oncology_t4_gpu_demand_manifest.yaml`).

---

## 11. Update 2026-12-26: `JEPA-Gene` (Plane A · `C2-DNA`), Guard `F3b`, and `JEPA-DNA` / `HiveMind` (`JEPA-X²` & `LeJEPA`) Convergence

*Addendum added 2026-12-26 by a language model (Antigravity / Gemini). **Not human-checked.** Research only: no clinical claims (`F5`). Complete specification & implementation plan: [`docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`](JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md).*

### 11.1 Seventh Canonical Component: `JEPA-Gene` (Plane A · `C2-DNA`) vs `JEPA-BioLM` (Plane C)

To close the missing link between **DNA sequence / CpG methylation** and the cellular/tissue layers (`CellGemma` → `OrgaCell` → `OrgaGemma`), the NBI architecture expands from **six** to **seven canonical components**, keeping epistemic rule **`F1`** strictly intact:

- **`JEPA-Gene` (Plane A · `C2-DNA`)**: biological genomic and epigenetic sequence foundation model grounded in `NVIDIA-BioNeMo/JEPA-DNA` (Larey et al., `arXiv:2602.17162v4`, Apache-2.0: `nvidia/NV-JEPA-DNA-NTv3` `100M`, `nvidia/NV-JEPA-DNA-DNABERT2` `117M`, `nvidia/NV-JEPA-DNA-HyenaDNA`).
  - **New firewall rule `F3b`** (`sim/nbi_architecture.py`): raw `JEPA-Gene` embeddings/scores cannot flow downstream to `CellGemma`, `OrgaCell`, `OrgaGemma`, or `mechanistic_core` without `--guard-verified` learned on validation chromosomes (`chr18–19`) against **three mandatory rivals**: plain model-free **`GC + CpG O/E + k-mer`** (`k = 1..4`) baseline, exact ungrounded backbone (`NTv3`/`DNABERT-2`), and dinucleotide-preserving shuffle (`2,000` permutations). **Zero weight mandatory** whenever it fails to beat the plain baseline.
  - **Explicit clinical exclusion (`F5`)**: zero-shot clinical variant pathogenicity (`ClinVar 0.527`, `BRCA1 0.527` in `arXiv:2602.17162v4` Table 1) is explicitly out of scope.
  - **Local anchors**: [`protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`](../protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md), [`sim/jepa_gene_scaffold.py`](../sim/jepa_gene_scaffold.py) (`--selftest` `12/12`, `0 MiB` VRAM), [`lean/JepaGeneInvariants.lean`](../lean/JepaGeneInvariants.lean) (`15` theorems, `0 sorry`, writer-reported **uncompiled** draft on this CPU VM — Tier `X`), `OncoGraph` node `onco:Model_JEPA_Gene`, and reference `ext:larey2026jepadna`.
- **`JEPA-BioLM` (Plane C · `agent_tool`)**: remains strictly a **bioinformatics Python code model** (`Qwen2.5-Coder-7B` LoRA; B2 failed `85.73` vs `89` gate; `DPO v4` `3/3` Bio seeds `MET` in `HiveMind` as of `2026-12-23`; B3 bank staged). `jepa_biolm → jepa_gene` is **denied (`F1`)** as a biological predictor.

### 11.2 Cross-Repo Convergence: `JEPA-DNA` → `HiveMind` (`JEPA-X²` / `Gwaya2` / `LeJEPA`)

Table 3 ablations in `arXiv:2602.17162v4` directly target the two blocking `NOT_MET` gates on **`HiveMind` / `Gwaya2`** (`E_GWAYA2_JEPAX2_FIRST_LOOP_INTEGRATION_2026-12-24.json`: `E17_good_views = NOT_MET`, `M4.2 RankMe > 20 = NOT_MET`):
1. **Deterministic `VICReg` branch + non-vanishing pairwise-cosine `diversity_loss`** (lower bound $-\frac{1}{B-1}$), paired with a controlled **`VICReg` vs `LeJEPA` (Balestriero 2025)** factorial.
2. **2-stage `freeze_encoder_steps` warmup + 4-layer Transformer predictor + latent re-masking**, transferable to code/proof views inside `<= 6,656 MiB` WDDM (`8 GB` consumer GPUs) and `>= 4,300 MiB` free T4 floor.
3. **`SGDM (momentum = 0.9)` vs `AdamW` ablation** targeting `Rust B` inter-seed variance (`±3.23`).

### 11.3 Live Audited State (2026-12-26) & Milestone **`NBI-2b`**

- **Merged empirical loops (`main @ 0423082`)**: **Loops 1–20** (including Loop 17 PARPi+ICB `MEDIOLA-WOO`, Loop 18 CAR-T plasma `cfRNA` across 3 DFCI cohorts, Loop 19 HPV vaccine `PRGN-2009 ± pembrolizumab` `468,930` scRNA cells, Loop 20 SCLC `tarlatamab` APEX `cfEpigenome` `GSE324850` `MIXED 6/10`). **Loop 21** (`GSE330106`, `144`-library 4-HDACi factorial, `NOT_CONFIRMED_SCIENTIFIC 0/8 | H10 QC CONFIRMED`) is open in `PR #539` (CI green `2/2`, awaiting owner merge).
- **Live memory & mechanical audit (`2026-12-26`)**: `AureliaDB` **`360`** experiments (`2,575` edges), `OncoGraph` **`569`** concepts / **`99`** cohorts / **`76`** claims / **`65`** external results / **`1,577`** edges (`0` errors/warnings), `protocol/NBI-BENCH-REGISTRY.psv` **`49`** slots (`46` SHA-256 verified), `lean/` **`23`** files (`376` `theorem` declarations, `0 sorry`, of which `4` December 2026 modules are uncompiled on this CPU VM), firewall **`26/26`**.
- **New milestone `NBI-2b` (0–3 months, parallel to `NBI-2`)**: run `NBI-DNA-1` (`G1`, `< 500 MiB` VRAM via `AgoraSwarmHermes` PR) and unblock `E17_good_views` + `M4.2 RankMe > 20` on `HiveMind` (Axe 1) before deciding on `G2` (`NTv3_8M` LoRA).

