# Lessons Learned (`LL.md`) Taxonomy, Entry Template & Wave-Update Standard

## Canonical `LL-N` Entry Format (English Only)

Every new lesson appended to `LL.md` MUST follow this structure:

```markdown
## LL-<N>. <Short, imperative rule headline>

**What happened (<YYYY-MM-DD>, <Wave / PR / Context>).** Concrete factual account with exact recomputable numbers or failure mechanism. Never speculate about intent.

**Rule.** Actionable, testable imperative stated so an automated checker or fresh agent can verify compliance without reading prior history.

**Verification.** Exact command, assertion, or critic lens that catches violations before merge.

**Transferable to.** `Universal (all ML/software projects)` | `Empirical ML & statistics` | `Autonomous multi-agent workflows` | `Formal verification` | `Cloud/GPU operations`
```

---

## 6 Cross-Project Lesson Domains

| Domain | Typical Failure Mode | Matching Portable Skill |
| :--- | :--- | :--- |
| **1. Baselines & Anti-Illusion Statistics** | Testing against shuffled labels instead of plain baselines (`10-1`), circular selection (`10-2`), noise-diluted permutations (`11-3`), circular targets (`03-2`), hidden transductive batch alignment (`03-1`) | `methodological-rigor-and-baselines` |
| **2. Decoy / Random Feature Controls** | Crediting a named feature set when matched random sets reproduce >= 50 % of the gain (`LL-16`, `10-4`, `#335`, `11-4`) | `methodological-rigor-and-baselines` |
| **3. Calibration & Conformal Envelopes** | Comparing conformal widths across mismatched coverages (`24-4`), non-monotone ratio denominators, ignoring domain-shift coverage collapse | `methodological-rigor-and-baselines`, `neurosymbolic-ml-rigor` |
| **4. Reproducibility & Prose-Payload Parity** | Hard-coded prose diverging from JSON/tables (`11-1`, `24-2`), uncheckpointed long runs (`LL-7`, `LL-18`), memory OOM from full copies (`LL-22`) | `closed-loop-peer-review`, `lessons-learned-curator` |
| **5. Independent Adversarial Review** | Confirmation bias in full-context builder ("Elephant"), overclaimed names (`17-1`), unread JSON diagnostics (`13-21`), confusing proposals with registrations (`11-2`) | `elephant-goldfish-critic`, `closed-loop-peer-review` |
| **6. Skill & CI Hygiene** | Broken relative links, hardcoded host paths, unlinted skills, missing regression fixtures | `organon-ci-eval-harness`, `lessons-learned-curator` |

---

## Wave Evolution Ledger Schema (Append-Only Tail of `LL.md`)

Maintain a compact table at the end of `LL.md` updated at every wave:

```markdown
## Wave Evolution Ledger

| Wave | Date (UTC) | Packages / Scope | New LL Entries | Skills Updated | Portability Check |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Wave 63 | 2026-12-10 | D238-D241 (`REV-2026-12-10-03`) | LL-23..LL-36 | All 9 skills + Portable Kit | `PASS (0 err, 0 warn)` |
```

---

## Anti-Bloat Discipline

- Keep `LL.md` scannable: each `LL-N` entry should stay within 6–12 lines.
- If a lesson repeats an existing rule without adding a new mechanism, **do not mint a duplicate `LL-N` number**; instead add a one-line verification receipt to the Wave Evolution Ledger citing the existing `LL-k`.
- Preserve `LL-1..LL-k` verbatim when updating `LL.md` so historical cross-references (`LL-7`, `LL-16`, `LL-22`, etc.) never break across repositories or papers.
