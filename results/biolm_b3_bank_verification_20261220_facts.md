# Verification Facts — JEPA-BioLM B3 Expanded Bio-Algorithms Bank (2026-12-20)

*Generated deterministically by `sim/biolm_b3_bio_algorithms_bank.py`. **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. Firewall F1: JEPA-BioLM is a bioinformatics code model (`Plane C`), never a biological predictor.*

Overall status is **PASS** (`36/36` reference implementations PASS and `36/36` subtle semantic negatives FAIL in isolated `python3 -I -B` subprocesses, `0` contamination hits, `0` empty prompts, `0` surface-shortcut leaks across all splits).

## 1. B3 Standalone Bank (36 New Algorithm Clusters)

| Metric | Value | Gate |
|---|---:|---|
| `schema` | `hivemind.jepa_x.biolm_b3_tasks.v1` | Locked |
| `tasks_sha256` | `2f0c33d3488329ab6e4502a934e2e4c95438b996963862a7aa471816b1cc06ee` | Deterministic SHA-256 |
| Total B3 clusters (`train / validation / test_ext`) | `36` (`12 / 12 / 12`) | `>= 12` val & `>= 12` test_ext |
| Domains (`biology / epigenetics / genetics / oncology`) | `9 / 9 / 9 / 9` | Balanced 4-pillar coverage |
| Isolated oracle (`ref PASS / wrong FAIL`) | `36/36` / `36/36` | `100%` pass / `100%` reject |
| Contamination (`d3e0aeb` / historical BioLM) | `0` / `0` | Strict `0` (measured) |
| Max historical similarity (`difflib`) | `0.4699` | `< 0.85` |
| Max cross-split 5-gram Jaccard | `0.4323` | `< 0.85` |
| Min prompt length / empty prompts | `377` chars / `0` | `>= 150` chars, `0` empty |
| Base-36 pooled `chosen_longer_pct` | `55.56%` | `[40.0%, 60.0%]` (fixes `75%` bias) |
| Base-36 per-split `chosen_longer_pct` (`train / val / test_ext`) | `50.00% / 58.33% / 58.33%` | `[40.0%, 60.0%]` each |
| Base-36 pooled length AUROC (`char / line / token`) | `0.5104 / 0.4907 / 0.5262` | `abs(AUROC - 0.50) <= 0.05` |
| Multi-candidate oracle pool (`total / pos / neg`) | `216` (`108 / 108`) | All isolated-oracle verified |
| Multi-candidate DPO pairs (`n` / pooled `chosen_longer_pct`) | `108` / `47.22%` | `[40.0%, 60.0%]` |
| Multi-candidate DPO per-split `chosen_longer_pct` (`train / val / test_ext`) | `47.22% / 47.22% / 47.22%` | `[40.0%, 60.0%]` each |
| Multi-candidate DPO pooled length AUROC (`char / line / token`) | `0.5025 / 0.4943 / 0.5129` | `abs(AUROC - 0.50) <= 0.05` |
| Surface shortcut probe (`arrow / docstring / _v` AUROC; leak words) | `0.5000 / 0.5000 / 0.5000`; `0` hits | `abs(AUROC - 0.50) <= 0.05`, `0` hits |

## 2. Combined B2 (36) + B3 (36) Unified Bank (72 Clusters)

| Metric | Value | Gate |
|---|---:|---|
| Combined clusters (`train / validation / test_ext`) | `72` (`24 / 24 / 24`) | `8x` expansion vs `3` historical Bio val groups |
| Combined `tasks_sha256` | `d3bcb2d234ee2df8f2f2192a4b9da7ba2fc9d29aa512921a2056e28173c57ae2` | Deterministic SHA-256 |
| B2/B3 overlap (`task_id` / `function`) | `0` / `0` | Strict `0` |
| Combined contamination (`d3e0aeb` / historical BioLM / max 5-gram Jaccard) | `0` / `0` / `0.4323` | `0 / 0 / < 0.85` |
| Combined Base-72 `chosen_longer_pct` | `55.56%` | Informational |
| Combined multi-candidate pool (`total / pos / neg`) | `424` (`212 / 212`) | All isolated-oracle verified |
| Combined candidates by split (`train / val / test_ext`) | `138 / 142 / 144` | Strict split isolation |
| Combined DPO pairs (`n` / pooled `chosen_longer_pct`) | `212` / `46.70%` | `[40.0%, 60.0%]` |
| Combined DPO per-split `chosen_longer_pct` (`train / val / test_ext`) | `46.38% / 49.30% / 44.44%` | `[40.0%, 60.0%]` each |
| Combined DPO length AUROC (`char / line / token`) | `0.5046 / 0.5004 / 0.5093` | `abs(AUROC - 0.50) <= 0.05` |
| Combined surface shortcut probe (`arrow / docstring / _v` AUROC; leak words) | `0.5000 / 0.5000 / 0.5047`; `0` hits | `abs(AUROC - 0.50) <= 0.05`, `0` hits |
| Combined min prompt chars / empty prompts | `219` / `0` | `0` empty prompts |

## 3. Lean 4 Formalization Counterpart (`lean/BioAlgorithms.lean`)

- Companion module `lean/BioAlgorithms.lean` formalizes **33 public theorems** (and **17 scalar definitions**) across all four pillars (HWE & Wahlund deficit, Wright $F_{ST}$, LD $r^2$, JC69 domain, Kaplan-Meier step monotonicity, Clonal CCF, Bliss drug synergy, Methylation Beta-value, CpG O/E, Dodd 2007 chromatin simplex, F1 <= arithmetic mean, Phipson-Smyth floor, Cochran $I^2$).
- **Honest toolchain disclosure**: `lean` / `lake` / `elan` is NOT installed on this CPU VM; `lean/BioAlgorithms.lean` is statically audited (`0` forbidden tokens, `0` impact on frozen 2026-12-17 168-task held-out SHA-256) and awaits `lake env lean` + `sim/lean_gate_file.py` verification on the Lean host.
