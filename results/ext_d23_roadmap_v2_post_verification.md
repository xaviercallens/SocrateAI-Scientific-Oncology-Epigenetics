Written 2026-12-02 by parallel orchestrator (Roadmap v2 draft after Waves 5–6, with writer-reported Lean 4 v4.36.0 compile results, and merges up to 07ab535); not human-checked.
Rule commit seen: 07ab535d4836b58a503e0c8769bbe47d49e686ec

# SocrateAI Roadmap v2 (DRAFT proposal, not decided, owner decides) — Post-Verification Notes, Neuro-Symbolic CEGIS & Lean 4 Compilation Reports

> **Baseline (as written 2026-12-02):** `origin/main` @ `07ab535` (`sim/check_ledger.py` and `layers/core/validate.py` `ACCEPTED` are writer-reported, not re-run). **Stale after review:** on 2026-12-03 `origin/main` is `0e01a9d`, and PRs `#32`–`#37` are now merged (not open). This draft follows `ext/D14` (`d3a0d7b`, itself under correction; it is not superseded by a decision) and collects Waves 5–6 results (`D15`–`D22`, mostly unmerged, writer-reported) and the 8 pull requests merged by 07ab535 (`#15`, `#16`, `#18`, `#27`–`#31`). Strictly research-only; zero clinical or treatment advice; zero NHANES outcome exposure.

---

## 1. What Changed Since Roadmap v1 (`ext/D14`), Writer-Reported Unless Stated

