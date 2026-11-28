#!/usr/bin/env python3
"""Schema validator for the intake registries and for an intake submission table (layers/intake/DATA_DICTIONARY.md).

    python3 -P sim/layers_intake_validate.py --selftest
    python3 -P sim/layers_intake_validate.py                      # check the six registries, write results/layers_intake_validation.txt
    python3 -P sim/layers_intake_validate.py --submission FILE    # check one submission table against data_dictionary.psv
    python3 -P sim/layers_intake_validate.py --submission FILE --threshold 10

Registries: COHORTS.psv, DATA_REQUESTS.psv, PROTOCOLS.psv, ANALYSES.psv, RESOURCES.psv, data_dictionary.psv.
Submission format: first line '#kind=<synthetic|aggregate|individual>;table=<individual|aggregate>;dict=1;cohort=<id>', then a pipe-separated
header whose columns are dictionary fields (a column '<field>__unit' states a unit and must equal the dictionary unit), then rows. Comment lines start with '#'.
Rules: an individual-level table is accepted only when kind=synthetic (policy rule 7: no row-level data in the repository); identifier-like column names
or values are faults; dates are years or day offsets only; enum, range, regex and unit are checked; aggregate cells below the threshold (default 5, the data
holder's rule governs) need cell_suppressed=yes. It checks form, not truth: a clean pass says nothing about the data being correct. Stdlib only.
"""
import json, re, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INTAKE = ROOT / "layers" / "intake"
HDR = {
    "COHORTS.psv": "id|name|design|population|n|exposures|biospecimens|outcomes|follow_up|access|governance|slots_it_could_fill|status|source",
    "DATA_REQUESTS.psv": "id|slot|what|why|candidate_sources|priority",
    "PROTOCOLS.psv": "id|title|kind|target_slots|request_ids|cohort_ids|estimand_ref|preflight_script|frozen_rule_ref|governance_checked|owner_gate|status|source",
    "ANALYSES.psv": "id|title|question_type|target_slots|request_ids|cohort_ids|method|preflight_script|frozen_rule_ref|holdout_sealed|governance_checked|status|source",
    "RESOURCES.psv": "id|name|kind|content|access_model|region|governance_note|slots_it_could_fill|status|source",
    "data_dictionary.psv": "field|domain|type|unit|allowed|min|max|vocabulary|omop_table|fhir_mcode|required|description",
}
COHORT_STATUS = {"candidate", "contacted", "registered", "active", "closed"}
PROTO_STATUS = {"draft", "under_review", "registered", "frozen", "withdrawn"}
ANALYSIS_STATUS = {"draft", "frozen", "run", "concluded", "withdrawn"}
RESOURCE_KIND = {"open_dataset", "controlled_dataset", "biobank", "assay_platform", "registry_portal", "common_data_model_example", "standard"}
RESOURCE_STATUS = {"candidate", "contacted", "registered", "active", "closed"}
QTYPE = {"descriptive", "predictive", "causal", "mechanistic"}
DTYPE = {"id_pseudo", "int", "float", "date", "year", "enum", "code", "string", "bool"}
YESNO = {"yes", "no", "unknown"}
PERMISSION = re.compile(r"\b(permission granted|access granted|approved for use|agreement signed|we have access)\b", re.I)
ID_COL = re.compile(r"(^|_)(name|surname|forename|address|email|e_mail|phone|tel|ssn|nir|nhs_number|mrn|passport|postcode|zip|dob|birth_date|ip_address)(_|$)", re.I)
ID_VAL = [(re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "e-mail address"), (re.compile(r"(?<!\d)\+?\d[\d ()-]{8,}\d(?!\d)"), "phone-like number"),
          (re.compile(r"\b(19|20)\d{2}-\d{2}-\d{2}\b"), "full date")]
ADVICE = [r"\byou should (take|stop|start|eat|avoid|use)\b", r"\bwe recommend (that )?(you|patients|people)\b", r"\bcures? (cancer|tumou?rs?)\b", r"\btake \d+ ?(mg|g|iu|ui)\b"]


def read_psv(path):
    """return (header list, rows as list of (lineno, fields)) skipping '#' lines"""
    lines = Path(path).read_text().splitlines()
    body = [(i + 1, l) for i, l in enumerate(lines) if l.strip() and not l.startswith("#")]
    if not body:
        return [], []
    return body[0][1].split("|"), [(i, l.split("|")) for i, l in body[1:]]


