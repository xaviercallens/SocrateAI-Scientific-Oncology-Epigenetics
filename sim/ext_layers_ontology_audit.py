#!/usr/bin/env python3
"""Mechanical audit of biomedical ontology CURIEs against an offline verified registry (OLS4 mirror of layers_citation_audit.py).

Drafted 2026-11-30 by a language model, not reviewed by a human.
Research infrastructure only (layers/POLICY.md). Pure Python standard library.

Usage:
    python3 -P sim/ext_layers_ontology_audit.py --selftest
    python3 -P sim/ext_layers_ontology_audit.py --registry results/ext_ONTOLOGY_CODES.psv <file1> [file2 ...]
    python3 -P sim/ext_layers_ontology_audit.py --fetch --registry results/ext_ONTOLOGY_CODES.psv <file1> [file2 ...]

Verifies CURIE existence, canonical label, and obsolescence status only (analogous to
sim/layers_citation_audit.py for PMIDs). Does NOT validate clinical or biological equivalence.
"""

from __future__ import annotations

import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

OLS_PREFIXES = {
    "MONDO": "mondo",
    "DOID": "doid",
    "NCIT": "ncit",
    "UBERON": "uberon",
    "CL": "cl",
    "GO": "go",
    "HP": "hp",
    "CHEBI": "chebi",
    "SO": "so",
    "ECO": "eco",
    "OBI": "obi",
    "EFO": "efo",
    "DUO": "duo",
    "PATO": "pato",
    "HANCESTRO": "hancestro",
    "ORPHANET": "ordo",
}

CURIE_FIND_RE = re.compile(
    r"\b(" + "|".join(sorted(OLS_PREFIXES.keys())) + r"):([A-Za-z0-9_.-]+)\b",
    re.I,
)
REG_COLS = ["curie", "exists", "ontology", "label", "obsolete", "replaced_by", "source", "n_files"]


def canonical_curie(prefix: str, local_id: str) -> str:
    p_up = prefix.upper()
    if p_up == "ORPHANET":
        return f"Orphanet:{local_id}"
    return f"{p_up}:{local_id}"


def curies_in(text: str) -> set[str]:
    """Extract all OLS-auditable biomedical CURIEs from text (ignoring header comments with URLs)."""
    out: set[str] = set()
    for line in text.splitlines():
        if line.lstrip().startswith("#"):
            continue
        for m in CURIE_FIND_RE.finditer(line):
            out.add(canonical_curie(m.group(1), m.group(2)))
    return out


