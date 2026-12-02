Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, execution record, provenance, and opposing findings for Stream D8 (`results/ext_d8_autonomous_goal_loop_and_r2.md` and `results/ext_d8_alphaevolve_r2_results.json`).
Research infrastructure and hypothesis generation only (`layers/POLICY.md`). Zero NHANES, SEER, or clinical outcome data touched.

# Hand-Back Facts: Stream D8 (Autonomous Goal & Loop + AlphaEvolve Round 2 Execution)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D8 is `blind: no` (workflow specification + 100% synthetic AlphaEvolve Round 2 computation). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `program/LOOP-LAYERS.md` and `program/LOOP-GT7.md` (existing SocrateAI autonomous loop conventions)
2. `program/PARALLEL-SESSION-PROTOCOL.md` and `sim/ext_pr_check.py` (parallel-session boundaries & PR gate)
3. `layers/POLICY.md` and `layers/unit_validation/GATE.md`

Zero existing repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d8_autonomous_goal_loop_and_r2.md` — `GOAL-D-AUTONOMOUS` + `LOOP-D-EVOLVE` workflow specification, live MCP/API capability matrix, Round 2 repair & 6-family event-floor sweep tables, and SHA-256-verified runner code (`0a30b96f979dc6f71378f6ae517224a8fad58d834d08a8651f46c35070fbe5b2`).
- `results/ext_d8_alphaevolve_r2_results.json` — Exact machine-readable Round 2 repair checks and 24-point event-floor sweep (`6` families × `4` event tiers, `[V]`).
- `results/ext_d8_autonomous_goal_loop_facts.md` — This hand-back document.

## Search record
Local synthetic verification executed on `2026-12-02` in isolated scratch Python 3.12.13 (`numpy 2.5.5`, `scipy 1.18.1`; zero external API calls, zero `BLOCKED_ACCESS`; `[V]` freshly computed):

| Date | Step | Target | Outcome (`[V]`) |
|---|---|---|---|
| 2026-12-02 | Round 2 `F2v2_ExcessWashout` repair check | Gates `E0`, `E2` (hazard bracket), `E4` | `E0=PASS`, `E2=PASS` (`neg_share=0`, `min_above_never=+0.1799`, `max_below_curr=-0.1032`), `E4=PASS`. |
| 2026-12-02 | Round 2 `F4_PairedMethPolycomb` check | Gates `E0`, `E2`, `E4` | `E0=PASS`, `E2=PASS`, `E4=PASS`. |
| 2026-12-02 | 6-family × 4-tier Event-Floor Sweep (`180, 500, 1200, 3000` events) | Asimov expected `LR`, `FIM` conditioning, 1D profile flatness (`13`-point grid) | `ROUND 2 SELFTEST PASS` (`rc = 0`); full JSON saved (`d8_alphaevolve_r2_results.json`). |
| 2026-12-02 | Mechanical form & ledger gates | `sim/ext_pr_check.check()` and `sim/check_ledger.py` | `0` form failures (`FORM OK`); `VERDICT: ACCEPTED`. |

## Opposite findings
Critical caveats and negative results surfaced by AlphaEvolve Round 2 itself:
1. **Even after repairing `F2` onto the mathematically valid excess-hazard form (`F2v2_ExcessWashout`), pooled all-cancer cohorts remain severely underpowered:** At `180` events `approx_p0_power = 0.138` (`flat = 1.00`), and even at `3,000` events `profile_flat_frac = 0.692` (`fim_cond = 17,190`), confirming that post-cessation decay shape (`S5`) CANNOT be resolved on pooled all-cancer mortality and strictly requires large **site-specific lung cohorts (`S2`)** where smoking relative risks are ~10× larger.
2. **Asimov expected-LR power is an optimistic upper bound:** The non-central chi-squared approximation assumes zero unmeasured confounding, exact parametric specification, and no finite-sample optimization failures; true Rule P0 Monte Carlo power (`protocol/POWER-PREFLIGHT.md`) on real cohort covariates will typically be lower, so these event floors represent **hard lower bounds** (if a family fails here, do NOT spend real data on it).
3. **`F4_AgeOnlyPolycomb` fails identifiability even at `3,000` events:** Confirming D3, chronological age-driven Polycomb saturation on `r` cannot be separated from `g` at any realistic mortality cohort size without per-person methylation assays.
4. **Autonomy governance boundary:** `LOOP-D-EVOLVE` deliberately prohibits bypassing owner gates, modifying `main`, editing frozen rules, or running confirmatory outcome reads; autonomous execution is strictly bounded to Phase I–III exploration, live `[V]` retrieval, cross-validation, and synthetic `E0`–`E4` falsification.

## Exploratory
Not requested, exploratory (cannot change any frozen rule):
- **Recommended adoption path for Claude Code main session:** Add `program/LOOP-D-EVOLVE.md` (mirroring `program/LOOP-LAYERS.md`) and adopt the `ext/D3` + `ext/D8` `E0`–`E4` sandbox under `tools/evo_sandbox/` as a mandatory pre-P0 filter before drafting any new `protocol/PREREG-*.md`.
