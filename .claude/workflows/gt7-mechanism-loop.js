export const meta = {
  name: 'gt7-mechanism-loop',
  description: 'G-T7: design, build, hold-out test and refute extensions of cell model C2 that act on initiated clones; stop at a survivor or after the round cap',
  whenToUse: 'Run to progress track G-T7 of program/TREATMENT-GOAL.md section 9 (loop in program/LOOP-GT7.md). args: {rounds, date}',
  phases: [
    { title: 'Design', detail: 'propose mechanisms from the failures so far' },
    { title: 'Plan', detail: 'write the frozen list of forms before any build (TARGETS-V2.md section 4)' },
    { title: 'Build', detail: 'one agent per mechanism: script, selftest, fit on calibration only, then one hold-out read' },
    { title: 'Refute', detail: 'an independent agent tries to break each mechanism from code and log' },
    { title: 'Record', detail: 'round report' },
  ],
}

const ROUNDS = (args && args.rounds) || 2
const DATE = (args && args.date) || 'today'

const CONTEXT = `Repository /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics. Read first: program/TREATMENT-GOAL.md sections 1-2 and 9 (targets and pass rule FIXED; never edit that file), program/LOOP-GT7.md, program/TREATMENT-G-T1.md, protocol/AMENDMENTS.md sections G-T2 and G-T3, LL.md. Existing code to reuse as pattern: sim/cell_level_model.py (closed-form C2: Hcum, hazard, cumrate, piece, roots), sim/gt2_relax.py, sim/gt2_prediction.py, sim/gt3_aspirin_prediction.py, sim/e47_threshold_preflight.py (truth() = fitted E21 numbers). Fitted numbers: g 0.088, smoking multiplier on g x1.245, latency 5 y, never smokers/formers/current as in gt2_prediction.py (smoking from age 20).
Gap to close (claims C-069, C-070): growth-only action with fixed lag leaves ~80 % of the smoking excess at 10 years after stopping (published 36.9 %) and predicts aspirin cancer-death OR 0.925 from year 5 (published 0.63).
Hard rules: hypothesis generation only, no clinical claim, no treatment advice. Run python as "python3 -P script". Write ONLY new files named sim/gt7_<key>.py, results/gt7_<key>_log.txt, results/gt7_<key>_selftest.txt (and results/gt7_round<n>.md or results/gt7_round<n>_plan.md when asked); never edit or delete an existing file; never run git commit/push; never read NHANES outcome data (these are deterministic model calculations). Never invent a reference or a number: if you cite a paper you must have retrieved it.`

// Targets: rule V1 (program/TREATMENT-GOAL.md section 9), identical to sim/targets.py V1 (its self-test checks it). Rule V2 (program/TARGETS-V2.md)
// has no held-out target yet: do not run this workflow under V2 until its held-out slots are filled and this file is updated.
const CAL = {
  rem1: [64.1, 98.2], rem5: [45.7, 67.3], rem10: [28.3, 47.9], rem15: [20.2, 34.3],
  asp_inc3: [0.66, 0.88], asp_death_all: [0.76, 0.96],
}
const HOLD = {
  halflife_u50: [6.98 * 0.7, 6.98 * 1.3],      // tolerance +-30% declared here: the abstract gives a point value only (PMID 23764305)
  halflife_o70: [12.99 * 0.7, 12.99 * 1.3],
  asp_death_y5: [0.49, 0.82],
}

const DESIGN = {
  type: 'object',
  properties: { mechanisms: { type: 'array', items: { type: 'object', properties: {
    key: { type: 'string' }, reading: { type: 'string' }, extra_numbers: { type: 'number' }, parameters: { type: 'string' },
    rival: { type: 'string' }, why_it_could_fail: { type: 'string' } }, required: ['key', 'reading', 'extra_numbers', 'parameters', 'rival', 'why_it_could_fail'] } } },
  required: ['mechanisms'],
}
const BUILD = {
  type: 'object',
  properties: {
    key: { type: 'string' }, files: { type: 'array', items: { type: 'string' } }, selftest_pass: { type: 'boolean' },
    extra_numbers: { type: 'number' }, fitted: { type: 'string' },
    calibration: { type: 'object', properties: { rem1: { type: 'number' }, rem5: { type: 'number' }, rem10: { type: 'number' }, rem15: { type: 'number' }, asp_inc3: { type: 'number' }, asp_death_all: { type: 'number' } }, required: ['rem1', 'rem5', 'rem10', 'rem15', 'asp_inc3', 'asp_death_all'] },
    holdout: { type: 'object', properties: { halflife_u50: { type: 'number' }, halflife_o70: { type: 'number' }, asp_death_y5: { type: 'number' } }, required: ['halflife_u50', 'halflife_o70', 'asp_death_y5'] },
    profile_flat: { type: 'boolean' }, rival_fits_equally: { type: 'boolean' }, reachable: { type: 'boolean' }, notes: { type: 'string' },
    rival_ran: { type: 'boolean' }, rival_loss: { type: 'number' }, loss: { type: 'number' }, rival_log_line: { type: 'string' },
  },
  required: ['key', 'selftest_pass', 'extra_numbers', 'calibration', 'holdout', 'profile_flat', 'rival_fits_equally', 'reachable', 'rival_ran', 'rival_loss', 'loss', 'rival_log_line'],
}
const REFUTE = {
  type: 'object',
  properties: { key: { type: 'string' }, breaks: { type: 'boolean' }, problems: { type: 'array', items: { type: 'string' } }, hold_out_leak: { type: 'boolean' } },
  required: ['key', 'breaks', 'problems', 'hold_out_leak'],
}

