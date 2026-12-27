# Global roadmap: models, topology, graph, latent space, and synergy of the three repositories (December 2026)

*English translation of `docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md`, written on 2026-12-13 by a language model (Claude), at the request of the head of the laboratory (Socrate AI Lab, an independent French non-profit association under the law of 1901). Not human-checked; the translation has not been checked by a human either. If the two versions differ, the French one is the reference. Research only: no diagnostic or therapeutic recommendation, no health advice. This document complements `docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12.md` and agrees with `docs/JOURNAL-SOCRATE-2026-12.md`. **Everything after section 1 is a proposal, except the lines marked "done": nothing else in it is measured, nothing is promised.** Section 5 proposes a data collection protocol; it can only be carried out by a medical team, with the opinion of an ethics committee.*

## 1. Starting point: what the failures taught

Each line is a result of the repository. The third column is what it forces us to change. The words: the **blend** is the observed mean corrected by a small share of the model's prediction; the **guard** is a weight chosen on a validation half, zero allowed.

| Measured limit or refutation | Lesson | Improvement that follows | File |
|---|---|---|---|
| CellGemma: useful blend on K562 (+0.0067 [+0.0039, +0.0095]) and Jurkat (+0.0086 [+0.0056, +0.0118]); failure on primary CD4+ (−0.0069, not distinguishable from chance) and iPSC (−0.0093, better than chance, below the observed mean) | the model's knowledge stops roughly where the cell lines it probably saw stop | "seen or not seen" register; use the model only under guard | `results/cellgemma_blend_prior_20261210_facts.md`, `results/cellgemma_blend_secondary_jurkat_first_run_20261210_facts.md`, `results/cellgemma_cd4_blend_20261211_facts.md`, `results/cellgemma_ipsc_blend_20261212_facts.md` |
| Several control contexts: Jurkat test missed (+0.0088 [−0.0023, +0.0206]); iPSC test with three contexts: FAIL (−0.0358 [−0.0488, −0.0219]), although three contexts are worth +0.0066 more than one | a setting that helps a little does not make up for a model far below the observed mean (−0.1784 alone) | the guard picked a zero weight: keep it; power computed before each run on a graphics card | `results/cellgemma_jurkat_ctx_20261211_facts.md`, `results/cellgemma_ipsc_ctx3_20261212_facts.md` |
| Technical causes looked for: the 700-token limit is not binding (330 to 347 genes written, 250 kept); 42 % of short answers in CD4+, but setting them aside changes nothing (−0.0006 [−0.0021, +0.0009]); the decoder intended for primary immune cells does worse (−0.0295 relative to the registered decoder) | a plausible technical cause is tested with a rule, not assumed | length guard kept as a protection, not presented as an improvement | `results/decode_length_diagnostic_20261213_facts.md`, `results/guard_replay_20261213_facts.md` |
| Predicted signatures in tissue (OrgaCell): no signal (thymus p 0.975; liver p 0.25); measured signatures useful | predicting an effect in culture is not enough to read a tissue | look for data that link perturbation and tissue (section 5) | `results/orgacell_tcell_predicted_20261209_facts.md` |
| Co-mutation geometry (D234): 0 primary tests out of 6 in the first run; colorectal replication 2 out of 2; against random panels: SYSUCC p 0.015, TCGA p 0.060; **breast: FAIL**, difference 0.000, p 1.0, not distinguishable from matched panels (p 0.70) | a geometric signal can depend on the choice of panel, and may not carry over to another cancer; on breast, none of the edges chosen on one half exists in the other | null of the statistic under test, by default; panels also matched on gene length (done for breast) | `results/orgasim_topo_phase2_d234_20261210_facts.md`, `results/d234_colorectal_replication_20261212_facts.md`, `results/d234_p1_panel_null_20261212_facts.md`, `results/d234_p1_third_cancer_20261213_facts.md` |
| A constant gene made a flow computation loop | degenerate cases break graph algorithms | numerical guards and a step log, corrected by amendment | not found during this revision (section 6) |
| OrgaGemma v5: a real gain (+0.029 AUROC, D235), of which random panels reproduce a median share of 26.7 %; over twelve packages the mean share is about 60 %, from 5 % to over 100 % | panel size explains part of the gains, and how much varies widely with the question | always publish the share of chance | `results/orgagemma_v5_holdout_d235_20261210_facts.md`, `results/random_panel_share_synthesis_20261210_facts.md` |
| Dual model (E26): no better than the cell model (0.7935) or the statistical one (0.7956) | two models that agree do not add up | couple through a parameter measured from outside, not by simple blending | `results/dual_model_log.txt` |
| Latent probe: registered pass at the last layer (rho +0.046, p 0.001), but the text alone reaches 0.094; nothing at the middle layer | "better than chance" can come from the words of the prompt; the model adds nothing to the sentence on this dataset | mandatory baseline without the model; the text is the rival to beat | `results/cellgemma_latent_probe_20261213_facts.md` |
| The 4-bit version of the model does not reproduce the 16-bit version: median correlation 0.359 (gate at 0.95 missed) | the machine limits the measurement itself | 4-bit outputs marked "unverified"; replay the bench as soon as a larger card is available | `results/t4_fidelity_20261204_facts.md` |
| Replay of a paper: a simple test found 0 genes, a negative-binomial test finds 98 | the power of the test changes the conclusion | a replay uses a test at least as powerful as the paper's | `results/mait_enterococcus_replay_20261212_facts.md`, `results/mait_nb_replay_20261213_facts.md` |
| Errors of the model that writes ("not computed" when the value existed; a wrong D245 correction; an analysis script stopped on a missing gene) | the automatic author makes mistakes too | review by recomputation, published errata, second analysis named as such | `protocol/AMENDMENTS.md`, `results/guard_replay_20261213_facts.md` |

