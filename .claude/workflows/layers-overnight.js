export const meta = {
  name: 'layers-overnight',
  description: 'G-L: fill the six cancer-model layers and the data-intake layer (cards, sources, slot updates), merge mechanically, critique with three independent lenses, repair, completeness round, record',
  whenToUse: 'Run to progress track G-L (program/LAYERS-GOAL.md, loop program/LOOP-LAYERS.md). args: {date: "YYYY-MM-DD", rounds: 2}',
  phases: [
    { title: 'Fill', detail: '5 cancer-group agents (L2, L4, L5, L6 cards) and 7 cross-cutting agents (L1, L3, L4, L5, L6, intake, ML methods)' },
    { title: 'Merge', detail: 'apply_updates.py with rollback, validator must say ACCEPTED' },
    { title: 'Critique', detail: 'overclaim and policy, citation honesty, scientific red team' },
    { title: 'Repair', detail: 'apply accepted findings through updates' },
    { title: 'Complete', detail: 'completeness critic, targeted second round on named gaps' },
    { title: 'Record', detail: 'results/layers_night_<date>.md' },
  ],
}

const DATE = (args && args.date) || 'undated'
const ROUNDS = (args && args.rounds) || 2

const CONTEXT = `Repository /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics. Track G-L. Read first: layers/POLICY.md (binding), program/LAYERS-GOAL.md, program/LOOP-LAYERS.md, layers/STATUS.md, the manifest of your layer(s) layers/<layer>/manifest.json, layers/core/validate.py (what the validator checks), and the repository material relevant to your unit (docs/MODELE-BIOLOGIQUE.md, docs/TRAITEMENTS-PAR-CANCER.md, docs/TRAITEMENTS-ALTERNATIFS.md, docs/litterature-par-cancer/, docs/litterature-alternatifs/, docs/IMMUNITE-FACTEURS.md, program/MODEL.md, program/TREATMENT-GOAL.md, cellmodel/tissues.json, program/CLAIMS.psv, MANIFESTO.md).
Hard rules: research infrastructure and hypothesis generation only. No diagnosis, no treatment advice, no dose, no personal risk figure, no instruction to a person, in English or French (phrases like "you should take", "we recommend patients", "cures cancer", "take 100 mg" are validator faults). Never invent a reference or a number: a citation counts only if you retrieved it in this run with the PubMed or other literature tools (use ToolSearch to load them); something remembered but not retrieved is written "recalled, unretrieved" with tier X. Abstract-only reading is stated as such. Keep a retrieval log results/layers_retrieval/<your unit>.psv (pmid|what you read: abstract or full text|the claim it supports|file), one line per identifier you cite; the validator checks every cited PMID against PubMed (layers/CITATIONS.psv), so an invented identifier is caught. Tiers: A kernel-checked, C computed and audited, L cited and retrieved, X unverified. You may write ONLY: your own files under layers/ named in your unit, results/layers_updates/<unit>.json, results/layers_*, sim/layers_*. Never edit a manifest.json (slot changes go through your updates file), never edit layers/POLICY.md, layers/core/*, program/*, protocol/*, never touch git (no add, commit, push), never write to program/CLAIMS.psv. Run python as "python3 -P script".
Updates file format: a JSON list of objects {"layer": "<layer dir name>", "id": "<slot id>", plus any of: title, kind, status, tier, evidence (list of repository paths, "PMID:<number>" or "DOI:<doi>" strings or ledger ids), inputs_needed (list), outputs (list), acceptance (string), next_data_request (string), depends_on (list of existing slot ids)}. Existing slots keep their id; new slots need title, kind, depends_on. Status you may set: DESIGNED (inputs_needed, outputs and acceptance filled and meaningful) or PRIOR (at least two retrieved sources in evidence, each recorded with its tier in a card or file you wrote, plus the repository paths of those files). Never set FITTED or above. Never lower a status. A slot with status_cap in its manifest entry is locked by the owner: never try to raise it. Update files under results/layers_updates/applied/ are already merged and are never applied again (LL-10). An honest EMPTY or DESIGNED beats a PRIOR with weak sources. Dependencies must reference slot ids that exist. When done, check your updates by copying nothing: run "python3 -P layers/core/apply_updates.py <your file>" ONLY IF you are told you are the merge agent; otherwise validate by reading layers/core/validate.py and re-reading your file. Return the structured result.
Writing style: English files for layers (the repository convention), short sentences, tables where they help, every card starts with "Drafted ${DATE} by a language model, not reviewed by a human." and states sources with their tier.`