const inside = (v, [lo, hi]) => Number.isFinite(v) && v >= lo && v <= hi
const judge = (b, r) => {
  const cal = Object.entries(CAL).map(([k, iv]) => [k, inside(b.calibration[k], iv)])
  const hold = Object.entries(HOLD).map(([k, iv]) => [k, inside(b.holdout[k], iv)])
  const calOk = cal.every(([, ok]) => ok), holdOk = hold.every(([, ok]) => ok)
  let verdict
  const rivalOk = b.rival_ran === true && Number.isFinite(b.rival_loss) && Number.isFinite(b.loss) && typeof b.rival_log_line === 'string' && b.rival_log_line.length > 0
  if (!b.selftest_pass) verdict = 'UNINFORMATIVE (self-test failed)'
  else if (!rivalOk) verdict = 'UNINFORMATIVE (rival not run or not reported)'
  else if (!b.reachable) verdict = 'UNREACHABLE (calibration cannot be met)'
  else if (!calOk) verdict = 'FAILS CALIBRATION'
  else if (r && r.hold_out_leak) verdict = 'UNINFORMATIVE (hold-out leak found by the critic)'
  else if (!holdOk) verdict = 'REFUTED AS A DESCRIPTION (calibrates, fails a held-out target)'
  else if (b.extra_numbers > 2 || b.profile_flat || b.rival_fits_equally || (r && r.breaks)) verdict = 'NOT A SURVIVOR (complexity, flat profile, rival, or critic)'
  else verdict = 'SURVIVES (candidate; not a validated mechanism)'
  return { verdict, cal, hold }
}

