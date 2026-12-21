# Pre-Registration — Loop 16: Formal & Prospective Multi-Factor Validation of Lifestyle, Psychosocial, Environmental & Socioeconomic Cancer Factors (CDC NHANES 2005–2014 Linked NDI Mortality, 5 Biennial Waves)

*Pre-registered 2026-12-21 by a language model (Antigravity / Gemini) **strictly BEFORE downloading any CDC NHANES `.xpt` or NCHS mortality `.dat` file**. **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*

## 1. Scientific Motivation & Literature Anchor (`[L]`)

Intuitive modifiable, psychosocial, environmental, and socioeconomic factors are frequently grouped together in public discourse on cancer risk, yet peer-reviewed epidemiology shows sharply different levels of independent causal support once **smoking, socioeconomic status, age, and reverse causation (occult pre-existing cancer)** are controlled:
- **Modifiable PAF benchmark**: Islami *et al.*, *CA Cancer J Clin* 2024 (`PMID:38990124`, `DOI:10.3322/caac.21858`) — smoking (~19.3% cases / ~28.5% deaths) and excess body weight (~7.6% cases / ~7.3% deaths) dominate modifiable US cancer burden, followed by alcohol (~5.4%), UV, physical inactivity, and diet.
- **Depression & anxiety — null after behavioral adjustment**: van Tuijl *et al.*, *Cancer* 2023 (`PMID:37545248`, `DOI:10.1002/cncr.34853`, IPD meta-analysis `n = 319,613`) & *Psychol Med* 2024 (`PMID:38680088`) — no independent association with overall, breast, prostate, or colorectal cancer; apparent lung/smoking-related associations attenuate substantially upon smoking & health-behavior adjustment.
- **Ultra-processed foods (UPF)**: Isaksen *et al.*, *Clin Nutr* 2023 (`PMID:37087831`), *Am J Gastroenterol* 2024 (`PMID:38832708`), *Lancet Reg Health Eur* 2023 (`PMID:38115963`) — modest positive associations (`HR ~ 1.07–1.25`), partially confounded by BMI and SES.
- **Social isolation & loneliness**: *BMC Public Health* Oct 2025 (`PMID:41034855`) & UK Biobank *J Affect Disord* Apr 2026 (`PMID:41453665`) — moderate associations with cancer mortality/prognosis, partly mediated by smoking, low SES, and delayed care.
- **Low income / socioeconomic inequality**: *Med* 2024 (`PMID:38761802`), *Int J Surg* Dec 2025 (`PMID:40773261`) — strong cancer mortality gradient driven by both smoking/comorbidities and healthcare access.
- **Environmental chemicals (heavy metals / PFAS / air pollution)**: IARC Group 1 Cadmium, Group 2A Lead, PFAS (`PMID:37884429`, `PMID:39255941`), air pollution (`PMID:37277094`).

## 2. Dataset & Design (Strictly Locked Prior to Download)

- **Official source**: CDC NHANES Public Data Files (5 consecutive biennial waves: `D` 2005–06, `E` 2007–08, `F` 2009–10, `G` 2011–12, `H` 2013–14) linked to **NCHS Public-Use Linked Mortality Files (through Dec 31, 2019)**.
- **Study population**: Adults aged `20` to `79` years (`RIDAGEYR` in `[20, 79]`), `ELIGSTAT == 1`, non-missing `PERMTH_INT > 0`, **excluding self-reported baseline cancer diagnosis (`MCQ220 == 1`)** in the primary prospective analysis to mitigate prevalent-cancer reverse causation.
- **Primary endpoint**: Prospective **cancer mortality** (`MORTSTAT == 1` AND `UCOD_LEADING == 2`, malignant neoplasms), time-to-event in person-months (`PERMTH_INT`), analyzed via **Breslow multivariable Cox proportional hazards regression** (pure Python stdlib, Newton–Raphson with exact Wald SE/95% CI/p-value).
- **Sensitivity analyses**:
  1. **2-year reverse-causation landmark**: exclude all participants with `PERMTH_INT <= 24` months (removes deaths from occult undiagnosed cancer already present at exam).
  2. **Out-of-time external transfer**: freeze Cox linear predictor on **Waves 2005–2010 (`D, E, F`)** and evaluate blindly on **Waves 2011–2014 (`G, H`)** (`Harrell's C-index` vs plain `Age + Sex + Race` baseline, 1,000 paired bootstrap draws).
