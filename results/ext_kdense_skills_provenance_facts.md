Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Provenance & Audit Facts: Owner-Review Import of 3 Strictly MIT Skills from `K-Dense-AI/scientific-agent-skills`

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no diagnosis, no personal risk figure, no treatment or regimen guidance. Owner-Review PR (Section 5 of `program/PARALLEL-SESSION-PROTOCOL.md`): zero protected repository paths modified, zero ledger edits, zero NHANES files accessed. Trimmed from the initial 5-skill draft by removing the 2 non-MIT candidates (`depmap` `CC-BY-4.0` and `deeptools` incomplete `BSD license` notice) so that **100% of vendored skill files in this PR are strictly MIT-licensed**.

## Rule commit seen: 3bf8510ee8569376b11beaf94d0bf510404439f6

- **Branch:** `ext/owner-kdense-mit-complementary-skills` (originally branched from `origin/main` at `a50974b09f5a477c90a0a54958c601b700950743`; updated and re-verified against `origin/main` `3bf8510ee8569376b11beaf94d0bf510404439f6`)
- **Stream / Scope:** Stream A (Validated Owner Action 1) — Owner-review Ready PR vendoring **3 strictly MIT-licensed** complementary scientific skills (`scikit-survival`, `statistical-power`, `pacsomatic`) plus small markdown references (`< 20 KB` each) and provenance notices (`17` files total under `.claude/skills/`).
- **Blind status:** Non-blind infrastructure import (not a blind Track A/B data package); nonetheless zero `unitval_*plan.md`, zero reading scripts, zero run logs, and zero NHANES files were opened.

## Files opened

Repository files read in `/home/xavkal/.gemini/antigravity-cli/scratch/wt-skills` (read-only; none of these protected files were edited):
1. `sim/ext_pr_check.py` (mechanical form/provenance gate rules)
2. `sim/check_ledger.py` (claim ledger validator)
3. `.claude/skills/UPSTREAM_KDENSE_MIT_NOTICE.md` (updated for strictly MIT 3-skill scope)
4. `.claude/skills/scikit-survival/SKILL.md` (frontmatter and provenance header verification)
5. `.claude/skills/statistical-power/SKILL.md` (frontmatter and provenance header verification)
6. `.claude/skills/pacsomatic/SKILL.md` (frontmatter and provenance header verification)
7. `results/ext_kdense_skills_provenance_facts.md` (this hand-back file, updated after trimming `depmap` and `deeptools`)

No protected path (`program/`, `layers/`, `lean/`, `protocol/`, `LL.md`, `INSTRUCTIONS.md`, `MANIFESTO.md`, `sim/check_ledger.py`) was modified. No `/mnt/data/...` path was accessed and no running `agegrowth_preflight.py` process was touched.

## Search record

All upstream artifacts were re-verified on `2026-11-30` directly against GitHub (`K-Dense-AI/scientific-agent-skills` pinned at commit `c21d13b3cc2894680229ba9959a53281acb9200e`) via authenticated `gh api` (with stale `GITHUB_TOKEN` stripped via `env -u GITHUB_TOKEN`) and raw pinned `https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/c21d13b3cc2894680229ba9959a53281acb9200e/...` URLs. Zero paywalls, logins, or anti-bot challenges were encountered (`0` `BLOCKED_ACCESS` entries).

### 1. Upstream Commit, License & Tree Verification (`[V]`)

| Source ID | Where / Endpoint | Verified Value | Access Path | Status |
|---|---|---|---|---|
| `K-Dense-AI/scientific-agent-skills` root `LICENSE.md` | Raw pinned URL at `c21d13b3cc2894680229ba9959a53281acb9200e` | `1,068` bytes, MIT License, `Copyright (c) 2025 K-Dense Inc.`, SHA-256 `09b02a3c9df3053c55531d503357a9c7cde275970e6c3ceaa1ddf5f0e90b40c1` | `raw.githubusercontent.com` | `[V]` |
| `skills/pacsomatic/LICENSE` | Raw pinned URL at `c21d13b3cc2894680229ba9959a53281acb9200e` | `1,068` bytes, MIT License, `Copyright (c) 2026 Beifang Niu`, SHA-256 `bd75c6ca96dbf29c56c1735066bbb7e2898a19701a8e5cd674bd46b27451b64c` | `raw.githubusercontent.com` | `[V]` |
| Upstream git tree for 3 kept MIT skills | `repos/K-Dense-AI/scientific-agent-skills/git/trees/c21d13b3cc2894680229ba9959a53281acb9200e?recursive=1` | `16` imported declarative files (`3 SKILL.md`, `12 references/*.md`, `1 LICENSE`); `9` excluded Python `scripts/*.py` (`76,730 + 33,159 + 36,728 = 146,617` bytes) + `1` excluded `pacsomatic/config.yaml` (`1,060` bytes) | GitHub REST API (`gh api`) | `[V]` |
| Per-file raw SHA-256 verification (16 files) | `raw.githubusercontent.com/.../c21d13b3cc2894680229ba9959a53281acb9200e/skills/...` | `13/13` verbatim files match upstream SHA-256 byte-for-byte; `3/3` `SKILL.md` files differ solely by the SocrateAI HTML provenance block after YAML frontmatter | `raw.githubusercontent.com` + local `hashlib.sha256` | `[V]` |

