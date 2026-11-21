# Pre-registration — E16, four biological ideas added to the model by a fixed rule

**Registered 2026-11-21, before any quantity below was computed.** Only
the presence and completeness of the cigarettes-per-day columns were
looked at (current smokers 81–99 % filled, former 88–99 %), not their
values against anything. Loop iteration 41. Written by a language
model; not reviewed by a human.

Request from the owner: keep improving the biological model, which is
preferable because it can evolve with more data and experiments and can
hold biological and medical common sense.

## 0. What has been seen, said first

E13–E15 on the same people. The current model (E15, here "v3"):

    rate = c_s · (a + θ·D)^(k−1) · (1 + Cd/Cd0)^m · exp(p·I) · g(τ)

fitted on 1999–2004: k 5.66, θ 0.250, b 0.76, s 2.7; on 2005–2014
observed/expected 0.948 (0.857–1.034), concordance 0.8557. **The
back-test waves have been read three times.** The metabolic term and
the calendar term were not shown (E14).

## 1. Four ideas, each from biology or medicine (fixed here)

1. **Tobacco also acts late** (r). In the multistage reading, a
   carcinogen acting on a late stage gives an excess that disappears
   soon after stopping; clinically, risk falls within a few years of
   quitting. Term: exp(r · current smoker). Expected sign: r > 0.
2. **Intensity** (γ). Twenty cigarettes a day should advance the count
   faster than five. The added time becomes θ · D · (c/20)^γ with c the
   cigarettes per day (current: per day now; former: per day when they
   stopped; missing values set to the median of the known values of the
   fitting waves). γ = 0 is the current model. Expected sign: γ > 0.
3. **The age curve differs by sex** (Δk). Cancers of the breast and of
   the female genital organs arrive earlier in life and depend on
   hormones; the male curve should be steeper. k for men = k + Δk.
   Expected sign: Δk > 0.
4. **Unobserved inherited susceptibility** (v). The survey has no family
   history, but a population in which susceptibility varies (twin
   studies attribute about a third of the variation in risk to
   inheritance, tier L) shows a rate that bends at old ages, because the
   most susceptible die first. Gamma frailty of variance v:
   rate = h(a) · g(τ) / (1 + v · H(a)), H the cumulated rate since
   birth at the person's constant exposures. Expected: v > 0.

## 2. The rule by which the model evolves

On **waves 1999–2004 only**, each idea is added alone to v3 and kept
if (a) the likelihood ratio against v3 exceeds 3.84 (2.71 for v, which
cannot be negative) and (b) its sign is the expected one. Model **v4**
is v3 plus all kept ideas, refitted together on the same waves. If none
is kept, v4 = v3 and the lines R5–R7 are not applicable.

## 3. Predictions

- R1–R4: ideas 1–4 are kept by the rule. The model expects R1 to pass
  and does not know for the others; it expects R4 to be UNINFORMATIVE
  in the sense of "not kept" (weak information in an age curve).
- R5: on 2005–2014, v4 has observed/expected between 0.90 and 1.10 with
  a bootstrap interval containing 1.
- R6: on 2005–2014, v4 has a higher log-likelihood than v3 (500
  bootstraps of people, lower bound of the difference above 0).
- R7: the concordance of v4 on 2005–2014 is not below that of a free
  Cox model given the same inputs by more than 0.010 (upper bound).
- Reported: for each idea alone, its estimate, likelihood ratio, and
  its own held-out log-likelihood difference on 2005–2014.

## 4. Controls

- K1: self-test on synthetic data with the four terms planted: r
  recovered within 0.15, γ within 0.25, Δk within 0.5, v within a
  factor 3.
- K2: v3 refitted here reproduces E15 (k 5.66, θ 0.250, ratio 0.948 to
  the printed digits). If not, UNINFORMATIVE.

## 5. Verdict

| Outcome | Verdict |
|---|---|
| K2 fails | UNINFORMATIVE |
| R5 and R6 confirmed | the model, evolved by a fixed rule on the early waves, predicts the later ones better |
| R5 confirmed, R6 refuted | the kept ideas are compatible with the data but predict nothing more |
| R5 refuted | the evolved model is worse calibrated; v3 stays the reference |

One run of `sim/mechanistic_model_v4.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 6. What a pass would not mean

That the model is true, or better than a formula for prediction (so far
a free formula on the same inputs has done as well each time); that v
measures heredity (any unmeasured difference between people bends the
curve the same way); a cause; anything for a person. Exposures are
measured once and held constant over life in H, which is false for the
young years. Death from cancer, all types; United States; unweighted.
Nothing here is advice.

Kill criterion: four hours.