const FILL_RESULT = {
  type: 'object',
  properties: {
    unit: { type: 'string' },
    files: { type: 'array', items: { type: 'string' } },
    updates_file: { type: 'string' },
    slots_touched: { type: 'number' },
    citations_retrieved: { type: 'number' },
    citations_recalled_unretrieved: { type: 'number' },
    blocked: { type: 'array', items: { type: 'string' } },
    gaps: { type: 'array', items: { type: 'string' } },
  },
  required: ['unit', 'files', 'updates_file', 'slots_touched', 'citations_retrieved', 'citations_recalled_unretrieved', 'blocked', 'gaps'],
}
const MERGE_RESULT = {
  type: 'object',
  properties: { verdict: { type: 'string' }, slots: { type: 'number' }, notes: { type: 'array', items: { type: 'string' } }, faults: { type: 'array', items: { type: 'string' } } },
  required: ['verdict', 'slots', 'notes', 'faults'],
}
const FINDINGS = {
  type: 'object',
  properties: {
    lens: { type: 'string' },
    findings: { type: 'array', items: { type: 'object', properties: {
      file: { type: 'string' }, problem: { type: 'string' }, severity: { type: 'string', enum: ['blocking', 'important', 'minor'] }, fix: { type: 'string' }, slot: { type: 'string' } },
      required: ['file', 'problem', 'severity', 'fix', 'slot'] } },
    checked: { type: 'array', items: { type: 'string' } },
  },
  required: ['lens', 'findings', 'checked'],
}
const COMPLETE = {
  type: 'object',
  properties: {
    gaps: { type: 'array', items: { type: 'object', properties: {
      unit: { type: 'string' }, layer: { type: 'string' }, what_is_missing: { type: 'string' }, why_it_matters: { type: 'string' } },
      required: ['unit', 'layer', 'what_is_missing', 'why_it_matters'] } },
    complete: { type: 'boolean' },
  },
  required: ['gaps', 'complete'],
}

const GROUPS = [
  { unit: 'cancers_a', cancers: ['colorectal', 'lung', 'breast', 'prostate'] },
  { unit: 'cancers_b', cancers: ['pancreas', 'liver', 'stomach', 'oesophagus'] },
  { unit: 'cancers_c', cancers: ['ovary', 'endometrium', 'cervix', 'bladder'] },
  { unit: 'cancers_d', cancers: ['kidney', 'thyroid', 'melanoma', 'head_neck'] },
  { unit: 'cancers_e', cancers: ['glioma', 'leukaemia', 'lymphoma', 'myeloma'] },
]

