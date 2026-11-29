#!/usr/bin/env python3
"""Units U3, U4, U5, U6, U9 (plan and rules: results/unitval_round3_plan.md, frozen before any value was retrieved).

    python3 -P sim/unitval_round3.py --selftest
    python3 -P sim/unitval_round3.py        # reads results/unitval_r3_u3.json, _u4.json, _u5.json, _u6.json, _u9.json (those present)
"""
import json, math, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
ROOT = Path(__file__).resolve().parents[1]
TOL = 0.69


def mid(b):
    return (b["age_lo"] + b["age_hi"]) / 2 if b.get("age_hi") is not None else b["age_lo"] + 5


# ---- U3
def fit_scale(shape, obs):
    """one free positive scale A minimising the maximum |log error| of A x shape against obs: closed form"""
    d = np.log(obs) - np.log(shape)
    return math.exp((d.max() + d.min()) / 2), float((d.max() - d.min()) / 2)


def u3(bands):
    bs = sorted((b for b in bands if b.get("share") and b["share"] > 0), key=mid)
    if len(bs) < 4:
        return "NOT ASSESSABLE", {}
    T, y = np.array([mid(b) for b in bs]), np.array([b["share"] for b in bs])
    f = lambda s: fit_scale((np.exp(s * T) - 1) / s, y)[1]
    r = minimize_scalar(f, bounds=(0.001, 0.5), method="bounded", options={"xatol": 1e-6})
    grid = np.linspace(0.001, 0.5, 500)
    eg = min(float(r.fun), min(f(s) for s in grid))
    s = float(r.x) if r.fun <= eg + 1e-12 else float(grid[int(np.argmin([f(s) for s in grid]))])
    en = fit_scale(T, y)[1]
    v = "FAIL" if eg >= TOL else ("PASS" if en >= TOL else "INCONCLUSIVE")
    return v, dict(s=s, growth_err=eg, neutral_err=en, n=len(bs))


# ---- U4
def u4(sources):
    ok = [s for s in sources if s.get("healthy") and s.get("direction") in ("rise", "no change", "fall")]
    rise = {s.get("independent_group", s.get("pmid")) for s in ok if s["direction"] == "rise"}
    opp = [s for s in ok if s["direction"] != "rise"]
    return ("CONTRADICTED" if opp else ("SUPPORTED" if len(rise) >= 2 else "NOT ASSESSABLE")), dict(rise=len(rise), opposite=[s.get("pmid") for s in opp])


# ---- U5 / U9 monotone series
def series(bands, key="value"):
    bs = sorted((b for b in bands if b.get(key) is not None and b["age_lo"] >= 18), key=mid)
    return np.array([b[key] for b in bs], float)


def monotone(y, direction):
    """direction -1 fall, +1 rise. Returns 'ok', 'step' (overall right, step condition fails) or 'wrong' (overall wrong)."""
    if len(y) < 4:
        return "short"
    y = y if direction < 0 else -y                      # now a fall is expected, in the sign-flipped scale for a rise
    if not (y[-1] < y[0]):
        return "wrong"
    ups = [(b - a) / abs(a) for a, b in zip(y[:-1], y[1:]) if b > a]
    return "ok" if (len(ups) == 0 or (len(ups) == 1 and ups[0] <= 0.10)) else "step"


def u5(cohorts):
    c = [x for x in cohorts if len(series(x.get("naive_cd8", []))) >= 4 and len(series(x.get("naive_cd4", []))) >= 4]
    if not c:
        return "NOT ASSESSABLE", {}
    p = max(c, key=lambda x: x.get("n_total") or 0)
    r8, r4 = monotone(series(p["naive_cd8"]), -1), monotone(series(p["naive_cd4"]), -1)
    v = "SUPPORTED" if r8 == r4 == "ok" else "CONTRADICTED"
    info = dict(cohort=p["name"], cd8=r8, cd4=r4)
    for k in ("naive_cd8", "naive_cd4"):
        y = series(p[k]); t = np.array(sorted(mid(b) for b in p[k] if b.get("value") is not None and b["age_lo"] >= 18))
        info[k + "_fold"] = float(y[-1] / y[0])
        lin = np.polyfit(t, y, 1); ex = np.polyfit(t, np.log(y), 1)
        info[k + "_better"] = "exponential" if np.sum((np.exp(np.polyval(ex, t)) - y) ** 2) < np.sum((np.polyval(lin, t) - y) ** 2) else "linear"
    return v, info


