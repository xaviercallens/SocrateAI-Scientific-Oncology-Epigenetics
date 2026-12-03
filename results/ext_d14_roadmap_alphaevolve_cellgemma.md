Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Stream D14: Formal SocrateAI AlphaEvolve x CellGemma Strategic Roadmap, Autonomous Goals & Loops Specification (Phases 0-4), Candidate Dead Ends Proposed for Deprioritisation (DRAFT), and Discovery Traceability Matrix.
Research infrastructure and hypothesis generation only (layers/POLICY.md). Zero clinical claims, zero personal risk advice, zero NHANES or patient outcome data touched.

# SocrateAI AlphaEvolve x CellGemma Strategic Roadmap & Autonomous Discovery Specification (GOAL-D14 / LOOP-D14)

- **Rule commit seen:** `22d4bb204a06f31ee8e859745a3f14d894b10b61` (`main` HEAD)
- **Repository baseline (`[V]` from disk):** `132` data rows (header excluded) in `program/CLAIMS.psv`, `79` data rows in `program/VERDICTS.psv`, `40` rows in `data/VERIFICATION-SHEET.md` (`0/40` human-checked), `261` layer slots (`3` `FITTED`, `0` `VALIDATED_EXTERNAL`).
- **Machine-readable companion files:** `results/ext_d14_roadmap_alphaevolve_cellgemma.json` (DAG JSON), `results/ext_d14_roadmap_milestones.psv` (15-milestone traceability table), `results/ext_d14_roadmap_alphaevolve_cellgemma_facts.md` (provenance hand-back).
- **Wave 4 Integration Hooks:** Cross-link records (placeholders were resolved by the writer; see Corrections after review) ``ext/D12-cellgemma-phase2-k562-hepg2-panel` (`da91f7b`)` (CellGemma GPU 4-bit NF4 pilot) and ``ext/D13-alphaevolve-r3-f6-f7-u1ab` (`0f8a9ce`)` (AlphaEvolve Round 3 `F6`/`F7`/`U1`) are embedded for zero-drift cross-linking upon Wave 4 assembly.

> **Synthèse exécutive (FR) — Feuille de route SocrateAI AlphaEvolve × CellGemma (non vérifiée par un humain)**
>
> Ce document formalise l'architecture en boucle fermée reliant les bases empiriques et serveurs MCP institutionnels (**EMBL-EBI IntAct**, **OLS4**, **Open Targets**, **gnomAD v4**, **PGS Catalog**, **cBioPortal MSK-MET**, **ENCODE**, **DisProt**, **CIViC**), les priors virtuels figés de **CellGemma** (`google/cellgemma-e4b`, Apache 2.0), et le bac à sable d'évolution mécanique aveugle aux issues cliniques **AlphaEvolve (`E0`–`E4` + Lean 4 + Asimov P0)**. Sur la base des **10 branches vérifiées des vagues 1 à 3 (`B4`, `D3`–`D11`)**, la feuille de route élimine explicitement **5 impasses prouvées** (Anti-Roadmap) afin de concentrer le budget calcul (GPU T4 16 Go en 4-bit NF4 avec porte de parité BF16 + pistes CPU/Lean 4) sur **5 phases (`Phase 0` à `Phase 4`)**, **5 objectifs structurés (`GOAL-P0` à `GOAL-P4`)** et **4 boucles autonomes (`LOOP-D-EVOLVE`, `LOOP-CELLGEMMA-P2`, `LOOP-R3-F6F7U1`, `LOOP-INTAKE-GL5`)** convergeant vers la validation externe humaine (`GL5` / `VALIDATED_EXTERNAL`). Aucune recommandation clinique ni risque individuel n'est émis.

---

## 1. Closed-Loop Scientific Architecture (Pre-Registration Firewall -> Sandbox -> External Governance)

SocrateAI strictly separates **Phase-I Prior Grounding & Outcome-Blind Mechanism Discovery** from **Post-Registration Registered Cohort Evaluation** (`program/PARALLEL-SESSION-PROTOCOL.md` Rule P0, `program/LOOP.md`, `layers/POLICY.md`).