const cancerPrompt = (g, extra) => `${CONTEXT}

UNIT ${g.unit}: cancers ${g.cancers.join(', ')}. For EACH cancer write four cards, one file each (create directories as needed):
1. layers/L2_cancer_organ_models/cards/<cancer>.md: how it arises and behaves: cell of origin and organ, usual driver and epigenetic programmes (generic, retrieved), established exposures with attributable fractions where retrieved, age and sex pattern, stage structure, subtypes that behave differently, how each maps to the layer-1 parameters (r initiation, g net growth, rho conversion, clearance, lag) and which part of that mapping is assumption, what data would fill the slot, what would refute the mapping. If the repository already holds a fit or a doc for this cancer, link it by path and keep its tier.
2. layers/L4_diagnostics_biomarkers/cards/<cancer>.md: established screening or diagnostic modalities, biomarkers, molecular tests and imaging, with intended use, reported performance (retrieved, abstract-only marked), limits, false-positive and overdiagnosis issues, emerging liquid-biopsy approaches with their evidence status.
3. layers/L5_risk_estimation/cards/<cancer>.md: model card specification for a cancer-specific probability model: candidate inputs (established risk factors, family history, genetic scores, exposures, biomarkers), existing published risk models by name with their validation status as retrieved (never present them as validated for this repository), proposed model class from layers/L5_risk_estimation methods, validation requirements (calibration, discrimination, subgroup, external, decision-curve), outputs with uncertainty, the data needed, and the explicit statement that no personal risk is produced before VALIDATED_EXTERNAL.
4. layers/L6_prevention_early_detection/cards/<cancer>.md: evidence-graded prevention and early-detection items for this cancer: modifiable factors, vaccination or infection control where relevant, screening programmes, chemoprevention; for each: size of effect on incidence or mortality as retrieved with its certainty, harms at equal weight (overdiagnosis, false positives, bleeding, anxiety), who it applies to as studied, and the limits. Population-level wording only; never "you should".
Also write results/layers_updates/${g.unit}.json with updates for slots l2_<cancer>, and NEW slots l4_<cancer> (kind "cancer card", depends_on ["l4_ontology"]), l6_<cancer> (kind "cancer card", depends_on ["l6_evidence_grading"]) and existing l5_risk_<cancer>; each with evidence listing the card path and the retrieved PMIDs ("PMID:123456"), status DESIGNED or PRIOR per the rules, inputs_needed, outputs, acceptance, next_data_request. Leave l2_colorectal's status as it is (FITTED, do not touch status or tier) but add the card path to its evidence. Aim for depth on retrieved evidence over breadth of unretrieved claims; at least 3 retrieved sources per cancer in total across the four cards where the literature exists.${extra || ''}`

