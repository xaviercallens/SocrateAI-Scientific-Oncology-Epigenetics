Written 2026-12-03 by parallel OrgaGemma workflow (D26a + D26b); not human-checked.
Rule commit seen: 07ab535d4836b58a503e0c8769bbe47d49e686ec

## Files opened
- `<writer-scratch>/scratch/cellgemma_kg_sentences.json` (19,881 nodes, 1,248,735 raw `functional` triples)
- `<writer-scratch>/scratch/d5_cellgemma_audit.json`
- `<writer-scratch>/scratch/d12_payload/d12_panel_spec.json`
- `<home>/SocrateAI-Scientific-Oncology-Epigenetics/results/ext_d16_cellgemma_exvivo_calibration.json`
- `<home>/SocrateAI-Scientific-Oncology-Epigenetics/callens_maurin/res.py` & `callens_maurin/immunity.json`
- `<home>/SocrateAI-Scientific-Oncology-Epigenetics/sim/ext_pr_check.py` & `sim/check_ledger.py`

## Search record
- Verified `23/23` curated Ligand-Receptor / juxtacrine / immune / checkpoint / stromal edges verbatim inside `cellgemma_kg_sentences.json` (`22/23` bidirectional 1-hop; `IFNG -> JAK1` 1-hop unidirectional due to 20-neighbor ego cap).
- Built and executed `run_d26_orgagemma_v0.py` on a `15x15 = 225`-cell hexagonal spatial organ lattice (`NetworkX 3.7`, 100% synthetic `0-issue`):
  - Exact equal-count `INFLAMED` vs `EXCLUDED` (`n_P=37, n_T=36`) + `DESERT` (`n_T=4`):
    - `INFLAMED`: `beta0=23, beta1=0, direct T-P=116, E_org=0.8414, R(Gamma=1.097)=1.1740`
    - `EXCLUDED`: `beta0=1, beta1=1` (`C_36` closed ring), `direct T-P=0, E_org=0.3371, R=1.7272`
    - `DESERT`: `beta0=4, beta1=0, direct T-P=0, E_org=0.0033, R=2.0934`
  - Spatial `NOTCH1` vs `TP53` suppression: `69.51%` reduction in final `P` share (`4.19%` vs `13.74%`, `max |sum-1| = 2.22e-16`), and transient macrophage `TGFB1`/`IL6` pulse latches `18/18` boundary `P` cells into `F8` `S_high` (`0/19` deep core cells).
  - `100`-world fresh independent Monte Carlo rival separation (`INFLAMED` vs `EXCLUDED`): `OrgaGemma` `power = 1.00` at `N = 20` (`dE = +0.476, t = +7.29`) vs `WellMixedSpatial_Null` `power = 0.03–0.08` (`dE ~ 0`) and `IsolatedCell_Null` `power = 0.03–0.10`.
  - Live `Z3` safety proofs: `4/4 UNSAT`; planted-fault harness: `8/8` caught.
- Authored & compiled `OrgaGemmaGraph.lean` on `Lean 4 v4.36.0` (`Mathlib4 v4.36.0`): **`13/13` new theorems (`0` errors, `0` warnings, `0` `sorryAx`)**, bringing total writer-reported compiled library to **`123/123` theorems across `14/14` modules** (`4/4` real kernel controls PASS, `34.12 s` total).

## Opposite findings
- **Unsigned KG edges:** Raw `cellgemma_kg_sentences.json` triples carry ONLY the unsigned relation `functional`; activating (`+1`) vs inhibitory (`-1`) edge signs cannot be inferred from `kg_sentences.json` alone and require external biological curation.
- **Asymmetric 20-neighbor ego cap:** `IFNG -> JAK1` is present 1-hop while `JAK1 -> IFNG` is truncated by the per-gene ego cap in `kg_sentences.json`.
- **Single-env Lean 4 status & synthetic v0 caveat:** `OrgaGemma v0` uses analytical/baseline perturbation rules (`0-issue` synthetic) pending GPU execution of `CellGemma-e4b` (`Horizon B`) to populate the frozen amortized state-transition table; `123/123` Lean theorems remain single-env `v4.36.0` writer-reported compiled awaiting host `ENV_A`/`ENV_B` dual-gate promotion to `Tier [A]`.

## Exploratory
- Operationalizes `callens_maurin/res.py`'s previously untested `tissue` stage (Betti numbers `beta0, beta1` and `inflamed > excluded > desert` spatial ordering) directly atop `google/cellgemma-e4b`'s raw knowledge graph and lineage decoders.

## Corrections after review (2026-12-03)

An independent read-only reviewer re-checked this branch at source. Changes made by the main session; the writer's numbers not listed here were not re-verified.
- Wording: 'kernel-verified' / 'real-kernel-compiled' replaced by 'writer-reported compiled'. The 13 theorems in `OrgaGemmaGraph.lean` were counted statically (13); the 123 total is the sum of per-module counts in the JSON, and the other 13 module sources are not in this branch. Lean v4.36.0 compile, '0 warnings', the 4 controls and 34.12 s were not reproduced.
- '23/23 verbatim CellGemma KG edges' is the writer's report; `cellgemma_kg_sentences.json` is not in the repository, so it could not be checked.
- Edge E17 (CD274-CTLA4, PSV) is not a known direct ligand-receptor pair (CTLA4 binds CD80/CD86); E16 (CD274-CD80) is a real but less standard interaction. Read both as uncertain, not curated.
- Absolute host paths replaced by `<repo>`, `<writer-scratch>`, `<owner-home>`. The embedded Lean source is unchanged.
