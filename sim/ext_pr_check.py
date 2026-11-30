#!/usr/bin/env python3
"""Mechanical gate for a parallel-session pull request (program/PARALLEL-SESSION-PROTOCOL.md). It checks form and provenance, never the truth of a number:
the main session still re-checks a sample of values against their source before any merge.

    python3 -P sim/ext_pr_check.py --selftest
    python3 -P sim/ext_pr_check.py N         # PR number; reads refs/remotes/pr/N and main (git fetch origin 'refs/pull/*/head:refs/remotes/pr/*' first)
Exit 0 = FORM OK, READY FOR VALUE SPOT-CHECK; 1 = REJECT with the list of failures.
"""
import json, re, subprocess, sys

PROTECTED = ("program/CLAIMS.psv", "program/VERDICTS.psv", "lean/", "layers/POLICY.md", "layers/STATUS.md", "protocol/", "LL.md", "INSTRUCTIONS.md", "MANIFESTO.md", "sim/check_ledger.py", "layers/core/")
ALLOWED = (r"^results/ext_[a-z0-9_]+\.(md|json|psv)$", r"^program/parallel/[A-Za-z0-9_-]+\.md$")
SEEN = r"rule commit seen"
SECTIONS = ["rule commit seen", "files opened", "search record", "opposite findings", "exploratory"]
BLIND_FORBIDDEN = re.compile(r"(unitval_[a-z0-9_]*plan\.md|unitval_round3|unitval_u2[bc]|sim/unitval_|agegrowth_preflight_log)", re.I)
HEADER = re.compile(r"not (human-checked|reviewed by a human)", re.I)


def check(changes, read, blind=False, brief_ok=True):
    """changes: list of (status, path); read(path) -> text. Returns list of failures."""
    bad = []
    for st, p in changes:
        if st != "A":
            bad.append(f"{p}: status {st}, only added files are allowed")
        if any(p == q or p.startswith(q) for q in PROTECTED):
            bad.append(f"{p}: protected path")
        elif not any(re.match(a, p) for a in ALLOWED):
            bad.append(f"{p}: outside results/ext_*.(md|json|psv) and program/parallel/*.md")
    facts = [p for _, p in changes if p.startswith("results/ext_") and p.endswith("_facts.md")]
    if not facts:
        bad.append("no results/ext_*_facts.md hand-back file")
    for _, p in changes:
        if not (p.startswith("results/ext_") or p.startswith("program/parallel/")):
            continue
        t = read(p)
        if p.endswith(".md") and not HEADER.search("\n".join(t.splitlines()[:3])):
            bad.append(f"{p}: first lines lack 'not human-checked' / 'not reviewed by a human'")
        if p.endswith(".json"):
            try:
                json.loads(t)
            except Exception as e:
                bad.append(f"{p}: invalid JSON ({e})")
        if p.endswith(".psv"):
            rows = [l for l in t.splitlines() if l.strip() and not l.startswith("#")]
            if len(rows) < 2:
                bad.append(f"{p}: no data rows")
            else:
                n = rows[0].count("|")
                bad += [f"{p}: row {i + 2} has {r.count('|') + 1} fields, header {n + 1}" for i, r in enumerate(rows[1:]) if r.count("|") != n]
        if re.search(r"\b(dose|mg/kg|should take|you should|recommend(ed)? (to|that) (take|use))\b", t, re.I) and p.startswith("results/ext_"):
            bad.append(f"{p}: wording that looks like advice or a dose; check by hand")
    for p in facts:
        t = read(p).lower()
        for s in SECTIONS:
            if s not in t:
                bad.append(f"{p}: missing hand-back section '{s}'")
        m = re.search(r"files opened[^\n]*\n((?:.*\n){0,40})", read(p), re.I)
        if blind and m and BLIND_FORBIDDEN.search(m.group(0)):
            bad.append(f"{p}: blind package lists a plan or reading script among the files opened")
        if not re.search(r"rule commit seen[^\n]*[0-9a-f]{7,40}", read(p), re.I):
            bad.append(f"{p}: no commit hash after 'rule commit seen'")
    return bad


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def main():
    n = sys.argv[1]
    ch = [tuple(l.split("\t", 1)) for l in git("diff", "--name-status", f"main...pr/{n}").splitlines()]
    briefs = [p for _, p in ch if p.startswith("program/parallel/")]
    blind = any(re.search(r"^blind:\s*yes", git("show", f"pr/{n}:{b}"), re.I | re.M) for b in briefs)
    bad = check(ch, lambda p: git("show", f"pr/{n}:{p}"), blind=blind)
    print(f"PR {n}: {len(ch)} files, blind={blind}")
    for b in bad:
        print("  FAIL", b)
    print("FORM OK, READY FOR VALUE SPOT-CHECK" if not bad else "REJECT")
    return 1 if bad else 0


def selftest():
    good = {"results/ext_a1_2026.json": "{}", "results/ext_a1_2026_facts.md": "Written 2026-11-30 by X; not human-checked.\nRule commit seen: abc1234\n## Files opened\n- nothing\n## Search record\n## Opposite findings\n## Exploratory\n",
            "results/ext_a1_2026.psv": "a|b\n1|2\n"}
    ch = [("A", p) for p in good]
    ok = [check(ch, good.get) == []]
    ok.append(any("protected" in b for b in check([("A", "program/CLAIMS.psv")], lambda p: "")))
    ok.append(any("status M" in b for b in check(ch + [("M", "results/ext_x.md")], lambda p: good.get(p, "x"))))
    ok.append(any("outside" in b for b in check([("A", "sim/foo.py")] + ch, lambda p: good.get(p, "x"))))
    bad_psv = dict(good, **{"results/ext_a1_2026.psv": "a|b\n1|2|3\n"})
    ok.append(any("fields" in b for b in check(ch, bad_psv.get)))
    ok.append(any("invalid JSON" in b for b in check(ch, dict(good, **{"results/ext_a1_2026.json": "{"}).get)))
    nohdr = dict(good, **{"results/ext_a1_2026_facts.md": good["results/ext_a1_2026_facts.md"].replace("not human-checked", "checked")})
    ok.append(any("first lines" in b for b in check(ch, nohdr.get)))
    blindbad = dict(good, **{"results/ext_a1_2026_facts.md": good["results/ext_a1_2026_facts.md"].replace("- nothing", "- results/unitval_u2c_plan.md")})
    ok.append(any("blind" in b for b in check(ch, blindbad.get, blind=True)) and not any("blind" in b for b in check(ch, blindbad.get, blind=False)))
    ok.append(any("hand-back" in b for b in check([("A", "results/ext_a1_2026_facts.md")], lambda p: "not human-checked\nRule commit seen: abc1234")))
    ok.append(any("advice" in b for b in check(ch, dict(good, **{"results/ext_a1_2026.json": '{"t": "take a dose"}'}).get)))
    print("selftest (clean PR passes; protected path; modified file; outside path; psv columns; json; header; blind opened plan; missing sections; advice wording):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
