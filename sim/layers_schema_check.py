#!/usr/bin/env python3
"""Cross-layer interface checker for track G-L (milestone GL3, unit schemas).

Drafted 2026-11-29 by a language model, not reviewed by a human.

    python3 -P sim/layers_schema_check.py             # real files, cross-references, fixtures
    python3 -P sim/layers_schema_check.py --selftest  # validator unit tests, fixtures, negative controls
    python3 -P sim/layers_schema_check.py --fixtures  # fixtures only
    python3 -P sim/layers_schema_check.py --real      # real files only

Stdlib only. The JSON Schema subset is implemented here (draft 2020-12 keywords used by layers/schemas/*.schema.json):
type, enum, const, required, properties, additionalProperties, items, contains, minItems, maxItems, uniqueItems, minLength, maxLength,
pattern, minimum, maximum, exclusiveMinimum, exclusiveMaximum, allOf, anyOf, oneOf, not, if/then/else, $ref (local). A keyword outside the
subset raises an error, so a schema cannot silently use something that is not checked. If the third-party jsonschema package imports, the
self-test also checks that it agrees with this implementation on every fixture; the script does not need it.

Three stages per instance: schema (JSON Schema), semantic (rules JSON Schema cannot express, such as a value inside its declared range),
crosscheck (references to other layers: L4 feature ids, L1 parameter names, L2/L5/L6 slots in the manifests).
Added in the GL3 repair step: a policy lint over every text field of every instance (dose, schedule, advice, person-level wording; extends
layers/core/extra_lint.py), lookups of ledger ids in program/CLAIMS.psv and of PMIDs in results/layers_gl3_retrieved.psv for real instances, a
cross-check of L5 inputs against the L1 instance, an entry-set check against double counting of one trial, a per-rule mutation test with a
ratchet baseline (layers/schemas/mutation_baseline.json), and a baseline for the known layer 2 findings (layers/schemas/l2_baseline.json).
The keyword "format" is not treated as an annotation: it raises. The agreement check runs on the installed jsonschema release (Draft 7 here).
Research infrastructure only. No data of any person is read or written.
"""
import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAYERS = ROOT / "layers"
sys.path.insert(0, str(LAYERS / "core"))
SCHEMA_DIR = LAYERS / "schemas"
LEDGER = ROOT / "program/CLAIMS.psv"
RETRIEVED_LOG = ROOT / "results/layers_gl3_retrieved.psv"
MUTATION_BASELINE = SCHEMA_DIR / "mutation_baseline.json"
L2_BASELINE = SCHEMA_DIR / "l2_baseline.json"
FIXTURE_DIR = SCHEMA_DIR / "fixtures"
CONTRACTS = {
    "l1_params": "l1_params.schema.json",
    "l2_cancer_card": "l2_cancer_card.schema.json",
    "l3_treatment_entry": "l3_treatment_entry.schema.json",
    "l4_feature": "l4_feature.schema.json",
    "l5_model_inputs": "l5_model_inputs.schema.json",
    "l5_model_outputs": "l5_model_outputs.schema.json",
    "l6_gate": "l6_gate.schema.json",
}
LADDER = ["EMPTY", "DESIGNED", "PRIOR", "FITTED", "VALIDATED_INTERNAL", "VALIDATED_EXTERNAL"]
RANK = {s: i for i, s in enumerate(LADDER)}
ANNOTATIONS = {"$schema", "$id", "$defs", "$comment", "title", "description", "default", "examples", "deprecated"}  # "format" is not an annotation here: it raises


# ---------------------------------------------------------------- JSON Schema subset
def _type_ok(v, t):
    if t == "object":
        return isinstance(v, dict)
    if t == "array":
        return isinstance(v, list)
    if t == "string":
        return isinstance(v, str)
    if t == "boolean":
        return isinstance(v, bool)
    if t == "null":
        return v is None
    if t == "number":
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    if t == "integer":
        return (isinstance(v, int) and not isinstance(v, bool)) or (isinstance(v, float) and v.is_integer())
    raise ValueError(f"unknown type {t}")


def _same(a, b):
    return type(a) == type(b) and a == b if isinstance(a, bool) or isinstance(b, bool) else a == b


