Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back provenance record for Track D17 (Phase 1 DRAFT Pre-Registration Proposals (not registered) + Consolidated Pinned-Mathlib Lean 4 Proof Proposals).
rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
- `lean/NetworkModel.lean` (pinned Mathlib import pattern, `#print axioms` placement, `PROVED HERE` / `NOT PROVED HERE` docstring convention)
- `lean/MethylationSwitch.lean` (lines 1-100; docstring & theorem style)
- `lean/DualModel.lean` (lines 1-260; verified Mathlib `Real.exp` and `div_lt_div_iff₀` lemmas on host toolchain pin)
- `sim/lean_gate_file.py` (strict single-file Lean gate interface, required-theorem CLI arguments, producer/examiner checks)
- `sim/lean_gate.py` (exact regexes for `strip_comments`, `declared`, `printed`, `WHITELIST`, positive/negative controls)
- `sim/ext_pr_check.py` (PR mechanical form/provenance validator)
- `program/MODEL.md` (G2 model transcription conventions)
- `program/GOAL.md` (lines 1-120; tier definitions `[A]`/`[C]`/`[L]`/`[X]` and G0-G5 milestone gates)
- `program/CLAIMS.psv` (ledger rows `C-091` U2, `C-093` U2b, `C-096` U6, `C-098` U2c, `X-017` U1, `C-068` E47)
- `protocol/PREREG-E51-age-dependent-growth.md` (exact `E51` step-at-50 rival specification and controls K1-K4)
- `protocol/PREREG-G4e-demethylation-memory.md` (lines 1-100; pre-registration structure)
- `layers/STATUS.md` (lines 1-60; slot ids and open data requests)
- `layers/intake/PROTOCOL_TEMPLATE.md`, `layers/intake/PROTOCOLS.psv`, `layers/intake/DATA_REQUESTS.psv`
- Local scratch provenance inputs (no external cohort outcomes): `d3_results.json`, `d7_u1_normal_tissue_clocks.json`, `d8_alphaevolve_r2_results.json`, `d13_payload/pr_files/ext_d13_alphaevolve_r3_results.json`, `d3_alphaevolve_f1_f5_sandbox.py`, `run_d8_alphaevolve_r2.py`, `run_d13_alphaevolve_r3.py`

## Search record
- Zero new web searches or external dataset downloads were executed in Track D17.
- All empirical normal-tissue clock anchors derive exclusively from the pre-audited Stream D7 bundle (`d7_u1_normal_tissue_clocks.json`: 6 PMC OA full texts — Machado 2022 `PMC9402440`, Brunner 2019 `PMC6837891`, Brazhnik 2020 `PMC6994209`, Cagan 2022 `PMC9021023`, Mitchell 2022 `PMC9177428`, Fabre 2022 `PMC9177423` [stored under key `Mitchell_2022_Nature_HSC`] — plus 3 abstracts: Abascal 2021 `PMID 33911282`, Moore 2021 `PMID 34433962`, Lee-Six 2019 `PMID 31645730`).
- All synthetic identifiability, FIM conditioning, Asimov/MC power, and rival-separation numbers derive exclusively from `d3_results.json`, `d8_alphaevolve_r2_results.json`, and `d13_payload/pr_files/ext_d13_alphaevolve_r3_results.json`.
- Verified `which lean lake` returned empty on this container; therefore all 5 Lean 4 modules are strictly labeled **Tier [C] — STATICALLY PRE-CHECKED, UNCOMPILED LOCALLY (lean absent on container); run sim/lean_gate_file.py on host with LEAN_ENV_B to promote to Tier [A]**.
- Generated artifacts & SHA-256 digests:
  - `PREREG-F1-NICHE` schema SHA-256: `ef5c36bb61bd54c654dc1e831bdcbaac5b5ce944c0e754eb13481be897689009`
  - `PREREG-U1AB-CLOCK` schema SHA-256: `306d7738ea63c5ec02a8057657cb325f389e03300d4b11bd6ad386bf97e7014d`
  - `ext_d17_prereg_f1_u1ab_protocols.md` SHA-256: `f450728902d66ba7554e7365d6d851c0f9e0d4b5cc3e7ac35c44655ddb997e01`
  - `ext_d17_lean4_proof_proposals.json` SHA-256: `daa625ba23ce70bb59e1365767ae139fbae0a1d7f56756e70cfc2503b417f267`
  - `ext_d17_prereg_lean4_summary.psv` SHA-256: `b372109cbaa0ee1ae0d5ddd1266195e2a649d1948df693b61784c5e180de93a6`
  - Lean 4 module SHA-256s: `F1_NicheDecel.lean` (`b6be23da802b441bdf9052d25bb5f993ec1aaf742c2416147af6b08adda8b23c`, 7 thms), `F4_PairedMeth.lean` (`073d4a070e2af7a0dba377fa1351d4656e70b65929cae7a80c6595924e389b27`, 7 thms), `F6_WithinStratum.lean` (`588ab6c607368f29e8b9a267b504999c9fa1ecfe8f178ef084017b7654a242cc`, 8 thms), `F7b_AntagonisticCompetition.lean` (`dc671fc500f4d42080c749b3e923bb48059b13ae346cb09e50a4c5125bb96f04`, 6 thms), `U1ab_Clock.lean` (`e3774599d67f26c61cb4a10314bfeb7f55948b8bddf262d95a3fd8b6feea5653`, 7 thms); total `35` theorems.
  - Static pre-checker (`d17_lean_precheck.py`): `5/5` modules PASS, `5/5` planted faults CAUGHT.

