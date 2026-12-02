Written 2026-12-02 by parallel orchestrator; not human-checked.
Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
- `/home/kalxav/SocrateAI-Scientific-Oncology-Epigenetics/tools/zenodo_new_version.py` (release convention check)
- `/home/kalxav/SocrateAI-Scientific-Oncology-Epigenetics/sim/ext_pr_check.py` (mechanical PR gate)
- `/home/kalxav/SocrateAI-Scientific-Oncology-Epigenetics/sim/check_ledger.py` (ledger integrity check)
- `/home/kalxav/.gemini/antigravity-cli/brain/f4fdd8ed-ef87-4a98-8c5b-5e7270753039/scratch/d18_payload/pr_files/ext_d18_master_pr_registry.json`
- `/home/kalxav/.gemini/antigravity-cli/brain/f4fdd8ed-ef87-4a98-8c5b-5e7270753039/scratch/d12_payload/d12_colab_t4_notebook.ipynb`
- `/home/kalxav/.gemini/antigravity-cli/brain/f4fdd8ed-ef87-4a98-8c5b-5e7270753039/scratch/synthesis_book/SocrateAI_Synthese_FR.pdf` & `SocrateAI_Synthesis_EN.pdf`

## Search record
- Verified SHA-256 digests and page counts of both Tectonic-compiled synthesis PDFs (`37` pages FR, `34` pages EN; `0` LaTeX errors, `0` overfull margin warnings).
- Embedded the verified `13`-cell `nbformat 4.5` Colab T4 notebook (`d12_colab_t4_notebook.ipynb`) inside `ext_d19_colab_gcp_t4_release_bundle.json` alongside GCP `n1-standard-4` + `nvidia-tesla-t4` Spot VM commands and the full `18`-branch Claude Code merge + Version 6 release checklist.
- Verified `ext_d19_*` payload against `sim/ext_pr_check.check()` (`0` failures, `FORM OK`) and `sim/check_ledger.py` (`VERDICT: ACCEPTED`).

## Opposite findings
- **Cannot directly merge `main`, open GitHub PRs, or publish a Release from this parallel container:** (1) `program/PARALLEL-SESSION-PROTOCOL.md` strictly forbids parallel sessions from modifying/merging `main`; (2) `gh auth status` reports unauthenticated GitHub CLI on this host (credentials are never bypassed); (3) `tools/zenodo_new_version.py` requires the owner's `~/.zenodo_token` and human verification of `data/VERIFICATION-SHEET.md` before any public release.
- **Partial bundled controls for CellGemma T4:** Only `23/45` perturbations (`k562`+`tahoe`) run immediately out of the box on Colab/GCP T4; `22/45` require user-supplied native controls from the `ext/D16` catalog (`GSE264667`, `GSE139944`, `GSE120575`/`GSE145281`, `slaf-project/Parse-10M`, `tahoebio/EmeraldBay`).

## Exploratory
- Provides one-command scripts (`create_all_18_prs.sh` and `gcp_t4_run_cellgemma.sh`) in scratch and full git-tracked runbooks in `results/ext_d19_*` to bridge this autonomous parallel session with Claude Code's main session, Google Colab, and GCP T4 GPU execution.