### 2. Automated Clinical-Advice, Prompt-Injection, and External-Execution Audit (`17` Kept Files)

All `17` files under `.claude/skills/` (`UPSTREAM_KDENSE_MIT_NOTICE.md` + `16` imported files across `scikit-survival`, `statistical-power`, `pacsomatic`) were freshly scanned on `2026-11-30`:
- **Hidden Unicode / control characters (`[\x00-\x08\u200b-\u200f\u202a-\u202e\ufeff]`):** `0` hits across all `17` files.
- **Advice / clinical-regimen regex (`sim/ext_pr_check.py` pattern):** `0` hits across all `17` files and `0` hits in this hand-back file.
- **Unsafe execution / deserialization (`curl|sh`, `wget|sh`, `pickle.loads`, `eval(`):** `0` hits across all `17` files.
- **Credentials / secrets keywords:** `7` defensive documentation hits only (`statistical-power/SKILL.md` L5 `"Calculations run locally without credentials"`, `pacsomatic/SKILL.md` L56–57/L112 advising never to embed secrets/signed URLs, `pacsomatic/references/agent-playbook.md` L26, `config-and-output.md` L81, `pacsomatic_guide.md` L46). `0` embedded secrets or credential-harvesting patterns.
- **Cross-references to removed skills (`depmap`, `deeptools`):** `0` hits anywhere inside `.claude/skills/{scikit-survival,statistical-power,pacsomatic}/`.
- **External-execution hygiene:** All `9` upstream `scripts/*.py` files across the 3 kept skills (`146,617` bytes) and `pacsomatic/config.yaml` (`1,060` bytes) remain intentionally excluded; only declarative markdown documentation (`< 20 KB` each) and `pacsomatic/LICENSE` are vendored.

### 3. Verified SHA-256 Checksums of Every File under `.claude/skills/` (`17` Files Total)

Every byte count and SHA-256 digest below was freshly computed on `2026-11-30` from disk and verified against pinned upstream raw URLs (`[V]`).

