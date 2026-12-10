---
name: elephant-goldfish-critic
description: >-
  Run a zero-context independent critic ("Goldfish") against a full-context
  builder's ("Elephant") draft or ext/D## package before pushing. Inspired by
  google/elephant-goldfish-model, isolates the reviewer from the builder's
  conversation history to catch confirmation bias, 17-1 naming overclaims,
  unread diagnostics, and weak comparators before external review.
---

# Elephant–Goldfish Independent Critic Protocol

Adapted from **Google's Elephant–Goldfish Model (`google/elephant-goldfish-model`)** for Organon Biosymbolicum scientific computing, neuro-symbolic ML, and Lean 4 formalization.

> **Core Principle:** *"Design with an elephant. Review with a goldfish."*
> The **Elephant** (builder session) holds full project history and produces the deliverable. The **Goldfish** (fresh read-only critic subagent) receives **ZERO prior conversation context** — ONLY the committed files (`_facts.md`, `.json`, `_summary.psv`) and `origin/main` — and hunts for unstated assumptions, overclaims, and mathematical/statistical blind spots BEFORE `git push`.

---

## When to Invoke

Run a Goldfish pass **before pushing**:
- Any new `ext/D##` wave containing a new benchmark, new dataset, new conformal method, or new Lean 4 module.
- Any major architectural, skill, or CI/CD proposal branch (`contrib/*`).
- Any package contesting a reviewer instruction (`Feedback read:` counter-measurement).

---

## The 4 Orthogonal Goldfish Lenses

| Lens | What the Goldfish Reads | What the Goldfish Attacks |
|---|---|---|
| **1. Statistical Skeptic** | Raw `.json`, `.psv`, embedded Python script | Wrong exchangeability unit (`13-16`), unsplit selection-and-test circularity (`10-2`), noise-diluted permutation nulls (`11-3`), plain-baseline-as-null omissions (`10-1`), unnamed transductive batch alignment (`03-1`), circular/part-whole targets (`03-2`), `#335`/`11-4` matched random-panel shares near `>= 50%`, non-monotone conformal `matched_width / matched_width(C0)` ratios (`24-4`), target-feature scaling leakage (`11-5`), missing complement/worst cell (`15-2`), Kish `ESS` collapse, missing API scope parameters (`15-3`). |
| **2. Prose-vs-Payload Auditor** | `_facts.md` vs raw `.json` / `.psv` | Paragraph 1 (`<= 2` sentences, `<= 45` words) mismatch vs JSON or quoting a single-arm gain as a two-arm `A - B` contrast (`11-1`), literature recoveries not labeled `"recovers"` (`03-3`), unpromoted protocol proposals treated as registrations (`11-2`), any hard-coded qualitative word not derived from JSON, any negative diagnostic stored in JSON but omitted from prose (`13-21`), any moving comparator (`13-1`). |
| **3. Formal Naming & Mathlib Critic** | Embedded `.lean` source + `_facts.md` H1 title + manifest | **Instruction `17-1`:** theorem names or H1 title claiming matrices, eigenvalues, subspaces, or cohomology when code uses `Finset` sums over `ℝ`; Mathlib statement duplication (`13-12`); theorem-vs-definition conflation (`15-4`); `v4.34.1` compatibility; missing `origin/main` reconstruction sentence (`15-5`). |
| **4. Scope & Hygiene Gatekeeper** | `git diff --name-only origin/main...<branch>` | Anything outside `results/ext_d<NN>_*`, non-3 file count, binary artifacts (`16-5`), off-`main` paths in `## Files opened` (`10-1`), forbidden words, identity/host-path leaks. |

---

## Execution Workflow (3 Steps)

1. **Freeze Elephant Draft Locally:** Commit the branch locally in an isolated worktree (do NOT push yet) and confirm `organon_ci.py --audit-branch <branch>` passes mechanically.
2. **Spawn Zero-Context Goldfish Subagent:** Launch a read-only `research` subagent using the exact prompt in [Goldfish Prompt Template](./resources/goldfish_prompt_template.md). Pass ONLY the branch name, `origin/main` SHA, and the 3 file paths — **never** explain what you "intended" to prove or justify your design choices!
3. **Act on Every Goldfish Finding (Synthesizer Rule):**
   - For every concrete finding backed by a recomputed number or code line: fix it in the worktree, re-run the script / Lean build, re-run `organon_ci.py --audit-branch <branch>`, and only THEN execute the atomic wave push.
   - If a Goldfish finding is a false positive, verify why by recomputation (Rule `14-2`) before dismissing it.