- **Two nested adjustment models for EVERY factor**:
  - **Model 1 (Demographic-adjusted)**: `Factor + Age + Sex + Race/Ethnicity (non-Hispanic White vs Black vs Hispanic/Other) + Survey Wave`.
  - **Model 2 (Full Simultaneous Exposome Model)**: ALL core factors entered **simultaneously** (`Age + Sex + Race + Wave + Current Smoking + Former Smoking + log1p(Cotinine) + BMI>=30 + BMI<20 + POOR_DIET_4 + PHQ9>=10 + Unmarried/Alone + LowIncome (INDFMPIR<1.3) + log(Cadmium) + log(Lead) + HeavyAlcohol`), measuring **exact attenuation (`% log-HR reduction`)** when smoking, cotinine, BMI, and income are controlled!

## 3. Exact Pre-Registered Variable Definitions

1. **Tabac**: `curr_smk` (`SMQ020==1` & `SMQ040 in {1,2}`), `form_smk` (`SMQ020==1` & `SMQ040==3`), and objective **`log_cot`** (`log1p(LBXCOT)` in ng/mL; `LBXCOT >= 10` active tobacco exposure).
2. **Surpoids / Obésité**: `obese` (`BMXBMI >= 30`), `underweight` (`BMXBMI < 20`, explicitly separated to prevent U-shaped cachexia confounding!), plus `waist_z` (`z(BMXWAIST)`).
3. **Mauvaise nourriture / profil ultra-transformé (`POOR_DIET_4`)**: From 24h recall `DR1TOT` (`DR1TKCAL >= 400` & `<= 8000` valid recalls): equal-weight standardized composite `z(DR1TSUGR/DR1TKCAL) + z(DR1TSFAT/DR1TKCAL) + z(DR1TSODI/DR1TKCAL) - z(DR1TFIBE/DR1TKCAL)` (divided by 4, then z-scored). *Honest disclosure*: nutrient-density processed-diet proxy, not NOVA food-level classification.
4. **Dépression / stress psychologique**: Validated `PHQ-9` sum of `DPQ010..DPQ090` (items `0..3`, requiring `>=7/9` answered, prorated to 9 items): binary `dep_phq10` (`PHQ-9 >= 10`, moderate-to-severe) and continuous `phq9_z`.
5. **Solitude / manque de lien social**:
   - Full 5-wave (2005–2014): `unmarried_alone` (`DMDMARTL in {2,3,4,5}` vs `{1,6}` married/living with partner).
   - Dedicated 2-wave (2005–2008, `SSQ_D/E`): `no_emo_support` (`SSQ011 == 2`, no one to count on for emotional support) and `low_friends` (`SSQ061 <= 1`, ≤ 1 close friend).
6. **Revenu bas (Low Income / SES)**: `low_income` (`INDFMPIR < 1.3`, federal poverty/SNAP threshold) and continuous `neg_pir_z` (`-z(INDFMPIR)`).
7. **Exposition aux produits chimiques / métaux lourds**: Objective blood **Cadmium** (`log_cd = z(log(LBXBCD))`, IARC Group 1) and blood **Lead** (`log_pb = z(log(LBXBPB))`, IARC Group 2A).
8. **Alcool**: `heavy_alc` (`ALQ130 >= 3` drinks/drinking day vs `<3` or abstainer `ALQ101==2` / `ALQ110==2`), continuity check against prior AureliaDB `C-029` (`HR = 0.96`).

## 4. Pre-Registered Hypotheses (`E1`–`E10`) & Decision Rules

Bonferroni-protected family alpha across the 8 factor tests (`E1`–`E8`) is **`alpha = 0.00625`** (`0.05 / 8`, two-sided Wald `p < 0.00625` in the specified model).

