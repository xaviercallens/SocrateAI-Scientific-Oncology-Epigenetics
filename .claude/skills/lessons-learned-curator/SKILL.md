---
name: lessons-learned-curator
description: >-
  Maintain a living English Lessons Learned register (LL.md), distill empirical
  and operational failure modes after every wave or review round, propagate new
  rules into agent skills, and export portable skills across repositories and
  agents (Antigravity, Claude Code, Codex, Gemini CLI, Cursor).
---

# Lessons Learned Curator & Cross-Agent Skill Portability

A living engineering and scientific memory workflow. Every wave, experiment, or external peer-review round yields hard-won failure modes that disappear if left in chat logs or closed PRs. This skill captures each failure mode once in **`LL.md`**, updates the affected skills, verifies strict portability, and syncs a clean transfer bundle usable across **any project or AI coding agent**.

> **Core Principle:** A lesson is not learned when it is written in a conversation; it is learned only when it is logged in `LL.md`, encoded into an executable check or skill rule, and verified to pass without project-specific lock-in.

---

## When to Invoke

- **At the end of EVERY autonomous wave or research sprint** (mandatory wave-close hook).
- **After any external peer-review round (`FEEDBACK-REV-*`)** that adds a new rule or uncovers a defect.
- **After a Goldfish Critic (`NEEDS_FIX`) or Red-Team audit** catches a recurring `[CRITICAL]` defect before push.
- **When bootstrapping a new project or onboarding a new agent** (Antigravity, Claude Code, Codex, Gemini CLI, Cursor) with proven skills and `LL.md`.

---

## Mandatory 5-Step Wave-Close Update Protocol

Run this sequence at the close of every wave (or whenever new lessons emerge):

1. **Harvest Verified Lessons:**
   - Extract concrete failure modes and validated practices from the wave's review feedback, Goldfish Critic findings, and empirical falsifications.
   - Ignore speculation or unverified opinions; every `LL-N` entry must cite a real event (`What happened`), an actionable imperative (`Rule`), a mechanical check (`Verification`), and its portability scope (`Transferable to`).
2. **Append to `LL.md` (Strictly Sequential, English Only):**
   - Never renumber or silently alter historical `LL-1..LL-k` entries (append-only discipline; if an earlier rule is superseded, add a new `LL-N` entry noting the update).
   - Follow [LL Taxonomy & Entry Template](./references/ll-taxonomy-and-template.md).
   - Append one concise row to the **Wave Evolution Ledger** at the bottom of `LL.md` (`Wave | Date | Packages/Scope | New LL IDs | Skills Updated`).
3. **Propagate Into Affected Skills:**
   - Update the matching domain or workflow `SKILL.md` / `references/*.md` files so agents apply the lesson *before* executing, not after failing.
   - Keep every `SKILL.md` concise (`< 24 KB`), using `references/` for deep checklists (progressive disclosure).
4. **Audit `LL.md` & Lint Strict Portability:**
   ```bash
   python3 -P ./scripts/ll_skills_sync.py --selftest
   python3 -P ./scripts/ll_skills_sync.py --audit-ll /path/to/LL.md
   python3 -P /path/to/organon_ci.py --lint-skills /path/to/skills --strict-portable
   ```
   Confirm `0` errors, `0` broken relative links, `0` secrets, and `0` host-specific paths (absolute user-home or local mount directories).
5. **Sync Portable Transfer Bundle (Cross-Project & Cross-Agent):**
   ```bash
   python3 -P ./scripts/ll_skills_sync.py \
     --export-to /path/to/portable-agent-skills-kit \
     --skills-src /path/to/skills \
     --ll-file /path/to/LL.md \
     --agents antigravity,claude,codex,cursor
   ```
   When updating a tracked repository with a protected `main` branch, commit `LL.md` and synced `.agents/skills/` / `.claude/skills/` strictly on a dedicated documentation branch (e.g., `docs/ll-and-skills-wave<N>`) for Owner Review — never pollute experimental `ext/D##` data branches or push directly to `main`.

---

## Transferring Skills & `LL.md` to Any Other Project or Agent

Every exported bundle contains a zero-dependency installer (`install_to_project.py`) supporting:
- **Antigravity / Gemini CLI:** workspace `.agents/skills/` + `.agents/skills.json` + `GEMINI.md`, or global `~/.gemini/config/skills/`.
- **Claude Code:** workspace `.claude/skills/` or global `~/.claude/skills/`.
- **OpenAI Codex / OpenSkills / Cursor / Windsurf:** workspace `.agents/skills/` + `AGENTS.md`.

Example transfer to a brand-new repository:
```bash
python3 /path/to/portable-agent-skills-kit/install_to_project.py \
  --dest /path/to/new-project \
  --agents antigravity,claude,codex \
  --only lessons-learned-curator,methodological-rigor-and-baselines,elephant-goldfish-critic \
  --include-ll
```

Or install globally for all projects on a workstation:
```bash
python3 /path/to/portable-agent-skills-kit/install_to_project.py \
  --global-agents antigravity,claude
```

---

## Portability Rules (Zero Lock-In)

1. **No host or username paths** anywhere in `SKILL.md`, `references/`, `scripts/`, or `LL.md`. Use relative paths (`./scripts/...`, `./references/...`) or generic placeholders (`/path/to/repo`).
2. **Separate universal from domain-specific skills:** Put universal scientific, statistical, and engineering rules into project-agnostic skills (`methodological-rigor-and-baselines`, `lessons-learned-curator`, `elephant-goldfish-critic`), and keep repo-specific conventions isolated in dedicated track skills.
3. **Zero external Python dependencies** in skill utility scripts (`scripts/*.py` must run under stock `python3 -P` stdlib).
4. **Always include `--selftest`** on every helper script so any receiving project can verify integrity in `< 1` second.
5. **Distill both reviewer rounds AND Goldfish catches (`LL-37`..`LL-39`):** Harvest lessons from both external `FEEDBACK-REV-*` rounds and pre-push Goldfish counterfactual/provenance/script audits so every wave hardens both `LL.md` and the portable skills kit.
