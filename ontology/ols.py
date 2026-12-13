"""Look up and check ontology identifiers against the EBI OLS4 service and NCBI Gene (read-only HTTP GET).

    python3 -I ontology/ols.py search "neoplasm" mondo          # candidate CURIEs with labels
    python3 -I ontology/ols.py check ontology/data/concepts.psv,results/ext_ontology_codes.psv  # (comma list) writes ontology/data/curie_check.psv and isa_ols4.psv
Nothing here is cited from memory: a CURIE is "verified" only when the service returns it, not obsolete.
Standard library only.
"""
import csv, json, pathlib, sys, time, urllib.parse, urllib.request

OLS = "https://www.ebi.ac.uk/ols4/api"
HERE = pathlib.Path(__file__).resolve().parent
UA = {"User-Agent": "oncograph-ols-check/1.0", "Accept": "application/json"}


def get(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.loads(r.read().decode())
        except Exception:
            if i == tries - 1:
                return None
            time.sleep(2 * (i + 1))


def term(curie):
    d = get(f"{OLS}/terms?obo_id={urllib.parse.quote(curie)}")
    ts = ((d or {}).get("_embedded") or {}).get("terms") or []
    ts = [t for t in ts if t.get("is_defining_ontology")] or ts
    return ts[0] if ts else None


def parents(t):
    link = (t.get("_links") or {}).get("parents", {}).get("href")
    d = get(link) if link else None
    out = []
    for p in ((d or {}).get("_embedded") or {}).get("terms") or []:
        if p.get("obo_id"):
            out.append((p["obo_id"], p.get("label") or ""))
    return out


def ncbi_gene(gid):
    d = get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id={gid}&retmode=json")
    r = ((d or {}).get("result") or {}).get(str(gid))
    return (r["name"], r.get("description", "")) if r and "name" in r else None


def search(q, onto, rows=5):
    d = get(f"{OLS}/search?q={urllib.parse.quote(q)}&ontology={onto}&rows={rows}&queryFields=label,synonym")
    for x in ((d or {}).get("response") or {}).get("docs") or []:
        print(f"{x.get('obo_id')}\t{x.get('label')}\t{'OBSOLETE' if x.get('is_obsolete') else ''}")


def check(path):
    rows = []
    for pth in path.split(","):
        lines = [l for l in open(pth, encoding="utf-8") if l.strip() and not l.startswith("#")]
        rows += list(csv.DictReader(lines, delimiter="|"))
    chk, isa = [], []
    for r in rows:
        c = (r.get("curie") or "").strip()
        if not c:
            continue
        if c.startswith("NCBIGene:"):
            g = ncbi_gene(c.split(":")[1])
            chk.append((c, "yes" if g else "no", g[0] if g else "", "no", "ncbi:esummary"))
            continue
        t = term(c)
        if not t:
            chk.append((c, "no", "", "", "ols4"))
            continue
        chk.append((c, "yes", t.get("label") or "", "yes" if t.get("is_obsolete") else "no", "ols4"))
        for pid, pl in parents(t):
            isa.append((c, pid, pl))
    with open(HERE / "data/curie_check.psv", "w", encoding="utf-8") as f:
        f.write("# Mechanical existence and obsolescence check of ontology/data/concepts.psv (OLS4, NCBI Gene).\n")
        f.write("curie|exists|label_from_service|obsolete|source\n")
        for x in chk:
            f.write("|".join(x) + "\n")
    with open(HERE / "data/isa_ols4.psv", "w", encoding="utf-8") as f:
        f.write("# Direct is_a parents returned by OLS4 for the checked CURIEs (child|parent|parent_label).\n")
        f.write("child|parent|parent_label\n")
        for x in isa:
            f.write("|".join(x) + "\n")
    bad = [x[0] for x in chk if x[1] != "yes" or x[3] == "yes"]
    print(f"checked {len(chk)} CURIEs, {len(isa)} is_a edges; not verified or obsolete: {bad}")


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "search":
        search(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 3 and sys.argv[1] == "check":
        check(sys.argv[2])
    else:
        print(__doc__)