## 2. Four technical axes

### 2.1 Language and cell models: following their evolution without redoing the work

- **Frozen bench.** Each registered test (K562, HepG2, Jurkat, CD4+, iPSC, liver) becomes a slot that one command can replay on any new model. First deliverable: a registry of the slots with hashes, and one column per model version. It does not exist yet.
- **Improve the use of CellGemma, not the model itself** (we do not train it). Done: several control contexts (+0.0066, not enough); weight learned under validation (zero on iPSC); length diagnostic (the 700-token limit is not the cause). Registered, with no result on `main` on 2026-12-13: five decodes instead of three on 60 Jurkat knockdowns (G4), judged registrable by power simulation (`protocol/CELLGEMMA-G4-FIVE-DECODES-PREREG.md`, `results/cellgemma_g4_preflight_20261213_log.txt`). To do with a larger card: full precision.
- **What would decide real progress**: an interval above zero on CD4+ and iPSC.

### 2.2 Latent space and vector techniques: the model as a knowledge base

- **Step 1 (done, 2026-12-13).** The internal geometry of the model predicts the similarity of measured effects better than chance (rho +0.046), but half as well as the text alone (0.094). The registered rule gives PASS; the useful question, "beyond the text?", has the answer no.
- **Step 2.** Neighbourhood search: for an unmeasured gene, borrow the mean effect of its measured neighbours. It is of interest only with text neighbours as a control.
- **Step 3.** Paths and optimisation in latent space (directions associated with a biological pathway), always against the three comparisons: matched chance, wrong object, baseline without the model.
- **If a step fails**: it is published, and the slot stays in the bench for the next model.
- **Infrastructure.** A vector index of the representations extracted at each run. First step done: the hidden states of the 392 gene sentences can be indexed (`ontology/README.md`); they stay outside the public repository.

### 2.3 Topology and graph

- **Knowledge graph** (`ontology/`): add the models and their versions, the bench slots, and the "replayed on" links. It becomes the memory of what was tested, by whom, on what. The AureliaDB database (`aureliadb/`, 326 experiments) already stores the results, positive, null and refuted.
- **Topology and geometry.** Done: null by random panels on colorectal; test on another cancer (breast: FAIL); panels matched on gene length. Proposed: a cancer with a high mutation burden (lung, melanoma), as a new registered test. If the property holds only in the colon, the path closes cleanly.
- **Joining graph and latent space.** Compare the neighbourhood of a gene in the co-mutation graph and in latent space. Agreement between two independent sources would be worth more than either alone. This is a hypothesis, to be registered before it is looked at.

### 2.4 Neuro-symbolic: what Lean guarantees

