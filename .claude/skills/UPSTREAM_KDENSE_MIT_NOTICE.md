Written 2026-11-30 by Antigravity (Gemini); not human-checked. Owner-review provenance and licensing notice for vendored complementary MIT skills.

# Upstream Provenance, License Notice, and SocrateAI Governance Boundary

## 1. Upstream Source Identification

- **Upstream repository:** `https://github.com/K-Dense-AI/scientific-agent-skills`
- **Pinned commit SHA:** `c21d13b3cc2894680229ba9959a53281acb9200e`
- **Pinned commit timestamp:** `2026-11-23T09:18:26Z` (`github-actions[bot]`, `"chore: update security scan report [skip ci]"`)
- **Retrieval & verification date:** `2026-11-30`
- **Retrieval routes:** GitHub REST API (`repos/K-Dense-AI/scientific-agent-skills/...`) and raw pinned URLs (`https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/c21d13b3cc2894680229ba9959a53281acb9200e/...`)
- **SocrateAI rule commit seen (`origin/main`):** `3bf8510ee8569376b11beaf94d0bf510404439f6` (original branch base `a50974b09f5a477c90a0a54958c601b700950743`)

## 2. Per-Skill License Audit (Strictly MIT Vendored Scope)

The upstream repository root (`LICENSE.md`) is licensed under the **MIT License**. As explicitly documented in upstream `README.md` ("Individual Skill Licenses"), individual skills declare their own license metadata in `SKILL.md` frontmatter. To ensure that **100% of vendored skill markdown and notice files in this PR are strictly MIT-licensed**, two non-MIT candidate skills (`depmap`, declaring `CC-BY-4.0`, and `deeptools`, declaring `BSD license` without a bundled BSD text file) were removed prior to Ready promotion. Only the 3 strictly MIT-licensed skills remain:

| Installed Skill | Skill Author (Frontmatter) | Upstream Repo License | Skill Frontmatter `license:` | Dedicated Skill `LICENSE` File | External Runtime / Pipeline Terms (NOT Vendored) | License Status |
|---|---|---|---|---|---|---|
| `scikit-survival` | K-Dense Inc. | MIT | `MIT` | None (covered by repo `LICENSE.md`) | **Important:** the *non-vendored* third-party Python library `scikit-survival` itself is licensed under **`GPL-3.0-or-later`** if installed separately | Strictly MIT vendored docs (note GPL-3.0-or-later external runtime library if installed separately) |
| `statistical-power` | K-Dense Inc. | MIT | `MIT license` | None (covered by repo `LICENSE.md`) | `statsmodels` (BSD-3), `scipy` (BSD-3), `lifelines` (MIT) | Strictly MIT |
| `pacsomatic` | Beifang Niu | MIT | `MIT` | Yes (`skills/pacsomatic/LICENSE`, MIT, Copyright 2026 Beifang Niu) — preserved verbatim | `nf-core/pacsomatic` pipeline (separate upstream dev commit `24c84cb...`) | Strictly MIT (Beifang Niu notice preserved verbatim) |

**Non-vendored runtime disclaimer for `scikit-survival`:** All vendored skill markdown and reference files under `.claude/skills/scikit-survival/` are 100% MIT-licensed documentation authored by K-Dense Inc. However, the external third-party `scikit-survival` Python package itself (which is **not** vendored in this PR) is licensed under `GPL-3.0-or-later`; anyone installing or redistributing that runtime library separately must respect its GPL-3.0-or-later terms.

## 3. Verbatim Upstream License Texts

### 3.1 Upstream Repository Root `LICENSE.md`

- **Upstream path:** `LICENSE.md` (`1,068` bytes)
- **Upstream SHA-256:** `09b02a3c9df3053c55531d503357a9c7cde275970e6c3ceaa1ddf5f0e90b40c1`

```text
MIT License

Copyright (c) 2025 K-Dense Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### 3.2 Upstream `skills/pacsomatic/LICENSE` (Also Preserved at `.claude/skills/pacsomatic/LICENSE`)

- **Upstream path:** `skills/pacsomatic/LICENSE` (`1,068` bytes)
- **Upstream SHA-256:** `bd75c6ca96dbf29c56c1735066bbb7e2898a19701a8e5cd674bd46b27451b64c`

```text
MIT License

Copyright (c) 2026 Beifang Niu

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 4. SocrateAI Adaptation & Policy Boundary (Binding)

Every imported skill under `.claude/skills/{scikit-survival,statistical-power,pacsomatic}/` is strictly bound by SocrateAI repository governance:

1. **`layers/POLICY.md` (Research Infrastructure Only):** All skills are imported solely for hypothesis generation, statistical methodology reference, and computational research infrastructure. Zero output derived using these skills may be presented as a clinical diagnosis, clinical guidance, treatment instruction, regimen specification, or personal risk figure for any individual.
2. **`program/PARALLEL-SESSION-PROTOCOL.md` (Separation of Roles & Rule P0):**
   - Parallel sessions retrieve, check, and audit only; they never alter `program/CLAIMS.psv`, `program/VERDICTS.psv`, `layers/POLICY.md`, `layers/STATUS.md`, `protocol/`, `lean/`, `LL.md`, or `sim/check_ledger.py`.
   - **Rule P0 outcome blinding:** Local `.claude/skills/p0-preflight/SKILL.md` and `.claude/skills/registered-test/SKILL.md` take strict precedence over the generic `statistical-power` skill whenever preparing tests on NHANES or any SocrateAI dataset. Never tabulate outcomes before pre-registration.
   - **No access bypass:** Consistent with Protocol Rule 6, never attempt to bypass CAPTCHAs, logins, or paywalls; log restricted resources transparently as `BLOCKED_ACCESS`.
