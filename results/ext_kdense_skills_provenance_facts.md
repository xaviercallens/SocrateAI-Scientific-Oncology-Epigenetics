Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Provenance & Audit Facts: Owner-Review Import of 5 Pinned Skills from `K-Dense-AI/scientific-agent-skills`

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no diagnosis, no personal risk figure, no treatment or regimen guidance. Owner-Review PR (Section 5 of `program/PARALLEL-SESSION-PROTOCOL.md`): zero protected repository paths modified, zero ledger edits, zero NHANES files accessed.

## Rule commit seen: a50974b09f5a477c90a0a54958c601b700950743

- **Branch:** `ext/owner-kdense-mit-complementary-skills` (branched from `origin/main` at `a50974b09f5a477c90a0a54958c601b700950743`)
- **Stream / Scope:** Stream 2 (Point 3) — Owner-review Draft PR vendoring 5 pinned complementary scientific skills (`scikit-survival`, `statistical-power`, `pacsomatic`, `depmap`, `deeptools`) plus small markdown references (`< 25 KB` each) and provenance notices.
- **Blind status:** Non-blind infrastructure import (not a blind Track A/B data package); nonetheless zero `unitval_*plan.md`, zero reading scripts, zero run logs, and zero NHANES files were opened.

## Files opened

Repository files read in `/home/xavkal/.gemini/antigravity-cli/scratch/wt-skills` (read-only; none of these files were edited):
1. `sim/ext_pr_check.py` (mechanical form/provenance gate rules)
2. `sim/check_ledger.py` (claim ledger validator)
3. `program/PARALLEL-SESSION-PROTOCOL.md` (parallel-session roles, rules, and Section 5 owner boundaries)
4. `layers/POLICY.md` (research-only policy boundary and status ladder)
5. `.github/workflows/ledger.yml` (CI workflow definition)
6. `.claude/skills/p0-preflight/SKILL.md` (existing local P0 preflight skill)
7. `.claude/skills/parallel-data-audit/SKILL.md` (lines 1–15, frontmatter/header check)
8. `.claude/skills/registered-test/SKILL.md` (lines 1–15, frontmatter/header check)
9. `.claude/skills/resume-lost-session/SKILL.md` (lines 1–15, frontmatter/header check)
10. `results/ext_a1_chip_population_facts.md` (lines 1–72, local hand-back format reference)
11. `requirements.txt` and `pyproject.toml` (local Python dependency baseline)

No protected path (`program/`, `layers/`, `lean/`, `protocol/`, `LL.md`, `INSTRUCTIONS.md`, `MANIFESTO.md`, `sim/check_ledger.py`) was modified. No `/mnt/data/...` path was accessed and no running `agegrowth_preflight.py` process was touched.

## Search record

All upstream artifacts were retrieved on `2026-11-30` directly from GitHub (`K-Dense-AI/scientific-agent-skills` pinned at commit `c21d13b3cc2894680229ba9959a53281acb9200e`) via authenticated `gh api` (with stale `GITHUB_TOKEN` stripped via `env -u GITHUB_TOKEN`) and raw pinned `https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/c21d13b3cc2894680229ba9959a53281acb9200e/...` URLs. Zero paywalls, logins, or anti-bot challenges were encountered (`0` `BLOCKED_ACCESS` entries for this GitHub import).

### 1. Upstream Commit & Repository Verification (`[V]`)

