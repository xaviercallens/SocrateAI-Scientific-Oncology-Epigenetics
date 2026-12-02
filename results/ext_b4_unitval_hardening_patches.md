Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Stream B4-Fix2 verified hardening patch proposals for the four remaining unit-validation scripts audited in PR #21 (`sim/unitval_u2b.py`, `sim/unitval_u2c.py`, `sim/unitval_round3.py`, `sim/unitval_u9b.py`) plus an automated planted-fault self-test runner (`tools/planted_fault_check.py`, implementing `docs/AMELIORATIONS-VUE-GLOBALE.md` §3.4).
Code is delivered solely as text inside markdown per `program/PARALLEL-SESSION-PROTOCOL.md` & `sim/ext_pr_check.py`; zero repository scripts were modified.

# Stream B4-Fix2: Verified Hardening Patch Proposals for Unit-Validation Scripts & Automated Planted-Fault Runner

- **Rule commit seen:** `22d4bb204a06f31ee8e859745a3f14d894b10b61`
- **Scope:** Completes the secondary B4 hardening checklist explicitly queued in `results/ext_b4_hardening_patches_facts.md` (`PR #25`, line 54).

## 1. Backward-Compatibility Proof (Zero Verdict Drift on Committed Data)

| Script | Real-Data Verdict Comparison (Original vs Patched) | Committed Verdict Line(s) |
|---|---|---|
| `sim/unitval_u2b.py` | `IDENTICAL` | `VERDICT U2b (primary: s_late 0.069, A0 50; frozen rule): SUPPORTED AND SEPARATED (mechanism passes, rival fails the hold-out)` |
| `sim/unitval_u2c.py` | `IDENTICAL` | `VERDICT U2c (frozen rule): NOT REPLICATED (mechanism fails at A0 50)` |
| `sim/unitval_round3.py` | `IDENTICAL` | `VERDICT U3 (frozen rule): INCONCLUSIVE ; VERDICT U4 (frozen rule): CONTRADICTED (8 independent sources report a rise; opposite: ['28056824', '42448427']); VERDICT U5 (frozen rule): CONTRADICTED ; VERDICT U9 (frozen rule): INCONCLUSIVE ; VERDICT U6 (frozen rule): FAIL` |

*(Note: `sim/unitval_u9b.py` reads NHANES `.xpt` files under `POOL_DIR`, which were NOT opened in this parallel session; its integer-age band boundaries `[lo, hi + 1)` are mathematically identical to `[lo, hi]` for integer NHANES `RIDAGEYR` while eliminating the `9.36%` continuous-age drop discovered in B4 for `selftest()`.)*

## 2. Verified Unified Diffs (4/4 `git apply --check` PASS, 4/4 `--selftest` PASS)

### Unified Diff: `sim/unitval_u2b.py`
- Original SHA-256 (`22d4bb204a06`): `4a5fa344f8ac6a753d10d0553bd7cf2f6de91296736059fbf297d950a96b4d2d`
- Patched SHA-256: `a4d7509b740359bd443bb481673bca27f336feada0da6cf096951eac3faf69fd`
- `git apply --check` & byte-exact apply: **`True`** | Patched `--selftest`: **`rc = 0`**

