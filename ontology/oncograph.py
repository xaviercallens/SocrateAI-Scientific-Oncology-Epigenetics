#!/usr/bin/env python3
"""OncoGraph: one graph for oncology concepts, cohorts, populations, our claims and results from the literature.

    python3 -I ontology/oncograph.py selftest              # tests on a tiny inline graph (no network, no Neo4j)
    python3 -I ontology/oncograph.py validate              # structure and identifier checks on the real data
    python3 -I ontology/oncograph.py leak-check            # leakage and independence rules R1-R3
    python3 -I ontology/oncograph.py rollup MONDO:0005494  # evidence at a concept, below it and above it
    python3 -I ontology/oncograph.py export-neo4j OUTDIR   # CSV files + load.cypher for Neo4j (Community Edition is enough)

Standard library only. The in-memory graph answers the same questions as ontology/neo4j/queries.cypher, so the rules can be
checked without a database. Research infrastructure: no clinical use. Drafted 2026-12-09 by a language model, not human-reviewed.
"""
import csv, pathlib, sys
from collections import defaultdict

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
DATA = HERE / "data"
KIND_BY_PREFIX = {"MONDO": "Disease", "DOID": "Disease", "UBERON": "Tissue", "CL": "CellType", "CLO": "CellType", "SO": "Variant",
                  "GO": "Process", "CHEBI": "Drug", "NCIT": "Concept", "HP": "Meta", "ECO": "Meta", "DUO": "Meta", "OBI": "Assay",
                  "NCBIGene": "Gene"}
DIRECTIONS = {"positive", "null", "not_testable", "superseded", "registered_not_run", "fail", "closed"}
OVERLAP_BAD = {"identical", "partial"}


def read_psv(path):
    p = pathlib.Path(path)
    if not p.exists():
        return []
    lines = [l.rstrip("\n") for l in open(p, encoding="utf-8") if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="|"))