| Source ID | Where / Endpoint | Verified Value | Access Path | Status |
|---|---|---|---|---|
| `K-Dense-AI/scientific-agent-skills` commit | `repos/K-Dense-AI/scientific-agent-skills/commits/c21d13b3cc2894680229ba9959a53281acb9200e` | SHA `c21d13b3cc2894680229ba9959a53281acb9200e`; date `2026-11-23T09:18:26Z`; author `github-actions[bot]`; message `"chore: update security scan report [skip ci]"` | GitHub REST API (`gh api`) | `[V]` |
| `K-Dense-AI/scientific-agent-skills` license API | `repos/K-Dense-AI/scientific-agent-skills/license` | `spdx_id: MIT`, `name: MIT License`, `path: LICENSE.md` | GitHub REST API (`gh api`) | `[V]` |
| `LICENSE.md` | Raw pinned URL | `1,068` bytes, MIT License, `Copyright (c) 2025 K-Dense Inc.`, SHA-256 `09b02a3c9df3053c55531d503357a9c7cde275970e6c3ceaa1ddf5f0e90b40c1` | `raw.githubusercontent.com` | `[V]` |
| `README.md` license section | `repos/K-Dense-AI/scientific-agent-skills/contents/README.md?ref=c21d13b...` (L881–882, L1024–1026) | Explicitly warns that individual skills specify their own `license:` in `SKILL.md` frontmatter, which may differ from the repository MIT license | GitHub REST API (`gh api`) | `[V]` |
| Upstream git tree | `git/trees/c21d13b3cc2894680229ba9959a53281acb9200e?recursive=1` | Enumerated all files under `skills/{scikit-survival,statistical-power,pacsomatic,depmap,deeptools}/` (`5 SKILL.md`, `19 references/*.md`, `1 assets/quick_reference.md`, `1 LICENSE`, `1 config.yaml`, `12 scripts/*.py`) | GitHub REST API (`gh api`) | `[V]` |

### 2. Automated Clinical-Advice, Prompt-Injection, and External-Execution Audit

Every one of the `28` fetched upstream files (`LICENSE.md` + `27` skill files across the 5 skills) was inspected both by direct reading (all `5` `SKILL.md` files, both `LICENSE` files, `pacsomatic/config.yaml`, `deeptools/references/review.md`, `depmap/references/dependency_analysis.md`) and via automated regex scans across all lines for:
- **Prompt injection / hidden Unicode control characters (`[\x00-\x08\u200b-\u200f\u202a-\u202e\ufeff]`):** `0` malicious hits across all files. One benign defensive match in `depmap/references/dependency_analysis.md` L20 (`"Do not invent authentication headers or attempt to bypass verification"`).
- **Secrets / credential harvesting:** `0` unsafe hits. All `4` token/secret pattern matches were defensive warnings against hardcoding credentials (`pacsomatic/SKILL.md` L41, `pacsomatic/references/agent-playbook.md` L26, `depmap/SKILL.md` L233, `depmap/references/dependency_analysis.md` L19).
- **Unsafe deserialization / destructive filesystem / curl-pipe-sh:** `0` hits across all imported markdown files.
- **Clinical advice / personal medical instruction hazards:** `0` prescribing, diagnostic, or personal-guidance hits.
  - `scikit-survival`, `pacsomatic`, and `depmap` contain explicit non-clinical disclaimers in their upstream text (`scikit-survival/SKILL.md` L27–28, `pacsomatic/SKILL.md` L30, `depmap/SKILL.md` L18–19).
  - `statistical-power/SKILL.md` L164 includes an illustrative grant-reporting template referencing `"smallest effect of clinical interest"` (followed on L171 by `"The numerical example above does not establish that d = 0.50 is clinically important"`); bound under `layers/POLICY.md` via the added SocrateAI provenance comment.
  - `depmap/SKILL.md` (L206, L208, L209) and `depmap/references/dependency_analysis.md` (L123, L124, L127, L129, L156) contain in vitro PRISM micromolar compound-concentration column/filename strings (describing high-throughput cell-line viability screens, never human clinical regimens).
  - `deeptools` references `"treatment vs control"` solely for NGS experimental ChIP/ATAC/RNA-seq tracks.
- **External-execution hazards (mitigated by exclusion):**
  - Upstream `scripts/` contain `12` executable Python scripts (`184,019` bytes total), including a Nextflow/Slurm/LSF/PBS/SGE job launcher (`pacsomatic/scripts/run_pacsomatic.py`, `36,728` B), a `urllib` network fetcher (`depmap/scripts/depmap_data.py`, `9,237` B), and a shell-script generator whose docs show `chmod +x` (`deeptools/scripts/workflow_generator.py`, `18,162` B). **All `12` upstream `scripts/*.py` files and `pacsomatic/config.yaml` were intentionally excluded** from this PR; only declarative markdown documentation (`< 25 KB` per file) and `pacsomatic/LICENSE` were imported.
  - Documentation examples showing `uv pip install`, `conda create`, `chmod +x`, and scheduler submissions remain inside upstream `SKILL.md` bodies as reference text only, governed by `.claude/skills/UPSTREAM_KDENSE_MIT_NOTICE.md` Section 4.