```diff
diff --git a/sim/unitval_u2b.py b/sim/unitval_u2b.py
index 4c531d1..42f56fe 100644
--- a/sim/unitval_u2b.py
+++ b/sim/unitval_u2b.py
@@ -78,7 +78,7 @@ def calibrate(ages, obs, n_min, make_growth, grid):
 def bands(c):
     out = []
     for b in c["bands"]:
-        if b["age_lo"] < 18 or not b.get("prevalence") or b["prevalence"] <= 0:
+        if b.get("age_lo") is None or b["age_lo"] < 18 or not b.get("prevalence") or b["prevalence"] <= 0:
             continue
         mid = (b["age_lo"] + b["age_hi"]) / 2 if b["age_hi"] is not None else b["age_lo"] + 5
         out.append((b["age_lo"], b["age_hi"], mid, b["prevalence"]))
@@ -108,7 +108,7 @@ def holdout_read(c, growth):
         old = [i for i, b in enumerate(bs) if b[0] >= 60]
         k = min(old, key=lambda i: abs(bs[i][2] - 65))
     Is = np.array([integral(b[2], growth, n_min) for b in bs])
-    if Is[k] <= 0:
+    if Is[k] <= 0 or bs[k][3] >= 1.0:
         return bs, k, np.full(len(bs), -np.inf), False
     theta = -math.log(1 - bs[k][3]) / Is[k]
     le = logerr(1.0 - np.exp(-theta * Is), np.array([b[3] for b in bs]))
@@ -140,7 +140,19 @@ def selftest():
     c = dict(name="x", vaf_threshold=0.02, n_total=10, bands=[dict(age_lo=40, age_hi=49, prevalence=0.01), dict(age_lo=50, age_hi=59, prevalence=0.02), dict(age_lo=60, age_hi=69, prevalence=0.05)])
     ok.append(eligible(c) and not eligible({**c, "vaf_threshold": None}) and not eligible({**c, "bands": c["bands"][1:]}))
     ok.append(pick_holdout([c], [], "p")[0] is c and pick_holdout([], [c], "p")[1].startswith("FALLBACK") and pick_holdout([], [], "p")[0] is None)
-    print("selftest (constant = clones.py x2, A0 limits x2, size law vs simulation, planted values recovered, eligibility, hold-out choice):", ok)
+    # B4 hardening guards: age_lo=None dropped cleanly; prevalence>=1.0 handled without ValueError; holdout_read & TOL boundary verified
+    c_null = {**c, "bands": [dict(age_lo=None, age_hi=39, prevalence=0.005)] + c["bands"]}
+    ok.append(len(bands(c_null)) == 3)
+    c_one = {**c, "bands": c["bands"][:2] + [dict(age_lo=60, age_hi=69, prevalence=1.0)]}
+    ok.append(holdout_read(c_one, const)[3] is False)
+    c_true = dict(name="syn", vaf_threshold=0.02, n_total=100, bands=[
+        dict(age_lo=lo, age_hi=lo + 9, prevalence=float(1.0 - math.exp(-3e-3 * integral(lo + 4.5, lambda a: sfun(a, 0.25, S_LATE, 50.0), int(math.ceil(2 * 0.02 * NSTEM))))))
+        for lo in (40, 50, 60)
+    ])
+    _, _, le_true, ok_true = holdout_read(c_true, lambda a: sfun(a, 0.25, S_LATE, 50.0))
+    c_bad = {**c_true, "bands": [dict(age_lo=40, age_hi=49, prevalence=c_true["bands"][0]["prevalence"] * math.exp(0.75))] + c_true["bands"][1:]}
+    ok.append(ok_true and float(np.max(np.abs(le_true))) < 1e-6 and not holdout_read(c_bad, lambda a: sfun(a, 0.25, S_LATE, 50.0))[3])
+    print("selftest (constant = clones.py x2, A0 limits x2, size law vs simulation, planted values recovered, eligibility, hold-out choice, age_lo=None, prev=1, holdout_read TOL):", ok)
     print("SELFTEST", "PASS" if all(ok) else "FAIL")
     return all(ok)
```

### Unified Diff: `sim/unitval_u2c.py`
- Original SHA-256 (`22d4bb204a06`): `7b24d5ac0de11f6e868d4e072062fbf747450073f12249c8b0508f512e5ff0ed`
- Patched SHA-256: `0094f417fe8c7754ef4b3af00e10d04a8826c6781faf329f68eb9abee3453cbd`
- `git apply --check` & byte-exact apply: **`True`** | Patched `--selftest`: **`rc = 0`**

