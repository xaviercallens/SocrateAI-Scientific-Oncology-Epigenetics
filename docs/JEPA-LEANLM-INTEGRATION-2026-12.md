# JEPA-LeanLM in this project: what it is, where it lives, and how we use it (2026-12-17)

*Written 2026-12-17 by a language model (Antigravity / Gemini). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. A reading and integration note, not a formal proof or biological result. Companion to [`docs/JEPA-BIOLM-INTEGRATION-2026-12.md`](JEPA-BIOLM-INTEGRATION-2026-12.md) and [`docs/NBI-ARCHITECTURE-2026-12.md`](NBI-ARCHITECTURE-2026-12.md).*

**En bref.**
- `JEPA-LeanLM` est un modèle qui **propose des tactiques Lean 4** (et classe des pièges formels) : `jepa-leanlm:v3` (`1.54B Q8_0`) et `jepa-leanlm-7b:v3` (`7.6B Q4_K_M`), exécutés en **CPU pur (`0 MiB` VRAM)** via Ollama (`:11434`), FastAPI (`:8094`) ou GCP Cloud Run (`min-instances = 0`), entraînés sur la T4 par le projet `HiveMind`.
- Il **ne certifie aucune preuve** et **ne prouve rien sur la biologie** : seul le noyau déterministe `lake env lean` + `#print axioms` (`propext`, `Classical.choice`, `Quot.sound` uniquement) + relecture humaine de l'adéquation de l'énoncé confèrent le niveau Tier A (règle de pare-feu NBI **`F2`**).
- Son usage ici :
  1. proposer des corps de tactiques candidats pour les fichiers `lean/` (toujours verrouillés par *statement-lock* SHA-256 et vérifiés par `lake env lean`) ;
  2. être évalué sur une partition dédupliquée (`train` / `validation` / `test_ext`) des `19` fichiers `lean/` de ce dépôt (`289` déclarations `theorem`, `247` après déduplication de `TopoStability` v1/v2/v3), **sans jamais exposer les preuves de `validation` / `test_ext`**.

---

## 1. What it is (verified against `HiveMind` `origin/main` `bdcf84ec`)

| Item | Value |
|---|---|
| Owner project | `xaviercallens/HiveMind` (commit inspected: `bdcf84ec`, 2026-12-17) |
| CPU GGUF variants | `jepa-leanlm:v3` (`1.54B Q8_0`, `1.57 GB`, `~2.4 GB` RAM, `hf.co/callensxavier/jepa-leanlm-v3-1.5b-gguf`) · `jepa-leanlm-7b:v3` (`7.6B Q4_K_M`, `4.47 GB`, `~5.7 GB` RAM, `hf.co/callensxavier/jepa-leanlm-v3-7b-gguf`) |
| Local deployment | `scripts/deploy_jepa_leanlm_local_cpu.sh` (Ollama CPU `127.0.0.1:11434`, `OLLAMA_NUM_GPU=0`, FastAPI `127.0.0.1:8094`) |
| Cloud Run deployment | `deploy/gcp_jepa_leanlm_cpu/` (`min-instances = 0`, `$0` idle, `max-instances = 2` for 1.5B / `1` for 7B) |
| Deployment guide | `HiveMind/docs/JEPA_LEANLM_OLLAMA_CPU_AND_GCP_GUIDE.md` |
| Validation receipt | `HiveMind/artifacts/experiments/JEPA_LEANLM_OLLAMA_CPU_VALIDATION_RECEIPT.json` (`2026-12-14`, 2 vCPU, `7.8 GiB` RAM, `0 MiB` VRAM) |
| Campaign baseline doc | `HiveMind/docs/AGORA_HERMES_TIERED_T4_CAMPAIGN_2026_12_17.md` |
| Local Oncology bridge | [`sim/jepa_leanlm_bridge.py`](../sim/jepa_leanlm_bridge.py) (pure stdlib, `--selftest` under `python3 -I -B`) |