- Lean checks the **mathematical statements on the models** (epigenetic switch: when a memory is impossible) and **the arithmetic of verdicts**. It checks nothing about a cell.
- State on 2026-12-13: 289 `theorem` declarations in 19 files under `lean/` (counted with `git grep`; detail in `docs/FRAMEWORK-SOCRATE-2026-12-EN.md`, section 2). Among them, 79 verdict comparisons (`lean/VerdictArithmetic.lean`): there Lean checks the comparison of the numbers, not that the comparison is the registered rule.
- Proposed next step: formalise the decision rules themselves (threshold, interval, share of chance), so that a verdict cannot be written in contradiction with its numbers.

## 3. Synergy of the three repositories

The three repositories are public (checked on 2026-12-13). The version of 2026-12-12 described the first one as private.

| Repository | Role | What it gives the other two | What it receives from them |
|---|---|---|---|
| Oncology-Epigenetics | the field: models, tests, results | real defects, hence rules; models to formalise | protocol and tools (Organon), theorems (Genetic) |
| OrganonBiosymbolicum | the method: protocol, bench, generic tools | rules A1 to A10, similarity probe, launcher template | the test of the field |
| Genetic | formal biology in Lean | reusable checked statements | models from the field, proof conventions of Organon |

**Proposed cycle.** A defect observed in oncology becomes a rule in Organon. A model used in oncology becomes a statement in Genetic. Both come back as constraints on the next test.

## 4. Proposed calendar

| Horizon | Actions | Stopping or success criterion | State on 2026-12-13 |
|---|---|---|---|
| 0 to 1 month | finish the 3-context test and the latent probe; frozen-bench registry; models and versions in the graph | results published, whatever they are | 3-context test: done (FAIL); latent probe: done (pass, below the text); registry and graph: to do |
| 1 to 3 months | neighbourhood search, with the text as a control; geometry on a cancer with a high mutation burden; formalisation of the verdict rules; generic launcher in Organon | each test registered before it is launched | second cancer: done on breast (FAIL); the rest to do |
| 3 to 12 months | replay the whole bench on the next version of the model and on a larger card; first dataset from section 5, if a medical partner exists | the progress curve has a second point | to do |
| beyond | top-down and bottom-up coupling through a measured parameter; opening the bench to other teams | replication by a third party | to do |

## 5. Proposal: a collection protocol for better data

**Status.** A design proposal, written by a language model. It describes no care and changes no patient management. Carrying it out would require a physician investigator, the opinion of an ethics committee (in France, a comité de protection des personnes), the written consent of the participants and compliance with the GDPR. The laboratory can do nothing with it alone.

**Why.** Our failures point to the missing data: perturbations in primary cells with real controls (CD4+), and a link between perturbation and tissue (OrgaCell).

| Element | What we propose | Defect it corrects |
|---|---|---|
| Paired samples | same patient: tumour tissue and neighbouring tissue, before and after a treatment already decided by the care team | comparisons between different patients |
| Ex vivo on organoids or patient-derived sections | silencing of genes from a panel fixed in advance, with enough non-targeting controls | controls almost absent (CD4+: 5 cells) |
| Paired spatial section | an adjacent section of the same block | no link between effect in culture and tissue |
| Patient-level split, fixed before | list of test patients sealed by a third party and opened once | leaks between training and test |
| Size computed before | number of patients and of cells per target from a power calculation | under-powered tests |
| Register of dates | date of public deposit of each dataset, to know which models may have seen it | "unseen by us" taken for "unseen by the model" |
| Single metadata schema | ontology identifiers (tissue, cell type, disease), batch, delay before freezing | batch effects that cannot be measured |
| Planned negative controls | targets with no expected effect, technical replicates | noise that cannot be quantified |
| Follow-up | link, under pseudonym and with consent, to the clinical course | no bridge between a computed score and the statistical model |
| Openness | derived data and protocol public; raw data under controlled access | replication impossible |

**What this protocol does not say.** It does not say which treatment to give, nor that a score drawn from these data would have clinical value. It describes how to obtain data that would allow this to be tested.

## 6. Limits

Written by the model that did part of the work. The axes of section 2 assume better models and a larger card, which are not secured. Section 5 assumes a medical partner that does not exist today. No calendar is a commitment. Three statements carried over from the version of 2026-12-12 were not found in a file by a quick search during this revision: the "5 cells" of control for CD4+ (section 5), the constant gene that made a flow computation loop, and the wrong D245 correction (section 1). They are left as they were and flagged here.

---

## 7. Update 2026-12-17: Global NBI Architecture and Five-Repository Synergy