const CROSS = [
  { unit: 'l1', prompt: `UNIT l1 (layer L1_general_biology): write layers/L1_general_biology/README.md (scope, state variables, interfaces to layers 2, 3 and 5, how a new mechanism is added and tested, what the existing C2 core does and does not claim, link program/MODEL.md and cellmodel/), layers/L1_general_biology/ONTOLOGY.md (hallmarks and pathways mapped to model parameters r, g, rho, clearance, lag, with retrieved sources and an assumption flag per mapping), layers/L1_general_biology/EPIGENETICS.md (methylation maintenance and drift, PRC2 spreading, clocks, field cancerisation, clonal haematopoiesis: what is established, what is a hypothesis, what each would add to the clonal core), layers/L1_general_biology/HYBRID_ML.md (how to embed neural or universal differential equations, simulation-based inference and Bayesian calibration around the mechanistic core without breaking the limits; identifiability traps). Also a small runnable sketch sim/layers_l1_hybrid_sketch.py (stdlib and numpy only, with --selftest, synthetic data, labelled a sketch) showing a simulation-based inference recovery of g from synthetic age-incidence data using the closed-form core in cellmodel/clonal_expansion.py; the self-test must pass. Updates file results/layers_updates/l1.json for the l1_* slots.` },
  { unit: 'l3', prompt: `UNIT l3 (layer L3_treatments): write layers/L3_treatments/README.md (scope, the lever taxonomy, how an effect is mapped to a lever and what refutes the mapping, harm channel, how interactions and resistance are handled), layers/L3_treatments/LEVERS.md (table: treatment family, example agents, model lever, time pattern, evidence level, harms), and one file per family under layers/L3_treatments/families/ for: surgery, radiotherapy, chemotherapy, targeted and hormonal, immunotherapy and cell therapy, traditional plant and traditional medicine systems (TCM, Ayurveda, others) including dangerous preparations and herb-drug interactions, diets and fasting and energy restriction, exercise, mind-body and sophrology and acupuncture, repurposed drugs, supportive care, combinations and interactions, resistance and evolutionary therapy. Use and cite the repository's own reviews (docs/TRAITEMENTS-PAR-CANCER.md, docs/TRAITEMENTS-ALTERNATIFS.md, docs/litterature-*/) and retrieve further sources; keep conventional, traditional and alternative at equal rigour, harms at equal weight with benefits; no ranking of treatments for patients. Updates file results/layers_updates/l3.json for l3_* slots.` },
  { unit: 'l4', prompt: `UNIT l4 (layer L4_diagnostics_biomarkers, cross-cutting; the per-cancer cards belong to other agents): write layers/L4_diagnostics_biomarkers/README.md (scope, ontology fields: analyte, matrix, method, analytic validity, clinical validity, clinical utility, intended use, sensitivity, specificity, predictive values by prevalence, cost, evidence tier), layers/L4_diagnostics_biomarkers/CATALOGUE.md (modalities and biomarker classes: imaging, endoscopy, cytology, histopathology, immunohistochemistry, germline testing, somatic panels, MSI and HRD and TMB, serum markers, ctDNA, cfDNA methylation and fragmentomics, multi-cancer early detection, digital pathology and radiomics, wearable and breath tests as emerging), layers/L4_diagnostics_biomarkers/ANALYSES.md (analysis pipelines for new data: QC, batch effects, survival analysis, calibration, decision-curve, biomarker discovery without leakage, multiple testing, reproducibility), layers/L4_diagnostics_biomarkers/PANEL_DESIGN.md (value of information, test ordering, cost and harm, link sim/biomarker_panel.py). Include the base-rate arithmetic (predictive value versus prevalence) with a small worked synthetic table computed by a script sim/layers_l4_ppv_table.py with --selftest. Updates file results/layers_updates/l4.json for l4_* cross-cutting slots.` },
  { unit: 'l5', prompt: `UNIT l5 (layer L5_risk_estimation, cross-cutting; the per-cancer model cards belong to other agents): write layers/L5_risk_estimation/README.md (scope, model-card schema, release gate), layers/L5_risk_estimation/METHODS.md (methods stack with when to use, data needs, failure modes and the validation each needs: multistate and competing risks, penalised Cox, random survival forests, gradient boosting, deep survival, Bayesian hierarchical, mechanistic-ML hybrids, conformal prediction, causal estimation and target trial emulation, Mendelian randomisation, polygenic scores and their ancestry transfer problems, foundation-model embeddings from omics or pathology, federated training; with retrieved sources), layers/L5_risk_estimation/VALIDATION.md (TRIPOD+AI, PROBAST+AI, calibration, discrimination, decision-curve analysis, subgroup and fairness checks, temporal and external validation, drift monitoring, what is reported, the release gate that matches policy rule 4), layers/L5_risk_estimation/MODEL_CARD_TEMPLATE.md and VALIDATION_CARD_TEMPLATE.md. Also a runnable sketch sim/layers_l5_calibration_sketch.py (numpy only, --selftest, synthetic data) computing calibration slope, Brier score and a conformal interval on synthetic risk predictions, self-test must pass. Updates file results/layers_updates/l5.json for l5_validation_framework and l5_methods_stack (DESIGNED or PRIOR).` },
  { unit: 'l6', prompt: `UNIT l6 (layer L6_prevention_early_detection, cross-cutting; per-cancer cards belong to other agents): write layers/L6_prevention_early_detection/README.md (scope, grading scheme, the rule that items are population-level evidence and never personal instructions, how layer 5 strata would drive pathways once validated), layers/L6_prevention_early_detection/GRADING.md (effect, certainty, harms and overdiagnosis, absolute versus relative change, number needed to screen, equity and access, time to benefit), and one file per domain under layers/L6_prevention_early_detection/domains/: tobacco, alcohol, diet and body weight, physical activity and sedentary time, sun and radiation and environment and occupation, infection and vaccination, screening programmes and surveillance schedules, chemoprevention (reuse docs/ASPIRINE-NON-CONCLUANT.md and the aspirin reviews in results/ with their abstract-only caveats), sleep and shift work and stress as hypotheses with weak evidence, supplements. Each domain: evidence retrieved, certainty, harms, populations studied, what remains unknown. Updates file results/layers_updates/l6.json for l6_* cross-cutting slots.` },
  { unit: 'intake', prompt: `UNIT intake (layers/intake): build the door through which new data enters. Write layers/intake/README.md (how a cohort, an assay, a protocol or an analysis request becomes a slot update; the order: request, registration, data governance check, preflight power, frozen rule, data, ledger), layers/intake/COHORTS.psv (header: id|name|design|population|n|exposures|biospecimens|outcomes|follow_up|access|governance|slots_it_could_fill|status|source; fill with real cohorts you retrieved information about, e.g. UK Biobank, NHANES, Nurses' Health Study, EPIC, PLCO, NLST, WHI, SEER-linked, ASPREE, VITAL and others you can source, status "candidate", access stated as publicly documented only, no claim of permission), layers/intake/PROTOCOL_TEMPLATE.md, layers/intake/ANALYSIS_REQUEST_TEMPLATE.md, layers/intake/DATA_REQUESTS.psv (generated from layers/STATUS.md open requests: id|slot|what|why|candidate_sources|priority), layers/intake/GOVERNANCE.md (consent, de-identification, no identifiers committed, data-use agreements, federated and differential-privacy options, synthetic fixtures; no legal advice), layers/intake/ACTIVE_DESIGN.md (value-of-information ranking of data requests: Bayesian experimental design, expected information gain, cost; define the score and compute it for the open requests with a script sim/layers_intake_voi.py that reads layers/intake/DATA_REQUESTS.psv, writes layers/intake/VOI_RANKING.md and has --selftest; state that scores are heuristic until priors exist). Updates file results/layers_updates/intake.json for intake_* slots.` },
  { unit: 'ml', prompt: `UNIT ml (cross-cutting): write layers/ML_METHODS.md, a catalogue of the most current methods available for this problem class, each with: what it does, which layer and slot it serves, data it needs, strengths, documented failure modes, a retrieved source (PubMed, bioRxiv, alphaXiv or other connected search tools; prefer 2023 to 2026 sources), and the first small experiment that would test its usefulness in this repository on synthetic data. Cover: mechanistic-ML hybrids and neural or universal ODEs, simulation-based inference and amortised Bayesian inference, state-space and multistate models, deep and random survival models, causal ML and target trial emulation, conformal prediction and calibration, foundation models for pathology and omics and their reliability, cfDNA methylation and fragmentomics classifiers for early detection and their false-positive and spectrum-bias problems, multimodal EHR models, LLM agents for literature synthesis with verification (and their hallucination risk), Bayesian optimal experimental design and active learning, federated learning and differential privacy, uncertainty quantification and out-of-distribution detection, digital twins. End with a table mapping each method to layers and to the order in which the repository should try them. No performance claim you did not retrieve. Updates file results/layers_updates/ml.json: it may only add evidence to existing slots l1_ml_hybrid_scaffold, l5_methods_stack and l4_biomarker_panel_design (append, never remove existing evidence: read the manifest first and send the full merged evidence list).` },
]