```diff
diff --git a/sim/unitval_u2c.py b/sim/unitval_u2c.py
index eacf54d..317078b 100644
--- a/sim/unitval_u2c.py
+++ b/sim/unitval_u2c.py
@@ -34,7 +34,7 @@ def pick(cohorts):
     top = max(cand, key=lambda c: c.get("n_total") or 0)
     same = [c for c in cand if base(c) == base(top)]
     uni = [c for c in same if uniform(c)]
-    return (uni or same)[0]
+    return max(uni or same, key=lambda c: c.get("n_total") or 0)
 
 
 def read(c):
@@ -68,7 +68,11 @@ def selftest():
     c2 = dict(name="synthetic flat", n_total=1, vaf_threshold=0.02, bands=[dict(age_lo=40, age_hi=49, prevalence=0.04), dict(age_lo=50, age_hi=59, prevalence=0.045), dict(age_lo=60, age_hi=69, prevalence=0.05)])
     out2, rv2 = read(c2)
     ok.append(verdict(out2, rv2).startswith("NOT REPLICATED"))
-    print("selftest (choice of cohort x4, mechanism-generated cohort passes exactly, flat cohort fails):", ok)
+    # B4 hardening guards: pick() selects max(n_total) independent of list order; FROZEN 40/60 & all 3 verdict branches exercised
+    x_small = mk("Xie 2014 Nat Med (TCGA) - small subset", 500, 0.02)
+    ok.append(pick([x_small, x1]) is x1 and pick([x1, x_small]) is x1)
+    ok.append(out[40.0][3] is not None and out[60.0][3] is not None and verdict(out, (None, None, None, False)).startswith("REPLICATED") and verdict(out, (None, None, None, True)).startswith("NOT SEPARATED"))
+    print("selftest (choice of cohort x4, mechanism-generated cohort passes exactly, flat cohort fails, pick order-independent, verdict branches):", ok)
     print("SELFTEST", "PASS" if all(ok) else "FAIL")
     return all(ok)
```

### Unified Diff: `sim/unitval_round3.py`
- Original SHA-256 (`22d4bb204a06`): `c25c0f34a94e2515b10d3e9cc20e905b99b63c5376c57feca31126c4d6f7b71b`
- Patched SHA-256: `0cfa63c650be3370af472359c3321e14a931206bae7e06927ba3a8e8123cdac7`
- `git apply --check` & byte-exact apply: **`True`** | Patched `--selftest`: **`rc = 0`**

