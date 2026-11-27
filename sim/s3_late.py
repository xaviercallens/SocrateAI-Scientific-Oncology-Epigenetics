#!/usr/bin/env python3
"""S3 round 3: a LATE aspirin effect, tested on long follow-ups of randomised trials (plan: results/s3_round3_plan.md).

    python3 -P sim/s3_late.py --selftest
    python3 -P sim/s3_late.py --design          # shape of each form over 0-25 years, no target (before any selection result is used)

In C2 (two-stage clonal expansion) aspirin can act on one of three cell properties during the years it is taken (period s0..s1 of the model):
  slot 8  initiation of new clones (r)      -> effect on incidence appears late (new clones need decades to turn malignant)
  slot 9  promotion, clone growth (g)       -> the early form F1 that failed JPPP, ASCEND and WHS (C-080, C-081)
  slot 10 conversion to malignancy (rho)    -> immediate effect
Rival (one number, descriptive): ratio 1 before tau, exp(-c) from tau on (tau 10 years declared).
Incidence = lag-0 rate; cancer death = incidence convolved with the empirical SEER time to death (C-079), diagnoses from 40 years before randomisation.
No data read except results/s3_seer_survival.json (seen input). Not a statement about any person; no dose, no use.
"""
import sys
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402
import s3_survival_aspirin as S       # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TH0 = P.truth(0.088)
_, _, FSEER = S.seer_m(json.loads((ROOT / "results/s3_seer_survival.json").read_text())["periods"]["1990-1994"])
CDF = S.cdf_emp(FSEER)
DT = 0.1


def cumH(c, slot, male, ages, t, ttreat, treated):
    """Cumulative incidence hazard (lag 0) from 0 to t years after randomisation (t may be negative), aspirin on slot during [0, ttreat]."""
    n = len(ages)
    th = TH0.copy(); th[8] = th[9] = th[10] = 0.0
    if treated:
        th[slot] = -c
    D = {"s0": ages if treated else np.full(n, np.inf), "s1": ages + ttreat if treated else np.full(n, np.inf),
         "male": np.full(n, male), "dose": np.zeros(n), "infl": np.zeros(n)}
    return np.exp(C.eta(th, D)) * (C.Hcum(th, ages + t, D, 0.0) - C.Hcum(th, ages, D, 0.0))


def series(c, slot, design, T):
    """Diagnoses per DT bin from -40 to T years, both arms; design = dict(ages, male, ttreat)."""
    edges = np.arange(-40.0, T + 1e-9, DT)
    out = {}
    for tr in (True, False):
        cv = np.zeros(len(edges))
        for male, wt in ((1.0, design["male"]), (0.0, 1 - design["male"])):
            if wt:
                for i, t in enumerate(edges):
                    cv[i] += wt * cumH(c, slot, male, design["ages"], t, design["ttreat"], tr).sum()
        out[tr] = np.diff(cv)
    return 0.5 * (edges[1:] + edges[:-1]), out[True], out[False]


def ratios(c, slot, design, a, b, pre=None):
    """(incidence ratio, cancer-death ratio) aspirin / control for events in [a, b] years after randomisation."""
    s, iT, iC = pre if pre is not None else series(c, slot, design, b)
    k = (s >= a) & (s < b)
    ir = iT[k].sum() / iC[k].sum()
    p = CDF(b - s) - CDF(a - s)
    return ir, (iT * p).sum() / (iC * p).sum()


def step_ratio(c, tau, a, b):
    """Rival: ratio 1 before tau, exp(-c) after, on [a, b] (equal weight per year, declared)."""
    late = max(0.0, b - max(a, tau))
    return ((b - a - late) + late * np.exp(-c)) / (b - a)


def calibrate(slot, design, a, b, target, which=0):
    f = lambda c: ratios(c, slot, design, a, b)[which] - target
    return brentq(f, 1e-6, 6.0) if f(6.0) < 0 else float("nan")


