#!/usr/bin/env python3
"""Validate every layers/*/manifest.json against layers/POLICY.md; print STATUS and exit 0 only if ACCEPTED.

    python3 -P layers/core/validate.py            # validate, write layers/STATUS.md
    python3 -P layers/core/validate.py --selftest
Stdlib only. Checks: required fields, status ladder, evidence required per status, dependency order, acyclic graph, evidence paths and ledger ids exist,
layer 5/6 cap, advice-phrasing lint on layers/**/*.md.
"""
import json, re, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LAYERS = ROOT / "layers"
LADDER = ["EMPTY", "DESIGNED", "PRIOR", "FITTED", "VALIDATED_INTERNAL", "VALIDATED_EXTERNAL"]
RANK = {s: i for i, s in enumerate(LADDER)}
TIERS = {"A", "C", "L", "X", "na"}
SLOT_REQ = ["id", "title", "kind", "status", "tier", "depends_on", "inputs_needed", "outputs", "acceptance", "evidence", "next_data_request"]
STRICT_LAYERS = {"L5_risk_estimation", "L6_prevention_early_detection"}
ADVICE = [r"\byou should (take|stop|start|eat|avoid|use)\b", r"\bwe recommend (that )?(you|patients|people)\b", r"\bthe (best|right) treatment for you\b",
          r"\bcures? (cancer|tumou?rs?)\b", r"\btake \d+ ?(mg|g|iu|ui)\b", r"\bguaranteed\b", r"\bvous devez (prendre|arr[êe]ter|manger|[ée]viter)\b",
          r"\bnous recommandons (aux|à) (patients|personnes)\b"]
NEG = re.compile(r"\b(no|not|never|without|aucun|aucune|ne |pas|jamais|rejects?|forbid|forbids|forbidden|interdit)\b", re.I)


def ledger_ids():
    ids = {}
    for line in (ROOT / "program/CLAIMS.psv").read_text().splitlines():
        if line.startswith("#") or "|" not in line:
            continue
        f = line.split("|")
        ids[f[0]] = {"tier": f[1], "human": f[-2] if len(f) >= 3 else "none"}
    return ids


def load_manifests():
    out = {}
    for d in sorted(LAYERS.iterdir()):
        m = d / "manifest.json"
        if d.is_dir() and m.exists():
            out[d.name] = json.loads(m.read_text())
    return out


def check_slot(layer, s, ledger, errs):
    sid = f"{layer}/{s.get('id', '?')}"
    for k in SLOT_REQ:
        if k not in s:
            errs.append(f"{sid}: missing field {k}")
    if errs and any(e.startswith(sid + ": missing") for e in errs):
        return
    st = s["status"]
    if st not in RANK:
        errs.append(f"{sid}: bad status {st}")
        return
    if s["tier"] not in TIERS:
        errs.append(f"{sid}: bad tier {s['tier']}")
    r = RANK[st]
    ev = s["evidence"]
    if not isinstance(ev, list):
        errs.append(f"{sid}: evidence must be a list")
        return
    if r >= RANK["DESIGNED"] and not (s["inputs_needed"] and s["outputs"] and s["acceptance"]):
        errs.append(f"{sid}: DESIGNED or above needs inputs_needed, outputs and acceptance")
    if r >= RANK["PRIOR"] and len(ev) < 2:
        errs.append(f"{sid}: PRIOR or above needs at least two sources in evidence")
    claims = [e for e in ev if re.fullmatch(r"[ACLX]-\d+", e)]
    if r >= RANK["FITTED"]:
        if not any(ledger.get(c, {}).get("tier") in ("C", "A") for c in claims):
            errs.append(f"{sid}: FITTED or above needs a tier C or A ledger id in evidence")
    if r >= RANK["VALIDATED_EXTERNAL"]:
        if not any(ledger.get(c, {}).get("human", "none") != "none" for c in claims):
            errs.append(f"{sid}: VALIDATED_EXTERNAL needs a ledger row with a human reviewer")
    for e in ev:
        if re.fullmatch(r"[ACLX]-\d+", e):
            if e not in ledger:
                errs.append(f"{sid}: ledger id {e} not found")
        elif "/" in e and not e.startswith(("PMID", "DOI", "doi", "http")):
            if not (ROOT / e).exists():
                errs.append(f"{sid}: evidence path {e} not found")
    if layer in STRICT_LAYERS and r > RANK["PRIOR"] and not s.get("validation_card"):
        errs.append(f"{sid}: layer 5/6 above PRIOR needs a validation_card path")
    if s.get("status_cap") and (s["status_cap"] not in RANK or r > RANK[s["status_cap"]]):
        errs.append(f"{sid}: status {st} above owner cap {s.get('status_cap')}")
    if s.get("validation_card") and not (ROOT / s["validation_card"]).exists():
        errs.append(f"{sid}: validation_card {s['validation_card']} not found")