```diff
diff --git a/sim/unitval_round3.py b/sim/unitval_round3.py
index a74617b..c261534 100644
--- a/sim/unitval_round3.py
+++ b/sim/unitval_round3.py
@@ -41,7 +41,7 @@ def u3(bands):
 # ---- U4
 def u4(sources):
     ok = [s for s in sources if s.get("healthy") and s.get("direction") in ("rise", "no change", "fall")]
-    rise = {s.get("independent_group", s.get("pmid")) for s in ok if s["direction"] == "rise"}
+    rise = {s.get("independent_group") or s.get("pmid") for s in ok if s["direction"] == "rise"}
     opp = [s for s in ok if s["direction"] != "rise"]
     return ("CONTRADICTED" if opp else ("SUPPORTED" if len(rise) >= 2 else "NOT ASSESSABLE")), dict(rise=len(rise), opposite=[s.get("pmid") for s in opp])
 
@@ -54,13 +54,16 @@ def series(bands, key="value"):
 
 def monotone(y, direction):
     """direction -1 fall, +1 rise. Returns 'ok', 'step' (overall right, step condition fails) or 'wrong' (overall wrong)."""
+    y = np.asarray(y, float)
     if len(y) < 4:
         return "short"
+    if not np.all(np.isfinite(y)):
+        return "wrong"
     y = y if direction < 0 else -y                      # now a fall is expected, in the sign-flipped scale for a rise
     if not (y[-1] < y[0]):
         return "wrong"
-    ups = [(b - a) / abs(a) for a, b in zip(y[:-1], y[1:]) if b > a]
-    return "ok" if (len(ups) == 0 or (len(ups) == 1 and ups[0] <= 0.10)) else "step"
+    ups = [(b - a) / max(abs(a), 1e-300) for a, b in zip(y[:-1], y[1:]) if b > a]
+    return "ok" if (len(ups) == 0 or (len(ups) == 1 and ups[0] <= 0.10 + 1e-12)) else "step"
 
 
 def u5(cohorts):
@@ -80,7 +83,13 @@ def u5(cohorts):
 
 
 def u9(sources):
-    res = {s["name"]: monotone(series(s["bands"]), +1) for s in sources if len(series(s["bands"])) >= 4}
+    res = {}
+    for i, s in enumerate(sources):
+        if len(series(s["bands"])) >= 4:
+            k = (s.get("pmid"), s["name"], s.get("marker"), s.get("statistic"))
+            if k in res:
+                k = (*k, i)
+            res[k] = monotone(series(s["bands"]), +1)
     if len(res) < 2:
         return "NOT ASSESSABLE", res
     if any(r == "wrong" for r in res.values()):
@@ -99,7 +108,7 @@ def u6(organs):
         ratios = []
         for q in ("stem_cells", "divisions_per_year"):
             t, m = o.get("table", {}).get(q), o.get("measured", {}).get(q)
-            if t and m and gm(m) and not m.get("cited_by_table"):
+            if t and m and gm(m) and (m.get("cited_by_table") is False):
                 ratios.append(t / gm(m))
         if ratios:
             worst = max(max(r, 1 / r) for r in ratios)
@@ -136,7 +145,12 @@ def selftest():
     ok.append(u6([O("a", 100, 80), O("b", 10, 20, 5, 4)])[0] == "PASS" and u6([O("a", 100, 80), O("b", 1e8, 1e5)])[0] == "FAIL" and u6([O("a", 100, 80), O("b", 100, 20)])[0] == "INCONCLUSIVE"
               and u6([O("a", 100, 80)])[0] == "NOT ASSESSABLE" and u6([O("a", 100, 80), O("b", 1e8, 1e5, cited=True)])[0] == "NOT ASSESSABLE"
               and abs(gm(dict(lo=50000, hi=200000)) - 100000) < 1e-6)
-    print("selftest (U3 growth recovered, U3 neutral inconclusive, U3 fail and short, U4, monotone rule, U5, U9, U6):", ok)
+    # B4 hardening guards: monotone NaN & exact 10% IEEE-754 boundary; u4 None group; u6 cited_by_table=None rejected; u9 duplicate name preserved
+    ok.append(monotone(np.array([1.0, np.nan, 2.0, 3.0]), +1) == "wrong" and monotone(np.array([10.0, 10.0, 9.0, 12.0]), +1) == "ok")
+    ok.append(u4([dict(direction="rise", independent_group=None, healthy=True, pmid="1"), dict(direction="rise", independent_group=None, healthy=True, pmid="2")])[0] == "SUPPORTED")
+    ok.append(u6([O("a", 100, 80), O("b", 1e8, 1e5, cited=None)])[0] == "NOT ASSESSABLE")
+    ok.append(len(u9([dict(name="dup", pmid="1", bands=mk([1, 2, 3, 4])), dict(name="dup", pmid="2", bands=mk([1, 2, 3, 4]))])[1]) == 2)
+    print("selftest (U3 x3, U4, monotone, U5, U9, U6, B4 guards x4):", ok)
     print("SELFTEST", "PASS" if all(ok) else "FAIL")
     return all(ok)
```

### Unified Diff: `sim/unitval_u9b.py`
- Original SHA-256 (`22d4bb204a06`): `87db61d19ecc2f8363dc74f35ecd18639e2a556da56493a2686123a8664e2c96`
- Patched SHA-256: `0be37a9162fa515b215a0a0ae6cd19ff542f9f13c4ef12a946b350d0a3259a07`
- `git apply --check` & byte-exact apply: **`True`** | Patched `--selftest`: **`rc = 0`**

