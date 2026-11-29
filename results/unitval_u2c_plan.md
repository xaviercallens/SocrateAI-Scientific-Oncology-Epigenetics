# Unit U2c: second held-out cohort for age-dependent clone growth (plan and rule, frozen before the search)

Written 2026-11-29 by a language model, not reviewed by a human. Owner: "continue a et b et c après" (option a of iteration 121). Replication read of C-093. Script `sim/unitval_u2c.py`. No clinical claim.

## Rule (frozen)
1. **Nothing is refitted.** Growth numbers are those printed in `results/unitval_u2b_log.txt`: s_late 0.069 with s_early 0.160, 0.140, 0.130 at A0 40, 50, 60 (primary A0 50); rival constant growth 0.140.
2. **Cohort:** not UK Biobank and not the calibration cohort (Jaiswal 2014); numeric bands from a table or text (no figure reading); a stated detection threshold; at least two bands with midpoint under 60 and one band starting at 60 or over; the largest sample among those already retrieved and those found by the new search. If a cohort is entered twice with two call sets, the set with one uniform threshold is primary and the other is sensitivity.
3. **Read:** as U2b step 4. theta recalibrated on the band containing age 65 (nearest band at 60 or over if none), the cohort's threshold used; every band with midpoint under 60 must be within |log error| < 0.69.
4. **Verdict:** REPLICATED if the mechanism passes at A0 50 and the constant rival fails; NOT SEPARATED if both pass; NOT REPLICATED if the mechanism fails at A0 50 (A0 40 and 60 reported); NOT ASSESSABLE if no cohort qualifies. Every other eligible cohort is read the same way and reported as sensitivity.

## Declared before the search
Among cohorts already retrieved, the rule would select Xie 2014 (n 2,728, blood of untreated solid-cancer patients: not a healthy sample, declared weaker) unless a larger one is found. For Xie and for Acuna-Hidalgo 2017 I have seen only one-line fit summaries (best constant growth 0.19 to 0.26, higher than on Jaiswal), not band values; a higher best constant growth means relatively more clones at young ages, which works against both the rival and the mechanism. A UK Biobank preprint on deceleration cannot serve as an independent cohort.
