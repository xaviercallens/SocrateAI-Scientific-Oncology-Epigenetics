export const meta = {
  name: 'layers-gl3',
  description: 'G-L GL3: machine-checkable interface schemas between layers (with a checker and synthetic fixtures) and per-cancer treatment cards for the ten highest-burden cancers; merge, two critics, repair, record',
  whenToUse: 'After layers-overnight. args: {date: "YYYY-MM-DD"}',
  phases: [
    { title: 'Build', detail: 'schemas and checker; five treatment-card agents with disjoint files' },
    { title: 'Merge', detail: 'apply_updates in a stated order, validator ACCEPTED' },
    { title: 'Critique', detail: 'overclaim and citation honesty; science and schema red team' },
    { title: 'Repair', detail: 'fix verified findings' },
    { title: 'Record', detail: 'results/layers_gl3_<date>.md' },
  ],
}

const DATE = (args && args.date) || 'undated'

const CONTEXT = `Repository /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics. Track G-L, milestone GL3. Read first: layers/POLICY.md (binding), program/LAYERS-GOAL.md, program/LOOP-LAYERS.md, layers/STATUS.md, results/layers_night_2026-11-28.md (what the previous night did, its failures and gaps), LL.md entry LL-9 (give parallel units disjoint file names; never overwrite a file you did not create: test for existence first and append a section), layers/L3_treatments/README.md, LEVERS.md, families/, the manifests under layers/*/manifest.json, layers/core/validate.py.
Hard rules: research infrastructure and hypothesis generation only. No diagnosis, treatment advice, dose, personal risk figure or instruction to a person, in English or French (the validator lints this; negation must sit within 40 characters; quoted guideline wording needs a source tag). A citation counts only if you retrieved it in this run with the PubMed or other literature tools (use ToolSearch to load them); remembered but unretrieved is written "recalled, unretrieved" tier X. Abstract-only reading is stated. Keep a retrieval log results/layers_retrieval/<your unit>.psv (pmid|what you read: abstract or full text|the claim it supports|file), one line per identifier you cite; the validator checks every cited PMID against PubMed (layers/CITATIONS.psv), so an invented identifier is caught. Tiers: A, C, L (cited and retrieved), X. You may write ONLY the files named in your unit, results/layers_updates/<your unit>.json, results/layers_gl3_* and sim/layers_*. Never edit a manifest.json, layers/POLICY.md, layers/core/*, program/*, protocol/*, program/CLAIMS.psv; never run git. Run python as "python3 -P script". Updates file format: JSON list of {"layer","id", optional title, kind, status, tier, evidence (repository paths, "PMID:<n>", "DOI:<d>", ledger ids; at least two entries for PRIOR), inputs_needed, outputs, acceptance, next_data_request, depends_on}. You may set DESIGNED or PRIOR only (PRIOR needs two retrieved sources recorded in a card you wrote); never FITTED; statuses cannot be lowered by updates; a slot with status_cap is locked by the owner and is never raised; files under results/layers_updates/applied/ are already merged and never applied again (LL-10). Files start with "Drafted ${DATE} by a language model, not reviewed by a human."`

const RESULT = {
  type: 'object',
  properties: { unit: { type: 'string' }, files: { type: 'array', items: { type: 'string' } }, updates_file: { type: 'string' }, citations_retrieved: { type: 'number' }, citations_unretrieved: { type: 'number' }, blocked: { type: 'array', items: { type: 'string' } }, notes: { type: 'string' } },
  required: ['unit', 'files', 'updates_file', 'citations_retrieved', 'citations_unretrieved', 'blocked', 'notes'],
}
const MERGE = { type: 'object', properties: { verdict: { type: 'string' }, slots: { type: 'number' }, notes: { type: 'array', items: { type: 'string' } }, faults: { type: 'array', items: { type: 'string' } } }, required: ['verdict', 'slots', 'notes', 'faults'] }
const FINDINGS = {
  type: 'object',
  properties: { lens: { type: 'string' }, findings: { type: 'array', items: { type: 'object', properties: { file: { type: 'string' }, problem: { type: 'string' }, severity: { type: 'string', enum: ['blocking', 'important', 'minor'] }, fix: { type: 'string' }, slot: { type: 'string' } }, required: ['file', 'problem', 'severity', 'fix', 'slot'] } }, checked: { type: 'array', items: { type: 'string' } } },
  required: ['lens', 'findings', 'checked'],
}

// Top burden cancers that already have L2 slots; two per agent, disjoint files layers/L3_treatments/cards/<cancer>.md
const TREAT = [
  { unit: 'tx_a', cancers: ['lung', 'breast'] },
  { unit: 'tx_b', cancers: ['colorectal', 'prostate'] },
  { unit: 'tx_c', cancers: ['stomach', 'liver'] },
  { unit: 'tx_d', cancers: ['cervix', 'oesophagus'] },
  { unit: 'tx_e', cancers: ['pancreas', 'bladder'] },
]

