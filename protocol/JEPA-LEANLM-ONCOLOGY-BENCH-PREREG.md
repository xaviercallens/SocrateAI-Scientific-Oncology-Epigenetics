# Pre-Registration (NBI-1): First `JEPA-LeanLM` CPU Benchmark on Deduplicated Oncology Lean 4 Theorems (2026-12-17)

*Written 2026-12-17 by a language model (Antigravity / Gemini). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Committed **before** any `JEPA-LeanLM` run on this repository's Lean 4 files. **Research only** — `JEPA-LeanLM` is a Lean 4 tactic proposer, NOT a biological predictor and NOT a proof verifier (NBI rule `F2`).*

---

## 1. Research Question

On strictly held-out, deduplicated, statement-locked Lean 4 theorems from `xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics` (`lean/`, `n = 41` `test_ext` statements excluding auto-generated `VerdictArithmetic.lean`), does the CPU-only `jepa-leanlm-7b:v3` (`7.6B Q4_K_M`, `0 MiB` VRAM) solve strictly more theorems under **real external `lake env lean` kernel verification (`0 sorry`, standard axioms only)** than a deterministic model-free tactic cascade (`baseline_trivial`)?

---

## 2. Frozen Dataset, Deduplication & Split Isolation (NBI Rule `F6`)

- **Published split registry**: [`protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md`](JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md)
- **Generator**: `python3 -I -B sim/jepa_leanlm_bridge.py --export-tasks --split-seed 20261217`
- **Sealed `tasks_sha256`**: `a6331eff9e1cf535cda9cb5cb60fc908346b6128dee71a6653d880614de6c0c2`
- **Counts**: `168` unique non-`VerdictArithmetic` statements (`85 train`, `42 validation`, **`41 test_ext`**). All `21` identical `TopoStability` / `TopoStability_v2` statements are collapsed onto `lean/TopoStability_v3.lean` so zero copies cross splits.
- **Primary evaluation set (read once)**: `test_ext` (`n = 41`: `10 compat_v4341`, `8 dual_network`, `11 epigenetic_switch`, `3 geometry_ricci_hodge`, `4 oncodsl`, `5 topo_stability`).
- **Secondary bare-Lean subset (descriptive / fallback when Mathlib is unavailable)**: `oncodsl` (`4` `test_ext` theorems in Core Lean 4 with zero Mathlib imports — reported descriptively only, never substituted for the primary `n = 41` verdict!).
- **Seen-status disclosure**: `lean/` files are public in this repository and predate 2026-12-17; therefore `seen_status = unseen_by_us_public` (cannot exclude future pretraining crawls, though `jepa-leanlm-7b:v3` weights were published 2026-12-14 before this benchmark).

---

## 3. Experimental Arms (All CPU-Only, `0 MiB` VRAM)

