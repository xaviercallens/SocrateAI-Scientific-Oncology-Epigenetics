#!/usr/bin/env python3
"""EXPLORATORY variant of the H1 read (Wakai 2001), written AFTER the frozen read showed that the source does not fit the rule (10-year bands in Table III,
5-year bands in Table II). Not a held-out test: the definition is changed after the source was read.

    python3 -P sim/v2_wakai_explore.py results/targets_v2_holdout.json > results/v2_wakai_explore_log.txt

Change: N for a 10-year band = pooled non-smoker rate of its two 5-year bands (deaths / person-years; the 80-84 band is used alone); model ages = the
printed mean stop age and mean attained age of each row instead of midpoints. Rows with fewer than 5 deaths are dropped as in the rule. No clinical claim.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2_holdout_read as R   # noqa: E402


def pooled(t2, lo, hi):
    b = [r for r in t2 if r["lo"] is not None and r["lo"] >= lo and r["hi"] <= hi]
    d, py = sum(r["deaths"] for r in b), sum(r["person_years"] for r in b)
    return d, py, [f"{r['lo']}-{r['hi']}" for r in b]


def main():
    h1 = json.loads(Path(sys.argv[1]).read_text())["H1_wakai2001"]
    unit = h1["table2_nonsmoker_rates"][0]["rate_unit"]
    # check the unit: Table II rate must equal deaths / person-years times the printed scale
    r0 = next(r for r in h1["table2_nonsmoker_rates"] if r["deaths"])
    scale = r0["rate"] / (r0["deaths"] / r0["person_years"])
    print(f"EXPLORATORY H1 VARIANT (not a test) ; rate unit '{unit}' ; implied scale {scale:.0f}")
    rows = []
    for r in h1["table3_rows"]:
        d, py, bands = pooled(h1["table2_nonsmoker_rates"], r["att_lo"], r["att_hi"])
        N = scale * d / py
        k, A, B = r["observed_deaths"], r["observed_rate_A"], r["expected_rate_B"]
        stop, att = r.get("stop_mean"), r.get("att_mean")
        if k is None or k < 5 or stop is None or att is None or B <= N:
            print(f"  dropped: stop {r['cessation_age_range']}, attained {r['attained_age_band']}: deaths {k}")
            continue
        klo, khi = R.poisson_ci(k)
        rows.append({"label": f"stop {r['cessation_age_range']} (mean {stop}), att {r['attained_age_band']} ({att})", "stop": stop, "att": att, "k": k,
                     "pub": 100 * (A - N) / (B - N), "lo": 100 * (A * klo / k - N) / (B - N), "hi": 100 * (A * khi / k - N) / (B - N),
                     "model": {f: R.share_model(f, att, stop) for f in R.FORMS}})
        print(f"  N for {r['attained_age_band']}: pooled {bands}: {d} deaths / {py:.0f} person-years = {N:.1f}")
    c = R.show(rows, sys.stdout)
    print(f"  inside, of {len(rows)} rows: " + " ; ".join(f"{f} {c[f]}" for f in R.FORMS))
    R.signature(rows, sys.stdout)


if __name__ == "__main__":
    main()