## Opposite findings
1. **Uncompiled Tier [C] Caveat (CRITICAL):** Because `lean` and `lake` are absent on this container, NONE of the 5 Lean 4 proof proposal files (`F1_NicheDecel.lean`, `F4_PairedMeth.lean`, `F6_WithinStratum.lean`, `F7b_AntagonisticCompetition.lean`, `U1ab_Clock.lean`) have been type-checked by the Lean 4 kernel. Static pre-checking (`d17_lean_precheck.py`) checks imports, `sorry`/`admit`, custom axioms, `#print axioms`, headers, and delimiter balance only; it CANNOT guarantee compilation against `LEAN_ENV_A`/`LEAN_ENV_B`. All 5 are writer-labelled Tier [C] and have never been compiled by the writer; any tier change is the owner's decision.
2. **Non-replication & Fragility Precedents for `F1_LogisticNicheDecel`:** In `program/CLAIMS.psv`, `C-093` (U2b) passed only at the edge (`-0.687` vs bar `0.69`, fragile to a single grid step) and `C-098` (U2c) yielded `NOT REPLICATED` in MSK-IMPACT solid-cancer patients (under-predicting young-adult bands). Furthermore, `F1`'s synthetic rival separation over `E51` step-at-50 (`+3.557` in D3) is modest compared to its separation from `C2` (`+15.914`), meaning real cohorts with ~`180–500` events may support age deceleration over `C2` while remaining `NOT SEPARATED` from `E51`.
3. **Non-linear Aging Signal in Differentiated Hepatocytes (`Brazhnik 2020`, `PMC6994209`):** Single-cell MDA WGS of differentiated human hepatocytes reported an apparent exponential age rise (`R = 0.892`, `P = 1.16e-6`) alongside 4 extreme outliers (`20,557–37,897` SNVs/cell). If replicated in stem or post-mitotic compartments of held-out cohorts, this would fall in the draft 'contradicted' category for `U1a` linearity under the draft criteria of `PREREG-U1AB-CLOCK` (not registered).
4. **Abstract-only & Key-Naming Provenance Limits in D7:** Three of the 9 D7 studies (`Abascal 2021`, `Moore 2021`, `Lee-Six 2019`) were abstract-only (not PMC OA full text), and `Fabre et al. 2022` (`PMID 35650444`, `PMC9177423`) is stored under label `Mitchell_2022_Nature_HSC` in `d7_u1_normal_tissue_clocks.json` (explicitly documented here to prevent citation confusion).
5. **Synthetic-Only Preflight Scope:** Both protocols' FIM condition numbers (`F1`: `520.64`/`766.23`; `U1ab`: `2,026.69`) and minimum sample floors (`180` events; `20 MC / 40 Asimov` cells) rest on synthetic covariates and idealized noise models; real cohorts with missingness, batch effects, or unmodeled confounders may require larger sample sizes or fail host Rule P0 preflight.