| Milestone | Status in v1 (`ext/D14`) | Status per writer (on `07ab535` + Waves 5–6; unverified unless marked) |
|---|---|---|
| **Core Hardening & MCP/Skills** | Planned (Phase 0) | **MERGED ON `main` (pull request numbers and merge state re-checked with gh on 2026-12-03):** `#15` (pinned MCP config), `#16` (3 MIT K-Dense skills), `#18` (`sim/agegrowth_preflight.py` hardening; it is not the p0-preflight skill), `#27` (`B4`), `#28` (`D3`), `#29` (`D6`), `#30` (`D8`), `#31` (`D16`); also now merged: `#32`–`#37` (`D4`, `D5`, `D7`, `D9`, `D11`, `D12`). `ext/D22` patches: writer-reported, unmerged, not checked |
| **Phase 1 Pre-Registrations** | Planned | **DRAFT proposals only (`ext/D17`, no pull request, under correction):** `PREREG-F1-NICHE` & `PREREG-U1AB-CLOCK` are not registered and not frozen; the hashes in D17 cover draft text only |
| **Lean 4 Formal Proofs** | Uncompiled stubs (`Tier [C]`) | **WRITER-REPORTED compile on one scratch environment (`Lean 4 v4.36.0`, unmerged `ext/D21`; the audit report is a scratch file not in the repository; not reproduced by the reviewer; NOT Tier [A]):** `10/10` modules (`79/79` theorems) + `4/4` controls (writer-reported); the `5/5` core `main` `lean/*.lean` claim (`ext/D22`) could not be matched: `origin/main` has 12 files under `lean/`. Any tier change is owner-only |
| **Neuro-Symbolic CEGIS & Identifiability** | Conceptual | **WRITER-REPORTED RUN (`ext/D20`, unmerged; `elapsed_seconds` 2.425 matches in its JSON):** `17` Z3 `UNSAT` + `3` `SAT` witnesses (incl. `F8`) + `7` SymPy Jacobian models analysed (`4` full rank, `3` rank-deficient per D20 JSON; the earlier wording `7/7` implied all passed) + `4/4` CellGemma Z3 safety checks + `8/8` planted faults |
| **CellGemma Pre-GPU Calibration & Controls** | Open blockers | **MERGED (`PR #31` `ext/D16`), figures writer-reported:** DepMap Chronos (`29/29` targets) flagged `4` pan-essentials (`MYC`/`GAPDH`/`DNMT1`/`UHRF1`), `EZH2` reported non-essential (`-0.012`), `7/7` native control sources. Perturbation counts differ by source: merged D16 and D12 on main say `23/45` perturbations use bundled controls and `22/45` do not; D20 (unmerged) reports `19/45` prior-satisfiable under bundled controls (`41/45` with external controls). The `19` here is D20's Z3 count, not D16's `23`; the owner decides which definition applies |
| **`F6_WithinStratum` & Simpson Paradox** | Synthetic proposal | **WRITER-REPORTED (`ext/D15`, no pull request; the quoted values were found in D15's facts file on 2026-12-03, not re-derived from cBioPortal):** `25,775` MSK-MET + `10,967` TCGA tumors (`beta_FGA = +0.4289`, `z = +30.27` vs `beta_TMB = -0.0082`; `APC` sign flip `0.871 -> 1.233`; `FGA` wins `7/10`; TCGA aneuploidy `4/6` vs `TMB` `0/6`) |
| **Popularized Bilingual Docs & GCP T4 Kit** | Not started | **WRITER-REPORTED (`ext/D19`, unmerged; page counts not re-checked):** `37`-page FR & `34`-page EN Tectonic PDFs + `.tex` + `6` vector figures + embedded `13`-cell Colab T4 notebook & GCP Spot T4 script |

---

## 2. Candidate Dead Ends Proposed for Deprioritisation (`8`; DRAFT proposal, owner decides; evidence writer-reported, partly simulated)

1. **`DE-01` (`F4_AgeOnly`):** `FIM = 331,274`, SymPy rank `2/3` collinear nullspace, reported non-identifiable in a Lean 4 file `IdentifiabilityCerts.lean` (writer-reported compile, unmerged).
2. **`DE-02` (`F2_v2` vs `constrelax` on `< 10,800` lung deaths):** `Asimov LR = 1.065` at `3,000` lung deaths (`ext/D10`) -> route to healthy epithelium (`U3`).
3. **`DE-03` (`pLI > 0.90` on germline cancer TSGs):** `0` of `12` genes with `pLI > 0.90`, versus `10` of `12` epigenetic-machinery proteins with `pLI >= 0.9999` (merged D4, `results/ext_d4_deepmind_genetics_epigenetics_facts.md` lines 109 and 123; the earlier `11/12` in the JSON and in D14 was from a pre-correction D4).
4. **`DE-04` (Monomer AFDB & IntAct `broad`):** `VHL` `13.1%` vs `100%` DisProt (`PR #29`); `KRAS` `2.06x` / `EED` `1.34x` (`ext/D11`).
5. **`DE-05` (Single-ancestry PRS/PGx):** `PGS000662` European `AUROC 0.833` vs African `0.579–0.679` (merged D4 facts line 112); `NUDT15` `34.6x` & `DPYD` `42x` (`ext/D4`).
6. **`DE-06` (`F6_PooledConfounded`):** Live `MSK-MET` `APC` sign reversal (`0.871 -> 1.233`), `ARID1A`/`BRAF` null collapse; Z3 witness (`ext/D20`) and Lean 4 `SimpsonReversal.lean` (`ext/D21`), both writer-reported and unmerged.
7. **`DE-07` (`F7a_CrossSectionalOnly`):** `profile_flat = 0.727`, SymPy rank `2/3`; paired `F7b` cuts floor `500 -> 30` donors.
8. **`DE-08` (Unguarded CellGemma queries):** `k562`/`hepg2` lack `6/8` MHC-I genes; `4` DepMap pan-essentials; identical `18,238`-gene vocab swap blocked by lineage markers (`PR #31`, `ext/D20`).

---

## 3. Forward Roadmap Proposal (Horizons A -> D From `07ab535`; every step is an OWNER-GATED PLAN, no command is authorised by this file)

### Horizon A — Possible consolidation and dual-environment Lean gate (owner decides; Days 1–3 · CPU)
- Pull requests `#32`–`#37` have since been merged (state re-checked 2026-12-03); the earlier note to relabel `PR #34` `studies[6]` as `Fabre_2022_Nature_CHIP` is obsolete: merged D7 uses `Fabre_2022_Nature_CH`.
- Whether to apply `ext/B4` `unitval` diffs and the `ext/D22` patches (patch 2 targets `.agents/plugins/socrateai-biomed-mcp/rules/AGENTS.md`, not a root `AGENTS.md`, which does not exist on main) is for the owner.
- Opening or merging the remaining branches (`D10`, `D13`–`D15`, `D17`–`D25`; D24 and D25 exist on origin since the writer's date), running a Lean gate, any `Tier [A]` promotion of the `79` theorems reported by `ext/D21`, and running preflight or check scripts are owner and main-session decisions.

### Horizon B — Possible GPU track: CellGemma Phase 2 & optional neural prover (owner-gated, spends compute; Weeks 1–2)
- A possible Colab or GCP Spot T4 run of the bundled perturbations (D20 count `19/45`, D16 count `23/45`; owner to reconcile) with an NF4 `r >= 0.95` fidelity check as in merged D12 and the D5 Mean-Shift filter. The earlier text named `ext/D24` as the place for 'frozen priors'; `ext/D24` is actually `D24-alphaevolve-r4-f8-epigenetic-bistable-switch`, so that target name was wrong. Running it, spending money and the output location are owner decisions.
- Possible ingestion of external native pseudobulk controls from `PR #31`'s catalog (`GSE264667`, `GSE139944`, `slaf-project/Parse-10M`, `GSE120575`/`GSE145281`, `tahoebio/EmeraldBay`) validated by `d16_controls_and_calibration.py` to extend to the remaining `22/45` perturbations (source accessions `GSE264667` and `GSE139944` were found in merged D16; other identifiers not re-checked).
- *Optional neuro-symbolic R&D on T4 (4-bit), owner-gated:* possible benchmark of **`DeepSeek-Prover-V2-7B`** + `lean-smt`/`grind` on `k`-stratum Mantel-Haenszel induction & `F8` Jacobian stability theorems.

### Horizon C — Possible paired & neuro-symbolic work (owner decides; Weeks 2–6 · CPU / HPC)
- Possible wiring of **`ext/D20` SymPy + Z3 CEGIS** (`< 50 ms`, writer-reported) upstream of merged **`statistical-power` (`#16`)** and **`p0-preflight` (`#18`)** as a proposal to avoid spending Monte Carlo compute on structurally unidentifiable models. `#18` is the `agegrowth_preflight` hardening PR; the `p0-preflight` skill exists on main under `.claude/skills/p0-preflight/` (its source PR was not identified here).
- `PREREG-F1-NICHE` and `PREREG-U1AB-CLOCK` (D17) are DRAFT proposals, not registered. They must not be run on the pooled NHANES sample before the owner has read `protocol/PREREG-E51-age-dependent-growth.md` and decided; registering or running any test is owner-only.
- Possible pairing of merged **`pacsomatic` (`#16`, PacBio HiFi native `MM/ML` 5mC + somatic calls)** with **`F4_PairedMeth`** (`180` events) and **`F7b_PairedClonePanel`** (`30` donors); possible pairing of merged **`scikit-survival` (`#16`)** with **`F6_WithinStratum`** (`120` events intra-cancer); route **`F5`** strictly to blood CHIP (`A1v2`/`C1`); possible `E0`–`E4` synthetic sweep for **`F8_EpigeneticBistableCoupling`** informed by Horizon B epigenetic priors.

### Horizon D — Human verification, external validation (`GL5`) & release (owner-only governance; Weeks 4–10)
- Human verification of `data/VERIFICATION-SHEET.md` (`0/40 -> 40/40`) and an independent named reviewer chosen by the owner (the earlier text named Dr Maurin, who is listed as an author in `CITATION.cff` on main, so his independence is not established).
- Possible retrieval of paywalled institutional PDFs for `S1` (`Fry 2013`, `Reitsma 2020`, `Rothwell 2012`) & `U1` (`Moore 2021`, `Abascal 2021`, `Lee-Six 2019`); optional `ALPHAGENOME_API_KEY` scoring (access and spending are owner decisions; the count of `17` loci was not re-checked).
- Validation on external cohorts, status changes to `VALIDATED_EXTERNAL`, and any GitHub or Zenodo release are owner-only; nothing here authorises them.