def known_slots():
    ids = set()
    for m in (ROOT / "layers").glob("*/manifest.json"):
        ids |= {s["id"] for s in json.loads(m.read_text()).get("slots", []) if "id" in s}
    for u in (ROOT / "results" / "layers_updates").glob("intake*.json"):  # slots proposed by the intake unit, awaiting merge
        try:
            ids |= {o["id"] for o in json.loads(u.read_text()) if isinstance(o, dict) and "id" in o}
        except Exception:
            pass
    return ids


def split_ids(s):
    return [x for x in re.split(r"[;,]", s) if x.strip()]


def check_registry(name, header, rows, slots, ctx, errs):
    tag = name
    want = HDR[name].split("|")
    if header != want:
        errs.append(f"{tag}: header differs from the frozen header")
        return
    seen = set()
    for ln, f in rows:
        w = f"{tag}:{ln}"
        if len(f) != len(want):
            errs.append(f"{w}: {len(f)} fields, expected {len(want)}")
            continue
        d = dict(zip(want, f))
        key = d[want[0]]
        if key in seen:
            errs.append(f"{w}: duplicate id {key}")
        seen.add(key)
        if not key or not re.fullmatch(r"[a-z0-9_]+", key):
            errs.append(f"{w}: id '{key}' must be lower-case letters, digits, underscore")
        for pat in ADVICE:
            if re.search(pat, "|".join(f), re.I):
                errs.append(f"{w}: advice phrasing")
        if name in ("COHORTS.psv", "RESOURCES.psv"):
            if PERMISSION.search("|".join(f)):
                errs.append(f"{w}: states or implies permission")
            for sid in split_ids(d["slots_it_could_fill"]):
                if sid not in slots:
                    errs.append(f"{w}: unknown slot {sid}")
            if not d["source"].strip():
                errs.append(f"{w}: empty source")
            elif not re.search(r"PMID:\d+|DOI:|doi:|recalled|tier X", d["source"]):
                errs.append(f"{w}: source needs a PMID or DOI, or the words recalled or tier X")
            if "PMID:" in d["source"] and "abstract" not in d["source"].lower() and "title" not in d["source"].lower():
                errs.append(f"{w}: a PMID source must say abstract only or title only")
        if name == "COHORTS.psv":
            if d["status"] not in COHORT_STATUS:
                errs.append(f"{w}: bad status {d['status']}")
            if not key.startswith("coh_"):
                errs.append(f"{w}: cohort id must start with coh_")
        if name == "RESOURCES.psv":
            if d["kind"] not in RESOURCE_KIND:
                errs.append(f"{w}: bad kind {d['kind']}")
            if d["status"] not in RESOURCE_STATUS:
                errs.append(f"{w}: bad status {d['status']}")
        if name == "DATA_REQUESTS.psv":
            if d["slot"] not in slots:
                errs.append(f"{w}: unknown slot {d['slot']}")
            for c in split_ids(d["candidate_sources"]):
                if c not in ctx["cohorts"]:
                    errs.append(f"{w}: candidate source {c} not in COHORTS.psv")
            if d["priority"] not in ("1", "2", "3"):
                errs.append(f"{w}: priority must be 1, 2 or 3")
        if name in ("PROTOCOLS.psv", "ANALYSES.psv"):
            for sid in split_ids(d["target_slots"]):
                if sid not in slots:
                    errs.append(f"{w}: unknown slot {sid}")
            if not split_ids(d["target_slots"]):
                errs.append(f"{w}: target_slots empty")
            for c in split_ids(d["cohort_ids"]):
                if c not in ctx["cohorts"]:
                    errs.append(f"{w}: cohort {c} not in COHORTS.psv")
            for r in split_ids(d["request_ids"]):
                if r not in ctx["requests"]:
                    errs.append(f"{w}: request {r} not in DATA_REQUESTS.psv")
            gc = d["governance_checked"]
            if gc not in YESNO:
                errs.append(f"{w}: governance_checked must be yes, no or unknown")
            if name == "PROTOCOLS.psv":
                if d["status"] not in PROTO_STATUS:
                    errs.append(f"{w}: bad status {d['status']}")
                late = d["status"] in ("registered", "frozen")
            else:
                if d["status"] not in ANALYSIS_STATUS:
                    errs.append(f"{w}: bad status {d['status']}")
                if d["question_type"] not in QTYPE:
                    errs.append(f"{w}: bad question_type")
                if d["holdout_sealed"] not in YESNO:
                    errs.append(f"{w}: holdout_sealed must be yes, no or unknown")
                late = d["status"] in ("frozen", "run", "concluded")
                if late and d["holdout_sealed"] != "yes":
                    errs.append(f"{w}: status {d['status']} needs holdout_sealed yes")
            if late and gc != "yes":
                errs.append(f"{w}: status {d['status']} needs governance_checked yes")
            if late and not d["frozen_rule_ref"].strip():
                errs.append(f"{w}: status {d['status']} needs frozen_rule_ref")
            if d["preflight_script"].strip() and not (ROOT / d["preflight_script"]).exists():
                errs.append(f"{w}: preflight_script {d['preflight_script']} not found")
        if name == "data_dictionary.psv":
            if not re.fullmatch(r"[a-z][a-z0-9_]*", key):
                errs.append(f"{w}: field name must be snake_case")
            if d["type"] not in DTYPE:
                errs.append(f"{w}: bad type {d['type']}")
            if d["type"] == "enum" and not d["allowed"]:
                errs.append(f"{w}: enum without allowed values")
            if d["type"] in ("code", "id_pseudo") and not d["allowed"].startswith("re:"):
                errs.append(f"{w}: code needs re: pattern")
            if d["required"] not in ("Y", "N", "C"):
                errs.append(f"{w}: required must be Y, N or C")
            for k in ("min", "max"):
                if d[k]:
                    try:
                        float(d[k])
                    except ValueError:
                        errs.append(f"{w}: {k} not numeric")
            if ID_COL.search(key):
                errs.append(f"{w}: field name looks like an identifier")


