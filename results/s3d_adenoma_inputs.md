# S3d adenoma-compartment external inputs

Status: language model extraction, not human-checked. No drug-versus-placebo effect extracted; only control-arm numbers. Machine-readable table: results/s3d_adenoma_inputs.json.

## Prevalence by age and sex (full text read, PMID 35643172)
Liang 2022 Gastroenterology, GIQuIC US registry, screening colonoscopy 2010-2020 (n=3,928,727). Adenoma prevalence (serrated lesions excluded), all screening, by age: 18-29 9.2%, 30-39 19.1, 40-44 25.3, 45-49 28.8, 50-54 33.0, 55-59 36.6, 60-64 37.7, 65-69 41.6, 70-74 43.3, 75-79 44.3, 80-84 45.4, 85+ 46.7. Men vs women: 50-54 39.8 vs 27.1; 65-69 48.9 vs 35.8; 80-84 51.2 vs 40.5. Advanced adenoma or CRC (all screening): 50-54 4.8%, 65-69 6.1, 80-84 7.8. Under 50 sex-specific figures are average-risk only. Caveats: registry not population-based; colonoscopy detection rates under-state true prevalence, and are higher than older series (the paper itself notes higher ADR than Kolb/Butterly, about 17.5%, for ages 45-49).

## Recurrence, control arms only (abstract only)
- APC placebo (PMID 16943400): 60.7% cumulative incidence of at least one adenoma by year 3, n=679; aspirin users not excluded.
- PreSAP placebo (PMID 16943401): 49.3% any adenoma, 10.4% advanced adenoma by year 3, n=628.
- SCT placebo (PMID 27530656): 47.5% at median 13.6 months, not 3 years.
Mean age of these arms not in abstracts: not extracted.

## Not obtained
Autopsy series (searches empty), Corley age/sex ADR, Pickhardt age-specific prevalence, placebo mean ages, non-trial surveillance cohorts. Pickhardt/Corley/Schoenfeld/Hong abstracts listed in the JSON carry no usable age-specific numbers. Control arms of aspirin-adjacent trials include some low-dose aspirin users (stratified), a possible confounder for an aspirin-free fit.