Executed by `xaviercallens/HiveMind` `scripts/run_jepa_leanlm_oncology_bench.py` with `CUDA_VISIBLE_DEVICES=""` and loopback-only Ollama (`127.0.0.1:11434`, `raw: true`, `num_gpu: 0`, `temperature: 0.05`, `num_ctx: 2048`, `num_predict: 128`, `stop: ["```", "\n\ntheorem ", "\n\nlemma ", "\n#"]`, per-theorem Lean compile timeout `60 s`):

| Arm ID | Type | Model / Rule | Purpose |
|---|---|---|---|
| `baseline_trivial` | Model-free baseline | Sequential deterministic try of `rfl`, `simp`, `norm_num`, `ring`, `linarith`, `omega`, `exact h`, `assumption`, `decide`, `positivity` | Mandatory model-free rival (one-line trivial tactics) |
| `jepa-leanlm:v3` | Neural proposer (`1.54B Q8_0`) | Turn-1 raw tactic completion | Smaller CPU specialist (scaling comparison) |
| `jepa-leanlm-7b:v3` | Neural proposer (`7.6B Q4_K_M`) | Turn-1 raw tactic completion | Primary tested arm |

---

## 4. Compilation Protocol & Mandatory Positive/Negative Controls

1. **In-file proof splicing (prevents false `0/41` from missing file definitions):** For each theorem, take a fresh copy of its own source `.lean` file, locate the exact `theorem` by normalized `statement_sha256` (**statement-lock**), replace **only** its proof body (keeping all preceding `import`, `namespace`, `def`, `structure`, and helper lemmas intact), and insert `#print axioms <name>` immediately after the theorem inside the same open namespace.
2. **Tri-Axial static audit (before compilation):** Reject any candidate containing `sorry`, `sorryAx`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, vacuous `: True` conclusion, placeholder comments (`your code here`, `todo`, `fixme`, `placeholder`), or a statement-lock mismatch.
3. **External Lean 4 kernel (`lake env lean`):** Run inside a Mathlib project matching `leanprover/lean4:v4.34.1` (or `v4.34.0-rc2`, exact toolchain recorded in the receipt). Require exit code `0` and parsed `#print axioms` ⊆ `{propext, Classical.choice, Quot.sound}` (zero `sorryAx`).
4. **Positive control (reference proofs):** Compile the **original** repository proof of every `test_ext` theorem first under the exact same splice harness. Require **`ref_compiled / 41 >= 0.80`** (`>= 33/41`). If `< 0.80` (or if `lake`/`lean` is absent), the primary run is **`INCONCLUSIVE`** (environment/toolchain failure — **never** scored as a model `FAIL` or `PASS`!).
5. **Negative controls (must all be rejected `100%`):** Splicing `sorry`, `admit`, `native_decide`, and a tampered theorem statement must each yield `rejected = true`. If any negative control passes, abort and record **`INCONCLUSIVE`**.

---

## 5. Pre-Locked Verdict Table (Includes Refuting Row)

Let `b` = number of `test_ext` theorems solved by `jepa-leanlm-7b:v3` **and not** by `baseline_trivial` (among positive-control-valid theorems); `c` = solved by `baseline_trivial` **and not** by `jepa-leanlm-7b:v3`. Let `p_mcnemar` be the exact one-sided binomial McNemar p-value for `P(Binomial(b + c, 0.5) >= b)`.

| Verdict | Exact Condition | Action |
|---|---|---|
| **`INCONCLUSIVE`** | `lake`/`lean` absent, negative control fails, `ref_compiled_rate < 0.80`, or `is_cpu_fallback == true` | Do not count as model pass or fail; fix toolchain and log honestly. |
| **`PASS`** (`L1` confirmed) | All controls pass (`ref_compiled_rate >= 0.80`), `sorry_count == 0`, `axiom_violations == 0`, `b - c >= 5` (`>= +12.2 pp`, minimum `b = 5, c = 0` for `p = 0.03125`), **and** `p_mcnemar < 0.05` | Log external `PASS` in `AureliaDB`; keep `JEPA-LeanLM` strictly as an oracle-gated Turn-1 drafter (`F2`). |
| **`FAIL` / `NOT_MET`** *(refuting row, `L3`)* | Controls pass, **and** (`b - c < 5` **or** `p_mcnemar >= 0.05` **or** `sorry_count > 0` **or** `axiom_violations > 0`) | Log external `NOT_MET` in `AureliaDB`; do not promote; inspect failure modes before any `NBI-2` run. |

**Secondary (descriptive, non-gating):**
- `L2`: `jepa-leanlm-7b:v3` vs `jepa-leanlm:v3` paired `(b, c)` and exact McNemar `p`.
- `L_family`: per-family breakdown (`compat_v4341`, `dual_network`, `epigenetic_switch`, `geometry_ricci_hodge`, `oncodsl`, `topo_stability`).
- `L_core`: bare-Lean `oncodsl` (`n = 4`) count.

---

## 6. Return Receipt & Ingestion

Upon completion on CPU, ingest the sealed JSON receipt back into this repository (both `PASS` and `NOT_MET`/`INCONCLUSIVE` equally):

```bash
python3 -I -B sim/jepa_leanlm_bridge.py --ingest-receipt \
  --receipt E_JEPA_LEANLM_ONCOLOGY_YYYY-MM-DD.json \
  --hivemind-commit <sha> \
  --out-facts results/jepa_leanlm_oncology_YYYYMMDD_facts.md
uv run --project aureliadb lia --data-dir aureliadb/data ingest-results --repo .
uv run --project aureliadb lia --data-dir aureliadb/data export-parquet
```
