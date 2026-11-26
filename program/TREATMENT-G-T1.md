# G-T1 result: evidence closed before any registration (2026-11-26)

Drafted by a language model, not reviewed by a human. Retrieval and repository reading only; no test run, no outcome read,
no clinical claim. Sources read at **abstract level** through PubMed on 2026-11-26 (by a retrieval agent; numbers compared with
`program/TREATMENT-GOAL.md`). Full texts were not opened.

## 1. Sources: quoted numbers against what was retrieved

| PMID / DOI | What | Numbers quoted in G-T2/G-T3 | Result |
|---|---|---|---|
| 32603182 / 10.1513/AnnalsATS.201909-659OC (Reitsma 2020) | lung cancer, % of reducible RR remaining after quitting; 49 cohorts, 18 studies | 81.4, 57.2, 36.9, 26.7 % at 1, 5, 10, 15 y with intervals | all match; also 19.7 (13.3-26.4) at 20 y. Lung only, relative-risk scale |
| 23764305 / 10.1016/j.yrtph.2013.06.001 (Fry 2013) | half-life of the excess | 9.93 y (9.31-10.60); 6.98 under 50; 12.99 at 70+ | all match; women 7.92, men 10.71; fit poor without reverse-causation adjustment |
| 22440946 / 10.1016/S0140-6736(11)61720-0 (Rothwell 2012) | aspirin, cancer incidence and death in randomised trials | incidence OR 0.76 (0.66-0.88) from year 3; cancer death 0.85 (0.76-0.96); 0.63 (0.49-0.82) from year 5 | all match; the interval 0.49-0.82 is the published one. Dose mix and post hoc nature are not in the abstract |
| 22440947 / 10.1016/S0140-6736(12)60209-8 (Rothwell 2012) | aspirin and metastasis | distant metastasis HR 0.64 (0.48-0.84) | matches, but it is conditional on incident cancer (5 trials, 987 cancers); adenocarcinoma 0.54, other solid 0.82 (0.53-1.28); "absolute benefit greatest in smokers" (no figure) |
| 32778876 / 10.1093/jnci/djaa114 (ASPREE 2021) | aspirin at 70+ | stage 4 HR 1.22 (1.02-1.45); death from stage 3 cancer 2.11 (1.03-4.33) | match; also all incident cancers 1.04 (0.95-1.14), death from stage 4 1.31 (1.04-1.64) |
| 8127329 / 10.1056/NEJM199404143301501 (ATBC 1994) | beta-carotene, alpha-tocopherol in male smokers | not yet used | beta-carotene lung cancer +18 % (3 to 36); alpha-tocopherol -2 % (-14 to 12); total mortality +8 %. Primary report only; no later follow-up retrieved |
| 8901853 / 10.1093/jnci/88.21.1550 (CARET 1996) | beta-carotene + retinol, smokers and asbestos-exposed | not yet used | lung cancer RR 1.36 (1.07-1.73); lung cancer death 1.59 (1.13-2.23); stopped 21 months early. Post-intervention follow-up **not searched** |

## 2. Site mix (G-T1.2)

- NHANES cause of death is the leading-cause group of the linked mortality files (`UCOD_LEADING`; the repository's scripts use code 2 =
  malignant neoplasms, 1,035 deaths in the pooled sample). **No site.** So the published lung-specific curve cannot be matched to a lung outcome.
- Share of lung cancer among cancer deaths in smokers and former smokers: **not found** (two PubMed searches). Nearest: Thun 2013, PMID 23343064
  (lung cancer death RR current vs never about 25; no share, no former-smoker figure in the abstract; full text PMC3632080 not opened).
- All-cancer mortality by years since quitting as a number: **not found**. Leads not opened: PMID 34999862 (all-cause HR 1.25 at 10-14 y, lung 1.97 at 15-19 y), Carter 2015 PMID 25671255.
- Consequence: G-T2's target is the pooled bins on all-cancer death with the dilution declared (as the goal file already provides). The size of the dilution is
  unknown; opening PMC3632080 is the first step if the owner wants the conversion.

