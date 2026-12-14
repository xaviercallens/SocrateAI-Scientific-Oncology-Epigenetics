#!/usr/bin/env python3
"""Held-out code tasks for the JEPA-X BioLM evaluation (B1 against its start checkpoint), from this repository.

Written 2026-12-14 by a language model (Claude). Not human-checked.

The rule is fixed in this file, and it uses no model output:
  - Sources: Python modules added under sim/ after d3e0aeb (the commit BioLM's B1 tasks were mined from) and present
    at the pinned commit. Each module must define selftest().
  - Candidates: top-level functions with a docstring and a body of 3 lines or more. Names starting with read_,
    parse_, load_, write_, plot_ or _, and the names selftest, main and run, are excluded.
  - Self-contained: the function's free names are its arguments, its locals, builtins, and module objects of
    numpy, math, scipy, statistics, collections, itertools or functools. No other function or constant of the
    module may be used.
  - Exclusions: the 11 function names already seen by BioLM, and any function whose normalised code has a
    similarity of 0.85 or more (difflib) to the reference code of one of BioLM's 12 B1 tasks.
  - Test cases: the first 3 distinct calls made by the module's own selftest(), recorded with their return
    values. Only plain values (numbers, strings, None, lists, dicts, numpy arrays) are accepted. A function whose
    two calls on the same input give different results is excluded.
  - Each task is checked: the reference passes its test and the wrong code (return None) fails it.
The output uses the format of HiveMind's B1 task file: task_id, split, category, title, prompt, reference_code,
wrong_code, test_harness, max_similarity_to_historical_tests, n_cases, and adds source.

    python3 -I -B sim/biolm_heldout_tasks.py --selftest
    python3 -I -B sim/biolm_heldout_tasks.py --build B1_TASKS.json OUT.json MODULE.py [MODULE.py ...]
"""
from __future__ import annotations

import ast
import builtins
import copy
import difflib
import importlib.util
import json
import math
import os
import re
import sys
import types

import numpy as np

SEEN = {"bh_fdr", "frailty_log", "weight", "gamma", "sensitivity", "cells_for_fraction", "observed_expected",
        "shrunk_factor", "from_biology", "initiation_from_tissue", "fold"}
ALLOWED_ROOTS = {"numpy", "math", "scipy", "statistics", "collections", "itertools", "functools"}
SIM_MAX = 0.85
MAX_CASES = 3
EXCLUDE_PREFIX = ("read_", "parse_", "load_", "write_", "plot_", "_")
EXCLUDE_NAMES = {"selftest", "main", "run"}

CLOSE = '''import math as _m
import numpy as _np
def _close(a, b):
    if isinstance(a, _np.ndarray):
        a = a.tolist()
    if isinstance(a, _np.generic):
        a = a.item()
    if isinstance(b, float) or isinstance(a, float):
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            return (_m.isnan(a) and _m.isnan(b)) or _m.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)
        return False
    if isinstance(b, (list, tuple)):
        a = list(a) if isinstance(a, (list, tuple)) else a
        return isinstance(a, list) and len(a) == len(b) and all(_close(x, y) for x, y in zip(a, b))
    if isinstance(b, dict):
        return isinstance(a, dict) and set(a) == set(b) and all(_close(a[k], b[k]) for k in b)
    return a == b
'''


def norm_code(src):
    src = re.sub(r'(?s)("""|\'\'\').*?\1', "", src)
    return "\n".join(l.strip() for l in src.splitlines() if l.strip() and not l.strip().startswith("#"))


def similarity(a, b):
    return difflib.SequenceMatcher(None, norm_code(a), norm_code(b)).ratio()


def free_names(fn):
    params = {a.arg for a in fn.args.args + fn.args.kwonlyargs + fn.args.posonlyargs}
    for a in (fn.args.vararg, fn.args.kwarg):
        if a:
            params.add(a.arg)
    stored, loaded = set(), set()
    for n in ast.walk(fn):
        if isinstance(n, ast.Name):
            (stored if isinstance(n.ctx, (ast.Store, ast.Del)) else loaded).add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.Lambda)) and n is not fn:
            args = n.args
            stored |= {a.arg for a in args.args + args.kwonlyargs}
        elif isinstance(n, ast.comprehension):
            for t in ast.walk(n.target):
                if isinstance(t, ast.Name):
                    stored.add(t.id)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            stored.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            stored |= {(a.asname or a.name).split(".")[0] for a in n.names}
    return loaded - params - stored - set(dir(builtins))


def import_lines(names, module_globals):
    """Import lines for module objects; None if a free name is not an allowed module."""
    lines = []
    for nm in sorted(names):
        obj = module_globals.get(nm)
        if not isinstance(obj, types.ModuleType) or obj.__name__.split(".")[0] not in ALLOWED_ROOTS:
            return None
        lines.append(f"import {obj.__name__}" if obj.__name__ == nm else f"import {obj.__name__} as {nm}")
    return lines