### 3. Verified SHA-256 Checksums of Every Imported & Added File (`27` Files under `.claude/skills/`)

Every byte count and SHA-256 digest below was freshly computed on `2026-11-30` from disk (`[V]`).

| Installed File Path | Origin / Edit Status | Upstream Bytes | Upstream Raw SHA-256 | Installed Bytes | Installed SHA-256 |
|---|---|---:|---|---:|---|
| `.claude/skills/UPSTREAM_KDENSE_MIT_NOTICE.md` | SocrateAI provenance + verbatim MIT notices | n/a | n/a | 16324 | `a524cd140c219ee8c5e2628e34d0f23e77b4ccbd74fa9b1ac21fee376fa431bf` |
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
| `.claude/skills/depmap/SKILL.md` | provenance-comment-only | 13887 | `893eb02a2dc8a77e61260dfb74b2acdf6c85e08f33028329d73657a23d398586` | 15292 | `11d1d43039b5846a726de1f61d4215b64747f377bbb999bf9168379137c9eb2a` |
| `.claude/skills/depmap/references/dependency_analysis.md` | verbatim | 10165 | `4bf745e94ff70da89f8c3d67c3de625d2d06b24812012fe446fa9d9c2422cd96` | 10165 | `4bf745e94ff70da89f8c3d67c3de625d2d06b24812012fe446fa9d9c2422cd96` |
| `.claude/skills/deeptools/SKILL.md` | provenance-comment-only | 18302 | `f09f32bad2d0c54f4a422cb7bcca7703466e653544b2b6e77a7492e6f29ccf8b` | 19558 | `364d21d1ae278204052d16941cc8647ddf2a5dc7c3eab7235e1c76ca96936f21` |
| `.claude/skills/deeptools/assets/quick_reference.md` | verbatim | 2163 | `0b03f9e870899668599fc5a0c5f1bed5296dff91f99d8c56007083fa5f5a07c3` | 2163 | `0b03f9e870899668599fc5a0c5f1bed5296dff91f99d8c56007083fa5f5a07c3` |
| `.claude/skills/deeptools/references/core_workflows.md` | verbatim | 4732 | `4e68af06e4f8aeabff35c054167dc1b0b23978823d81fd7b289d53c6453caa2e` | 4732 | `4e68af06e4f8aeabff35c054167dc1b0b23978823d81fd7b289d53c6453caa2e` |
| `.claude/skills/deeptools/references/effective_genome_sizes.md` | verbatim | 3609 | `a31066809448d5b7d331a2c2ee7d03154bfb2de681fd5862090c55084837164e` | 3609 | `a31066809448d5b7d331a2c2ee7d03154bfb2de681fd5862090c55084837164e` |
| `.claude/skills/deeptools/references/normalization_methods.md` | verbatim | 7832 | `35803ccab1b5bbe87fb105e409c75bb62f55972525b9bd7ec8affed884ea8cde` | 7832 | `35803ccab1b5bbe87fb105e409c75bb62f55972525b9bd7ec8affed884ea8cde` |
| `.claude/skills/deeptools/references/review.md` | verbatim | 6415 | `97b7d596f0425502a18b884d4c52311b5c62813cb223607a00208895eb4e0183` | 6415 | `97b7d596f0425502a18b884d4c52311b5c62813cb223607a00208895eb4e0183` |
| `.claude/skills/deeptools/references/tools_reference.md` | verbatim | 24602 | `10252f10461afddf8c8d3cf74655a6ae749aa382545cae51ddb2e1ee80a7cbde` | 24602 | `10252f10461afddf8c8d3cf74655a6ae749aa382545cae51ddb2e1ee80a7cbde` |
| `.claude/skills/deeptools/references/workflows.md` | verbatim | 12061 | `503f2e6332a3a01af8c96321d1de3dc584b75d55437ea0fa60c0e72c5eae4939` | 12061 | `503f2e6332a3a01af8c96321d1de3dc584b75d55437ea0fa60c0e72c5eae4939` |

