import json, sys, os, urllib.request, urllib.error
TOK = open(os.path.expanduser("~/.zenodo_token")).read().strip()
BASE = "https://zenodo.org/api"
def call(method, url, data=None, raw=None, ctype="application/json"):
    body = raw if raw is not None else (json.dumps(data).encode() if data is not None else None)
    h = {"Authorization": f"Bearer {TOK}"}
    if body is not None: h["Content-Type"] = ctype
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=body, method=method, headers=h), timeout=600) as r:
            t = r.read(); return r.status, (json.loads(t) if t else {})
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:800]
step = sys.argv[1]
if step == "draft":
    st, d = call("POST", f"{BASE}/deposit/depositions/{sys.argv[2]}/actions/newversion")
    print(st, d["links"]["latest_draft"] if st < 300 else d)
elif step == "show":
    st, d = call("GET", f"{BASE}/deposit/depositions/{sys.argv[2]}")
    if st >= 300: print(st, d); sys.exit(1)
    m = d["metadata"]
    print(st, d["state"], d["submitted"], "bucket", d["links"].get("bucket", "").split("/")[-1][:8], "doi", m.get("prereserve_doi", {}).get("doi"))
    print("version", m.get("version"), "date", m.get("publication_date"), "title", m.get("title"))
    for f in d["files"]: print("  file", f["id"], f["filename"], f["filesize"])
    print("DESC:", m.get("description"))
elif step == "fill":
    dep = sys.argv[2]; files = sys.argv[3:]
    st, d = call("GET", f"{BASE}/deposit/depositions/{dep}")
    assert st == 200 and not d["submitted"], (st, d)
    for f in d["files"]:
        if f["filename"].startswith(("repository-snapshot-", "RELEASE-NOTES-", "REPRODUCTION-INDEX")):
            print("delete", f["filename"], call("DELETE", f"{BASE}/deposit/depositions/{dep}/files/{f['id']}")[0])
    for p in files:
        st2, r = call("PUT", d["links"]["bucket"] + "/" + os.path.basename(p), raw=open(p, "rb").read(), ctype="application/octet-stream")
        print("upload", os.path.basename(p), st2, r.get("size") if isinstance(r, dict) else r)
    m = d["metadata"]
    m.pop("prereserve_doi", None); m.pop("doi", None)
    m["version"] = "5"
    m["publication_date"] = "2026-11-27"
    t = m["title"]; i = t.index(" (version 4:")
    m["title"] = t[:i] + " (version 5: ten clone mechanisms tested and none surviving, a power preflight that rules out one registered test, and improvement proposals)"
    new = ("<p><strong>Version 5 (27 November 2026). Not peer-reviewed; prepared by language-model agents at the first author's request; no independent person has read the scripts or logs line by line; "
           "no clinical claim, no treatment advice.</strong> Adds: a third round of track G-T7 (ten extensions of the cell model acting on initiated clones in all; none survives the pass rule; one form, "
           "<em>logage</em>, in which the smoking excess decays at a rate falling with attained age, lands inside the three held-out targets but is a descriptive curve chosen after earlier failures were seen, "
           "with an unidentified number and an equal-fit rival); a power preflight (rule P0, every death simulated, outcome not read) showing that a test of that form on the pooled NHANES 1999-2014 design "
           "has power 0.70, below the bar of 0.80, so that no test was registered; <code>docs/GT7-SYNTHESIS.md</code> (targets, the ten results, interpretation, commands, leads) and "
           "<code>docs/AMELIORATIONS-VUE-GLOBALE.md</code> (improvement proposals, in French; proposals, not results). Ledger: 95 claims, accepted by the repository's checker. "
           "The repository snapshot is tag v1.5.0 (GitHub release of the same name). Data are not included (licences).</p>")
    m["description"] = new + m["description"]
    st3, r = call("PUT", f"{BASE}/deposit/depositions/{dep}", data={"metadata": m})
    print("metadata", st3, r if st3 >= 300 else r["metadata"]["version"])
elif step == "publish":
    st, d = call("POST", f"{BASE}/deposit/depositions/{sys.argv[2]}/actions/publish")
    print(st, (d.get("doi"), d.get("conceptdoi"), d["links"].get("record_html")) if st < 300 else d)