def plain(x, depth=0):
    if depth > 6:
        return False
    if x is None or isinstance(x, (bool, int, float, str, np.generic)):
        return True
    if isinstance(x, np.ndarray):
        return x.dtype.kind in "biuf" and x.size <= 5000
    if isinstance(x, (list, tuple)):
        return len(x) <= 5000 and all(plain(v, depth + 1) for v in x)
    if isinstance(x, dict):
        return all(isinstance(k, str) and plain(v, depth + 1) for k, v in x.items())
    return False


def literal(x):
    """Python source for a plain value (arrays become _np.array)."""
    if isinstance(x, np.ndarray):
        return f"_np.array({json.dumps(x.tolist())}, dtype=_np.{x.dtype.name})"
    if isinstance(x, np.generic):
        x = x.item()
    if isinstance(x, float):
        return "float('nan')" if math.isnan(x) else ("float('inf')" if x == math.inf else ("float('-inf')" if x == -math.inf else repr(x)))
    if isinstance(x, (list, tuple)):
        inner = ", ".join(literal(v) for v in x)
        return f"[{inner}]" if isinstance(x, list) else f"({inner}{',' if len(x) == 1 else ''})"
    if isinstance(x, dict):
        return "{" + ", ".join(f"{json.dumps(k)}: {literal(v)}" for k, v in x.items()) + "}"
    return repr(x)


def expected_literal(x):
    if isinstance(x, np.ndarray):
        return literal(x.tolist())
    if isinstance(x, tuple):
        return literal(list(x))
    return literal(x)


def record_calls(mod, names):
    """Run mod.selftest() and record the first distinct calls of each named function: {name: [(args, kwargs, ret)]}."""
    codes = {getattr(mod, n).__code__: n for n in names}
    rec = {n: [] for n in names}
    pending = {}

    def prof(frame, event, arg):
        name = codes.get(frame.f_code)
        if name is None:
            return
        if event == "call":
            fn = getattr(mod, name)
            co = fn.__code__
            argn = co.co_varnames[:co.co_argcount + co.co_kwonlyargcount]
            try:
                pending[id(frame)] = {k: copy.deepcopy(frame.f_locals[k]) for k in argn if k in frame.f_locals}
            except Exception:
                pending[id(frame)] = None
        elif event == "return":
            a = pending.pop(id(frame), None)
            if a is not None and len(rec[name]) < 10 and plain(list(a.values())) and plain(arg):
                rec[name].append((a, copy.deepcopy(arg)))

    out_null = open(os.devnull, "w")
    old = sys.stdout
    sys.setprofile(prof)
    try:
        sys.stdout = out_null
        mod.selftest()
    except SystemExit:
        pass
    finally:
        sys.setprofile(None)
        sys.stdout = old
    return rec


def make_harness(name, cases):
    lines = [CLOSE]
    for a, ret in cases:
        kw = ", ".join(f"{k}={literal(v)}" for k, v in a.items())
        lines.append(f"assert _close({name}({kw}), {expected_literal(ret)})")
    return "\n".join(lines) + "\n"


def passes(code, harness):
    g = {"__name__": "biolm_task"}
    try:
        exec(compile(code, "<ref>", "exec"), g)
        exec(compile(harness, "<test>", "exec"), g)
        return True
    except Exception:
        return False


