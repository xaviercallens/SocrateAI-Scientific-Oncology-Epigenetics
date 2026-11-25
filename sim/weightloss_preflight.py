#!/usr/bin/env python3
"""Preflight (rule P0) of the test "intentional against unintentional weight loss": sizes and power, no outcome read

    python3 sim/weightloss_preflight.py --selftest
    python3 sim/weightloss_preflight.py POOL_DIR > results/weightloss_preflight_log.txt

Question behind it (docs/TRAITEMENTS-ALTERNATIFS.md, section 5, rank 1): does a weight loss on purpose go with better markers
of inflammation (M3) and of immune control (M4) than a weight loss that was not on purpose, and does it go with fewer deaths
from cancer? The CALERIE trial moved these markers (CRP about -40 %, lymphocytes down) and measured no cancer outcome; this
asks whether the observational contrast in NHANES can say anything beyond that.

What is read (P0, point 5): who answered the weight-loss questions (WHQ060, cycles 2001-2014), age, sex, follow-up time, and the
blood-count columns only to know who has a complete marker set. **No death indicator is read.** The expected number of cancer
deaths comes from the cell model C2 at its registered numbers (E21) applied to each person's own age and follow-up: a calculation
from the design, not a count of deaths.

Two lines are examined.
  LINE M (markers): a difference in a marker between the two groups, in SD of the marker. Power by the closed form for a
  difference of means with the group sizes found here (variance ratio 1 after adjustment, a stated assumption).
  LINE D (death from cancer): hazard ratio of intentional against unintentional loss. Power by the usual approximation for a
  log hazard ratio from the expected number of deaths in each group (Schoenfeld: SE = sqrt(1/D1 + 1/D2)), for hazard ratios
  taken from outside these data.
A line is registrable as confirmatory only if its power reaches 0.80 for the effect declared (rule P0, point 3).
Not a result about cancer. Not a tool for a person.
"""
from __future__ import annotations

import os
import sys
import warnings
from pathlib import Path

os.environ.setdefault("ELENCHUS_ZERO_FIX", "1")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np                      # noqa: E402
import pandas as pd                     # noqa: E402
from scipy.stats import norm            # noqa: E402

BAR = 0.80
ALPHA = 0.05
# Effects declared, from outside these data or stated as the smallest worth knowing
MARKER_SD = (0.05, 0.10, 0.15, 0.20)    # difference in SD of a marker: CALERIE moved CRP by about 0.4 SD; 0.10 is the smallest worth knowing
HR_GRID = (0.90, 0.80, 0.70, 0.60)      # intentional against unintentional loss; cohort estimates for weight loss after bariatric surgery are 0.67 (SOS)
WAVES = ("_B", "_C", "_D", "_E", "_F", "_G", "_H")   # cycles 2001-2014: WHQ060 exists from 2001
MIN_DEATHS = 100                        # fewer expected deaths in the smaller group: the line is not registrable, whatever the power


def power_means(delta_sd, n1, n2, alpha=ALPHA):
    """Two-sided power for a difference of delta_sd (SD units) between two means, equal variances."""
    se = np.sqrt(1.0 / n1 + 1.0 / n2)
    z = norm.ppf(1 - alpha / 2)
    return float(norm.cdf(abs(delta_sd) / se - z) + norm.cdf(-abs(delta_sd) / se - z))


def power_hr(hr, d1, d2, alpha=ALPHA):
    """Two-sided power for a hazard ratio from the expected numbers of deaths in each group (Schoenfeld)."""
    se = np.sqrt(1.0 / d1 + 1.0 / d2)
    z = norm.ppf(1 - alpha / 2)
    return float(norm.cdf(abs(np.log(hr)) / se - z) + norm.cdf(-abs(np.log(hr)) / se - z))


def min_detectable(power_fn, grid_fn, bar=BAR, lo=1e-3, hi=5.0):
    """Smallest effect on a log or SD scale reaching `bar`, by bisection on power_fn(effect)."""
    for _ in range(80):
        mid = (lo + hi) / 2
        if power_fn(mid) >= bar:
            hi = mid
        else:
            lo = mid
    return hi


def weight_answers(d: Path) -> pd.Series:
    """1 = weight loss on purpose, 2 = not on purpose (WHQ060), indexed by SEQN, 2001-2014."""
    out = []
    for suf in WAVES:
        s = pd.read_sas(d / f"WHQ{suf}.xpt", format="xport").set_index("SEQN")["WHQ060"]
        out.append(s.where(s.isin([1.0, 2.0])))
    return pd.concat(out).dropna()


