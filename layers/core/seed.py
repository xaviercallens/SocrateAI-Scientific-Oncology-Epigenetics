#!/usr/bin/env python3
"""One-off seed of the layer manifests (honest initial state). Agents extend the manifests afterwards; never rerun over a filled manifest (refuses)."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]

def S(id, title, kind, status="EMPTY", tier="na", dep=(), inp=(), out=(), acc="", ev=(), req=""):
    return dict(id=id, title=title, kind=kind, status=status, tier=tier, depends_on=list(dep), inputs_needed=list(inp), outputs=list(out), acceptance=acc, evidence=list(ev), next_data_request=req)

def D(id, title, kind, dep=(), inp=(), out=(), acc="", ev=(), req="", status="DESIGNED", tier="na"):
    return S(id, title, kind, status, tier, dep, inp or ["to be specified"], out or ["to be specified"], acc or "to be specified before any fit", ev, req)

L1 = [
 S("l1_clonal_core", "Two-stage clonal expansion core (initiation r, net growth g, conversion rho, lag)", "mechanistic model", "FITTED", "C", [], ["age-incidence or age-death curves"], ["r, g, rho, lag per population"], "reproduces fitted curves within the registered tolerance (C-068)", ["C-068", "cellmodel/clonal_expansion.py", "program/MODEL.md"]),
 D("l1_epigenetic_state", "Epigenetic state layer (methylation maintenance, PRC2 spreading, nucleosome feedback) coupled to clone dynamics", "mechanistic model", ["l1_clonal_core"], ["epigenetic clock or methylation age data", "tissue-specific methylation drift rates"], ["state variable coupled to r and g"], "improves a held-out target over l1_clonal_core by a pre-registered margin", ["docs/MODELE-BIOLOGIQUE.md", "docs/ETUDE-BIOLOGIQUE-G1.md"], "cohort with serial methylation arrays and later cancer outcome"),
 S("l1_immune_layer", "Immune surveillance and clearance of initiated clones", "mechanistic model", "PRIOR", "L", ["l1_clonal_core"], ["lymphocyte counts", "clearance rates"], ["clearance term on net growth"], "net-growth reading only; not separable from growth slowing without new data", ["docs/IMMUNITE-FACTEURS.md", "docs/LITTERATURE-FACTEURS-IMMUNITE.md"], "longitudinal immune profiling before diagnosis"),
 S("l1_hallmarks_ontology", "Ontology of hallmarks, pathways and their mapping to model parameters (r, g, rho, clearance, lag)", "ontology"),
 S("l1_microenvironment_ageing", "Tissue microenvironment, inflammation and ageing effects on initiation and growth", "mechanistic model", "EMPTY", "na", ["l1_clonal_core"]),
 S("l1_metastasis_progression", "Post-initiation progression: invasion, metastasis, stage transitions", "mechanistic model", "EMPTY", "na", ["l1_clonal_core"]),
 S("l1_ml_hybrid_scaffold", "Hybrid mechanistic and machine-learning scaffold (neural or universal differential equations, simulation-based inference) for components the mechanism does not fix", "method"),
]
CANCERS = ["colorectal","lung","breast","prostate","pancreas","liver","stomach","oesophagus","ovary","endometrium","cervix","bladder","kidney","thyroid","melanoma","head_neck","glioma","leukaemia","lymphoma","myeloma"]
L2 = [D("l2_template", "Cancer-type model template: cell of origin, organ, driver and epigenetic programme, exposures, age pattern, stage structure, interface to layers 3 to 6", "template", ["l1_clonal_core"], ["tissue-specific parameters"], ["filled cancer-type card"], "a new cancer type can be added by filling the card without code changes")]
for c in CANCERS:
    if c == "colorectal":
        L2.append(S("l2_colorectal", "Colorectal: SEER-fitted two-stage model in two variants, aspirin promotion reading, adenoma line closed", "cancer-type model", "FITTED", "C", ["l2_template"], ["SEER age-incidence"], ["r, g by sex"], "max log error under registered tolerance", ["C-085", "C-086", "C-087", "C-089", "C-090"], "age-stratified trial counts; see X-015"))
    else:
        L2.append(S(f"l2_{c}", f"{c.replace('_',' ').capitalize()}: cell of origin, organ, drivers, exposures, age pattern, stage structure", "cancer-type model", "EMPTY", "na", ["l2_template"], req=f"age- and sex-specific incidence, stage distribution and exposure attributable fractions for {c.replace('_',' ')}"))
L3 = [
 D("l3_lever_taxonomy", "Taxonomy of treatment levers on the model (initiation r, net growth g, conversion, immune clearance, resistance, microenvironment, harm channel) with the mapping rule from a published effect to a lever", "taxonomy", ["l1_clonal_core"], ["published effect sizes with time pattern"], ["lever-by-treatment table"], "each entry names the lever, the evidence level and a refuting observation", ["program/TREATMENT-GOAL.md", "program/TREATMENT-G-T1.md"]),
 S("l3_conventional_surgery", "Conventional: surgery and local control", "treatment family"),
 S("l3_conventional_radiotherapy", "Conventional: radiotherapy", "treatment family"),
 S("l3_conventional_chemotherapy", "Conventional: cytotoxic chemotherapy", "treatment family", "PRIOR", "L", ["l3_lever_taxonomy"], ["trial outcomes by cancer"], ["lever table"], "table row per trial", ["docs/litterature-par-cancer", "docs/TRAITEMENTS-PAR-CANCER.md"]),
 S("l3_conventional_targeted_hormonal", "Conventional: targeted and hormonal therapy", "treatment family", "PRIOR", "L", ["l3_lever_taxonomy"], ["trial outcomes by biomarker"], ["lever table"], "table row per trial", ["docs/TRAITEMENTS-PAR-CANCER.md"]),
 S("l3_conventional_immunotherapy", "Conventional: immunotherapy (checkpoint, cell therapy)", "treatment family", "PRIOR", "L", ["l3_lever_taxonomy", "l1_immune_layer"], ["trial outcomes by biomarker"], ["lever table"], "table row per trial", ["docs/TRAITEMENTS-PAR-CANCER.md"]),
 S("l3_traditional_plants_tcm", "Traditional: plants and traditional medicine systems (mechanism, evidence level, harms and interactions)", "treatment family", "PRIOR", "L", ["l3_lever_taxonomy"], ["trials"], ["evidence table"], "graded evidence, harms listed", ["docs/TRAITEMENTS-ALTERNATIFS.md", "docs/litterature-alternatifs"]),
 S("l3_alt_diet_fasting_energy", "Alternative: diets, fasting, energy restriction, metabolic approaches", "treatment family", "PRIOR", "L", ["l3_lever_taxonomy"], ["trials"], ["evidence table"], "graded evidence", ["docs/TRAITEMENTS-ALTERNATIFS.md"]),
 S("l3_alt_exercise_mindbody", "Alternative and supportive: exercise, sophrology, mind-body, acupuncture", "treatment family", "EMPTY", "na", ["l3_lever_taxonomy"], req="randomised trials with survival, recurrence or toxicity endpoints"),
 S("l3_repurposed_aspirin_nsaid", "Repurposed drugs: aspirin and NSAIDs on clonal growth (promotion reading)", "treatment family", "FITTED", "C", ["l3_lever_taxonomy", "l2_colorectal"], ["trial ratios by time and age"], ["multiplier with delay and age limit"], "consistency read only, not a test (C-085)", ["C-085", "C-088", "C-089", "X-015"], "WHS Appendix Table 2 and ASPREE Figure 3 age strata"),
 S("l3_repurposed_other", "Repurposed drugs: metformin, statins, vitamin D, sirolimus (screens only)", "treatment family", "PRIOR", "L", ["l3_lever_taxonomy"], ["trials"], ["screen"], "design-only screen", ["X-012", "X-013", "X-014", "X-016"]),
 S("l3_combination_interaction", "Combinations, interactions and harm channel (drug-drug, herb-drug, toxicity, competing risks)", "model", "EMPTY", "na", ["l3_lever_taxonomy"]),
 S("l3_resistance_evolution", "Resistance and evolutionary therapy (sensitive and resistant clones)", "mechanistic model", "EMPTY", "na", ["l1_clonal_core"]),
]
L4 = [
 D("l4_ontology", "Ontology of diagnostic modalities, biomarkers and analyses, with analytic and clinical validity fields", "ontology", [], ["assay description"], ["standard entry: analyte, matrix, method, sensitivity, specificity, intended use, evidence tier"], "every entry has intended use and a validation tier"),
 S("l4_screening_tests", "Screening and early-detection tests by cancer (imaging, endoscopy, stool, cytology, HPV)", "catalogue", "EMPTY", "na", ["l4_ontology"], req="test performance by age and risk stratum from screening trials"),
 S("l4_blood_biomarkers", "Blood biomarkers (PSA, CA-125, CEA and others) with limits and false-positive costs", "catalogue", "EMPTY", "na", ["l4_ontology"], req="biomarker performance in screening populations"),
 S("l4_liquid_biopsy_cfdna", "Liquid biopsy: ctDNA, cfDNA methylation, fragmentomics, multi-cancer early detection", "catalogue", "EMPTY", "na", ["l4_ontology", "l1_epigenetic_state"], req="prospective cohorts with cfDNA samples and outcomes"),
 S("l4_tissue_molecular", "Tissue and molecular diagnostics: pathology, genomic panels, receptor status, MSI, HRD", "catalogue", "EMPTY", "na", ["l4_ontology"]),
 S("l4_imaging_ai", "Imaging and digital pathology with machine learning", "catalogue", "EMPTY", "na", ["l4_ontology"]),
 S("l4_biomarker_panel_design", "Panel design and information value: which test adds what, in which order, at which cost", "method", "PRIOR", "X", ["l4_ontology"], ["test characteristics"], ["decision-curve and value-of-information scaffold"], "reproduces a known toy panel", ["sim/biomarker_panel.py"]),
 S("l4_analysis_pipelines", "Analysis pipelines to run on new data (QC, batch correction, survival, calibration)", "method", "EMPTY", "na", [], req="a first dataset to exercise the pipeline"),
]
L5 = [
 D("l5_validation_framework", "Validation framework: calibration, discrimination, decision-curve, subgroup and fairness, external validation, temporal split, TRIPOD+AI reporting", "framework", [], ["model card"], ["validation card"], "no risk output is released without a passed card", ["layers/POLICY.md"]),
 D("l5_methods_stack", "Methods stack: multistate and competing-risk models, Bayesian hierarchical, penalised Cox, gradient boosting and deep survival, mechanistic-ML hybrids, conformal prediction, causal estimators", "framework", ["l5_validation_framework"], ["problem type"], ["method choice table with when to use and failure modes"], "each method has an identified failure mode and a validation requirement"),
 S("l5_population_baseline", "Population baseline: age- and sex-specific incidence per cancer (registry level, no individual factors; capped at PRIOR by policy rule 4)", "model", "PRIOR", "C", ["l2_colorectal"], ["SEER age-incidence"], ["baseline hazard per cancer"], "reproduces registry curves", ["C-085"], "registry tables per cancer type"),
]
for c in CANCERS:
    L5.append(S(f"l5_risk_{c}", f"Risk model card: {c.replace('_',' ')} (inputs, model class, validation requirements, outputs with uncertainty)", "model card", "EMPTY", "na", ["l5_validation_framework", "l5_population_baseline", f"l2_{c}"], req=f"cohort with exposures, family history, biomarkers and incident {c.replace('_',' ')} for a model card"))
L6 = [
 D("l6_evidence_grading", "Evidence grading and decision framework: effect, certainty, harm, overdiagnosis, absolute risk change, equity", "framework", [], ["effect sizes with certainty"], ["graded item"], "every item shows benefits and harms at equal weight", ["layers/POLICY.md"]),
 S("l6_tobacco_alcohol", "Behaviour: tobacco and alcohol", "behaviour domain", "EMPTY", "na", ["l6_evidence_grading"]),
 S("l6_diet_weight_activity", "Behaviour: diet, body weight, physical activity", "behaviour domain", "EMPTY", "na", ["l6_evidence_grading"]),
 S("l6_environment_occupation_sun", "Environment, occupation, radiation and sun exposure", "behaviour domain", "EMPTY", "na", ["l6_evidence_grading"]),
 S("l6_infection_vaccination", "Infection control and vaccination (HPV, HBV, H. pylori)", "behaviour domain", "EMPTY", "na", ["l6_evidence_grading"]),
 S("l6_screening_programmes", "Screening programmes and surveillance schedules by risk stratum", "programme", "EMPTY", "na", ["l6_evidence_grading", "l4_screening_tests", "l5_validation_framework"]),
 S("l6_chemoprevention", "Chemoprevention (aspirin, others): benefit and harm by age and risk, no personal advice", "programme", "PRIOR", "L", ["l6_evidence_grading", "l3_repurposed_aspirin_nsaid"], ["trials"], ["balanced evidence sheet"], "benefit and bleeding at equal weight", ["docs/ASPIRINE-NON-CONCLUANT.md", "X-011"]),
 S("l6_stratified_pathways", "Stratified prevention and detection pathways driven by layer 5 risk (specification only until validated)", "programme", "EMPTY", "na", ["l5_validation_framework", "l6_screening_programmes"]),
]
INTAKE = [
 D("intake_cohort_template", "Template to register a new cohort: design, population, exposures, biospecimens, outcomes, consent and governance, which slots it can fill", "template", [], ["cohort description"], ["registered cohort entry in layers/intake/COHORTS.psv"], "every field filled and the slots it would fill named"),
 D("intake_protocol_template", "Template to propose a new data-collection protocol or trial (target slot, estimand, sample size from a P0 style preflight, endpoints, harms, ethics)", "template", [], ["target slot"], ["protocol draft"], "estimand and power stated before collection"),
 D("intake_analysis_request", "Template to request an analysis (question, slot, data, method, pre-registered rule, refuting outcome)", "template", [], ["question"], ["analysis request"], "rule and refuting row frozen before data are opened"),
 S("intake_active_design", "Value-of-information ranking of which new data would most reduce uncertainty across the layers (Bayesian experimental design, active learning)", "method", "EMPTY", "na", ["intake_cohort_template"]),
 S("intake_privacy_federated", "Privacy and governance: federated analysis, differential privacy, synthetic fixtures, data-use agreements", "framework", "EMPTY", "na"),
]
M = {"L1_general_biology": ("General biological model", "Generic mechanistic scaffold of carcinogenesis shared by all cancers", L1),
     "L2_cancer_organ_models": ("Cancer-type and organ models", "How cancer arises and progresses by type and organ, built on layer 1", L2),
     "L3_treatments": ("Treatment layer", "Conventional, traditional and alternative treatments as levers on the models, with evidence and harms", L3),
     "L4_diagnostics_biomarkers": ("Diagnostics and biomarkers", "Which tests, biomarkers and analyses exist, what they measure, how well, at what cost", L4),
     "L5_risk_estimation": ("Risk estimation per cancer", "Specifications and validation rules for cancer-specific probability models; no personal risk before validation", L5),
     "L6_prevention_early_detection": ("Prevention and early detection", "Evidence-graded behaviours and screening pathways, specification only until layer 5 is validated", L6),
     "intake": ("Data intake", "How new cohorts, assays, protocols and analyses enter the layers", INTAKE)}
for d, (title, purpose, slots) in M.items():
    p = ROOT / "layers" / d / "manifest.json"
    if p.exists():
        print("exists, skipped:", p); continue
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(dict(layer=d, title=title, version="0.1.0", purpose=purpose, slots=slots), indent=1, ensure_ascii=False) + "\n")
print("seeded")
