# Pushing this repository and cutting the release

The repository, its branch history, the merge and the annotated `v3.0.0` tag
already exist locally. Pushing was not possible from the authoring session: the
Claude GitHub App has no access to this account's repositories, so every push
was refused at the credential check.

## 1. Grant access (one of these)

- Install the app: <https://github.com/apps/claude/installations/select_target>
- Or reconnect GitHub: <https://claude.ai/customize/connectors?auth_start=github&auth_start_force=1>

Not needed if you push yourself from your own machine with your own
credentials — go straight to step 2.

## 2. Create the remote and push

```bash
cd /path/to/this/repo

gh repo create xaviercallens/socrateai-tda-oncogenomics \
  --public \
  --source=. \
  --remote=origin \
  --description "Persistent homology in oncogenomics: a pre-registered negative result, with a Lean 4 formal layer"

git push -u origin main
git push origin study/g0-gate-negative-result   # optional, preserves the branch
git push origin study/followup-directions       # optional
git push origin v3.0.0 v4.0.0
```

The merge used `--no-ff`, so the branch topology survives the push and the
diagnostic chain stays legible in the history.

## 3. Cut the pre-release

```bash
gh release create v3.0.0 \
  --title "v3.0.0 — G0 gate not cleared (negative result)" \
  --notes-file docs/RELEASE-NOTES-v3.0.0.md \
  --prerelease \
  paper/en/tda_oncogenomics_v3_en.pdf \
  paper/fr/tda_hma_positioning_v3.pdf

gh release create v4.0.0 \
  --title "v4.0.0 — follow-up: from power to specificity" \
  --notes-file docs/RELEASE-NOTES-v4.0.0.md \
  --prerelease \
  paper/followup/en/tda_followup_en.pdf \
  paper/followup/fr/tda_followup_fr.pdf
```

`--prerelease` is deliberate: the Lean proofs are uncompiled, Dr Maurin has not
signed off the non-therapeutic scope, and the contributions and generative-AI
declarations are incomplete. Drop the flag once all three are closed.

## 4. Optional — link Zenodo for automatic DOIs

With the repository public, enabling it at <https://zenodo.org/account/settings/github/>
mints a DOI for every subsequent release. Note that Zenodo archives the GitHub
tarball, which is not identical to the curated deposit described in
`README-depot-zenodo.md` — decide which one you want cited.

A `.zenodo.json` sits at the repository root and will drive the metadata either
way.

## If `gh repo create` reports the name is taken

Pick another name and keep it consistent with `CITATION.cff` and the Zenodo
record.
