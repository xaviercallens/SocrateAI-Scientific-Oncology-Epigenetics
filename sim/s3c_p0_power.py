#!/usr/bin/env python3
"""S3c P0 preflight: can a colorectal aspirin test on the Physicians' Health Study (PHS) separate an effect from no effect?

    python3 -P sim/s3c_p0_power.py --selftest
    python3 -P sim/s3c_p0_power.py            # writes results/s3c_p0_power_log.txt content to stdout

Reads ONLY: design facts of PHS (results/s3c_candidate_sources.md: n 22,071 men, age 40-84 in 1982, 5 y randomised, 12 y follow-up)
and external SEER colorectal rates (results/s3c_seer_colon_incidence.json, an input, 2013-2017). NO outcome of any aspirin study is read here.
Expected control-arm cases = n/2 x sum over years of the SEER male rate at attained age. Declared simplifications: no competing death
(overestimates cases), mean age 53 taken from memory (sensitivity 50-58), physicians are healthier than SEER (factor 1.0 and 0.7).
Effect sizes come from outside the data (published, already seen): 0.93 (the all-site tied C2 early value of C-082), 0.80 (WHS colorectal), 0.65 (CAPP2).
Power: two-sided Wald test of log hazard ratio with variance 1/E_control + 1/E_treated, alpha 0.05. Bar 0.80 (protocol/POWER-PREFLIGHT.md).
Null check: Poisson simulation of the same test (type I error must be about 0.05).
"""
import sys
import json
from pathlib import Path
import numpy as np
from scipy.stats import norm

ROOT = Path(__file__).resolve().parent.parent
N, AMIN, TRIAL_Y, FU_Y = 22071, 40.0, 5.0, 12.0


def rate_fn():
    d = json.loads((ROOT / "results/s3c_seer_colon_incidence.json").read_text())["sex"]["male"]["colorectum"]
    mid, val = [], []
    for k, v in d.items():
        a = (float(k[:-1]) if k.endswith("+") else float(k.split("-")[0]))
        mid.append(a + (2.5 if not k.endswith("+") else 2.5)); val.append(v)
    mid = np.array(mid); val = np.array(val) / 1e5
    return lambda age: np.interp(age, mid, val)


def expected_cases(mean_age, T, health=1.0, rate=None):
    rate = rate or rate_fn()
    amax = 2 * mean_age - AMIN
    ages = np.linspace(AMIN, amax, 200)
    t = np.arange(0.0, T, 0.1) + 0.05
    return (N / 2) * health * 0.1 * np.mean([rate(a + t).sum() for a in ages])


def power(Ec, h, alpha=0.05):
    se = np.sqrt(1 / Ec + 1 / (Ec * h))
    return float(norm.cdf(abs(np.log(h)) / se - norm.ppf(1 - alpha / 2)) )


def sim_type1(Ec, n=40000, seed=2026):
    rng = np.random.default_rng(seed)
    a, b = rng.poisson(Ec, n), rng.poisson(Ec, n)
    ok = (a > 0) & (b > 0)
    z = np.log(b[ok] / a[ok]) / np.sqrt(1 / a[ok] + 1 / b[ok])
    return float(np.mean(np.abs(z) > 1.96))


def selftest():
    r = rate_fn()
    assert r(50) < r(60) < r(70) < r(80), "rates must rise with age"
    assert abs(power(300, 1.0) - 0.025) < 0.01 or abs(power(300, 1.0) - 0.05) < 0.02  # at h=1 power = one-sided tail ~ alpha/2
    assert power(1000, 0.7) > power(100, 0.7), "power rises with events"
    assert power(300, 0.7) > power(300, 0.9), "power rises with effect"
    e1, e2 = expected_cases(53, 5), expected_cases(53, 12)
    assert 2 * e1 < e2 < 4 * e1, "cases roughly proportional to years, rising with age"
    t1 = sim_type1(300)
    assert 0.035 < t1 < 0.065, f"type I {t1}"
    print("SELFTEST PASS (type I error at 300 events:", round(t1, 3), ")")


def main():
    rate = rate_fn()
    print("S3c P0, PHS colorectal, control-arm expected cases and power (alpha 0.05, Wald on log HR)")
    print("window  mean_age  health  E_control  power@0.93  power@0.80  power@0.65  E needed for 0.80 power at 0.80")
    need = lambda h: (norm.ppf(0.975) + norm.ppf(0.8)) ** 2 * (1 + 1 / h) / np.log(h) ** 2
    best = 0
    for T, lab in ((TRIAL_Y, "0-5y"), (FU_Y, "0-12y")):
        for m in (50, 53, 58):
            for hf in (1.0, 0.7):
                E = expected_cases(m, T, hf, rate)
                p = [power(E, h) for h in (0.93, 0.80, 0.65)]
                best = max(best, p[1])
                print(f"{lab:6s}  {m:8d}  {hf:6.1f}  {E:9.0f}  {p[0]:10.2f}  {p[1]:10.2f}  {p[2]:10.2f}  {need(0.80):8.0f}")
    print(f"\nBest power to see HR 0.80 over all rows: {best:.2f}; bar 0.80.")
    print("Separating 0.93 from 1.0 needs about", int(need(0.93)), "control events; PHS has far fewer in every row.")
    print("DECISION:", "REGISTRABLE" if best >= 0.80 else "NOT REGISTRABLE on PHS (power below 0.80 for the effect sizes already seen)")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