## Opposite findings

Counter-evidence, risks, overlaps, and caveats identified with equal effort during the audit:

1. **Per-skill license divergence from repository MIT root (critical owner-review finding):**
   - Although `K-Dense-AI/scientific-agent-skills` has an MIT `LICENSE.md` at repository root, its `README.md` (L881–882, L1024–1026) explicitly states that individual skills carry their own license metadata in `SKILL.md` frontmatter.
   - Only `3` of the `5` requested skills explicitly declare MIT in frontmatter (`scikit-survival`: `MIT`, `statistical-power`: `MIT license`, `pacsomatic`: `MIT` with its own `LICENSE` file by Beifang Niu).
   - **`depmap` declares `license: CC-BY-4.0`** (author: Kuan-lin Huang). While permissive, CC-BY-4.0 is distinct from MIT and legally requires attribution plus explicit indication of changes (satisfied here in both `.claude/skills/depmap/SKILL.md` and `.claude/skills/UPSTREAM_KDENSE_MIT_NOTICE.md`), and DepMap Public / PRISM datasets carry separate Broad Institute data terms.
   - **`deeptools` declares `license: BSD license`** (author: K-Dense Inc.) without a bundled BSD text file inside `skills/deeptools/`, creating an upstream ambiguity between the MIT root `LICENSE.md` and the skill frontmatter.
   - Separately, the non-vendored upstream `scikit-survival` Python library is `GPL-3.0-or-later`, which matters if future code links or redistributes that package rather than calling it locally.
2. **Functional overlap with existing SocrateAI and GDM science skills:**
   - `statistical-power` partially overlaps with SocrateAI's existing `.claude/skills/p0-preflight/SKILL.md`, which is **strictly more demanding** for repository tests (forbidding any outcome column access under rule P0, mandating null-world likelihood-ratio threshold calibration `T = max(empirical 95th percentile, mean null ratio x 3.84)` near parameter bounds, and requiring optimizer restarts in `sim/<test>_preflight.py`). Using generic `statistical-power` formulas without `p0-preflight` could weaken boundary-calibrated Type I error control.
   - `deeptools` partially overlaps with installed GDM genomics/regulatory lookup skills (`encode-ccres-database`, `ucsc-conservation-and-tfbs`, `alphagenome-*`), although `deeptools` fills the distinct local BAM/bigWig signal-track CLI gap rather than public API queries.
   - `depmap` partially overlaps with `opentargets-database` and `chembl-database` for target/compound exploration, though DepMap uniquely documents CRISPR Chronos matrices and PRISM cell-line screens.
   - `pacsomatic` is **narrower than generic somatic/clonal analysis**: it specifically targets matched tumor-normal **PacBio HiFi long-read unaligned BAM** workflows on `nf-core/pacsomatic` (which had no official GitHub release tag as of `2026-10-01`, pinned to dev commit `24c84cb371b0339c1d65a4de9451671945e19772`) and explicitly warns not to substitute short-read somatic workflows (such as short-read WES/WGS clonal hematopoiesis panels).
3. **Maintenance drift risk of vendored snapshots vs git submodule or external plugin:**
   - Vendoring files directly under `.claude/skills/` guarantees offline reproducibility, zero supply-chain mutation after merge, and full git diff visibility, but introduces silent drift from upstream updates (e.g., quarterly DepMap releases after `26Q1`, future `nf-core/pacsomatic` tagged releases, or patches to `scikit-survival` 0.28.0 / `deepTools` 4.0.0 bugs). A pinned git submodule or plugin manifest would simplify upgrades at the cost of coarser review granularity and pulling ~177 unrelated skills.