```text
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│ STAGE S0: EMPIRICAL DATASETS & INSTITUTIONAL MCP GROUNDING (CPU-ONLY, PRE-REGISTRATION)        │
│  • MCP (HTTP 200): embl-ebi-intact (25 tools, exact_id), embl-ebi-ols4 (12), OT (5)      │
│  • Genomics: gnomAD v4, PGS Catalog (multi-ancestry), MSK-MET (25,775), ENCODE, DisProt  │
│  • DeepMind Structural/Reg: AlphaFold DB v6 (DisProt-checked), AlphaGenome GRCh38 URLs   │
└───────────────────────────────────────────┬──────────────────────────────────────────────┘
                                            ▼
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│ STAGE S1: CELLGEMMA DRAFT VIRTUAL-CELL PRIORS (16 GB T4 4-BIT NF4 / 24 GB BF16 PARITY)  │
│  • google/cellgemma-e4b (7.73B params, 15.60 GB BF16, Apache 2.0, 13 decoders, 35/35 KG) │
│  • Mandatory NF4 vs BF16 parity gate (r >= 0.95, sign-flip <= 5%)                        │
│  • D5 Prior Bridge: shrink log_effect -> 0.0 unless |z|>=2.0 & |dLFC|>=0.15 > Mean-Shift │
│  • Emits SHA-256-stamped PerturbationPriorSpec JSON (bounded [-1.0, +1.0])               │
└───────────────────────────────────────────┬──────────────────────────────────────────────┘
                                            ▼
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│ STAGE S2: ALPHAEVOLVE E0-E4 / LEAN 4 / ASIMOV P0 SANDBOX (CPU-ONLY, RULE P0 BLIND)       │
│  • E0: AST outcome-blindness, C2 exact limit, <=2 extra params | E1: DOP853 rel<=1e-3    │
│  • E2: 0 negative smoking shares + pinned-import Lean 4 Tier [A] (#print axioms)         │
│  • E3: FIM cond < 1e5, profile_flat_frac < 0.60, Asimov P0 sweep + 1-param rival LR>=3.84│
│  • E4: Synthetic healthy-tissue unit fixtures (U1-U9) + 6/6 planted-fault harness        │
└───────────────────────────────────────────┬──────────────────────────────────────────────┘
                 ▲                          ▼ (OWNER GATE: protocol/PREREG-*.md commit)
                 │   [Anti-Roadmap & VOI Feedback on contradicted / UNINFORMATIVE / Collinear]
┌────────────────┴─────────────────────────────────────────────────────────────────────────┐
│ STAGE S3: PRE-REGISTERED EXTERNAL VALIDATION & GOVERNANCE (MAIN SESSION + HUMAN REVIEW)  │
│  • Controls-first single-shot reads on locked/external cohorts (NHANES/SEER/UKB/TOPMed)  │
│  • Independent Elenchus re-derivation -> program/CLAIMS.psv + program/VERDICTS.psv       │
│  • Multi-ancestry calibration & harm audit -> GL4 (FITTED) -> GL5 (VALIDATED_EXTERNAL)   │
└──────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Verified Wave 1–3 Baseline Registry (`10` `ext/*` Branches, Zero Unverified Memory Numbers)

| Wave | Branch | Short SHA | Scope | Key Verified Metrics (`[V]` from Disk JSONs) |
|---|---|---|---|---|
| Wave 1 | `ext/B4-unitval-hardening-and-fault-harness` | `5b29dd4` | Unit-validation hardening | `4` scripts patched (`git apply` exact `4/4`), `4/4` selftest PASS, `3/3` backward-compat verdicts identical, `8/8` planted faults caught |
| Wave 1 | `ext/D3-alphaevolve-f1-f5-sandbox-and-evaluation` | `be3e4d8` | AlphaEvolve R1 (`F1`–`F5`) | `2/5` MAP-Elites inserted: `F1` (`FIM=766.23`, `LR_alt=15.914`, `rival_sep=3.557`), `F3` (`FIM=157.8`, `LR_alt=248.412`, `rival_sep=4.886`); `6/6` planted faults caught; `24`-line Lean stubs/family |
| Wave 1 | `ext/D4-deepmind-genetics-epigenetics-datasets` | `0b71333` | Genetics/epigenetics priors | `30` genes (`10/12` epigenetic `pLI>=0.9999` (merged D4) vs `0/12` germline TSG, `0/6` PGx), `9` GRCh38 variants, `5` PGS benchmarks, Reactome `v98`, AFDB v6 `28/30` (`BRCA2`,`ATM` 404), AlphaGenome `BLOCKED_ACCESS` |
| Wave 1 | `ext/D5-cellgemma-virtual-cell-integration` | `c394cad` | CellGemma audit & bridge | `google/cellgemma-e4b` (`7,730,531,370` BF16 params, `15.60 GB`, Apache 2.0), `32` splits mean `Pearson Delta=0.4266` vs Mean-Shift `0.2859` (`+0.1406`), `7/32` 1-SD overlap, `10/32 < 0.30`, `13` decoders, `35/35` KG (`19,881` entries) |
| Wave 2 | `ext/D6-mcp-disprot-intact-cbioportal-crossval` | `80bd196` | Live MCP cross-validation | `embl-ebi-intact` (`25` tools) & `embl-ebi-ols4` (`12` tools) HTTP 200; DisProt `18/45` experimental matches; `6` feature-disorder overlaps; `6` OLS4 CURIEs; `4` cBioPortal studies (`msk_met_2021` `25,775` samples) |
| Wave 2 | `ext/D7-u1-normal-tissue-mutational-clocks` | `77d479f` | Unit `U1` normal clocks | `9` somatic clock studies audited; `6/9` PMC OA full-text bodies retrieved (`Cagan 2022`, `Brunner 2019`, `Brazhnik 2020`, `Mitchell 2022` x2, `Machado 2022`); `3/9` non-OA flagged |
| Wave 2 | `ext/D8-autonomous-goal-loop-and-alphaevolve-r2` | `7c0749f` | Goal/Loop v1 + AlphaEvolve R2 | `F2_v2` clears E2 (`0` neg shares vs `1` in R1); `F4_PairedMeth` (`FIM=2,097.94`, Asimov `LR=22.366`, `power=0.997` at `n=180`) rescues `F4_AgeOnly` (`FIM=331,274.41`, `LR=0.181` at `n=3,000`); 6-family event sweep |
| Wave 3 | `ext/D9-cbioportal-primary-vs-metastasis-and-civic` | `0d80446` | MSK-MET + CIViC + OT MCP | `15,632` primary vs `10,143` metastasis (`42,403` mutations): `FGA` `0.206` vs `0.1082` (`1.904x`, `p=8.026e-235`), `TMB` `1.0x`; only `TP53` (`OR=1.230`) & `ESR1` (`OR=1.616`) pan-cancer met-enriched; `FAT1`/`SETD2` `0` CIViC items; OT MCP HTTP 200 |
| Wave 3 | `ext/D10-s1-targets-and-s2-site-specific-p0` | `493ef43` | `S1` targets + `S2` Lung P0 | `5` `S1` cessation targets (`2/5` OA); Lung `F2_v2` (`HR=8.43`, `FIM=2,926.12`) reaches `LR=8.771` (`power=0.842`) at `n=500` vs pooled `LR=2.059` (`power=0.300`), but `ConstRelax` separation remains `<=1.065` at `n=3,000` |
| Wave 3 | `ext/D11-encode-chromatin-and-intact-exact-mcp` | `2c704f7` | ENCODE + IntAct exact audit | `8` ENCODE biosamples (`liver` `12/12/9`, `lung` `8/7/7`, `HCT116` `2/1/0` WGBS gap); `18` IntAct hubs (`MI>=0.45`) broad vs `exact_id` max inflation `2.06x` (`KRAS` `103` vs `50`), median `1.026x` |

---

## 3. Candidate Dead Ends Proposed for Deprioritisation (DRAFT proposal, not decided, owner decides; evidence is simulated, provenance partly unverifiable)

Every item below is a **proposal to deprioritise**, not a decision. The evidence is simulated Fisher information and Asimov results (synthetic, no real outcomes) and public-database audits taken from writer-reported scratch JSONs (`scratch/*.json`) that are NOT in the repository; branches ext/D3, D8, D10 numbers cannot be re-checked from main alone (D3, D8 are merged as PRs #28 and #30; D10 has no PR). Treat every number as writer-reported/unverified until the owner or main session re-checks it. Owner decides what is pruned:

1. **`DE-01` — Age-Only `F4_AgeOnlyPolycomb` in Unpaired Survival Cohorts (`D3`, `D8`):**
   - *Writer-reported evidence (unverified, simulated where stated):* `FIM cond = 324392.99` (`D3`) / `331274.41` (`D8`), `profile_flat_frac = 1.0`, Asimov `LR = 0.011` (`power = 0.051`) at `n = 180` and still only `LR = 0.181` (`power = 0.071`) at `n = 3,000` — structurally collinear with baseline C2 age hazard.
   - *Replacement:* **`F4_PairedMethPolycomb`** using an individual-level paired epigenetic covariate (`FIM cond = 2097.94`, Asimov `LR = 22.366`, `power = 0.997` at `n = 180`).
2. **`DE-02` — Pooled All-Cancer NHANES for `F2_v2` Quiescent Washout & `F5` Gene-Fitness Mixture Separation (`D3`, `D8`, `D10`):**
   - *Writer-reported evidence (unverified, simulated where stated):* Round 1 `F2_QuiescentWashout` failed Gate E2 (`neg_share_count = 1`, `min_hf_over_hn_minus_1 = -0.193028`). Even after Round 2 repair `F2v2_ExcessWashout` (`0` negative shares), pooled all-cancer (`smoking_hr_age65 = 2.21`) yields `FIM cond = 17190.42`, Asimov `LR = 0.741` (`power = 0.138`) at `n = 180`, `profile_flat_frac = 0.692` at `n = 3,000` (`min_events = >3000`), and `ConstRelax` (`d = 0.0303`) separation `LR = 0.213` (pooled) / `1.065` (site-specific lung, `n = 3,000`). Meanwhile `F5_GeneFitnessMixture` (`FIM cond = 2963.81`) yields `LR = 0.67` at `n = 180` and requires `n >= 3,000` (`LR = 11.17`, `power = 0.917`).
   - *Replacement:* Route `F2_v2` vs C2 exclusively to site-specific high-HR cohorts (e.g., lung cancer `HR = 8.43`, `LR = 8.771`, `power = 0.842` at `n = 500`) and pair with direct longitudinal epithelial/blood observables for `F5` and `ConstRelax` discrimination.
3. **`DE-03` — Unchecked AlphaFold `pLDDT < 50` Disorder Proxies & Broad Unfiltered IntAct Text Searches (`D4`, `D6`, `D11`):**
   - *Writer-reported evidence (unverified, simulated where stated):* Across `45` proteins checked in DisProt (`18` experimental matches), AlphaFold `pLDDT < 50` diverges sharply in both directions: `VHL` (`13.1%` AFDB vs `100.0%` DisProt, diff `-86.9%`), `PALB2` (`62.0%` vs `16.4%`, `+45.6%`), `DNMT3A` (`32.0%` vs `3.8%`, `+28.2%`), `KRAS` (`2.1%` vs `18.0%`, `-15.9%`), while `BRCA2` and `ATM` return `HTTP_404_ABSENT` in AFDB v6. On IntAct MCP (`18` hubs, `MI >= 0.45`), broad text search inflates interaction counts up to `2.06x` (`KRAS`: `103` vs `50`; `EED`: `196` vs `146`, `1.342x`; median `1.026x`).
   - *Replacement:* Mandatory DisProt cross-check + strict UniProt `exact_id` IntAct queries on every structural/PPI pipeline.
4. **`DE-04` — Single-Gene Metastasis-Driver Assumption & Unstratified European-Only PGS Extrapolation (`D4`, `D9`):**
   - *Writer-reported evidence (unverified, simulated where stated):* In MSK-MET (`15,632` primary vs `10,143` metastasis), chromosomal instability (`FGA` median `0.206` vs `0.1082`, ratio `1.904x`, `p = 8.026e-235`; `TMB` ratio `1.0x`) dominates metastasis, while `11/18` drivers are equivalent and `5/18` (`KRAS`, `APC`, `PIK3CA`, `ARID1A`, `IDH2`) are primary-enriched; only `TP53` (`OR = 1.23`, Prostate `2.054`, NSCLC `1.595`) and `ESR1` (`OR = 1.616`) are pan-cancer met-enriched, and `FAT1`/`SETD2` have `0` accepted CIViC clinical evidence items. In D4, `PGS000004` (`100% EUR` GWAS, `77/113` EUR evals) drops to `AUROC = 0.579` in African American validation, and `10/12` epigenetic-machinery proteins carry `pLI >= 0.9999` (merged D4) versus `0/12` germline TSGs and `0/6` pharmacogenes.
   - *Replacement:* Model metastasis via `FGA` chromosomal instability + organ-specific `TP53`/`ESR1` transitions (`F6`); enforce multi-ancestry calibration on all `L1`/`L5` polygenic slots.
5. **`DE-05` — Uncalibrated Raw CellGemma Predictions Without Mean-Shift Rival or Generalization Floor (`D5`):**
   - *Writer-reported evidence (unverified, simulated where stated):* Across `32` official benchmarks (`mean Pearson Delta = 0.4266` vs Mean-Shift `0.2859`), `7/32` splits overlap the Mean-Shift Baseline within `1 SD` (`L1000:Unseen Cell Line` `0.15` vs `0.13`, `+0.02`; all `4` `Dong` splits; `Norman` unseen/one-seen splits), and `10/32` splits score `< 0.30` (`Parse:Unseen Perturbation = 0.16`, `VCC = 0.16`, `TISCH:Cross-Study = 0.28`). Additionally, `l1000` covers only `31/35` SocrateAI genes (`TET2, SRSF2, TET1, CD274` absent) and Nadig/Replogle CRISPR decoders omit `B2M` and `HLA-A`.
   - *Replacement:* Mandatory D5 Prior Bridge shrinkage (`log_effect = 0.0` unless `|z| >= 2.0` AND `|delta LFC| >= 0.15`, bounded `[-1.0, +1.0]`, explicit `LOW_DECODER_GENERALIZATION` flag below `0.30`, and 4-bit NF4 vs BF16 parity verification).

---

## 4. Phased Strategic Roadmap (`Phase 0` -> `Phase 4`): Goals, Compute Budget & Hard Kill-Criteria

### Hardware & Compute Allocation Matrix

| Profile | VRAM | Precision / Runtime | Assigned Goals & Loops | Mandatory Parity / Governance Gate |
|---|---:|---|---|---|
| `CPU_ONLY` | `0 GB` | Python/SciPy `DOP853`, Lean 4, HTTP/MCP | `GOAL-P0`, `GOAL-P1`, `GOAL-P3`, `GOAL-P4` (aggregate) | `sim/ext_pr_check.py` + `sim/check_ledger.py` + `6/6` & `8/8` planted faults |
| `SHARED_T4_16GB_NF4` | `16 GB` | 4-bit NF4 BitsAndBytes (`~5.5–7.5 GB` weights + `2–4 GB` KV/decoders) | `GOAL-P2` (`LOOP-CELLGEMMA-P2` primary screens) | NF4 vs BF16 Pearson `r >= 0.95` and sign-flip `<= 5%` on `>=20` perturbations |
| `COLAB_HF_SPACE_L4_A10G_24GB` | `24 GB` | Native BF16 (`15.60 GB` storage) or 8-bit | `GOAL-P2` (reference parity & fallback if NF4 fails) | Exact HF commit SHA `6212145e0131d3744171739ea5232afc6aaa7c76` pinned |
| `ON_PREMISE_ENCLAVE_GPU` | `>=16 GB` | Local Apache-2.0 weights inside approved DUA enclave | `GOAL-P4` (`LOOP-INTAKE-GL5` federated single-cell runs) | Zero PII export; minimum cell size & DUA application ID (`layers/POLICY.md` Rule 7) |

### Phase 0 — `GOAL-P0`: Governance Hardening, Wave 1-3 Reconciliation & Verification Debt Paydown
- **Owner Track:** Main Session (Claude Code) + Human Reviewers + Parallel Audit
- **Compute / GPU Requirement:** CPU-only (0 GB VRAM)
- **Dependencies:** None (Entry Phase)
- **Wave 4 Hooks:** None
- **Measurable Objectives:**
  - Review and merge/spot-check all 10 verified Wave 1-3 ext/* branches (B4, D3-D11) via sim/ext_pr_check.py with 0 failures.
  - Apply B4 hardening patches to sim/unitval_{u2b,u2c,round3,u9b}.py with 8/8 planted faults caught and 100% identical backward-compatible verdicts.
  - Pay down G0.1 human verification debt on data/VERIFICATION-SHEET.md (currently 0/40 human-verified rows; first 10 rows blind dual-checked per PREREG-G0.1).
  - Lock canonical MCP & genomics query contracts (IntAct exact_id, DisProt cross-check, ancestry metadata schema) in repository governance docs.
- **Hard Kill-Criteria:**
  - Any B4 patch alters an existing historical verdict on existing unit-validation inputs -> REJECT patch immediately.
  - Any ext/* PR fails sim/ext_pr_check.py or contains unverified [M] numbers -> BLOCK merge until re-extracted from primary [V] source.
  - Human-vs-agent discrepancy rate on G0.1 rows 1-10 exceeds 20% -> HALT all downstream Study II clinical-determinacy extensions and re-audit all 40 rows.
- **Owner Gates (Mandatory Halt):** Merge of any ext/* branch into main; Modification of protected sim/unitval_*.py files; Human sign-off on data/VERIFICATION-SHEET.md rows

### Phase 1 — `GOAL-P1`: Empirical Biology & Institutional MCP Prior Completion (U1-U9, ENCODE MODEL-H, Multi-Ancestry L1)
- **Owner Track:** Parallel Discovery Session (LOOP-D-EVOLVE)
- **Compute / GPU Requirement:** CPU-only (0 GB VRAM; HTTP/MCP APIs)
- **Dependencies:** GOAL-P0
- **Wave 4 Hooks:** None
- **Measurable Objectives:**
  - Close U1 normal-tissue clock linearity vs exponentiality using the 6 OA full-text studies from D7 plus targeted retrieval of Moore 2021 (PMID 34433962), Abascal 2021 (PMID 33911282), and Lee-Six 2019 (PMID 31645730).
  - Assemble ENCODE H3K36me3/H3K27me3/WGBS paired chromatin priors across the 8 D11 biosamples (prioritizing liver 12/12/9 and lung 8/7/7, flagging HCT116 WGBS=0 gap) for MODEL-H and F4_PairedMeth.
  - Unblock AlphaGenome AVI scoring upon owner provision of ALPHAGENOME_API_KEY (currently BLOCKED_ACCESS in D4) for the 9 verified GRCh38 hotspot/PGx variants.
  - Populate multi-ancestry calibration tables for L1 polygenic/germline/PGx slots (D4 30-gene & 5-PGS benchmarks) and MSK-MET FGA/TP53/ESR1 metastasis priors (D9) with IntAct exact_id & DisProt cross-checks.
- **Hard Kill-Criteria:**
  - If ALPHAGENOME_API_KEY remains unavailable after Phase 1 window -> keep AlphaGenome at BLOCKED_ACCESS with verified GRCh38 URLs only; never fabricate AVI scores.
  - If U1 non-OA primary tables remain behind paywall -> record NOT ASSESSABLE for linear-vs-exponential p-values and restrict U1 formal tests to the 6 verified OA datasets.
  - If any IntAct query uses broad text search instead of UniProt exact_id -> reject artifact automatically (D11 max inflation 2.06x).
- **Owner Gates (Mandatory Halt):** Provision of ALPHAGENOME_API_KEY (if desired); Promotion of any L1 slot above PRIOR status

### Phase 2 — `GOAL-P2`: CellGemma Virtual-Cell GPU Execution (4-bit NF4), Mean-Shift Rival Calibration & Draft Phase-I Prior Emission (owner decides)
- **Owner Track:** GPU Compute Track (LOOP-CELLGEMMA-P2)
- **Compute / GPU Requirement:** Shared 16 GB T4 GPU (4-bit NF4 BitsAndBytes, ~5.5-7.5 GB VRAM + decoder overhead) OR Colab/HF Space L4/A10G (24 GB BF16 reference parity check)
- **Dependencies:** GOAL-P1
- **Wave 4 Hooks:** `ext/D12-cellgemma-phase2-k562-hepg2-panel` (`da91f7b`)
- **Measurable Objectives:**
  - Verify 4-bit NF4 vs BF16 reference parity of google/cellgemma-e4b on a fixed panel of >=20 perturbations spanning high-generalization decoders (tahoe, emeraldbay, tisch, hepg2, rpe1).
  - Run Phase-I virtual-cell perturbation screens for SocrateAI epigenetic/clonal/immune targets (DNMT1/3A/3B, TET2, SETD2, EZH2, TP53, KRAS, B2M/HLA-A/GPNMB) strictly BEFORE any real outcome owner decision to lock.
  - Emit SHA-256-stamped PerturbationPriorSpec JSON bundles through the D5 Prior Bridge, applying Mean-Shift Baseline shrinkage (|z|>=2.0 AND |delta LFC|>=0.15, bounded log_effect in [-1.0, +1.0]).
  - Cross-link Wave 4 ext/D12 GPU pilot outputs and empirical NF4 fidelity diagnostics upon Wave 4 assembly.
- **Hard Kill-Criteria:**
  - 4-bit NF4 vs BF16 Pearson correlation on top-200 DE genes < 0.95 OR sign-flip rate on significant genes > 5% -> ABORT 4-bit NF4 on 16 GB T4 and require >=24 GB BF16/8-bit GPU.
  - Zero perturbations clear the Mean-Shift Baseline rival gate (|z|>=2.0 & |delta LFC|>=0.15) on high-generalization decoders (Pearson Delta >= 0.40) -> shrink all virtual-cell priors to log_effect = 0.0 and mark CellGemma UNINFORMATIVE for that perturbation class.
  - Any perturbation uses a decoder split with official Pearson Delta < 0.30 (10/32 splits in D5) without an explicit LOW_DECODER_GENERALIZATION flag -> REJECT prior bundle.
- **Owner Gates (Mandatory Halt):** Owner decision on locking the Phase-I CellGemma prior JSON before any pre-registration; GPU compute budget sign-off for BF16/A10G fallback if NF4 parity fails

### Phase 3 — `GOAL-P3`: AlphaEvolve Round 3 (F6/F7/U1 + Survivors F1/F3/F4_PairedMeth), Lean 4 statements (not compiled by the reviewer) & Site-Specific P0 Design
- **Owner Track:** Autonomous Evolution Sandbox (LOOP-R3-F6F7U1) + Formal Proof Track
- **Compute / GPU Requirement:** CPU-only (0 GB VRAM; multi-core SciPy DOP853 + Lean 4 toolchain)
- **Dependencies:** GOAL-P1, GOAL-P2
- **Wave 4 Hooks:** `ext/D13-alphaevolve-r3-f6-f7-u1ab` (`0f8a9ce`)
- **Measurable Objectives:**
  - Promote Wave 1-2 survivors (F1_LogisticNicheDecel, F3_SexInflammaging, F4_PairedMethPolycomb) from 24-line Lean 4 proof obligations to sorry-free, pinned-import Tier [A] certificates audited by #print axioms.
  - Design and screen Round 3 candidate families (F6 genomic-instability/FGA metastasis transition anchored in D9; F7 CellGemma-informed epigenetic/immune perturbation modifier; U1 linear-vs-exponential clock test) through E0-E4 + 6/6 planted faults.
  - Enforce site-specific P0 event-floor design (n>=180 for F1/F3/F4_PairedMeth; n>=500 lung-specific for F2_v2 vs C2; n>=3,000 longitudinal CHIP for F5) with mandatory 1-parameter rivals and Asimov separation LR >= 3.84.
  - Cross-link Wave 4 ext/D13 Round 3 evolution & formal verification results upon Wave 4 assembly.
- **Hard Kill-Criteria:**
  - Any candidate fails E0 (C2 reduction err > 1e-10, scalar/vec mismatch, parameter bloat > 2 extra params, forbidden outcome reference) or E1 (DOP853 rel_err > 1e-3) -> IMMEDIATE PRUNE.
  - Any candidate shows negative smoking share (former < never) in E2 or FIM cond > 1e5 or profile_flat_frac >= 0.60 at target cohort event count -> PRUNE or mandate paired individual covariate.
  - No sorry-free Lean 4 statement achieved within allotted sprint -> demote to Tier [C] with exact rational checker and explicit prose disclaimer (per program/GOAL.md G3 kill criterion).
  - Two consecutive evolution rounds yield zero new MAP-Elites survivors clearing rival separation -> HALT autonomous evolution and escalate to owner.
- **Owner Gates (Mandatory Halt):** Pre-registration commit (protocol/PREREG-*.md) before any real cohort outcome is touched; Ledger row creation in program/CLAIMS.psv and program/VERDICTS.psv

### Phase 4 — `GOAL-P4`: Pre-Registered External Cohort Reads, GL4/GL5 Intake & Independent Human Validation (VALIDATED_EXTERNAL)
- **Owner Track:** Main Session (Claude Code) + Owner + Independent External Reviewers
- **Compute / GPU Requirement:** CPU-only for aggregate reads; On-premise local GPU (Apache 2.0 CellGemma) inside approved cohort enclave for privacy-preserving federated runs
- **Dependencies:** GOAL-P0, GOAL-P3
- **Wave 4 Hooks:** `ext/D12-cellgemma-phase2-k562-hepg2-panel` (`da91f7b`), `ext/D13-alphaevolve-r3-f6-f7-u1ab` (`0f8a9ce`)
- **Measurable Objectives:**
  - OWNER-GATED PLAN only, no command and no read is authorised by this document: any single-shot read (after the owner registers a test) for Phase 3 survivors (F1, F3, F4_PairedMeth, site-specific lung/colon/prostate models) on locked held-out cohorts (NHANES locked control, SEER/NORDCAN, UKB/TOPMed/All of Us aggregate exports).
  - Achieve GL4 (first FITTED slot beyond colorectal via registered-test) and GL5 (first VALIDATED_EXTERNAL slot with independent human reviewer recorded in program/CLAIMS.psv).
  - Complete multi-ancestry calibration, subgroup discrimination, and harm/overdiagnosis audits required by layers/POLICY.md Rule 4 before any L5/L6 slot leaves specification status.
  - Publish all outcomes — including contradicted and uninformative outcomes — in FR and EN at equal rank with full reproducible regeneration commands.
- **Hard Kill-Criteria:**
  - Pre-registered positive or negative control fails -> verdict is UNINFORMATIVE; main real outcome is NOT interpreted or promoted.
  - Held-out discrimination/calibration fails pre-registered rival bar -> the owner decides how to record it in program/CLAIMS.psv and archive mechanism as negative knowledge.
  - Any L5/L6 slot lacks independent human review or multi-ancestry calibration -> HARD LOCK at specification/scenario-only status (layers/POLICY.md Rule 4).
- **Owner Gates (Mandatory Halt):** Every status promotion above PRIOR (FITTED, VALIDATED_INTERNAL, VALIDATED_EXTERNAL); Every external cohort contact, DUA/application export, and publication; Independent human reviewer assignment and sign-off

---

## 5. Autonomous Loops Specification (`4` Closed-Loop Engines)

| Loop ID | Phase Scope | Max Iter | Hardware Profile | Entry Gate | Primary Stop / Halt Conditions |
|---|---|---:|---|---|---|
| `LOOP-D-EVOLVE` | Phase 0, Phase 1, Phase 3 | `2` | CPU-only + Streamable-HTTP MCP servers (IntAct 25 tools, OLS4 12 tools, Open Targets 5 tools) + Public REST/GraphQL APIs | main HEAD commit recorded; target gap ranked by Value-of-Information from layers/STATUS.md & GATE.md; zero real cancer outcomes mounted. | All planned Wave artifacts pass sim/ext_pr_check.check() with 0 failures.; Two consecutive waves yield zero new empirical recoveries or MAP-Elites survivors. |
| `LOOP-CELLGEMMA-P2` | Phase 2 | `3` | Shared 16 GB T4 (4-bit NF4 BitsAndBytes) with mandatory BF16/8-bit parity check on 24 GB Colab/HF Space L4/A10G | Phase 1 gene/chromatin/perturbation target list proposed; GPU VRAM telemetry confirmed; Mean-Shift Baseline reference tensors loaded. | Proposed Phase-I Prior Bundle (SHA-256 of the draft only, not a registration) passes parity gate, Mean-Shift rival filter, and ext_pr_check.py.; 4-bit NF4 fails parity and no >=24 GB BF16 fallback GPU is provisioned -> HALT with BLOCKED_COMPUTE. |
| `LOOP-R3-F6F7U1` | Phase 3 | `3` | CPU-only (multi-core Python/SciPy DOP853 + Asimov Fisher/LR sweep + Lean 4 compiler) | Phase 1 empirical anchors (D7 U1, D9 MSK-MET FGA/TP53, D11 ENCODE) and Phase 2 draft CellGemma priors available; 0 real cancer outcomes mounted. | At least one Round 3 candidate clears E0-E4 + Lean 4 strict gate + Asimov P0 separation and enters MAP-Elites archive.; Two consecutive rounds produce zero new survivors (program/LOOP-GT7.md dry-round stop rule). |
| `LOOP-INTAKE-GL5` | Phase 4 | `2` | CPU-only for aggregate validation + Local On-Premise GPU inside approved enclave for privacy-preserving federated CellGemma/single-cell priors | Pre-registered protocol committed on main BEFORE real data opened; G0.1 human verification active; cohort DUA/aggregate export approved by owner. | Named independent human reviewer verifies external read -> slot promoted to VALIDATED_EXTERNAL (GL5 met).; Pre-registered control fails -> verdict locked as UNINFORMATIVE. |

### `LOOP-D-EVOLVE` (`max_iterations = 2`)
- **Harmonized Governance:** `program/LOOP.md`, `program/LOOP-LAYERS.md`, `program/LOOP-GT7.md`, `program/PARALLEL-SESSION-PROTOCOL.md`
- **Entry Gate:** main HEAD commit recorded; target gap ranked by Value-of-Information from layers/STATUS.md & GATE.md; zero real cancer outcomes mounted.
- **Execution Steps:**
  1. 0 SURVEY: Inspect main HEAD, layers/STATUS.md, layers/unit_validation/GATE.md, and prior ext/* branches to rank top VOI gaps.
  1. 1 PROBE-MCP: Live HTTP 200 health + schema check on embl-ebi-intact, embl-ebi-ols4, opentargets-platform, and public REST/GraphQL endpoints.
  1. 2 RETRIEVE: Fetch primary [V] tables (strict UniProt exact_id for IntAct; DisProt cross-check; ancestry metadata for PGS); log every 404/403/BLOCKED honestly.
  1. 3 EVOLVE: Run outcome-blind synthetic mutations (E0-E4 + Asimov P0 sweep + mandatory 1-param rivals + planted faults).
  1. 4 RED-TEAM: Dedicated opposite-findings audit (cross-ancestry decay, non-identifiability, predicted-vs-experimental discordance).
  1. 5 GATE-CHECK: Run sim/ext_pr_check.check(), JSON/PSV parsers, advice-regex lint, and SHA-256 verification.
  1. 6 DELIVER: Write strictly disjoint results/ext_* files on branch ext/<pkg> (never commit to main).
  1. 7 HALT/LOOP: Stop immediately at any Owner Gate or after 2 waves per run.
- **Repair Policy:** On any E0-E4 or ext_pr_check failure, emit root-cause diagnosis, perform at most 2 bounded mechanical repair passes (e.g., F2 -> F2_v2 excess-hazard refactor, F4_AgeOnly -> F4_PairedMeth), and prune permanently if failure persists.
- **Stop Conditions:** All planned Wave artifacts pass sim/ext_pr_check.check() with 0 failures. | Two consecutive waves yield zero new empirical recoveries or MAP-Elites survivors. | Max iteration cap (2 waves per autonomous run) reached. | Any Owner Gate triggered (pre-registration, real NHANES/cohort outcome read, ledger row edit, status > PRIOR).
- **Owner Gates:** Merge of ext/* branch into main | Pre-registration of any surviving mechanism | Any status promotion above PRIOR

### `LOOP-CELLGEMMA-P2` (`max_iterations = 3`)
- **Harmonized Governance:** `results/ext_d5_cellgemma_virtual_cell_integration.md`, `layers/POLICY.md`
- **Entry Gate:** Phase 1 gene/chromatin/perturbation target list proposed; GPU VRAM telemetry confirmed; Mean-Shift Baseline reference tensors loaded.
- **Execution Steps:**
  1. 0 PIN-CHECKPOINT: Verify google/cellgemma-e4b HF commit SHA (6212145e0131d3744171739ea5232afc6aaa7c76), Apache-2.0 license, and decoder gene lists.
  1. 1 PARITY-GATE: Benchmark 4-bit NF4 vs BF16 reference on >=20 calibration perturbations (require Pearson r >= 0.95 and sign-flip <= 5%).
  1. 2 INFER-BATCH: Generate residual DE predictions across selected decoders (tahoe, emeraldbay, tisch, hepg2, rpe1) + Mean-Shift Baseline rival.
  1. 3 BRIDGE-SHRINK: Pass predictions through D5 Prior Bridge (|z|>=2.0 AND |delta LFC|>=0.15, clamp log_effect to [-1.0, +1.0], tag LOW_DECODER_GENERALIZATION if split Pearson Delta < 0.30).
  1. 4 SYNTHETIC-IMPACT: Evaluate bounded Period(site='g', log_effect=...) on invented synthetic cellmodel profiles (zero real patient outcomes).
  1. 5 AUDIT-PACKAGE: Stamp SHA-256 provenance, verify 0 advice-regex hits and sim/ext_pr_check.py FORM OK, and propose Phase-I Prior Bundle (owner decides).
- **Repair Policy:** If 4-bit NF4 fails parity gate (r < 0.95 or sign-flip > 5%), escalate automatically to 8-bit/BF16 on >=24 GB L4/A10G; if decoder misses target genes (e.g., B2M/HLA-A in Nadig/Replogle CRISPR), route automatically to 35/35 decoders (tahoe/emeraldbay/parse/tisch).
- **Stop Conditions:** Proposed Phase-I Prior Bundle (SHA-256 of the draft only, not a registration) passes parity gate, Mean-Shift rival filter, and ext_pr_check.py. | 4-bit NF4 fails parity and no >=24 GB BF16 fallback GPU is provisioned -> HALT with BLOCKED_COMPUTE. | Max 3 calibration/inference iterations reached.
- **Owner Gates:** Provision of >=24 GB GPU if T4 NF4 parity fails | Owner decision on Phase-I priors prior to Phase 3 pre-registration

### `LOOP-R3-F6F7U1` (`max_iterations = 3`)
- **Harmonized Governance:** `program/GOAL.md`, `program/LOOP-GT7.md`, `results/ext_d3_alphaevolve_f1_f5_results.md`, `results/ext_d8_autonomous_goal_loop_and_r2.md`
- **Entry Gate:** Phase 1 empirical anchors (D7 U1, D9 MSK-MET FGA/TP53, D11 ENCODE) and Phase 2 draft CellGemma priors available; 0 real cancer outcomes mounted.
- **Execution Steps:**
  1. 0 PROPOSE: Instantiate candidate mechanisms (F6 FGA-metastasis transition, F7 CellGemma-anchored epigenetic/immune modifier, U1 clock linearity vs exponentiality) with explicit 1-param rivals and <=2 extra parameters.
  1. 1 GATE-E0-E1: Enforce AST outcome-blindness, C2 exact limit reduction (rel_err <= 1e-10), scalar/vector parity, and SciPy DOP853 verification (rel_err <= 1e-3).
  1. 2 GATE-E2-LEAN: Verify non-negative smoking shares (former >= never, former <= current), simplex bounds, and compile pinned-import Lean 4 theorems with #print axioms whitelist {propext, Classical.choice, Quot.sound}.
  1. 3 GATE-E3-P0: Run full-rank FIM (cond < 1e5), profile flatness (< 0.60), and Asimov P0 event-floor sweep (180/500/1200/3000) against C2 AND 1-param rival (require separation LR >= 3.84 at target cohort size).
  1. 4 GATE-E4-FAULTS: Validate against synthetic non-cancer healthy-tissue unit fixtures (U1/U2/U3/U4/U9b) and verify 6/6 planted faults caught.
  1. 5 ARCHIVE-OR-PRUNE: Insert verified survivors into MAP-Elites archive; log pruned failures in Anti-Roadmap with exact numerical record (writer-reported).
- **Repair Policy:** Max 2 structural mutations per candidate family (e.g., excess-hazard refactor or paired-covariate upgrade). If profile_flat_frac >= 0.60 or rival separation LR < 3.84 persists across 2 mutations, prune permanently into Anti-Roadmap.
- **Stop Conditions:** At least one Round 3 candidate clears E0-E4 + Lean 4 strict gate + Asimov P0 separation and enters MAP-Elites archive. | Two consecutive rounds produce zero new survivors (program/LOOP-GT7.md dry-round stop rule). | Any planted fault escapes detection -> IMMEDIATE HALT and harness repair.
- **Owner Gates:** Pre-registration of surviving candidate (protocol/PREREG-*.md) | Approval to execute single-shot read on real cohort data

### `LOOP-INTAKE-GL5` (`max_iterations = 2`)
- **Harmonized Governance:** `program/LAYERS-GOAL.md`, `program/LOOP-LAYERS.md`, `layers/POLICY.md`
- **Entry Gate:** Pre-registered protocol committed on main BEFORE real data opened; G0.1 human verification active; cohort DUA/aggregate export approved by owner.
- **Execution Steps:**
  1. 0 INTAKE-VALIDATE: Run layers/intake/ submission validator on aggregate cohort tables (enforce minimum cell size, zero PII, multi-ancestry strata metadata).
  1. 1 CONTROLS-FIRST: Execute pre-registered positive and negative controls before computing primary endpoints; halt as UNINFORMATIVE on any control failure.
  1. 2 SINGLE-SHOT-READ: Compute pre-registered primary and rival endpoints exactly once on held-out/external cohort.
  1. 3 ELENCHUS-AUDIT: Independent second agent/reviewer re-derives arithmetic from raw logs without seeing producer reasoning; generate Lean rational verdict rows in program/VERDICTS.psv.
  1. 4 CALIBRATION-HARM: For any L5/L6 candidate, run multi-ancestry calibration, subgroup discrimination, and harm/overdiagnosis evaluation (layers/POLICY.md Rule 4).
  1. 5 HUMAN-SIGN-OFF: Record named independent human reviewer + date in program/CLAIMS.psv before promoting status to VALIDATED_EXTERNAL.
- **Repair Policy:** No post-hoc tuning on read data. Any deviation requires a logged entry in protocol/AMENDMENTS.md marked exploratory and a fresh unseen cohort for confirmation.
- **Stop Conditions:** Named independent human reviewer verifies external read -> slot promoted to VALIDATED_EXTERNAL (GL5 met). | Pre-registered control fails -> verdict locked as UNINFORMATIVE. | Primary endpoint fails rival bar -> verdict locked as contradicted and published at equal rank.
- **Owner Gates:** Every cohort contact and data-use agreement | Every status promotion to FITTED, VALIDATED_INTERNAL, or VALIDATED_EXTERNAL | Every public release or FR/EN publication

---

## 6. Wave 4 Cross-Linking Records (hooks resolved at the time of writing; see Corrections)

To guarantee zero drift when Wave 4 finishes, the following two hooks are explicitly reserved in both the DAG JSON and Milestone PSV:

- **``ext/D12-cellgemma-phase2-k562-hepg2-panel` (`da91f7b`)` -> `GOAL-P2` / `LOOP-CELLGEMMA-P2` (`M2.1`–`M2.3`, `M4.3`):** Populate exact `ext/D12` commit SHA, GPU VRAM peak, 4-bit NF4 vs BF16 Pearson `r` & sign-flip rate, number of perturbations screened, count clearing Mean-Shift rival, and draft Phase-I prior bundle SHA-256 (not a registration).
- **``ext/D13-alphaevolve-r3-f6-f7-u1ab` (`0f8a9ce`)` -> `GOAL-P3` / `LOOP-R3-F6F7U1` (`M3.1`–`M3.3`, `M4.3`):** Populate exact `ext/D13` commit SHA, Round 3 candidates tested (`F6`, `F7`, `U1`), MAP-Elites survivors vs pruned dead ends (with FIM cond & Asimov LR), sorry-free Lean 4 theorems compiled, and planted-fault check result.

---

## 7. Proposed Epistemic Guardrails (DRAFT, not adopted; owner decides) (`EG-01` – `EG-07`)

| ID | Guardrail | Enforcement Mechanism | Writer-reported Wave 1–3 evidence |
|---|---|---|---|
| `EG-01` | Zero-Outcome-Leakage Synthetic Discovery (Rule P0) | AlphaEvolve E0 AST filter + disjoint ext/* branches; zero NHANES/SEER/patient outcomes touched before pre-registration commit on main. | D3 PF1_OutcomeLeak caught at E0; 6/6 D3 and 8/8 B4 planted faults caught. |
| `EG-02` | Non-Clinical Research-Only & Zero Advice/Dosing Phrasing | sim/ext_pr_check.py regex lint + layers/core/validate.py + layers/POLICY.md Rules 1 and 4. | 0 matches to advice/dosing regex across all Wave 1-3 and D14 artifacts; L5/L6 locked to specifications until VALIDATED_EXTERNAL. |
| `EG-03` | Multi-Ancestry Stratification & Portability Decay Disclosure | Mandatory ancestry GWAS distribution and cross-ancestry AUROC/OR reporting for every L1/L5 PGS/germline/PGx slot. | D4 PGS000004 (100% EUR GWAS; African American AUROC 0.579) and PGS000079 (100% EUR) documented. |
| `EG-04` | IntAct MCP Strict UniProt exact_id Query Mandate | All PPI hub queries on embl-ebi-intact MCP MUST pass exact UniProt accession (exact_id) with MI >= 0.45. | D11 proved broad text search inflates KRAS 2.06x (103 vs 50) and EED 1.342x (196 vs 146); median 1.026x across 18 hubs. |
| `EG-05` | Experimental DisProt Cross-Check on Structural Disorder | Never use AlphaFold pLDDT < 50 alone as disorder ground truth; cross-check against DisProt and log AFDB 404 absences. | D6 matched 18/45 proteins in DisProt (VHL diff -86.9%, PALB2 +45.6%, DNMT3A +28.2%); D4 flagged BRCA2 and ATM HTTP_404_ABSENT in AFDB v6. |
| `EG-06` | CellGemma Mean-Shift Rival Shrinkage & NF4 Parity Gate | Shrink CellGemma log_effect to 0.0 unless abs(z)>=2.0 AND abs(delta LFC)>=0.15 over Mean-Shift Baseline; clamp to [-1.0, +1.0]; require NF4-vs-BF16 Pearson r >= 0.95. | D5 audited 32 official splits: 7/32 overlap Mean-Shift within 1 SD and 10/32 have Pearson Delta < 0.30. |
| `EG-07` | Fail-Closed Provenance, Human Verification Honesty & Tier Cap | Every number carries [V]/[M] and Tier [A]/[C]/[L]/[X]; every ext_* .md carries 'not human-checked'; sim/ext_pr_check.py + sim/check_ledger.py must exit 0. | data/VERIFICATION-SHEET.md explicitly tracks 0/40 human-checked rows; layers/STATUS.md tracks 0/261 VALIDATED_EXTERNAL. |

---

## Wave 4 Resolved Deliverables (Cross-Linked at Assembly)

- **`ext/D12-cellgemma-phase2-k562-hepg2-panel` (`da91f7b`):** Verified `45`-perturbation Phase 2 CellGemma execution kit (`20` Axis 2A Epigenetic Machinery, `12` Axis 2B Immune Visibility, `9` Axis 2C Aspirin/Metastasis/Inflammatory, `4` Negative Controls), `7/7 PASS` mock-selftest (`d5_bridge_exact_parity=True`), AST-validated `13`-cell Colab/T4 4-bit NF4 notebook (`r >= 0.95` fidelity gate). **New audit catch:** `k562` and `hepg2` (`18,238` genes) lack `6/8` antigen-presentation genes (`B2M`, `HLA-A/B/C`, `TAP1/2`) -> Axis 2B routed to `parse` + `tisch` with directional concordance; `controls_sample.json` provides native baselines for `23/45` perturbations (`k562`+`tahoe`) while `22/45` require user-supplied native controls via `--controls-json`.
- **`ext/D13-alphaevolve-r3-f6-f7-u1ab` (`0f8a9ce`):** AlphaEvolve Round 3 (`E0`–`E4`, MAP-Elites, 3 zero-`sorry` Lean 4 obligations, `7/7` planted faults caught, 100% synthetic `0-issue`).
  - **`F6_WithinStratum` (`ARCHIVED`):** `FIM cond = 192.72`, `min_N = 120` Asimov (`60` MC), `@500` ev `Asimov LR = 55.429` vs `R6_ConstStageShift` & `55.339` vs `R6_TMB_Only`. Conversely, **`F6_PooledConfounded` (`REJECT`)** mathematically reproduces the `D9` pan-cancer Simpson paradox (`OR = 0.5667` on true null `1.000`, `-23.16%` `gamma_cin` bias).
  - **`F7b_PairedClonePanel` (`ARCHIVED`):** `FIM cond = 24,438.89` (`3.20x` better), exact simplex conservation `|W+N+P-1| <= 6.66e-16`, `min_N = 30` donors (`power = 1.000`), `@180` donors `LR = 6,648.908` vs `R7_NeutralIndependent`. Conversely, **`F7a_CrossSectionalOnly` (`REJECT`)** is profile-flat (`profile_flat_frac = 0.727 >= 0.60`, `FIM = 78,092.79`).
  - **`U1ab_LinearPlusJumpClock` (`ARCHIVED`):** `FIM cond = 2,026.69`, `min_N = 20` cells MC (`40` Asimov), `@120` cells `LR = 47.027` vs `R_U1_PureLinear` and `331.476` vs `R_U6_DivisionOnly`; all 3 tissue sub-arms (`Lymphoid_AID_Jump`, `Liver_Cirrhosis_Jump`, `PostMitotic_Neuron_vs_Colon`) clear `power >= 0.80` at `N = 20`.