const SCHEMAS = `UNIT schemas. Build the machine-checkable interface between layers, the gap the previous night named (layers/schemas/ was empty). Write: layers/schemas/README.md (what each contract is, who produces and consumes it, versioning), and JSON Schema (draft 2020-12) files layers/schemas/l1_params.schema.json (per-cancer parameter contract from layer 1 to layers 2 and 5: names r initiation, g net growth, rho conversion, clearance, lag, units, allowed ranges and priors as declared assumptions, source and tier, identifiability flag, endpoint it was fitted to: incidence versus death, per the warning that the fitted g is a death-endpoint net rate), l2_cancer_card.schema.json (front matter fields of the L2 cards), l3_treatment_entry.schema.json (treatment, family conventional or traditional or alternative or supportive, lever in the L3 taxonomy, evidence level, study type, effect with certainty, harms with equal weight, interactions, source with tier), l4_feature.schema.json (matching layers/L4_diagnostics_biomarkers/feature_dictionary.psv columns), l5_model_inputs.schema.json (feature ids that must exist in L4 and parameters that must exist in L1) and l5_model_outputs.schema.json (probability, horizon, interval, calibration status, release gate), l6_gate.schema.json (item, population as studied, certainty, harms, release status, refusal when the L5 slot is below VALIDATED_EXTERNAL). Then write sim/layers_schema_check.py (stdlib only, no jsonschema dependency: implement the small subset of JSON Schema you use, or use jsonschema if import works and fall back otherwise) that (1) validates the existing machine-readable files that match a contract (feature_dictionary.psv rows, results/layers_l1_germline_schema.json, any front matter you can parse), (2) cross-checks references: every feature id used by an L5 model-input file exists in the L4 dictionary, every parameter name exists in the L1 contract, every L6 gate names an L5 slot, (3) validates synthetic fixtures you write under layers/schemas/fixtures/ (at least two valid and four deliberately failing ones per contract, each failing for a stated reason) and reports each failing fixture as correctly rejected; --selftest must pass and must fail if a fixture that should be rejected is accepted. Do not invent real data: fixtures are labelled synthetic. Updates file results/layers_updates/schemas.json: add slots l1_param_contract, l3_entry_contract, l4_feature_contract, l5_io_contract, l6_gate_contract (kind "interface contract", DESIGNED, depends_on existing slots you read in the manifests) and a slot cross_layer_checker (kind "method", DESIGNED, evidence the script).`

const treatPrompt = (g) => `UNIT ${g.unit}: per-cancer treatment cards for ${g.cancers.join(', ')}. For EACH cancer write layers/L3_treatments/cards/<cancer>.md (create the directory if needed; if the file exists do not overwrite it, append a dated section): the treatment landscape for that cancer by family at EQUAL rigour: conventional (surgery, radiotherapy, systemic cytotoxic, targeted, hormonal, immunotherapy as applicable), traditional medicine and plant-based approaches, alternative approaches (diet, fasting, exercise, mind-body), supportive care, repurposed drugs. For each entry: line or setting as studied, study type, effect as retrieved with its certainty and tier, absolute versus relative change where available, harms at equal weight, interactions and dangerous preparations where documented, which layer-1 lever it would map to and whether that mapping is an assumption, and what refutes it; then a section "what the evidence does not show", a section on subtypes or biomarkers that change the picture (link to layers/L4 card of the same cancer), and the link to the L2 card. Population wording only: never a statement directed to a person. Use the repository reviews (docs/TRAITEMENTS-PAR-CANCER.md, docs/litterature-par-cancer/*, docs/litterature-alternatifs/*) and retrieve at least 6 further sources per cancer, preferring randomised trials, meta-analyses and guideline-forming phase 3 results from 2018 to 2026 (abstract-level; say so). Write results/layers_updates/${g.unit}.json with, per cancer, a NEW slot l3_<cancer> (layer L3_treatments, kind "cancer treatment card", depends_on ["l3_lever_taxonomy","l2_<cancer>"], evidence = the card path plus retrieved "PMID:<n>" ids, status DESIGNED or PRIOR per the rules, inputs_needed, outputs, acceptance, next_data_request).`

phase('Build')
const units = [{ key: 'schemas', prompt: `${CONTEXT}\n\n${SCHEMAS}` }, ...TREAT.map(g => ({ key: g.unit, prompt: `${CONTEXT}\n\n${treatPrompt(g)}` }))]
const built = (await parallel(units.map(u => () => agent(u.prompt, { label: `build:${u.key}`, phase: 'Build', schema: RESULT })))).filter(Boolean)
log(`built ${built.length}/${units.length}; retrieved ${built.reduce((a, b) => a + b.citations_retrieved, 0)}, unretrieved ${built.reduce((a, b) => a + b.citations_unretrieved, 0)}; blocked ${built.filter(b => b.blocked.length).length}`)

