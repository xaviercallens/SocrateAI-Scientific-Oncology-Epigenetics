#!/usr/bin/env python3
"""Generate layers/intake/DATA_REQUESTS.psv from the open data requests in layers/STATUS.md.

    python3 -P sim/layers_intake_requests.py --selftest
    python3 -P sim/layers_intake_requests.py          # write the file
Columns: id|slot|what|why|candidate_sources|priority. candidate_sources are ids in layers/intake/COHORTS.psv.
Priority 1 to 3 (3 highest) is a default by layer, owner-adjustable; it uses no burden figure. Stdlib only.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINE = re.compile(r"^- `([^`]+)` \(([^,]+), (\w+)\): (.*)$")
WHY = {"l1": "feeds the epigenetic and liquid-biopsy slots; no cohort data held yet",
       "l2": "organ model needs incidence, stage and attributable fractions to move from design to prior",
       "l3": "treatment slot needs randomised or well-adjusted outcome evidence",
       "l4": "diagnostic slot needs performance by age and stratum to compute predictive values",
       "l5": "risk model card needs a cohort with exposures and incident outcome, validated externally before any use"}
SOURCES = {"l1": "coh_ukb;coh_allofus;coh_nhs", "l3": "coh_vital;coh_whi;coh_aspree", "l4": "coh_plco;coh_nlst;coh_nelson;coh_tcga_icgc;coh_allofus"}
SOURCES_L2 = "coh_seer;coh_nordcan;coh_ecis;coh_ci5;coh_seer_medicare;coh_tcga_icgc"
SOURCES_L5 = "coh_ukb;coh_epic;coh_plco;coh_nhs;coh_allofus"
PRIO = {"l1": 2, "l2": 2, "l3": 2, "l4": 3, "l5": 2}


def parse(text):
    out = []
    for line in text.splitlines():
        m = LINE.match(line)
        if not m:
            continue
        slot, layer, status, what = m.groups()
        pre = slot.split("_")[0]
        src = SOURCES_L2 if pre == "l2" else SOURCES_L5 if pre == "l5" else SOURCES.get(pre, "")
        out.append({"id": "req_" + slot, "slot": slot, "what": what.replace("|", "/"), "why": WHY.get(pre, "slot needs data"),
                    "candidate_sources": src, "priority": PRIO.get(pre, 1)})
    return out


def render(rows):
    head = "id|slot|what|why|candidate_sources|priority"
    return "\n".join([head] + ["|".join(str(r[k]) for k in head.split("|")) for r in rows]) + "\n"


def selftest():
    t = "- `l4_x` (L4_diagnostics_biomarkers, EMPTY): a | b\n- junk\n- `l2_lung` (L2_cancer_organ_models, EMPTY): inc"
    r = parse(t)
    ok = [len(r) == 2, r[0]["what"] == "a / b", r[0]["priority"] == 3, r[1]["candidate_sources"].startswith("coh_seer"),
          all(len(l.split("|")) == 6 for l in render(r).splitlines())]
    print("selftest:", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    rows = parse((ROOT / "layers/STATUS.md").read_text())
    (ROOT / "layers/intake/DATA_REQUESTS.psv").write_text(render(rows))
    print(len(rows), "requests written")