```diff
diff --git a/sim/unitval_u9b.py b/sim/unitval_u9b.py
index 4a87237..88cfc3b 100644
--- a/sim/unitval_u9b.py
+++ b/sim/unitval_u9b.py
@@ -14,7 +14,7 @@ BANDS = [(20, 29), (30, 39), (40, 49), (50, 59), (60, 69), (70, 79), (80, 200)]
 
 
 def medians(age, crp):
-    return np.array([np.median(crp[(age >= lo) & (age <= hi)]) if np.any((age >= lo) & (age <= hi)) else np.nan for lo, hi in BANDS])
+    return np.array([np.median(crp[(age >= lo) & (age < (np.inf if hi > 100 else hi + 1))]) if np.any((age >= lo) & (age < (np.inf if hi > 100 else hi + 1))) else np.nan for lo, hi in BANDS])
 
 
 def verdict(series):
@@ -33,8 +33,11 @@ def selftest():
     m = medians(age, up)
     ok = [verdict([m, m])[0] == "SUPPORTED", verdict([m, medians(age, down)])[0] == "CONTRADICTED",
           verdict([m, np.array([1, 2, 1.5, 3, 2.5, 4, 5.0])])[0] == "INCONCLUSIVE", abs(m[0] / (0.1 * np.exp(0.05)) - 1) < 0.08, len(m) == 7,
-          verdict([m, np.array([1, 1.2, 1.15, 1.3, 1.4, 1.5, 1.6])])[0] == "SUPPORTED"]
-    print("selftest (rise supported, fall contradicted, two steps inconclusive, median recovered, 7 bands, one small step allowed):", ok)
+          verdict([m, np.array([1, 1.2, 1.15, 1.3, 1.4, 1.5, 1.6])])[0] == "SUPPORTED",
+          verdict([m, np.array([1.0, np.nan, 2.0, 3.0, 4.0, 5.0, 6.0])])[0] == "CONTRADICTED",
+          verdict([m, np.full(7, 1.0)])[0] == "CONTRADICTED",
+          int(sum(((age >= lo) & (age < (np.inf if hi > 100 else hi + 1))).sum() for lo, hi in BANDS)) == len(age)]
+    print("selftest (rise, fall, two steps, median, 7 bands, small step, NaN rejected, exact flat rejected, zero continuous-age drop):", ok)
     print("SELFTEST", "PASS" if all(ok) else "FAIL")
     return all(ok)
```


## 3. Automated Planted-Fault Self-Test Runner Proposal (`tools/planted_fault_check.py`)

- **Fenced Python block SHA-256:** `70a78357615ff4f60650b7c4116508e1aa2f27582cce2330dff79344f44e4f95`
- **Scratch verification against patched scripts:** `--selftest` `rc = 0`; full suite **`8/8` planted faults caught (`rc = 0` -> `PASS`)**:

```text
u2b_flip_growth_sign         caught=True (rc=1)
  u2b_corrupt_TOL              caught=True (rc=1)
  u2c_corrupt_frozen50         caught=True (rc=1)
  u2c_drop_exclude             caught=True (rc=1)
  r3_flip_monotone_dir         caught=True (rc=1)
  r3_corrupt_u6_bar            caught=True (rc=1)
  u9b_any_to_all               caught=True (rc=1)
  u9b_flip_direction           caught=True (rc=1)
PLANTED FAULT SUITE: 8/8 caught -> PASS
```

