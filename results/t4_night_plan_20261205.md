# Plan for the end of the night, 2026-12-05/06

Written about 20:30 UTC by a language model (Claude), before any result of the two
observed-data runs has been looked at. Not human-checked. Owner's words:
« prevoit du travail aussi apres 4h20 pour aller plus loin que les mesures sur les
derniers PRs et amelioration du github repo et la modelisaiton ».

## GPU (no GPU work after 04:00 UTC)
1. Observed-data run (`obs_60cedad`), 19:52 to about 00:45 UTC.
2. Follow-up, control cells 1 and 2 (`obscells_9c10921`), about 00:45 to 03:20 UTC.

## After the GPU, CPU only
3. Facts files for both runs, leading with the wrong-knockdown rival (review
   instruction 22-3), then the prompt echo, then the mean shift.
4. Exploratory analyses, declared here before any result and labelled
   EXPLORATORY in the facts file (no test, no threshold):
   - r(model) minus r(mean shift) by knockdown class, classes fixed by gene-symbol
     prefix: cytosolic ribosome (`RPL`, `RPS`), mitochondrial ribosome (`MRPL`,
     `MRPS`), complex I (`NDUF`), proteasome (`PSM`), RNA polymerase (`POLR`),
     everything else;
   - the same difference against the knockdown's observed effect size (norm of
     its observed delta) and against its number of cells;
   - the share of the model's 250 named genes that appear in the prompt's own
     knowledge-graph sentence.
5. Pull request `#142` (draft, stays a draft): description updated with tonight's
   runs; `pytest` re-run first (`sim/test_t4_cellgemma_selftests.py`,
   `sim/test_score_pearson_delta.py`).
6. Repository: fix the KL aligned-support bug noted in `sim/t4_cellgemma_fidelity.py`,
   with a test, if it can be done without changing any recorded result.
7. Morning report for the owner, with the open decisions.

Nothing here merges anything or changes a committed gate.
