# CellGemma blend prior on human iPSC knockdowns (targeted CRISPRi screen, day 3): registered result FAIL

*Written 2026-12-12 by a language model (Claude). Not human-checked. Registered test: `protocol/CELLGEMMA-BLEND-IPSC-PRIMARY-PREREG.md` and the AMENDMENTS entries of 2026-12-11. One run (450 rows, decoder `vcc`, real non-targeting reference; 2026-12-11 18:33 to 2026-12-12 11:10 UTC; exit 0; no memory breach; **resumed from per-row checkpoints after two VM reboots (Spot preemption) and one planned second leg**, same code and pins), one analysis (CPU, pinned shas). Result file sha256 prefix `a607f8544e1c3921`.*

## Result (registered rule, not loosened)
- **Verdict: FAIL.** 150 complete evaluation knockdowns, bank of 180 (392 eligible in the knowledge graph). Blend gain at w = 0.1: **-0.0093**, 95 % interval **[-0.0140, -0.0044]** (pass needed at least +0.0035 with the lower end above 0). The blend is **worse** than the bank mean alone.
- Share of knockdowns with a positive gain: 0.33. SD of the gain per knockdown: 0.0299 (K562 planning value 0.0155).
- Descriptive, worse as the weight grows: w 0.2 -0.0412; 0.3 -0.0769; 0.5 -0.1303; 0.7 -0.1621; 1.0 (model alone) **-0.1891** [-0.2051, -0.1725], share positive 0.04.
- **Matched null:** a model signature of a randomly chosen other knockdown gives a gain of -0.0146 (SD 0.0003), i.e. **worse** than the real prediction (-0.0093); empirical p 0.005. The "share of gain" is 157 % and the 50 % flag is raised only because both numbers are negative: read it as "the real prediction is better than a random one (p 0.005), but both are below the bank mean".

## Reading
- Third registered blend test in a row outside the K562 / Jurkat lines to fail with the same sign: CD4+ T cells (-0.0069), iPSC (-0.0093). The small gains seen in K562 (+0.0067) and Jurkat (+0.0086) do not carry to cells where the reference is closer to unseen data.
- Unlike CD4+, here the model prediction carries **some knockdown-specific information** (better than a random signature, p 0.005), but far too little to help: model alone is 0.19 below the bank mean in correlation, and only 4 % of knockdowns have the model above it.
- Plausible reasons (not tested, written in advance as limits): a screen of 444 genes chosen for strong trans effects, so the bank mean is already a strong predictor; decoder `vcc` built for another hESC context; 34 lines pooled at day 3. One negative result does not isolate a cause.
- For the loop, a valid first-stage result: the pipeline (build, pin, run through two preemptions, single analysis) works. The registered FAIL stays recorded as FAIL.

## Not done / limits
- Nothing was re-run or re-tuned; the bulk file was not opened before the analysis. No per-line split (lines pooled).
- Same caveat as written: deposit 2025-10 (article 2025-12-01), before the model release; "unseen by us", not proven unseen by the model.