def load_design(d: Path):
    """People with complete marker columns, their age, sex, follow-up and cell-model design. Returns a DataFrame indexed by SEQN
    and the design dictionary for sim/cell_level_model.py. The death indicator column is never touched."""
    import cell_level_model as C
    import mechanistic_model_v4 as m4  # noqa: F401
    from mechanistic_model_v2 import years_smoked
    from mediators_and_ml import build
    from pooled_risk_factors import WAVES as POOLWAVES
    df = build(d)
    waves = [w[0] for w in POOLWAVES]
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    early = df["wave"].isin(waves[:3]).to_numpy()
    cd = np.exp(df["lcd"])
    cd0 = float(np.nanmedian(cd[early & df["never"].to_numpy(bool)]))
    df["dose"] = np.log1p(cd / cd0)
    z = []
    for c, sign in (("lwbc", 1), ("rdw", 1), ("alb", -1)):
        v = df[c].to_numpy(float)
        z.append(sign * (v - np.nanmean(v[early])) / np.nanstd(v[early]))
    df["infl"] = np.mean(z, 0)
    df["met"] = 0.0
    df["dur"] = years_smoked(d, POOLWAVES).reindex(df.index) / 10
    df["start"] = C.age_started(d, POOLWAVES).reindex(df.index)
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur"]
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    smoker = (df["dur"] > 0).to_numpy()
    start = df["start"].to_numpy(float)
    unknown = smoker & np.isnan(start)
    ongoing = smoker & (df["cur"].to_numpy(float) == 1)
    age = df["age"].to_numpy(float)
    D = {"male": df["male"].to_numpy(float), "dose": df["dose"].to_numpy(float), "infl": df["infl"].to_numpy(float),
         "s0": np.where(smoker & ~unknown, start, np.inf),
         "s1": np.where(smoker & ~unknown & ~ongoing, start + 10 * df["dur"].to_numpy(float), np.inf),
         "t0": age, "t1": age + df["t"].to_numpy(float) / 12}
    keep = df[["age", "male", "infl"]].copy()
    return keep, D


def expected_deaths(D):
    """Expected cancer deaths per person under model C2 at the registered numbers of E21, entry effect included."""
    import cell_level_model as C
    import e47_threshold_preflight as P
    return C.cumrate(P.truth(P.G_FITTED), D)


def summarise(group, expd, age, male, infl, out=sys.stdout):
    """Group sizes, expected deaths and the power tables. `group` is 1 or 2 per person (NaN: not asked).
    `infl` is accepted and deliberately never printed or summarised: it is a marker, the outcome of line M (P0, point 5)."""
    say = lambda s="": print(s, file=out, flush=True)
    g1, g2 = group == 1, group == 2
    n1, n2 = int(g1.sum()), int(g2.sum())
    d1, d2 = float(expd[g1].sum()), float(expd[g2].sum())
    say(f"  asked the weight-loss question in 2001-2014 and with the design complete: on purpose {n1}, not on purpose {n2}")
    for lab, m in (("on purpose", g1), ("not on purpose", g2)):
        say(f"    {lab:15s} n {int(m.sum()):5d} ; mean age {age[m].mean():5.1f} ; men {100 * male[m].mean():4.1f} % ; "
            f"expected cancer deaths (model C2, not read) {expd[m].sum():6.1f}")
    say("\nLINE M — a difference in a marker between the two groups (two-sided 5 %)")
    say("  difference (SD of the marker): " + " ; ".join(f"{x:.2f}: {power_means(x, n1, n2):.2f}" for x in MARKER_SD))
    mdm = min_detectable(lambda x: power_means(x, n1, n2), None)
    say(f"  smallest difference with power {BAR}: {mdm:.3f} SD (smaller than 0.10 = registrable at the declared effect: {mdm <= 0.10})")
    say("\nLINE D — death from cancer, hazard ratio on purpose against not on purpose (two-sided 5 %)")
    say("  hazard ratio: " + " ; ".join(f"{h:.2f}: {power_hr(h, d1, d2):.2f}" for h in HR_GRID))
    mdh = float(np.exp(-min_detectable(lambda x: power_hr(np.exp(-x), d1, d2), None)))
    say(f"  smallest hazard ratio with power {BAR}: {mdh:.2f} ; expected deaths {d1:.0f} and {d2:.0f}")
    reg_m = mdm <= 0.10
    reg_d = power_hr(0.70, d1, d2) >= BAR and min(d1, d2) >= MIN_DEATHS
    say("\n" + "=" * 78)
    say(f"PREFLIGHT: line M {'REGISTRABLE' if reg_m else 'NOT registrable'} at 0.10 SD ; line D {'REGISTRABLE' if reg_d else 'NOT registrable'} "
        f"at a hazard ratio of 0.70 (power {power_hr(0.70, d1, d2):.2f}; at least {MIN_DEATHS} expected deaths in each group: {min(d1, d2) >= MIN_DEATHS})")
    return reg_m, reg_d