def build_module(path, b1_refs, rel, commit):
    spec = importlib.util.spec_from_file_location("heldout_" + re.sub(r"\W", "_", os.path.basename(path)[:-3]), path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec.loader.exec_module(mod)
    src = open(path).read()
    tree = ast.parse(src)
    report, cands = [], {}
    for fn in tree.body:
        if not isinstance(fn, ast.FunctionDef):
            continue
        n = fn.name
        why = None
        if n in EXCLUDE_NAMES or n.startswith(EXCLUDE_PREFIX):
            why = "excluded name"
        elif not ast.get_docstring(fn) or (fn.end_lineno - fn.lineno) < 3:
            why = "no docstring or too short"
        elif n in SEEN:
            why = "seen by BioLM"
        if why:
            report.append((n, why))
            continue
        imports = import_lines(free_names(fn), vars(mod))
        if imports is None:
            report.append((n, "not self-contained"))
            continue
        fsrc = ast.get_source_segment(src, fn)
        sim = max([similarity(fsrc, r) for r in b1_refs] or [0.0])
        if sim >= SIM_MAX:
            report.append((n, f"near-duplicate of a B1 task ({sim:.2f})"))
            continue
        cands[n] = (fn, imports, fsrc, sim)
    rec = record_calls(mod, list(cands)) if cands and hasattr(mod, "selftest") else {}
    tasks = []
    for n, (fn, imports, fsrc, sim) in cands.items():
        cases, keys = [], set()
        for a, ret in rec.get(n, []):
            k = literal(a)
            if k not in keys:
                keys.add(k)
                cases.append((a, ret))
            if len(cases) == MAX_CASES:
                break
        if not cases:
            report.append((n, "not called by the self-test with plain values"))
            continue
        ref = "\n".join(imports + [fsrc]) + "\n"
        harness = make_harness(n, cases)
        sig = ast.get_source_segment(src, fn).split("\n")[0]
        while not sig.rstrip().endswith(":"):
            break
        header = src.splitlines()[fn.lineno - 1:fn.body[0].lineno - 1]
        header = "\n".join(header) if header else sig
        doc = ast.get_docstring(fn).strip().splitlines()[0]
        wrong = header + "\n    return None\n"
        ok_ref = passes(ref, harness) and passes(ref, harness)
        ok_wrong = not passes(wrong, harness)
        if not (ok_ref and ok_wrong):
            report.append((n, "reference fails its test, or wrong code passes (unstable or trivial)"))
            continue
        args = ", ".join(a.arg for a in fn.args.args)
        tasks.append({
            "task_id": f"heldout_onco_{re.sub(r'[^A-Za-z0-9]', '_', rel)}_{n}",
            "split": "heldout", "category": "owner_repo_heldout",
            "title": f"onco:{rel}::{n}",
            "prompt": f"Write `{n}({args})`. {doc}\n```python\n{header}\n",
            "reference_code": ref, "wrong_code": wrong, "test_harness": harness,
            "max_similarity_to_historical_tests": round(sim, 3), "n_cases": len(cases),
            "source": {"repo": "SocrateAI-Scientific-Oncology-Epigenetics", "path": rel, "function": n, "commit": commit}})
        report.append((n, "kept"))
    sys.path.pop(0)
    return tasks, report


def build(b1_path, out, modules, commit):
    b1 = json.load(open(b1_path))
    refs = [t["reference_code"] for t in b1["tasks"]]
    allt, rep = [], {}
    for m in modules:
        rel = os.path.relpath(m, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
        t, r = build_module(m, refs, rel, commit)
        allt += t
        rep[rel] = r
    doc = {"schema": "socrate.biolm_heldout_tasks.v1", "rule": "sim/biolm_heldout_tasks.py (docstring)",
           "source_commit": commit, "seen_since": "d3e0aeb", "n_tasks": len(allt), "tasks": allt,
           "exclusions": {k: [x for x in v if x[1] != "kept"] for k, v in rep.items()}}
    json.dump(doc, open(out, "w"), indent=1)
    print("tasks kept:", len(allt))
    for k, v in rep.items():
        print(" ", k, "kept", sum(1 for x in v if x[1] == "kept"), "| excluded", [x for x in v if x[1] != "kept"])
    return 0


def selftest():
    ok = []

    def ck(name, c, info=""):
        ok.append(bool(c))
        print(f"{'PASS' if c else 'FAIL'}  {name}  {'' if c else info}")

    src = '''import numpy as np
K = 3
def mean_sq(x):
    """Mean of squares."""
    a = np.asarray(x, float)
    return float((a * a).mean())
def uses_const(x):
    """Uses a module constant."""
    y = x + K
    return y
def helper_call(x):
    """Calls another function."""
    z = mean_sq(x)
    return z
def read_file(p):
    """Reads a file."""
    s = open(p).read()
    return s
def bh(p):
    """Seen-like near duplicate."""
    q = sorted(p)
    return q
def selftest():
    mean_sq([1, 2, 3]); mean_sq([1, 2, 3]); mean_sq(np.array([2.0, 4.0])); uses_const(1); helper_call([1]); bh([3, 1])
'''
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "toy_mod.py")
        open(p, "w").write(src)
        tasks, rep = build_module(p, ["def bh(p):\n    q = sorted(p)\n    return q\n"], "sim/toy_mod.py", "abc")
        r = dict(rep)
        ck("self-contained documented function kept; repeated calls recorded once (3 distinct: two direct, one via a helper)",
           [t["title"] for t in tasks] == ["onco:sim/toy_mod.py::mean_sq"] and tasks[0]["n_cases"] == 3
           and tasks[0]["test_harness"].count("mean_sq(x=[1, 2, 3])") == 1, (rep, tasks))
        ck("module constant and helper calls make a function not self-contained",
           r["uses_const"] == "not self-contained" and r["helper_call"] == "not self-contained", r)
        ck("file readers and the self-test are excluded by name", r["read_file"] == "excluded name" and r["selftest"] == "excluded name", r)
        ck("near-duplicate of a B1 reference is excluded", r["bh"].startswith("near-duplicate"), r)
        t = tasks[0]
        ck("reference passes its test, wrong code fails, import line included",
           passes(t["reference_code"], t["test_harness"]) and not passes(t["wrong_code"], t["test_harness"])
           and t["reference_code"].startswith("import numpy as np"))
        ck("array inputs are written as numpy arrays in the test", "_np.array([2.0, 4.0]" in t["test_harness"])
    ck("names seen by BioLM are listed (11)", len(SEEN) == 11)
    print(f"\nBIOLM HELDOUT TASKS SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["--build"]:
        sys.exit(build(a[1], a[2], a[4:], a[3]))
    if a[:1] == ["--one"]:
        # One module, for a subprocess with a time limit: --one B1_TASKS.json COMMIT MODULE.py OUT.json
        b1 = json.load(open(a[1]))
        rel = os.path.relpath(a[3], os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
        t, r = build_module(a[3], [x["reference_code"] for x in b1["tasks"]], rel, a[2])
        json.dump({"module": rel, "tasks": t, "report": r}, open(a[4], "w"))
        sys.exit(0)
    print(__doc__)
