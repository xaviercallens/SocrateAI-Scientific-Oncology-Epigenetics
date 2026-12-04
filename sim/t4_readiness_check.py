#!/usr/bin/env python3
"""Readiness check before a first GPU (T4, 16 GB) run of the CellGemma perturbation panel (docs/T4-EXECUTION-PLAN.md).
CPU only, no network, no model call, no outcome read. It checks what can be checked from the repository and prints a manifest;
it does not run the model and proves nothing about it.

    python3 -P sim/t4_readiness_check.py --selftest
    python3 -P sim/t4_readiness_check.py            # prints the manifest; exit 0 = READY FOR OWNER DECISION, 1 = NOT READY
"""
import hashlib, json, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PANEL = ROOT / "results" / "ext_d12_cellgemma_phase2_panel.psv"
ESSENTIAL = ROOT / "results" / "ext_d16_depmap_essentiality_panel.psv"
PARAMS = 7_730_531_370          # BF16 parameters, results/ext_d5_cellgemma_virtual_cell_integration.md (audit of 2026-12-02)
T4_GIB = 15.0                   # usable memory of a 16 GB T4, approximate
FLAG = "perturbation_type_matches_decoder"


def read_psv(text):
    rows = [l for l in text.splitlines() if l.strip() and not l.startswith("#")]
    head = rows[0].split("|")
    out = []
    for i, r in enumerate(rows[1:], 2):
        f = r.split("|")
        if len(f) != len(head):
            raise ValueError(f"row {i}: {len(f)} fields, header {len(head)}")
        out.append(dict(zip(head, f)))
    return head, out


def panel_report(text):
    """Counts by run flag. Rows flagged False must not be sent; UNVERIFIED rows wait for a commit that changes the flag."""
    head, rows = read_psv(text)
    bad = []
    if FLAG not in head:
        return {"runnable": 0, "blocked": 0, "unverified": 0, "negative_controls": 0, "ids": []}, [f"panel lacks column {FLAG}"]
    run = [r for r in rows if r[FLAG] == "True"]
    blocked = [r for r in rows if r[FLAG] == "False"]
    unv = [r for r in rows if r[FLAG] == "UNVERIFIED"]
    other = [r for r in rows if r[FLAG] not in ("True", "False", "UNVERIFIED")]
    if other:
        bad.append(f"{len(other)} rows with an unknown run flag")
    neg = [r for r in run if r.get("perturbation_kind") == "negative_control"]
    if not neg:
        bad.append("no negative-control row among the runnable rows: the gates could not be shown to reject anything")
    ids = [r["perturbation_id"] for r in rows]
    if len(set(ids)) != len(ids):
        bad.append("duplicate perturbation ids")
    by_decoder = {}
    for r in run:
        by_decoder[r.get("decoder", "?")] = by_decoder.get(r.get("decoder", "?"), 0) + 1
    return {"rows": len(rows), "runnable": len(run), "blocked": len(blocked), "unverified": len(unv),
            "negative_controls": len(neg), "runnable_by_decoder": by_decoder, "ids": [r["perturbation_id"] for r in run]}, bad


def memory_report(params=PARAMS, card_gib=T4_GIB):
    """Arithmetic only: bytes of weights at 16 bits and at 4 bits. Activations, decoders and unquantised tensors come on top."""
    bf16 = params * 2 / 2**30
    nf4 = params * 0.5 / 2**30
    return {"params": params, "bf16_weights_gib": round(bf16, 2), "nf4_weights_gib_lower_bound": round(nf4, 2), "card_gib": card_gib,
            "bf16_fits_with_2gib_headroom": bf16 + 2.0 <= card_gib, "nf4_fits_with_2gib_headroom": nf4 + 2.0 <= card_gib}


def gpu_report():
    exe = shutil.which("nvidia-smi")
    if not exe:
        return {"nvidia_smi": False, "note": "no GPU visible here; expected on a laptop, required on the run machine"}
    try:
        out = subprocess.run([exe, "--query-gpu=name,memory.total", "--format=csv,noheader"], capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception as e:
        return {"nvidia_smi": True, "error": str(e)}
    return {"nvidia_smi": True, "gpus": out.splitlines()}


def main():
    bad = []
    man = {"plan": "docs/T4-EXECUTION-PLAN.md", "kind": "READINESS CHECK, NOT A RESULT", "model_called": False}
    for name, p in (("panel", PANEL), ("essentiality", ESSENTIAL)):
        if not p.exists():
            bad.append(f"missing {p.relative_to(ROOT)}")
            continue
        man[name + "_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
    if PANEL.exists():
        rep, b = panel_report(PANEL.read_text(encoding="utf-8"))
        man["panel"] = rep
        bad += b
    mem = memory_report()
    man["memory"] = mem
    if not mem["nf4_fits_with_2gib_headroom"]:
        bad.append("4-bit weights do not fit the card")
    man["warnings"] = []
    if not mem["bf16_fits_with_2gib_headroom"]:
        man["warnings"].append("16-bit weights do not fit a T4 with headroom: the 4-bit against 16-bit fidelity gate needs a CPU or larger-GPU reference")
    man["warnings"].append("no runner script exists in the repository: it is written against the model card of the pinned commit and committed before the first real call (step S3)")
    man["warnings"].append("gate thresholds are not yet committed (step S2, owner)")
    man["gpu"] = gpu_report()
    print(json.dumps(man, indent=1))
    print("T4 READINESS:", "NOT READY: " + "; ".join(bad) if bad else "READY FOR OWNER DECISION (steps S1 to S3 still to do; nothing has been run)")
    return 1 if bad else 0


def selftest():
    good = "perturbation_id|perturbation_kind|decoder|" + FLAG + "\nA|crispr_kd|k562|True\nB|negative_control|k562|True\nC|cytokine|parse|False\nD|tme_axis|tisch|UNVERIFIED\n"
    rep, bad = panel_report(good)
    ok = [bad == [] and rep["runnable"] == 2 and rep["blocked"] == 1 and rep["unverified"] == 1 and rep["negative_controls"] == 1]
    ok.append(any("negative-control" in b for b in panel_report(good.replace("negative_control", "crispr_kd"))[1]))
    ok.append(any("lacks column" in b for b in panel_report(good.replace(FLAG, "other"))[1]))
    ok.append(any("duplicate" in b for b in panel_report(good.replace("\nB|", "\nA|"))[1]))
    ok.append(any("unknown run flag" in b for b in panel_report(good.replace("UNVERIFIED", "maybe"))[1]))
    try:
        read_psv("a|b\n1|2|3\n")
        ok.append(False)
    except ValueError:
        ok.append(True)
    m = memory_report()
    ok.append(not m["bf16_fits_with_2gib_headroom"] and m["nf4_fits_with_2gib_headroom"] and abs(m["bf16_weights_gib"] - 14.40) < 0.01)
    ok.append(memory_report(params=10**9)["bf16_fits_with_2gib_headroom"] and not memory_report(params=40 * 10**9)["nf4_fits_with_2gib_headroom"])
    print("selftest (clean panel; no negative control; missing flag column; duplicate id; unknown flag; ragged row; memory arithmetic; memory limits both ways):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
