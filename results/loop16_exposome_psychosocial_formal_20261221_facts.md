# Loop 16 Results — Formal & Prospective Multi-Factor Validation of Lifestyle, Psychosocial, Environmental & Socioeconomic Cancer Factors (CDC NHANES 2005–2014)

*Generated deterministically by `sim/loop16_exposome_psychosocial_formal_replay.py` against pre-registration `protocol/PREREG-LOOP16-EXPOSOME-PSYCHOSOCIAL-FORMAL-2026-12-21.md` (commit `371cce9`). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*

Overall verdict is **MIXED** (**2/10 CONFIRMED**) across `24359` cancer-free US adults aged 20–79 (`497` prospective NDI cancer deaths across 5 NHANES waves `D–H`, 2005–2014; full simultaneous Model 2 with heavy metals: `n = 14437`, `258` cancer deaths; full 5-wave Model 2 without metals subsample: `n = 16123`, `275` cancer deaths; 2-year reverse-causation landmark: `n = 14332`, `239` deaths) plus the 20-theorem numerical oracle for `lean/ExposomeCancerModel.lean`.

## 1. Pre-Registered Hypotheses Summary (`E1`–`E10`; Bonferroni `alpha = 0.00625` across `E1`–`E8`)

| ID | Intuitive Factor | Model 1 (Demo-Adj.) HR (`p`) | Model 2 (Full Simultaneous) HR `[95% CI]` (`p`) | 2-Yr Landmark HR (`p`) / Attenuation | Verdict |
|---|---|---|---|---|---|
| **E1** | **Tabac** (`curr_smk` + `log_cot`) | `curr_smk HR=2.757` (`p=5.55e-11`); `cot HR=1.567` (`p=1.73e-15`) | `HR=0.692` `[0.402, 1.190]` (`p=0.1833`; no-met `HR=1.122`) | `LM24 HR=0.660` (`p=0.1550`) | **NOT_CONFIRMED** |
| **E2** | **Surpoids / Obésité** (`BMI>=30`, `Waist`) | `obese HR=1.098` (`p=0.4800`); `waist HR=1.097` (`p=0.2126`) | `obese HR=1.204` `[0.925, 1.569]` (`p=0.1680`); `waist HR=1.149` (`p=0.0673`) | `LM24 obese=1.254` (`p=0.1053`); `waist=1.182` (`p=0.0326`) | **NOT_CONFIRMED** |
| **E3** | **Mauvaise nourriture** (`POOR_DIET_4`) | `HR=1.025` (`p=0.6970`) | `HR=0.972` `[0.860, 1.098]` (`p=0.6459`; no-met `HR=0.921`) | `LM24 HR=0.953` (`p=0.4598`); atten `217.2%` | **NOT_CONFIRMED** |
| **E4** | **Dépression** (`PHQ-9>=10` / `phq9_z`) | `dep10 HR=1.354` (`p=0.1871`); `phq9 HR=1.124` (`p=0.0738`) | `dep10 HR=0.991` `[0.625, 1.570]` (`p=0.9691`); `phq9 HR=0.995` (`p=0.9366`) | `LM24 dep10=1.038` (`p=0.8771`); atten `103.0%` / `104.7%` | **NOT_CONFIRMED** |
| **E5** | **Solitude / Isolement** (`Unmarried` + `SSQ`) | `unm HR=1.550` (`p=0.0008`); `SSQ no_emo HR=1.729` (`p=0.0050`) | `unm HR=1.204` `[0.919, 1.576]` (`p=0.1780`); `SSQ M2 HR=1.739` (`p=0.0252`) | `LM24 unm=1.196` (`p=0.2114`); atten `57.7%` | **NOT_CONFIRMED** |
| **E6** | **Revenu bas** (`INDFMPIR<1.3` / `-PIR`) | `low_inc HR=1.827` (`p=6.05e-06`); `-PIR HR=1.356` (`p=1.24e-05`) | `low_inc HR=1.431` `[1.085, 1.889]` (`p=0.0113`); `-PIR HR=1.171` (`p=0.0324`) | `LM24 low_inc=1.344` (`p=0.0460`); atten `40.5%` / `48.1%` | **NOT_CONFIRMED** |
| **E7** | **Produits toxiques** (Cadmium & Lead) | `Cd HR=1.693` (`p=2.96e-17`); `Pb HR=1.250` (`p=0.0029`) | `Cd HR=1.451` `[1.209, 1.743]` (`p=6.66e-05`); `Pb HR=0.979` (`p=0.8001`) | `LM24 Cd=1.486` (`p=4.49e-05`); Cd atten `29.3%` | **CONFIRMED** |
| **E8** | **Alcool** (`heavy_alc`, continuité `C-029`) | `HR=1.457` (`p=0.0154`) | `HR=1.034` `[0.751, 1.423]` (`p=0.8402`; no-met `HR=1.086`) | `LM24 HR=1.079` (`p=0.6551`) | **NOT_CONFIRMED** |
| **E9** | **Transfert hors-temps** (`2005–2010 → 2011–2014`) | Train `n=9808` (`209` ev) → Test `n=6315` (`66` ev) | `C_full=0.8252` vs `C_base(Age+Sex+Race)=0.8057` (`delta_C=+0.0195`, `[-0.0070, +0.0482]`) | `p_boot_1s=0.0879` (`1000` draws) | **NOT_CONFIRMED** |
| **E10** | **Contrôles, confusion & oracle Lean 4** | Files `52/52`; Age `HR=1.0846/yr`; Cotinine↔Smoking `AUROC=0.96114` | Low-income Spearman: smk `+0.196`, dep `+0.176`, bmi `+0.035`, diet `+0.059` | Lean oracle `20/20` PASS | **CONFIRMED** |