def load_registry(path: Path) -> dict[str, dict[str, str]]:
    """Read pipe-separated ontology audit registry."""
    if not path.exists():
        return {}
    reg: dict[str, dict[str, str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = [c.strip() for c in s.split("|")]
        if parts == REG_COLS:
            continue
        if len(parts) != len(REG_COLS):
            raise ValueError(f"{path}: malformed registry row ({len(parts)} cols): {s[:80]}")
        row = dict(zip(REG_COLS, parts, strict=True))
        reg[row["curie"].upper()] = row
    return reg


def check_files_against_registry(
    files: list[Path],
    reg: dict[str, dict[str, str]],
    *,
    allow_obsolete_curies: set[str] | None = None,
) -> tuple[dict[str, set[str]], list[str]]:
    """Verify every OLS-auditable CURIE found in files exists and is active in reg."""
    allow_obs = {c.upper() for c in (allow_obsolete_curies or set())}
    where: dict[str, set[str]] = {}
    errors: list[str] = []

    for f in files:
        if not f.exists():
            errors.append(f"{f}: file not found")
            continue
        for curie in curies_in(f.read_text(encoding="utf-8", errors="replace")):
            where.setdefault(curie, set()).add(str(f))

    for curie in sorted(where):
        key = curie.upper()
        entry = reg.get(key)
        if entry is None:
            errors.append(f"{curie}: absent from ontology registry (cited in {sorted(where[curie])})")
            continue
        if entry["exists"] != "yes":
            errors.append(f"{curie}: exists={entry['exists']} in registry (cited in {sorted(where[curie])})")
        if entry["obsolete"] not in {"yes", "no"}:
            errors.append(f"{curie}: invalid obsolete flag '{entry['obsolete']}'")
        elif entry["obsolete"] == "yes" and key not in allow_obs:
            errors.append(
                f"{curie}: OBSOLETE term cited (replaced_by={entry['replaced_by']}; files={sorted(where[curie])})"
            )

    return where, errors


def fetch_ols4_term(curie: str) -> dict[str, str]:
    """Query EMBL-EBI OLS4 API for a single CURIE (rate-limited by caller to <= 4 req/s)."""
    prefix, local_id = curie.split(":", 1)
    ont = OLS_PREFIXES.get(prefix.upper(), prefix.lower())
    url = f"https://www.ebi.ac.uk/ols4/api/ontologies/{ont}/terms?obo_id={urllib.parse.quote(curie)}"
    req = urllib.request.Request(
        url,
        headers={"Accept": "application/json", "User-Agent": "socrateai-ontology-audit/0.1"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        terms = (data.get("_embedded") or {}).get("terms") or []
        if not terms:
            return {
                "curie": curie,
                "exists": "no",
                "ontology": ont,
                "label": "",
                "obsolete": "no",
                "replaced_by": "none",
                "source": "ols4:terms",
            }
        defining = [t for t in terms if t.get("is_defining_ontology")]
        chosen = defining[0] if defining else terms[0]
        repl = chosen.get("term_replaced_by") or "none"
        if isinstance(repl, list):
            repl = ";".join(str(x) for x in repl) or "none"
        return {
            "curie": curie,
            "exists": "yes",
            "ontology": str(chosen.get("ontology_name") or ont).lower(),
            "label": str(chosen.get("label") or "").replace("|", "/"),
            "obsolete": "yes" if chosen.get("is_obsolete") else "no",
            "replaced_by": str(repl).replace("|", "/"),
            "source": "ols4:terms",
        }
    except Exception:
        return {
            "curie": curie,
            "exists": "no",
            "ontology": ont,
            "label": "",
            "obsolete": "no",
            "replaced_by": "none",
            "source": "ols4:error",
        }


def selftest() -> bool:
    """Positive and negative controls (MANIFESTO.md commitment #3)."""
    import tempfile

    checks: list[tuple[str, bool]] = []
    checks.append(("extract_curies", curies_in("# GO:0000001\nMONDO:0005575 and UBERON:0001155") == {"MONDO:0005575", "UBERON:0001155"}))

    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        sample = td / "sample.tsv"
        sample.write_text("l2_colorectal\tMONDO:0005575\tUBERON:0001155\n", encoding="utf-8")

        good_reg = {
            "MONDO:0005575": {"curie": "MONDO:0005575", "exists": "yes", "ontology": "mondo", "label": "colorectal cancer", "obsolete": "no", "replaced_by": "none", "source": "ols4", "n_files": "1"},
            "UBERON:0001155": {"curie": "UBERON:0001155", "exists": "yes", "ontology": "uberon", "label": "colon", "obsolete": "no", "replaced_by": "none", "source": "ols4", "n_files": "1"},
        }
        _, errs = check_files_against_registry([sample], good_reg)
        checks.append(("positive_valid_registry", len(errs) == 0))

        # Negative 1: missing CURIE from registry
        reg_missing = {"MONDO:0005575": good_reg["MONDO:0005575"]}
        _, errs = check_files_against_registry([sample], reg_missing)
        checks.append(("reject_unknown_curie", any("absent from ontology registry" in e for e in errs)))

        # Negative 2: exists=no
        reg_no = {**good_reg, "MONDO:0005575": {**good_reg["MONDO:0005575"], "exists": "no"}}
        _, errs = check_files_against_registry([sample], reg_no)
        checks.append(("reject_nonexistent_curie", any("exists=no" in e for e in errs)))

        # Negative 3: obsolete=yes rejected
        reg_obs = {**good_reg, "MONDO:0005575": {**good_reg["MONDO:0005575"], "obsolete": "yes", "replaced_by": "MONDO:9999999"}}
        _, errs = check_files_against_registry([sample], reg_obs)
        checks.append(("reject_obsolete_curie", any("OBSOLETE" in e for e in errs)))

        # Negative 4: invalid obsolete flag
        reg_bad = {**good_reg, "MONDO:0005575": {**good_reg["MONDO:0005575"], "obsolete": "maybe"}}
        _, errs = check_files_against_registry([sample], reg_bad)
        checks.append(("reject_bad_obsolete_flag", any("invalid obsolete flag" in e for e in errs)))

        # Negative 5: malformed registry row raises ValueError
        bad_reg_file = td / "bad.psv"
        bad_reg_file.write_text("|".join(REG_COLS) + "\nONLY|THREE|COLS\n", encoding="utf-8")
        try:
            load_registry(bad_reg_file)
            checks.append(("reject_malformed_registry", False))
        except ValueError:
            checks.append(("reject_malformed_registry", True))

    for name, ok in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}")
    passed = all(ok for _, ok in checks)
    print("SELFTEST", "OK" if passed else "FAIL")
    return passed


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return 0 if selftest() else 1

    fetch_mode = "--fetch" in argv
    reg_path = Path("results/ext_ONTOLOGY_CODES.psv")
    files: list[Path] = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--registry" and i + 1 < len(argv):
            reg_path = Path(argv[i + 1])
            i += 2
        elif arg == "--fetch":
            i += 1
        elif not arg.startswith("-"):
            files.append(Path(arg))
            i += 1
        else:
            i += 1

    if not files:
        print("Usage: python3 -P sim/ext_layers_ontology_audit.py [--selftest | [--fetch] [--registry FILE] <target_files...>]")
        return 2

    if fetch_mode:
        where: dict[str, set[str]] = {}
        for f in files:
            for c in curies_in(f.read_text(encoding="utf-8", errors="replace")):
                where.setdefault(c, set()).add(str(f))
        rows = []
        for curie in sorted(where):
            info = fetch_ols4_term(curie)
            info["n_files"] = str(len(where[curie]))
            rows.append(info)
            time.sleep(0.28)
        header = [
            "# Generated by sim/ext_layers_ontology_audit.py --fetch (EMBL-EBI OLS4 API, <= 4 req/s)",
            "# Identifier existence, canonical label, and obsolescence only.",
            "|".join(REG_COLS),
        ]
        body = ["|".join(r[c] for c in REG_COLS) for r in rows]
        reg_path.parent.mkdir(parents=True, exist_ok=True)
        reg_path.write_text("\n".join(header + body) + "\n", encoding="utf-8")
        print(f"Wrote {len(rows)} audited CURIEs to {reg_path}")
        return 0

    reg = load_registry(reg_path)
    where, errors = check_files_against_registry(files, reg)
    print(f"Audited {len(where)} unique OLS4 CURIEs across {len(files)} file(s) against {reg_path}")
    if errors:
        for e in errors:
            print(f"[ERR] {e}")
        print("VERDICT: REJECTED")
        return 1
    print("VERDICT: ACCEPTED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