class Graph:
    def __init__(self):
        self.nodes = {}                 # id -> {"labels": set, "label": str, "kind": str, **props}
        self.edges = []                 # (src, rel, dst, props)
        self.errors, self.warnings = [], []

    # ---- building
    def node(self, nid, labels, label="", kind="", **props):
        n = self.nodes.setdefault(nid, {"labels": set(), "label": label, "kind": kind})
        n["labels"] |= set(labels if isinstance(labels, (list, set, tuple)) else [labels])
        if label and not n["label"]:
            n["label"] = label
        if kind and not n["kind"]:
            n["kind"] = kind
        n.update({k: v for k, v in props.items() if v not in (None, "")})
        return n

    def edge(self, src, rel, dst, **props):
        self.edges.append((src, rel, dst, props))

    def out(self, src, rel):
        return [(d, p) for s, r, d, p in self.edges if s == src and r == rel]

    def inn(self, dst, rel):
        return [(s, p) for s, r, d, p in self.edges if d == dst and r == rel]

    # ---- hierarchy (IS_A and INSTANCE_OF are both "is a")
    def parents(self, nid):
        return {d for rel in ("IS_A", "INSTANCE_OF") for d, _ in self.out(nid, rel)}

    def children(self, nid):
        return {s for rel in ("IS_A", "INSTANCE_OF") for s, _ in self.inn(nid, rel)}

    def ancestors(self, nid):
        seen, todo = set(), [nid]
        while todo:
            for p in self.parents(todo.pop()):
                if p not in seen:
                    seen.add(p)
                    todo.append(p)
        return seen

    def descendants(self, nid):
        seen, todo = set(), [nid]
        while todo:
            for c in self.children(todo.pop()):
                if c not in seen:
                    seen.add(c)
                    todo.append(c)
        return seen

    # ---- populations and overlaps
    def populations_of_claim(self, cid):
        pops = set()
        for coh, _ in self.out(cid, "USES"):
            pops |= {p for p, _ in self.out(coh, "DRAWN_FROM")}
            if not self.out(coh, "DRAWN_FROM"):
                pops.add("?" + coh)           # cohort without a known population: independence cannot be certified
        return pops

    def overlap(self, a, b):
        if a == b:
            return "identical"
        if a.startswith("?") or b.startswith("?"):
            return "unknown"
        for s, r, d, p in self.edges:
            if r == "OVERLAPS" and {s, d} == {a, b}:
                return p.get("status", "unknown")
        return "unknown_pair"

    def roles(self, cid):
        out = defaultdict(set)
        for coh, p in self.out(cid, "USES"):
            out[p.get("role", "")].add(coh)
        return out

    # ---- validation
    def validate(self):
        err = self.errors
        for s, r, d, _ in self.edges:
            for x in (s, d):
                if x not in self.nodes:
                    err.append(f"edge {s} -{r}-> {d}: unknown node {x}")
        for nid in self.nodes:                      # IS_A must be acyclic
            if nid in self.ancestors(nid):
                err.append(f"cycle in IS_A at {nid}")
        for nid, n in self.nodes.items():
            if "Claim" in n["labels"]:
                if n.get("direction") not in DIRECTIONS:
                    err.append(f"{nid}: direction {n.get('direction')!r} not in {sorted(DIRECTIONS)}")
                if not self.out(nid, "ABOUT"):
                    err.append(f"{nid}: claim about no concept")
            if "Cohort" in n["labels"] and not self.out(nid, "DRAWN_FROM"):
                self.warnings.append(f"cohort {nid}: no population; independence cannot be certified")
        return not err

    # ---- leakage and independence
    def leak_check(self):
        """R1 independent replication, R2 train/test, R3 shared evaluation sample. Returns list of (level, rule, text)."""
        out = []
        for s, r, d, _ in self.edges:
            if r in ("REPLICATES", "ATTEMPTS_REPLICATION"):
                ps, pd = self.populations_of_claim(s), self.populations_of_claim(d)
                for a in sorted(ps):
                    for b in sorted(pd):
                        st = self.overlap(a, b)
                        if st in OVERLAP_BAD:
                            out.append(("ERROR", "R1", f"{s} {r} {d}: populations {a} and {b} are {st}; not an independent replication"))
                        elif st in ("unknown", "unknown_pair"):
                            out.append(("WARN", "R1", f"{s} {r} {d}: overlap of {a} and {b} unknown; independence not certified"))
        for cid, n in self.nodes.items():
            if "Claim" not in n["labels"]:
                continue
            ro = self.roles(cid)
            for tr in ro.get("train", set()):
                for te in ro.get("test", set()):
                    pa = {p for p, _ in self.out(tr, "DRAWN_FROM")}
                    pb = {p for p, _ in self.out(te, "DRAWN_FROM")}
                    if pa & pb:
                        out.append(("INFO", "R2", f"{cid}: train {tr} and test {te} share {sorted(pa & pb)}: internal hold-out, not external validation"))
                    elif not pa or not pb:
                        out.append(("WARN", "R2", f"{cid}: train/test population unknown"))
        groups = defaultdict(list)                  # R3: same concept, same direction, same evaluation population
        for cid, n in self.nodes.items():
            if "Claim" in n["labels"] and n.get("direction") in ("null", "positive"):
                ev = frozenset(p for r_, cohs in self.roles(cid).items() if r_ == "evaluation" for c in cohs for p, _ in self.out(c, "DRAWN_FROM"))
                for conc, _ in self.out(cid, "ABOUT"):
                    if ev:
                        groups[(conc, n["direction"], ev)].append(cid)
        for (conc, direction, ev), ids in groups.items():
            if len(ids) > 1:
                out.append(("INFO", "R3", f"{len(ids)} {direction} claims on {conc} share the evaluation sample {sorted(ev)}: count as one result ({', '.join(sorted(ids))})"))
        return out

    # ---- roll-up: specialise and generalise
    def evidence_at(self, concept):
        items = []
        for src, _ in self.inn(concept, "ABOUT"):
            n = self.nodes[src]
            items.append((src, "own" if "Claim" in n["labels"] else "cohort" if "Cohort" in n["labels"] else "external", n.get("direction", "")))
        return items

    def rollup(self, concept):
        below = {c: self.evidence_at(c) for c in {concept} | self.descendants(concept)}
        above = {c: self.evidence_at(c) for c in self.ancestors(concept)}
        support = {c: [i for i in ev if i[2] in ("positive", "supports")] for c, ev in below.items()}
        independent_children = [c for c in self.children(concept) if any(support.get(x) for x in ({c} | self.descendants(c)))]
        return {"concept": concept, "at_or_below": below, "inherited_from_above": above,
                "children_with_support": sorted(independent_children),
                "generalisation": "supported by %d distinct child concepts" % len(independent_children)
                                  if len(independent_children) >= 2 else "NOT supported: fewer than 2 child concepts have supporting evidence"}