## 3. Independence table (G-T1.3)

| Test | Numbers fitted in this repository | Published numbers that may overlap them | Independent part |
|---|---|---|---|
| G-T2 cessation | g 0.088 (E21) to 0.0906 (pooled free fit, C-068); smoking x1.22-1.25 on g; E17 S7 ratios 0.91, 0.93, 1.04 by years since stopping (NHANES, seen) | Reitsma 2020 and Fry 2013 pool US and other cohorts (not NHANES participants as far as the abstracts say) | the decay shape; but S7 on the same NHANES waves has been read: **not virgin** |
| G-T3 aspirin | latency 5 y, s 2.2-2.3 y, g | OR 0.76, 0.85, 0.63 come from the **same trials**: one number calibrates, the others are not independent of it | the lag and the ratio between incidence and death effects only |
| ASPREE | none | independent of Rothwell | it is a stated model limit (a g-only model cannot give HR above 1) |

## 4. The "x2.05 and x1.84" figures (G-T1.4)

`docs/TRAITEMENTS-ALTERNATIFS.md` (lines 30 and 91, written 2026-11-25) says that x1.25 on g gives a death rate x2.05 at 60 and "1.84 ten years
after stopping". **Neither number is in any results log** (`results/cell_level_model_log.txt`, the unit check, or any other): the E17 log has only the
observed/expected ratios by years since stopping (S7). They are unsourced arithmetic written by a language model and are **not evidence**.
If they were right, the excess remaining at 10 years would be (1.84-1)/(2.05-1) = 80 % against the published 36.9 % (28.3-47.9): a g-only reading would be
refuted at the first look. That is a pointer, not a result: G-T2's preflight must recompute both by simulation from the fitted parameters, and the
pre-registration must disclose this paragraph as seen before the run. The docs lines should be corrected to say "not computed" (done in the same commit as this file is not
authorised: the owner decides; proposed wording in the commit message).

## 5. Integration of the last results

- **E47 (C-068):** the free g is 0.0906 (not rejected 0.081 to 0.102); measured blood-clone growth does not replace it. Any "drug changes g by x%" reading
  therefore moves a **fitted, model-internal** quantity, not a measured one (already in the goal file, section 2, point 2).
- **Checkpointing (LL-7):** the G-T2 simulations (many worlds on the real years-since-quitting design) must use `sim/checkpoint.py` and `sim/run_resilient.sh`.
- **Not retrieved, still open:** prostate-specific death in PCPT; CTT statin cancer rate ratios; CARET/ATBC later follow-up (G-T4); full texts of every source above.

## 6. Done / not done

Done: table of retrieved sources, independence table, answer to G-T1.4. Not done: site-mix conversion (data not found), full-text checks.
G-T1 is **closed with two "not found" items that do not block G-T2** (its target falls back to the pooled all-cancer bins) and **block** G-T4's use of ATBC/CARET until later follow-up is retrieved.
Next: G-T2 preflight (rule P0), starting with the simulated years-since-quitting design.

## 7. Status of the track after G-T2 and G-T3 (2026-11-26)

- G-T2: **not registrable**; structural finding (C-069). G-T3: model-only prediction, refuting row met (C-070).
- G-T4 (mapping validity: transfer of the smoking multiplier to another agent) and G-T5 (negative control) are **blocked**: G-T4 needs ATBC/CARET follow-up and exposure variables not
  retrieved (G-T1), and both failed yardsticks say the g-lever mapping is already in doubt. They stay open in G-T6.
- What the two results say together: growth-only action with a fixed lag does not reproduce either the decay after stopping (too slow) or the aspirin effect on death (too weak and late).
  The missing piece is the same in both: a mechanism acting on initiated clones or on the time to death (clearance, arrest, shorter lag). A model extension, not a treatment recommendation.
