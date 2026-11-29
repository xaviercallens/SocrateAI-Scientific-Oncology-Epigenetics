#!/usr/bin/env python3
"""Apply slot updates written by agents, then validate; roll back everything if the result is REJECTED.

    python3 -P layers/core/apply_updates.py results/layers_updates/*.json
Each file: a JSON list of {"layer": "L2_cancer_organ_models", "id": "l2_lung", ...fields}. Existing slot: only the fields given are replaced
(status, tier, evidence, title, inputs_needed, outputs, acceptance, next_data_request, validation_card, depends_on). Missing slot: created, needs all required
fields. A slot with a status_cap (set by the owner through the main session) is never raised above it and keeps its title. Update files already merged live in results/layers_updates/applied/ and are not applied again. A status may never be lowered by an update and never raised above PRIOR here (FITTED and above only come from a ledger row written by the main session).
"""
import json, sys, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as V

EDITABLE = {"status", "tier", "evidence", "title", "inputs_needed", "outputs", "acceptance", "next_data_request", "validation_card", "depends_on", "kind"}


def main(paths):
    backup = {}
    for d in V.LAYERS.iterdir():
        m = d / "manifest.json"
        if m.exists():
            backup[m] = m.read_text()
    man = V.load_manifests()
    notes = []
    for p in paths:
        for u in json.loads(Path(p).read_text()):
            layer, sid = u.get("layer"), u.get("id")
            if layer not in man:
                notes.append(f"{p}: unknown layer {layer}"); continue
            slots = man[layer]["slots"]
            cur = next((s for s in slots if s["id"] == sid), None)
            new_status = u.get("status")
            if new_status and V.RANK.get(new_status, 99) > V.RANK["PRIOR"]:
                notes.append(f"{p}: {sid} status {new_status} refused (agents may set at most PRIOR)"); u = {k: v for k, v in u.items() if k != "status"}
            if cur is not None and cur.get("status_cap") and u.get("status") and V.RANK.get(u["status"], 99) > V.RANK[cur["status_cap"]]:
                notes.append(f"{p}: {sid} status {u['status']} refused (owner cap {cur['status_cap']})"); u = {k: v for k, v in u.items() if k != "status"}
            if cur is not None and cur.get("status_cap"):
                u = {k: v for k, v in u.items() if k != "title"}
            if cur is None:
                base = dict(status="EMPTY", tier="na", depends_on=[], inputs_needed=[], outputs=[], acceptance="", evidence=[], next_data_request="")
                base.update({k: v for k, v in u.items() if k in EDITABLE or k == "id"})
                base["id"] = sid
                slots.append(base); notes.append(f"{p}: created {sid}")
            else:
                if new_status and V.RANK.get(new_status, -1) < V.RANK[cur["status"]]:
                    notes.append(f"{p}: {sid} status lowering refused"); u = {k: v for k, v in u.items() if k != "status"}
                for k, v in u.items():
                    if k in EDITABLE:
                        cur[k] = v
    for layer, m in man.items():
        (V.LAYERS / layer / "manifest.json").write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    errs, slots = V.check_all(V.load_manifests(), V.ledger_ids())
    errs += V.lint_md()
    import extra_lint as X
    X.check_advice(errs); X.check_tables(errs); X.check_headers(errs)
    cerrs, verified = V.check_citations(slots)
    errs += cerrs + V.check_schemas()
    for n in notes:
        print("NOTE", n)
    if errs:
        for m, t in backup.items():
            m.write_text(t)
        for e in errs:
            print("FAULT", e)
        print("VERDICT: REJECTED (manifests rolled back)")
        return 1
    V.write_status(slots, verified)
    print("VERDICT: ACCEPTED", len(slots), "slots")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