def validate(inst, schema, root=None, path="$", trace=None, sp=()):
    """Return a list of error strings; empty means valid.

    trace (optional list) receives (schema_path, keyword, error_count) for every keyword that produced errors, where schema_path follows the
    path convention of schema_sites() (properties/name, items, allOf/i, then ...). The mutation test uses it to know which rule fired.
    """
    root = root if root is not None else schema
    errs = []
    if schema is True or schema == {}:
        return errs
    if schema is False:
        return [f"{path}: false schema"]

    def rec(i, s, pth, *step):
        return validate(i, s, root, pth, trace, sp + step)

    for kw, val in schema.items():
        if kw in ANNOTATIONS:
            continue
        n0 = len(errs)
        if kw == "$ref":
            if not val.startswith("#/"):
                raise ValueError(f"only local $ref supported: {val}")
            node = root
            parts = val[2:].split("/")
            for part in parts:
                node = node[part]
            errs += validate(inst, node, root, path, trace, tuple(parts))
        elif kw == "type":
            ts = val if isinstance(val, list) else [val]
            if not any(_type_ok(inst, t) for t in ts):
                errs.append(f"{path}: type {ts} expected, got {type(inst).__name__}")
        elif kw == "enum":
            if not any(_same(inst, x) for x in val):
                errs.append(f"{path}: enum value {inst!r} not in {val}")
        elif kw == "const":
            if not _same(inst, val):
                errs.append(f"{path}: const {val!r} expected, got {inst!r}")
        elif kw == "required":
            if isinstance(inst, dict):
                for i, k in enumerate(val):
                    if k not in inst:
                        errs.append(f"{path}: required property '{k}' missing")
                        if trace is not None:
                            trace.append((sp, "required", i))
        elif kw == "properties":
            if isinstance(inst, dict):
                for k, sub in val.items():
                    if k in inst:
                        errs += rec(inst[k], sub, f"{path}.{k}", "properties", k)
        elif kw == "additionalProperties":
            if isinstance(inst, dict):
                known = set(schema.get("properties", {}))
                for k in inst:
                    if k in known:
                        continue
                    if val is False:
                        errs.append(f"{path}: additionalProperties unexpected property '{k}'")
                    elif isinstance(val, dict):
                        errs += rec(inst[k], val, f"{path}.{k}", "additionalProperties")
        elif kw == "items":
            if isinstance(inst, list):
                for i, x in enumerate(inst):
                    errs += rec(x, val, f"{path}[{i}]", "items")
        elif kw == "contains":
            if isinstance(inst, list) and not any(not validate(x, val, root, path) for x in inst):
                errs.append(f"{path}: contains no item matching {json.dumps(val)}")
        elif kw == "minItems":
            if isinstance(inst, list) and len(inst) < val:
                errs.append(f"{path}: minItems {val}, got {len(inst)}")
        elif kw == "maxItems":
            if isinstance(inst, list) and len(inst) > val:
                errs.append(f"{path}: maxItems {val}, got {len(inst)}")
        elif kw == "uniqueItems":
            if val and isinstance(inst, list):
                seen = [json.dumps(x, sort_keys=True) for x in inst]
                if len(seen) != len(set(seen)):
                    errs.append(f"{path}: uniqueItems violated")
        elif kw == "minLength":
            if isinstance(inst, str) and len(inst) < val:
                errs.append(f"{path}: minLength {val}, got {len(inst)}")
        elif kw == "maxLength":
            if isinstance(inst, str) and len(inst) > val:
                errs.append(f"{path}: maxLength {val}, got {len(inst)}")
        elif kw == "pattern":
            if isinstance(inst, str) and not re.search(val, inst):
                errs.append(f"{path}: pattern {val} not matched by {inst!r}")
        elif kw in ("minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum"):
            if isinstance(inst, (int, float)) and not isinstance(inst, bool):
                bad = {"minimum": inst < val, "maximum": inst > val, "exclusiveMinimum": inst <= val, "exclusiveMaximum": inst >= val}[kw]
                if bad:
                    errs.append(f"{path}: {kw} {val}, got {inst}")
        elif kw == "allOf":
            for i, sub in enumerate(val):
                m0 = len(errs)
                errs += rec(inst, sub, path, "allOf", i)
                if trace is not None and len(errs) > m0:
                    trace.append((sp, "allOf", i))
            continue
        elif kw == "anyOf":
            if not any(not validate(inst, sub, root, path) for sub in val):
                errs.append(f"{path}: anyOf no branch matched")
        elif kw == "oneOf":
            n = sum(1 for sub in val if not validate(inst, sub, root, path))
            if n != 1:
                errs.append(f"{path}: oneOf matched {n} branches")
        elif kw == "not":
            if not validate(inst, val, root, path):
                errs.append(f"{path}: not violated (value matches the forbidden schema)")
        elif kw == "if":
            if not validate(inst, val, root, path):
                if "then" in schema:
                    errs += rec(inst, schema["then"], path, "then")
            elif "else" in schema:
                errs += rec(inst, schema["else"], path, "else")
        elif kw in ("then", "else"):
            pass
        else:
            raise ValueError(f"unsupported JSON Schema keyword '{kw}' at {path}")
        if trace is not None and len(errs) > n0 and kw not in ("required",):
            trace.append((sp, kw, None))
    return errs


def load_schema(contract):
    return json.loads((SCHEMA_DIR / CONTRACTS[contract]).read_text())


# ---------------------------------------------------------------- reference context
class Ctx:
    """Facts from the repository that cross-checks need. Read once."""

    def __init__(self):
        self.l1_names = set(load_schema("l1_params")["$defs"]["parameter"]["properties"]["name"]["enum"])
        self.l4_cols, self.l4_rows = read_psv(LAYERS / "L4_diagnostics_biomarkers/feature_dictionary.psv")
        self.l4_ids = {r["feature_id"] for r in self.l4_rows}
        self.l4_cards = {p.stem for p in (LAYERS / "L4_diagnostics_biomarkers/cards").glob("*.md")}
        self.slots = {}
        for m in LAYERS.glob("*/manifest.json"):
            for s in json.loads(m.read_text())["slots"]:
                self.slots[s["id"]] = s["status"]
        self.l2_cards = {p.stem for p in (LAYERS / "L2_cancer_organ_models/cards").glob("*.md")}
        self.ledger = {}
        for line in LEDGER.read_text().splitlines():
            if line.startswith("#") or "|" not in line:
                continue
            f = line.split("|")
            self.ledger[f[0]] = {"tier": f[1], "text": line}
        self.retrieved = read_retrieved_log()
        self.l1_real = {}  # cancer -> real l1_params instance (files declaring the contract)
        for p in list(LAYERS.rglob("*.json")) + list((ROOT / "results").glob("layers_*.json")):
            if SCHEMA_DIR in p.parents or p.name == "manifest.json":
                continue
            try:
                d = json.loads(p.read_text())
            except Exception:
                continue
            if isinstance(d, dict) and d.get("contract") == "l1_params" and d.get("synthetic") is False:
                self.l1_real[d.get("cancer")] = d


def read_retrieved_log():
    """PMIDs listed in results/layers_gl3_retrieved.psv (columns pmid|run|how). Empty when the file is absent."""
    out = set()
    if RETRIEVED_LOG.exists():
        for line in RETRIEVED_LOG.read_text().splitlines():
            if line and not line.startswith("#"):
                out.add(line.split("|")[0].strip())
    return out


def read_psv(path):
    cols, rows = None, []
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        if line.startswith("#"):
            if cols is None and "|" in line:
                cols = [c.strip() for c in line.lstrip("# ").split("|")]
            continue
        f = line.split("|")
        rows.append(dict(zip(cols, f)) if len(f) == len(cols) else {"_bad_columns": len(f), "feature_id": f[0]})
    return cols, rows


# ---------------------------------------------------------------- policy lint for instance text
import extra_lint as XL  # layers/core/extra_lint.py (read only); advice phrasing with a 40-character negation window

EXTRA_PATTERNS = [
    r"\b\d+([.,]\d+)? ?(Gy|cGy)\b",
    r"\b\d+([.,]\d+)? ?(mg|(?-i:g)|mcg|µg|ug|iu|ui|ml|mL)(/kg|/m2|/m²)?\b(?! ?(of evidence|CI))",
    r"\b(once|twice|three times) (a day|daily|weekly)\b",
    r"\bevery \d+ (days?|weeks?|months?)\b",
    r"\b\d+ (fractions?|cycles?|tablets?|capsules?)\b",
    r"\byou (should|must|need|can|ought)\b",
    r"\b(your|for you|to you)\b",
    r"\b\d+-year-old (man|woman|male|female|patient|person)\b",
    r"\b(individual|personal) (risk|prognosis)\b",
    r"\bshould (start|begin|take|have|get|be screened|be treated)\b",
]


