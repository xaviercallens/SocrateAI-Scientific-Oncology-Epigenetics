#!/usr/bin/env python3
"""Self-check a contributing writer session runs on its own ext/D package BEFORE opening a pull request.

CPU only, no network, read-only. It checks the mechanical things a reviewer would otherwise send back,
and the twelve defects that have actually recurred in packages D36 to D93. It proves nothing about the
science: a PASS means the package is in a state where a reviewer can start, not that its claims hold.

    python3 -P sim/writer_selfcheck.py --selftest
    python3 -P sim/writer_selfcheck.py results/ext_d94_*            # the files of one package
    python3 -P sim/writer_selfcheck.py --branch ext/D94-my-package  # same, read from the branch

Exit 0 = PASS (no blocking defect), 1 = FAIL. WARN lines never change the exit code but are almost
always turned into a correction by the reviewer, so clear them first.
"""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_SECTIONS = ("Rule commit seen", "Files opened", "Search record", "Opposite findings", "Exploratory")
IDENTITY = ("kalxav", "host_tok", "/home/", "@gmail", "/mnt/data", "callensx")
FORBIDDEN = ("validated", "validation", "frozen", "pre-registered", "pre-registration", "proves", "PROVED",
             "kernel-verified", "breakthrough", "locked holdout", "discovery", "verdict", "guaranteed",
             "completely original", "100% original", "replication")
DANGEROUS_LEAN = ("#eval", "run_cmd", "IO ", "unsafe ", "extern", "implemented_by", "elab ", "macro ",
                  "syntax ", "initialize", "set_option", "native_decide", "axiom ", "sorry", "admit")
NET = ("requests", "urllib", "http.client", "httpx", "socket", "cbioportal", "urlopen")
# Threshold of the Lean similarity screen, set from measurement rather than taste, and weak enough that the
# docstring says so. Flags raised at 0.66, against what full manual review of the same module found:
#   D89  10 of 20 flagged, 11 real duplicates      D93  2 of 20 flagged, 0 real
#   D97  12 of 20 flagged, 2 real (both flagged, at 0.78; at a 0.80 threshold both were missed)
# So: poor precision, useful recall only once the threshold is this low, and a flag list that can reach half
# the module. It ranks what to read first; it never shows that a module is free of duplicates.
SIMILARITY_LEAD = 0.66


def sh(args):
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True, timeout=60)


# ---------------------------------------------------------------- generic file checks

def check_naming(paths):
    bad, warn = [], []
    facts = [p for p in paths if p.endswith("_facts.md")]
    if len(facts) != 1:
        bad.append(f"expected exactly one results/ext_*_facts.md, found {len(facts)}")
    for p in paths:
        if not re.match(r"^results/ext_d\d+_[a-z0-9_]+\.(md|json|psv)$", p):
            bad.append(f"{p}: not results/ext_d<NN>_<name>.(md|json|psv)")
    nums = {re.match(r"^results/ext_d(\d+)_", p).group(1) for p in paths if re.match(r"^results/ext_d(\d+)_", p)}
    if len(nums) > 1:
        bad.append(f"files of several packages in one delivery: D{', D'.join(sorted(nums))}")
    return bad, warn


def check_facts(text, repo_ok):
    bad, warn = [], []
    head = "\n".join(text.splitlines()[:6])
    if "not human-checked" not in head:
        bad.append("facts.md: 'not human-checked' must appear in the first lines")
    for s in REQUIRED_SECTIONS:
        if s not in text:
            bad.append(f"facts.md: required section missing: {s}")
    m = re.search(r"\b([0-9a-f]{40})\b", text)
    if not m:
        bad.append("facts.md: no 40-character commit hash under 'Rule commit seen'")
    elif repo_ok:
        r = sh(["git", "cat-file", "-e", m.group(1) + "^{commit}"])
        if r.returncode != 0:
            bad.append(f"facts.md: rule commit {m.group(1)[:8]} is not a commit in this repository")
        else:
            r2 = sh(["git", "merge-base", "--is-ancestor", m.group(1), "origin/main"])
            if r2.returncode != 0:
                bad.append(f"facts.md: rule commit {m.group(1)[:8]} is not an ancestor of origin/main")
    if repo_ok:
        for path in sorted(set(re.findall(r"\b((?:results|sim|program|layers|lean|protocol|docs)/[\w./-]+\.\w+)\b", text))):
            if sh(["git", "cat-file", "-e", f"origin/main:{path}"]).returncode != 0:
                bad.append(f"facts.md: 'Files opened' names {path}, which is not on origin/main")
    for w in FORBIDDEN:
        for i, line in enumerate(text.splitlines(), 1):
            if w.lower() in line.lower() and not line.startswith("## Corrections"):
                warn.append(f"facts.md:{i}: wording a reviewer will question: {w}")
                break
    return bad, warn


