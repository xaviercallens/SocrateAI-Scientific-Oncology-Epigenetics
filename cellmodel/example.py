"""A first use, on invented numbers. Run from this folder: python3 example.py"""
import numpy as np

from clonal_expansion import Period, doubling_time, hazard, survival

r, g, rho = 0.17, 0.087, 4.4e-6           # invented for the example; fit your own
ages = np.array([50.0, 60.0, 70.0, 80.0])

never = hazard(ages, r, g, rho, lag=5)
smoker = hazard(ages, r, g, rho, [Period(18, np.inf, "g", np.log(1.25))], lag=5)        # clone grows a quarter faster from 18
quit40 = hazard(ages, r, g, rho, [Period(18, 40, "g", np.log(1.25))], lag=5)            # same, stopped at 40

print("clone doubling time, years:", round(float(doubling_time(g)), 1), "->", round(float(doubling_time(g * 1.25)), 1))
print("age        ", ages)
print("rate ratio, exposed from 18 on  ", np.round(smoker / never, 2))
print("rate ratio, exposed 18 to 40    ", np.round(quit40 / never, 2))
print("free of onset at 80, never / exposed:", np.round(survival(80.0, r, g, rho, lag=5), 3),
      np.round(survival(80.0, r, g, rho, [Period(18, np.inf, "g", np.log(1.25))], lag=5), 3))

# The same exposure on initiation instead of clonal growth gives a different shape with age:
on_r = hazard(ages, r, g, rho, [Period(18, np.inf, "r", np.log(3.0))], lag=5)
print("rate ratio if it acted on initiation", np.round(on_r / never, 2))