## Exploratory
- All 5 Lean 4 proof modules and both pre-registration schemas are DRAFT proposals, not registered, owner decides; no host-side action is authorised by this file:
  1. Possible owner-approved compile of the 5 Lean 4 modules (never compiled so far); any tier change is owner-only.
  2. Possible rule P0 preflight simulation (owner decides) (`>= 100` null + `>= 60` alternative worlds) for `PREREG-F1-NICHE` (no outcome read proposed), and human governance review would precede any entry of `P-F1-NICHE` and `P-U1AB-CLOCK` into `layers/intake/PROTOCOLS.psv`.
  3. Possible later acquisition of held-out single-cell / duplex normal-tissue WGS cohorts outside the 9 D7 studies (owner-gated; nothing is run here).

## Corrections after review (2026-12-03)
Reviewed against origin/main `0e01a9d` by a second Claude session (not human-checked). Changes in the four files:
1. Status wording. Every 'frozen' pre-registration, 'Binding Verdict & Kill Action', 'Protocol Freeze SHA-256', 'freeze_sha256', 'frozen proposal' and 'Resolves' (ledger) wording is replaced by 'DRAFT proposal, not registered, owner decides'. The two SHA-256 values are now labelled 'hash of the draft schema text only, not a registration'. All SHA-256 digests of the md, json and psv files listed under Search record refer to the files BEFORE these corrections and are stale; the five Lean module digests are unchanged (the Lean source strings in the JSON were not touched; recomputed 2026-12-03: all five digests and the 7/7/8/6/7 = 35 theorem counts match).
2. E51 coupling removed. The draft used the E51 step-at-50 rule as a 'mandatory' rival and proposed a pooled-NHANES read. Now: E51 is a reference only, not mandatory, not coupled. The draft states that it must NOT be run on the pooled NHANES sample (31,275 adults, 1,035 cancer deaths; both figures re-checked in ledger row C-068 on origin/main) before the owner has read E51 and decided; no outcome read is proposed. The rule P0 simulation sizes and the type I and power targets are marked as writer suggestions.
3. Decision table (md section 1.4 and JSON verdict rows) relabelled 'Draft decision proposal (not binding, owner decides)'; its E51 rows stay as text and only apply if the owner decides to use an E51 rival.
4. Lean statement. All 35 theorems in 5 modules were never compiled by a Lean kernel (writer: lean and lake absent on its container; only a static pre-check). This is now stated as 'NEVER COMPILED' in the md, the JSON (draft_notice and every tier_status) and the PSV. The 'Tier [C]' label is kept only as the writer's label; on the repo's tier definitions an uncompiled Lean file may not deserve [C] at all, owner decides. Wording 'promote to Tier [A]' became 'any tier change is an owner decision'; the host gate commands are kept as reference text, not as instructions.
5. Ledger rows: C-091, C-093, C-096, C-098, X-017 and C-068 exist on origin/main with the content summarised; the draft only proposes to address them (it resolves nothing).
6. Slot ids: `l1_clonal_core`, `l1_normal_tissue_clonal_selection`, `l1_mutational_signatures`, `l1_intrinsic_risk_debate` are found in layers/ on origin/main; `l1_somatic_mutation_clock` is NOT found anywhere in layers/ on origin/main (flagged in the md, owner to choose the slot).
Not fixed: the D3, D7, D8, D13 numbers (FIM condition numbers, Asimov LR, power) come from scratch JSONs not in the repository and stay writer-reported/unverified.
- Second pass (2026-12-03, after independent re-check): the draft read-out tables in the protocols `.md` and the JSON no longer use 'REJECT', 'REFUTE' or 'SUPPORTED'; they are numbered draft categories. JSON keys `kill_and_verdict_table`, `falsification_and_kill_criteria` and `verdict` are renamed `draft_readout_table`, `draft_contradiction_criteria`, `draft_category`. Line 36 now says the Tier [C] label is the writer's and any tier change is the owner's decision. The Lean source strings in the JSON are unchanged.