def check_all(manifests, ledger):
    errs = []
    slots = {}
    for layer, m in manifests.items():
        for k in ("layer", "title", "version", "purpose", "slots"):
            if k not in m:
                errs.append(f"{layer}: manifest missing {k}")
        for s in m.get("slots", []):
            check_slot(layer, s, ledger, errs)
            sid = s.get("id")
            if sid in slots:
                errs.append(f"duplicate slot id {sid}")
            slots[sid] = (layer, s)
    for sid, (layer, s) in slots.items():
        for dep in s.get("depends_on", []):
            if dep not in slots:
                errs.append(f"{layer}/{sid}: depends_on unknown slot {dep}")
            elif s.get("status") in RANK and slots[dep][1].get("status") in RANK:
                if RANK[s["status"]] > RANK["PRIOR"] and slots[dep][1]["status"] == "EMPTY":
                    errs.append(f"{layer}/{sid}: status {s['status']} but dependency {dep} is EMPTY")
    state = {}
    def dfs(n, path):
        if state.get(n) == 2:
            return
        if state.get(n) == 1:
            errs.append("dependency cycle: " + " -> ".join(path + [n]))
            return
        state[n] = 1
        for d in slots.get(n, (None, {}))[1].get("depends_on", []):
            if d in slots:
                dfs(d, path + [n])
        state[n] = 2
    for n in slots:
        dfs(n, [])
    return errs, slots


def check_citations(slots):
    """Registry layers/CITATIONS.psv (written by sim/layers_citation_audit.py --fetch): every cited PMID exists at PubMed; a retracted one is named as such;
    PRIOR and above need two verified sources (PMIDs found at PubMed and not retracted, or ledger ids)."""
    sys.path.insert(0, str(ROOT / "sim"))
    import layers_citation_audit as A
    errs, reg = [], A.registry()
    if not reg:
        return ["layers/CITATIONS.psv missing: run python3 -P sim/layers_citation_audit.py --fetch"], {}
    good = lambda x: reg.get(x, {}).get("exists") == "yes" and reg[x]["retracted"] == "no"
    for x, files in sorted(A.collect().items()):
        if x not in reg:
            errs.append(f"PMID {x} cited in {sorted(files)[0]} is not in the registry: rerun the citation audit with --fetch")
        elif reg[x]["exists"] != "yes":
            errs.append(f"PMID {x} cited in {sorted(files)[0]} was not found at PubMed")
        elif reg[x]["retracted"] == "yes":
            for f in sorted(files):
                for line in (ROOT / f).read_text(errors="replace").splitlines():
                    if x in line and "retract" not in line.lower():
                        errs.append(f"PMID {x} is retracted and {f} cites it without saying so")
                        break
    verified = {}
    for sid, (layer, s) in slots.items():
        pm = {x for e in s.get("evidence", []) for x in A.pmids_in(e)}
        n = len([x for x in pm if good(x)]) + len([e for e in s.get("evidence", []) if re.fullmatch(r"[ACLX]-\d+", e)])
        verified[sid] = n
        if RANK.get(s.get("status"), 0) >= RANK["PRIOR"] and n < 2:
            errs.append(f"{layer}/{sid}: {s['status']} needs two verified sources (PMIDs found at PubMed and not retracted, or ledger ids); has {n}")
    return errs, verified


def check_schemas():
    import subprocess
    r = subprocess.run([sys.executable, "-P", str(ROOT / "sim/layers_schema_check.py")], capture_output=True, text=True)
    return [] if r.returncode == 0 else ["sim/layers_schema_check.py failed: " + (r.stdout.strip().splitlines() or ["no output"])[-1]]


UNIT_STATUS = {"SPECIFIED", "FROZEN", "PASS", "FAIL", "INCONCLUSIVE", "NOT_ASSESSABLE", "BLOCKED"}