# ---------------------------------------------------------------------------------------------- loading
def load(data=DATA, root=ROOT):
    g = Graph()
    for r in read_psv(root / "results/ext_ontology_codes.psv"):          # verified registry of the layers
        c = r["curie"]
        g.node(c, {"Entity", "Concept", KIND_BY_PREFIX.get(c.split(":")[0], "Concept")}, r.get("label", ""), KIND_BY_PREFIX.get(c.split(":")[0], "Concept"), curie=c, verified="ols4")
    for r in read_psv(data / "concepts.psv"):
        kind = r["kind"] or "Concept"
        g.node(r["id"], {"Entity", "Concept", kind}, r["label"], kind, curie=r.get("curie", ""), note=r.get("note", ""))
    chk = {r["curie"]: r for r in read_psv(data / "curie_check.psv")}
    for nid, n in g.nodes.items():
        c = n.get("curie")
        if c:
            n["verified"] = "yes" if chk.get(c, {}).get("exists") == "yes" and chk[c].get("obsolete") == "no" else n.get("verified", "no")
    for r in read_psv(data / "isa_ols4.psv"):
        for x, lab in ((r["child"], ""), (r["parent"], r["parent_label"])):
            if x not in g.nodes:
                g.node(x, {"Entity", "Concept"}, lab, KIND_BY_PREFIX.get(x.split(":")[0], "Concept"), curie=x, external_only="yes")
        g.edge(r["child"], "IS_A", r["parent"], source="ols4")
    for r in read_psv(root / "results/ext_l2_cancers_crosswalk.psv"):     # slots of the L2 layer and their mappings
        s, p, o = r["subject_id"], r["predicate_id"], r["object_id"]
        if s.startswith("socrateai:"):
            g.node(s, {"Entity", "ProgramSlot"}, r["subject_label"], "ProgramSlot")
        if o not in g.nodes:
            g.node(o, {"Entity", "Concept"}, r.get("object_label", ""), KIND_BY_PREFIX.get(o.split(":")[0], "Xref"), curie=o)
        if s in g.nodes:
            g.edge(s, "LOCATED_IN" if p == "ro:located_in" else "MAPS_TO", o, predicate=p)
    for r in read_psv(data / "populations.psv"):
        g.node(r["pop_id"], {"Entity", "Population"}, r["label"], "Population", note=r["note"])
    for r in read_psv(data / "overlaps.psv"):
        g.edge(r["pop_a"], "OVERLAPS", r["pop_b"], status=r["status"], note=r["note"])
    for r in read_psv(data / "cohorts.psv"):
        g.node(r["cohort_id"], {"Entity", "Cohort"}, r["label"], "Cohort", accession=r["accession"], n_patients=r["n_patients"], n_samples=r["n_samples"], assay=r["assay"], note=r["note"])
        g.edge(r["cohort_id"], "DRAWN_FROM", r["population"])
        if r["disease"]:
            g.edge(r["cohort_id"], "ABOUT", r["disease"])
    for r in read_psv(root / "layers/intake/COHORTS.psv"):                # programme registry: each study draws on its own population
        cid = r.get("id")
        if cid:
            pid = "pop_" + cid
            g.node(pid, {"Entity", "Population"}, r.get("population", "")[:120], "Population", note="own study population (layers/intake/COHORTS.psv, recalled, tier X); overlaps with other populations not recorded")
            g.node(cid, {"Entity", "Cohort"}, r.get("name", ""), "Cohort", source="layers/intake/COHORTS.psv", note=r.get("design", ""))
            g.edge(cid, "DRAWN_FROM", pid)
    for r in read_psv(data / "claims.psv"):
        g.node(r["claim_id"], {"Entity", "Claim"}, r["statement"][:90], "Claim", package=r["package"], direction=r["direction"], metric=r["metric"], tier=r["tier"], statement=r["statement"])
        for c in filter(None, r["concepts"].split(";")):
            g.edge(r["claim_id"], "ABOUT", c)
        for cr in filter(None, r["cohort_roles"].split(";")):
            coh, role = cr.split(":")
            g.edge(r["claim_id"], "USES", coh, role=role)
    for r in read_psv(data / "links.psv"):
        g.edge(r["src"], r["rel"], r["dst"], note=r["note"])
    for r in read_psv(data / "external_results.psv"):
        g.node(r["result_id"], {"Entity", "ExternalResult"}, r["title"][:90], "ExternalResult", pmid=r["pmid"], doi=r["doi"], year=r["year"], journal=r["journal"], design=r["design"],
               direction=r["direction"], statement=r["statement"], limits=r["limits"], tier=r["tier"], verified=r["verified"])
        for c in filter(None, r["concepts"].split(";")):
            g.edge(r["result_id"], "ABOUT", c)
    g.edge("c_mskmet_train", "DERIVED_FROM", "ext:nguyen2022") if "c_mskmet_train" in g.nodes else None
    g.edge("c_mskmet_test", "DERIVED_FROM", "ext:nguyen2022") if "c_mskmet_test" in g.nodes else None
    g.edge("c_k562_bank", "DERIVED_FROM", "ext:replogle2022") if "c_k562_bank" in g.nodes else None
    for r in read_psv(data / "edges.psv"):
        g.edge(r["src"], r["rel"], r["dst"], status=r["status"], provenance=r["provenance"])
    return g


