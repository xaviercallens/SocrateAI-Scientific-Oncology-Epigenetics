"""The extensions, on invented numbers unless a source is printed. Run from this folder: python3 example_extensions.py"""
import numpy as np

import clonal_expansion as two
import clones
import exposures
import multistage
import tissues

ages = np.array([40.0, 60.0, 80.0])

print("1. A parameter set with its source")
t = tissues.get("all_cancer_death_us_adults")
r, g, rho = t.parameters()
print("  ", t.label)
print("   evidence:", t.evidence, "| source:", t.source)
print("   rate per 1000 per year at 40, 60, 80:", np.round(1000 * two.hazard(ages, r, g, rho, lag=t.lag), 2))

print("2. A dose that changes, and an effect that fades after stopping (invented slope and half-life)")
never = two.hazard(ages, r, g, rho, lag=t.lag)
history = exposures.steps([18, 30, 45], [10, 20, 0], "g", 0.011)                # 10 then 20 units a day, stopped at 45
fade = exposures.fading(18, 45, "g", np.log(1.25), half_life=5.0)
print("   rate ratio, dose history   ", np.round(two.hazard(ages, r, g, rho, history, lag=t.lag) / never, 2))
print("   rate ratio, fading effect  ", np.round(two.hazard(ages, r, g, rho, fade, lag=t.lag) / never, 2))

print("3. One more rare event before the clone starts to grow (invented rate)")
one_event = multistage.hazard(ages, [r], g, rho, lag=t.lag)
two_events = multistage.hazard(ages, [20.0, r / 400], g, rho, lag=t.lag)
print("   rate at 80 over rate at 40: one event", np.round(one_event[2] / one_event[0], 1), "| two events", np.round(two_events[2] / two_events[0], 1))

print("4. The clone itself: an observation years before any cancer (invented division rate: once a year)")
alpha = 1.0
beta = alpha - g
print("   a clone started by one cell is still alive after 30 years with probability", np.round(float(clones.survival_probability(30.0, alpha, beta)), 3))
print("   if alive, its mean size is", int(clones.mean_size_if_alive(30.0, alpha, beta)), "cells ; exp(g t) alone would say", int(np.exp(g * 30)))
need = clones.cells_for_fraction(0.02, 1e5)                                      # 2 % of a tissue of 100 000 stem cells
print("   share of people with a clone of at least", int(need), "cells, at 40, 60, 80 (one initiated cell every 5 years):",
      np.round(clones.prevalence(ages, 0.2, alpha, beta, min_cells=need), 3))

print("5. What ages at onset cannot tell apart")
a = exposures.from_biology(2.0, 10.0, 9.9, 4e-7)
b = exposures.from_biology(4.0, 20.0, 19.9 + 2e-7, 2e-7)
print("   two different biologies give (r, g, rho) =", np.round(a, 7), "and", np.round(b, 7))
