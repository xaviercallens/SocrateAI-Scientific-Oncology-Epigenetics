Written 2026-12-02 by parallel orchestrator (Roadmap v2 after Waves 5–6 verification, Lean 4 v4.36.0 kernel proofs, and Claude Code merges on 07ab535); not human-checked.
Rule commit seen: 07ab535d4836b58a503e0c8769bbe47d49e686ec

# SocrateAI Updated Roadmap v2 — Post-Verification, Neuro-Symbolic CEGIS & Lean 4 Kernel Compilation

> **Baseline:** `origin/main` @ `07ab535` (`sim/check_ledger.py`: `ACCEPTED`; `layers/core/validate.py`: `ACCEPTED`). Supersedes `ext/D14` (`d3a0d7b`) by incorporating Waves 5–6 empirical/formal results (`D15`–`D22`) and Claude Code's 8 merged PRs (`#15`, `#16`, `#18`, `#27`–`#31`). Strictly research-only; zero clinical or treatment advice; zero NHANES outcome exposure.

---

## 1. What Moved From "Planned" to "Verified & Completed" Since Roadmap v1 (`ext/D14`)

| Milestone | Status in v1 (`ext/D14`) | Verified Status Now (on `07ab535` + Waves 5–6) |
|---|---|---|
| **Core Hardening & MCP/Skills** | Planned (Phase 0) | **MERGED ON `main`:** `#15` (MCP plugin), `#16` (3 MIT K-Dense skills), `#18` (`agegrowth_preflight`), `#27` (`B4`), `#28` (`D3`), `#29` (`D6`), `#30` (`D8`), `#31` (`D16`) + `2/2` verified sync patches in `ext/D22` |
| **Phase 1 Pre-Registrations** | Planned | **FROZEN (`0-issue`):** `PREREG-F1-NICHE` & `PREREG-U1AB-CLOCK` with SHA-256 digests (`ext/D17`) |
| **Lean 4 Formal Proofs** | Uncompiled stubs (`Tier [C]`) | **KERNEL-VERIFIED ON `Lean 4 v4.36.0`:** **`10/10` modules (`79/79` theorems)** + `4/4` real kernel controls + `5/5` core `main` `lean/*.lean` forward-compatible (`ext/D21`, `ext/D22`) — awaiting dual-env host `ENV_A`+`ENV_B` sign-off |
| **Neuro-Symbolic CEGIS & Identifiability** | Conceptual | **LIVE ENGINE (`2.43 s`, `ext/D20`):** `17` Z3 `UNSAT` universal proofs + `3` `SAT` rational witnesses (incl. `F8` bistable methylation switch) + `7/7` SymPy Jacobian rank/nullspace certificates + `4/4` CellGemma Z3 safety proofs + `8/8` planted faults |
| **CellGemma Pre-GPU Calibration & Controls** | Open blockers | **SOLVED & MERGED (`PR #31` `ext/D16`):** Live Open Targets DepMap Chronos (`29/29` targets) flagged `4` pan-essentials (`MYC`/`GAPDH`/`DNMT1`/`UHRF1`), refuted `EZH2` pan-essentiality (`-0.012`), verified all `7/7` native control sources (`19/45` immediately admissible on Colab/GCP Spot T4 under Z3 `ext/D20`) |
| **`F6_WithinStratum` & Simpson Paradox** | Synthetic proposal | **EMPIRICALLY VERIFIED LIVE (`ext/D15`):** `25,775` MSK-MET + `10,967` TCGA tumors (`beta_FGA = +0.4289`, `z = +30.27` vs `beta_TMB = -0.0082`; `APC` sign flip `0.871 -> 1.233`; `FGA` wins `7/10`; TCGA aneuploidy `4/6` vs `TMB` `0/6`) |
| **Popularized Bilingual Docs & GCP T4 Kit** | Not started | **DELIVERED (`ext/D19`):** `37`-page FR & `34`-page EN Tectonic PDFs + `.tex` + `6` vector figures + embedded `13`-cell Colab T4 notebook & GCP Spot T4 script |

---

## 2. Updated Anti-Roadmap (`8` Mathematically & Empirically Pruned Dead Ends)

1. **`DE-01` (`F4_AgeOnly`):** `FIM = 331,274`, SymPy rank `2/3` collinear nullspace, formally proved non-identifiable in Lean 4 `IdentifiabilityCerts.lean`.
2. **`DE-02` (`F2_v2` vs `constrelax` on `< 10,800` lung deaths):** `Asimov LR = 1.065` at `3,000` lung deaths (`ext/D10`) -> route to healthy epithelium (`U3`).
3. **`DE-03` (`pLI > 0.90` on germline cancer TSGs):** `0/12` sensitivity (`ext/D4`).
4. **`DE-04` (Monomer AFDB & IntAct `broad`):** `VHL` `13.1%` vs `100%` DisProt (`PR #29`); `KRAS` `2.06x` / `EED` `1.34x` (`ext/D11`).
5. **`DE-05` (Single-ancestry PRS/PGx):** `PGS000662` `0.833 -> 0.579` AFR; `NUDT15` `34.6x` & `DPYD` `42x` (`ext/D4`).
6. **`DE-06` (`F6_PooledConfounded`):** Live `MSK-MET` `APC` sign reversal (`0.871 -> 1.233`), `ARID1A`/`BRAF` null collapse; proved in Z3 (`ext/D20`) & Lean 4 `SimpsonReversal.lean` (`ext/D21`).
7. **`DE-07` (`F7a_CrossSectionalOnly`):** `profile_flat = 0.727`, SymPy rank `2/3`; paired `F7b` cuts floor `500 -> 30` donors.
8. **`DE-08` (Unguarded CellGemma queries):** `k562`/`hepg2` lack `6/8` MHC-I genes; `4` DepMap pan-essentials; identical `18,238`-gene vocab swap blocked by lineage markers (`PR #31`, `ext/D20`).

