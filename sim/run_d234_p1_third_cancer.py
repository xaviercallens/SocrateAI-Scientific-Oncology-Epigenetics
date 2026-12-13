#!/usr/bin/env python3
"""D234 P1 on a third cancer type (breast, brca_tcga_gdc), with a frequency-and-length-matched random-panel null
in the same run.

Written 2026-12-13 by a language model (Claude). Not human-checked. Rule: protocol/D234-P1-THIRD-CANCER-PREREG.md and
the AMENDMENTS entry of 2026-12-13. It imports sim/run_d234_phase2.py UNCHANGED (sha256 pinned below, checked at start)
and calls its own functions: the reproduction gate, the cohort fetch, the half-A top-30 panel, and the registered P1
evaluation (10,000 bootstrap draws, seed SEED + 1000, as for the first cohort of the colorectal replication).

New code here: (1) gene coding length from Ensembl REST (canonical transcript, protein length in amino acids), release
pinned; (2) a random-panel sampler matched on half-A mutation frequency (the phase-2 quintile bins) AND coding length
(tertiles), disjoint from the curated panel; (3) the registered rule for P1 and the descriptive reading of the null;
(4) a checkpoint so the null can resume after an interruption without changing a value.

  python3 -I -B sim/run_d234_p1_third_cancer.py --selftest
  python3 -I -B sim/run_d234_p1_third_cancer.py --run --out-prefix results/d234_p1_third_cancer_YYYYMMDD \
      --checkpoint CKPT.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import sys
import time
import urllib.request
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import run_d234_phase2 as d  # noqa: E402

D234_SHA256 = "b2d3dd31c1122f42701cd8dc4bb36663aac69a65a974162136c36d1028e7f98b"
COHORT = "brca_tcga_gdc"
P1_SEED = d.SEED + 1000          # first cohort position, as in the colorectal replication
M_BOOT = d.BOOT_REGISTERED       # 10,000
TAU = 0.08
ALPHA = 0.05
B_NULL = 200
NULL_SEED = 20261213
NULL_SCORE_SEED = 1               # as in sim/run_d234_p1_panel_null.py (only the point difference is used)
ENSEMBL = "https://rest.ensembl.org"
ENSEMBL_RELEASE = 116
ENSEMBL_BATCH = 100
N_FREQ_BINS = 5
N_LEN_BINS = 3
WEAK_MATCH_SHARE = 0.5


def sha_file(p: str) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check_pin() -> None:
    got = sha_file(d.__file__)
    if got != D234_SHA256:
        raise d.RefusalError(f"run_d234_phase2.py sha256 {got} != pinned {D234_SHA256}")


# ----------------------------------------------------------------------------------------------- gene coding length
def _ens_get(path: str):
    req = urllib.request.Request(ENSEMBL + path, headers={**d.UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def _ens_post(path: str, payload):
    body = json.dumps(payload).encode("utf-8")
    for attempt in range(5):
        try:
            req = urllib.request.Request(ENSEMBL + path, data=body, method="POST",
                                         headers={**d.UA, "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            if attempt == 4:
                raise
            time.sleep(3.0 * (attempt + 1))
    raise RuntimeError("unreachable")


def fetch_coding_lengths(symbols: list[str]) -> dict:
    """Ensembl REST, GRCh38, release pinned: protein length (aa) of the canonical transcript; None if absent."""
    rel = _ens_get("/info/data")["releases"]
    if rel != [ENSEMBL_RELEASE]:
        raise d.RefusalError(f"Ensembl release {rel} != pinned [{ENSEMBL_RELEASE}]; stop and amend the rules first")
    out: dict[str, int | None] = {}
    for i in range(0, len(symbols), ENSEMBL_BATCH):
        res = _ens_post("/lookup/symbol/homo_sapiens?expand=1", {"symbols": symbols[i:i + ENSEMBL_BATCH]})
        for s in symbols[i:i + ENSEMBL_BATCH]:
            g = res.get(s)
            aa = None
            if g and g.get("assembly_name") == "GRCh38":
                can = [t for t in g.get("Transcript", []) if t.get("is_canonical")]
                if can and (can[0].get("Translation") or {}).get("length"):
                    aa = int(can[0]["Translation"]["length"])
            out[s] = aa
        time.sleep(0.5)
    return {"source": f"Ensembl REST {ENSEMBL} release {ENSEMBL_RELEASE}, GRCh38, /lookup/symbol expand=1, "
                      "canonical transcript Translation.length (amino acids)",
            "release": ENSEMBL_RELEASE, "aa_length": out}


# ----------------------------------------------------------------------------------------------- matched sampler
def matched_cells(freqs: np.ndarray, aa: list, panel: list[int], donors: list[int]):
    """Pure. Frequency bins exactly as the phase-2 sampler (quintiles over panel + donors); coding-length tertiles of
    log(aa) over panel + donors with a known length. Returns (freq_bin, len_bin) per column (len_bin None if unknown)."""
    elig = sorted(set(panel) | set(donors))
    qs = np.quantile(freqs[elig], np.linspace(0.0, 1.0, N_FREQ_BINS + 1))
    qs[0], qs[-1] = -1.0, 2.0
    known = [j for j in elig if aa[j]]
    lq = np.quantile(np.log([aa[j] for j in known]), np.linspace(0.0, 1.0, N_LEN_BINS + 1))
    lq[0], lq[-1] = -1e9, 1e9
    cell = {}
    for j in elig:
        fb = next(b for b in range(N_FREQ_BINS) if qs[b] < freqs[j] <= qs[b + 1])
        lb = None if not aa[j] else next(b for b in range(N_LEN_BINS) if lq[b] < math.log(aa[j]) <= lq[b + 1])
        cell[j] = (fb, lb)
    return cell


def sample_matched_panel(cell: dict, panel: list[int], donors: list[int], rng: np.random.Generator):
    """Pure given rng. One random panel of len(panel) distinct donors, none in the panel. Each curated gene's
    (freq_bin, len_bin) cell is filled from donors of the same cell; a shortfall is filled from the nearest cell,
    nearness = (|frequency-bin distance|, |length-bin distance|) in that order. Curated genes with no known length
    are matched on frequency bin only. Returns (pick, n_exact, n_fallback, n_freq_only)."""
    pset = set(panel)
    dons = [j for j in donors if cell[j][1] is not None]
    need: dict[tuple, int] = {}
    freq_only: dict[int, int] = {}
    for j in panel:
        fb, lb = cell[j]
        if lb is None:
            freq_only[fb] = freq_only.get(fb, 0) + 1
        else:
            need[(fb, lb)] = need.get((fb, lb), 0) + 1
    picked: list[int] = []
    used: set[int] = set()
    n_exact = n_fb = 0
    for (fb, lb) in sorted(need):
        k = need[(fb, lb)]
        tiers = sorted({(abs(cell[j][0] - fb), abs(cell[j][1] - lb)) for j in dons})
        for t in tiers:
            if k == 0:
                break
            av = [j for j in dons if j not in used and (abs(cell[j][0] - fb), abs(cell[j][1] - lb)) == t]
            if not av:
                continue
            take = rng.choice(av, size=min(k, len(av)), replace=False).tolist()
            picked += take
            used.update(take)
            if t == (0, 0):
                n_exact += len(take)
            else:
                n_fb += len(take)
            k -= len(take)
        if k:
            raise d.RefusalError("matched sampler: not enough donor genes")
    for fb in sorted(freq_only):
        k = freq_only[fb]
        tiers = sorted({abs(cell[j][0] - fb) for j in dons})
        for t in tiers:
            if k == 0:
                break
            av = [j for j in dons if j not in used and abs(cell[j][0] - fb) == t]
            if not av:
                continue
            take = rng.choice(av, size=min(k, len(av)), replace=False).tolist()
            picked += take
            used.update(take)
            k -= len(take)
        if k:
            raise d.RefusalError("matched sampler: not enough donor genes (frequency-only part)")
    n_fo = sum(freq_only.values())
    if len(picked) != len(panel) or len(set(picked)) != len(panel) or (set(picked) & pset):
        raise d.RefusalError("matched sampler violated uniqueness or disjointness")
    return [int(x) for x in picked], n_exact, n_fb, n_fo


# ----------------------------------------------------------------------------------------------- rules
def p1_rule(p_one: float, ci95: list[float], n_panel: int) -> str:
    """Pure. Registered rule: PASS iff one-sided p <= 0.05 and the 95 % interval lower end > 0 (BH q over one test = p).
    NOT_EVALUABLE iff the half-A panel has fewer than 30 genes."""
    if n_panel < 30:
        return "NOT_EVALUABLE"
    return "PASS" if (p_one <= ALPHA and ci95[0] > 0.0) else "FAIL"


def empirical_p(obs: float, null) -> float:
    null = np.asarray(null, dtype=float)
    return float((1 + (null >= obs).sum()) / (len(null) + 1))


def null_reading(p_emp: float, fallback_share: float) -> str:
    """Pure. Descriptive reading written before the run (no pass/fail)."""
    s = ("EXCEEDS_MATCHED_PANELS" if p_emp <= ALPHA else "NOT_DISTINGUISHABLE_FROM_MATCHED_PANELS")
    if fallback_share > WEAK_MATCH_SHARE:
        s += "__MATCHING_WEAK"
    return s


def p1_point_diff(M, cols, names, pids) -> float:
    r = d._eval_p1_registered_cohort(M[:, cols].astype(np.float64), pids, [names[j] for j in cols],
                                     seed=NULL_SCORE_SEED, tau=TAU, m_boot=20, b_null=2)
    return float(r["obs_drop_diff_orc_minus_eb"])


def data_sha(M, names, pids) -> str:
    h = hashlib.sha256()
    h.update(np.ascontiguousarray(M, dtype=np.float64).tobytes())
    h.update(json.dumps([list(names), list(pids)]).encode())
    return h.hexdigest()


# ----------------------------------------------------------------------------------------------- run
def run(cohort: str, fetcher=None, length_fetcher=None, repro_runner=None, m_boot: int = M_BOOT, b_null: int = B_NULL,
        checkpoint: str | None = None, log=print) -> dict:
    check_pin()
    t0 = time.time()
    spec_sha = d.verify_protocol_spec_on_disk()
    repro = (repro_runner or d.run_reproduce_only)()
    if not repro.get("repro_gate_pass", False):
        raise d.RefusalError("reproduction gate FAILED: nothing queried")
    log(f"[gate] reproduction gate passed in {time.time() - t0:.0f}s", flush=True)

    c = (fetcher or d._fetch_cbioportal_cohort)(cohort)
    M, names, pids = c["M_full"], c["all_genes"], c["patient_ids"]
    dsha = data_sha(M, names, pids)
    log(f"[fetch] {cohort}: {len(pids)} patients x {len(names)} genes, data sha256 {dsha}", flush=True)
    half_a, _ = d.split_half_indices(pids)
    panel = d._select_top30_panel_on_half_a(M, names, half_a, k_genes=30)
    freqs = M[half_a].mean(axis=0)
    res = {"mode": "d234_p1_third_cancer", "cohort_id": cohort, "n_patients": len(pids), "n_genes_matrix": len(names),
           "data_sha256": dsha, "sequenced_sample_list_id": c.get("sequenced_sample_list_id"),
           "phase2_script_sha256": D234_SHA256, "phase2_protocol_spec_sha256": spec_sha,
           "inline_repro_gate_pass": True, "inline_repro_checks": repro.get("repro_checks"),
           "panel_genes": [names[j] for j in panel], "n_panel": len(panel)}
    if len(panel) < 30:
        res["p1_verdict_by_rule"] = "NOT_EVALUABLE"
        return res

    # gene coding lengths fetched BEFORE any graph quantity, so a length-source failure stops the run with nothing read
    lens = (length_fetcher or fetch_coding_lengths)(list(names))
    aa = [lens["aa_length"].get(g) for g in names]
    log(f"[lengths] {sum(1 for x in aa if x)}/{len(names)} genes with a coding length", flush=True)

    # ---- P1, registered (identical call to evaluate_cohort_phase2)
    d.FLOW_FALLBACKS.clear()
    log("[stage] P1 start", flush=True)
    p1 = d._eval_p1_registered_cohort(M[:, panel].astype(np.float64), pids, [names[j] for j in panel],
                                      seed=P1_SEED, tau=TAU, m_boot=m_boot, b_null=200)
    res["test_p1"] = p1
    res["flow_fallbacks_p1"] = len(d.FLOW_FALLBACKS)
    res["p1_verdict_by_rule"] = p1_rule(p1["p_one_sided"], p1["boot_ci95"], len(panel))
    log(f"[stage] P1 done in {time.time() - t0:.0f}s", flush=True)

    # ---- matched null (descriptive); lengths were fetched before P1
    pset = set(panel)
    donors = [j for j in range(len(names)) if j not in pset and freqs[j] > 0.0 and aa[j]]
    cell = matched_cells(freqs, aa, panel, donors)
    rng = np.random.default_rng(NULL_SEED + sum(map(ord, cohort)))
    draws = [sample_matched_panel(cell, panel, donors, rng) for _ in range(b_null)]
    picks = [x[0] for x in draws]
    obs_point = p1_point_diff(M, panel, names, pids)
    state = {"data_sha256": dsha, "picks": picks, "null_values": []}
    if checkpoint and Path(checkpoint).exists():
        old = json.loads(Path(checkpoint).read_text())
        if old.get("data_sha256") != dsha or old.get("picks") != picks:
            raise d.RefusalError("checkpoint does not match this data or these panels")
        state["null_values"] = old["null_values"]
        log(f"[null] resumed at {len(state['null_values'])}/{b_null}", flush=True)
    t1 = time.time()
    for i in range(len(state["null_values"]), b_null):
        state["null_values"].append(p1_point_diff(M, picks[i], names, pids))
        if checkpoint and ((i + 1) % 10 == 0 or i + 1 == b_null):
            Path(checkpoint).write_text(json.dumps(state) + "\n")
        if (i + 1) % 20 == 0:
            log(f"[null] {i + 1}/{b_null} panels, {time.time() - t1:.0f}s", flush=True)
    null = np.array(state["null_values"], dtype=float)
    n_tot = b_null * len(panel)
    n_exact = sum(x[1] for x in draws)
    n_fb = sum(x[2] for x in draws)
    n_fo = sum(x[3] for x in draws)
    fb_share = n_fb / n_tot
    la = lambda cols: float(np.mean([math.log(aa[j]) for j in cols if aa[j]]))  # noqa: E731
    pe = empirical_p(p1["obs_drop_diff_orc_minus_eb"], null)
    res["matched_null"] = {
        "b": b_null, "seed": NULL_SEED + sum(map(ord, cohort)), "length_source": lens["source"],
        "n_genes_with_length": int(sum(1 for x in aa if x)), "n_donors": len(donors),
        "panel_genes_without_length": [names[j] for j in panel if not aa[j]],
        "observed_p1_difference": p1["obs_drop_diff_orc_minus_eb"],
        "observed_point_check_seed1": obs_point,
        "null_mean": float(null.mean()), "null_sd": float(null.std(ddof=1)), "null_max": float(null.max()),
        "n_null_at_least_observed": int((null >= p1["obs_drop_diff_orc_minus_eb"]).sum()),
        "empirical_p_one_sided": pe,
        "match_exact_cell": n_exact, "match_fallback_nearest_cell": n_fb, "match_frequency_only": n_fo,
        "fallback_share": fb_share,
        "curated_mean_freq_half_a": float(freqs[panel].mean()),
        "null_mean_freq_half_a": float(np.mean([freqs[p].mean() for p in picks])),
        "curated_mean_log_aa": la(panel), "null_mean_log_aa": float(np.mean([la(p) for p in picks])),
        "reading_by_rule": null_reading(pe, fb_share),
        "null_values": [float(x) for x in null],
        "gene_aa_length": {g: lens["aa_length"].get(g) for g in names},
    }
    res["runtime_s"] = time.time() - t0
    return res


# ----------------------------------------------------------------------------------------------- self-test
def selftest() -> int:
    ok = []

    def ck(name, cond):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}")

    check_pin()
    ck("run_d234_phase2.py sha256 matches the pin", True)
    ck("rule: p 0.01, interval [0.02, 0.3] -> PASS", p1_rule(0.01, [0.02, 0.3], 30) == "PASS")
    ck("rule: p 0.01, interval [-0.01, 0.3] -> FAIL", p1_rule(0.01, [-0.01, 0.3], 30) == "FAIL")
    ck("rule: p 0.0501 -> FAIL (no rounding)", p1_rule(0.0501, [0.02, 0.3], 30) == "FAIL")
    ck("rule: panel of 12 genes -> NOT_EVALUABLE", p1_rule(0.001, [0.1, 0.3], 12) == "NOT_EVALUABLE")
    ck("empirical p: above all 200 nulls -> 1/201", abs(empirical_p(1.0, np.zeros(200)) - 1 / 201) < 1e-12)
    ck("null reading: p 0.05 -> exceeds; 0.06 -> not distinguishable; weak flag at share > 0.5",
       null_reading(0.05, 0.1) == "EXCEEDS_MATCHED_PANELS"
       and null_reading(0.06, 0.1) == "NOT_DISTINGUISHABLE_FROM_MATCHED_PANELS"
       and null_reading(0.01, 0.6).endswith("__MATCHING_WEAK"))

    # sampler on a synthetic gene table
    rng0 = np.random.default_rng(3)
    G = 300
    freqs = np.sort(rng0.random(G))[::-1] * 0.4
    aa = [int(x) for x in np.exp(rng0.normal(6.5, 0.8, G))]
    aa[5] = None
    panel = list(range(30))
    donors = [j for j in range(30, G) if aa[j]]
    cell = matched_cells(freqs, aa, panel, donors)
    picks = [sample_matched_panel(cell, panel, donors, np.random.default_rng(i)) for i in range(50)]
    ck("sampler: 30 distinct genes, none from the panel, every draw",
       all(len(set(p[0])) == 30 and not set(p[0]) & set(panel) for p in picks))
    ck("sampler: counts add up (exact + fallback + frequency-only = 30), 1 frequency-only gene",
       all(p[1] + p[2] + p[3] == 30 and p[3] == 1 for p in picks))
    # exact cell matching when donors are plentiful: build a donor pool that mirrors the panel cells
    aa2 = [100 + (j % 3) * 1000 for j in range(G)]
    fq2 = np.array([0.5 - 0.0001 * j for j in range(G)])
    cell2 = matched_cells(fq2, aa2, panel, list(range(30, G)))
    pk = sample_matched_panel(cell2, panel, list(range(30, G)), np.random.default_rng(0))
    ck("sampler: all 30 picks in the exact (frequency, length) cell when donors suffice, same cell multiset",
       pk[1] == 30 and sorted(cell2[j] for j in pk[0]) == sorted(cell2[j] for j in panel))
    a1 = sample_matched_panel(cell, panel, donors, np.random.default_rng(7))
    a2 = sample_matched_panel(cell, panel, donors, np.random.default_rng(7))
    ck("sampler: deterministic for a fixed seed", a1 == a2)
    lens_panel = np.mean([math.log(aa[j]) for j in panel if aa[j]])
    lens_null = np.mean([np.mean([math.log(aa[j]) for j in p[0]]) for p in picks])
    lens_free = np.mean([math.log(aa[j]) for j in donors])
    ck("sampler: null mean log-length is closer to the panel's than the donor pool's is",
       abs(lens_null - lens_panel) <= abs(lens_free - lens_panel) + 1e-9)

    # end to end on a synthetic cohort, small draws, fake length table, gate stubbed
    rng = np.random.default_rng(0)
    Mx = (rng.random((160, 80)) < np.linspace(0.45, 0.03, 80)).astype(float)
    nm = [f"G{i}" for i in range(80)]
    pids = [f"P{i:03d}" for i in range(160)]
    fake = {"M_full": Mx, "all_genes": nm, "patient_ids": pids, "sequenced_sample_list_id": "synthetic"}
    flen = {"source": "synthetic", "aa_length": {g: int(200 + 37 * i) for i, g in enumerate(nm)}}
    kw = dict(fetcher=lambda s: fake, length_fetcher=lambda s: flen,
              repro_runner=lambda: {"repro_gate_pass": True, "repro_checks": {}}, m_boot=50, b_null=6,
              log=lambda *x, **k: None)
    r1 = run("synthetic", **kw)
    ck("synthetic run: P1 verdict is one of PASS / FAIL", r1["p1_verdict_by_rule"] in ("PASS", "FAIL"))
    ck("synthetic run: 6 null panels scored", len(r1["matched_null"]["null_values"]) == 6)
    ckp = Path(os.environ.get("TMPDIR", "/tmp")) / f"d234c3_selftest_{os.getpid()}.json"
    if ckp.exists():
        ckp.unlink()
    r2 = run("synthetic", checkpoint=str(ckp), **kw)
    st = json.loads(ckp.read_text())
    st["null_values"] = st["null_values"][:3]
    ckp.write_text(json.dumps(st))
    r3 = run("synthetic", checkpoint=str(ckp), **kw)
    ckp.unlink()
    ck("checkpoint: a resumed run gives the same null values and P1 as an uninterrupted one",
       r1["matched_null"]["null_values"] == r2["matched_null"]["null_values"] == r3["matched_null"]["null_values"]
       and r1["test_p1"]["p_one_sided"] == r3["test_p1"]["p_one_sided"])
    try:
        run("synthetic", **{**kw, "repro_runner": lambda: {"repro_gate_pass": False}})
        ck("refuses when the reproduction gate fails", False)
    except d.RefusalError:
        ck("refuses when the reproduction gate fails", True)
    print(f"\nD234 P1 THIRD-CANCER SELF-TEST: {sum(ok)}/{len(ok)} pass\nsha256: {sha_file(os.path.abspath(__file__))}")
    return 0 if all(ok) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--out-prefix")
    ap.add_argument("--checkpoint")
    a = ap.parse_args(argv)
    try:
        if a.selftest:
            return selftest()
        if a.run:
            if not a.out_prefix:
                ap.error("--run needs --out-prefix")
            res = run(COHORT, checkpoint=a.checkpoint)
            res["script_sha256"] = sha_file(os.path.abspath(__file__))
            Path(a.out_prefix + "_result.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
            p1 = res.get("test_p1", {})
            print("P1", COHORT, "difference", p1.get("obs_drop_diff_orc_minus_eb"), "interval", p1.get("boot_ci95"),
                  "p", p1.get("p_one_sided"), "->", res["p1_verdict_by_rule"], flush=True)
            if "matched_null" in res:
                mn = res["matched_null"]
                print("NULL mean", mn["null_mean"], "sd", mn["null_sd"], "p_emp", mn["empirical_p_one_sided"],
                      "fallback share", mn["fallback_share"], "->", mn["reading_by_rule"], flush=True)
            return 0
        ap.error("choose --selftest or --run")
    except d.RefusalError as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
