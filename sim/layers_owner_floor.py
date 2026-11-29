#!/usr/bin/env python3
"""Owner-decision floor for slot statuses (GL3 repair).

Drafted 2026-11-29 by a language model, not reviewed by a human. Research infrastructure only.

apply_updates.py refuses to lower a status but accepts any raise up to PRIOR, so replaying older update files re-raises a slot the owner lowered.
results/layers_gl3_owner_floor.json records the owner's ceilings. This script checks the manifests against them.

    python3 -P sim/layers_owner_floor.py              # check: exit 1 when a slot is above its ceiling or a lowered title lost its suffix
    python3 -P sim/layers_owner_floor.py --restore    # WRITES manifests: set status to the ceiling and put the suffix back, then run validate.py
    python3 -P sim/layers_owner_floor.py --selftest

--restore edits layers/*/manifest.json, which autonomous units never do; the owner or the orchestrator runs it, then
python3 -P layers/core/validate.py to regenerate layers/STATUS.md. Run the check after every apply_updates.py merge.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FLOOR = ROOT / "results/layers_gl3_owner_floor.json"
LADDER = ["EMPTY", "DESIGNED", "PRIOR", "FITTED", "VALIDATED_INTERNAL", "VALIDATED_EXTERNAL"]
RANK = {s: i for i, s in enumerate(LADDER)}


def problems(manifests, floor):
    """manifests: {layer: manifest dict}. Returns a list of strings."""
    out = []
    suffix = floor["title_suffix"]
    for layer, slots in floor["ceiling"].items():
        by = {s["id"]: s for s in manifests.get(layer, {}).get("slots", [])}
        for sid, cap in slots.items():
            s = by.get(sid)
            if s is None:
                out.append(f"{layer}/{sid}: slot missing from the manifest")
                continue
            if RANK[s["status"]] > RANK[cap]:
                out.append(f"{layer}/{sid}: status {s['status']} is above the owner ceiling {cap}")
            if layer in floor.get("suffix_layers", floor["ceiling"]) and RANK[cap] < RANK["PRIOR"] and suffix.strip() not in s["title"]:
                out.append(f"{layer}/{sid}: title lost the owner-decision suffix")
    return out


def load():
    return {d.name: json.loads((d / "manifest.json").read_text()) for d in sorted((ROOT / "layers").iterdir()) if (d / "manifest.json").exists()}


def restore(manifests, floor):
    n = 0
    for layer, slots in floor["ceiling"].items():
        for s in manifests[layer]["slots"]:
            cap = slots.get(s["id"])
            if cap and RANK[s["status"]] > RANK[cap]:
                s["status"] = cap
                n += 1
            if cap and layer in floor.get("suffix_layers", floor["ceiling"]) and RANK[cap] < RANK["PRIOR"] and floor["title_suffix"].strip() not in s["title"]:
                s["title"] += floor["title_suffix"]
                n += 1
    return n


def selftest():
    floor = {"title_suffix": " (lowered x)", "ceiling": {"L": {"a": "DESIGNED"}}}
    m = {"L": {"slots": [{"id": "a", "status": "PRIOR", "title": "t"}]}}
    ok = [len(problems(m, floor)) == 2]
    restore(m, floor)
    ok.append(problems(m, floor) == [] and m["L"]["slots"][0]["status"] == "DESIGNED")
    m["L"]["slots"][0]["status"] = "EMPTY"
    ok.append(problems(m, floor) == [])  # lower than the ceiling is allowed
    ok.append(restore(m, floor) == 0)
    print("selftest:", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main(argv):
    floor = json.loads(FLOOR.read_text())
    man = load()
    if "--restore" in argv:
        n = restore(man, floor)
        for layer in floor["ceiling"]:
            (ROOT / "layers" / layer / "manifest.json").write_text(json.dumps(man[layer], indent=1, ensure_ascii=False) + "\n")
        print(f"restored {n} field(s)")
        return 0
    ps = problems(man, floor)
    for p in ps:
        print("FLOOR", p)
    n = sum(len(v) for v in floor["ceiling"].values())
    print(f"owner floor: {n} slots, {len(ps)} problem(s)")
    return 1 if ps else 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main(sys.argv[1:]))