def check_psv(name, text):
    bad, warn = [], []
    rows = [l for l in text.splitlines() if l.strip()]
    if len(rows) < 2:
        bad.append(f"{name}: fewer than two lines")
        return bad, warn
    n = len(rows[0].split("|"))
    for i, r in enumerate(rows[1:], 2):
        f = r.split("|")
        if len(f) != n:
            bad.append(f"{name}:{i}: {len(f)} fields, header has {n}")
        for c in f:
            if c.strip() in ("None", "nan", "NaN", "null", "True'", "<NA>"):
                bad.append(f"{name}:{i}: a Python value leaked into the table: {c.strip()!r} (write NA)")
    return bad, warn


# ---------------------------------------------------------------- embedded sources

def embedded(obj, out=None, key=""):
    """Collect (key, text) for every long string that looks like an embedded script or Lean source."""
    out = [] if out is None else out
    if isinstance(obj, dict):
        for k, v in obj.items():
            embedded(v, out, k)
    elif isinstance(obj, list):
        for v in obj:
            embedded(v, out, key)
    elif isinstance(obj, str) and len(obj) > 400 and ("\n" in obj):
        if re.search(r"^\s*(import|def |theorem |#!/usr/bin|from )", obj, re.M):
            out.append((key, obj))
    return out


def stated_hashes(obj, out=None):
    out = {} if out is None else out
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and re.fullmatch(r"[0-9a-f]{64}", v):
                out.setdefault(v, k)
            else:
                stated_hashes(v, out)
    elif isinstance(obj, list):
        for v in obj:
            stated_hashes(v, out)
    return out


def check_json(name, text, facts):
    bad, warn = [], []
    try:
        obj = json.loads(text)
    except Exception as e:
        bad.append(f"{name}: does not parse: {e}")
        return bad, warn
    srcs = embedded(obj)
    stated = stated_hashes(obj)
    for k, src in srcs:
        h = hashlib.sha256(src.encode("utf-8")).hexdigest()
        if stated and h not in stated:
            bad.append(f"{name}: embedded source under {k!r} hashes to {h[:12]}, which no stated sha256 matches")
    for s in IDENTITY:
        for k, src in srcs:
            if s in src:
                bad.append(f"{name}: embedded source under {k!r} contains the identity string {s!r}")
                break
    py = "\n".join(s for k, s in srcs if "def " in s or "import numpy" in s)
    lean = [(k, s) for k, s in srcs if re.search(r"^\s*theorem ", s, re.M)]
    if py:
        warn += check_script(py, facts)
    for k, s in lean:
        bad2, warn2 = check_lean(k, s)
        bad += bad2
        warn += warn2
    if lean:
        roots = [s for k, s in srcs if re.search(r"^import SocrateAI\.", s, re.M)]
        if roots:
            n_imports = len(re.findall(r"^import SocrateAI\.", roots[0], re.M))
            if n_imports > len(lean) + 1:
                warn.append(f"{name}: the root imports {n_imports} modules but only {len(lean)} source(s) are embedded, "
                            "so the advertised build cannot be run from this branch: say so in the body")
    warn += check_perm_floor(obj)
    return bad, warn


def check_script(src, facts):
    warn = []
    simulated = bool(re.search(r"np\.random|numpy\.random|default_rng", src)) and not any(n in src for n in NET)
    if simulated and not re.search(r"simulat", "\n".join(facts.splitlines()[:10]), re.I):
        warn.append("the embedded script opens no dataset and draws its numbers at random, but the first lines of "
                    "facts.md do not say the screening is simulated")
    if re.search(r"most_common\(", src) and re.search(r"\bset\(", src):
        warn.append("a counter is fed from an unordered set: ties break by the interpreter's hash seed, so the "
                    "result is not reproducible (sort the candidates before taking the first)")
    if len(re.findall(r",\s*True\s*\)", src)) >= 4:
        warn.append("four or more literal `(..., True)` tuples: a hard-coded list of passing checks is self-detection, "
                    "not a test; inject the fault into the real path or drop the claim")
    if re.search(r"locked", src, re.I):
        warn.append("the word 'locked' appears in the script: a fresh draw or a re-split is not a locked holdout")
    return warn


