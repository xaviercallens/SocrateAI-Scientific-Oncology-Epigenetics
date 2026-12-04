# Loop D84 Facts — Single-Organ & TMB-Stratified Mantel-Haenszel Chromatin-Remodeler Co-Mutation Atlas (`n = 25775` Unique Patients in `msk_met_2021`) (`ext/D84`)

> **Status:** `not human-checked` — pure descriptive single-organ, panel-coverage-verified, TMB-stratified retrieval across `25775` unique patients in `msk_met_2021` (`0` pan-cancer pooling; exact `5`-quintile TMB Mantel-Haenszel `OR_MH` + strict non-hypermutated `TMB < 10` Fisher `OR` + global BH-FDR across all `15` pairs). Applies the `D76` gene-panel standard; the TMB-stratification standard is applied in form only (see Corrections). Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: d576e1308a148427b924f6f0d5e42505f1a9e959`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `msk_met_2021` (`msk_met_2021_mutations`, `CANCER_TYPE`, `TMB_NONSYNONYMOUS`, `GENE_PANEL`, and `/gene-panels/*` coverage)
- `results/ext_d76_splicing_exclusivity_facts.md` (already merged on `main`, incorporating exact TMB-quintile & panel-coverage audit standards)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Cohort & Panel-Coverage Verification:** `25775` samples -> `25775` unique patients (`1:1`), `25775` with `TMB_NONSYNONYMOUS`; panel distribution `{'IMPACT341': 1801, 'IMPACT410': 6372, 'IMPACT468': 17602}`; gene panel coverage `ARID1A=25775`, `SMARCA4=25775`, `PBRM1=25775`, `KEAP1=25775`, `BAP1=25775`.
- **Single-Organ TMB-Stratified Results (`11/15` pairs survive global `q_BH < 0.05` strictly inside non-hypermutated `TMB < 10` tumors!):**
  - **`NSCLC:SMARCA4_vs_KEAP1` (`n_cov=4710`, `TMB<10 n=3595`):** `OR_crude=4.07102` -> **`OR_MH(5q)=2.41641`** -> **`OR(TMB<10)=5.39647`** (`both=60`, `q_BH=5.504e-19`, `CO_OCCURRING`).
  - **`NSCLC:SMARCA4_vs_STK11` (`n_cov=4710`, `TMB<10 n=3595`):** `OR_crude=3.79261` -> **`OR_MH(5q)=2.68107`** -> **`OR(TMB<10)=4.30725`** (`both=61`, `q_BH=2.0472e-15`, `CO_OCCURRING`).
  - **`NSCLC:SMARCA4_vs_EGFR` (`n_cov=4710`, `TMB<10 n=3595`):** `OR_crude=0.39608` -> **`OR_MH(5q)=0.64258`** -> **`OR(TMB<10)=0.47309`** (`both=31`, `q_BH=0.00015117`, `MUTUALLY_EXCLUSIVE`).
  - **`NSCLC:KRAS_vs_EGFR` (`n_cov=4710`, `TMB<10 n=3595`):** `OR_crude=0.03918` -> **`OR_MH(5q)=0.0477`** -> **`OR(TMB<10)=0.01813`** (`both=13`, `q_BH=1.4474e-166`, `MUTUALLY_EXCLUSIVE`).
  - **`NSCLC:STK11_vs_KEAP1` (`n_cov=4710`, `TMB<10 n=3595`):** `OR_crude=12.54298` -> **`OR_MH(5q)=8.45484`** -> **`OR(TMB<10)=23.24332`** (`both=227`, `q_BH=4.0582e-135`, `CO_OCCURRING`).
  - **`NSCLC:ARID1A_vs_TP53` (`n_cov=4710`, `TMB<10 n=3595`):** `OR_crude=2.03064` -> **`OR_MH(5q)=1.09424`** -> **`OR(TMB<10)=1.16853`** (`both=63`, `q_BH=0.44889`, `CO_OCCURRING`).
  - **`Renal:PBRM1_vs_BAP1` (`n_cov=421`, `TMB<10 n=415`):** `OR_crude=0.35532` -> **`OR_MH(5q)=0.22644`** -> **`OR(TMB<10)=0.33943`** (`both=19`, `q_BH=0.00015117`, `MUTUALLY_EXCLUSIVE`).
  - **`Renal:PBRM1_vs_VHL` (`n_cov=421`, `TMB<10 n=415`):** `OR_crude=1.34525` -> **`OR_MH(5q)=0.94171`** -> **`OR(TMB<10)=1.29294`** (`both=157`, `q_BH=0.37634`, `CO_OCCURRING`).
  - **`Renal:PBRM1_vs_SETD2` (`n_cov=421`, `TMB<10 n=415`):** `OR_crude=2.27886` -> **`OR_MH(5q)=1.41162`** -> **`OR(TMB<10)=2.30119`** (`both=70`, `q_BH=0.000252`, `CO_OCCURRING`).
  - **`Renal:BAP1_vs_VHL` (`n_cov=421`, `TMB<10 n=415`):** `OR_crude=0.81931` -> **`OR_MH(5q)=0.63416`** -> **`OR(TMB<10)=0.80471`** (`both=57`, `q_BH=0.52151`, `MUTUALLY_EXCLUSIVE`).
  - **`Endometrial:ARID1A_vs_TP53` (`n_cov=1315`, `TMB<10 n=949`):** `OR_crude=0.14998` -> **`OR_MH(5q)=0.19088`** -> **`OR(TMB<10)=0.11001`** (`both=38`, `q_BH=4.726e-37`, `MUTUALLY_EXCLUSIVE`).
  - **`Endometrial:ARID1A_vs_PIK3CA` (`n_cov=1315`, `TMB<10 n=949`):** `OR_crude=2.40913` -> **`OR_MH(5q)=1.37747`** -> **`OR(TMB<10)=1.8688`** (`both=119`, `q_BH=0.00012506`, `CO_OCCURRING`).
  - **`Endometrial:ARID1A_vs_PTEN` (`n_cov=1315`, `TMB<10 n=949`):** `OR_crude=10.70935` -> **`OR_MH(5q)=3.8819`** -> **`OR(TMB<10)=6.84143`** (`both=156`, `q_BH=1.0747e-31`, `CO_OCCURRING`).
  - **`Colorectal:BRAF_vs_KRAS` (`n_cov=3548`, `TMB<10 n=2953`):** `OR_crude=0.13751` -> **`OR_MH(5q)=0.096`** -> **`OR(TMB<10)=0.12847`** (`both=19`, `q_BH=1.502e-25`, `MUTUALLY_EXCLUSIVE`).
  - **`Colorectal:ARID1A_vs_TP53` (`n_cov=3548`, `TMB<10 n=2953`):** `OR_crude=0.30124` -> **`OR_MH(5q)=0.52032`** -> **`OR(TMB<10)=0.7495`** (`both=92`, `q_BH=0.21975`, `MUTUALLY_EXCLUSIVE`).
- **Reproducibility:** Standalone Python script (`run_d84_tmb_stratified_mh_chromatin_25k_mskmet.py`, `sha256 = 91ca389ae13cbd3b245e1849350dfa06ef207ecb54af46475999c9b715f89101`) embedded verbatim in JSON.

## Opposite findings

- **Hypermutator TMB inflation is clearly exposed when comparing `OR_crude` vs `OR_MH(5q)` vs `OR(TMB<10)`:** In `Colorectal` (`ARID1A~TP53`), `Endometrial` (`ARID1A~PIK3CA`, `ARID1A~PTEN`), and `NSCLC` (`ARID1A~TP53`), high-TMB/MSI tumors substantially shift crude odds ratios relative to `TMB < 10` non-hypermutated strata — confirming why crude co-mutation ORs should never be reported without TMB stratification.
- **Genomic mutual exclusivity or co-occurrence is strictly observational co-mutation structure, NOT perturbation/viability synthetic lethality:** Even pairs that persist under `TMB < 10` and `5`-quintile MH (`Renal PBRM1~BAP1`, `NSCLC SMARCA4~KEAP1`, `NSCLC SMARCA4~EGFR`, `Endometrial ARID1A~TP53`) reflect clonal evolution / subtype architecture and require functional perturbation tests to establish dependency.

## Exploratory

- All outputs in `results/ext_d84_*` are `not human-checked` pure descriptive single-organ genomics retrieval outputs; none are verdicts or clinical guidance.

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Independent live recomputation from public cBioPortal reproduced every value exactly: 25,775 samples from 25,775 distinct patients (one each), the panel distribution, and all 15 pairs' crude, pooled and low-burden odds ratios with their p and q values. The panel lookup was repeated independently: all 14 genes are on all three panels, so the coverage figure is real. (The script's coverage expression treats a failed panel lookup as full coverage; it does not fire here, but it is a silent-pass fallback.)
- The pooled odds ratio should not be read as an adjusted estimate: the strata are strongly heterogeneous and cross 1 in 7 of the 15 pairs, and no homogeneity test, interval or p-value was computed for it. Examples of the per-quintile values: renal PBRM1 against VHL 0.82, 0.43, 0.26, 1.92, 4.33 pooled to 0.94; endometrial ARID1A against PTEN 2.64, 2.65, 5.87, 4.73, 0.39 pooled to 3.88; NSCLC ARID1A against TP53 0.28, 0.69, 0.65, 1.69, 1.29 pooled to 1.09. Where the direction is stable the magnitude still spans three- to sevenfold.
- The burden used for stratification counts the two mutations under test, so stratifying on it is partly conditioning on a collider and the shrinkage from crude to pooled is not all confounding. Recomputing the same stratification on a burden with each pair's own two genes removed: SMARCA4 against KEAP1 2.42 to 2.94; SMARCA4 against STK11 2.68 to 3.23; STK11 against KEAP1 8.45 to 10.02; ARID1A against TP53 1.09 to 1.37. The clearest sign is that the lowest-burden stratum contains no double mutants by construction for both SMARCA4 pairs, and becomes 8.9 and 10.6 once the two genes are removed. All seven co-occurring pairs shrink, which is the expected direction of this bias.
- A single organ is not a single histology, and two endometrial results are largely pooled-histology artifacts: stratifying by detailed subtype inside the low-burden stratum moves ARID1A against TP53 from 0.110 to 0.262 and ARID1A against PTEN from 6.84 to 3.03. The other flagship pairs are not subtype artifacts (NSCLC SMARCA4 pairs and the colorectal BRAF-KRAS pair barely move), and all 415 low-burden renal cases are clear-cell, so that pair needs no subtype adjustment.
- Thirty p-values were computed, not 15 (a crude and a low-burden test for each pair), with the correction applied separately inside each family of 15; the pooled odds ratio has no p-value. The 11 of 15 figure is therefore a within-family count. No TBP-style null is included.
- Four pairs carry a direction label without statistical support and should read as not distinguished: NSCLC ARID1A against TP53 (q 0.45), renal PBRM1 against VHL (q 0.38), renal BAP1 against VHL (q 0.52), colorectal ARID1A against TP53 (q 0.22). The cohort is metastasis-enriched (15,632 primary and 10,143 metastatic samples), so these are not population frequencies.