4. **Heavy and mutually conflicting optional runtime dependencies:**
   - SocrateAI's `pyproject.toml` declares `requires-python >= 3.10` with only `numpy>=1.26` required (`scipy`, `pandas`, `matplotlib` optional); `requirements.txt` adds `scikit-learn`, `scikit-survival`, `lifelines`, `SurvSet`, `ripser`, `persim`.
   - The imported skills target heavier, partially conflicting environments: `scikit-survival` 0.28.0 requires Python `3.11+`, `scikit-learn>=1.9.0,<1.10`, `pandas==3.0.6`, and `OSQP`/`CMake` for source builds; `statistical-power` requires Python `>=3.12` + `statsmodels==0.15.0` (absent from `requirements.txt`) plus optional `lifelines==0.30.3` which requires `pandas<3` (incompatible with `scikit-survival` 0.28.0's `pandas==3.0.6` snapshot in one venv!); `deeptools` requires Python `3.12+`, Rust-backed `deepTools==4.0.0`, `pysam`, `pyBigWig`, and `samtools`; `pacsomatic` requires Nextflow `>=24.04.2`, Java `17–26`, Apptainer/Singularity/Docker, and an HPC scheduler; `depmap` bulk matrices for `26Q1`/`25Q3` require interactive browser verification on `depmap.org` because the public no-captcha catalogue leaves `url` blank for all `85` `26Q1` entries.
5. **Intentional omission of upstream `scripts/` leaves non-local script paths in `SKILL.md` examples:**
   - All `5` `SKILL.md` files include illustrative invocations of `scripts/*.py` (`12` scripts excluded for external-execution hygiene). Agents reading these skills must understand that those helper scripts are not bundled locally and must either inspect pinned upstream commit `c21d13b3cc2894680229ba9959a53281acb9200e` or implement audited SocrateAI-native code in `sim/`.
6. **Documented upstream tool defects carried in the reference warnings:**
   - `scikit-survival` 0.28.0 has a reversed total-risk CIF confidence interval and `ipcwls` log-time/gradient-weight defects (`SKILL.md` L160–162, L248–251).
   - `deepTools` 4.0.0 Rust backend has `BPM == CPM`, fallthrough bugs in `bamCompare` (`add`/`mean`/`first`/`second`), inverted `reciprocal_ratio`, and a `pyBigWig.header()` segfault on nonfinite empty-strand summaries (`deeptools/references/review.md` L15, L47–48).
   - `DepMap` `CRISPRGeneDependency.csv` exhibits a documented ambiguity between dependency probability and `fdr_from_probabilities` (`depmap/references/dependency_analysis.md` L31–38).
7. **Mechanical gate scope (`sim/ext_pr_check.py`):**
   - `sim/ext_pr_check.py` restricts standard parallel-session PRs exclusively to `results/ext_*` and `program/parallel/*`. Adding `.claude/skills/*` intentionally crosses outside that data-package allowlist and therefore requires explicit Owner Review under Section 5 of `program/PARALLEL-SESSION-PROTOCOL.md` (opened as a Draft PR).

## Exploratory

Not requested, exploratory (cannot change any frozen rule):
- **Open owner-review questions before un-drafting or merging:**
  1. **License acceptance for `depmap` (`CC-BY-4.0`) and `deeptools` (`BSD license` frontmatter vs MIT repo root):** Does the owner accept keeping `depmap` (under CC-BY-4.0 with full attribution/change notice) and `deeptools` (under ambiguous BSD/MIT upstream metadata), or should either skill be dropped from this PR to keep `.claude/skills/` strictly MIT-only?
  2. **Scope of `pacsomatic`:** Given that `pacsomatic` specifically wraps long-read PacBio HiFi matched tumor-normal Nextflow execution (rather than short-read clonal hematopoiesis / normal-tissue somatic mutation analysis), should it remain vendored for future long-read somatic work or be deferred?
  3. **Companion local scripts:** If the owner later wants local runnable wrappers for survival or power analysis, authoring minimal SocrateAI-native `sim/` helpers (bound to `p0-preflight`, `--selftest`, and the existing `requirements.txt` stack) is likely safer and easier to audit than importing K-Dense's `184 KB` of upstream `scripts/*.py`.
- **Gate verification note:** While `sim/ext_pr_check.py` flags `.claude/skills/*` paths as outside standard data-package bounds (expected for an Owner-Review PR), this hand-back file (`results/ext_kdense_skills_provenance_facts.md`) is independently verified against `sim/ext_pr_check.py`'s content/header/section/regex rules with `0` failures, and `python3 sim/check_ledger.py` confirms `VERDICT: ACCEPTED`.