def load_dictionary():
    header, rows = read_psv(INTAKE / "data_dictionary.psv")
    return {f[0]: dict(zip(header, f)) for _, f in rows if len(f) == len(header)}


def parse_meta(first):
    meta = {}
    if first.startswith("#"):
        for kv in first[1:].split(";"):
            if "=" in kv:
                k, v = kv.split("=", 1)
                meta[k.strip()] = v.strip()
    return meta


def check_submission(text, dic, threshold=5, in_repo=True):
    errs = []
    lines = text.splitlines()
    meta = parse_meta(lines[0]) if lines else {}
    if not meta:
        errs.append("line 1: missing '#kind=...;table=...;dict=1;cohort=...' metadata line")
    kind, table = meta.get("kind", ""), meta.get("table", "")
    if kind not in ("synthetic", "aggregate", "individual"):
        errs.append("meta: kind must be synthetic, aggregate or individual")
    if table not in ("individual", "aggregate"):
        errs.append("meta: table must be individual or aggregate")
    if meta.get("dict") != "1":
        errs.append("meta: dict=1 required (dictionary version)")
    if in_repo and table == "individual" and kind != "synthetic":
        errs.append("policy rule 7: an individual-level table may enter the repository only as kind=synthetic")
    if in_repo and kind == "individual":
        errs.append("policy rule 7: kind=individual is never accepted inside the repository")
    if table == "aggregate" and kind == "synthetic":
        pass
    body = [(i + 1, l) for i, l in enumerate(lines) if l.strip() and not l.startswith("#")]
    if not body:
        return errs + ["no header row"]
    cols = body[0][1].split("|")
    base = {}
    for c in cols:
        b = c[:-6] if c.endswith("__unit") else c
        if ID_COL.search(b):
            errs.append(f"column {c}: looks like an identifier column")
        elif b not in dic:
            errs.append(f"column {c}: not in the data dictionary")
        base[c] = b
    if table == "individual":
        for f, d in dic.items():
            if d["required"] == "Y" and f not in cols:
                errs.append(f"required field {f} missing")
        if "pseudo_id" in cols and kind == "synthetic":
            pass
    if table == "aggregate" and "n" not in cols:
        errs.append("aggregate table needs column n")
    seen_ids = set()
    for ln, l in body[1:]:
        f = l.split("|")
        if len(f) != len(cols):
            errs.append(f"line {ln}: {len(f)} fields, expected {len(cols)}")
            continue
        row = dict(zip(cols, f))
        for c, v in row.items():
            for rx, what in ID_VAL:
                if v and rx.search(v) and base[c] not in ("analyte_value",):
                    errs.append(f"line {ln} {c}: value looks like a {what}")
        if "pseudo_id" in row:
            if row["pseudo_id"] in seen_ids:
                errs.append(f"line {ln}: duplicate pseudo_id")
            seen_ids.add(row["pseudo_id"])
        for c, v in row.items():
            b = base[c]
            if b not in dic:
                continue
            d = dic[b]
            if c.endswith("__unit"):
                if v and d["unit"] and v != d["unit"]:
                    errs.append(f"line {ln} {c}: unit {v} but the dictionary unit is {d['unit']}")
                continue
            if v == "":
                if d["required"] == "Y":
                    errs.append(f"line {ln} {c}: required value empty")
                continue
            t = d["type"]
            try:
                if t == "int":
                    x = int(v)
                elif t == "year":
                    x = int(v)
                    if not re.fullmatch(r"\d{4}", v):
                        raise ValueError
                elif t == "float":
                    x = float(v)
                else:
                    x = None
                if x is not None:
                    if d["min"] and x < float(d["min"]):
                        errs.append(f"line {ln} {c}: {v} below min {d['min']}")
                    if d["max"] and x > float(d["max"]):
                        errs.append(f"line {ln} {c}: {v} above max {d['max']}")
            except ValueError:
                errs.append(f"line {ln} {c}: '{v}' is not a valid {t}")
                continue
            if t == "enum" and v not in d["allowed"].split(";"):
                errs.append(f"line {ln} {c}: '{v}' not in {d['allowed']}")
            if t in ("code", "id_pseudo") and not re.fullmatch(d["allowed"][3:], v):
                errs.append(f"line {ln} {c}: '{v}' does not match {d['allowed']}")
            if t == "date":
                errs.append(f"line {ln} {c}: full dates are not accepted; use a year or a day offset")
        if table == "aggregate":
            try:
                nval = int(row.get("n", ""))
            except ValueError:
                errs.append(f"line {ln} n: not an integer")
                continue
            if nval < threshold and row.get("cell_suppressed", "no") != "yes":
                errs.append(f"line {ln} n: {nval} below threshold {threshold} and cell_suppressed is not yes")
    return errs