| ID | Factor | Pre-Registered Claim | Exact Confirmation Rule |
|---|---|---|---|
| **E1** | **Tabac (Smoking + Cotinine)** | Strongest independent modifiable driver of prospective cancer death | In BOTH Model 1 AND Model 2 (and 2-yr landmark), `curr_smk` `HR >= 1.80` (`p < 0.00625`) AND `log_cot` Model 1 `HR > 1.25` (`p < 0.00625`). |
| **E2** | **Surpoids / Obésité (`BMI >= 30`, `Waist`)** | Positive obesity/adiposity cancer mortality signal once underweight/occult cachexia is separated | In Model 2 (adjusted for smoking/SES & separating `BMI < 20`) AND 2-yr landmark, `obese (BMI >= 30)` OR `waist_z` has `HR > 1.0` with `p < 0.00625` (honest test — may be modest/null on all-cancer mortality due to non-obesity cancers!). |
| **E3** | **Mauvaise nourriture (`POOR_DIET_4`)** | Higher processed-style nutrient profile (`POOR_DIET_4`) independently predicts cancer mortality beyond smoking, BMI & income | Model 2 `HR > 1.0` with `p < 0.00625` (also reporting Model 1 unadjusted-for-SES/smoking HR and attenuation %). |
| **E4** | **Dépression (`PHQ-9 >= 10`) — van Tuijl 2023/2024 Replay** | Direct test of whether depression independently predicts cancer mortality OR collapses after adjusting for smoking, BMI & income | **Independent effect** confirmed ONLY if Model 2 AND 2-yr landmark `dep_phq10` (or `phq9_z`) maintains `HR > 1.0` at `p < 0.00625` (if Model 1 is positive and Model 2 collapses `p >= 0.00625`, honestly recorded `NOT_CONFIRMED` as behavioral confounding, replicating van Tuijl 2023/2024!). |
| **E5** | **Solitude / manque de lien social (`Unmarried` + `SSQ`)** | Direct test of independent social isolation cancer mortality risk beyond smoking, income & depression | Model 2 `unmarried_alone` (5-wave) OR `no_emo_support` (2-wave `SSQ`) maintains `HR > 1.0` at `p < 0.00625` (also reporting Model 1 HR & attenuation %). |
| **E6** | **Revenu bas (`INDFMPIR < 1.3` / `-INDFMPIR`)** | Low income carries a robust prospective cancer mortality gradient that partially survives smoking/BMI adjustment | Model 1 `low_income` `HR > 1.25` (`p < 0.00625`) AND Model 2 `low_income` (or `neg_pir_z`) remains `HR > 1.0` (`p < 0.00625`), with explicit `% attenuation` reported. |
| **E7** | **Produits chimiques / métaux lourds (Blood Cadmium & Lead)** | Objective blood Cadmium (`log_cd`) or Lead (`log_pb`) predicts cancer mortality even after adjusting for smoking AND serum cotinine | Model 2 (adjusted for `curr_smk`, `form_smk`, AND `log_cot` + SES + BMI) maintains `HR > 1.0` at `p < 0.00625` for `log_cd` OR `log_pb` (with explicit Model 1 → Model 2 tobacco-attenuation % reported!). |
| **E8** | **Alcool (`heavy_alc`, continuity vs `C-029` & Loop 15)** | Tests whether self-reported heavy drinking predicts pooled all-cancer mortality in NHANES 2005–2014 | Model 2 `heavy_alc` `HR > 1.0` at `p < 0.00625` (if null, replicates AureliaDB `C-029` `HR=0.96` showing pooled all-cancer noise vs Loop 15 site-specific OPSCC `OR=2.01`!). |
| **E9** | **Out-of-Time Prospective Transfer (`2005–2010 -> 2011–2014`)** | Frozen Model 2 exposome Cox score trained ONLY on Waves D–F improves prospective cancer death discrimination on unseen Waves G–H over plain `Age + Sex + Race` | Held-out Waves G–H `delta_C = C(Exposome) - C(Age+Sex+Race) > 0` with 1,000-draw paired bootstrap 95% CI lower bound `> 0` AND `p_boot_1s < 0.025`. |
| **E10** | **Controls, Confounding Matrix & 20/20 Lean 4 Oracle** | Exact SHA-256 provenance of all 53 CDC files; positive controls (Age `HR > 1.07/yr`, Smoking↔Cotinine `AUROC >= 0.90`); low-income clustering with smoking/depression/BMI/poor-diet (`p < 0.001`); and `20/20` numerical oracle for `lean/ExposomeCancerModel.lean` | ALL 4 sub-checks pass simultaneously. |