def selftest() -> int:
    ok = []
    ok.append(abs(power_means(0.0, 1000, 1000) - 0.05) < 1e-9)
    ok.append(abs(power_means(0.2, 393, 393) - 0.80) < 0.01)           # classical: 393 per group for d = 0.2, 80 %
    ok.append(power_means(0.1, 400, 400) < power_means(0.1, 4000, 4000) and np.isclose(power_means(-0.1, 500, 700), power_means(0.1, 500, 700)))
    ok.append(abs(power_hr(1.0, 100, 100) - 0.05) < 1e-9)
    ok.append(abs(power_hr(0.5, 33, 33) - 0.80) < 0.03)                # about 66 events for HR 0.5 with equal groups
    ok.append(power_hr(0.8, 50, 50) < power_hr(0.8, 500, 500) and np.isclose(power_hr(0.8, 200, 300), power_hr(1 / 0.8, 200, 300)))
    m = min_detectable(lambda x: power_means(x, 393, 393), None)
    ok.append(abs(m - 0.2) < 0.01)
    print(f"selftest (a) closed forms: power at 0 = 0.05, d = 0.2 with 393 a group = {power_means(0.2, 393, 393):.3f}, "
          f"HR 0.5 with 33 deaths a group = {power_hr(0.5, 33, 33):.3f}, bisection {m:.3f} : {all(ok)}")
    g = np.r_[np.ones(60), np.full(40, 2.0), np.full(10, np.nan)]
    ex = np.r_[np.full(60, 2.0), np.full(40, 3.0), np.full(10, 9.0)]            # the unasked must not count
    buf = __import__("io").StringIO()
    reg = summarise(g, ex, np.full(110, 50.0), np.zeros(110), np.zeros(110), out=buf)
    txt = buf.getvalue()
    ok.append("inflammation" not in txt and "on purpose 60, not on purpose 40" in txt and "expected deaths 120 and 120" in txt and reg == (False, False))
    print(f"selftest (b) groups counted without the unasked, expected deaths summed by group, small design not registrable: {ok[-1]}")
    n = 4000
    g = np.r_[np.ones(n), np.full(n, 2.0)]
    ex = np.full(2 * n, 0.02)                                                   # 80 expected deaths each
    reg = summarise(g, ex, np.full(2 * n, 50.0), np.zeros(2 * n), np.zeros(2 * n), out=buf)
    ok.append(reg == (True, False))                                             # 80 each: under the 100 floor, HR 0.70 power 0.6
    ex = np.full(2 * n, 0.04)                                                   # 160 each: power 0.90, above the floor
    reg = summarise(g, ex, np.full(2 * n, 50.0), np.zeros(2 * n), np.zeros(2 * n), out=buf)
    ok.append(reg == (True, True))
    print(f"selftest (c) decision rule: 80 expected deaths a group is not enough at HR 0.70, 160 is: {ok[-2:]}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    warnings.filterwarnings("ignore")
    if "--selftest" in sys.argv:
        return selftest()
    d = Path(sys.argv[1])
    print("PREFLIGHT (rule P0): INTENTIONAL AGAINST UNINTENTIONAL WEIGHT LOSS, MARKERS AND DEATH FROM CANCER (NHANES 2001-2014)")
    print("  no death indicator is read ; expected deaths come from model C2 at the registered numbers (E21), on each person's own age and follow-up")
    keep, D = load_design(d)
    ans = weight_answers(d)
    ans = ans[~ans.index.duplicated()].reindex(keep.index)
    expd = expected_deaths(D)
    print(f"  adults with the design complete (pooled 1999-2014): {len(keep)} ; answered WHQ060: {int(ans.notna().sum())}")
    summarise(ans.to_numpy(float), expd, keep["age"].to_numpy(float), keep["male"].to_numpy(float), keep["infl"].to_numpy(float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