---

## 3. Forward Roadmap (Horizons A -> D From `07ab535`)

### Horizon A — Immediate Main-Session Consolidation & Dual-Env Lean Gate (Days 1–3 · CPU)
- Merge open PRs `#32`–`#37` (`6/6` `merge_clean=True`; note `PR #34` `studies[6]` label -> `Fabre_2022_Nature_CHIP`).
- Apply merged `ext/B4` `unitval` diffs (`PR #27`) + `ext/D22` Patch 1 (`.agents/skills.json`) & Patch 2 (`AGENTS.md` MCP rules).
- Open & merge remaining verified branches (`D10`, `D13`–`D15`, `D17`–`D23`), run `sim/lean_gate_file.py` (`ENV_A` + `ENV_B`) to promote all **`79` kernel-verified theorems** (`ext/D21`) to `Tier [A]`, run full `sim/agegrowth_preflight.py --selftest`, `bash tools/check_all.sh`, and `layers/core/validate.py`.

### Horizon B — GPU Execution Track: CellGemma Phase 2 & Optional Neural Prover (Weeks 1–2 · Colab T4 / GCP Spot T4 ~30 min)
- Execute the **`19/45` immediately admissible bundled perturbations (`k562` + `tahoe`; `17` `alpha`-clean under Z3 `ext/D20`)** on Colab T4 or GCP Spot T4 (`n1-standard-4` + `nvidia-tesla-t4`) with mandatory **NF4 `r >= 0.95`** fidelity check & **D5 Mean-Shift** filter -> publish frozen priors in `ext/D24`.
- Ingest external native pseudobulk controls from `PR #31`'s verified catalog (`GSE264667`, `GSE139944`, `slaf-project/Parse-10M`, `GSE120575`/`GSE145281`, `tahoebio/EmeraldBay`) validated by `d16_controls_and_calibration.py` to unlock the remaining `22/45` perturbations.
- *Optional neuro-symbolic R&D on T4 (4-bit):* benchmark **`DeepSeek-Prover-V2-7B`** + `lean-smt`/`grind` on `k`-stratum Mantel-Haenszel induction & `F8` Jacobian stability theorems.

### Horizon C — Confirmatory Paired & Neuro-Symbolic Science (Weeks 2–6 · CPU / HPC)
- Wire **`ext/D20` SymPy + Z3 CEGIS** (`< 50 ms`) upstream of merged **`statistical-power` (`#16`)** and **`p0-preflight` (`#18`)** so no structurally unidentifiable or invariant-violating model ever consumes Monte Carlo compute.
- Run frozen **`PREREG-F1-NICHE`** (`min_events = 180`) and **`PREREG-U1AB-CLOCK`** (`min_N = 20` cells).
- Pair merged **`pacsomatic` (`#16`, PacBio HiFi native `MM/ML` 5mC + somatic calls)** with **`F4_PairedMeth`** (`180` events) and **`F7b_PairedClonePanel`** (`30` donors); pair merged **`scikit-survival` (`#16`)** with **`F6_WithinStratum`** (`120` events intra-cancer); route **`F5`** strictly to blood CHIP (`A1v2`/`C1`); run `E0`–`E4` synthetic sweep for **`F8_EpigeneticBistableCoupling`** informed by Horizon B epigenetic priors.

### Horizon D — Human Verification, External Validation (`GL5`) & Version 6 Release (Weeks 4–10 · Governance)
- Complete human verification of `data/VERIFICATION-SHEET.md` (`0/40 -> 40/40`) and independent physician sign-off (**Dr Maurin**).
- Retrieve paywalled institutional PDFs for `S1` (`Fry 2013`, `Reitsma 2020`, `Rothwell 2012`) & `U1` (`Moore 2021`, `Abascal 2021`, `Lee-Six 2019`); run optional `ALPHAGENOME_API_KEY` AVI scoring on `17` verified GRCh38 loci.
- Validate surviving pre-registered models on independent multi-ancestry external cohorts (`layers/intake/` -> `VALIDATED_EXTERNAL`), then cut Version 6 GitHub/Zenodo release (`tools/zenodo_new_version.py`) with mandatory non-clinical / non-peer-reviewed disclaimers.