def selftest():
    ok = []
    d = {"ages": np.arange(50.0, 70.5, 2.0), "male": 0.5, "ttreat": 5.0}
    for slot in (8, 9, 10):
        r = ratios(1e-9, slot, d, 0.0, 10.0)
        ok.append(abs(r[0] - 1) < 1e-6 and abs(r[1] - 1) < 1e-6)
    print(f"selftest (a) no effect -> 1 for the three slots: {all(ok)}")
    # (b) slot 9 with treatment for the whole window reproduces the G-T3 engine (same convention, lag 0)
    import gt3_aspirin_prediction as G
    dG = {"ages": G.AGES, "male": 0.5, "ttreat": 100.0}
    c = G.calibrate(0.76, 5.0, 8)
    a, b = ratios(c, 9, dG, 3.0, 8.0)[0], G.ratio(c, 0.0, 3.0, 8.0)
    ok.append(abs(a - b) < 2e-3)
    print(f"selftest (b) slot 9, treated throughout, = G-T3 incidence ratio years 3-8: {a:.4f} vs {b:.4f}: {ok[-1]}")
    # (c) timing signature: with the same strength, initiation acts later than conversion (ratio years 0-5 closer to 1)
    i8, i10 = ratios(1.0, 8, d, 0.0, 5.0)[0], ratios(1.0, 10, d, 0.0, 5.0)[0]
    ok.append(i8 > i10)
    # (d) planted fault: treatment of 0 years has no effect
    ok.append(abs(ratios(1.0, 8, {**d, "ttreat": 0.0}, 0.0, 10.0)[0] - 1) < 1e-6)
    ok.append(abs(step_ratio(1.0, 10.0, 0.0, 10.0) - 1) < 1e-12 and abs(step_ratio(np.log(2), 10.0, 10.0, 20.0) - 0.5) < 1e-12)
    print(f"selftest (c, d) initiation later than conversion; 0 years of treatment -> no effect; step rival arithmetic: {all(ok[-3:])}")
    fake = {"design": {"mean_age": 60, "min_age": 50, "male_share": 0.5, "years_on_aspirin": 5, "early_end": 5, "late_end": 15},
            "early_incidence": {"value": 1.0, "lo": 0.95, "hi": 1.05}}
    _, o = tied_predict(fake)
    ok.append(abs(o["value"][1][0][0] - 1) < 1e-3 and o["lo"][1][0][0] < 1 < o["hi"][1][0][0])
    fake["early_incidence"] = {"value": 0.95, "lo": 0.9, "hi": 1.0}
    _, o = tied_predict(fake)
    ok.append(o["value"][1][0][0] < 0.95)
    print(f"selftest (e) tied rule: early null -> late null; early 0.95 -> late below 0.95: {all(ok[-2:])}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def design_table():
    """Shape only: for each slot, the strength giving a 20 % lower incidence over years 10-20 after 5 years of treatment, and the ratio per 5-year period."""
    d = {"ages": np.arange(50.0, 70.5, 1.0), "male": 0.5, "ttreat": 5.0}
    print("S3 ROUND 3 DESIGN TABLE (no target): ages 50-70, 5 years of aspirin; each slot scaled to an incidence ratio 0.80 over years 10-20 (arbitrary scale)")
    for slot in (8, 9, 10):
        c = calibrate(slot, d, 10.0, 20.0, 0.80)
        if c != c:
            print(f"  slot {slot} ({C.SITE[slot]}): 0.80 over years 10-20 NOT reachable"); continue
        pre = series(c, slot, d, 25.0)
        row = [ratios(c, slot, d, a, a + 5, pre)[0] for a in (0, 5, 10, 15, 20)]
        print(f"  slot {slot} ({C.SITE[slot]}): multiplier {np.exp(-c):.3f} ; incidence ratio by period 0-5, 5-10, 10-15, 15-20, 20-25: " + ", ".join(f"{v:.3f}" for v in row))
    print("\nStrongest possible effect (multiplier 0.0025 on the slot, i.e. the property almost switched off while aspirin is taken):")
    for tt in (5.0, 10.0):
        dd = {**d, "ttreat": tt}
        for slot in (8, 9, 10):
            pre = series(6.0, slot, dd, 25.0)
            row = [ratios(6.0, slot, dd, a, a + 5, pre)[0] for a in (0, 5, 10, 15, 20)]
            print(f"  {tt:.0f} y of aspirin, slot {slot} ({C.SITE[slot]}): incidence ratio by period 0-5 ... 20-25: " + ", ".join(f"{v:.3f}" for v in row))
    print("\nPromotion slot tied to a small early effect (incidence ratio years 0-5 fixed at 0.95 or 0.90): late ratios")
    for tt in (5.0, 10.0):
        dd = {**d, "ttreat": tt}
        for early in (0.95, 0.90):
            c = calibrate(9, dd, 0.0, 5.0, early)
            pre = series(c, 9, dd, 25.0)
            print(f"  {tt:.0f} y of aspirin, years 0-5 at {early}: years 10-20 incidence {ratios(c, 9, dd, 10, 20, pre)[0]:.3f}, death {ratios(c, 9, dd, 10, 20, pre)[1]:.3f}")
    return 0


def tied_predict(e):
    """Rule of results/s3_round3_plan.md: c on the promotion slot from the EARLY (trial-period) incidence ratio of the same source,
    then the LATE (post-trial) incidence and death ratios. e = one source block of results/s3_round3_extracted.json."""
    d = e["design"]
    m, lo_age = float(d["mean_age"]), float(d["min_age"])
    ages = np.arange(lo_age, 2 * m - lo_age + 0.5, 1.0)
    des = {"ages": ages, "male": float(d["male_share"]), "ttreat": float(d["years_on_aspirin"])}
    a0, a1, b1 = 0.0, float(d["early_end"]), float(d["late_end"])
    out = {}
    for tag in ("value", "lo", "hi"):
        tgt = float(e["early_incidence"][tag])
        f = lambda c: ratios(c, 9, des, a0, a1)[0] - tgt
        c = brentq(f, -3.0, 6.0)
        out[tag] = (c, [ratios(c, 9, des, a1, end) for end in (b1, b1 - 2.5, b1 + 2.5)])
    return des, out


def read(path):
    js = json.loads(Path(path).read_text())
    print("S3 ROUND 3 HELD-OUT READ (once): late effect tied to the early effect by C2 (promotion slot), rival 'late = early' and reference 'late = 1'")
    for name, e in js["sources"].items():
        if e.get("unavailable"):
            print(f"\n{name}: full text unavailable -> dropped (recorded, not replaced by the abstract)"); continue
        des, out = tied_predict(e)
        E = e["early_incidence"]; Li = e.get("late_incidence"); Ld = e.get("late_death")
        print(f"\n{name}: ages {des['ages'][0]:.0f}-{des['ages'][-1]:.0f}, men {des['male']:.2f}, {des['ttreat']} y on aspirin; early (calibration, 0-{e['design']['early_end']} y) {E['value']} ({E['lo']}-{E['hi']})")
        c, rows = out["value"]
        band = sorted([out["lo"][1][0][0], out["hi"][1][0][0]])
        print(f"  C2 tied: multiplier on g {np.exp(-c):.3f}; predicted late incidence {rows[0][0]:.3f} (band from early CI {band[0]:.3f}-{band[1]:.3f}); late death {rows[0][1]:.3f}; late end -2.5/+2.5 y: {rows[1][0]:.3f}/{rows[2][0]:.3f}")
        for lab, T, k in (("late incidence", Li, 0), ("late death", Ld, 1)):
            if not T or T.get("value") is None:
                print(f"  {lab}: not reported, not judged"); continue
            ins = lambda v: T["lo"] <= v <= T["hi"]
            c2 = [ins(r[k]) for r in rows]
            print(f"  {lab}: published {T['value']} ({T['lo']}-{T['hi']}) ; C2 tied inside {c2[0]} (sensitivity {c2[1:]})" + (" FRAGILE" if len(set(c2)) > 1 else "")
                  + f" ; rival late = early {E['value']}: inside {ins(E['value'])} ; reference 1.0 inside {ins(1.0)}"
                  + (" ; C2 NOT SEPARATED from the rival" if c2[0] and ins(E['value']) else ""))
    print("\nVerdict per the plan: C2 tied passes a source if every reported late target is inside at the central end; it survives with two sources. No clinical claim.")
    return 0


if __name__ == "__main__":
    if "--read" in sys.argv:
        sys.exit(read(sys.argv[sys.argv.index("--read") + 1]))
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--design" in sys.argv:
        sys.exit(design_table())
    print(__doc__)