def check_units(slots, ledger, write=True):
    """layers/unit_validation/UNITS.json: unit tests of layer-1 mechanisms on non-cancer biology. Writes the integration gate GATE.md."""
    p = LAYERS / "unit_validation" / "UNITS.json"
    if not p.exists():
        return []
    errs, reg = [], json.loads(p.read_text())
    seen = set()
    for u in reg["units"]:
        uid = u.get("id", "?")
        for k in ("id", "slot", "organ", "mechanism", "kind", "observable", "status", "verdict", "evidence", "refuting_outcome"):
            if k not in u:
                errs.append(f"unit {uid}: missing field {k}")
        if uid in seen:
            errs.append(f"unit {uid}: duplicate id")
        seen.add(uid)
        if u.get("slot") not in slots:
            errs.append(f"unit {uid}: unknown slot {u.get('slot')}")
        if u.get("status") not in UNIT_STATUS:
            errs.append(f"unit {uid}: bad status {u.get('status')}")
        if u.get("kind") not in ("form", "parameter", "assumption"):
            errs.append(f"unit {uid}: bad kind {u.get('kind')}")
        ev = u.get("evidence", [])
        for e in ev:
            if re.fullmatch(r"[ACLX]-\d+", e):
                if e not in ledger:
                    errs.append(f"unit {uid}: ledger id {e} not found")
            elif not (ROOT / e).exists():
                errs.append(f"unit {uid}: evidence path {e} not found")
        if u.get("status") in ("PASS", "FAIL", "INCONCLUSIVE", "NOT_ASSESSABLE"):
            if not any(re.fullmatch(r"[ACLX]-\d+", e) for e in ev) or not u.get("verdict"):
                errs.append(f"unit {uid}: {u['status']} needs a ledger id in evidence and a verdict text")
        if u.get("status") in ("FROZEN", "PASS", "FAIL", "NOT_ASSESSABLE") and not u.get("refuting_outcome", "").strip():
            errs.append(f"unit {uid}: needs a refuting outcome")
    if write and not errs:
        by = {}
        for u in reg["units"]:
            by.setdefault(u["slot"], []).append(u)
        rows = ["# Integration gate (generated by layers/core/validate.py; do not edit)", "",
                "Each layer-1 mechanism, as tested on non-cancer biology. A cancer use case may call a mechanism a tested component only if TESTED-PASS; TESTED-FAIL is used only with the failure stated; UNTESTED is said as such. Rules: results/unitval_plan.md.", "",
                "| layer-1 slot | gate | units |", "|---|---|---|"]
        for sid, (layer, s) in sorted(slots.items()):
            if layer != "L1_general_biology":
                continue
            us = by.get(sid, [])
            st = [u["status"] for u in us]
            gate = "TESTED-FAIL" if "FAIL" in st else ("TESTED-INCONCLUSIVE" if "INCONCLUSIVE" in st else ("TESTED-PASS" if "PASS" in st else "UNTESTED"))
            rows.append(f"| {sid} | {gate} | " + ("; ".join(f"{u['id']} {u['status']} ({u['organ']}, {u['kind']})" + (": " + u["verdict"] if u["verdict"] else "") for u in us) or "none") + " |")
        rows += ["", "No healthy-tissue observable (untested outside cancer by construction): " + ", ".join(reg.get("untestable_outside_cancer", [])) + "."]
        (LAYERS / "unit_validation" / "GATE.md").write_text("\n".join(rows) + "\n")
    return errs


def lint_md():
    errs = []
    for p in LAYERS.rglob("*.md"):
        if p.name == "POLICY.md":
            continue
        for i, line in enumerate(p.read_text().splitlines(), 1):
            for pat in ADVICE:
                if re.search(pat, line, re.I) and not NEG.search(line):
                    errs.append(f"{p.relative_to(ROOT)}:{i}: advice phrasing /{pat}/")
    return errs


