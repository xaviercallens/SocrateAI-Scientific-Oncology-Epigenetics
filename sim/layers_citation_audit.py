#!/usr/bin/env python3
"""Mechanical audit of every PMID cited under layers/ (manifests and markdown) against the NCBI E-utilities esummary API.

    python3 -P sim/layers_citation_audit.py --selftest     # offline: parsing only
    python3 -P sim/layers_citation_audit.py --fetch        # network: writes layers/CITATIONS.psv (pmid|exists|year|journal|retracted|pubtypes|title|n_files)
    python3 -P sim/layers_citation_audit.py                # offline report from the registry: PMIDs cited but absent from it, not found, retracted
Existence, year, journal, title and retraction flag only. It does NOT check that the abstract supports the claim made in a card: that needs a reader.
No personal or project information is sent: the request holds PMIDs only.
"""
import json, re, sys, time, urllib.request, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAY = ROOT / "layers"
REG = LAY / "CITATIONS.psv"
RUN = re.compile(r"PMIDs?[:\s]*\s*(\d{6,8}(?:\s*(?:,|;|and|/)\s*\d{7,8})*)", re.I)


def pmids_in(text):
    out = set()
    for m in RUN.finditer(text):
        out.update(re.findall(r"\d{6,8}", m.group(1)))
    return out


def collect():
    where = {}
    for p in list(LAY.rglob("*.md")) + list(LAY.rglob("manifest.json")) + list(LAY.rglob("*.psv")):
        if p.name == "CITATIONS.psv" or "fixtures" in p.parts:
            continue
        for x in pmids_in(p.read_text(errors="replace")):
            where.setdefault(x, set()).add(str(p.relative_to(ROOT)))
    return where


def slot_pmids():
    out = {}
    for m in LAY.glob("*/manifest.json"):
        for s in json.loads(m.read_text())["slots"]:
            out[s["id"]] = sorted({x for e in s["evidence"] for x in pmids_in(e)})
    return out


def registry():
    if not REG.exists():
        return {}
    rows = [l.split("|") for l in REG.read_text().splitlines()[1:] if l.strip()]
    return {r[0]: dict(exists=r[1], year=r[2], journal=r[3], retracted=r[4], pubtypes=r[5], title=r[6]) for r in rows}


def fetch(ids):
    out = {}
    ids = sorted(ids, key=int)
    for i in range(0, len(ids), 150):
        chunk = ids[i:i + 150]
        data = urllib.parse.urlencode({"db": "pubmed", "retmode": "json", "id": ",".join(chunk)}).encode()
        for attempt in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi", data=data, headers={"User-Agent": "citation-audit-script"}), timeout=60) as r:
                    res = json.loads(r.read().decode())["result"]
                break
            except Exception as e:
                time.sleep(3 * (attempt + 1))
                res = None
        if res is None:
            raise SystemExit(f"BLOCKED: esummary failed for chunk starting {chunk[0]}")
        for x in chunk:
            d = res.get(x)
            if not d or "error" in d:
                out[x] = dict(exists="no", year="", journal="", retracted="", pubtypes="", title="")
            else:
                pt = d.get("pubtype", [])
                out[x] = dict(exists="yes", year=(d.get("pubdate", "") or "")[:4], journal=d.get("source", ""), retracted="yes" if any("Retract" in t for t in pt) else "no",
                              pubtypes=";".join(pt), title=(d.get("title", "") or "").replace("|", "/").replace("\n", " "))
        time.sleep(0.5)
    return out


def selftest():
    ok = [pmids_in("[L] PMID:27128740, 28323979 (abstract only)") == {"27128740", "28323979"},
          pmids_in("PMID 123456 and 7654321; see 2020") == {"123456", "7654321"},
          pmids_in("no identifier 12345678 here") == set(),
          pmids_in('"PMID:35316225"') == {"35316225"},
          pmids_in("PMIDs: 11111111; 22222222 / 33333333") == {"11111111", "22222222", "33333333"}]
    print("selftest:", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    where = collect()
    if "--fetch" in sys.argv:
        got = fetch(where)
        lines = ["pmid|exists|year|journal|retracted|pubtypes|title|n_files"]
        for x in sorted(got, key=int):
            g = got[x]
            lines.append("|".join([x, g["exists"], g["year"], g["journal"].replace("|", "/"), g["retracted"], g["pubtypes"].replace("|", "/"), g["title"], str(len(where[x]))]))
        REG.write_text("\n".join(lines) + "\n")
    reg = registry()
    missing = sorted(set(where) - set(reg), key=int)
    notfound = sorted((x for x in where if reg.get(x, {}).get("exists") == "no"), key=int)
    retr = sorted((x for x in where if reg.get(x, {}).get("retracted") == "yes"), key=int)
    print(f"PMIDs cited under layers/: {len(where)}; in registry: {len(set(where) & set(reg))}; not in registry: {len(missing)}; not found at PubMed: {len(notfound)}; retracted: {len(retr)}")
    for x in notfound:
        print("NOT FOUND", x, sorted(where[x])[:3])
    for x in retr:
        print("RETRACTED", x, reg[x]["title"][:80], sorted(where[x])[:3])
    for x in missing[:20]:
        print("NOT IN REGISTRY", x, sorted(where[x])[:2])
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
