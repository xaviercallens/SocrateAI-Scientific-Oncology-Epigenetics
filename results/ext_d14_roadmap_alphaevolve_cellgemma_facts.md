Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts and provenance ledger for Package D14 (GOAL-D14 / LOOP-D14: Formal SocrateAI AlphaEvolve x CellGemma Strategic Roadmap, Autonomous Goals & Loops Spec, and Discovery Traceability Matrix).
Hypothesis generation and research infrastructure only (layers/POLICY.md). Zero clinical claims, zero personal guidance, zero real patient outcomes touched.

# Hand-Back Facts: Package D14 (AlphaEvolve x CellGemma Strategic Roadmap)

## Rule commit seen
- rule commit seen: `22d4bb204a06f31ee8e859745a3f14d894b10b61` (`main` HEAD verified via `git rev-parse main`)
- Blind package: **No** (synthesis & governance architecture package consolidating verified Waves 1–3 artifacts and repo program rules).
- Files written (staging payload for `results/`):
  - `results/ext_d14_roadmap_alphaevolve_cellgemma.md`
  - `results/ext_d14_roadmap_alphaevolve_cellgemma.json`
  - `results/ext_d14_roadmap_milestones.psv`
  - `results/ext_d14_roadmap_alphaevolve_cellgemma_facts.md`

## Files opened
- Repository governance & baseline files (read-only):
  - `sim/ext_pr_check.py`
  - `program/GOAL.md`
  - `program/LOOP.md`
  - `program/LAYERS-GOAL.md`
  - `program/LOOP-LAYERS.md`
  - `program/LOOP-GT7.md`
  - `program/PARALLEL-SESSION-PROTOCOL.md`
  - `program/CLAIMS.psv` (header excluded, data rows: `132`; recounted 2026-12-03)
  - `program/VERDICTS.psv` (non-comment data rows: `79`; recounted 2026-12-03)
  - `layers/POLICY.md`
  - `layers/STATUS.md` (`261` total slots: `3` FITTED, `0` VALIDATED_EXTERNAL)
  - `layers/unit_validation/GATE.md`
  - `data/VERIFICATION-SHEET.md` (`40` numbered rows, `0/40` human-checked)
- Verified Wave 1–3 scratch JSON artifacts (read directly from disk):
  - `scratch/b4_unitval_verification.json`
  - `scratch/d3_results.json`
  - `scratch/d4_genetics_epigenetics.json`
  - `scratch/d5_cellgemma_audit.json`
  - `scratch/d6_mcp_disprot_intact_cbioportal.json`
  - `scratch/d7_u1_normal_tissue_clocks.json`
  - `scratch/d8_alphaevolve_r2_results.json`
  - `scratch/d9_mskmet_civic_otmcp.json`
  - `scratch/d10_s1_s2_results.json`
  - `scratch/d11_encode_intact_exact.json`
- Read-only git inspection of existing `ext/*` branches (`git rev-parse` and `git show` on `ext/D5` and `ext/D8` markdown specs).