*Added 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked. `Feedback read: REV-2026-12-14-07`. The historical 2026-12-13 text of sections 1–6 is preserved untouched above. Full specification: [`docs/NBI-ARCHITECTURE-2026-12-EN.md`](NBI-ARCHITECTURE-2026-12-EN.md).*

### What moved since 2026-12-13 (updated post-merge `NBI-1`)
- **Frozen-bench registry (section 2.1): done** → [`protocol/NBI-BENCH-REGISTRY.psv`](../protocol/NBI-BENCH-REGISTRY.psv) (**`29` slots** across all 6 NBI components, Loops 8–10, and mechanistic core; **`26` SHA-256 digests** verified automatically by `python3 -I -B sim/nbi_architecture.py --audit --with-all`).
- **`CellGemma` G4 (5 vs 3 decodes, Jurkat): done** → **PASS** `+0.0012` `[+0.0001, +0.0022]`, though still not beating the leave-one-out measured mean (`+0.016 [−0.006, +0.040]`) (`results/cellgemma_g4_five_decodes_20261213_facts.md`).
- **Empirical Loops 1–10 & external brief: merged** to `main` (`PR #485` `31891a3`, `PR #489` `fddc8f5`, `PR #490` `d09475c` — human ICB-treated cohorts, single-cell `107,394` cells, clinical/pan-cancer meta-analysis `n = 3,071`). `AureliaDB` holds **`348`** experiments and `OncoGraph` holds **`498` concepts / `1,191` edges** (incl. `7` NBI/model nodes, `0` errors/warnings).
- **`JEPA-BioLM` integration (Amendment B2): stack merged** across all 3 repos (`HiveMind#1183` `2295a2f5`, `AgoraSwarmHermes#11` `8097d6b`, `Oncology#491` `e0c876f`); awaiting T4 execution.
- **`JEPA-LeanLM` integration: bridge, list & pre-registration published** → [`docs/JEPA-LEANLM-INTEGRATION-2026-12.md`](JEPA-LEANLM-INTEGRATION-2026-12.md), [`sim/jepa_leanlm_bridge.py`](../sim/jepa_leanlm_bridge.py), [`protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md`](../protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md) (`168` deduplicated tasks `85/42/41`, `tasks_sha256 = a6331eff…`), and [`protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md`](../protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md) (`test_ext n = 41`).

### Synergy expanded from three to five repositories (NBI architecture)

Alongside the three repositories of section 3 (`Oncology-Epigenetics`, `OrganonBiosymbolicum`, `Genetic`), two **Plane C** engineering repositories join the loop (strictly separated from biological results by firewall rules `F1`–`F7` in [`sim/nbi_architecture.py`](../sim/nbi_architecture.py)):

| Repository (`xaviercallens/...`) | NBI Plane | Role | Provides |
|---|---|---|---|
| `SocrateAI-Scientific-Oncology-Epigenetics` | A + B | Biological field, `OncoGraph`, `AureliaDB`, `lean/`, frozen bench | `CellGemma`/`OrgaCell`/`OrgaGemma`, decontaminated tasks, verdicts |
| `SocrateAI-Scientific-OrganonBiosymbolicum` | Method (`C1`) | Generic `A1`–`A10` rules, generic benches | Protocol templates and anti-leak probes |
| `SocrateAI-Scientific-Genetic` | B (`C5`) | Formal biology in Lean 4 | Reusable non-cancer-specific theorems |
| `HiveMind` | C | T4 training & CPU serving for `JEPA-BioLM` and `JEPA-LeanLM` | 5-seed harnesses, honest AUROC (`N >= 48`), Ollama/FastAPI CPU (`0 MiB` VRAM), SHA-256 receipts |
| `AgoraSwarmHermes` | C | Multi-agent orchestration, Elenchus gate (`44` Lean 4 theorems), Dream T4 | Train-only `Lesson I4` catalogs, `>= 4,300 MiB` VRAM guard |