# ---------------------------------------------------------------------------------------------- export
def export_neo4j(g, outdir):
    out = pathlib.Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    cols = ["id", "label", "kind", "curie", "verified", "direction", "statement", "package", "tier", "pmid", "doi", "year", "design", "limits", "accession", "n_patients", "n_samples", "assay", "note"]
    by_label = defaultdict(list)
    for nid, n in g.nodes.items():
        main = next((l for l in ("Claim", "ExternalResult", "Cohort", "Population", "ProgramSlot") if l in n["labels"]), "Concept")
        by_label[main].append(nid)
    cy = ["// Generated by ontology/oncograph.py export-neo4j. Neo4j Community Edition (GPLv3) is enough; no APOC needed.",
          "// Copy the CSV files into the import directory, then run this file with cypher-shell.",
          "CREATE CONSTRAINT entity_id IF NOT EXISTS FOR (n:Entity) REQUIRE n.id IS UNIQUE;"]
    for lab, ids in sorted(by_label.items()):
        with open(out / f"nodes_{lab}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(cols)
            for nid in ids:
                n = g.nodes[nid]
                w.writerow([nid if c == "id" else n.get(c, "") for c in cols])
        extra = sorted(l for i in ids for l in g.nodes[i]["labels"] if l not in ("Entity", lab))
        kinds = sorted({g.nodes[i]["kind"] for i in ids if g.nodes[i]["kind"]})
        cy.append(f"LOAD CSV WITH HEADERS FROM 'file:///nodes_{lab}.csv' AS row MERGE (n:Entity {{id: row.id}}) SET n:{lab}, n.label=row.label, n.kind=row.kind, n.curie=row.curie, n.verified=row.verified, n.direction=row.direction, n.statement=row.statement, n.package=row.package, n.tier=row.tier, n.pmid=row.pmid, n.doi=row.doi, n.year=row.year, n.design=row.design, n.limits=row.limits, n.accession=row.accession, n.note=row.note;")
        _ = (extra, kinds)
    by_rel = defaultdict(list)
    for s, r, d, p in g.edges:
        by_rel[r].append((s, d, p))
    for rel, rows in sorted(by_rel.items()):
        keys = sorted({k for _, _, p in rows for k in p})
        with open(out / f"rels_{rel}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["src", "dst"] + keys)
            for s, d, p in rows:
                w.writerow([s, d] + [p.get(k, "") for k in keys])
        sets = ", ".join(f"r.{k}=row.{k}" for k in keys)
        cy.append(f"LOAD CSV WITH HEADERS FROM 'file:///rels_{rel}.csv' AS row MATCH (a:Entity {{id: row.src}}), (b:Entity {{id: row.dst}}) MERGE (a)-[r:{rel}]->(b)" + (f" SET {sets};" if sets else ";"))
    (out / "load.cypher").write_text("\n".join(cy) + "\n", encoding="utf-8")
    return {lab: len(ids) for lab, ids in by_label.items()}, {r: len(v) for r, v in by_rel.items()}


# ---------------------------------------------------------------------------------------------- self-test
def selftest():
    g = Graph()
    for n, lab in (("D", "disease"), ("C", "cancer"), ("B", "breast cancer"), ("L", "lung cancer"), ("T", "TNBC")):
        g.node(n, {"Entity", "Concept"}, lab, "Disease")
    g.edge("C", "IS_A", "D"); g.edge("B", "IS_A", "C"); g.edge("L", "IS_A", "C"); g.edge("T", "IS_A", "B")
    for p in ("P1", "P2", "P3"):
        g.node(p, {"Entity", "Population"}, p, "Population")
    g.edge("P1", "OVERLAPS", "P2", status="partial"); g.edge("P2", "OVERLAPS", "P3", status="none_known"); g.edge("P1", "OVERLAPS", "P3", status="none_known")
    for c, p in (("c1", "P1"), ("c1b", "P1"), ("c2", "P2"), ("c3", "P3")):
        g.node(c, {"Entity", "Cohort"}, c, "Cohort"); g.edge(c, "DRAWN_FROM", p)
    g.node("cx", {"Entity", "Cohort"}, "no population", "Cohort")
    def claim(i, coh_roles, conc, direction):
        g.node(i, {"Entity", "Claim"}, i, "Claim", direction=direction)
        for c, r in coh_roles:
            g.edge(i, "USES", c, role=r)
        g.edge(i, "ABOUT", conc)
    g.node("P4", {"Entity", "Population"}, "P4", "Population"); g.node("c4", {"Entity", "Cohort"}, "c4", "Cohort"); g.edge("c4", "DRAWN_FROM", "P4")
    claim("a", [("c1", "discovery")], "B", "positive")
    claim("b", [("c2", "replication")], "B", "positive")          # overlaps partially with a -> R1 error
    claim("c", [("c3", "replication")], "B", "positive")          # none_known -> ok
    claim("d", [("cx", "replication")], "B", "positive")          # unknown cohort -> R1 warn
    claim("h", [("c4", "replication")], "B", "positive")          # known populations but no overlap record -> R1 warn
    claim("e", [("c1", "train"), ("c1b", "test")], "L", "positive")   # R2 info: internal
    claim("f", [("c3", "evaluation")], "T", "null"); claim("g", [("c3", "evaluation")], "T", "null")   # R3 shared sample
    g.edge("b", "REPLICATES", "a"); g.edge("c", "REPLICATES", "a"); g.edge("d", "REPLICATES", "a"); g.edge("h", "REPLICATES", "a")
    ok = []
    def check(name, cond):
        ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name)
    check("ancestors of TNBC are breast cancer, cancer, disease", g.ancestors("T") == {"B", "C", "D"})
    check("descendants of cancer", g.descendants("C") == {"B", "L", "T"})
    check("graph valid", g.validate())
    leaks = g.leak_check()
    check("R1 flags partial overlap as ERROR", any(l[0] == "ERROR" and "b REPLICATES a" in l[2] for l in leaks))
    check("R1 accepts none_known pair", not any("c REPLICATES a" in l[2] for l in leaks))
    check("R1 warns when a population pair has no overlap record", any(l[0] == "WARN" and "h REPLICATES a" in l[2] for l in leaks))
    check("R1 warns on unknown population", any(l[0] == "WARN" and "d REPLICATES a" in l[2] for l in leaks))
    check("R2 reports internal hold-out", any(l[1] == "R2" and l[0] == "INFO" for l in leaks))
    check("R3 collapses claims on one evaluation sample", any(l[1] == "R3" and "f" in l[2] and "g" in l[2] for l in leaks))
    r = g.rollup("C")
    check("rollup: generalisation to cancer needs two supporting children (breast yes, lung yes)", r["generalisation"].startswith("supported by 2"))
    check("rollup: TNBC has no support above its own level", "NOT supported" in g.rollup("T")["generalisation"])
    g2 = Graph(); g2.node("x", {"Entity"}, "x"); g2.edge("x", "IS_A", "missing")
    check("validate catches an edge to an unknown node", not g2.validate())
    g3 = Graph()
    for n in ("p", "q"):
        g3.node(n, {"Entity"}, n)
    g3.edge("p", "IS_A", "q"); g3.edge("q", "IS_A", "p")
    check("validate catches a cycle", not g3.validate())
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        labs, rels = export_neo4j(g, td)
        cy = (pathlib.Path(td) / "load.cypher").read_text()
        check("export writes constraint, one LOAD CSV per label and per relation", "CREATE CONSTRAINT" in cy and cy.count("LOAD CSV") == len(labs) + len(rels))
    print(f"\nONCOGRAPH SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "selftest":
        return selftest()
    g = load()
    if cmd == "validate":
        ok = g.validate()
        # every concept with a curie must be verified, and every id used by claims/results must exist
        for nid, n in g.nodes.items():
            if n.get("curie") and n.get("verified") == "no" and not n.get("external_only"):
                g.errors.append(f"{nid}: identifier not verified (run ontology/ols.py check)")
        ok = not g.errors
        kinds = defaultdict(int)
        for n in g.nodes.values():
            kinds[next((l for l in ("Claim", "ExternalResult", "Cohort", "Population", "ProgramSlot") if l in n["labels"]), "Concept")] += 1
        print("nodes:", dict(kinds), "| edges:", len(g.edges))
        for w in g.warnings[:10]:
            print("WARN", w)
        for e in g.errors[:30]:
            print("ERROR", e)
        print("VALIDATE:", "PASS" if ok else "FAIL")
        return 0 if ok else 1
    if cmd == "leak-check":
        res = g.leak_check()
        for lvl, rule, text in sorted(res):
            print(f"{lvl:5} {rule} {text}")
        print(f"{sum(1 for r in res if r[0]=='ERROR')} error(s), {sum(1 for r in res if r[0]=='WARN')} warning(s), {sum(1 for r in res if r[0]=='INFO')} note(s)")
        return 1 if any(r[0] == "ERROR" for r in res) else 0
    if cmd == "rollup" and len(argv) > 2:
        r = g.rollup(argv[2])
        print(r["concept"], "-", g.nodes.get(argv[2], {}).get("label"))
        for c, ev in sorted(r["at_or_below"].items()):
            for e in ev:
                print("  at/below", c, g.nodes[c]["label"][:30], "|", e[1], e[0], e[2])
        for c, ev in sorted(r["inherited_from_above"].items()):
            for e in ev:
                print("  inherited from above (an assumption, not a test here)", c, g.nodes[c]["label"][:30], "|", e[1], e[0], e[2])
        print("generalisation:", r["generalisation"])
        return 0
    if cmd == "export-neo4j" and len(argv) > 2:
        labs, rels = export_neo4j(g, argv[2])
        print("nodes", labs); print("relations", rels)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