def write_status(slots, verified=None):
    rows = ["# Layers status (generated by layers/core/validate.py; do not edit)", "",
            "| layer | slots | " + " | ".join(LADDER) + " |", "|---|---|" + "---|" * len(LADDER)]
    by = {}
    for sid, (layer, s) in slots.items():
        by.setdefault(layer, []).append(s["status"])
    for layer in sorted(by):
        c = by[layer]
        rows.append(f"| {layer} | {len(c)} | " + " | ".join(str(c.count(x)) for x in LADDER) + " |")
    if verified:
        rows += ["", "Verified sources per slot (PMIDs found at PubMed and not retracted, plus ledger ids; existence only, not a reading of the abstract): "
                 + ", ".join(f"{layer} median {sorted(verified[k] for k, (l, s) in slots.items() if l == layer)[len([1 for k, (l, s) in slots.items() if l == layer]) // 2]}" for layer in sorted(by)) + "."]
    rows += ["", "PRIOR means named and sourced (at least two sources listed), not a usable prior for a number. FITTED slots are descriptive fits with the caveats in their ledger rows (aspirin: not separable from a constant effect; l1_clonal_core: C-068 refutes the measured-growth reading; l2_colorectal: incidence under screening, adenoma line stopped). Nothing is validated.", "", "## Open data requests", ""]
    for sid, (layer, s) in sorted(slots.items()):
        if s["status"] in ("EMPTY", "DESIGNED") and s.get("next_data_request"):
            rows.append(f"- `{sid}` ({layer}, {s['status']}): {s['next_data_request']}")
    (LAYERS / "STATUS.md").write_text("\n".join(rows) + "\n")


def selftest():
    import extra_lint as X
    if not X.selftest():
        return False
    led = {"C-001": {"tier": "C", "human": "none"}, "C-002": {"tier": "C", "human": "J. Doe 2026-01-01"}, "L-001": {"tier": "L", "human": "none"}}
    base = dict(id="x", title="t", kind="model", status="EMPTY", tier="na", depends_on=[], inputs_needed=[], outputs=[], acceptance="", evidence=[], next_data_request="")
    def run(**kw):
        errs = []
        check_slot("L2_x", {**base, **kw}, led, errs)
        return errs
    ok = []
    ok.append(run() == [])
    ok.append(any("DESIGNED" in e for e in run(status="DESIGNED")))
    ok.append(any("PRIOR" in e for e in run(status="PRIOR", inputs_needed=["a"], outputs=["b"], acceptance="c")))
    full = dict(inputs_needed=["a"], outputs=["b"], acceptance="c", evidence=["L-001", "PMID:1"])
    ok.append(run(status="PRIOR", **full) == [])
    ok.append(any("FITTED" in e for e in run(status="FITTED", **full)))
    ok.append(run(status="FITTED", **{**full, "evidence": ["C-001", "PMID:1"]}) == [])
    ok.append(any("human" in e for e in run(status="VALIDATED_EXTERNAL", **{**full, "evidence": ["C-001", "PMID:1"]})))
    ok.append(any("ledger id" in e for e in run(status="PRIOR", **{**full, "evidence": ["C-999", "PMID:1"]})))
    errs = []
    check_slot("L5_risk_estimation", {**base, "status": "FITTED", **{**full, "evidence": ["C-001", "PMID:1"]}}, led, errs)
    ok.append(any("validation_card" in e for e in errs))
    m = {"L2": {"layer": "L2", "title": "t", "version": "0", "purpose": "p", "slots": [{**base, "id": "a", "status": "FITTED", **{**full, "evidence": ["C-001", "PMID:1"]}, "depends_on": ["b"]}, {**base, "id": "b"}]}}
    e, _ = check_all(m, led)
    ok.append(any("dependency b is EMPTY" in x for x in e))
    m = {"L2": {"layer": "L2", "title": "t", "version": "0", "purpose": "p", "slots": [{**base, "id": "a", "depends_on": ["b"]}, {**base, "id": "b", "depends_on": ["a"]}]}}
    e, _ = check_all(m, led)
    ok.append(any("cycle" in x for x in e))
    ok.append(bool(X.advice_hits("SBRT 36.25 Gy in 5 fractions")) and bool(X.advice_hits("given 75 mg/m2")) and not X.advice_hits("linear dose response below 0.1 Gy"))
    ok.append(any("owner cap" in e for e in run(status="PRIOR", status_cap="DESIGNED", **full)))
    ok.append(any(re.search(p, "you should take aspirin", re.I) for p in ADVICE) and not NEG.search("you should take aspirin"))
    print("selftest:", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    ledger = ledger_ids()
    manifests = load_manifests()
    errs, slots = check_all(manifests, ledger)
    errs += lint_md()
    import extra_lint as X
    X.check_advice(errs); X.check_tables(errs); X.check_headers(errs)
    cerrs, verified = check_citations(slots)
    errs += cerrs + check_schemas() + check_units(slots, ledger)
    write_status(slots, verified)
    for e in errs:
        print("FAULT", e)
    print(f"layers: {len(manifests)}, slots: {len(slots)}")
    print("VERDICT:", "ACCEPTED" if not errs else "REJECTED")
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