phase('Merge')
const merge = await agent(`${CONTEXT}

You are the MERGE agent. First run python3 -P sim/layers_citation_audit.py --fetch (it refreshes layers/CITATIONS.psv from PubMed; report NOT FOUND and RETRACTED lines and have the claim removed or the retraction named in the file that cites it). The update files of this milestone are results/layers_updates/schemas.json and results/layers_updates/tx_a.json to tx_e.json; earlier files are archived in results/layers_updates/applied/ and are NOT applied again. Stated merge order: run python3 -P layers/core/apply_updates.py results/layers_updates/schemas.json results/layers_updates/tx_a.json results/layers_updates/tx_b.json results/layers_updates/tx_c.json results/layers_updates/tx_d.json results/layers_updates/tx_e.json. If REJECTED the manifests were rolled back; read the faults, fix ONLY the offending update file (never a manifest, never invent evidence: lower an update's status to DESIGNED if its sources are not two retrieved ones; remove evidence paths that do not exist), rerun, at most 6 attempts. Then run python3 -P layers/core/validate.py --selftest, python3 -P sim/layers_schema_check.py --selftest and every sim/layers_*.py --selftest, and report. Verify that the dependency lists of slots touched by earlier replacement updates are still sensible (list any that point to a slot of a different layer purpose). Return verdict, slot count, notes, faults.`,
  { label: 'merge', phase: 'Merge', schema: MERGE, effort: 'high' })
log(`merge ${merge && merge.verdict}`)

phase('Critique')
const LENSES = [
  { key: 'honesty', prompt: `Lens OVERCLAIM, POLICY AND CITATION HONESTY. Audit layers/L3_treatments/cards/*.md and the schemas README: advice phrasing or rankings of treatments, traditional or alternative approaches judged with less or more rigour than conventional ones, harms missing, statuses above the evidence, numbers without tier. Then retrieve at least 40 of the cited identifiers (prefer those carrying a number) with the PubMed tools and check existence, title and year, that the abstract supports the stated effect and that the study type is right. Report every mismatch and every unretrievable identifier.` },
  { key: 'science', prompt: `Lens SCIENCE AND SCHEMA RED TEAM. As a sceptical oncologist: wrong or outdated standard of care for the setting described, missing major modality or line, confusing surrogate with survival endpoints, double counting of the same trial, lever mappings that are circular, subtype or biomarker splits missing. As an engineer: do the schemas actually reject what they should (try to build a failing example per contract in your scratch directory and run sim/layers_schema_check.py logic on it), are references cross-checked rather than assumed, do fixtures test anything, are the L1 parameter ranges declared as assumptions with the death-endpoint caveat.` },
]
const crit = (await parallel(LENSES.map(l => () => agent(`${CONTEXT}\n\nYou are an independent critic. Do not trust the authors' summaries. ${l.prompt} Write nothing except findings. Severity blocking means a policy or honesty breach, important a substantive defect, minor otherwise; slot is the slot id or "none".`,
  { label: `critic:${l.key}`, phase: 'Critique', schema: FINDINGS, effort: 'high' })))).filter(Boolean)
const all = crit.flatMap(c => c.findings.map(f => ({ ...f, lens: c.lens })))
log(`findings ${all.length} (blocking ${all.filter(f => f.severity === 'blocking').length}, important ${all.filter(f => f.severity === 'important').length})`)

phase('Repair')
const repair = await agent(`${CONTEXT}

You are the REPAIR agent. Findings from two independent critics: ${JSON.stringify(all)}.
Verify each blocking and important finding against the file; fix real ones by editing the cards, schemas, fixtures and sim/layers_*.py (never a manifest, never layers/core/*, POLICY); for status or evidence problems write results/layers_updates/repair_gl3.json (statuses cannot be lowered by updates: list such slots under "needs owner decision" and put a visible note at the top of their card). Unretrievable or mismatched citations: remove the claim or mark "recalled, unretrieved, tier X"; never guess an identifier. Then run python3 -P layers/core/apply_updates.py with the same file order as the merge step plus repair_gl3.json last, until ACCEPTED (max 6 attempts; fix the update file, never a manifest), then the self-tests. Return verdict, slot count, notes (fixed, rejected as wrong, for the owner), faults.`,
  { label: 'repair', phase: 'Repair', schema: MERGE, effort: 'high' })
log(`repair ${repair && repair.verdict}`)

phase('Record')
await agent(`${CONTEXT}

Write results/layers_gl3_${DATE}.md (English): what ran, counts by status (run python3 -P layers/core/validate.py and copy layers/STATUS.md), files per unit, citations retrieved versus unretrieved, critic findings kept, fixed and rejected, the schema checker results (fixtures correctly rejected per contract), failures and gaps, owner decisions needed, next steps in priority order. Data: ${JSON.stringify({ built, merge, findings: all, repair })}. Facts only, state failures; do not write ledger rows; touch LL.md only if something went wrong that a future run should avoid and is not already LL-9.`,
  { label: 'record', phase: 'Record', effort: 'medium' })

return { built: built.length, merge: merge && merge.verdict, repair: repair && repair.verdict, findings: all.length }
