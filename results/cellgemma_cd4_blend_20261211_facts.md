# CellGemma blend prior on primary human CD4+ T cell knockdowns: registered result FAIL

*Written 2026-12-11 by a language model (Claude). Not human-checked. Registered test: `protocol/CELLGEMMA-BLEND-CD4-PRIMARY-PREREG.md` and the AMENDMENTS entries of 2026-12-10 and 2026-12-11. One run (07:15 to 18:17 UTC, 450 rows, exit 0, no memory breach, min free 2,973 MiB), one analysis (CPU, pinned shas). Result file sha256 prefix `84fdd44764f6d64f`.*

## Result (registered rule, not loosened)
- **Verdict: FAIL.** 150 complete evaluation knockdowns, bank of 180. Blend gain at w = 0.1: **-0.0069**, 95 % interval **[-0.0110, -0.0027]** (pass needed at least +0.0035 with the lower end above 0). The whole interval is below zero: the blend is **worse** than the bank mean alone.
- Share of knockdowns with a positive gain: 0.43. SD of the gain per knockdown: 0.0259 (the K562 planning value was 0.0155: noisier, as warned).
- Descriptive, all weights negative: w 0.2 -0.0196; 0.3 -0.0303; 0.5 -0.0441; 0.7 -0.0519; 1.0 (model alone) -0.0587 [-0.0773, -0.0400], share positive 0.32.
- **Matched null:** a model signature of a randomly chosen other knockdown gives -0.0070, i.e. **101 %** of the observed gain (empirical p 0.43). The flag at 50 % is raised: the model's knockdown-specific signal adds nothing here beyond what any signature gives.

## Reading
- In primary CD4+ T cells, a dataset not named among CellGemma's fine-tuning sets, the model's prediction does **not** help; it hurts in proportion to its weight. The small gains seen in K562 (+0.0067) and Jurkat (+0.0086; context run blend +0.0084) did not carry over.
- This is the outcome the test was built to distinguish. It fits the reading that the earlier gains came from cell lines the model may have seen (limit said in advance), but one negative test does not prove that; it also fits a mismatch of decoder (Jurkat for primary T cells), noisier 3-cell control pseudobulks, and a reference of all other knockdowns instead of non-targeting cells (limits said in advance).
- It is a valid first-stage result for the loop: the pipeline (download, build, pin, run, single analysis) worked end to end. The registered FAIL stays recorded as FAIL.

## Not done / limits
- Nothing was re-run or re-tuned. No per-donor split (donors pooled). The bulk file was not opened before the analysis.
- Same caveat as written: deposit 2025-12-18 precedes the model release; "unseen by us", not proven unseen by the model.
