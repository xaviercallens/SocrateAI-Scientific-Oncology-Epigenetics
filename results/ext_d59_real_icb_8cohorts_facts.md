# Loop D59 Facts — Layer AGIR-2: Real Immunotherapy (ICB) Response Across `8` Published Cohorts (`ext/D59`)

> **Status:** `not human-checked` — pure descriptive retrospective evaluation of SocrateAI composite scores (not pre-registered; defined in earlier merged D4x files) (zero model fitting) against real clinical tumor responses (`CR/PR` vs `SD/PD`, `DCB`, `PFS`, `12-month OS`) across `6` harmonized `iAtlas` RNA-seq ICB cohorts (`n = 1023` samples) and `2` MSK genomic ICB cohorts (`nsclc_pd1_msk_2018 n = 240`, `tmb_mskcc_2018 n = 1661`). Strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 15c92524cdeea301c5250e92504bfcd2e7664045`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `blca_iatlas_imvigor210_2017`, `mel_iatlas_liu_2019`, `mel_iatlas_gide_2019`, `mel_iatlas_riaz_nivolumab_2017`, `rcc_iatlas_immotion150_2018`, `paad_iatlas_prince_2022`, `nsclc_pd1_msk_2018`, `tmb_mskcc_2018`
- `results/ext_d58_autoresearch_wave6_agir.json (not on main when reviewed; not opened by the script)` (Wave-6 AGIR screening candidates `A01`–`A11`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — `6` Harmonized `iAtlas` RNA-seq ICB Cohorts (`AUROC = P(Responder > Non-Responder)`):**
  - `Bladder_IMvigor210` (`n_RECIST = 298`, `R = 68`, `NR = 230`): `CXCL9:SPP1 AUROC = 0.63945` (`p = 0.00047771`), `CXCL9 = 0.64274` (`p = 0.00034962`), `CD8A = 0.58539`, `Stroma = 0.45134`, `Lactate = 0.45422`, `TBP = 0.52206`.
  - `Melanoma_Liu2019` (`n_RECIST = 122`, `R = 48`, `NR = 74`): `CXCL9:SPP1 AUROC = 0.57264` (`p = 0.17717`), `CXCL9 = 0.56926` (`p = 0.19822`), `CD8A = 0.49803`, `Stroma = 0.53857`, `Lactate = 0.55715`, `TBP = 0.4786`.
  - `Melanoma_Gide2019` (`n_RECIST = 91`, `R = 49`, `NR = 42`): `CXCL9:SPP1 AUROC = 0.76482` (`p = 1.4587e-05`), `CXCL9 = 0.80758` (`p = 4.7684e-07`), `CD8A = 0.8139`, `Stroma = 0.47716`, `Lactate = 0.58601`, `TBP = 0.50632`.
  - `Melanoma_Riaz2017` (`n_RECIST = 98`, `R = 20`, `NR = 78`): `CXCL9:SPP1 AUROC = 0.61603` (`p = 0.11159`), `CXCL9 = 0.59551` (`p = 0.19054`), `CD8A = 0.68205`, `Stroma = 0.56731`, `Lactate = 0.51795`, `TBP = 0.63526`.
  - `Renal_IMmotion150` (`n_RECIST = 247`, `R = 72`, `NR = 175`): `CXCL9:SPP1 AUROC = 0.60492` (`p = 0.0096064`), `CXCL9 = 0.5969` (`p = 0.016768`), `CD8A = 0.61111`, `Stroma = 0.47468`, `Lactate = 0.52889`, `TBP = 0.5531`.
  - `Pancreas_Prince2022` (`n_RECIST = 85`, `R = 38`, `NR = 47`): `CXCL9:SPP1 AUROC = 0.6243` (`p = 0.05025`), `CXCL9 = 0.56383` (`p = 0.31575`), `CD8A = 0.64838`, `Stroma = 0.40202`, `Lactate = 0.33819`, `TBP = 0.528`.
- **Part B — `2` Landmark MSK Genomic ICB Cohorts:**
  - **`nsclc_pd1_msk_2018` (Rizvi *JCO* 2018, `n = 240`, anti-PD-1 NSCLC `DCB` & `PFS`):**
    - `TMB` benchmark (`DCB YES vs NO`): `AUROC = 0.61204` (`p = 0.0072542`).
    - `STK11` mut: `DCB rate = 0.23077` (`12/52`) vs WT `0.32571` (`OR = 0.62105`, `p = 0.23067`; median PFS `2.57` vs `3.5` mo, `p = 0.3505`).
    - `KEAP1/NFE2L2` mut: `DCB rate = 0.32787` vs WT `0.29518` (`OR = 1.16476`, `p = 0.62934`; median PFS `2.5` vs `3.43` mo).
    - `STK11 or KEAP1/NFE2L2`: `DCB rate = 0.30233` vs WT `0.30496` (`OR = 0.9876`, `p = 1.0`, median PFS `2.685` vs `3.485` mo, `p = 0.6558`).
    - `KRAS + STK11`: `DCB rate = 0.2` (`6/30`) vs rest `0.3198` (`OR = 0.53175`, `p = 0.20812`).
    - `CDKN2A` homdel: `DCB rate = 0.19048` vs WT `0.31553` (`OR = 0.51041`, `p = 0.32133`).
  - **`tmb_mskcc_2018` (Samstein *Nat Genet* 2019, `n = 1661`, 12-month ICB `OS`):**
    - Pan-cancer `TMB` top-quartile benchmark: 12-mo OS `0.68546` vs `0.50958` (`gap = 17.588 pp`, `OR = 2.09732`, `p = 1.2785e-08`).
    - `NSCLC` (`n = 350`): `STK11` 12-mo OS gap `-6.801 pp` (`p = 0.33713`), `KEAP1/NFE2L2` `-8.656 pp` (`p = 0.19523`), `STK11 or KEAP1/NFE2L2` `-3.586 pp` (`OR = 0.8654`, `p = 0.55699`).
    - `Melanoma` (`n = 320`) `B2M/JAK1/2`: `n_mut = 22`, 12-mo OS gap `-4.578 pp` (`p = 0.60433`).
- **Reproducibility:** Standalone Python script (`run_d59_real_icb_8cohorts_response.py`, `sha256 = f2a86524f0c8ad5cd7e9ee571846193f8ef3bdc141ee3db5645dc037ae926ce6`) embedded verbatim in JSON.

## Opposite findings

- **Single-arm ICB separation cannot distinguish treatment-predictive interaction from baseline prognostic effect:** All `8` cohorts are single-arm or pooled retrospective ICB datasets without a randomized non-ICB control arm.
- **Potential patient overlap between the two MSK NSCLC cohorts (`nsclc_pd1_msk_2018` and `tmb_mskcc_2018` NSCLC):** Both come from MSK-IMPACT ICB registries and are reported strictly separately rather than summed as independent patient counts.
- **Strong organ heterogeneity in ICB transcriptomic response:** Whereas `CXCL9` and `CXCL9:SPP1` separate responders cleanly in inflamed cohorts (`IMvigor210`, `Gide`, `Riaz`, `Liu`), immunologically distinct or chemo-immunotherapy cohorts (`IMmotion150` RCC, `Prince` PAAD) can show attenuated or null single-biomarker separation, and `B2M/JAK1/2` sample counts in single-organ MSK subsets are modest.

## Exploratory

- All outputs in `results/ext_d59_*` are `not human-checked` pure descriptive retrospective ICB retrieval outputs; none are clinical recommendations or verdicts.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- Live recomputation matched all values checked (responder = cBioPortal RESPONSE CR/PR vs SD/PD; IMvigor210, Gide, Riaz, Prince AUROCs; TMB 12-month OS gap 17.588 pp; NSCLC STK11 and KEAP1/NFE2L2 gaps; Rizvi TMB 0.61204). Rizvi STK11-mutant is 12 of 52 in the facts and 12 yes / 40 no in the reviewer's count; the denominator was not reconciled. Script sha256 recomputes.
- 'frozen' and 'validation' are the writer's words: the composite scores were never registered, so no frozen-biomarker or validation claim is made here.
- 211 of the 240 `nsclc_pd1_msk_2018` patient IDs also appear in `tmb_mskcc_2018` (88%): these two are not independent cohorts and the summed 2,924 double-counts. Overlap among the six iAtlas cohorts could not be checked by ID.
- CXCL9 and CD8A correlate strongly (Spearman 0.57 to 0.88), so they are one T-cell axis, not two findings; SPP1 does not improve on CXCL9 alone (IMvigor210 0.639 vs 0.643; Gide 0.765 vs 0.808). In Liu and Riaz CXCL9:SPP1 does not separate responders (p 0.11 to 0.20) and IMmotion150 (p 0.0096) is modest; 'separate responders cleanly' does not apply to them. Nothing in the file supports 'chemo-immunotherapy' for Prince.
- About 68 uncorrected tests; EZH2, YTHDF1, B2M/JAK in Rizvi and bladder B2M/JAK were computed and not reported. At Bonferroni 7.4e-4 only IMvigor210 CXCL9 and CXCL9:SPP1, Gide and the pan-cancer TMB gap survive. All cohorts are single-arm, so prognostic and predictive effects are not separated; mutation calls are any non-silent type.
