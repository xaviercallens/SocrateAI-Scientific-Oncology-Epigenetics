#!/usr/bin/env python3
"""OrgaGemma v3 metastatic-site rows: counted per patient, primaries defined by anatomical site.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

v2 (sim/orgagemma_v2.py) failed narrowly against an independent registry (Riihimaki 2018). Three
changes, fixed before any new independent source is read:
  1. a row counts PATIENTS with a recorded distant metastasis at a site (MSK-MET DMETS_DX_* columns),
     not the sites of sequenced biopsies: registries and autopsy series count patients;
  2. a primary is an anatomical site (ICD-10 topography), built from MSK-MET cancer type, detailed
     type and primary site: oesophagus without stomach, liver with intrahepatic bile ducts, colon
     without rectum;
  3. every primary with at least MIN_PATIENTS metastatic patients gets a row (v2: 10 rows, 5 tested).
No weight is set by hand. Source: MSK-MET (Nguyen et al., Cell 2022), cBioPortal datahub study
msk_met_2021, ODbL; data_clinical_sample.txt, sha256 in SAMPLE_SHA. v2 is kept for comparison.

    python3 -I -B sim/orgagemma_v3.py --selftest
    python3 -I -B sim/orgagemma_v3.py --write DATA_CLINICAL_SAMPLE.txt results/orgagemma_v3_metastatic_rows.psv
"""
from __future__ import annotations

import csv
import hashlib
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.path.join(HERE, "..", "results", "orgagemma_v3_metastatic_rows.psv")
SAMPLE_SHA = "ff04df09ecbd0b5392337426ca39c7cab7328768920d1b6cfb6aea2f4777c2d5"
SINKS = {"Liver_Met": "DMETS_DX_LIVER", "Lymph_Node_Met": "DMETS_DX_DIST_LN", "Lung_Met": "DMETS_DX_LUNG",
         "Bone_Met": "DMETS_DX_BONE", "Peritoneum_Met": "DMETS_DX_INTRA_ABDOMINAL", "Brain_Met": "DMETS_DX_CNS_BRAIN"}
EXTRA = {"Pleura_Met": "DMETS_DX_PLEURA", "Adrenal_Met": "DMETS_DX_ADRENAL_GLAND", "Kidney_Met": "DMETS_DX_KIDNEY",
         "Skin_Met": "DMETS_DX_SKIN"}      # recorded, not part of the model row
