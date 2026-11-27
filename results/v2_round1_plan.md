# V2 round 1: frozen list of forms (written before any build; program/TARGETS-V2.md section 4)

Drafted 2026-11-27 by a language model, not reviewed by a human. No form outside this list is judged in this round. No held-out quantity has been computed for these forms.
Scope: smoking leg only (share of the continuing smokers' excess remaining t years after stopping). Aspirin is not part of this round.

| Key | Reading | Extra numbers | Share remaining w(t) |
|---|---|---|---|
| weibull | the excess stays near full for a while, then falls fast (a spread-out delay followed by a decay); k = 1 is the constant rate | 2: tau (years), k | exp(-(t/tau)^k) |
| lagexp | a fixed delay L during which nothing changes, then a constant-rate decay | 2: L (years), d (per year) | 1 for t < L, exp(-d (t - L)) after |
| const (rival) | one constant rate | 1: d | exp(-d t) |

Calibration (all SEEN sources; `sim/targets.py` V2 plus Park 2024): Reitsma shares at 1, 5, 10, 15, 20 y; Fry overall half-life 9.93 (9.31-10.60); Pirie shares at t = 63 - stop (41, 34, 24, 14 y; stop 22 excluded as unreliable); Park shares at t = 5, 12.5, 15.5.
Loss: sum of ((model - published)/sd)^2, sd = interval width / 3.92. These forms do not depend on the stop age, so the attained age only sets t.
Rival rule: a 2-number form beats the rival only if its loss is lower by more than 3.84.
Held out: CHANCES (Ordóñez-Mena 2016), frozen in program/TARGETS-V2.md section 7 before its numbers are read.
How it could fail: the calibration sources disagree with each other, so no 2-number form may reach them all; a fast fall may not fit the CHANCES bins.