## 2. Exploratory Context: Cancer Mortality vs All-Cause Mortality (Same Model 2 Cohort)

On the exact same `n = 14437` adults (`1061` all-cause deaths vs `258` cancer deaths), comparing Model 2 **cancer mortality** against **all-cause mortality** clarifies which psychosocial/socioeconomic factors act broadly on total mortality (cardiovascular, accidents, healthcare access) vs specifically on cancer death:

| Factor (Model 2 Simultaneous) | Cancer Mortality HR (`p`) | All-Cause Mortality HR (`p`) |
|---|---:|---:|
| `curr_smk` | `0.692` (`0.1833`) | `0.865` (`0.3113`) |
| `obese (BMI>=30)` | `1.204` (`0.1680`) | `1.186` (`0.0093`) |
| `poor_diet_z` | `0.972` (`0.6459`) | `1.036` (`0.2516`) |
| `dep10 (PHQ-9>=10)` | `0.991` (`0.9691`) | `1.474` (`0.0001`) |
| `unmarried (alone)` | `1.204` (`0.1780`) | `1.386` (`1.44e-06`) |
| `low_inc (PIR<1.3)` | `1.431` (`0.0113`) | `1.573` (`6.74e-11`) |
| `log_cd_z (Cadmium)` | `1.451` (`6.66e-05`) | `1.253` (`1.43e-06`) |
| `log_pb_z (Lead)` | `0.979` (`0.8001`) | `1.032` (`0.4327`) |
| `heavy_alc` | `1.034` (`0.8402`) | `1.106` (`0.2045`) |

## 3. Data Provenance Summary

- Official CDC NHANES (2005–2014, Waves `D–H`) + NCHS 2019 Linked Mortality Files: `52` files verified (`manifest_sha256 = 7479ae2bcb4a9c063cfdb46522f248da76a71da3a3ec893967665c92fe1eb961`; full per-file SHA-256 list in `results/loop16_exposome_psychosocial_formal_20261221_result.json`).
