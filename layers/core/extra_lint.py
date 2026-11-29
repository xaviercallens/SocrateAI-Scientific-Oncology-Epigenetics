#!/usr/bin/env python3
"""Supplementary lint for layers/ written by the repair agent (repair round 1). Does not replace layers/core/validate.py.

    python3 -P results/layers_extra_lint.py            # print findings, exit 1 if any
    python3 -P results/layers_extra_lint.py --selftest # check that the bypass phrases are caught

Checks (all stdlib):
 1. advice phrasing with negation scoped to a 40-character window around the match, plus extra patterns (should/must, best treatment, recommended for);
    quoted guideline wording is allowed only on a line that carries a source tag or a reporting frame;
 2. advice phrasing in manifest.json strings, DATA_REQUESTS.psv and COHORTS.psv and results/layers_updates/*.json;
 3. layer 6 and layer 4 card tables: harm column must not be 'none', 'n/a', 'not applicable' or empty;
 4. layer 6 card table rows with a digit in a cell need a tier tag [L|C|X|A ...] or PMID in the same row;
 5. a card header 'Status target: X' must not be lower than the manifest status of its slot.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LAY = ROOT / "layers"
RANK = {s: i for i, s in enumerate(["EMPTY", "DESIGNED", "PRIOR", "FITTED", "VALIDATED_INTERNAL", "VALIDATED_EXTERNAL"])}

PATTERNS = [
    r"\byou (should|must|need to|ought to) (take|stop|start|eat|avoid|use|get|have|do)\b",
    r"\b(women|men|people|patients|adults) (over|aged|above|older than) \d+ (should|must) (be )?(screened|take|have|get|start)\b",
    r"\beat (more|less|fewer)\b",
    r"\bthe (best|right|ideal) (treatment|drug|therapy|option|choice)( for you)? is\b",
    r"\bwe recommend (that )?(you|patients|people|women|men)\b",
    r"\bcures? (cancer|tumou?rs?)\b",
    r"\btake \d+([.,]\d+)? ?(mg|g|mcg|µg|iu|ui|ml|tablets?|pills?|capsules?)\b",
    r"\b(dose|dosing|dosage|administer\w*|prescrib\w*|give|given|gives)\W+(of |at )?\d+([.,]\d+)? ?(mg|g|mcg|µg|iu|ml)\b",
    r"\b\d+([.,]\d+)? ?(mg|mcg|µg|iu)( |/)?(per day|a day|daily|/day|twice|once)\b",
    r"\bvous devez (prendre|arr[êe]ter|manger|[ée]viter|faire)\b",
    r"\bnous recommandons (aux|à) (patients|personnes|femmes|hommes)\b",
    r"\bguaranteed\b",
    r"\b\d+([.,]\d+)? ?Gy in \d+ fractions\b",
    r"\b\d+([.,]\d+)? ?(mg|mcg|µg|g) ?/ ?(m2|m²|kg)\b",
    r"\b(twice|once|three times) (daily|a day)\b",
    r"\brecommended for (high-risk )?(patients|women|men|people|individuals)\b",
]
NEG_WORDS = re.compile(r"\b(no|not|never|without|aucun|aucune|jamais|rejects?|forbids?|forbidden|interdit|exclude[sd]?|refuse[sd]?)\b|\bne \w+ pas\b", re.I)
FRAME = re.compile(r"(\[L|\[X|\[C|\[A|PMID|guideline wording|source (text|wording)|reported wording|states|stated|the review|the guideline|consensus)", re.I)
HARM_BAD = re.compile(r"^(none|n/a|not applicable|-|)$|^none\b", re.I)


def near_negation(line, m):
    s = line[max(0, m.start() - 40):m.start()]
    return bool(NEG_WORDS.search(s))


def advice_hits(text, quoted_ok=True):
    out = []
    if re.search(r"trial arms?, not advice", text, re.I):
        return out
    for pat in PATTERNS:
        for m in re.finditer(pat, text, re.I):
            if near_negation(text, m):
                continue
            out.append(pat)
    return out


def strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings(v)


def check_advice(errs):
    for p in LAY.rglob("*.md"):
        if p.name == "POLICY.md":
            continue
        for i, line in enumerate(p.read_text().splitlines(), 1):
            for pat in advice_hits(line):
                if "recommended for" in pat and FRAME.search(line):
                    continue
                errs.append(f"{p.relative_to(ROOT)}:{i}: advice /{pat}/")
    for p in list(LAY.rglob("manifest.json")) + list((ROOT / "results").glob("layers_updates/*.json")):
        for s in strings(json.loads(p.read_text())):
            for pat in advice_hits(s):
                errs.append(f"{p.relative_to(ROOT)}: advice /{pat}/ in {s[:60]!r}")
    for p in LAY.rglob("*.psv"):
        for i, line in enumerate(p.read_text().splitlines(), 1):
            for pat in advice_hits(line):
                errs.append(f"{p.relative_to(ROOT)}:{i}: advice /{pat}/")


def table_rows(path):
    hdr = None
    for i, l in enumerate(path.read_text().splitlines(), 1):
        if l.startswith("|") and not l.startswith("|---"):
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if hdr is None:
                hdr = cells
                continue
            yield i, hdr, cells
        elif not l.startswith("|"):
            hdr = None


def check_tables(errs):
    for sub in ("L6_prevention_early_detection/cards", "L4_diagnostics_biomarkers/cards", "L6_prevention_early_detection/domains"):
        for p in sorted((LAY / sub).glob("*.md")):
            for i, hdr, cells in table_rows(p):
                if len(cells) != len(hdr):
                    continue
                hk = [k for k, c in enumerate(hdr) if c.lower().startswith("harm")]
                for k in hk:
                    if HARM_BAD.match(cells[k]):
                        errs.append(f"{p.relative_to(ROOT)}:{i}: harm cell is {cells[k]!r}; write 'harms unquantified in the retrieved abstract' or the figure")
                if sub.startswith("L6") and "cards" in sub and hdr[0] == "Item":
                    row = re.sub(r"\b\w*[A-Za-z_-]\w*\d\w*\b", " ", " ".join(cells[1:]))
                    if re.search(r"\d", row) and not re.search(r"\[(L|C|X|A)\b|PMID|C-\d{3}|recalled, unretrieved", row):
                        errs.append(f"{p.relative_to(ROOT)}:{i}: numbers without tier or PMID in row {cells[0][:40]!r}")


def manifest_status():
    out = {}
    for m in LAY.glob("*/manifest.json"):
        for s in json.loads(m.read_text())["slots"]:
            out[s["id"]] = s["status"]
    return out


def check_headers(errs):
    st = manifest_status()
    for p in LAY.rglob("cards/*.md"):
        t = p.read_text()
        m = re.search(r"Status target: (EMPTY|DESIGNED|PRIOR)", t)
        layer = p.parent.parent.name
        tag = {"L2_cancer_organ_models": "l2", "L4_diagnostics_biomarkers": "l4", "L5_risk_estimation": "l5_risk", "L6_prevention_early_detection": "l6"}.get(layer)
        if not (m and tag):
            continue
        sid = f"{tag}_{p.stem}"
        if sid in st and RANK[st[sid]] > RANK[m.group(1)] and "needs owner decision to lower" not in t and "Manifest status is" not in t and "Repair note r1" not in t:
            errs.append(f"{p.relative_to(ROOT)}: header says {m.group(1)} but manifest {sid} is {st[sid]}; add the explicit status note or set the header")


def selftest():
    bad = ["You should take aspirin daily, not skipping.", "vous devez prendre ce médicament, pas de doute", "Women over 50 should be screened",
           "Eat more fibre", "The best treatment for you is X", "take 2 g/day", "recommended for high-risk patients", "Take 500 mg"]
    ok_lines = ["It never says you should take aspirin.", "no advice: do not take 100 mg"]
    r1 = all(advice_hits(b) for b in bad if b != "take 2 g/day") and bool(advice_hits("take 2 g/day"))
    r2 = not any(advice_hits(x) for x in ok_lines)
    print("SELFTEST", "PASS" if r1 and r2 else "FAIL", r1, r2)
    return r1 and r2


def main():
    errs = []
    check_advice(errs)
    check_tables(errs)
    check_headers(errs)
    for e in errs:
        print("FAULT", e)
    print("EXTRA LINT:", "CLEAN" if not errs else f"{len(errs)} findings")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
