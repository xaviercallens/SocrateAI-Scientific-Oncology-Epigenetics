# Aspirin track: inconclusive tests, kept for other studies and other angles

Written 2026-11-28 by a language model, not reviewed by a human. Owner: record the inconclusive tests so that other studies and different angles can reuse them (2026-11-28). **Inconclusive is not refuted and not confirmed**: none of these results says aspirin works or does not work in people. No clinical claim.

## What each test showed, and what it leaves open

| Step | Claim | Result | Why it is inconclusive, not a refutation | Reusable |
|---|---|---|---|---|
| S3 rounds 1-2: all-site model C2, held out on JPPP, ASCEND, WHS | C-080, C-081 | One multiplier calibrated on Rothwell's incidence OR 0.76 predicts a clear fall; three placebo-era trials show none (F1 fails 3 of 3) | The disagreement is between the calibration target and the trials (populations, dose, adherence) before any mechanism; D (earlier diagnosis) is not separated from no effect | Frozen-prediction procedure; trial design table `results/s3_round3_extracted.json` |
| S3 round 3: late effect | C-082 | In C2 no cell property gives a late-only effect; WHS post-trial inside the band, but also inside the rivals: NOT SEPARATED | C2 is all-site; ASPREE-XT full text could not be opened | Design table of timing by slot |
| S3c P0 on PHS | C-083 | 74-171 expected control cases against 355 needed; power at most 0.49; NOT REGISTRABLE | A power fact, not an effect result | `sim/s3c_p0_power.py`, self-test, SEER colorectal rates |
| S3c colorectal model | C-084, C-085 | Base fit fails in rounds 1-2, accepted in two forms in round 3; promotion passes the seen reads, FRAGILE, not separated from a constant 0.80 | All numbers were seen: consistency, not a test; four rule changes after seeing residuals (forking paths, disclosed) | `sim/s3c_colon.py`, SEER file, design outputs by period |
| Events needed | C-086 | 192-704 (5 y aspirin) or 233-2185 (10 y) control cancers per 5-year period; the two forms differ by at most 0.04 | Arithmetic on printed ratios | `sim/s3c_events_needed.py` |
| Cohort P0 (NHS, CPS-II) | X-008 | Not run: no randomised arm, no start-of-use window; CPS-II paywalled | A design obstacle, not a result | NHS design facts (unverified) |
| NSAID screen | X-012 | No trial near 100 control invasive cancers; adenoma endpoints only | Wrong endpoint for an incidence model | `results/s3d_nsaid_candidate_sources.md` |
| Adenoma compartment | C-087 | Prevalence by age reproduced (variant a); 3-year recurrence predicted 1-5 % against 49-61 %; held-out read not run by the frozen rule | The compartment lacks subject-level risk and detection; the model fails where the test is, so aspirin is untested at this endpoint | `sim/s3d_adenoma.py`, prevalence table (Liang 2022), placebo recurrence values |
| Sirolimus screen | X-013 | No candidate documents 100 control events; TUMORAPA control 56, CONVERT 275 (about 21 skin cancers in 2 years); comparator adds harm | Design screen only, abstracts, counts derived from percentages | `results/s3e_sirolimus_candidate_sources.md`; model inputs needed (transplant SCC incidence by time since transplant, prior SCC) |
| Responder mixture | C-088 | f cannot be identified; late ratio stays 0.77-0.79 against 0.58; passes only as the f = 1 model does; not separated from a constant 0.80 | Seen numbers, one unidentified number added | `sim/s3g_mixture.py` |
| Vitamin D screen | X-014 | Only VITAL and D-Health plausibly reach 100 cancer deaths; trials enrolled replete people | Design screen only, abstracts | `results/s3f_vitamin_d_screen.md` (balanced Part B) |

## Angles not yet tried (each would be a new model or source, rules frozen first)
1. **Endpoint other than incidence:** metastasis, cancer death or recurrence (the platelet and dissemination route sits outside a clone-growth model; X-009 point 5). Needs a stage compartment.
2. ~~Mixture of responders and non-responders~~ **tried (C-088): does not move the late ratio toward 0.58.** What remains: a mixture with a different base hazard per subtype (needs subtype-specific incidence, e.g. from tumour sequencing registries) or a waning effect.
3. **Subject-level risk plus detection** in the adenoma model (frailty, missed lesions, surveillance intervals), then the held-out read on aspirin adenoma trials (AFPPS, UKCAP) that the C-087 rule blocked.
4. **Age limit:** an age-dependent drug effect (benefit before about 70, none or harm after), tested against ASPREE and the earlier trials.
5. **Target-trial emulation on a large cohort** with start-of-use windows (needs person-level data or full texts with exposure by period; NHS and CPS-II full texts first).
6. **Individual-patient pooled data** (Rothwell-type) with period-specific ratios, or a Mendelian-randomisation read of PTGS2/HPGD variants: independent of the seen published ratios.
7. **Other drugs with the same framework** (X-010): sirolimus first, then vitamin D with a mortality endpoint.

## What not to redo
- Do not calibrate on a published ratio and then "test" on it: C-085 is a consistency read only.
- Do not run a P0 from remembered cohort facts (X-008).
- Do not change a fitting rule after seeing residuals without listing it as a forking path (done four times on S3c).
- PMIDs in the reviews are provisionally accepted by the owner; the human check is still open (ledger human = none).
- **S3h, effet dépendant de l'âge (28 novembre 2026)** : tous les A0 testés (65 à 80) passent les deux lectures ; le rapport tardif de WHS reste à 0,77-0,80 contre 0,58 ; la fragilité d'ASPREE à la calibration 0,67 disparaît, mais le résultat ASPREE vaut 1,0 par construction pour A0 ≤ 70. Non séparé de l'effet constant (C-089). A0 non identifié ; un vrai test demande des résultats d'essais stratifiés par âge. Aucune affirmation clinique.
- **S3i, S3f, S3j (28 novembre 2026)** : aucun effectif stratifié par âge trouvé dans les sources lues, donc aucun test d'âge figé (X-015). Vitamine D : VITAL et D-Health passent le seuil d'événements sur l'incidence totale, pas sur un état de carence ; pas de P0 (X-016). Risque propre au sujet et détection dans le compartiment adénome : 33 cellules, aucune n'atteint la récidive observée (0,37 à 0,45 au mieux contre 0,49 à 0,61) ; **la ligne adénome colorectal s'arrête** (C-090). Aucune affirmation clinique.