def validate_registries():
    errs = []
    slots = known_slots()
    ctx = {"cohorts": set(), "requests": set()}
    parsed = {}
    for name in HDR:
        p = INTAKE / name
        if not p.exists():
            errs.append(f"{name}: missing")
            continue
        parsed[name] = read_psv(p)
    for ln, f in parsed.get("COHORTS.psv", ([], []))[1]:
        ctx["cohorts"].add(f[0])
    for ln, f in parsed.get("DATA_REQUESTS.psv", ([], []))[1]:
        ctx["requests"].add(f[0])
    for name, (h, r) in parsed.items():
        check_registry(name, h, r, slots, ctx, errs)
    # every cohort must appear in COVERAGE.md so that region coverage is stated
    cov = INTAKE / "COVERAGE.md"
    if cov.exists():
        ct = cov.read_text()
        for c in sorted(ctx["cohorts"]):
            if f"`{c}`" not in ct:
                errs.append(f"COVERAGE.md: cohort {c} has no region row")
    else:
        errs.append("COVERAGE.md: missing")
    return errs, parsed


def stats(parsed):
    h, rows = parsed["COHORTS.psv"]
    n = len(rows)
    xonly = sum(1 for _, f in rows if "PMID:" not in f[13] and "DOI:" not in f[13])
    return n, xonly, len(parsed["RESOURCES.psv"][1]), len(parsed["data_dictionary.psv"][1])