3. **External Execution & Dependency Hygiene:**
   - All `9` upstream executable Python `scripts/*.py` files across these 3 skills (plus `pacsomatic/config.yaml`) were **intentionally omitted** from this import so no unreviewed helper scripts or HPC job launchers (`sbatch`/`bsub`/`qsub`/Nextflow) enter the repository.
   - Any code derived from these skills for SocrateAI analyses must be written natively in `sim/` with `--selftest`, audited per `.claude/skills/registered-test/SKILL.md`, and run inside approved isolated environments without disturbing running preflights or accessing restricted paths.
   - All upstream package-installation commands (`uv pip install ...`, `conda create ...`) and scheduler examples in `SKILL.md` are documentation references only and require explicit owner approval before execution.

## 5. Complete SHA-256 Inventory of Imported Files (16 Files)

Every single imported file is strictly under `20 KB` (threshold `< 50 KB`) and verified against pinned commit `c21d13b3cc2894680229ba9959a53281acb9200e`. The 3 `SKILL.md` files differ from upstream solely by the inserted HTML provenance comment block after YAML frontmatter; the other 13 files are byte-for-byte verbatim.

| Installed Path | Modification | Upstream Bytes | Upstream Raw SHA-256 | Installed Bytes | Installed SHA-256 |
|---|---|---:|---|---:|---|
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
| `.claude/skills/pacsomatic/LICENSE` | verbatim | 1068 | `bd75c6ca96dbf29c56c1735066bbb7e2898a19701a8e5cd674bd46b27451b64c` | 1068 | `bd75c6ca96dbf29c56c1735066bbb7e2898a19701a8e5cd674bd46b27451b64c` |
| `.claude/skills/pacsomatic/references/agent-playbook.md` | verbatim | 2045 | `e57f8d5b5fb87102ca06889edbf39da6375794aac540d3b2d8c35f8b1d7e8b4e` | 2045 | `e57f8d5b5fb87102ca06889edbf39da6375794aac540d3b2d8c35f8b1d7e8b4e` |
| `.claude/skills/pacsomatic/references/config-and-output.md` | verbatim | 5984 | `6a8e29b8b1337834d438ee9db1c21da06274c3f5205ba57d02d4e7e1775c8b5e` | 5984 | `6a8e29b8b1337834d438ee9db1c21da06274c3f5205ba57d02d4e7e1775c8b5e` |
| `.claude/skills/pacsomatic/references/pacsomatic_guide.md` | verbatim | 5340 | `1e274439b7ee61ad15a81e72bd60549fd1c416bd6cca9d7442b3a79907b9bca5` | 5340 | `1e274439b7ee61ad15a81e72bd60549fd1c416bd6cca9d7442b3a79907b9bca5` |

## 6. Intentionally Excluded Upstream Skills & Files

To keep this Owner-Review PR strictly MIT-licensed, declarative, small, and free of unreviewed executable code, the following upstream directories/files at commit `c21d13b3cc2894680229ba9959a53281acb9200e` are **not** included:

- **Non-MIT candidate skills excluded in full:**
  - `skills/depmap/` (`license: CC-BY-4.0`, author Kuan-lin Huang; excluded to maintain strictly MIT-only vendored files)
  - `skills/deeptools/` (`license: BSD license` frontmatter without a bundled BSD text file; excluded due to incomplete BSD notice)
- **Executable scripts & launcher config excluded from the 3 kept MIT skills (`9` Python scripts totaling `146,617` bytes + `1` config file):**
  - `skills/scikit-survival/scripts/` (`6` Python scripts: `_common.py`, `competing_risk_cif.py`, `evaluate_survival_metrics.py`, `model_report.py`, `train_survival_model.py`, `validate_survival_csv.py`; `76,730` bytes)
  - `skills/statistical-power/scripts/` (`2` Python scripts: `power.py`, `simulate_power.py`; `33,159` bytes)
  - `skills/pacsomatic/scripts/run_pacsomatic.py` (`36,728` bytes, Nextflow/HPC job submission launcher) and `skills/pacsomatic/config.yaml` (`1,060` bytes, launcher operator reference)
- `docs/images/*.png`, `docs/skill-guides/*.md`, and `tests/*`.

## 7. Upstream Academic Citation Note

Upstream `SKILL.md` files for `scikit-survival` and `statistical-power` include a citation block referencing:
`Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026). Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents. arXiv:2609.00065. https://doi.org/10.48550/arXiv.2609.00065`
(Preserved verbatim inside the upstream `SKILL.md` body; not independently resolved via arXiv API in this import run.)