| Installed File Path | Origin / Edit Status | Upstream Bytes | Upstream Raw SHA-256 | Installed Bytes | Installed SHA-256 |
|---|---|---:|---|---:|---|
| `.claude/skills/UPSTREAM_KDENSE_MIT_NOTICE.md` | SocrateAI provenance + verbatim MIT notices | n/a | n/a | 13894 | `6ce67ddefd341c61ae1e8ef206c428a0cd66a3d51dafcc491d7554911a2aefbf` |
| `.claude/skills/scikit-survival/SKILL.md` | provenance-comment-only | 16483 | `8f99860440f23312d9803d3ac65ae9eb65274597d59499f1021d59378adef2fb` | 17665 | `171cffee7f106429b79d21ae69ba6bcfff6cc113ed2ed072561ec93818d52e10` |
| `.claude/skills/scikit-survival/references/competing-risks.md` | verbatim | 10997 | `7bb078c3c794a4b7c156f5e2747dbbdaf202c2292ac2eb441adac9f4fc5da7d6` | 10997 | `7bb078c3c794a4b7c156f5e2747dbbdaf202c2292ac2eb441adac9f4fc5da7d6` |
| `.claude/skills/scikit-survival/references/cox-models.md` | verbatim | 9123 | `eadbd9ed66fbc91adc8204c6470aa65b2eb3490fde4943af93b975dad7c8459e` | 9123 | `eadbd9ed66fbc91adc8204c6470aa65b2eb3490fde4943af93b975dad7c8459e` |
| `.claude/skills/scikit-survival/references/data-handling.md` | verbatim | 10195 | `59e632901ac21fd22878bf7c710a1b768d19b6bea63d5bc2c27f60420a03b418` | 10195 | `59e632901ac21fd22878bf7c710a1b768d19b6bea63d5bc2c27f60420a03b418` |
| `.claude/skills/scikit-survival/references/ensemble-models.md` | verbatim | 10880 | `ea6091baf3a8d21e08376c57ec7cbec498b96d1911a790a4c2dbcea562ab6cfb` | 10880 | `ea6091baf3a8d21e08376c57ec7cbec498b96d1911a790a4c2dbcea562ab6cfb` |
| `.claude/skills/scikit-survival/references/evaluation-metrics.md` | verbatim | 15814 | `33a6c355f70e5fc03fe94cde0cd82ec9443ad8e34eb8a98009151153f2e284ad` | 15814 | `33a6c355f70e5fc03fe94cde0cd82ec9443ad8e34eb8a98009151153f2e284ad` |
| `.claude/skills/scikit-survival/references/svm-models.md` | verbatim | 9887 | `b1a8e618ab6389374cd58789ce9c008e9b4806a350330edfa17be7b44eaaa92b` | 9887 | `b1a8e618ab6389374cd58789ce9c008e9b4806a350330edfa17be7b44eaaa92b` |
| `.claude/skills/statistical-power/SKILL.md` | provenance-comment-only | 17834 | `a969660eafdc3504ac36e49bd7ded00e18b00fe5cef5699940d5d8281e24dd3d` | 19063 | `7aa9751f31c87b6574e5c43dca1fe56f8baaf44e25a87d2f2e801289831d2de1` |
| `.claude/skills/statistical-power/references/closed_form_recipes.md` | verbatim | 11159 | `c303aa5b5103077304254f48309169609a3b0537748c68e0df4abd33cb9d4384` | 11159 | `c303aa5b5103077304254f48309169609a3b0537748c68e0df4abd33cb9d4384` |
| `.claude/skills/statistical-power/references/effect_sizes.md` | verbatim | 6110 | `b2e3c9578dce59222797ea55e9bc2c3883764adfdfdc0eed3793fb4d71fbf0a7` | 6110 | `b2e3c9578dce59222797ea55e9bc2c3883764adfdfdc0eed3793fb4d71fbf0a7` |
| `.claude/skills/statistical-power/references/simulation_based_power.md` | verbatim | 10163 | `963fd56791e6db1bffb94efda7c9bef9c3195e3dec3e2a9918d17f3536ec150f` | 10163 | `963fd56791e6db1bffb94efda7c9bef9c3195e3dec3e2a9918d17f3536ec150f` |
| `.claude/skills/pacsomatic/SKILL.md` | provenance-comment-only | 6477 | `5425319387beb29684ae5148cba33bd3a6c4306651ba574d47c76a8dc390d45d` | 7685 | `57a93b659d63053d85baf362577ec80decfeffc0bc67e488c7aec7c2e1847bc3` |
| `.claude/skills/pacsomatic/LICENSE` | verbatim (Beifang Niu MIT) | 1068 | `bd75c6ca96dbf29c56c1735066bbb7e2898a19701a8e5cd674bd46b27451b64c` | 1068 | `bd75c6ca96dbf29c56c1735066bbb7e2898a19701a8e5cd674bd46b27451b64c` |
| `.claude/skills/pacsomatic/references/agent-playbook.md` | verbatim | 2045 | `e57f8d5b5fb87102ca06889edbf39da6375794aac540d3b2d8c35f8b1d7e8b4e` | 2045 | `e57f8d5b5fb87102ca06889edbf39da6375794aac540d3b2d8c35f8b1d7e8b4e` |
| `.claude/skills/pacsomatic/references/config-and-output.md` | verbatim | 5984 | `6a8e29b8b1337834d438ee9db1c21da06274c3f5205ba57d02d4e7e1775c8b5e` | 5984 | `6a8e29b8b1337834d438ee9db1c21da06274c3f5205ba57d02d4e7e1775c8b5e` |
| `.claude/skills/pacsomatic/references/pacsomatic_guide.md` | verbatim | 5340 | `1e274439b7ee61ad15a81e72bd60549fd1c416bd6cca9d7442b3a79907b9bca5` | 5340 | `1e274439b7ee61ad15a81e72bd60549fd1c416bd6cca9d7442b3a79907b9bca5` |

## Opposite findings

Counter-evidence, licensing boundaries, overlaps, and caveats retained with equal weight:

1. **Resolution of non-MIT candidates & remaining GPL-3.0-or-later runtime note:**
   - The initial 5-skill draft flagged that `depmap` declared `CC-BY-4.0` and `deeptools` declared `BSD license` without a bundled BSD license text. Both were removed via `git rm -r .claude/skills/depmap .claude/skills/deeptools`, leaving **100% strictly MIT-licensed vendored files** across the 3 kept skills (`scikit-survival`, `statistical-power`, `pacsomatic`).
   - **Non-vendored external runtime caveat:** While all vendored markdown files under `.claude/skills/scikit-survival/` are MIT-licensed documentation by K-Dense Inc., the *non-vendored* third-party `scikit-survival` Python library itself is licensed under **`GPL-3.0-or-later`** if installed or distributed separately.
2. **Functional overlap with existing SocrateAI skills & narrow scope of `pacsomatic`:**
   - `statistical-power` partially overlaps with SocrateAI's existing `.claude/skills/p0-preflight/SKILL.md`, which is **strictly more demanding** for repository tests (forbidding any outcome column access under rule P0, mandating null-world likelihood-ratio threshold calibration near parameter bounds, and requiring optimizer restarts in `sim/<test>_preflight.py`). Using generic `statistical-power` formulas without `p0-preflight` could weaken boundary-calibrated Type I error control.
   - `pacsomatic` is **narrower than generic somatic/clonal analysis**: it specifically targets matched tumor-normal **PacBio HiFi long-read unaligned BAM** workflows on `nf-core/pacsomatic` (pinned to dev commit `24c84cb371b0339c1d65a4de9451671945e19772`) and explicitly warns against substituting short-read somatic workflows (such as short-read WES/WGS clonal hematopoiesis panels).
3. **Maintenance drift risk of vendored snapshots:**
   - Vendoring files directly under `.claude/skills/` guarantees offline reproducibility, zero supply-chain mutation after merge, and full git diff visibility, but introduces silent drift from future upstream updates (e.g., future `nf-core/pacsomatic` tagged releases or patches to `scikit-survival` 0.28.0 defects).
4. **Heavy and mutually conflicting optional runtime dependencies (if installed separately):**
   - `scikit-survival` 0.28.0 targets Python `3.11+`, `scikit-learn>=1.9.0,<1.10`, `pandas==3.0.6`, and `OSQP`/`CMake`; `statistical-power` targets Python `>=3.12` + `statsmodels==0.15.0` plus optional `lifelines==0.30.3` (which requires `pandas<3`, conflicting with `pandas==3.0.6` in a single venv); `pacsomatic` requires Nextflow `>=24.04.2`, Java `17–26`, Apptainer/Singularity/Docker, and an HPC scheduler.
5. **Intentional omission of upstream `scripts/` leaves non-local script paths in `SKILL.md` examples:**
   - All `3` `SKILL.md` files include illustrative invocations of `scripts/*.py` (`9` scripts excluded for external-execution hygiene). Agents reading these skills must note that those helper scripts are not bundled locally and must either inspect pinned upstream commit `c21d13b3cc2894680229ba9959a53281acb9200e` or implement audited SocrateAI-native code in `sim/`.
6. **Documented upstream tool defects carried in reference warnings:**
   - `scikit-survival` 0.28.0 has a documented reversed total-risk CIF confidence interval and `ipcwls` log-time/gradient-weight defects (`SKILL.md` L160–162, L248–251).
7. **Mechanical gate scope (`sim/ext_pr_check.py`):**
   - `sim/ext_pr_check.py` restricts standard parallel-session data packages exclusively to `results/ext_*` and `program/parallel/*`. Adding `.claude/skills/*` intentionally crosses outside that data-package allowlist and therefore enters as an Owner-Review PR under Section 5 of `program/PARALLEL-SESSION-PROTOCOL.md`.

## Exploratory

Not requested, exploratory (cannot change any frozen rule):
- **Remaining owner considerations prior to merge:**
  1. **Scope of `pacsomatic`:** Confirm whether `pacsomatic` (PacBio HiFi matched tumor-normal Nextflow workflow) should merge now alongside `scikit-survival` and `statistical-power` for future long-read somatic work.
  2. **Companion local scripts:** If the owner later wants local runnable wrappers for survival or power analysis, authoring minimal SocrateAI-native `sim/` helpers (bound to `p0-preflight`, `--selftest`, and the repository's `requirements.txt` stack) avoids importing K-Dense's `146.6 KB` of upstream `scripts/*.py`.
- **Gate verification note:** While `sim/ext_pr_check.py` flags `.claude/skills/*` paths as outside standard data-package bounds (expected for an Owner-Review PR), this hand-back file (`results/ext_kdense_skills_provenance_facts.md`) is verified against `sim/ext_pr_check.py`'s content/header/section/regex rules with `0` failures, and `python3 sim/check_ledger.py` confirms `VERDICT: ACCEPTED`.
