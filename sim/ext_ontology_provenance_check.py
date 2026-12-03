#!/usr/bin/env python3
"""Offline validator for ontology retrieval logs and parallel-session provenance tables (.psv).

Pure Python standard library (zero external dependencies), matching the repository's
mechanical-gate discipline (MANIFESTO.md commitment #3: positive + negative controls).

Usage:
    python3 -P sim/ext_ontology_provenance_check.py --selftest
    python3 -P sim/ext_ontology_provenance_check.py <file1.psv> [file2.psv ...]

Supported PSV schemas (auto-detected from the non-comment header row):
  1. Ontology retrieval log (11 columns):
     curie|ontology|label|exists|obsolete|replaced_by|access_path|retrieved_date|tier|target_slot_or_file|claim_scope
  2. External data provenance table (10 columns, Parallel Protocol Rule 4):
     item_id|source|table_or_figure|row_or_locator|access_path|retrieved_date|from_figure|tier|main_commit_sha|notes

Research infrastructure only. Never modifies ledger, manifests, or slot statuses.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ONTOLOGY_COLS = [
    "curie",
    "ontology",
    "label",
    "exists",
    "obsolete",
    "replaced_by",
    "access_path",
    "retrieved_date",
    "tier",
    "target_slot_or_file",
    "claim_scope",
]

PROVENANCE_COLS = [
    "item_id",
    "source",
    "table_or_figure",
    "row_or_locator",
    "access_path",
    "retrieved_date",
    "from_figure",
    "tier",
    "main_commit_sha",
    "notes",
]

CURIE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_.-]*:[A-Za-z0-9_.-]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHA_RE = re.compile(r"^[0-9a-f]{7,40}$")
TIERS = {"A", "C", "L", "X"}
YES_NO = {"yes", "no"}
MEMORY_WORDS = re.compile(r"\b(memory|recalled|unretrieved|guessed|from memory)\b", re.I)

# Mirror core policy lint from layers/core/validate.py (research infrastructure only)
ADVICE_PATTERNS = [
    r"\byou should (take|stop|start|eat|avoid|use)\b",
    r"\bwe recommend (that )?(you|patients|people)\b",
    r"\bthe (best|right) treatment for you\b",
    r"\bcures? (cancer|tumou?rs?)\b",
    r"\btake \d+ ?(mg|g|iu|ui)\b",
    r"\bvous devez (prendre|arr[êe]ter|manger|[ée]viter)\b",
    r"\bnous recommandons (aux|à) (patients|personnes)\b",
]
NEG_RE = re.compile(
    r"\b(no|not|never|without|aucun|aucune|jamais|rejects?|forbids?|forbidden|interdit)\b|\bne \w+ pas\b",
    re.I,
)


def _advice_hits(text: str) -> list[str]:
    hits: list[str] = []
    for pat in ADVICE_PATTERNS:
        for m in re.finditer(pat, text, re.I):
            window = text[max(0, m.start() - 40) : m.start()]
            if not NEG_RE.search(window):
                hits.append(pat)
    return hits


def validate_psv_text(text: str, label: str = "<memory>") -> tuple[str, list[str]]:
    """Validate an ontology retrieval or provenance PSV string. Returns (kind, errors)."""
    errors: list[str] = []
    lines = text.splitlines()
    header_idx: int | None = None
    header_cols: list[str] = []

    for idx, raw in enumerate(lines, 1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        header_idx = idx
        header_cols = [c.strip() for c in stripped.split("|")]
        break

    if header_idx is None:
        return "unknown", [f"{label}: empty PSV (no header row found)"]

    if header_cols == ONTOLOGY_COLS:
        kind = "ontology_retrieval"
    elif header_cols == PROVENANCE_COLS:
        kind = "external_provenance"
    else:
        return "unknown", [
            f"{label}:{header_idx}: unrecognised header {header_cols}; "
            f"expected ONTOLOGY_COLS ({len(ONTOLOGY_COLS)}) or PROVENANCE_COLS ({len(PROVENANCE_COLS)})"
        ]

    data_rows = 0
    seen_keys: set[tuple[str, ...]] = set()

    for idx, raw in enumerate(lines[header_idx:], header_idx + 1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        data_rows += 1
        parts = [c.strip() for c in stripped.split("|")]
        if len(parts) != len(header_cols):
            errors.append(
                f"{label}:{idx}: expected {len(header_cols)} pipe-separated columns, got {len(parts)}"
            )
            continue

        for pat in _advice_hits(stripped):
            errors.append(f"{label}:{idx}: policy advice/dose phrasing matched /{pat}/")

        row = dict(zip(header_cols, parts, strict=True))

        if kind == "ontology_retrieval":
            if not CURIE_RE.match(row["curie"]):
                errors.append(f"{label}:{idx}: invalid CURIE '{row['curie']}'")
            if not row["ontology"]:
                errors.append(f"{label}:{idx}: empty ontology column")
            if not row["label"]:
                errors.append(f"{label}:{idx}: empty label column")
            if row["exists"] not in YES_NO:
                errors.append(f"{label}:{idx}: exists must be yes/no, got '{row['exists']}'")
            if row["obsolete"] not in YES_NO:
                errors.append(f"{label}:{idx}: obsolete must be yes/no, got '{row['obsolete']}'")
            if row["obsolete"] == "yes" and not row["replaced_by"]:
                errors.append(
                    f"{label}:{idx}: obsolete CURIE '{row['curie']}' must fill replaced_by (or 'none_listed')"
                )
            if not row["access_path"]:
                errors.append(f"{label}:{idx}: empty access_path")
            if not DATE_RE.match(row["retrieved_date"]):
                errors.append(
                    f"{label}:{idx}: retrieved_date must be YYYY-MM-DD, got '{row['retrieved_date']}'"
                )
            if row["tier"] not in TIERS:
                errors.append(f"{label}:{idx}: invalid tier '{row['tier']}'")
            if row["exists"] == "no" and row["tier"] != "X":
                errors.append(
                    f"{label}:{idx}: non-existent CURIE '{row['curie']}' cannot carry tier '{row['tier']}' (must be X)"
                )
            if MEMORY_WORDS.search(row["access_path"]) and row["tier"] != "X":
                errors.append(
                    f"{label}:{idx}: memory/unretrieved access_path must carry tier X, got '{row['tier']}'"
                )
            if not row["target_slot_or_file"] or not row["claim_scope"]:
                errors.append(f"{label}:{idx}: target_slot_or_file and claim_scope are required")
            key = (row["curie"].upper(), row["target_slot_or_file"])
            if key in seen_keys:
                errors.append(f"{label}:{idx}: duplicate (curie, target_slot_or_file) {key}")
            seen_keys.add(key)

        elif kind == "external_provenance":
            if not row["item_id"] or not row["source"]:
                errors.append(f"{label}:{idx}: item_id and source are required")
            if not row["table_or_figure"] or not row["row_or_locator"]:
                errors.append(f"{label}:{idx}: table_or_figure and row_or_locator are required (Rule 4)")
            if not row["access_path"]:
                errors.append(f"{label}:{idx}: access_path is required (Rule 4)")
            if not DATE_RE.match(row["retrieved_date"]):
                errors.append(
                    f"{label}:{idx}: retrieved_date must be YYYY-MM-DD, got '{row['retrieved_date']}'"
                )
            if row["from_figure"] not in YES_NO:
                errors.append(f"{label}:{idx}: from_figure must be yes/no, got '{row['from_figure']}'")
            if row["tier"] not in TIERS:
                errors.append(f"{label}:{idx}: invalid tier '{row['tier']}'")
            if MEMORY_WORDS.search(row["access_path"]) and row["tier"] != "X":
                errors.append(
                    f"{label}:{idx}: memory-cited entry cannot carry tier '{row['tier']}' (Rule 4: must be X)"
                )
            if not SHA_RE.match(row["main_commit_sha"]):
                errors.append(
                    f"{label}:{idx}: main_commit_sha must be a git hex SHA (Rule 2), got '{row['main_commit_sha']}'"
                )
            if row["from_figure"] == "yes" and "figure" not in (row["table_or_figure"] + " " + row["notes"]).lower():
                errors.append(
                    f"{label}:{idx}: from_figure=yes must explicitly flag figure reading in table_or_figure or notes (Rule 4)"
                )
            key = (row["item_id"],)
            if key in seen_keys:
                errors.append(f"{label}:{idx}: duplicate item_id '{row['item_id']}'")
            seen_keys.add(key)

    if data_rows == 0:
        errors.append(f"{label}: PSV contains zero data rows")

    return kind, errors


def selftest() -> bool:
    """Run positive and negative controls (MANIFESTO.md commitment #3)."""
    checks: list[tuple[str, bool]] = []

    valid_ont = "\n".join(
        [
            "# main_commit_sha: 1d04a3ef33b3f664404a5f8b309065de073ffad8",
            "|".join(ONTOLOGY_COLS),
            "MONDO:0005575|mondo|colorectal cancer|yes|no|none|ols4:get_term|2026-11-29|L|l2_colorectal|identifier existence only",
        ]
    )
    _, errs = validate_psv_text(valid_ont, "pos_ont")
    checks.append(("positive_ontology_psv", len(errs) == 0))

    valid_prov = "\n".join(
        [
            "|".join(PROVENANCE_COLS),
            "A1_demo|PMID:12345678|Table 2|row 3 age 60-69|PMC open access API|2026-11-29|no|L|1d04a3e|aggregate count only",
        ]
    )
    _, errs = validate_psv_text(valid_prov, "pos_prov")
    checks.append(("positive_provenance_psv", len(errs) == 0))

    # Negative controls
    bad_curie = valid_ont.replace("MONDO:0005575", "NOT_A_CURIE")
    _, errs = validate_psv_text(bad_curie, "neg_curie")
    checks.append(("reject_bad_curie", any("invalid CURIE" in e for e in errs)))

    nonexist_tier_l = valid_ont.replace("|yes|no|", "|no|no|")
    _, errs = validate_psv_text(nonexist_tier_l, "neg_nonexist")
    checks.append(("reject_nonexistent_non_X", any("non-existent CURIE" in e for e in errs)))

    obs_no_repl = valid_ont.replace("|yes|no|none|", "|yes|yes||")
    _, errs = validate_psv_text(obs_no_repl, "neg_obsolete")
    checks.append(("reject_obsolete_no_replacement", any("replaced_by" in e for e in errs)))

    mem_tier_l = valid_ont.replace("ols4:get_term", "recalled from memory")
    _, errs = validate_psv_text(mem_tier_l, "neg_memory_ont")
    checks.append(("reject_memory_non_X_ont", any("memory/unretrieved" in e for e in errs)))

    prov_mem = valid_prov.replace("PMC open access API", "from memory")
    _, errs = validate_psv_text(prov_mem, "neg_memory_prov")
    checks.append(("reject_memory_non_X_prov", any("memory-cited" in e for e in errs)))

    prov_bad_sha = valid_prov.replace("1d04a3e", "main")
    _, errs = validate_psv_text(prov_bad_sha, "neg_bad_sha")
    checks.append(("reject_missing_git_sha", any("main_commit_sha" in e for e in errs)))

    prov_fig_unflagged = valid_prov.replace("|no|L|", "|yes|L|")
    _, errs = validate_psv_text(prov_fig_unflagged, "neg_fig")
    checks.append(("reject_unflagged_figure", any("from_figure=yes" in e for e in errs)))

    advice_hit = valid_ont.replace("identifier existence only", "you should take aspirin daily")
    _, errs = validate_psv_text(advice_hit, "neg_advice")
    checks.append(("reject_advice_phrasing", any("advice/dose" in e for e in errs)))

    for name, passed in checks:
        print(f"[{'PASS' if passed else 'FAIL'}] {name}")
    ok = all(p for _, p in checks)
    print("SELFTEST", "OK" if ok else "FAIL")
    return ok


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return 0 if selftest() else 1

    targets = [Path(a) for a in argv if not a.startswith("-")]
    if not targets:
        print("Usage: python3 -P sim/ext_ontology_provenance_check.py [--selftest | <file.psv> ...]")
        return 2

    all_errors: list[str] = []
    for path in targets:
        if not path.exists():
            all_errors.append(f"{path}: file not found")
            continue
        kind, errs = validate_psv_text(path.read_text(encoding="utf-8"), str(path))
        if errs:
            all_errors.extend(errs)
        else:
            print(f"[OK] {path} ({kind})")

    if all_errors:
        for e in all_errors:
            print(f"[ERR] {e}")
        print("VERDICT: REJECTED")
        return 1
    print("VERDICT: ACCEPTED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