const results = []
const START = (args && args.startRound) || 1
let failures = (args && args.prior) || 'none yet (round 1)'
let dry = 0
for (let round = START; round < START + ROUNDS && dry < 2; round++) {
  phase('Design')
  const design = await agent(`${CONTEXT}

Round ${round} of ${ROUNDS}. Failures and verdicts so far: ${failures}.
Propose 3 to 4 mechanisms (new ones welcome, beyond M-a clearance of initiated clones after the exposure stops, M-b a promotion-dependent fraction that dies out without the promoter, M-c a distribution of lags, M-d the exposure also acting on conversion). Each: a short key (lowercase, letters and digits), a one-line biological reading, at most 2 extra free numbers, the exact parameters, a simpler rival (fewer numbers) it must beat, and how it could fail. Use failures to avoid repeating a dead idea. Read-only; do not write files.`,
    { label: `design:r${round}`, phase: 'Design', schema: DESIGN, effort: 'high' })
  const mechs = (design && design.mechanisms || []).slice(0, 4)
  log(`round ${round}: ${mechs.length} mechanisms: ${mechs.map(m => m.key).join(', ')}`)

  phase('Plan')
  await agent(`${CONTEXT}

Write ONLY the file results/gt7_round${round}_plan.md, and nothing else, before any mechanism is built: drafted ${DATE} by a language model; the frozen list of forms for round ${round} (key, reading, parameters, extra numbers, rival, how it could fail), exactly as given here, with the sentence "No form outside this list is judged in this round. No held-out quantity has been computed for these forms." Data: ${JSON.stringify(mechs)}. Do not compute anything.`,
    { label: `plan:r${round}`, phase: 'Plan', effort: 'low' })

  const out = await pipeline(mechs,
    (m) => agent(`${CONTEXT}

You build and test ONE mechanism: ${JSON.stringify(m)}. Steps: (1) write sim/gt7_${m.key}.py: C2 extended with this mechanism, closed form or fast numerics, with --selftest (extra numbers switched off must reproduce C2 to 1e-9; limits sane; calibration targets reproducible) and a deterministic main that prints a log. (2) Fit the extra numbers on the CALIBRATION targets only: share of the smoking excess remaining 1, 5, 10, 15 years after stopping (stop age 50, smoking from 20, lag as in the model; share = (RR former - 1)/(RR current - 1)), aspirin as ONE multiplier on g (or the mechanism's own aspirin reading, stated) calibrated so incidence OR from year 3 over an 8-year window = 0.76, and the cancer-death OR over 8 years (published 0.85). Freeze the fit and WRITE IT TO THE LOG BEFORE computing the held-out quantities. (3) Only then compute the held-out quantities once: half-life of the excess (time to 50 % of the excess, smoking from 20) for stop age 40 (under 50 group) and stop age 70 (70 and over), and the aspirin death OR from year 5 over the 8-year window. (4) Check identifiability (is the loss profile in each extra number flat?) and whether the simpler rival fits calibration equally well. The rival MUST be fitted in the same script on the same calibration targets and its loss printed in the log on one line starting with "RIVAL:"; return that line verbatim as rival_log_line, with rival_ran, rival_loss and the mechanism's own loss; a result without it is judged UNINFORMATIVE. Check that results/gt7_round${round}_plan.md exists and lists your key before writing any code. If the calibration cannot be reached, say reachable=false and why. Save the log in results/gt7_${m.key}_log.txt and the self-test output in results/gt7_${m.key}_selftest.txt. Return the structured result (numbers exactly as printed in the log).`,
      { label: `build:${m.key}`, phase: 'Build', schema: BUILD, effort: 'high' }),
    (b, m) => b && agent(`${CONTEXT}

Independent critic for mechanism "${m.key}". Do NOT trust the builder's report. Read sim/gt7_${m.key}.py and results/gt7_${m.key}_log.txt and try to break it: was any held-out quantity used to choose a parameter (look at the code order and the log order)? is the fit circular (does the mechanism simply encode the answer)? does the self-test really test the limits (plant a fault mentally or by a small throwaway copy in your scratch directory, never editing the original)? is the profile flat? is a one-number rival equivalent? are the reported numbers the ones in the log? is there a line starting with "RIVAL:" in the log, produced by code that fits the rival on the calibration targets only? Return breaks=true if any problem would change the verdict, list the problems, and hold_out_leak=true only if a held-out target influenced the fit.`,
      { label: `refute:${m.key}`, phase: 'Refute', schema: REFUTE, effort: 'high' })
      .then(r => ({ build: b, refute: r })))

  const rows = []
  for (let i = 0; i < mechs.length; i++) {
    const o = out[i]
    if (!o || !o.build) { rows.push({ key: mechs[i].key, verdict: 'NO RESULT (agent failed)' }); continue }
    const j = judge(o.build, o.refute)
    rows.push({ key: mechs[i].key, ...j, build: o.build, refute: o.refute, reading: mechs[i].reading })
  }
  const survivors = rows.filter(r => r.verdict.startsWith('SURVIVES'))
  const calPass = rows.filter(r => r.cal && r.cal.every(([, ok]) => ok))
  dry = calPass.length === 0 ? dry + 1 : 0
  failures = rows.map(r => `${r.key}: ${r.verdict}; calibration ${JSON.stringify(r.build && r.build.calibration)}; held-out ${JSON.stringify(r.build && r.build.holdout)}; critic ${JSON.stringify(r.refute && r.refute.problems)}`).join(' | ')
  results.push({ round, rows })

  phase('Record')
  await agent(`${CONTEXT}

Write results/gt7_round${round}.md (English, plain): drafted ${DATE} by a language model, not reviewed by a human. For each mechanism: reading, extra numbers, calibration and held-out numbers against the published targets and intervals (calibration intervals ${JSON.stringify(CAL)}; held-out intervals ${JSON.stringify(HOLD)}; the half-life intervals are +-30 % of a point value, declared tolerance), the mechanical verdict, the critic's problems, files. Then a short reading: what the round says about which mechanism the published curves support, with limits (held-out targets are few; E17 S7 is already seen; no clinical claim). Data (JSON): ${JSON.stringify(rows)}. Write only that file.`,
    { label: `record:r${round}`, phase: 'Record', effort: 'medium' })
  if (survivors.length) { log(`survivor(s): ${survivors.map(s => s.key).join(', ')}: stop`); break }
}
return results.map(r => ({ round: r.round, rows: r.rows.map(x => ({ key: x.key, verdict: x.verdict })) }))
