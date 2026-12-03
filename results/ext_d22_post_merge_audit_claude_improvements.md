Written 2026-12-02 by Antigravity parallel session (feedback loop after Claude Code merges #15/#16/#18/#27-#31); not human-checked.
Rule commit seen: 07ab535d4836b58a503e0c8769bbe47d49e686ec

# Post-Merge Audit of Claude Code PRs (`07ab535`) & Concrete Improvements Returned to Claude Code (`ext/D22`)

> **Status update 2026-12-03 (reviewer, Claude Sonnet 5.5; see 'Corrections after review' in the facts file):** this audit is a snapshot of `origin/main` at `07ab535` and is partly stale. PRs `#32`-`#37` are now MERGED (`1b5dc57`, `95caba2`, `71e8b37`, `b811733`, `1764d3a`, `0e01a9d`); the only open PR is `#1`; `origin/main` is at `0e01a9d`. The two patches below are PROPOSALS for the owner; they touch owner-gated files (`.agents/`) and nothing here applies them. Lean compile results and the `15/15` triage were produced by the writer's tooling; where the reviewer re-ran an independent check it is stated in the facts file.

> **Scope:** Research infrastructure, configuration hygiene and pre-merge triage written against `origin/main` @ `07ab535` (writer-reported: `sim/check_ledger.py` `ACCEPTED`, `layers/core/validate.py` `ACCEPTED`; not re-run by the reviewer). Zero modifications to `main`, zero NHANES outcome access, zero clinical/treatment advice.

---

## 1. Two proposed owner patches for the merged PRs `#15` & `#16` (proposals only; `git apply --check` re-run by reviewer on `origin/main` @ `0e01a9d`: both pass, nothing applied)

### Patch 1 — Sync `.agents/skills.json` after PR `#16` (`e29b51c`)
**Finding:** PR `#16` merged 3 MIT-licensed K-Dense skills (`pacsomatic`, `scikit-survival`, `statistical-power`) into `.claude/skills/`, but `.agents/skills.json` still lists `"complementary-mit-scientific-skills"` under `"optional_skills"` as `"separate_owner_review_pr"`.

```diff
diff --git a/.agents/skills.json b/.agents/skills.json
index 2abf670..53d7847 100644
--- a/.agents/skills.json
+++ b/.agents/skills.json
@@ -28,6 +28,24 @@
       "path": ".claude/skills/resume-lost-session/SKILL.md",
       "status": "active_on_main",
       "description": "Repository state recovery runbook after an interrupted session."
+    },
+    {
+      "name": "pacsomatic",
+      "path": ".claude/skills/pacsomatic/SKILL.md",
+      "status": "active_on_main",
+      "description": "MIT K-Dense skill (PR #16): nf-core/pacsomatic matched tumor-normal PacBio HiFi workflow retaining native MM/ML 5mC methylation tags."
+    },
+    {
+      "name": "scikit-survival",
+      "path": ".claude/skills/scikit-survival/SKILL.md",
+      "status": "active_on_main",
+      "description": "MIT K-Dense skill (PR #16): leakage-safe right-censored & nonparametric competing-risk survival modeling (no Fine-Gray overclaim)."
+    },
+    {
+      "name": "statistical-power",
+      "path": ".claude/skills/statistical-power/SKILL.md",
+      "status": "active_on_main",
+      "description": "MIT K-Dense skill (PR #16): a priori analytical & Monte Carlo power analysis (subordinate to local p0-preflight under Rule P0)."
     }
   ],
   "optional_skills": [
@@ -36,12 +54,6 @@
       "expected_path": ".claude/skills/ontology-grounding/SKILL.md",
       "status": "pending_pr_1",
       "note": "Proposed in PR #1 (ext/p4-ontology-mcp-skills); automatically discovered under .claude/skills once merged."
-    },
-    {
-      "name": "complementary-mit-scientific-skills",
-      "expected_path": ".claude/skills/",
-      "status": "separate_owner_review_pr",
-      "note": "Optional MIT-licensed scientific skills are isolated in a separate Owner-Review PR and automatically discovered if merged into .claude/skills."
     }
   ]
 }
```

### Patch 2 — Add Empirically Verified MCP Guardrails to `.agents/plugins/socrateai-biomed-mcp/rules/AGENTS.md` (PR `#15`, `dad0428`)
**Finding:** Merged PR `#29` (`D6`), PR `#31` (`D16`), PR `#32` (`D4`) and PR `#36` (`D11`) (the last two were still open when the writer wrote this, merged since) reported 3 quantitative MCP traps that are not yet encoded in `rules/AGENTS.md`: IntAct `broad` isoform inflation (`KRAS` `2.06x`, `EED` `1.34x`), AFDB monomer conditional-folding hallucination (`VHL` `13.1%` vs DisProt `100.0%`), and Open Targets DepMap pan-essential viability confounders (`MYC`, `GAPDH`, `DNMT1`, `UHRF1`) + `pLI` `0/12` germline TSG blind spot.

```diff
diff --git a/.agents/plugins/socrateai-biomed-mcp/rules/AGENTS.md b/.agents/plugins/socrateai-biomed-mcp/rules/AGENTS.md
index 7e9a36c..f5cd74f 100644
--- a/.agents/plugins/socrateai-biomed-mcp/rules/AGENTS.md
+++ b/.agents/plugins/socrateai-biomed-mcp/rules/AGENTS.md
@@ -11,3 +11,7 @@ Binding repository policy: `layers/POLICY.md` and `program/PARALLEL-SESSION-PROT
 5. **No paywall, login, or anti-bot bypass (`program/PARALLEL-SESSION-PROTOCOL.md` §2.6):** Query only documented public institutional endpoints under polite rate limits and upstream Terms of Use. If any external source or supplement is paywalled, login-gated, or protected by an anti-bot challenge, stop and log it transparently as `BLOCKED_ACCESS`.
 6. **Strict NHANES P0 barrier (`program/PARALLEL-SESSION-PROTOCOL.md` §2.5):** Never access NHANES individual-level files (`/mnt/data/...`), never disturb running `sim/agegrowth_preflight.py` processes, and never tabulate NHANES mortality or cancer outcomes against any exposure prior to owner-approved registration.
 7. **Strict parallel-session and owner-gate boundaries (`program/PARALLEL-SESSION-PROTOCOL.md` §1, §5):** Sessions using this plugin never commit to `main`, never edit protected paths (`program/`, `layers/`, `lean/`, `protocol/`, `LL.md`, `sim/check_ledger.py`), never issue scientific verdicts or ledger rows, and never execute unpinned third-party local executables. Tier 2 local execution (`biomcp-cli==0.9.3`) requires explicit owner opt-in and SHA-256 verification against `CHECKSUMS.sha256` (never install the unrelated PyPI package named `biomcp`).
+8. **Empirically verified MCP query & confounder guardrails (merged PR #29 `D6`, PR #31 `D16`; open PR #32 `D4`, PR #36 `D11`):**
+   - **`embl-ebi-intact` exact-ID mandate:** Always pass `match="exact_id"` when querying canonical UniProt accessions; default `broad` matching inflates interaction counts via isoform bleed (e.g., `KRAS` `2.06x`, `103` vs `50`; `EED` `1.34x`, `196` vs `146`).
+   - **DisProt disorder cross-check:** Never treat monomer-only AlphaFold DB `pLDDT < 50` as ground truth for obligate complex proteins; cross-check against `DisProt` and `feature_disorder_overlap` (e.g., `VHL` AFDB `13.1%` vs DisProt `100.0%`).
+   - **Open Targets DepMap & germline `pLI` boundaries:** Exclude `depMapEssentiality` pan-essential viability confounders (`MYC`, `GAPDH`, `DNMT1`, `UHRF1`) from clonal-growth slope regressions, and never filter adult hereditary cancer TSGs by `gnomAD` `pLI > 0.90` (`0/12` sensitivity due to post-reproductive selection shadow).
```

> **Reviewer notes on Patch 2 (the diff above is kept byte-identical so its recorded SHA-256 still matches; the owner decides whether to edit the wording):**
> - The inserted text says "open PR #32 `D4`, PR #36 `D11`": stale, both are merged.
> - "`0/12` sensitivity due to post-reproductive selection shadow" overclaims. The merged D4 facts file (Corrections after review, 2026-12-02) reworded it to the plain count: 0 of 12 germline TSGs with `pLI > 0.90`, no judgement on sensitivity and no mechanism. Suggested neutral wording for the owner: "0 of 12 listed hereditary TSGs have `pLI > 0.90` in gnomAD v4 (D4 facts)".
> - "Never filter ... by pLI" and "Always pass exact_id" are new rules for the plugin; whether to adopt them is an owner decision, not a finding. The underlying numbers match the merged files: `KRAS` 103 vs 50 (2.06x) and `EED` 196 vs 146 (1.342x) in `ext_d11_encode_intact_exact_facts.md`; `VHL` 13.1% vs 100.0% in `ext_d6_mcp_disprot_intact_cbioportal_facts.md`.

---

## 2. Cross-integration ideas between merged skills (`#16`, `#18`) and the engines (exploratory hypotheses, not findings)

1. **`pacsomatic` (`#16`) $\times$ `F4_PairedMeth` (`#30` `D8`) & `F7b_PairedClonePanel` (`D13`):**
   - `pacsomatic/SKILL.md` explicitly preserves PacBio HiFi `MM/ML` native 5mC methylation tags alongside matched tumor-normal somatic variant calling. The skill text only says it checks that `MM/ML` modification tags are retained; that this assay would deliver the paired per-donor measurements assumed by `F4_PairedMeth`/`F7b` is the writer's hypothesis. The `158x` figure is simulated in D8 (`331,274` vs `2,098`, ratio 157.9: MATCH on main); the `500` to `30` donors figure comes from `ext/D13` (not on main, not re-checked).
2. **`statistical-power` (`#16`) + `sim/agegrowth_preflight.py` (`#18`) $\times$ `SymPy`/`Z3` (`ext/D20`):**
   - Run `ext/D20`'s SymPy symbolic Jacobian identifiability check (`< 50 ms`, writer-reported; D20 results are themselves writer-reported and not reproducible from that branch) *before* launching multi-core Monte Carlo power sweeps (`statistical-power` / `p0-preflight`), automatically pruning structurally unidentifiable families (`F4_AgeOnly`, `F7a`, `DualModel r*rho`) in milliseconds.
   - Note on PR `#18` (`sim/agegrowth_preflight.py`): per `results/ext_b3_hardening_facts.md`, once live CPU load is clear, run full `python3 -P sim/agegrowth_preflight.py --selftest` (`n = 3,000` check `(e)` and `30`-world check `(d)`) on the main host with `pandas` installed.
3. **`scikit-survival` (`#16`) $\times$ `F6_WithinStratum` (`D13`/`D15`):**
   - `scikit-survival/SKILL.md` notes built-in competing risks are nonparametric cumulative incidence (no Fine-Gray regression). Couple this with `ext/D15`'s mandatory **within-cancer-type stratification** (preventing the `APC` Simpson sign reversal `0.871 -> 1.233`) and `E27`'s non-cancer frailty guard.
4. **Apply Already-Merged `ext/B4` Patches (`PR #27`, `8444cc3`):**
   - `results/ext_b4_unitval_hardening_patches.md` is now on `main`. The files are on `main` as proposals only: `tools/planted_fault_check.py` does not exist on `main` and nothing from B4 is wired into `tools/check_all.sh`. Whether to apply the diffs or the harness is an owner decision (the 4/4 `git apply` and 8/8 results are the B4 writer's, see `ext_b4_unitval_hardening_patches_facts.md`).

---

## 3. Compatibility & pre-merge triage against `07ab535` (snapshot, partly stale)

- **`#32`-`#37` and un-PR'd branches (`D10`, `D13`-`D15`, `D17`-`D21`), writer-reported against `07ab535`:** `15/15` form-check OK and `merge_clean=True`. Stale: `#32`-`#37` are merged. Reviewer re-ran the form check (`sim/ext_pr_check.check`, from `main`) and `git merge-tree --write-tree` against `origin/main` @ `0e01a9d` for the 9 un-PR'd branches plus D22: all `FORM_OK` and `merge_clean`; short hashes in the PSV match the branch heads. A form check says nothing about the truth of numbers.
- **Resolved: spot-check alert on `PR #34` (`ext/D7`), merged `71e8b37`.** The label was already fixed by the correction pass on that branch (merged D7 facts, 'Corrections after review (2026-12-02)'; on `main` `studies[6].label` is `Fabre_2022_Nature_CH` and `studies[8]` is `Mitchell_2022_Nature_HSC_Phylogeny`, PMIDs `35650444` and `35650442`: MATCH). Original alert as written at `07ab535`: In `results/ext_d7_u1_normal_tissue_clocks.json`, `studies[6]` contains the real `Fabre et al. 2022 Nature` record (`PMID:35650444`, `PMC9177423`, DOI `10.1038/s41586-022-04785-z`), but its string `label` field says `Mitchell_2022_Nature_HSC` (whereas `studies[8]` is the actual `Mitchell 2022 Nature` `PMID:35650442`, `PMC9177428`). All extracted text, PMIDs, and numbers are valid — simply note or rename `studies[6].label` to `Fabre_2022_Nature_CHIP` during/after merge.
- **Lean 4 `v4.36.0` forward-compatibility (writer-reported `5/5` compile; the reviewer did not re-run Lean, so this is not reproduced; warning counts and `79/79` theorems for `ext/D21` are likewise the writer's, and kernel-verification wording applies only to what the writer's toolchain reported):**
  - `NetworkModel.lean` (`0` warns), `DualModel.lean` (`6` warns), `MethylationNecessity.lean` (`0` warns), `VerdictArithmetic.lean` (`0` warns), and `ToySwitch.lean` (`2` warns) reported as compiling on `Lean 4 v4.36.0`, alongside `10/10` modules (`79/79` theorems) of `ext/D21`.
  - Note: `ext/D21` (`bf55571`) already includes versions of all 5 `D17` modules that the writer reports as compiled plus 5 new deep modules (`79/79` total), a possible route for the owner; registration, `lean/` edits and tier promotion are owner-only.

---

## 4. Writer's suggested merge queue (from `07ab535`; stale in part, owner decides everything here)

1. Done since: PRs `#32`-`#37` (`D4`, `D5`, `D7`, `D9`, `D11`, `D12`) were merged on 2026-12-02/03 after correction passes.
2. Owner decision on the proposals: `ext/B4` (`PR #27`, already on `main`) + `ext/D22` Patch 1 (`.agents/skills.json`) & Patch 2 (`AGENTS.md` MCP guardrails).
3. Remaining branches (form-checked only; not value-verified (`D10`, `D13`, `D14`, `D15`, `D17`, `D20`, `D21`, `D18`, `D19`, `D22`)** — all `merge_clean=True` & `FORM OK`.
4. Lean promotion of the `ext/D21` theorems (writer-reported `79/79`; owner-only) via `sim/lean_gate_file.py` (`ENV_A` + `ENV_B`), and run `bash tools/check_all.sh` + `python3 -P layers/core/validate.py`.