def u9(sources):
    res = {s["name"]: monotone(series(s["bands"]), +1) for s in sources if len(series(s["bands"])) >= 4}
    if len(res) < 2:
        return "NOT ASSESSABLE", res
    if any(r == "wrong" for r in res.values()):
        return "CONTRADICTED", res
    return ("SUPPORTED" if all(r == "ok" for r in res.values()) else "INCONCLUSIVE"), res


# ---- U6
def gm(x):
    return math.sqrt(x["lo"] * x["hi"]) if x.get("lo") and x.get("hi") else x.get("value")


def u6(organs):
    out = {}
    for o in organs:
        ratios = []
        for q in ("stem_cells", "divisions_per_year"):
            t, m = o.get("table", {}).get(q), o.get("measured", {}).get(q)
            if t and m and gm(m) and not m.get("cited_by_table"):
                ratios.append(t / gm(m))
        if ratios:
            worst = max(max(r, 1 / r) for r in ratios)
            out[o["organ"]] = ("CONSISTENT" if worst <= 3 else ("DISCREPANT" if worst > 10 else "BORDERLINE"), [round(r, 3) for r in ratios])
    if len(out) < 2:
        return "NOT ASSESSABLE", out
    st = [v[0] for v in out.values()]
    return ("FAIL" if "DISCREPANT" in st else ("PASS" if all(s == "CONSISTENT" for s in st) else "INCONCLUSIVE")), out