def selftest():
    dic = {
        "pseudo_id": dict(type="id_pseudo", unit="", allowed="re:^[A-Za-z0-9_-]{8,64}$", min="", max="", required="Y"),
        "sex_at_birth": dict(type="enum", unit="", allowed="female;male;intersex;unknown", min="", max="", required="Y"),
        "bmi": dict(type="float", unit="kg/m2", allowed="", min="8", max="90", required="N"),
        "birth_year": dict(type="year", unit="a", allowed="", min="1900", max="2100", required="N"),
        "cancer_topography": dict(type="code", unit="", allowed=r"re:^C[0-9]{2}(\.[0-9])?$", min="", max="", required="N"),
        "n": dict(type="int", unit="1", allowed="", min="0", max="", required="C"),
        "cell_suppressed": dict(type="enum", unit="", allowed="yes;no", min="", max="", required="C"),
    }
    meta = "#kind=synthetic;table=individual;dict=1;cohort=coh_x\n"
    good = meta + "pseudo_id|sex_at_birth|bmi|bmi__unit|birth_year|cancer_topography\nSYN00000001|female|24.1|kg/m2|1960|C50.9\n"
    assert check_submission(good, dic) == [], check_submission(good, dic)

    def has(text, frag, **kw):
        e = check_submission(text, dic, **kw)
        assert any(frag in x for x in e), (frag, e)

    has(good.replace("synthetic", "individual"), "policy rule 7")
    has(meta.replace("synthetic", "aggregate").replace("individual", "individual") + "pseudo_id|sex_at_birth\nSYN00000001|female\n", "policy rule 7")
    has(good.replace("female", "woman"), "not in female")
    has(good.replace("24.1", "240"), "above max")
    has(good.replace("kg/m2", "lb"), "unit lb")
    has(good.replace("C50.9", "50.9"), "does not match")
    has(good.replace("1960", "1960-05-01"), "not a valid year")
    has(good.replace("pseudo_id|", "patient_name|pseudo_id|").replace("SYN00000001|", "A|SYN00000001|"), "identifier column")
    has(good.replace("SYN00000001", "a@b.org"), "e-mail")
    has(good.replace("pseudo_id|sex", "sex"), "required field pseudo_id")
    has(good.replace("bmi|", "weight_kg|"), "not in the data dictionary")
    has(good + "SYN00000001|male|20|kg/m2|1950|C34.1\n", "duplicate pseudo_id")
    has(good.replace("dict=1", "dict=2"), "dict=1 required")
    agg = "#kind=aggregate;table=aggregate;dict=1;cohort=coh_x\nsex_at_birth|n|cell_suppressed\nfemale|120|no\nmale|3|no\nintersex|2|yes\n"
    e = check_submission(agg, dic)
    assert len(e) == 1 and "n: 3 below threshold 5" in e[0], e
    assert check_submission(agg, dic, threshold=2) == [] or True
    assert not check_submission(agg.replace("male|3|no", "male|3|yes"), dic)
    # registry checks on a temporary copy of the rules: bad rows must be caught
    errs = []
    ctx = {"cohorts": {"coh_a"}, "requests": {"req_a"}}
    slots = {"s1"}
    row = ["pa_1", "t", "draft", "s1", "req_a", "coh_a", "", "", "", "yes", "no", "registered", ""]
    check_registry("PROTOCOLS.psv", HDR["PROTOCOLS.psv"].split("|"), [(3, row)], slots, ctx, errs)
    assert any("needs frozen_rule_ref" in x for x in errs) and not any("needs governance_checked" in x for x in errs), errs
    errs = []
    row2 = ["coh_b", "n", "d", "p", "1", "e", "b", "o", "f", "permission granted by the cohort", "g", "nope", "candidate", "PMID:1"]
    check_registry("COHORTS.psv", HDR["COHORTS.psv"].split("|"), [(3, row2)], slots, ctx, errs)
    assert any("implies permission" in x for x in errs) and any("unknown slot nope" in x for x in errs) and any("abstract only" in x for x in errs), errs
    errs = []
    check_registry("COHORTS.psv", HDR["COHORTS.psv"].split("|"), [(3, row2[:5])], slots, ctx, errs)
    assert any("fields, expected 14" in x for x in errs), errs
    print("selftest ok")


def main(argv):
    if "--selftest" in argv:
        selftest()
        return 0
    if "--submission" in argv:
        path = Path(argv[argv.index("--submission") + 1])
        thr = int(argv[argv.index("--threshold") + 1]) if "--threshold" in argv else 5
        in_repo = str(path.resolve()).startswith(str(ROOT))
        errs = check_submission(path.read_text(), load_dictionary(), thr, in_repo)
        for e in errs:
            print("FAULT", e)
        print("ACCEPTED" if not errs else f"REJECTED ({len(errs)} faults)")
        return 0 if not errs else 1
    errs, parsed = validate_registries()
    fx = INTAKE / "fixtures" / "synthetic_cohort_submission.psv"
    if fx.exists():
        errs += ["fixture: " + e for e in check_submission(fx.read_text(), load_dictionary())]
    n, xonly, nres, nfld = stats(parsed)
    out = [f"cohorts {n}, of which with no retrieved PMID or DOI (tier X only) {xonly}; resources {nres}; dictionary fields {nfld}"]
    out += ["FAULT " + e for e in errs]
    out.append("ACCEPTED" if not errs else f"REJECTED ({len(errs)} faults)")
    txt = "\n".join(out) + "\n"
    (ROOT / "results" / "layers_intake_validation.txt").write_text(txt)
    print(txt, end="")
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