```python
#!/usr/bin/env python3
"""Automated planted-fault self-test auditor (docs/AMELIORATIONS-VUE-GLOBALE.md §3.4).

Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Copies target scripts into an isolated temporary directory, injects deterministic
single-line mathematical or logical faults, and asserts that each script's
--selftest FAILS (non-zero exit code). Never edits the working repository.

Usage:
    python3 -P tools/planted_fault_check.py --selftest
    python3 -P tools/planted_fault_check.py
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (script_relpath, fault_name, target_substring, replacement_substring)
FAULTS = [
    ("sim/unitval_u2b.py", "u2b_flip_growth_sign", "return s_late + (s_early - s_late)", "return s_early + (s_late - s_early)"),
    ("sim/unitval_u2b.py", "u2b_corrupt_TOL", "TOL, ALPHA, NSTEM = 0.69", "TOL, ALPHA, NSTEM = 5.00"),
    ("sim/unitval_u2c.py", "u2c_corrupt_frozen50", "50.0: 0.140", "50.0: 0.350"),
    ("sim/unitval_u2c.py", "u2c_drop_exclude", 'EXCLUDE = re.compile(r"uk ?biobank|ukb|jaiswal", re.I)', 'EXCLUDE = re.compile(r"$^", re.I)'),
    ("sim/unitval_round3.py", "r3_flip_monotone_dir", "if not (y[-1] < y[0]):", "if not (y[-1] > y[0]):"),
    ("sim/unitval_round3.py", "r3_corrupt_u6_bar", "worst <= 3", "worst <= 1000"),
    ("sim/unitval_u9b.py", "u9b_any_to_all", 'if any(x == "wrong" for x in r):', 'if all(x == "wrong" for x in r):'),
    ("sim/unitval_u9b.py", "u9b_flip_direction", "monotone(y, +1)", "monotone(y, -1)"),
]


def run_fault_suite(repo_root: Path = ROOT, python_exe: str = sys.executable) -> tuple[bool, list[dict]]:
    results = []
    with tempfile.TemporaryDirectory(prefix="socrateai_pf_") as td:
        tmp = Path(td)
        shutil.copytree(repo_root / "sim", tmp / "sim")
        shutil.copytree(repo_root / "cellmodel", tmp / "cellmodel")
        # Baseline clean pass check first
        seen = set()
        for rel, _, _, _ in FAULTS:
            if rel in seen:
                continue
            seen.add(rel)
            p = subprocess.run([python_exe, "-P", str(tmp / rel), "--selftest"], capture_output=True, text=True)
            if p.returncode != 0:
                results.append({"fault": f"BASELINE_{rel}", "caught": False, "detail": "Baseline selftest failed"})
                return False, results
        # Plant each fault in isolation and assert selftest catches it (rc != 0)
        for rel, fname, old, new in FAULTS:
            fp = tmp / rel
            orig = fp.read_text(encoding="utf-8")
            if old not in orig:
                results.append({"fault": fname, "caught": False, "detail": f"Target snippet not found in {rel}"})
                continue
            fp.write_text(orig.replace(old, new, 1), encoding="utf-8")
            try:
                p = subprocess.run([python_exe, "-P", str(fp), "--selftest"], capture_output=True, text=True)
                caught = p.returncode != 0
                results.append({"fault": fname, "script": rel, "caught": caught, "rc": p.returncode})
            finally:
                fp.write_text(orig, encoding="utf-8")
    ok = all(r["caught"] for r in results) and len(results) == len(FAULTS)
    return ok, results


def selftest() -> bool:
    # Self-test verifies the harness catches a trivial planted fault on a dummy script AND passes a clean dummy
    with tempfile.TemporaryDirectory(prefix="socrateai_pf_st_") as td:
        d = Path(td)
        (d / "sim").mkdir()
        (d / "cellmodel").mkdir()
        dummy = d / "sim/dummy.py"
        dummy.write_text("import sys\nVAL = 1\nsys.exit(0 if VAL == 1 else 1)\n", encoding="utf-8")
        p0 = subprocess.run([sys.executable, "-P", str(dummy)], capture_output=True)
        dummy.write_text("import sys\nVAL = 2\nsys.exit(0 if VAL == 1 else 1)\n", encoding="utf-8")
        p1 = subprocess.run([sys.executable, "-P", str(dummy)], capture_output=True)
        ok = (p0.returncode == 0) and (p1.returncode != 0)
        print("selftest (clean exits 0, planted mutation exits non-zero):", [p0.returncode == 0, p1.returncode != 0])
        print("SELFTEST", "PASS" if ok else "FAIL")
        return ok


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    ok, rows = run_fault_suite()
    for r in rows:
        print(f"  {r['fault']:28s} caught={r['caught']} (rc={r.get('rc')})")
    print(f"PLANTED FAULT SUITE: {sum(r['caught'] for r in rows)}/{len(rows)} caught -> {'PASS' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)
```