def check_lean(key, src):
    bad, warn = [], []
    for d in DANGEROUS_LEAN:
        if re.search(r"(?m)^\s*" + re.escape(d.strip()) + r"\b", src):
            bad.append(f"Lean source {key!r}: contains {d.strip()!r}, which a reviewer must reject")
    names = re.findall(r"^\s*(?:private\s+)?theorem\s+([\w.']+)", src, re.M)
    if re.search(r"norm_num", src) and re.search(r"\d\.\d{3,}", src):
        warn.append(f"Lean source {key!r}: `norm_num` together with multi-decimal literals is an arithmetic "
                    "restatement of typed numbers, not a model property")
    prior = prior_lean_statements()
    if prior:
        for nm, st in lean_statements(src).items():
            best, who = 0.0, None
            for pn, ps in prior.items():
                j = jaccard(st, ps)
                if j > best:
                    best, who = j, pn
            if best >= SIMILARITY_LEAD:
                warn.append(f"Lean theorem {nm} resembles {who} ({best:.2f}), already merged on main: a lead to "
                            "read by hand, not a duplicate. Measured on D85 to D97 this screen has poor "
                            "precision and partial recall: read the nearest prior modules yourself.")
    if names:
        dup = [n for n in names if n in prior]
        for n in dup:
            bad.append(f"Lean theorem {n} already exists on origin/main under the same name")
    return bad, warn


def lean_statements(src):
    """name -> normalised token set of the statement, variable names folded away."""
    out = {}
    for m in re.finditer(r"^\s*(?:private\s+)?theorem\s+([\w.']+)([\s\S]*?):=", src, re.M):
        body = re.sub(r"\s+", " ", m.group(2))
        body = re.sub(r"\(\s*[\w\s']+\s*:\s*", "(", body)
        body = re.sub(r"\b[a-zA-Z][\w']{0,2}\b", "v", body)
        out[m.group(1)] = set(t for t in re.split(r"[\s()]+", body) if t and t != "v")
    return out


_PRIOR = None
_SKIP = set()   # paths of the package under check: its own merged copy is not a prior module


def prior_lean_statements():
    global _PRIOR
    if _PRIOR is not None:
        return _PRIOR
    _PRIOR = {}
    r = sh(["git", "ls-tree", "--name-only", "origin/main", "results/"])
    if r.returncode != 0:
        return _PRIOR
    for p in r.stdout.split():
        if "lean" not in p or not p.endswith(".json") or p in _SKIP:
            continue
        t = sh(["git", "show", f"origin/main:{p}"])
        if t.returncode != 0:
            continue
        try:
            obj = json.loads(t.stdout)
        except Exception:
            continue
        for k, s in embedded(obj):
            if re.search(r"^\s*theorem ", s, re.M):
                _PRIOR.update(lean_statements(s))
    return _PRIOR


