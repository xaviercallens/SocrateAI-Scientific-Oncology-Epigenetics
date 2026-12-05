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
IDENTITY = re.compile(r"(kalxav|xavkal|host_tok|callensxavier)", re.I)  # identity-derived strings: hard reject anywhere in a PR file
SIM_WORDS = re.compile(r"(perm_p|null200|permuted null|funnel|planted fault|holdout)", re.I)
OVERCLAIM = re.compile(r"\b(frozen|pre-?regist\w*|kernel-verified|PROVED HERE|validated|replicat\w+|breakthrough|proves?)\b", re.I)
MULTI = re.compile(r"(uncorrected|multiplicity|multiple[- ]testing|bonferroni)", re.I)


def check(changes, read, blind=False, brief_ok=True, exists=None, commit_ok=None):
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
        if IDENTITY.search(t):
            bad.append(f"{p}: identity-derived string (name, host token or e-mail) in a published file")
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
        mh = re.search(r"rule commit seen[^\n]*?([0-9a-f]{7,40})", read(p), re.I)
        if not mh:
            bad.append(f"{p}: no commit hash after 'rule commit seen'")
        elif commit_ok and not commit_ok(mh.group(1)):
            bad.append(f"{p}: 'rule commit seen' hash {mh.group(1)} is not a commit in this repository")
        if exists and m:
            for ref in sorted(set(re.findall(r"(?:results|sim|program)/[A-Za-z0-9_./-]+\.(?:json|md|psv|py)", m.group(0)))):
                if not exists(ref):
                    bad.append(f"{p}: 'files opened' names {ref}, which exists neither on main nor in this PR")
    return bad


def warnings(changes, read):
    """Non-blocking flags for the human reviewer: each one stands for a defect found in earlier parallel-session branches."""
    w = []
    for _, p in changes:
        if not p.endswith("_facts.md"):
            continue
        t = read(p)
        top = "\n".join(t.splitlines()[:8]).lower()
        if SIM_WORDS.search(t) and "simulat" not in top and "synthetic" not in top:
            w.append(f"{p}: mentions perm_p/null/holdout/funnel but the first lines do not say the data are simulated")
        body = t.split("## Corrections after review")[0]
        hits = sorted({m.group(0).lower() for m in OVERCLAIM.finditer(body)})
        if hits:
            w.append(f"{p}: wording to check by hand: {', '.join(hits)}")
        if re.search(r"\b(rho|AUROC|p\s*=)", t) and not MULTI.search(t):
            w.append(f"{p}: reports statistics but never mentions multiplicity or uncorrected tests")
        if not re.search(r"(TBP|control)", t, re.I) and re.search(r"\bAUROC\b", t):
            w.append(f"{p}: AUROC without any control gene or null stated")
    return w


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def fetch_pr_refs():
    """Refresh refs/remotes/pr/* from origin so the gate never checks a stale PR head (no GITHUB_TOKEN, per repo convention)."""
    import os
    env = {k: v for k, v in os.environ.items() if k != "GITHUB_TOKEN"}
    subprocess.run(["git", "fetch", "-q", "origin", "refs/pull/*/head:refs/remotes/pr/*"], capture_output=True, text=True, env=env, check=True)


OWNER_MARKERS = ("protected path", "status ", "outside results/ext_")


def group(bad):
    """Group failure lines by reason so long PRs stay readable: owner-gate reasons vs format reasons."""
    buckets = {}
    for b in bad:
        path, _, reason = b.partition(": ")
        key = reason.split(" (")[0] if reason else b
        buckets.setdefault(key, []).append(path)
    return buckets


def main():
    n = sys.argv[1]
    fetch_pr_refs()
    ch = [tuple(l.split("\t", 1)) for l in git("diff", "--name-status", f"main...pr/{n}").splitlines()]
    briefs = [p for _, p in ch if p.startswith("program/parallel/")]
    blind = any(re.search(r"^blind:\s*yes", git("show", f"pr/{n}:{b}"), re.I | re.M) for b in briefs)
    main_files = set(git("ls-tree", "-r", "--name-only", "main").split())
    pr_files = {p for _, p in ch}
    def commit_ok(h):
        return subprocess.run(["git", "cat-file", "-e", h + "^{commit}"], capture_output=True).returncode == 0
    bad = check(ch, lambda p: git("show", f"pr/{n}:{p}"), blind=blind, exists=lambda r: r in main_files or r in pr_files, commit_ok=commit_ok)
    for w in warnings(ch, lambda p: git("show", f"pr/{n}:{p}")):
        print("  WARN (human check):", w)
    print(f"PR {n}: {len(ch)} files, blind={blind}")
    owner = [b for b in bad if any(m in b for m in OWNER_MARKERS)]
    fmt = [b for b in bad if b not in owner]
    for title, items in (("OWNER GATE (held for owner, never auto-merged)", owner), ("FORMAT", fmt)):
        if not items:
            continue
        print(f"  {title}: {len(items)} issue(s)")
        for key, paths in group(items).items():
            shown = ", ".join(paths[:3]) + (f" (+{len(paths) - 3} more)" if len(paths) > 3 else "")
            print(f"    - {key}: {len(paths)} file(s): {shown}")
    if not bad:
        print("FORM OK, READY FOR VALUE SPOT-CHECK")
    elif owner:
        print("OWNER GATE: do not merge without owner decision")
    else:
        print("REJECT (format)")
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
    ok.append(any("identity" in b for b in check(ch, dict(good, **{"results/ext_a1_2026.json": '{"t": "host_tok"}'}).get)))
    named = dict(good, **{"results/ext_a1_2026_facts.md": good["results/ext_a1_2026_facts.md"].replace("- nothing", "- results/ext_zz_missing.json")})
    ok.append(any("exists neither" in b for b in check(ch, named.get, exists=lambda r: False)) and not any("exists neither" in b for b in check(ch, named.get, exists=lambda r: True)))
    ok.append(any("not a commit" in b for b in check(ch, good.get, commit_ok=lambda h: False)))
    sim = "x.md: not human-checked\nRule commit seen: abc1234\nperm_p 0.00498 funnel AUROC rho"
    ok.append(len(warnings([("A", "results/ext_a_facts.md")], lambda p: sim)) >= 3)
    print("selftest (clean PR passes; protected path; modified file; outside path; psv columns; json; header; blind opened plan; missing sections; advice wording; identity string; missing file named; fake commit; warnings):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