### NBI milestone summary (`NBI-0` → `NBI-4`, details in `docs/NBI-ARCHITECTURE-2026-12-EN.md` §8)
- **`NBI-0` (done, this PR):** FR/EN NBI specs, `F1`–`F7` firewall contract, SHA-256 registry (`26` slots), `JEPA-LeanLM` bridge.
- **`NBI-1` (0–1 month):** owner merges (`#490`, `#491`, `AgoraSwarmHermes#11`), T4 run of `JEPA-BioLM` B2, first CPU `JEPA-LeanLM` benchmark on `lean/` (`test_ext`), model/version nodes in `OncoGraph`.
- **`NBI-2` (1–3 months):** Lean 4 formalization of decision rules themselves, `CellGemma` latent-neighbour test vs text (`0.094`), `OrgaCell` geometry on a high-TMB cancer (lung/melanoma), Loop 11+.
- **`NBI-3` (3–12 months):** full bench replay on next-generation models at full precision (`> 16 GB` VRAM).
- **`NBI-4` (6–18+ months):** external human review (oncologists/bioinformaticians), human check of 40 rows in `data/VERIFICATION-SHEET.md`, section 5 collection protocol if a medical partner and ethics approval exist.

---

## 8. Update 2026-12-26: `JEPA-Gene` (`C2-DNA`), `JEPA-DNA` / `JEPA-X²` / `LeJEPA` Convergence, and Loops 11–21

*Added 2026-12-26 by a language model (Antigravity / Gemini). **Not human-checked.** Research only (`F5`). Complete implementation plan: [`docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`](JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md).*

### Completed since 2026-12-17
- **Empirical Loops 11–20 merged** on `main` (`0423082`): neuroblastoma DNMT1i+STING (`9/10`), protein frustration honest null (`2/13`), NSCLC pembro±vorinostat RCT (`2/10`), HNSCC alcohol + 3-cohort 450K methylation (`n = 409`), simultaneous NHANES exposome (`n = 24,359`), `MEDIOLA-WOO` PARPi+ICB (Loop 17), CAR-T plasma `cfRNA` (`3` cohorts, Loop 18), `PRGN-2009 ± pembrolizumab` scRNA (`468,930` cells, Loop 19), and SCLC `tarlatamab` APEX `cfEpigenome` (`GSE324850`, Loop 20, `MIXED 6/10`). **Loop 21** (`GSE330106`, `144`-library 4-HDACi audit, `NOT_CONFIRMED_SCIENTIFIC 0/8 | H10 QC CONFIRMED`) is open in `PR #539` (CI green, awaiting owner merge).
- **`JEPA-BioLM` (Plane C, Python code)**: B2 failed `>= 89` gate (`85.73`, unpromoted, archived); B3 bank (`36` algorithms + `212` length-balanced DPO pairs) staged; `HiveMind` `DPO v4` (`2026-12-23`) reports `3/3` Bio seeds `MET`.
- **Plain-language physician review brief (`18` pages, `4` cohort-grounded illustrative cases, `PR #521` merged)**: ready for external physician critique.
- **`JEPA-Gene` added (Plane A · `C2-DNA`)**: biological DNA/epigenetic sequence model strictly separated from `JEPA-BioLM` (`F1`), protected by new Guard **`F3b`** (`sim/nbi_architecture.py`), with CPU scaffold `sim/jepa_gene_scaffold.py` (`12/12`), pre-registration `NBI-DNA-1`, and uncompiled Lean 4 draft `lean/JepaGeneInvariants.lean` (`15` theorems, `0 sorry`).

### Next Immediate Tracks (`NBI-2b`, 0–3 months)
1. **Track 1 (`HiveMind` / `JEPA-X²` / `Gwaya2`, Plane C)**: transfer `JEPA-DNA` ablations (`arXiv:2602.17162v4`: deterministic `VICReg` + pairwise cosine `diversity_loss` + 2-stage `freeze_encoder_steps` + `SGDM` vs `AdamW` + `VICReg` vs `LeJEPA` factorial) to unblock `E17_good_views` and `M4.2 RankMe > 20` within `<= 6,656 MiB` WDDM (`8 GB`) and `>= 4,300 MiB` free T4 floor.
2. **Track 2 (`JEPA-Gene` Phase `G1`, Plane A · `C2-DNA`, `< 500 MiB` VRAM via `AgoraSwarmHermes`)**: execute `NBI-DNA-1` (frozen `NV-JEPA-DNA-NTv3/DNABERT2` vs ungrounded backbones vs `GC/CpG/k-mer` baseline vs dinucleotide shuffle on held-out `chr20–22`; clinical variants excluded). Proceed to Phase `G2` (`NTv3_8M` LoRA `<= 4–6 GiB` VRAM) only if `G1` beats the plain baseline.
3. **Track 3 (Formalization & external human critique)**: compile the `4` December 2026 Lean 4 drafts on a `lake` host and dispatch the external physician/author review briefs.