## Search record
- Local disk ground-truth extraction and git branch SHA audit (`2026-12-02`; no new external web queries executed during D14 synthesis because all underlying metrics were pre-verified `[V]` from disk JSONs produced by Waves 1–3).
- Provenance verification table (every quantitative anchor read from the writer's local scratch JSONs, which are not in the repository and were not re-checked by the reviewer):

| source | where | value | access | [V]/[M] |
|---|---|---|---|---|
| `git rev-parse` | `main` HEAD | `22d4bb204a06f31ee8e859745a3f14d894b10b61` | local git | `[V]` |
| `program/CLAIMS.psv`, `VERDICTS.psv`, `VERIFICATION-SHEET.md` | data row counts | `132` claims, `79` verdicts, `40` verification rows (`0/40` human) | local file | `[V]` |
| `b4_unitval_verification.json` (`ext/B4` `5b29dd4`) | `checks` | `4/4` `git apply`, `4/4` selftest PASS, `3/3` identical verdicts, `8/8` planted faults caught | local JSON | `[V]` |
| `d3_results.json` (`ext/D3` `be3e4d8`) | `families`, `planted_faults` | `F1` FIM `766.23` LR_alt `15.914`; `F3` FIM `157.8` LR_alt `248.412`; `F2` neg_share `1`; `F4` FIM `324392.99`; `6/6` planted faults | local JSON | `[V]` |
| `d4_genetics_epigenetics.json` (`ext/D4` `0b71333`) | `genes`, `pgs_catalog_cancer_benchmarks` | `30` genes (`10/12` epigenetic `pLI>=0.9999` (merged D4), `0/12` TSG, `0/6` PGx); `BRCA2`/`ATM` AFDB v6 404; `PGS000004` `100% EUR` GWAS, AFR AUROC `0.579`; AlphaGenome `BLOCKED_ACCESS` | local JSON | `[V]` |
| `d5_cellgemma_audit.json` (`ext/D5` `c394cad`) | `metadata`, `official_benchmarks_summary`, `knowledge_graph_audit` | `7,730,531,370` BF16 params (`15.60 GB`), HF `6212145e`, `32` splits mean `0.4266` vs `0.2859` (`+0.1406`), `7/32` 1-SD overlap, `10/32 < 0.30`, `13` decoders, `35/35` KG (`19,881` entries) | local JSON | `[V]` |
| `d6_mcp_disprot_intact_cbioportal.json` (`ext/D6` `80bd196`) | `metadata`, `disprot_vs_alphafold_crossval` | IntAct MCP `25` tools, OLS4 MCP `12` tools; DisProt `18/45` matched (`VHL` `13.1%` vs `100.0%`, `PALB2` `62.0%` vs `16.4%`, `DNMT3A` `32.0%` vs `3.8%`) | local JSON | `[V]` |
| `d7_u1_normal_tissue_clocks.json` (`ext/D7` `77d479f`) | `metadata`, `studies` | `9` U1 clock studies audited, `6/9` PMC OA full text, `3/9` non-OA (`PMID 34433962, 33911282, 31645730`) | local JSON | `[V]` |
| `d8_alphaevolve_r2_results.json` (`ext/D8` `7c0749f`) | `round2_repairs`, `event_floor_sweep` | `F2_v2` `0` neg shares, FIM `17190.42`; `F4_AgeOnly` FIM `331274.41` LR `0.181`@3000; `F4_PairedMeth` FIM `2097.94` LR `22.366` (power `0.997`)@180; `F5` min events `3000` | local JSON | `[V]` |
| `d9_mskmet_civic_otmcp.json` (`ext/D9` `0d80446`) | `global_genomic_instability_prim_vs_met`, `gene_prim_vs_met_pan_cancer`, `civic_graphql_evidence_summary` | `15,632` prim vs `10,143` met (`42,403` muts); `FGA` `0.206` vs `0.1082` (`1.904x`, `p=8.026e-235`); `TP53` OR `1.23`, `ESR1` OR `1.616`, `KRAS` OR `0.831`; `FAT1`/`SETD2` `0` CIViC evidence items; OT MCP HTTP `200` | local JSON | `[V]` |
| `d10_s1_s2_results.json` (`ext/D10` `493ef43`) | `s1_gt7_targets`, `s2_lung_vs_allcancer_synthetic` | `5` S1 targets (`2/5` OA); Lung `F2_v2` HR `8.43` FIM `2926.12` LR `8.771` (power `0.842`)@500 vs pooled HR `2.21` LR `2.059`; `ConstRelax` sep LR `1.065`@3000 | local JSON | `[V]` |
| `d11_encode_intact_exact.json` (`ext/D11` `2c704f7`) | `metadata`, `encode_chromatin_catalog`, `intact_mcp_broad_vs_exact_audit` | `8` ENCODE biosamples (`HCT116` WGBS `0`, `liver` `12/12/9`, `lung` `8/7/7`); `18` IntAct hubs max inflation `2.06x` (`KRAS` `103` vs `50`), median `1.026x` | local JSON | `[V]` |

## Opposite findings
1. **Autonomous evolution & virtual-cell AI cannot clear SocrateAI's core human-verification bottleneck:** `data/VERIFICATION-SHEET.md` remains at `0/40` human-checked values and `layers/STATUS.md` remains at `0/261` `VALIDATED_EXTERNAL` slots. Scaling autonomous Phase 1–3 compute without human verification (`G0.1` and `GL5`) risks accumulating Tier `[X]`/`[C]` technical debt.
2. **4-bit NF4 quantization of `google/cellgemma-e4b` (`Gemma4ForCausalLM`, `7.73B` params, Per-Layer Embeddings) is NOT yet empirically validated on disk:** While 4-bit NF4 fits comfortably inside a `16 GB` T4 GPU (`~5.5–7.5 GB` weights), quantized residuals could degrade weak perturbation signals where CellGemma already overlaps Mean-Shift Baseline (`7/32` splits). Therefore `GOAL-P2` enforces a hard BF16 parity gate (`Pearson r >= 0.95`, sign-flip `<= 5%`) and refuses to emit priors if NF4 fidelity fails.
3. **Even site-specific lung mortality cannot cleanly separate `F2_v2` Quiescent Washout from 1-parameter `ConstRelax`:** D10 proved that while Lung `F2_v2` beats C2 (`LR = 8.771`, `power = 0.842` at `n = 500`), its Asimov separation from `ConstRelax` (`d = 0.0303`) stays at `0.178` (`n = 500`) and `1.065` (`n = 3,000`), below the `3.84` threshold. Discriminating clonal-washout mechanics from exponential hazard relaxation requires direct tissue/blood clonal kinetics rather than mortality curves alone.
4. **External API & open-access coverage gaps persist:** `ALPHAGENOME_API_KEY` remains `BLOCKED_ACCESS` (D4), `3/9` U1 somatic clock papers (D7) and `3/5` S1 cessation targets (D10) lack PMC OA full text, `BRCA2` and `ATM` are absent from AlphaFold DB v6 (D4), and `HCT116` has `0` released ENCODE WGBS assays (D11). Every phase incorporates explicit `BLOCKED_ACCESS` / `NOT ASSESSABLE` kill-criteria so missing data are never imputed from memory.

## Exploratory
- **Not requested, exploratory:** Wave 4 placeholder hooks (``ext/D12-cellgemma-phase2-k562-hepg2-panel` (`da91f7b`)` and ``ext/D13-alphaevolve-r3-f6-f7-u1ab` (`0f8a9ce`)`) are encoded as structured JSON objects (`wave4_placeholder_hooks`) and explicit PSV tokens so a single deterministic orchestrator script can substitute final Wave 4 commit SHAs and benchmark metrics without rewriting the Phase 0–4 DAG.
- **Not requested, exploratory:** Future Phase 4 federated oncology cohorts could combine Apache-2.0 local CellGemma inference (`ON_PREMISE_ENCLAVE_GPU`) with differential-privacy accounting (`layers/intake/` `intake_privacy_federated`), keeping raw patient single-cell data strictly inside institutional boundaries while exporting only aggregate `PerturbationPriorSpec` JSON files.

- **Wave 4 cross-links:** `ext/D12-cellgemma-phase2-k562-hepg2-panel` (`da91f7b`) and `ext/D13-alphaevolve-r3-f6-f7-u1ab` (`0f8a9ce`) are named as cross-link records; the earlier wording 'integrated and re-verified' is withdrawn (see Corrections after review).

## Corrections after review (2026-12-03)
Reviewed against origin/main `0e01a9d` by a second Claude session (not human-checked). Every change, in the four files of this branch:
1. Ledger counts. Recounted with the repo's own method (non-comment lines of `program/CLAIMS.psv`, header line `id|tier|...` excluded; non-comment lines of `program/VERDICTS.psv`, which has no header line): CLAIMS 132 data rows (A 10, C 99, L 5, X 18), VERDICTS 79 data rows, identical at the commit the writer saw (`22d4bb2`) and at origin/main. The earlier `78` verdict count was off by one and is now `79` (`.md` line 8, `.json` `verdicts_rows` twice, milestones M4.1, this file). `132` claims kept and labelled 'header excluded'. A raw line count minus one would give 135 and 84 (136 and 85 lines including comment lines); that is not the repo method and was not used.
2. NF4 fidelity gate. The draft said Pearson r >= 0.92; merged D12 (PR #37, `results/ext_d12_cellgemma_phase2_facts.md` and `_panel.json`) uses r >= 0.95. Changed to 0.95 in `.md` (S1 box, compute table, Phase 2 kill criteria, loop text, guardrail EG-06), `.json` (all gates) and milestones M2.1. The number of calibration perturbations (>=20 here vs 10 in D12) was left as written and is an open point for the owner.
3. Wave 4 hooks. Wording 'resolved and re-verified' withdrawn; the `.md` called them 'placeholders'. Now both say: cross-link records only. D12 is merged (PR #37, merge `0e01a9d`); its branch head is now `75d5818` (the cited `da91f7b` is the earlier head). D13 now has draft PR #39 (opened 2026-12-03); its head is `e167ded` after corrections, the cited `0f8a9ce` is the earlier head. D12/D13 figures in the section 'Wave 4 Resolved Deliverables' are writer-reported and were not re-verified.
4. Section 3 retitled from 'Empirically & Synthetically Proven Dead Ends (Pruned Permanently)' to 'Candidate Dead Ends Proposed for Deprioritisation (DRAFT proposal, owner decides)'. The evidence is simulated Fisher information and Asimov results; the scratch JSONs are not in the repository. 'Proof' labels became 'Writer-reported evidence (unverified, simulated where stated)'. Same for 'Binding Epistemic Guardrails' (now 'Proposed ... DRAFT, not adopted'), and 'Frozen/freeze' wording on priors, bundles and target lists is now 'draft/propose' (owner decides). A SHA-256 of a draft bundle is not a registration.
5. Phase 4 reads on NHANES, SEER, UK Biobank and similar cohorts are marked 'OWNER-GATED PLAN only, no command, no read authorised' in the `.md` and in milestones M4.1. No command was added.
6. Header claim 'every quantitative anchor verified directly from disk' replaced by 'read from the writer's local scratch JSONs, not in the repository, not re-checked'.
7. Germline constraint count: `11/12` epigenetic proteins with `pLI>=0.9` (md, json three fields, milestones M1.3, facts) differs from merged D4 (`results/ext_d4_deepmind_genetics_epigenetics_facts.md` line 109: 10 of 12 with `pLI >= 0.9999`; line 123: 0 of 12 TSGs above 0.90). Changed to `10/12` (`pLI>=0.9999`, merged D4); the `0/12` TSG count is unchanged and matches.
Not fixed: numbers in the provenance table (D3-D11 values, `[V]` marks) remain writer-reported; only the ledger counts and the cited branch SHAs were re-checked (SHAs: all 12 matched per first review, D12 head has since moved).
- Second pass (2026-12-03, after independent re-check): stale statement about D13 and the PR fixed (D13 is PR #39); typo 'a existing' fixed in the JSON; 'proof', 'Freeze' and 'REFUTED' wording in the `.md` and JSON replaced by 'writer-reported evidence', 'registration' / 'owner decision to lock' and 'contradicted' (the JSON key `numerical_proof` is now `numerical_evidence_writer_reported`). 'Lean proof obligations' and 'Formal Proof Track' are kept as technical names for Lean statements that have not been compiled by the reviewer.