const results = { fill: [], rounds: [] }
let gaps = []

const fillAll = async (round, only) => {
  const units = []
  for (const g of GROUPS) units.push({ key: g.unit, prompt: cancerPrompt(g, round > 1 ? `\nRound ${round}: ONLY address these named gaps and write results/layers_updates/${g.unit}_r${round}.json: ${JSON.stringify(only[g.unit] || [])}` : '') })
  for (const c of CROSS) units.push({ key: c.unit, prompt: `${CONTEXT}\n\n${c.prompt}${round > 1 ? `\nRound ${round}: ONLY address these named gaps (extend existing files, never overwrite sound content) and write results/layers_updates/${c.unit}_r${round}.json: ${JSON.stringify(only[c.unit] || [])}` : ''}` })
  const todo = round > 1 ? units.filter(u => (only[u.key] || []).length) : units
  log(`round ${round}: ${todo.length} fill units${round > 1 ? ' (gap-driven)' : ''}`)
  const out = await parallel(todo.map(u => () => agent(u.prompt, { label: `fill:${u.key}:r${round}`, phase: 'Fill', schema: FILL_RESULT })))
  return out.filter(Boolean)
}

for (let round = 1; round <= ROUNDS; round++) {
  phase('Fill')
  const only = {}
  for (const g of gaps) { (only[g.unit] = only[g.unit] || []).push(g.what_is_missing) }
  const filled = await fillAll(round, only)
  results.fill.push(...filled)
  log(`round ${round}: filled ${filled.length}; retrieved citations ${filled.reduce((a, f) => a + f.citations_retrieved, 0)}; blocked ${filled.filter(f => f.blocked.length).length}`)

  phase('Merge')
  const merge = await agent(`${CONTEXT}

You are the MERGE agent. First run python3 -P sim/layers_citation_audit.py --fetch (it refreshes layers/CITATIONS.psv from PubMed; report NOT FOUND and RETRACTED lines and have the claim removed or the retraction named in the file that cites it). Run: python3 -P layers/core/apply_updates.py results/layers_updates/*.json (all update files present; if the call says REJECTED the manifests were rolled back and the fault lines name the slot and the file). Read the faults. If REJECTED: for each fault, open the update file that caused it and fix THAT FILE only (never a manifest; never invent evidence: if a PRIOR lacks sources, lower that update's status to DESIGNED; if DESIGNED lacks inputs, outputs or acceptance, fill them from the card; if a path in evidence does not exist, remove it or write the file's path correctly), then rerun until ACCEPTED, at most 6 attempts. Also run python3 -P layers/core/validate.py --selftest and every sim/layers_*.py with --selftest and report. Return verdict ACCEPTED or REJECTED, slot count, notes, remaining faults.`,
    { label: `merge:r${round}`, phase: 'Merge', schema: MERGE_RESULT, effort: 'high' })
  log(`round ${round}: merge ${merge && merge.verdict}`)

  phase('Critique')
  const LENSES = [
    { key: 'overclaim', prompt: `Lens OVERCLAIM AND POLICY. Read layers/POLICY.md, then audit every file under layers/ (cards, READMEs, domains, families) and layers/core/. Look for: any sentence that a reader could take as advice, a diagnosis, a dose, a personal risk, a recommendation to a person or a patient group, a cure or a ranking of treatments; statuses higher than the evidence in the file supports; layer 5 or 6 text that reads as a released output; harms missing next to benefits; alternative or traditional treatments treated with less or more rigour than conventional ones; numbers without a tier. Also read results/layers_updates/*.json and the manifests for status inflation.` },
    { key: 'citations', prompt: `Lens CITATION HONESTY. For a sample of at least 40 citations across all layers (every PMID or DOI that supports a number or a claim: prefer the ones carrying a quantitative claim), retrieve the record with the PubMed tools (or other connected literature tools) and check: does it exist, does the title and year match what the card says, does the abstract support the stated number or claim, is it correctly tagged abstract-only, is the study type right (randomised, cohort, model). Report every mismatch, every unretrievable identifier (treat as probable fabrication), and every claim labelled retrieved that is not. Also check that "recalled, unretrieved" items are tagged X.` },
    { key: 'science', prompt: `Lens SCIENTIFIC RED TEAM. Read layers/L1, L2, L3 and the cross-cutting L4 to L6 content as a sceptical oncologist and epidemiologist would: wrong or outdated mechanism, a major cancer or treatment modality or screening test missing, mapping of treatments to model levers that is circular or unidentifiable, double counting of the same trial, confusion between association and causation, overdiagnosis and lead-time bias ignored, polygenic-score ancestry limits ignored, the layer-1 parameters over-interpreted (the fitted g is not a division rate, see program/TREATMENT-GOAL.md section 2), ML claims beyond the retrieved evidence. Judge the sketches in sim/layers_*.py: do their self-tests test anything real.` },
  ]
  const crit = (await parallel(LENSES.map(l => () => agent(`${CONTEXT}\n\nYou are an independent critic. Do not trust the authors' summaries. ${l.prompt} Write nothing except findings (you may create throwaway copies in your scratch directory). Return the structured findings; severity blocking means a policy or honesty breach, important means a substantive scientific or structural defect, minor otherwise; slot is the slot id concerned or "none".`,
    { label: `critic:${l.key}:r${round}`, phase: 'Critique', schema: FINDINGS, effort: 'high' })))).filter(Boolean)
  const all = crit.flatMap(c => c.findings.map(f => ({ ...f, lens: c.lens })))
  log(`round ${round}: findings ${all.length} (blocking ${all.filter(f => f.severity === 'blocking').length}, important ${all.filter(f => f.severity === 'important').length})`)

  phase('Repair')
  const repair = await agent(`${CONTEXT}

You are the REPAIR agent. Findings from three independent critics: ${JSON.stringify(all)}.
For each blocking and important finding: verify it yourself against the file; if real, fix it by editing the card or document (you may edit any file under layers/ except POLICY.md and layers/core/*, and sim/layers_*.py; never a manifest), and for status or evidence problems write results/layers_updates/repair_r${round}.json (lowering a status is not possible through updates: for an inflated PRIOR or DESIGNED list the slot in your return value as "needs owner decision to lower" and add a visible note at the top of its card). If a finding is wrong, say why. Unretrievable or mismatched citations: remove the claim or mark it "recalled, unretrieved, tier X"; never replace it with a guessed identifier. Then run python3 -P layers/core/apply_updates.py results/layers_updates/*.json until ACCEPTED (max 6 attempts; on REJECTED fix the update file, never a manifest). Return verdict, slot count, notes (what was fixed, what was rejected as wrong, what needs the owner), remaining faults.`,
    { label: `repair:r${round}`, phase: 'Repair', schema: MERGE_RESULT, effort: 'high' })
  log(`round ${round}: repair ${repair && repair.verdict}`)
  results.rounds.push({ round, merge, findings: all, repair })

  phase('Complete')
  const comp = await agent(`${CONTEXT}

You are the COMPLETENESS critic after round ${round}. Read layers/STATUS.md, all manifests and the files under layers/. Against the owner's request in program/LAYERS-GOAL.md (six layers; conventional, traditional and alternative treatments; diagnostics, biomarkers and analyses; cancer-specific probability models; prevention and early detection; invitation of new data, analyses, cohorts and protocols; latest ML and AI approaches; autonomous overnight loop) name what is still missing or too thin: cancers or modalities absent, slots with no card, cross-layer interfaces undefined, intake routes unusable, cancer types of high burden not in the list (check against global cancer burden), ML families uncovered. Each gap names the unit that should fill it (cancers_a to cancers_e, l1, l3, l4, l5, l6, intake or ml), the layer and what is missing. Be concrete and limited to at most 10 gaps that matter most. complete=true only if nothing important is missing.`,
    { label: `complete:r${round}`, phase: 'Complete', schema: COMPLETE, effort: 'high' })
  gaps = (comp && comp.gaps) || []
  log(`round ${round}: completeness gaps ${gaps.length}, complete ${comp && comp.complete}`)
  results.rounds[results.rounds.length - 1].completeness = comp
  if (!gaps.length || (comp && comp.complete)) break
  if (round === ROUNDS) log(`round cap reached with ${gaps.length} gaps left (listed in the record): ${gaps.map(g => g.unit + ': ' + g.what_is_missing).join(' | ')}`)
}

phase('Record')
await agent(`${CONTEXT}

Write results/layers_night_${DATE}.md (English): what ran, counts by status per layer (run python3 -P layers/core/validate.py and copy layers/STATUS.md), the files created per unit, citations retrieved versus recalled-unretrieved (from the fill results), critic findings kept, fixed and rejected, gaps left, ledger-worthy items (do not write ledger rows), open owner gates from program/LAYERS-GOAL.md, and a "what to do next" list in priority order. Data: ${JSON.stringify(results)}. Facts only, no praise, state failures. Also add one short dated section to LL.md only if something went wrong that a future run should avoid (otherwise do not touch LL.md).`,
  { label: 'record', phase: 'Record', effort: 'medium' })

return { filled: results.fill.length, rounds: results.rounds.map(r => ({ round: r.round, merge: r.merge && r.merge.verdict, repair: r.repair && r.repair.verdict, findings: r.findings.length, gaps: (r.completeness && r.completeness.gaps || []).length })) }