### Mandatory calling protocol (from `HiveMind` `HM-S36-01`)
1. Call Ollama in **raw completion mode** (`"raw": true`, `"num_gpu": 0`) ending with `:= by\n  ` and explicit stop tokens `["```", "\n\ntheorem ", "\n\nlemma ", "\n#"]`.
2. Check **statement-lock** (the candidate must preserve the exact SHA-256 of the locked theorem header; theorem substitution is rejected).
3. Run the **Tri-Axial static audit** (reject `sorry`, `admit`, custom `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, and vacuous `True` conclusions).
4. Compile externally with `lake env lean` and verify `#print axioms` returns a subset of `{propext, Classical.choice, Quot.sound}` (and **no** `sorryAx`).

---

## 2. Audited baselines & honest opposite findings (quoted from `HiveMind` receipts)

| Benchmark / Receipt | Metric | Audited Value | Caveat / Opposite Finding |
|---|---|---|---|
| **Trap v3 (overall, `192` unseen traps)** | Discriminative AUROC | **`0.638`** `[0.582, 0.693]` | From `AGORA_HERMES_TIERED_T4_CAMPAIGN_2026_12_17.md`; Run 3 plateaued at 400 steps. |
| **Trap v3 (`tactic_reverse`, `64` traps)** | Unseen AUROC | **`0.493`** (control `0.482`) | **Chance level** due to permutation-invariant `masked_mean_pool`; Run 4 `mean_last_hybrid` pooling fix is in `HiveMind` (`PR #1177` / `#1187`). |
| **Trap v3 (`lemma_subst`, `64` traps)** | Unseen AUROC | **`0.613`** | — |
| **MiniF2F-Test (Prover 7B)** | Greedy / 2-turn `pass@1` (`0 sorry`) | **`12.5%`** (`6/48`) | Honest generative ceiling on 7B; do not confuse with discriminative Trap AUROC. |
| **CPU Ollama validation (`5` tasks, 2 vCPU)** | `1.54B Q8_0` / `7.6B Q4_K_M` | `8.14` / `3.28 tok/s`; `5/5` non-empty; `5/5` Tri-Axial pass; `5/5` adversarial traps rejected | Opposite findings logged by `HiveMind`: `7.6B` emitted a `-- Your code here` placeholder on `lean_prop_and_comm`; `1.54B` hallucinated a lemma name on `dyadic_shell_flux_telescope`. |
| **Oncology `lean/` (`19` files)** | Held-out `pass@1` (`0 sorry`) | **Not yet run (`PENDING_RUN`)** | Tracked in [`protocol/NBI-BENCH-REGISTRY.psv`](../protocol/NBI-BENCH-REGISTRY.psv) (`nbi_lean_oncology_pending`). |

> **Do not quote:** any uncompiled LLM tactic output as verified; any discriminative AUROC as if it were a generative theorem-proving `pass@1`; or any synthetic `cpu_fallback` smoke metric (NBI rule **`F7`**).

---

## 3. Target Oncology `lean/` corpus & split hygiene

At `main` (`fddc8f5`), `lean/` holds **`289` `theorem` declarations across `19` files** (`0` `lemma`, `0` `axiom`, `0` `sorry` outside comments):
- **Epigenetic switch (`44`)**: `MethylationSwitch` (7), `MethylationThreshold` (3), `MethylationNecessity` (7), `MethylationRegion` (7), `MethylationHistone` (5), `MethylationInvariance` (9), `ToySwitch` (6).
- **Verdict arithmetic (`79`)**: `VerdictArithmetic` (generated by `sim/verdict_lean.py`; checks rational comparisons only).
- **Topological stability (`63` raw / `21` unique)**: `TopoStability` (21), `TopoStability_v2` (21), `TopoStability_v3` (21) — **mechanically identical statements**, grouped and deduplicated by `statement_sha256` in `sim/jepa_leanlm_bridge.py` so copies never split across `train` and `test_ext`.
- **Dual & network models (`34`)**: `DualModel` (26), `NetworkModel` (8).
- **OncoGraph DSL (`17`)**: `OncoDSL/Core` (2), `OncoDSL/Data` (9), `OncoDSL/Examples` (6).
- **Discrete Ricci & Hodge (`12`)**: `Geometry/DiscreteRicciAndHodgePrimitives` (12).
- **v4.34.1 compatibility (`40`)**: `compat_v4341/PersistentHomologyAndPACBayes` (20), `compat_v4341/RademacherHoeffdingAndStability` (20).

**Contamination & split rules (NBI rule `F6`):**
1. Deduplicate identical theorem statements by `statement_sha256` **before** assigning splits (`TopoStability`, `_v2`, `_v3` stay in one group).
2. Group splits by `(module_family, file_stem)` or `statement_sha256` deterministically with an explicit seed; **never** emit `reference_proof` into `validation` or `test_ext` prompt exports.
3. Publish the held-out statement list (file, name, `statement_sha256`) before any `HiveMind` training run that ingests Oncology `.lean` files.
4. Priority constructive target for `NBI-2`: **formalizing the pre-registered decision rules themselves** (threshold + CI bound + random-panel share), not merely repeating generated rational inequalities from `VerdictArithmetic.lean`.

---

## 4. Four-step workflow (using `sim/jepa_leanlm_bridge.py`)

```bash
# 1. Self-test the bridge (isolated, stdlib-only, 0 network, 0 GPU)
python3 -I -B sim/jepa_leanlm_bridge.py --selftest

# 2. Inventory all Oncology Lean 4 theorems with statement-lock SHA-256 digests
python3 -I -B sim/jepa_leanlm_bridge.py --inventory --out-json /tmp/oncology_lean_inventory.json

# 3. Export deduplicated, statement-locked tasks for HiveMind JEPA-LeanLM (CPU, num_gpu=0)
python3 -I -B sim/jepa_leanlm_bridge.py --export-tasks --out-jsonl /tmp/oncology_lean_tasks.jsonl

# 4. Static Tri-Axial + statement-lock + #print axioms check on a candidate proof
python3 -I -B sim/jepa_leanlm_bridge.py --check-proof \
  --statement-sha256 <SHA256> --proof-file <candidate.lean> --axioms-output <axioms.txt>

# 5. Ingest a sealed HiveMind benchmark receipt back into AureliaDB
python3 -I -B sim/jepa_leanlm_bridge.py --ingest-receipt \
  --receipt E_JEPA_LEANLM_ONCOLOGY_YYYY-MM-DD.json \
  --hivemind-commit <sha> \
  --out-facts results/jepa_leanlm_oncology_YYYYMMDD_facts.md
```

Both `PASS` and `FAIL` / `NOT_MET` outcomes are recorded honestly in `AureliaDB` under the `HiveMind` external verdict label.

---

## 5. Published Split & Pre-Registration (`NBI-1`, 2026-12-17)

- **Published 168-task split registry**: [`protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md`](../protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md) (`85 train`, `42 validation`, `41 test_ext`, proof bodies stripped, `21` `TopoStability` duplicates collapsed to `TopoStability_v3.lean`, sealed `tasks_sha256 = a6331eff9e1cf535cda9cb5cb60fc908346b6128dee71a6653d880614de6c0c2`).
- **Pre-registration**: [`protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md`](../protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md) (primary `test_ext` `n = 41`, paired `jepa-leanlm-7b:v3` vs `baseline_trivial`, in-file proof splicing + positive/negative controls, exact one-sided McNemar `p < 0.05` & `b - c >= 5`).
- **Companion `HiveMind` runner**: `scripts/run_jepa_leanlm_oncology_bench.py` + `artifacts/experiments/CPU_jepa_leanlm_oncology_bench_queue.json` + `artifacts/experiments/oncology_leanlm_bench_tasks_168.jsonl` (`0 MiB` GPU VRAM, `CUDA_VISIBLE_DEVICES=""`).