def selftest():
    ok = []
    B = lambda lo, **k: dict(age_lo=lo, age_hi=lo + 9, **k)
    T = np.array([24.5, 34.5, 44.5, 54.5, 64.5, 74.5])
    g = 1e-4 * (np.exp(0.08 * T) - 1) / 0.08
    v, i = u3([B(int(t - 4.5), share=float(s)) for t, s in zip(T, g)])
    ok.append(v == "PASS" and abs(i["s"] - 0.08) < 0.002 and i["growth_err"] < 1e-3)
    v, i = u3([B(int(t - 4.5), share=float(1e-4 * t)) for t in T])
    ok.append(v == "INCONCLUSIVE" and i["neutral_err"] < 1e-9)
    ok.append(u3([B(20, share=0.5), B(30, share=0.001), B(40, share=0.4), B(50, share=0.0005)])[0] == "FAIL" and u3([B(20, share=0.1)])[0] == "NOT ASSESSABLE")
    S = lambda d, grp, h=True: dict(direction=d, independent_group=grp, healthy=h, pmid=grp)
    ok.append(u4([S("rise", "a"), S("rise", "b")])[0] == "SUPPORTED" and u4([S("rise", "a"), S("rise", "a")])[0] == "NOT ASSESSABLE" and u4([S("rise", "a"), S("rise", "b"), S("fall", "c")])[0] == "CONTRADICTED" and u4([S("rise", "a"), S("rise", "b"), S("fall", "c", False)])[0] == "SUPPORTED")
    ok.append(monotone(np.array([10, 8, 6, 4.0]), -1) == "ok" and monotone(np.array([10, 8, 8.5, 4.0]), -1) == "ok" and monotone(np.array([10, 8, 9.5, 4.0]), -1) == "step"
              and monotone(np.array([10, 10.5, 9, 9.5, 4.0]), -1) == "step" and monotone(np.array([4, 6, 8, 10.0]), -1) == "wrong" and monotone(np.array([1, 2, 3, 4.0]), +1) == "ok"
              and monotone(np.array([1, 2, 1.9, 4.0]), +1) == "ok" and monotone(np.array([4, 3, 2, 1.0]), +1) == "wrong" and monotone(np.array([1, 2.0]), +1) == "short")
    mk = lambda ys: [B(20 + 10 * k, value=y) for k, y in enumerate(ys)]
    ok.append(u5([dict(name="x", n_total=5, naive_cd8=mk([400, 300, 200, 100]), naive_cd4=mk([600, 550, 500, 450]))])[0] == "SUPPORTED"
              and u5([dict(name="x", n_total=5, naive_cd8=mk([400, 300, 200, 100]), naive_cd4=mk([600, 650, 700, 750]))])[0] == "CONTRADICTED"
              and u5([dict(name="x", n_total=5, naive_cd8=mk([400, 300, 200]), naive_cd4=mk([600, 550, 500]))])[0] == "NOT ASSESSABLE")
    src = lambda n, ys: dict(name=n, bands=mk(ys))
    ok.append(u9([src("a", [1, 1.5, 2, 3]), src("b", [1, 2, 2.5, 2.6])])[0] == "SUPPORTED" and u9([src("a", [1, 1.5, 2, 3])])[0] == "NOT ASSESSABLE"
              and u9([src("a", [1, 1.5, 2, 3]), src("b", [3, 2, 1.5, 1])])[0] == "CONTRADICTED" and u9([src("a", [1, 1.5, 2, 3]), src("b", [1, 3, 2, 4])])[0] == "INCONCLUSIVE")
    O = lambda n, ts, ms, td=None, md=None, cited=False: dict(organ=n, table=dict(stem_cells=ts, divisions_per_year=td), measured=dict(stem_cells=dict(value=ms, cited_by_table=cited), divisions_per_year=(dict(value=md) if md else None)))
    ok.append(u6([O("a", 100, 80), O("b", 10, 20, 5, 4)])[0] == "PASS" and u6([O("a", 100, 80), O("b", 1e8, 1e5)])[0] == "FAIL" and u6([O("a", 100, 80), O("b", 100, 20)])[0] == "INCONCLUSIVE"
              and u6([O("a", 100, 80)])[0] == "NOT ASSESSABLE" and u6([O("a", 100, 80), O("b", 1e8, 1e5, cited=True)])[0] == "NOT ASSESSABLE"
              and abs(gm(dict(lo=50000, hi=200000)) - 100000) < 1e-6)
    print("selftest (U3 growth recovered, U3 neutral inconclusive, U3 fail and short, U4, monotone rule, U5, U9, U6):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    R = ROOT / "results"
    load = lambda n: json.loads((R / n).read_text()) if (R / n).exists() else None
    d = load("unitval_r3_u3.json")
    if d:
        cand = [t for t in d["tissues"] if len([b for b in t["bands"] if b.get("share")]) >= 4]
        if cand:
            p = max(cand, key=lambda t: t.get("n_healthy_donors") or 0)
            v, i = u3(p["bands"])
            print(f"U3 primary tissue {p['tissue']} ({p.get('n_healthy_donors')} healthy donors, PMID {p.get('pmid')}, {p.get('access')}): " + ", ".join(f"{mid(b):g}: {b['share']:.4g}" for b in sorted(p["bands"], key=mid) if b.get("share")))
            print(f"  growth form: s {i['s']:.4f} per year, max |log error| {i['growth_err']:.2f}; neutral rival max |log error| {i['neutral_err']:.2f}")
            for t in cand:
                if t is not p:
                    v2, i2 = u3(t["bands"]); print(f"  sensitivity {t['tissue']}: {v2}; s {i2.get('s', float('nan')):.4f}, growth {i2.get('growth_err', float('nan')):.2f}, neutral {i2.get('neutral_err', float('nan')):.2f}")
        else:
            v = "NOT ASSESSABLE"
            print("U3: no tissue with at least 4 numeric age bands; tissues listed: " + ", ".join(f"{t['tissue']} ({len(t['bands'])} bands)" for t in d["tissues"]))
        print("VERDICT U3 (frozen rule):", v, "\n")
    d = load("unitval_r3_u4.json")
    if d:
        for s in d["sources"]:
            print(f"  U4 source PMID {s.get('pmid')} | {s.get('tissue')} | {s.get('sites')} | {s.get('direction')} | healthy {s.get('healthy')} | group {s.get('independent_group')} | {s.get('access')}")
        v, i = u4(d["sources"]); print(f"VERDICT U4 (frozen rule): {v} ({i['rise']} independent sources report a rise; opposite: {i['opposite'] or 'none'})\n")
    d = load("unitval_r3_u5.json")
    if d:
        v, i = u5(d["cohorts"]); print(f"U5: {i}"); print("VERDICT U5 (frozen rule):", v, "\n")
    d = load("unitval_r3_u9.json")
    if d:
        for s in d["sources"]:
            print(f"  U9 source {s['name']} (PMID {s.get('pmid')}, {s.get('marker')}, {s.get('statistic')}, {s.get('access')}): " + ", ".join(f"{mid(b):g}: {b['value']}" for b in sorted(s["bands"], key=mid) if b.get("value") is not None))
        v, i = u9(d["sources"]); print(f"U9 per source: {i}"); print("VERDICT U9 (frozen rule):", v, "\n")
    d = load("unitval_r3_u6.json")
    if d:
        v, i = u6(d["organs"])
        for k, (st, r) in i.items():
            print(f"  U6 {k}: {st}; ratios table / measured (stem cells, divisions per year where available) {r}")
        print("VERDICT U6 (frozen rule):", v)
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
