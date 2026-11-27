#!/usr/bin/env python3
"""One read of the frozen forms on the V2 held-out sources (program/TARGETS-V2.md section 5, frozen in commit e6cf2be before the numbers were read)

    python3 -P sim/v2_holdout_read.py --selftest > results/v2_holdout_selftest.txt
    python3 -P sim/v2_holdout_read.py results/targets_v2_holdout.json > results/v2_holdout_log.txt

Deterministic; reads only the extracted published numbers (no individual data). Nothing is fitted: C2 with the E21 numbers, logage beta 5.3334,
constant-rate relaxation 0.0959 per year, all frozen in results/gt7_logage_log.txt. Hypothesis generation only; no clinical claim; not advice.
Note on the rule: section 5 names sensitivity values for H2 only (stop age 40 and 60); H1 is read at its midpoints only.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import chi2

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gt7_logage as L   # noqa: E402

BETA, DRATE, START = 5.3334, 0.0959, 20.0
FORMS = ("C2", "logage", "const")
PAIR_TOL = 2.5


def share_model(form, T, stop):
    if form == "logage":
        return 100 * float(L.w_logage(T, stop, BETA))
    if form == "const":
        return 100 * float(L.w_const(T, stop, DRATE))
    hn = float(L.h_never(T)[0])
    hc = float(L.h_c2(T, START, T)[0])
    hf = float(L.h_c2(T, START, stop)[0])
    return 100 * (hf - hn) / (hc - hn)


def poisson_ci(k):
    lo = 0.0 if k == 0 else chi2.ppf(0.025, 2 * k) / 2
    return lo, chi2.ppf(0.975, 2 * k + 2) / 2


def band_rate(table, lo, hi):
    for r in table:
        if r["lo"] == lo and r["hi"] == hi:
            return r["rate"]
    return None


def h1_rows(h1, out):
    rows, dropped = [], []
    for r in h1["table3_rows"]:
        N = band_rate(h1["table2_nonsmoker_rates"], r["att_lo"], r["att_hi"])
        k = r.get("observed_deaths")
        A, B = r.get("observed_rate_A"), r.get("expected_rate_B")
        why = None
        if N is None:
            why = "no non-smoker rate for this band"
        elif k is None:
            why = "number of deaths not reported"
        elif k < 5:
            why = f"{k} deaths (< 5)"
        elif A is None or B is None or B - N <= 0:
            why = "A or B missing, or B not above N"
        if why:
            dropped.append((r.get("verbatim_row", ""), why))
            continue
        klo, khi = poisson_ci(k)
        sh = 100 * (A - N) / (B - N)
        lo, hi = 100 * (A * klo / k - N) / (B - N), 100 * (A * khi / k - N) / (B - N)
        stop, att = (r["stop_lo"] + r["stop_hi"]) / 2, (r["att_lo"] + r["att_hi"]) / 2
        rows.append({"label": f"stop {r['cessation_age_range']}, attained {r['attained_age_band']}", "stop": stop, "att": att, "k": k,
                     "pub": sh, "lo": lo, "hi": hi, "model": {f: share_model(f, att, stop) for f in FORMS}})
    for v, why in dropped:
        print(f"  dropped: {v!r}: {why}", file=out)
    return rows


def h2_rows(h2, stop):
    hn = h2["never_smokers"]["hr"]
    tmid = (5.0, 12.5, 15.5)
    rows = []
    for r, t in zip(h2["lung_table3"], tmid):
        pub, lo, hi = (100 * (x - hn) / (1 - hn) for x in (r["hr"], r["lo"], r["hi"]))
        rows.append({"label": f"{r['group']} (t {t}), stop {stop:.0f}", "stop": stop, "att": stop + t, "k": r.get("cases"),
                     "pub": pub, "lo": min(lo, hi), "hi": max(lo, hi), "model": {f: share_model(f, stop + t, stop) for f in FORMS}})
    return rows


def show(rows, out):
    print("    row                                         deaths  published (interval)        C2            logage        const", file=out)
    for r in rows:
        cells = "  ".join(f"{r['model'][f]:6.2f} {'in ' if r['lo'] <= r['model'][f] <= r['hi'] else 'OUT'}" for f in FORMS)
        print(f"    {r['label'][:44]:44s} {str(r['k']):>6s}  {r['pub']:6.2f} ({r['lo']:6.2f}-{r['hi']:6.2f})     {cells}", file=out)
    return {f: sum(r["lo"] <= r["model"][f] <= r["hi"] for r in rows) for f in FORMS}


def signature(rows, out):
    """Pairs with about the same time since stopping and different stop ages: does the share rise with the stop age?"""
    pub_up = lg_up = n = 0
    for i, a in enumerate(rows):
        for b in rows[i + 1:]:
            ta, tb = a["att"] - a["stop"], b["att"] - b["stop"]
            if abs(ta - tb) <= PAIR_TOL and a["stop"] != b["stop"]:
                lo_, hi_ = (a, b) if a["stop"] < b["stop"] else (b, a)
                n += 1
                pub_up += hi_["pub"] > lo_["pub"]
                lg_up += hi_["model"]["logage"] > lo_["model"]["logage"]
    print(f"  signature pairs (time since stopping within {PAIR_TOL} y, different stop ages): {n} ; published share rises with stop age in {pub_up} ; "
          f"logage predicts a rise in {lg_up} ; constant rate predicts no change by construction", file=out)
    return n, pub_up


def verdict(counts, total, sens=None):
    res = {}
    for f in FORMS:
        ok = total > 0 and counts[f] / total >= 0.70
        if sens is not None:
            ok = ok and all(c[f] / t >= 0.50 for c, t in sens)
        res[f] = ok
    return res


def run(data, out=sys.stdout):
    print("ONE READ OF THE FROZEN FORMS ON THE V2 HELD-OUT SOURCES (rule: program/TARGETS-V2.md section 5, commit e6cf2be)", file=out)
    print(f"  forms frozen: C2 (E21 numbers), logage beta {BETA}, constant rate {DRATE} per year ; start age {START:.0f} ; nothing fitted", file=out)
    result = {}
    h1 = data.get("H1_wakai2001", {})
    if h1.get("found"):
        print("\nH1 Wakai et al. 2001 (PMID 11509112), Japanese men, lung cancer mortality, share = (A - N)/(B - N), exact Poisson interval on the deaths behind A", file=out)
        rows = h1_rows(h1, out)
        c = show(rows, out)
        print(f"  inside, of {len(rows)} eligible rows: " + " ; ".join(f"{f} {c[f]}" for f in FORMS), file=out)
        sig = signature(rows, out)
        result["H1"] = {"counts": c, "n": len(rows), "pass": verdict(c, len(rows)), "signature": sig}
    else:
        print("\nH1 not found in the extraction: not read", file=out)
    h2 = data.get("H2_park2024", {})
    if h2.get("found"):
        print("\nH2 Park et al. 2024 (PMID 38319658), Korean men, lung cancer incidence, share = (HR - HR never)/(1 - HR never)", file=out)
        per = {}
        for stop in (50.0, 40.0, 60.0):
            print(f"  stop age {stop:.0f}" + (" (central)" if stop == 50 else " (sensitivity)"), file=out)
            rows = h2_rows(h2, stop)
            per[stop] = (show(rows, out), len(rows))
        c, n = per[50.0]
        result["H2"] = {"counts": c, "n": n, "pass": verdict(c, n, [per[40.0], per[60.0]]), "sens": {s: per[s][0] for s in (40.0, 60.0)}}
        print(f"  inside at stop 50, of {n}: " + " ; ".join(f"{f} {c[f]}" for f in FORMS) + " ; at 40: " +
              " ; ".join(f"{f} {per[40.0][0][f]}" for f in FORMS) + " ; at 60: " + " ; ".join(f"{f} {per[60.0][0][f]}" for f in FORMS), file=out)
    else:
        print("\nH2 not found in the extraction: not read", file=out)
    print("\n" + "=" * 78, file=out)
    for h, r in result.items():
        print(f"{h}: passes (>= 70 % inside" + (", >= 50 % at the sensitivity values" if h == "H2" else "") + "): " +
              " ; ".join(f"{f} {'PASS' if r['pass'][f] else 'fail'}" for f in FORMS), file=out)
    lg = [r["pass"]["logage"] and not r["pass"]["const"] for r in result.values()]
    print(f"logage preferred over the constant rate on a source where it passes and the constant rate fails: {any(lg)} ; "
          "see the signature line for the secondary read. Exploratory reading rules of TARGETS-V2.md; no clinical claim.", file=out)
    return result


def selftest():
    import io
    ok = []
    lo, hi = poisson_ci(10)
    ok.append(abs(lo - 4.7954) < 1e-3 and abs(hi - 18.3904) < 1e-3)
    print(f"selftest (a) exact Poisson interval for 10 deaths {lo:.3f}-{hi:.3f} (4.795-18.390): {ok[-1]}")
    ok.append(abs(share_model("logage", 60.0, 50.0) - 100 * (50 / 60) ** BETA) < 1e-12 and abs(share_model("const", 60.0, 50.0) - 100 * np.exp(-10 * DRATE)) < 1e-12
              and abs(share_model("C2", 63.0, 63.0) - 100) < 1e-9)
    print(f"selftest (b) model shares: closed forms and C2 limit: {ok[-1]}")
    # made-up source in which the published shares equal logage exactly: logage must be inside every row and pass
    nz = [{"lo": 60, "hi": 69, "rate": 50.0}, {"lo": 70, "hi": 79, "rate": 100.0}]
    rows3 = []
    for (s0, s1), (a0, a1) in (((45, 54), (60, 69)), ((55, 64), (70, 79)), ((50, 59), (60, 69)), ((60, 69), (70, 79))):
        N = 50.0 if a0 == 60 else 100.0
        B = N * 20
        w = (((s0 + s1) / 2) / ((a0 + a1) / 2)) ** BETA
        rows3.append({"cessation_age_range": f"{s0}-{s1}", "stop_lo": s0, "stop_hi": s1, "attained_age_band": f"{a0}-{a1}", "att_lo": a0, "att_hi": a1,
                      "observed_rate_A": N + w * (B - N), "expected_rate_B": B, "observed_deaths": 40, "verbatim_row": "fake"})
    rows3.append({"cessation_age_range": "65-74", "stop_lo": 65, "stop_hi": 74, "attained_age_band": "70-79", "att_lo": 70, "att_hi": 79,
                  "observed_rate_A": 500.0, "expected_rate_B": 900.0, "observed_deaths": 3, "verbatim_row": "few deaths"})
    fake = {"H1_wakai2001": {"found": True, "table2_nonsmoker_rates": nz, "table3_rows": rows3},
            "H2_park2024": {"found": True, "never_smokers": {"hr": 0.1},
                            "lung_table3": [{"group": g, "hr": 0.1 + 0.9 * np.exp(-DRATE * t), "lo": 0.1 + 0.9 * np.exp(-DRATE * t) * 0.97,
                                             "hi": 0.1 + 0.9 * np.exp(-DRATE * t) * 1.03, "cases": 100} for g, t in (("<10", 5.0), ("10-15", 12.5), (">=15", 15.5))]}}
    buf = io.StringIO()
    r = run(fake, out=buf)
    txt = buf.getvalue()
    ok.append(r["H1"]["n"] == 4 and r["H1"]["counts"]["logage"] == 4 and r["H1"]["pass"]["logage"] and "3 deaths (< 5)" in txt)
    print(f"selftest (c) made-up H1 equal to logage: 4 eligible rows (one dropped for 3 deaths), logage inside 4 and passes: {ok[-1]}")
    ok.append(r["H2"]["counts"]["const"] == 3 and r["H2"]["sens"][40.0]["const"] == 3 and r["H2"]["pass"]["const"])
    print(f"selftest (d) made-up H2 equal to the constant rate: inside 3 of 3 at every stop age, passes: {ok[-1]}")
    n, up = r["H1"]["signature"]
    ok.append(n >= 1 and up == n)
    print(f"selftest (e) signature read on the made-up logage source: {up} of {n} pairs rise: {ok[-1]}")
    fake["H1_wakai2001"]["table3_rows"][0]["observed_rate_A"] *= 3          # planted fault: one row far off
    r2 = run(fake, out=io.StringIO())
    ok.append(r2["H1"]["counts"]["logage"] == 3)
    print(f"selftest (f) planted fault (one rate x 3) moves that row outside: {ok[-1]}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    run(json.loads(Path(sys.argv[1]).read_text()))