def jaccard(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def check_perm_floor(obj):
    warn = []
    vals, B = [], None

    def walk(o):
        nonlocal B
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("perm_p", "p_perm", "permutation_p") and isinstance(v, (int, float)):
                    vals.append(v)
                if k in ("n_permutations", "B", "permutations") and isinstance(v, int) and v > 10:
                    B = v
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(obj)
    if vals and B:
        floor = 1.0 / (B + 1)
        at = sum(1 for v in vals if abs(v - floor) < 1e-9)
        if at > 0.2 * len(vals):
            warn.append(f"{at} of {len(vals)} permutation p-values sit on the 1/{B + 1} = {floor:.5f} floor: the test "
                        "cannot rank them, and this must be stated with the count")
    return warn


def check_multiplicity(facts, jsons):
    warn = []
    blob = facts + "\n".join(jsons)
    n_tests = [int(x.replace(",", "")) for x in re.findall(r"([\d,]{2,})\s+(?:unified\s+)?tests", blob)]
    has_p = bool(re.search(r"\bp\s*[=<]|\bp_value|\bpval", blob))
    corrected = bool(re.search(r"\bFDR\b|Benjamini|Bonferroni|\bq_|\bq\s*=", blob))
    stated = bool(re.search(r"uncorrected", blob, re.I))
    if has_p and not corrected and not stated:
        warn.append("p-values are reported with no multiplicity correction and no sentence saying the tests are "
                    "uncorrected: state the family size and whether it is corrected")
    if n_tests and max(n_tests) >= 100 and not corrected:
        warn.append(f"{max(n_tests)} tests are mentioned without a correction: give the family size and the method")
    if re.search(r"negative control|TBP", blob) and not re.search(r"of 266|/266|hit", blob):
        warn.append("a negative control is declared: print how many of its tests reach significance, so a reader can "
                    "see whether it is null")
    return warn


# ---------------------------------------------------------------- driver

def run(paths_text, repo_ok=True):
    """paths_text: {relative path -> text}."""
    global _PRIOR, _SKIP
    _PRIOR, _SKIP = None, set(paths_text)
    bad, warn = [], []
    b, w = check_naming(sorted(paths_text))
    bad += b
    warn += w
    facts = next((t for p, t in paths_text.items() if p.endswith("_facts.md")), "")
    if facts:
        b, w = check_facts(facts, repo_ok)
        bad += b
        warn += w
    jsons = []
    for p, t in sorted(paths_text.items()):
        if p.endswith(".psv"):
            b, w = check_psv(p, t)
            bad += b
            warn += w
        elif p.endswith(".json"):
            jsons.append(t)
            b, w = check_json(p, t, facts)
            bad += b
            warn += w
        for s in IDENTITY:
            if s in t:
                bad.append(f"{p}: contains the identity string {s!r}")
                break
    warn += check_multiplicity(facts, jsons)
    return bad, warn


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--branch", help="read the package's files from this branch instead of the working tree")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return 0 if selftest() else 1
    texts = {}
    binaries = []   # (path, size) of non-text files: reported, never decoded
    if a.branch:
        # accept a plain branch name as well as origin/<name>: a writer who has just pushed
        # often has no local ref, and two reviewers of round 07 lost time to this.
        ref = a.branch
        if sh(["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"]).returncode != 0:
            if sh(["git", "rev-parse", "--verify", "--quiet", f"origin/{ref}^{{commit}}"]).returncode == 0:
                ref = f"origin/{ref}"
                print(f"note: no local ref {a.branch}; using {ref}")
        a.branch = ref
        r = sh(["git", "diff", "--name-only", f"origin/main...{a.branch}"])
        if r.returncode != 0:
            print("cannot read branch:", r.stderr.strip())
            return 1
        names = r.stdout.split()
        if not names:   # already merged into main: compare the branch with its own parent
            r = sh(["git", "diff", "--name-only", f"{a.branch}~1", a.branch])
            names = r.stdout.split() if r.returncode == 0 else []
        for p in names:
            # read bytes, not text: a committed archive or image under results/ (first seen in round 16, a
            # .tar.gz whose second byte 0x8b is not valid UTF-8) used to crash this script instead of being reported
            t = subprocess.run(["git", "show", f"{a.branch}:{p}"], cwd=ROOT, capture_output=True, timeout=60)
            if t.returncode != 0:
                continue
            try:
                if b"\x00" in t.stdout:
                    raise UnicodeDecodeError("utf-8", b"", 0, 1, "NUL byte")
                texts[p] = t.stdout.decode("utf-8")
            except UnicodeDecodeError:
                binaries.append((p, len(t.stdout)))
    else:
        for f in a.files:
            p = Path(f).resolve()
            texts[str(p.relative_to(ROOT))] = p.read_text(encoding="utf-8")
    if not texts:
        print("no files to check")
        return 1
    bad, warn = run(texts)
    for p, size in binaries:
        warn.append(f"{p}: binary file ({size} bytes), not checked here. A reviewer must list it by hand and "
                    "extract nothing from it unread; say in the facts file what it holds and why it is binary")
    for b in bad:
        print("BLOCKING:", b)
    for w in warn:
        print("WARN (fix before delivering):", w)
    print(f"\nfiles checked: {len(texts)}; blocking: {len(bad)}; warnings: {len(warn)}")
    print("SELFCHECK:", "FAIL" if bad else "PASS (a reviewer can start; the science is still unchecked)")
    return 1 if bad else 0


def selftest():
    ok = []
    good_facts = ("# Loop D94 Facts\n\n> **Status:** `not human-checked` — screening.\n\n"
                  "## Rule commit seen\n`" + "a" * 40 + "`\n\n## Files opened\nnone\n\n"
                  "## Search record\nx\n\n## Opposite findings\nx\n\n## Exploratory\nx\n")
    b, w = check_facts(good_facts, repo_ok=False)
    ok.append(("clean facts", b == []))
    b, _ = check_facts(good_facts.replace("not human-checked", "checked"), repo_ok=False)
    ok.append(("missing header", any("not human-checked" in x for x in b)))
    b, _ = check_facts(good_facts.replace("## Opposite findings\nx\n\n", ""), repo_ok=False)
    ok.append(("missing section", any("Opposite findings" in x for x in b)))
    b, _ = check_facts(good_facts.replace("`" + "a" * 40 + "`", "`abc`"), repo_ok=False)
    ok.append(("no commit hash", any("commit hash" in x for x in b)))
    _, w = check_facts(good_facts + "\nthis replication proves it\n", repo_ok=False)
    ok.append(("forbidden wording", len(w) >= 2))
    b, _ = check_psv("t.psv", "a|b\n1|2\n")
    ok.append(("clean psv", b == []))
    b, _ = check_psv("t.psv", "a|b\n1|2|3\n")
    ok.append(("ragged psv", any("fields" in x for x in b)))
    b, _ = check_psv("t.psv", "a|b\n1|None\n")
    ok.append(("None in psv", any("None" in x for x in b)))
    b, _ = check_naming(["results/ext_d94_a_facts.md", "results/ext_d94_a.json"])
    ok.append(("clean naming", b == []))
    b, _ = check_naming(["results/ext_d94_a_facts.md", "results/ext_d95_b_facts.md"])
    ok.append(("two packages", any("several packages" in x for x in b)))
    b, _ = check_naming(["sim/run.py"])
    ok.append(("bad path", any("results/ext_d" in x for x in b)))
    src = "import numpy as np\nrng = np.random.default_rng(1)\nx = rng.normal(size=10)\n" + "def f():\n    pass\n" * 30
    w = check_script(src, "# F\n> not human-checked, screening\n")
    ok.append(("undisclosed simulation", any("simulated" in x for x in w)))
    ok.append(("disclosed simulation", not any("simulated" in x for x in check_script(src, "# F\n> SIMULATED screening\n"))))
    w = check_script("from collections import Counter\nc = Counter(set(x)).most_common(1)\n", "x")
    ok.append(("hash-order tie", any("hash seed" in x for x in w)))
    w = check_script("faults = [('a', True), ('b', True), ('c', True), ('d', True)]\n", "x")
    ok.append(("hard-coded faults", any("self-detection" in x for x in w)))
    b, _ = check_lean("m.lean", "theorem t (a : Nat) : a = a := by rfl\n#eval 1\n")
    ok.append(("dangerous lean", any("#eval" in x for x in b)))
    b, _ = check_lean("m.lean", "theorem t (a : Nat) : a = a := by rfl\n")
    ok.append(("clean lean", b == []))
    w = check_perm_floor({"n_permutations": 200, "rows": [{"perm_p": 1 / 201} for _ in range(5)] + [{"perm_p": 0.3}]})
    ok.append(("perm floor", any("floor" in x for x in w)))
    ok.append(("no perm floor", check_perm_floor({"n_permutations": 200, "rows": [{"perm_p": 0.3}]}) == []))
    w = check_multiplicity("we ran 2128 tests and found p = 0.001", [])
    ok.append(("multiplicity", any("family size" in x for x in w)))
    ok.append(("corrected ok", not any("family size" in x for x in check_multiplicity("2128 tests, q_global 0.03, BH FDR", []))))
    a_, b_ = {"x", "y", "z"}, {"x", "y", "z"}
    ok.append(("jaccard", jaccard(a_, b_) == 1.0 and jaccard({"x"}, {"y"}) == 0.0))
    st = lean_statements("theorem foo (s : Finset N) (hx : 0 < k) : card s <= card t := by omega\n")
    ok.append(("statement signature", "foo" in st and "Finset" in st["foo"]))
    for name, good in ok:
        print(("  ok   " if good else "  FAIL") + "  " + name)
    print("SELFTEST", "PASS" if all(g for _, g in ok) else "FAIL")
    return all(g for _, g in ok)


if __name__ == "__main__":
    sys.exit(main())