S = list(SINKS)
MIN_PATIENTS = 100
OWN = {"Liver": "Liver_Met", "Lung": "Lung_Met"}      # a primary's own organ is never one of its sinks
# A patient belongs to a primary if every key given matches (type = CANCER_TYPE, detailed =
# CANCER_TYPE_DETAILED, site = PRIMARY_SITE). ICD-10 codes say which registry row the primary answers to.
PRIMARIES = {
    "Oesophagus": {"icd10": "C15", "type": ["Esophagogastric Cancer"], "site": ["Esophagus"]},
    "Stomach": {"icd10": "C16", "type": ["Esophagogastric Cancer"],
                "site": ["Stomach", "GE Junction", "Gastroesophageal Junction", "Esophagogastric Junction",
                         "Gastroesophageal"]},
    "Colon": {"icd10": "C18", "type": ["Colorectal Cancer"],
              "site": ["Colon", "Sigmoid Colon", "Cecum", "Ascending Colon", "Transverse Colon", "Descending Colon"]},
    "Rectum": {"icd10": "C19-C20", "type": ["Colorectal Cancer"], "site": ["Rectum", "Rectosigmoid Colon"]},
    "Liver": {"icd10": "C22", "type": ["Hepatobiliary Cancer"],
              "detailed": ["Hepatocellular Carcinoma", "Intrahepatic Cholangiocarcinoma"]},
    "Gallbladder": {"icd10": "C23", "type": ["Hepatobiliary Cancer"],
                    "detailed": ["Gallbladder Cancer", "Gallbladder Adenocarcinoma, NOS"]},
    "Extrahepatic_bile_duct": {"icd10": "C24", "type": ["Hepatobiliary Cancer"],
                               "detailed": ["Extrahepatic Cholangiocarcinoma"]},
    "Pancreas": {"icd10": "C25", "type": ["Pancreatic Cancer"]},
    "Lung": {"icd10": "C34", "type": ["Non-Small Cell Lung Cancer", "Small Cell Lung Cancer"]},
    "Skin_melanoma": {"icd10": "C43", "type": ["Melanoma"], "site": ["Skin"]},
    "Mesothelioma": {"icd10": "C45", "type": ["Mesothelioma"]},
    "Breast": {"icd10": "C50", "type": ["Breast Cancer"]},
    "Cervix": {"icd10": "C53", "type": ["Cervical Cancer"]},
    "Corpus_uteri": {"icd10": "C54", "type": ["Endometrial Cancer", "Uterine Sarcoma"]},
    "Ovary": {"icd10": "C56", "type": ["Ovarian Cancer"]},
    "Prostate": {"icd10": "C61", "type": ["Prostate Cancer"]},
    "Testis": {"icd10": "C62", "type": ["Germ Cell Tumor"], "site": ["Testis"]},
    "Kidney": {"icd10": "C64", "type": ["Renal Cell Carcinoma"]},
    "Bladder": {"icd10": "C67", "type": ["Bladder Cancer"], "site": ["Bladder"]},
    "Thyroid": {"icd10": "C73", "type": ["Thyroid Cancer"]},
}
COLUMN = {"type": "CANCER_TYPE", "detailed": "CANCER_TYPE_DETAILED", "site": "PRIMARY_SITE"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def read_patients(path):
    """One record per patient (first sample in file order); cBioPortal comment lines skipped."""
    with open(path, newline="") as fh:
        rows = [r for r in csv.reader(fh, delimiter="\t") if r and not r[0].startswith("#")]
    head, seen, out = rows[0], set(), []
    for r in rows[1:]:
        d = dict(zip(head, r))
        if d["PATIENT_ID"] not in seen:
            seen.add(d["PATIENT_ID"])
            out.append(d)
    return out


def belongs(d, rule):
    return all(d[COLUMN[k]] in rule[k] for k in COLUMN if k in rule)


def build(patients, min_patients=MIN_PATIENTS, primaries=None):
    """{primary: row}. A row counts the patients of the primary with a recorded distant metastasis at
    each sink; `profile` is the share of each sink among those records (sums to 1 over the six sinks).
    Primaries with fewer than min_patients patients having any of the six are left out."""
    out = {}
    for name, rule in (primaries or PRIMARIES).items():
        mine = [d for d in patients if belongs(d, rule)]
        met = [d for d in mine if any(d[c] == "Yes" for c in SINKS.values())]
        if len(met) < min_patients:
            continue
        counts = {s: sum(d[c] == "Yes" for d in met) for s, c in SINKS.items()}
        tot = sum(counts.values())
        out[name] = {"icd10": rule["icd10"], "n_patients": len(mine), "n_metastatic": len(met), "counts": counts,
                     "profile": {s: counts[s] / tot for s in S},
                     "extra": {s: sum(d[c] == "Yes" for d in mine) for s, c in EXTRA.items()}}
    return out


def write(rows, path, sample_sha):
    with open(path, "w") as fh:
        fh.write("|".join(["primary", "icd10", "n_patients", "n_metastatic"] + S + [f"n_{s}" for s in S]
                          + [f"n_{s}" for s in EXTRA] + ["provenance", "version", "model_identity"]) + "\n")
        for name, r in rows.items():
            fh.write("|".join([name, r["icd10"], str(r["n_patients"]), str(r["n_metastatic"])]
                              + [f"{r['profile'][s]:.4f}" for s in S] + [str(r["counts"][s]) for s in S]
                              + [str(r["extra"][s]) for s in EXTRA]
                              + [f"msk_met_2021:data_clinical_sample.txt:sha256:{sample_sha[:16]}", "v3",
                                 "OrgaGemma_v3_MSKMET_patient_rows"]) + "\n")


def load_frozen(path=FROZEN):
    """{primary: profile vector over S}, {primary: n_metastatic}, {primary: icd10} from the frozen file."""
    prof, n, icd = {}, {}, {}
    with open(path) as fh:
        head = fh.readline().rstrip("\n").split("|")
        for line in fh:
            d = dict(zip(head, line.rstrip("\n").split("|")))
            prof[d["primary"]] = np.array([float(d[s]) for s in S])
            n[d["primary"]], icd[d["primary"]] = int(d["n_metastatic"]), d["icd10"]
    return prof, n, icd


def selftest() -> int:
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    cols = ["SAMPLE_ID", "PATIENT_ID", "CANCER_TYPE", "CANCER_TYPE_DETAILED", "PRIMARY_SITE"] \
        + list(SINKS.values()) + list(EXTRA.values())

    def rec(i, t, det, site, yes):
        d = {c: "No" for c in cols}
        d.update(SAMPLE_ID=f"s{i}", PATIENT_ID=f"p{i}", CANCER_TYPE=t, CANCER_TYPE_DETAILED=det, PRIMARY_SITE=site)
        for s in yes:
            d[{**SINKS, **EXTRA}[s]] = "Yes"
        return d

    pts = [rec(0, "Esophagogastric Cancer", "Esophageal Adenocarcinoma", "Esophagus", ["Liver_Met", "Lung_Met"]),
           rec(1, "Esophagogastric Cancer", "Esophageal Adenocarcinoma", "Esophagus", ["Liver_Met"]),
           rec(2, "Esophagogastric Cancer", "Esophageal Adenocarcinoma", "Esophagus", []),
           rec(3, "Esophagogastric Cancer", "Stomach Adenocarcinoma", "Stomach", ["Peritoneum_Met"]),
           rec(4, "Esophagogastric Cancer", "Stomach Adenocarcinoma", "GE Junction", ["Peritoneum_Met", "Pleura_Met"]),
           rec(5, "Hepatobiliary Cancer", "Gallbladder Cancer", "Gallbladder", ["Liver_Met"]),
           rec(6, "Hepatobiliary Cancer", "Hepatocellular Carcinoma", "Liver", ["Lung_Met", "Bone_Met"]),
           rec(7, "Melanoma", "Cutaneous Melanoma", "Eye", ["Liver_Met"]),
           rec(8, "Esophagogastric Cancer", "Esophageal Adenocarcinoma", "Esophagus", ["Pleura_Met"])]
    rows = build(pts, min_patients=1)
    ck("oesophagus and stomach are separate rows; junction tumours go to the stomach",
       rows["Oesophagus"]["n_patients"] == 4 and rows["Oesophagus"]["n_metastatic"] == 2
       and rows["Stomach"]["n_metastatic"] == 2 and rows["Stomach"]["counts"]["Peritoneum_Met"] == 2, rows.get("Oesophagus"))
    ck("a row counts patients per sink and its profile sums to 1 over the six sinks",
       rows["Oesophagus"]["counts"] == {"Liver_Met": 2, "Lymph_Node_Met": 0, "Lung_Met": 1, "Bone_Met": 0,
                                         "Peritoneum_Met": 0, "Brain_Met": 0}
       and np.isclose(rows["Oesophagus"]["profile"]["Liver_Met"], 2 / 3)
       and all(np.isclose(sum(r["profile"].values()), 1) for r in rows.values()))
    ck("a patient with only a non-sink metastasis is not in the denominator; extra sites are recorded apart",
       rows["Oesophagus"]["extra"]["Pleura_Met"] == 1 and rows["Stomach"]["extra"]["Pleura_Met"] == 1)
    ck("liver takes hepatocellular and intrahepatic bile duct tumours, not the gallbladder; an eye melanoma is not skin",
       rows["Liver"]["n_metastatic"] == 1 and rows["Gallbladder"]["n_metastatic"] == 1 and "Skin_melanoma" not in rows)
    ck("primaries under the minimum size get no row", set(build(pts, min_patients=2)) == {"Oesophagus", "Stomach"})
    dup = pts + [dict(pts[0], SAMPLE_ID="s0b", **{SINKS["Brain_Met"]: "Yes"})]
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "s.txt")
        with open(p, "w", newline="") as fh:
            fh.write("#comment line\n")
            w = csv.writer(fh, delimiter="\t")
            w.writerow(cols)
            for r in dup:
                w.writerow([r[c] for c in cols])
        back = build(read_patients(p), min_patients=1)
        out = os.path.join(d, "rows.psv")
        write(back, out, "0" * 64)
        prof, n, icd = load_frozen(out)
        ck("reading keeps one record per patient; writing then loading gives the same profiles",
           back["Oesophagus"]["counts"]["Brain_Met"] == 0 and set(prof) == set(back) and icd["Stomach"] == "C16"
           and all(np.allclose(prof[k], [back[k]["profile"][s] for s in S], atol=6e-5) for k in back)
           and n["Oesophagus"] == 2)
    icds = [r["icd10"] for r in PRIMARIES.values()]
    ck("every primary has its own ICD-10 code and only known rule keys",
       len(set(icds)) == len(icds) and all(set(r) <= {"icd10", "type", "detailed", "site"} for r in PRIMARIES.values()))
    if os.path.exists(FROZEN):
        prof, n, _ = load_frozen()
        ck("frozen v3 rows: profiles sum to 1, every row has at least the minimum number of patients",
           all(abs(v.sum() - 1) < 5e-4 for v in prof.values()) and min(n.values()) >= MIN_PATIENTS, (len(prof),))
    print(f"\nORGAGEMMA V3 SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--write" in sys.argv:
        i = sys.argv.index("--write")
        src, dst = sys.argv[i + 1], sys.argv[i + 2]
        if sha256(src) != SAMPLE_SHA:
            sys.exit("clinical sample file differs from the pinned one")
        rows = build(read_patients(src))
        write(rows, dst, SAMPLE_SHA)
        for k, r in rows.items():
            print("%-24s %-8s patients %5d metastatic %5d" % (k, r["icd10"], r["n_patients"], r["n_metastatic"]))
        sys.exit(0)
    print(__doc__)