def instance_strings(obj, path="$"):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from instance_strings(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from instance_strings(v, f"{path}[{i}]")


def policy_hits(text):
    """Dose, schedule, advice or person-level phrasing in one string. Negation within 40 characters before the match is allowed."""
    hits = list(XL.advice_hits(text))
    for pat in EXTRA_PATTERNS:
        for m in re.finditer(pat, text, re.I):
            if XL.near_negation(text, m):
                continue
            hits.append(pat)
    return hits


def policy_lint(x):
    return [f"semantic: policy lint at {path}: dose, schedule, advice or person-level phrasing /{hits[0]}/ in {s[:60]!r}"
            for path, s in instance_strings(x) for hits in [policy_hits(s)] if hits]


# ---------------------------------------------------------------- semantic and cross-check stages
HARD_BOUNDS = {"r": (0.0, 1.0), "g": (-1.0, 1.0), "rho": (0.0, 1.0), "clearance": (-1.0, 1.0), "lag": (0.0, 100.0), "n0": (0.0, 1e6)}
UNQUANT_OK = re.compile(r"unquantified|not itemi[sz]ed|not read|not retrieved|not in the abstract|no counts|not quantified|not given", re.I)
def semantic(contract, x):
    e = policy_lint(x)
    if contract == "l1_params":
        names = [p.get("name") for p in x.get("parameters", [])]
        if len(names) != len(set(names)):
            e.append("semantic: duplicate parameter name in one instance")
        if x.get("l2_slot") != "l2_" + str(x.get("cancer")):
            e.append("semantic: l2_slot must be l2_ plus cancer")
        for p in x.get("parameters", []):
            r, v, iv, pr = p.get("allowed_range", {}), p.get("value"), p.get("interval"), p.get("prior", {})
            n = p.get("name")
            if "min" in r and "max" in r and not r["min"] < r["max"]:
                e.append(f"semantic: {n} allowed_range min is not below max")
            if isinstance(v, (int, float)) and "min" in r and "max" in r and not r["min"] <= v <= r["max"]:
                e.append(f"semantic: {n} value {v} outside its declared allowed_range")
            if isinstance(iv, list) and len(iv) == 2:
                if iv[0] > iv[1]:
                    e.append(f"semantic: {n} interval is reversed")
                elif isinstance(v, (int, float)) and not iv[0] <= v <= iv[1]:
                    e.append(f"semantic: {n} value outside its own interval")
            ps = pr.get("parameters", {})
            if pr.get("family") in ("uniform", "loguniform") and "low" in ps and "high" in ps and not ps["low"] < ps["high"]:
                e.append(f"semantic: {n} prior low is not below high")
            if pr.get("family") == "loguniform" and ps.get("low", 1) <= 0:
                e.append(f"semantic: {n} loguniform prior needs low above zero")
            hb = HARD_BOUNDS.get(n)
            if hb and "min" in r and "max" in r and (r["min"] < hb[0] or r["max"] > hb[1]):
                e.append(f"semantic: {n} allowed_range [{r['min']}, {r['max']}] outside the hard unit bound {list(hb)}")
            if "min" in r and "max" in r and "low" in ps and "high" in ps and (ps["low"] < r["min"] or ps["high"] > r["max"]):
                e.append(f"semantic: {n} prior outside its allowed_range")
            if "mu" in ps and "min" in r and "max" in r and not r["min"] <= ps["mu"] <= r["max"]:
                e.append(f"semantic: {n} prior outside its allowed_range (mu)")
    elif contract == "l5_model_inputs":
        ids = [f.get("feature_id") for f in x.get("features", [])]
        if len(ids) != len(set(ids)):
            e.append("semantic: duplicate feature_id in one model input list")
        ns = [p.get("name") for p in x.get("parameters", [])]
        if len(ns) != len(set(ns)):
            e.append("semantic: duplicate parameter name in one model input list")
    elif contract == "l5_model_outputs":
        iv, v = x.get("interval"), x.get("probability", {}).get("value")
        if isinstance(iv, dict):
            if iv["lower"] > iv["upper"]:
                e.append("semantic: interval lower above upper")
            elif isinstance(v, (int, float)) and not iv["lower"] <= v <= iv["upper"]:
                e.append("semantic: probability value outside its interval")
        if x.get("probability", {}).get("level") == "person" and x.get("release_gate", {}).get("release_status") != "released_owner_gate":
            e.append("semantic: person-level output without release_status released_owner_gate")
    elif contract in ("l3_treatment_entry", "l6_gate"):
        hm = x.get("harms", {})
        items = hm.get("items", []) if isinstance(hm, dict) else []
        if contract == "l3_treatment_entry" and items and not any(i.get("quantified") for i in items) and not UNQUANT_OK.search(hm.get("statement", "")):
            e.append("semantic: every harm item is unquantified but the harm statement does not say so (unquantified, not itemised, not read)")
        eff = x.get("effect", {})
        iv, v = eff.get("interval"), eff.get("value")
        if isinstance(iv, list) and len(iv) == 2:
            if iv[0] > iv[1]:
                e.append("semantic: effect interval reversed")
            elif isinstance(v, (int, float)) and not iv[0] <= v <= iv[1]:
                e.append("semantic: effect value outside its interval")
    elif contract == "l4_feature":
        if x.get("feature_id", "").endswith("_") or "__" in x.get("feature_id", ""):
            e.append("semantic: feature_id has an empty word")
    return e


def crosscheck(contract, x, ctx, real=False, extra=None):
    e = []
    extra = extra or {}
    is_real = x.get("synthetic") is False

    def ledger_ref(i, want_tiers, label):
        """Real instance: the ledger row must exist with an allowed tier. Synthetic instance: a placeholder id must NOT collide with a real row."""
        if not re.fullmatch(r"[ACLX]-\d+", str(i)):
            return
        if is_real:
            row = ctx.ledger.get(i)
            if row is None:
                e.append(f"crosscheck: {label} ledger id {i} is not in program/CLAIMS.psv")
            elif row["tier"] not in want_tiers:
                e.append(f"crosscheck: {label} ledger id {i} has tier {row['tier']}, expected one of {sorted(want_tiers)}")
        elif i in ctx.ledger:
            e.append(f"crosscheck: placeholder ledger id {i} in a synthetic instance collides with a real ledger row")

    def slot(name, layer_prefix, label):
        if name not in ctx.slots:
            e.append(f"crosscheck: {label} '{name}' is not a slot in any manifest")
            return None
        if not name.startswith(layer_prefix):
            e.append(f"crosscheck: {label} '{name}' is not a {layer_prefix} slot")
        return ctx.slots[name]

    if contract == "l1_params":
        slot(x.get("l2_slot"), "l2_", "l2_slot")
        if x.get("cancer") not in ctx.l2_cards:
            e.append(f"crosscheck: no L2 card file for cancer '{x.get('cancer')}'")
        for q in x.get("parameters", []):
            if q.get("fit_status") == "fitted_descriptive":
                for i in q.get("source", {}).get("ids", []):
                    ledger_ref(i, {"C", "A"}, f"parameter {q.get('name')}")
                    row = ctx.ledger.get(i)
                    if is_real and row and re.search(r"\bdeath\b|\bdied\b|mortality", row["text"], re.I) and q.get("endpoint") != "death":
                        e.append(f"crosscheck: ledger row {i} names a death endpoint but the parameter {q.get('name')} declares endpoint {q.get('endpoint')}")
    elif contract == "l2_cancer_card":
        slot(x.get("slot"), "l2_", "slot")
        for n in x.get("mapping_params", []):
            if n not in ctx.l1_names:
                e.append(f"crosscheck: parameter '{n}' is not in the L1 contract")
        st = ctx.slots.get(x.get("slot"))
        if st and x.get("status_target") in RANK and RANK[x["status_target"]] > RANK[st]:
            e.append(f"crosscheck: card status_target {x['status_target']} above manifest status {st}")
    elif contract == "l3_treatment_entry":
        if not (ROOT / x.get("card", "")).exists():
            e.append(f"crosscheck: card file {x.get('card')} not found")
        slot(x.get("cancer"), "l2_", "cancer")
        src = x.get("source", {})
        for i in src.get("ids", []):
            ledger_ref(i, {"C", "A"} if src.get("tier") in ("C", "A") else {"L", "X", "C", "A"}, "source")
            if is_real and i.startswith(("layers/", "docs/")) and not (ROOT / i).exists():
                e.append(f"crosscheck: source path {i} not found")
        if is_real and src.get("tier") == "L":
            missing = [i for i in src.get("ids", []) if i.startswith("PMID:") and i[5:] not in ctx.retrieved]
            if missing or not any(i.startswith("PMID:") for i in src.get("ids", [])):
                e.append(f"crosscheck: tier L source {missing or src.get('ids')} not listed in results/layers_gl3_retrieved.psv (retrieval log)")
    elif contract == "l4_feature":
        toks = [t.strip() for t in x.get("cards", "").split(",") if t.strip()]
        for t in toks:
            if t != "all" and t.replace(" ", "_") not in ctx.l4_cards:
                e.append(f"crosscheck: cards entry '{t}' has no L4 card file")
        if real and x.get("feature_id") in ctx.l4_ids and sum(1 for r in ctx.l4_rows if r.get("feature_id") == x["feature_id"]) > 1:
            e.append("crosscheck: duplicate feature_id in the dictionary")
    elif contract == "l5_model_inputs":
        slot(x.get("model_slot"), "l5_", "model_slot")
        if x.get("cancer") not in ctx.l2_cards:
            e.append(f"crosscheck: no L2 card file for cancer '{x.get('cancer')}'")
        for f in x.get("features", []):
            if f.get("feature_id") not in ctx.l4_ids:
                e.append(f"crosscheck: feature id '{f.get('feature_id')}' is not in the L4 feature dictionary")
        for p in x.get("parameters", []):
            if p.get("name") not in ctx.l1_names:
                e.append(f"crosscheck: parameter '{p.get('name')}' is not in the L1 contract")
        l1 = extra.get("l1") or ctx.l1_real.get(x.get("cancer"))
        if l1:
            by = {q["name"]: q for q in l1.get("parameters", [])}
            for p in x.get("parameters", []):
                q = by.get(p.get("name"))
                if not q or q.get("fit_status") != "fitted_descriptive":
                    continue
                if x.get("outcome") not in ("incidence", "mortality"):
                    e.append(f"crosscheck: parameter {p['name']} is fitted in L1 (endpoint {q['endpoint']}) and the model outcome is {x.get('outcome')}; fitted values feed only incidence or mortality models")
                elif x.get("outcome") == "incidence" and (q.get("endpoint") == "death" or q.get("incidence_use") == "not_offered"):
                    e.append(f"crosscheck: parameter {p['name']} is fitted on endpoint {q['endpoint']} with incidence_use {q['incidence_use']} in L1 and the model outcome is incidence")
                if q.get("endpoint") not in p.get("accepts_endpoints", []):
                    e.append(f"crosscheck: parameter {p['name']} declares accepts_endpoints {p.get('accepts_endpoints')} but the L1 fitted endpoint is {q['endpoint']} (the self-declaration must contain the L1 value)")
    elif contract == "l5_model_outputs":
        st = slot(x.get("model_slot"), "l5_", "model_slot")
        decl = x.get("release_gate", {}).get("slot_status")
        if st and decl in RANK and RANK[decl] > RANK[st]:
            e.append(f"crosscheck: declared slot_status {decl} above manifest status {st}")
        ledger_ref(x.get("calibration", {}).get("ledger_id", ""), {"C", "A"}, "calibration")
        if is_real and x.get("release_gate", {}).get("human_reviewer_in_ledger") is True:
            row = ctx.ledger.get(x.get("calibration", {}).get("ledger_id", ""))
            if not row or row["text"].split("|")[-2].strip() in ("none", ""):
                e.append("crosscheck: human_reviewer_in_ledger is true but the calibration ledger row names no human reviewer")
    elif contract == "l6_gate":
        slot(x.get("l6_slot"), "l6_", "l6_slot")
        st = slot(x.get("l5_slot"), "l5_", "l5_slot")
        decl = x.get("l5_slot_status")
        if st and decl in RANK and RANK[decl] > RANK[st]:
            e.append(f"crosscheck: declared l5_slot_status {decl} above manifest status {st}")
        if st and st != "VALIDATED_EXTERNAL" and x.get("release_status") == "released_owner_gate":
            e.append(f"crosscheck: released while the L5 slot is {st}")
    return e


def check_instance(contract, x, ctx, schema=None, real=False, extra=None):
    """Return (stage, errors) for the first failing stage, or (None, [])."""
    schema = schema if schema is not None else load_schema(contract)
    errs = validate(x, schema)
    if errs:
        return "schema", errs
    errs = semantic(contract, x)
    if errs:
        return "semantic", errs
    errs = crosscheck(contract, x, ctx, real, extra)
    if errs:
        return "crosscheck", errs
    return None, []


# ---------------------------------------------------------------- parsers for existing files
def l2_slot_by_card():
    """Map a card path to the L2 slot whose evidence lists it (cards without a Slot line)."""
    out = {}
    for s in json.loads((LAYERS / "L2_cancer_organ_models/manifest.json").read_text())["slots"]:
        for e in s.get("evidence", []):
            if e.startswith("layers/L2_cancer_organ_models/cards/"):
                out.setdefault(e, s["id"])
    return out


def parse_l2_card(path):
    text = path.read_text()
    lines = text.splitlines()
    rel = str(path.relative_to(ROOT))
    fm = {"contract": "l2_cancer_card", "synthetic": False, "file": rel}
    fm["drafted_marker"] = bool(lines and re.match(r"^Drafted 2026-\d\d-\d\d by a language model, not reviewed by a human", lines[0]))
    t = next((l for l in lines if l.startswith("# ")), "")
    fm["title"] = t[2:].strip()
    for kind, pat in (("status_target", r"^Status target: (EMPTY|DESIGNED|PRIOR|FITTED)"), ("target_status", r"Target status of this card: (EMPTY|DESIGNED|PRIOR|FITTED)"),
                      ("status", r"^Status: (EMPTY|DESIGNED|PRIOR|FITTED)")):
        m = None
        for l in lines[:20]:
            m = re.search(pat, l)
            if m:
                break
        if m:
            fm["status_kind"], fm["status_target"] = kind, m.group(1)
            break
    sm = re.search(r"Slot: (l2_[a-z0-9_]+)", text[:2000])
    fm["slot"] = sm.group(1) if sm else (l2_slot_by_card().get(rel) or "l2_" + path.stem)
    first_h2 = next((i for i, l in enumerate(lines) if l.startswith("## ")), 14)
    head = "\n".join(lines[:max(first_h2, 14)])  # the whole header block, not a fixed 14 lines
    fm["has_tier_legend"] = bool(re.search(r"Tiers?:|\[A\] kernel|\[L\] cited|tier \[?[LX]", head)) or bool(re.search(r"\[(L|X|C|A)[,\]]", text))  # a legend line, or inline tier tags used in the card
    heads = [l[3:].strip() for l in lines if l.startswith("## ")]
    fm["sections"] = heads
    fm["has_mapping_section"] = any("Mapping to layer-1" in h for h in heads)
    fm["has_refutation_section"] = any("refute" in h.lower() for h in heads)
    fm["has_sources_section"] = any("Sources" in h for h in heads)
    params, inmap = [], False
    for l in lines:
        if l.startswith("## "):
            inmap = "Mapping to layer-1" in l
            continue
        if inmap and l.startswith("|") and not re.match(r"^\|\s*(Parameter|-)", l):
            first = l.split("|")[1].split("(")[0]
            for tkn in re.findall(r"\b(r|g|rho|clearance|lag|n0)\b", first):
                if tkn not in params:
                    params.append(tkn)
    fm["mapping_params"] = params
    return fm


GERMLINE_SCHEMA = {
    "type": "object", "required": ["note", "profile_fields", "state_fields", "synthetic_example"],
    "properties": {
        "note": {"type": "string", "pattern": "^Drafted 2026-"},
        "profile_fields": {"type": "object", "additionalProperties": {
            "type": "object",
            "anyOf": [{"required": ["acts_on", "tier"]}, {"required": ["role"]}],
            "properties": {"acts_on": {"type": "array", "minItems": 1, "items": {"type": "string"}}, "tier": {"type": "string", "minLength": 1},
                           "role": {"type": "string", "minLength": 3}}}},
        "state_fields": {"type": "object"},
        "synthetic_example": {"type": "object", "required": ["stratum"]},
    },
}
GERMLINE_NON_L1_TARGETS = {"layer3_toxicity_covariate"}


# ---------------------------------------------------------------- entry sets (double counting)
def check_entry_set(d, ctx):
    """A real file {"contract": "l3_treatment_entry_set", "entries": [...]}: every entry conforms, and one trial is not counted twice for the same
    cancer and endpoint (a trial id other than not_applicable may appear once per cancer and endpoint)."""
    errs, seen = [], {}
    for n, e in enumerate(d.get("entries", [])):
        stage, es = check_instance("l3_treatment_entry", e, ctx, real=True)
        errs += [f"entries[{n}] ({e.get('entry_id')}) [{stage}]: {x}" for x in es]
        tid = e.get("trial_id")
        if tid and tid != "not_applicable":
            key = (e.get("cancer"), e.get("endpoint"), tid)
            if key in seen:
                errs.append(f"entries[{n}] ({e.get('entry_id')}) [crosscheck]: trial {tid} already counted as {seen[key]} for {key[0]} and endpoint {key[1]}: one trial is one source")
            seen.setdefault(key, e.get("entry_id"))
    return errs


# ---------------------------------------------------------------- real files
def check_real(ctx, out):
    bad = 0

    def report(label, stage, errs):
        nonlocal bad
        if errs:
            bad += 1
            print(f"  FINDING {label} [{stage}]: {errs[0]}" + (f" (+{len(errs) - 1} more)" if len(errs) > 1 else ""))
            for e in errs[1:4]:
                print(f"      {e}")

    print("Real files")
    # L4 dictionary
    want = list(load_schema("l4_feature")["required"])
    if ctx.l4_cols != want:
        report("feature_dictionary.psv header", "schema", [f"columns {ctx.l4_cols} differ from the contract order {want}"])
    ids = [r.get("feature_id") for r in ctx.l4_rows]
    n_ok = 0
    for r in ctx.l4_rows:
        stage, errs = check_instance("l4_feature", r, ctx, real=True)
        if errs:
            report(f"feature_dictionary.psv {r.get('feature_id')}", stage, errs)
        else:
            n_ok += 1
    if len(ids) != len(set(ids)):
        report("feature_dictionary.psv", "crosscheck", ["duplicate feature ids"])
    print(f"  feature_dictionary.psv: {n_ok} of {len(ctx.l4_rows)} rows conform")
    # L2 cards
    n_ok = n = 0
    known = set(json.loads(L2_BASELINE.read_text())["known"]) if L2_BASELINE.exists() else set()
    seen_known = set()
    for p in sorted((LAYERS / "L2_cancer_organ_models/cards").glob("*.md")):
        n += 1
        fm = parse_l2_card(p)
        stage, errs = check_instance("l2_cancer_card", fm, ctx, real=True)
        if errs:
            field = (re.search(r"\$\.([a-z_]+)", errs[0]) or re.search(r"()", errs[0])).group(1)
            key = f"{p.name}:{field}"
            if key in known:
                seen_known.add(key)
                print(f"  KNOWN (baselined, owner of the L2 card to repair) {key}: {errs[0]}")
            else:
                report(p.name, stage, errs)
        else:
            n_ok += 1
    for key in sorted(known - seen_known):
        report("l2_baseline.json", "baseline", [f"stale baseline entry {key}: the finding no longer occurs, remove it"])
    print(f"  L2 cards (front matter parsed from markdown): {n_ok} of {n} conform, {len(seen_known)} known findings baselined")
    # germline schema file
    gp = ROOT / "results/layers_l1_germline_schema.json"
    g = json.loads(gp.read_text())
    errs = validate(g, GERMLINE_SCHEMA)
    for k, f in g.get("profile_fields", {}).items():
        for a in f.get("acts_on", []):
            if a not in ctx.l1_names and a not in GERMLINE_NON_L1_TARGETS:
                errs.append(f"crosscheck: profile_fields.{k}.acts_on names '{a}', which is not in the L1 contract")
    report("results/layers_l1_germline_schema.json", "schema+crosscheck", errs)
    print(f"  results/layers_l1_germline_schema.json: {'conforms' if not errs else 'findings above'}; acts_on names checked against the L1 contract")
    # any machine-readable instance that declares a contract
    found = 0
    for p in list(LAYERS.rglob("*.json")) + list((ROOT / "results").glob("layers_*.json")):
        if SCHEMA_DIR in p.parents or p.name == "manifest.json":
            continue
        try:
            d = json.loads(p.read_text())
        except Exception:
            continue
        if isinstance(d, dict) and d.get("contract") == "l3_treatment_entry_set":
            found += 1
            es = check_entry_set(d, ctx)
            report(str(p.relative_to(ROOT)), "entry set", es)
            print(f"  {p.relative_to(ROOT)}: {len(d.get('entries', []))} real entries, {'conform' if not es else 'findings above'}")
        elif isinstance(d, dict) and d.get("contract") in CONTRACTS:
            found += 1
            stage, errs = check_instance(d["contract"], d, ctx, real=True)
            report(str(p.relative_to(ROOT)), stage, errs)
    print(f"  files declaring a contract outside layers/schemas: {found}")
    # contract self-consistency
    l2n = set(load_schema("l2_cancer_card")["properties"]["mapping_params"]["items"]["enum"])
    if l2n != ctx.l1_names:
        report("contracts", "crosscheck", [f"L2 card parameter enum {sorted(l2n)} differs from the L1 contract names {sorted(ctx.l1_names)}"])
    return bad


# ---------------------------------------------------------------- fixtures
def load_fixtures():
    out = []
    for c in CONTRACTS:
        for p in sorted((FIXTURE_DIR / c).glob("*.json")):
            d = json.loads(p.read_text())
            out.append((c, p, d))
    return out


def evaluate_fixture(contract, d, ctx, schema=None, do_semantic=True):
    """Return (ok, message). ok is False when the fixture is judged wrongly."""
    meta, inst = d["fixture"], d["instance"]
    if meta.get("synthetic") is not True:
        return False, "fixture is not labelled synthetic"
    if "synthetic" in load_schema(contract).get("properties", {}) and inst.get("synthetic") is not True and meta["expect"] == "valid":
        return False, "valid fixture instance is not labelled synthetic"
    extra = {}
    if meta.get("with_l1"):
        extra["l1"] = json.loads((FIXTURE_DIR / "l1_params" / meta["with_l1"]).read_text())["instance"]
    if do_semantic:
        stage, errs = check_instance(contract, inst, ctx, schema, extra=extra)
    else:
        errs = validate(inst, schema if schema is not None else load_schema(contract))
        stage = "schema" if errs else None
    if meta["expect"] == "valid":
        return (not errs), ("accepted" if not errs else f"valid fixture rejected at {stage}: {errs[0]}")
    if not errs:
        return False, "WRONGLY ACCEPTED: fixture should be rejected (" + meta["reason"] + ")"
    if stage != meta["stage"]:
        return False, f"rejected at stage {stage}, expected {meta['stage']}: {errs[0]}"
    if not any(meta["error_contains"] in e for e in errs):
        return False, f"rejected for another reason; expected text '{meta['error_contains']}', got {errs[0]}"
    return True, f"correctly rejected [{stage}] {errs[0]}"


def check_fixtures(ctx, verbose=True):
    bad = 0
    per = {c: [0, 0] for c in CONTRACTS}
    print("Fixtures (all synthetic)")
    for c, p, d in load_fixtures():
        ok, msg = evaluate_fixture(c, d, ctx)
        per[c][0 if d["fixture"]["expect"] == "valid" else 1] += 1
        if not ok:
            bad += 1
        if verbose or not ok:
            tag = "OK  " if ok else "FAIL"
            print(f"  {tag} {c}/{p.name}: {msg}" if d["fixture"]["expect"] == "invalid" or not ok else f"  {tag} {c}/{p.name}: valid fixture accepted")
    for c, (v, i) in per.items():
        status = "ok" if v >= 2 and i >= 4 else "TOO FEW"
        if status != "ok":
            bad += 1
        print(f"  {c}: {v} valid, {i} invalid fixtures ({status})")
    return bad


# ---------------------------------------------------------------- selftest
UNIT_TESTS = [
    ({"type": "object", "required": ["a"]}, {}, False),
    ({"type": "object", "required": ["a"]}, {"a": 1}, True),
    ({"type": "number"}, True, False),
    ({"type": ["number", "null"]}, None, True),
    ({"enum": [1, "x"]}, "y", False),
    ({"const": True}, 1, False),
    ({"type": "object", "properties": {"a": {"type": "string"}}, "additionalProperties": False}, {"a": "x", "b": 1}, False),
    ({"type": "array", "items": {"type": "integer"}, "minItems": 2}, [1], False),
    ({"type": "array", "items": {"type": "integer"}, "minItems": 2}, [1, 2.0], True),
    ({"type": "array", "contains": {"const": "r"}}, ["g"], False),
    ({"type": "array", "uniqueItems": True}, [1, 1], False),
    ({"type": "string", "pattern": "^f_", "minLength": 3}, "f_a", True),
    ({"type": "string", "pattern": "^f_"}, "x_a", False),
    ({"type": "number", "minimum": 0, "exclusiveMaximum": 1}, 1, False),
    ({"anyOf": [{"type": "null"}, {"type": "string"}]}, 3, False),
    ({"oneOf": [{"type": "number"}, {"type": "integer"}]}, 3, False),
    ({"not": {"type": "string"}}, "s", False),
    ({"if": {"properties": {"k": {"const": 1}}, "required": ["k"]}, "then": {"required": ["m"]}}, {"k": 1}, False),
    ({"if": {"properties": {"k": {"const": 1}}, "required": ["k"]}, "then": {"required": ["m"]}}, {"k": 2}, True),
    ({"if": {"properties": {"k": {"const": 1}}, "required": ["k"]}, "else": {"required": ["n"]}}, {"k": 2}, False),
    ({"$defs": {"p": {"type": "integer"}}, "type": "array", "items": {"$ref": "#/$defs/p"}}, ["a"], False),
]


def strip_rules(node):
    """Copy of a schema without any required list or allOf block, at every depth (used by the mutation control)."""
    if isinstance(node, dict):
        return {k: strip_rules(v) for k, v in node.items() if k not in ("required", "allOf")}
    if isinstance(node, list):
        return [strip_rules(v) for v in node]
    return node


# ---------------------------------------------------------------- per-rule mutation test
SINGLE_KW = ("const", "enum", "pattern", "minLength", "maxLength", "minItems", "maxItems", "minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum",
             "not", "uniqueItems", "type", "contains", "anyOf", "oneOf", "if")
POLICY_CRITICAL_KW = ("const", "not", "if")  # a surviving deletion of one of these is a build failure, never baselined


def schema_sites(node, path=()):
    """Yield (path, keyword, index) for every constraint in a schema, one site per required entry and per allOf entry."""
    if not isinstance(node, dict):
        return
    for k, v in node.items():
        if k == "required" and isinstance(v, list):
            for i in range(len(v)):
                yield path, "required", i
        elif k == "allOf" and isinstance(v, list):
            for i in range(len(v)):
                yield path, "allOf", i
        elif k == "additionalProperties" and v is False:
            yield path, k, None
        elif k in SINGLE_KW:
            yield path, k, None
    for k, v in node.items():
        if k in ("properties", "$defs") and isinstance(v, dict):
            for n, sub_ in v.items():
                yield from schema_sites(sub_, path + (k, n))
        elif k in ("items", "contains", "not", "if", "then", "else", "additionalProperties") and isinstance(v, dict):
            yield from schema_sites(v, path + (k,))
        elif k in ("allOf", "anyOf", "oneOf") and isinstance(v, list):
            for i, sub_ in enumerate(v):
                yield from schema_sites(sub_, path + (k, i))


def mutate_schema(schema, site):
    path, kw, idx = site
    m = copy.deepcopy(schema)
    node = m
    for step in path:
        node = node[step]
    if kw in ("required", "allOf") and idx is not None:
        node[kw] = [x for j, x in enumerate(node[kw]) if j != idx]
    else:
        node.pop(kw, None)
        if kw == "if":
            node.pop("then", None)
            node.pop("else", None)
    return m


def trim(node, keep=2):
    """Copy of an instance with every list cut to its first `keep` items (the same schema applies to each item)."""
    if isinstance(node, dict):
        return {k: trim(v, keep) for k, v in node.items()}
    if isinstance(node, list):
        return [trim(v, keep) for v in node[:keep]]
    return node


def violations(inst, limit=4000):
    """Derive instances that break one value of a valid instance: key removed, extra key, wrong value of each primitive kind, empty or duplicated list."""
    out = []
    inst = trim(inst)

    def walk(node, rebuild):
        if isinstance(node, (dict, list)):
            out.append(rebuild("__x__"))
            out.append(rebuild(None))
        if isinstance(node, dict):
            c = copy.deepcopy(node)
            c["__extra__"] = 1
            out.append(rebuild(c))
            for k in list(node):
                c = copy.deepcopy(node)
                del c[k]
                out.append(rebuild(c))
                walk(node[k], lambda v, k=k, node=node, rebuild=rebuild: rebuild({**node, k: v}))
        elif isinstance(node, list):
            out.append(rebuild([]))
            if node:
                out.append(rebuild(node + [copy.deepcopy(node[0])]))
            out.append(rebuild(node + ["__x__"]))
            for i, x in enumerate(node):
                walk(x, lambda v, i=i, node=node, rebuild=rebuild: rebuild(node[:i] + [v] + node[i + 1:]))
        else:
            wrong = ["", "§§ not valid", 12345, -1e9, 1e9, 0, True, None, [], {}] if not isinstance(node, bool) else [not node, "x", None]
            for w in wrong:
                if w != node or type(w) != type(node):
                    out.append(rebuild(w))
    walk(inst, lambda v: v)
    return out[:limit]


def site_hit(site, tr):
    """True when a trace item (schema_path, keyword, idx) shows that the rule at `site` produced an error (itself or in a branch below it)."""
    path, kw, idx = site
    sp, k, i = tr
    if kw == "required":
        return sp == path and k == "required" and i == idx
    if kw == "allOf":
        return sp[:len(path) + 2] == path + ("allOf", idx)
    if kw == "if":
        return sp == path and k == "if" or sp[:len(path) + 1] in (path + ("then",), path + ("else",))
    if sp == path and k == kw:
        return True
    return kw in ("not", "anyOf", "oneOf", "contains") and sp[:len(path) + 1] == path + (kw,)


def mutation_report(ctx, fixtures, verify_every=0):
    """For every constraint of every schema: is there a fixture or derived violation in which that rule produces an error? If deleting it
    leaves every verdict and error list unchanged, it survives. Deletion only removes errors, so a rule that never fires cannot be missed by
    the attribution. verify_every=n re-validates every n-th site with a real mutated schema to check the attribution."""
    survivors, total, checked = [], 0, 0
    for c in CONTRACTS:
        schema = load_schema(c)
        corpus = [d["instance"] for cc, p, d in fixtures if cc == c]
        for cc, p, d in fixtures:
            if cc == c and d["fixture"]["expect"] == "valid":
                corpus += violations(d["instance"])
        seen, uniq = set(), []
        for x in corpus:
            k = json.dumps(x, sort_keys=True, default=str)
            if k not in seen:
                seen.add(k)
                uniq.append(x)
        traces, base = [], []
        for x in uniq:
            tr = []
            errs = validate(x, schema, trace=tr)
            if errs:
                traces.append(tr)
                base.append((x, tuple(errs)))
        for n, site in enumerate(schema_sites(schema)):
            total += 1
            if set(site[0]) & {"if", "not", "anyOf", "oneOf", "contains"}:
                # inside a condition or a negation, deleting a rule can also ADD errors: evaluate a real mutant on every instance
                m = mutate_schema(schema, site)
                hit = any(tuple(validate(x, m)) != tuple(validate(x, schema)) for x in uniq)
            else:
                hit = any(site_hit(site, t_) for tr in traces for t_ in tr)
            if verify_every and n % verify_every == 0:
                m = mutate_schema(schema, site)
                real = any(tuple(validate(x, m)) != e for x, e in base)
                checked += 1
                if real != hit:
                    raise AssertionError(f"mutation attribution disagrees with a real mutant at {c} {site}: attributed {hit}, real {real}")
            if not hit:
                survivors.append(f"{c}:{'/'.join(str(s) for s in site[0])}:{site[1]}" + (f"[{site[2]}]" if site[2] is not None else ""))
    return total, survivors


def selftest():
    fails = []
    for i, (s, inst, want) in enumerate(UNIT_TESTS):
        got = not validate(inst, s)
        if got != want:
            fails.append(f"unit test {i}: expected valid={want}, got {got}")
    try:
        validate(1, {"patternProperties": {}})
        fails.append("unsupported keyword was silently accepted")
    except ValueError:
        pass
    ctx = Ctx()
    # policy lint unit tests (the phrases the first version of the lint let through)
    for text, want in (("trial of 42.5 Gy in 16 fractions against 50 Gy in 25", True), ("Polyphenon E, 400 mg EGCG per day as studied", True),
                       ("0.3 g twice daily as studied", True), ("pembrolizumab 200 mg every 3 weeks", True), ("you should take 500 mg daily to cure cancer", True),
                       ("colonoscopy every ten years; you should start at 45", True), ("an individual 62-year-old man, smoker", True), ("a 40% lower risk for you", True),
                       ("hazard ratio 0.62 (0.48 to 0.81), 305 patients, median 26.3 months", False), ("no dose is given here and this is not advice to you", False)):
        if bool(policy_hits(text)) != want:
            fails.append(f"policy lint: expected hit={want} for {text!r}")
    # entry-set double counting and real-instance reference checks
    real_set = json.loads((ROOT / "results/layers_gl3_l3_lung_entries.json").read_text()) if (ROOT / "results/layers_gl3_l3_lung_entries.json").exists() else None
    if real_set:
        dup = copy.deepcopy(real_set)
        dup["entries"].append({**copy.deepcopy(dup["entries"][1]), "entry_id": "l3e_lung_durvalumab_caspian_os_again"})
        if not any("already counted" in x for x in check_entry_set(dup, ctx)):
            fails.append("entry set: one trial counted twice for the same cancer and endpoint was not flagged")
        if check_entry_set(real_set, ctx):
            fails.append("entry set: the real lung entries do not conform: " + check_entry_set(real_set, ctx)[0])
        unretrieved = copy.deepcopy(real_set)
        unretrieved["entries"][0]["source"]["ids"] = ["PMID:1"]
        if not any("retrieval log" in x for x in check_entry_set(unretrieved, ctx)):
            fails.append("real tier L entry with a PMID missing from the retrieval log was not flagged")
        ledger_only = copy.deepcopy(real_set)
        ledger_only["entries"][0]["source"].update(ids=["L-1"], tier="L")
        if not check_entry_set(ledger_only, ctx):
            fails.append("real tier L entry with only a ledger id was accepted")
    fixtures = load_fixtures()
    if not fixtures:
        fails.append("no fixtures found")
    per = {c: [0, 0] for c in CONTRACTS}
    for c, p, d in fixtures:
        per[c][0 if d["fixture"]["expect"] == "valid" else 1] += 1
        ok, msg = evaluate_fixture(c, d, ctx)
        if not ok:
            fails.append(f"{c}/{p.name}: {msg}")
    for c, (v, i) in per.items():
        if v < 2 or i < 4:
            fails.append(f"{c}: needs at least 2 valid and 4 invalid fixtures, has {v} and {i}")
    # negative control: with every constraint removed the rejected fixtures are accepted, and the harness must say so
    n_ctrl = 0
    for c, p, d in fixtures:
        if d["fixture"]["expect"] != "invalid":
            continue
        ok, msg = evaluate_fixture(c, d, ctx, schema={}, do_semantic=False)
        n_ctrl += 1
        if ok or "WRONGLY ACCEPTED" not in msg:
            fails.append(f"negative control: {c}/{p.name} accepted by an empty schema but the harness did not flag it")
    # per-rule mutation test: deleting any single constraint must change the verdict or error list of some fixture or derived violation
    total, survivors = mutation_report(ctx, fixtures, verify_every=7)
    baseline = set(json.loads(MUTATION_BASELINE.read_text())["survivors"]) if MUTATION_BASELINE.exists() else set()
    equiv = [s for s in survivors if re.search(r"/if:required\[\d+\]$", s)]  # a required list inside an if only guards against a vacuous condition; the real required rule is elsewhere
    survivors = [s for s in survivors if s not in equiv]
    new = [s for s in survivors if s not in baseline]
    if "--write-baseline" in sys.argv:
        MUTATION_BASELINE.write_text(json.dumps({"note": "Drafted 2026-11-29 by a language model, not reviewed by a human. Single-rule deletions that no fixture or derived violation exercises at the GL3 repair step. A ratchet: the list may shrink, never grow. const, not and if rules are never baselined. Documented equivalent mutants (a required list inside an if) are excluded in code.", "survivors": sorted(survivors)}, indent=1) + "\n")
    crit = [s for s in survivors if s.split(":")[-1].split("[")[0] in POLICY_CRITICAL_KW]
    for s in crit:
        fails.append(f"mutation test: policy-critical rule survives deletion (no fixture exercises it): {s}")
    for s in new:
        if s not in crit:
            fails.append(f"mutation test: new surviving rule not in layers/schemas/mutation_baseline.json: {s}")
    n_mut = total - len(survivors) - len(equiv)
    # agreement with jsonschema when it imports
    agree = "jsonschema not available, not compared"
    try:
        import jsonschema
        cls = getattr(jsonschema, "Draft202012Validator", None) or jsonschema.Draft7Validator  # old releases lack 2020-12; the keywords used here are shared
        n = 0
        for c, p, d in fixtures:
            mine = not validate(d["instance"], load_schema(c))
            sch2 = {k: v for k, v in load_schema(c).items() if k != "$id"}  # relative $id confuses the resolver of old releases
            theirs = cls(sch2).is_valid(d["instance"])
            n += 1
            if mine != theirs:
                fails.append(f"{c}/{p.name}: this validator says valid={mine}, jsonschema says valid={theirs}")
        agree = f"jsonschema {jsonschema.__version__} agrees on {n} fixtures"
    except ImportError:
        pass
    print(f"selftest: {len(UNIT_TESTS)} unit tests, {len(fixtures)} fixtures, {n_ctrl} negative controls, mutation test killed {n_mut} of {total} single-rule deletions ({len(equiv)} documented equivalent, {len(survivors)} survivors, {len(baseline)} baselined); {agree}")
    if fails:
        for f in fails:
            print("  FAIL", f)
        print("SELFTEST FAILED")
        return 1
    print("SELFTEST PASSED")
    return 0


def check_card_lint():
    """The extended dose and advice lint (policy_hits) over the layer 3 cancer cards, which layers/core/extra_lint.py does not cover for Gy, bare g and schedules."""
    print("Layer 3 cards: extended dose and advice lint")
    n = 0
    for p in sorted((LAYERS / "L3_treatments/cards").glob("*.md")):
        for i, line in enumerate(p.read_text().splitlines(), 1):
            if line.startswith(("Research infrastructure", "Drafted")) or "Nothing here is" in line:
                continue
            h = policy_hits(line)
            if h:
                n += 1
                print(f"  FINDING {p.name}:{i}: /{h[0]}/")
    print(f"  {n} finding(s)")
    return 1 if n else 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    ctx = Ctx()
    bad = 0
    only_fix, only_real = "--fixtures" in argv, "--real" in argv
    print("layers_schema_check: contracts " + ", ".join(CONTRACTS))
    print(f"L1 parameter names: {sorted(ctx.l1_names)}; L4 feature ids: {len(ctx.l4_ids)}; slots in manifests: {len(ctx.slots)}")
    if not only_fix:
        bad += check_real(ctx, sys.stdout)
        bad += check_card_lint()
    if not only_real:
        bad += check_fixtures(ctx)
    print("RESULT:", "ALL CHECKS PASSED" if not bad else f"{bad} finding(s)")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
