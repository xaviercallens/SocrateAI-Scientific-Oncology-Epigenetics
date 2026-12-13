# Pre-registration (DRAFT): do CellGemma's internal representations carry knowledge of which genes have similar knockdown effects?

Written 2026-12-12 by a language model (Claude), before any model representation was extracted. Not human-checked.
**Status: drafted for owner review, not registered, not run.** Registered when the owner merges the pull request.

## Owner's words this rests on
2026-12-12: CellGemma as « une base de données ultra performante ... source de connaissance accessible via le Latent space et des approches de parcours et d'optimisation sur le latent space et des techniques vectorielles et embedding »; continue even with weak or negative results « tant qu'ils sont meilleurs que le hasard et non connaissances ». « Choisis le meilleur test sur GPU »: this is the main session's choice (step 1 of the latent-space path in `docs/MODELES-T4-ETAT-2026-12-12.md`, section 4; cheap, no generation, directly about the knowledge-base claim).

## Question
Does the geometry of the model's hidden states for a gene's knowledge-graph sentence reflect which genes have **similar observed knockdown signatures**, more than chance?

## Design (fixed now)
- **Genes:** the 392 iPSC-screen targets eligible in the knowledge graph (`sim/t4_cellgemma_ipsc.py` eligibility; bulk sha256 `d008cfa9…`, controls `d2982e93…`). All used: no model output is involved in choosing them, there is no train/test split to protect.
- **Representation (GPU, one forward pass per gene, no generation):** input `<bos>` + the gene's knowledge-graph sentence; 16-bit model as in the earlier runs (commit `6212145e…`); mean over tokens of the **middle** and the **last** hidden state. Two layers, declared now; no other layer is looked at.
- **Similarity of representations:** cosine between genes after centring across genes (the shared offset is removed). **Similarity of observed effects:** Pearson between knockdown signatures (anchored deltas, as in the blend tests) after removing the mean signature over all targets (the generic effect).
- **Statistic:** Spearman rho between the two pairwise similarity vectors (76,636 pairs). Null: **1,000 gene-label permutations** of the representation matrix (empirical one-sided p, +1 correction); 95 % interval by 200 bootstrap resamples **of genes** (pairs of the same gene dropped).
- **Pass rule (the owner's « better than chance », lenient):** a layer passes if p at most **0.025** (two layers, Bonferroni), the bootstrap interval is above 0 and rho is positive; the test passes if either layer does. NOT_EVALUABLE under 100 genes with an observed signature.
- **Baselines reported (not part of the pass rule):** hashed character-3-gram representation of the **same sentence** (no model) and random vectors; the difference rho(model) minus rho(text) is the honest measure of what the model adds beyond the words of the sentence.
- **Disclosed before registration:** a dry run of the analysis code with random stand-in representations on the real signatures gave rho -0.005 and -0.003 (p 0.91 and 0.76), i.e. the null is calibrated, and the text baseline was **rho 0.094**. The text baseline is therefore not small: a model that only mirrors the sentence's words will already show a positive rho; a pass against chance alone does **not** show knowledge beyond the text.
- **Limits written now:** one dataset (iPSC, probably not unseen by the model); sentences may mention functions shared by genes with similar effects (that is knowledge, but retrievable from the text); mean pooling is the simplest choice, not the best; a fail says nothing about other layers, poolings or prompts.

## Run (after merge and after the iPSC three-context run ends)
Frozen copy of `main`. A **smoke check** (5 genes, outputs discarded, only to confirm that hidden states are returned and the shapes) is allowed before the run; then `--embed` once (about 392 forward passes, minutes), then `--analyse` once on CPU. Floor 1,000 MiB, cap and lease as in the earlier runs. Result reported as obtained.
