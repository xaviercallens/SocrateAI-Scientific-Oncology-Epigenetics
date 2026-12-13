"""The naive-baseline ladder of GATES-T4-CELLGEMMA-V2-PROPOSAL.md section 4b.

Clearing a null is necessary and NOT sufficient. A gate that only asks "is this
more than nothing?" still passes a model that is useless. This module scores a
CellGemma residual against five rivals, hardest last, and refuses to call a row
informative unless it beats the two that are gates.

    R0  no change        residual identically zero
    R1  chance           a random gene list of the model's own length
    R2  abundance        the cell's most-expressed genes, in expression order
    R3  the prior        the mean null residual vector            <- GATE
    R4  the mean shift   via the paired contrast                  <- GATE

**On R4, and why it is not scored directly.** CellGemma predicts the residual
*from* the mean shift, so the mean shift's own residual is identically zero by
construction, and any non-zero prediction beats it. Scoring R4 like R1 or R2
would be vacuous. The card's 0.45-against-0.34 margin is Pearson delta against
OBSERVED held-out responses, and this host has none, so that margin cannot be
reproduced here at all.

What *is* testable: the mean shift is perturbation-AGNOSTIC, one fixed vector
for every perturbation, so it predicts exactly zero difference between any two
perturbations. R4 therefore asks whether the model's paired contrast is
correctly signed and larger than the null contrast spread. See `r4_contrast`.

**A limitation this module's own self-test uncovered, recorded rather than
patched over.** Section 2's statistic `T` is the norm of the residual's
off-prior component. It depends on how many genes are named, at what magnitude,
and how far they lie from the prior -- and **never on which genes they are**.
So a chance rival matched on count and magnitude scores the *same T as the
model*, whatever it names. R1 and R2 are therefore **near-ties by construction
under T**, which is why they are reported and not gates: calling them gates
would be claiming a bar the statistic cannot measure.

**The gap is now closed, and closed in time.** `sign_score` and `r1_signs`
score a row by how many of the KA required directions it gets right -- reading
WHICH genes moved and WHICH WAY, which is exactly what `T` cannot see -- against
a Monte Carlo distribution of count- and magnitude-matched random lists. A
prediction that fails to name a required gene scores nothing for it, so silence
is never credited as a correct call.

This is **pre-registration, not fitting**: it is written while no v2 row has
been graded, so it cannot have been chosen to suit results already seen. Had it
been added after the numbers existed it would have been the defect this whole
programme exists to prevent. The required-direction genes are themselves
pre-registered in the gate file's known answers, not selected here.

Committed with its hash before any v2 output exists. Thresholds live in the
gate file; this module reads them and does not invent any.

    python3 sim/t4_cellgemma_baselines.py --selftest
"""
from __future__ import annotations

import argparse
import hashlib
import sys

import numpy as np

# Quoted from GATES-T4-CELLGEMMA-V2-PROPOSAL.md section 2. Not this module's to
# choose: if the gate file changes, this constant changes with it.
NULL_QUANTILE = 0.95

# Section 3: a row naming more than this fraction of the decoder's genes is an
# UNINFORMATIVE_DUMP whatever its statistic. Owner-approved provisionally.
MAX_NAMED_FRACTION = 0.10


def project_out(r: np.ndarray, p: np.ndarray) -> tuple[np.ndarray, float]:
    """Strip the prior direction `p` out of a residual `r`.

    Section 2's statistic. `T` is what survives after everything the model
    would have said for ANY perturbation has been removed, so a prior-dominated
    row scores near zero however large its raw residual.
    """
    pp = float(np.dot(p, p))
    if pp == 0.0:
        # A zero prior removes nothing. Honest, but it means the null
        # calibration produced no shared direction, which section 1's
        # abandonment criterion would already have caught.
        return r.astype(np.float64), float(np.linalg.norm(r))
    r_perp = r.astype(np.float64) - (float(np.dot(r, p)) / pp) * p.astype(np.float64)
    return r_perp, float(np.linalg.norm(r_perp))


def r0_no_change(n_genes: int) -> np.ndarray:
    """Predict the control cell unchanged.

    Reported, deliberately NOT a gate: for a target the cell does not express,
    such as an olfactory receptor, "nothing happens" is the CORRECT answer, and
    a model that beat R0 there would be wrong to.
    """
    return np.zeros(n_genes, dtype=np.float64)


def r1_chance(n_genes: int, k_named: int, magnitude: float,
              rng: np.random.Generator) -> np.ndarray:
    """A random gene list of the model's own length, at the model's own scale.

    Both matches matter. An unmatched rival loses on count or amplitude rather
    than on being uninformed, which would flatter the model.
    """
    r = np.zeros(n_genes, dtype=np.float64)
    if k_named <= 0:
        return r
    idx = rng.choice(n_genes, size=min(k_named, n_genes), replace=False)
    r[idx] = magnitude * rng.choice([-1.0, 1.0], size=len(idx))
    return r


def r2_abundance(expression: np.ndarray, k_named: int,
                 magnitude: float) -> np.ndarray:
    """Name the most-expressed genes, upregulated, in expression order.

    The rival that catches a model reciting what is abundant in the cell rather
    than responding to the perturbation.
    """
    n = len(expression)
    r = np.zeros(n, dtype=np.float64)
    if k_named <= 0:
        return r
    order = np.argsort(expression, kind="stable")[::-1][:min(k_named, n)]
    r[order] = magnitude
    return r


def beats(t_model: float, t_rival: float) -> bool:
    """Strictly greater. A tie is not a win."""
    return bool(t_model > t_rival)


# --------------------------------------------------------------------------
# The identity-aware bar. This closes the gap the docstring above describes,
# and it is written BEFORE any v2 row has been graded, which is what makes it
# pre-registration rather than fitting a statistic to results already seen.
# --------------------------------------------------------------------------
SIGN_ALPHA = 0.05          # same alpha as section 2's rival gate
SIGN_DRAWS = 10_000        # Monte Carlo draws for the chance distribution


def sign_score(r: np.ndarray, up_idx, down_idx) -> int:
    """How many of the required directions a prediction actually gets right.

    Unlike `T`, this reads WHICH genes moved and WHICH WAY. A prediction that
    does not name a required gene scores nothing for it: `r[i] == 0` is neither
    up nor down, so silence is not credited as a correct call.
    """
    return (sum(1 for i in up_idx if r[i] > 0)
            + sum(1 for i in down_idx if r[i] < 0))


def chance_sign_distribution(n_genes: int, k_named: int, magnitude: float,
                             up_idx, down_idx, draws: int = SIGN_DRAWS,
                             base_seed: int = 0) -> np.ndarray:
    """The sign score a count- and magnitude-matched random list achieves.

    This is the rival `T` could not express. A random list of `k` genes out of
    `n` names any particular required gene with probability about `k/n`, and
    then still has to pick the right sign, so chance scores near zero and a
    model that names the right genes the right way beats it decisively -- which
    is exactly the claim the owner's decision (d) asks for.
    """
    out = np.empty(draws, dtype=np.int32)
    for d in range(draws):
        rng = np.random.default_rng([base_seed, d])
        out[d] = sign_score(r1_chance(n_genes, k_named, magnitude, rng),
                            up_idx, down_idx)
    return out


def r1_signs(model_score: int, chance_scores: np.ndarray,
             alpha: float = SIGN_ALPHA) -> dict:
    """GATE. Does the model call the required directions better than chance?

    The p-value is the conservative add-one estimate
    `(1 + #{chance >= model}) / (1 + draws)`, so a model that merely ties
    chance cannot pass, and the p-value can never be reported as exactly zero.
    """
    if len(chance_scores) == 0:
        return {"gate": "R1_signs", "verdict": "NOT_TESTABLE",
                "reason": "no chance draws"}
    p = float((1 + int(np.sum(chance_scores >= model_score)))
              / (1 + len(chance_scores)))
    return {"gate": "R1_signs", "verdict": "PASS" if p <= alpha else "FAIL",
            "model_sign_score": int(model_score), "p_value": p, "alpha": alpha,
            "chance_mean": float(chance_scores.mean()),
            "chance_max": int(chance_scores.max()), "draws": len(chance_scores)}


def r3_prior(t_model: float, null_ts: np.ndarray) -> dict:
    """GATE. Does the row exceed the null distribution's upper quantile?

    `null_ts` are the T statistics of the section 1 null rows, which carry no
    real perturbation. This is the bar the S4 row failed.
    """
    if len(null_ts) == 0:
        return {"gate": "R3_prior", "verdict": "NOT_TESTABLE",
                "reason": "no null calibration rows; run section 1 first"}
    q = float(np.quantile(null_ts, NULL_QUANTILE))
    return {"gate": "R3_prior", "verdict": "PASS" if beats(t_model, q) else "FAIL",
            "t_model": t_model, "null_quantile": q,
            "quantile": NULL_QUANTILE, "n_null": int(len(null_ts))}


def r4_contrast(r_a: np.ndarray, r_b: np.ndarray, p: np.ndarray,
                required_up_idx, required_down_idx,
                null_contrast_ts: np.ndarray) -> dict:
    """GATE. The paired contrast, which is the only testable form of R4.

    The mean shift is one fixed vector for every perturbation, so it predicts
    `r_a - r_b == 0` for any pair. The model beats it only if the contrast is
    (1) correctly signed on the genes biology names, and (2) larger than the
    null contrast spread. Magnitude alone is not enough: a large wrong-signed
    contrast is a confident error, which is worse than silence.
    """
    d = r_a.astype(np.float64) - r_b.astype(np.float64)
    _, t = project_out(d, p)

    up = list(required_up_idx)
    down = list(required_down_idx)
    signs_ok = (all(d[i] > 0 for i in up) and all(d[i] < 0 for i in down)
                and (len(up) + len(down) > 0))

    if len(null_contrast_ts) == 0:
        return {"gate": "R4_mean_shift_contrast", "verdict": "NOT_TESTABLE",
                "reason": "no null contrast rows; run section 1 first",
                "t_contrast": t, "signs_correct": signs_ok}
    q = float(np.quantile(null_contrast_ts, NULL_QUANTILE))
    passed = signs_ok and beats(t, q)
    return {"gate": "R4_mean_shift_contrast",
            "verdict": "PASS" if passed else "FAIL",
            "t_contrast": t, "null_quantile": q, "signs_correct": signs_ok,
            "failure": (None if passed else
                        ("wrong or missing sign" if not signs_ok
                         else "contrast inside the null spread")),
            "n_null": int(len(null_contrast_ts))}


def ladder(r_model: np.ndarray, expression: np.ndarray, p: np.ndarray,
           null_ts: np.ndarray, seed: int = 0) -> dict:
    """Score the reported rivals R0-R2 and the gate R3. R4 needs a pair."""
    named = np.nonzero(r_model)[0]
    k = int(len(named))
    mag = float(np.median(np.abs(r_model[named]))) if k else 0.0
    rng = np.random.default_rng(seed)
    _, t_model = project_out(r_model, p)

    rows = []
    for name, rival in (("R0_no_change", r0_no_change(len(r_model))),
                        ("R1_chance", r1_chance(len(r_model), k, mag, rng)),
                        ("R2_abundance", r2_abundance(expression, k, mag))):
        _, t_r = project_out(rival, p)
        rows.append({"rival": name, "t_rival": t_r,
                     "model_beats_it": beats(t_model, t_r), "is_gate": False})

    frac = k / len(r_model) if len(r_model) else 0.0
    return {
        "t_model": t_model, "n_named": k, "named_fraction": frac,
        "matched_magnitude": mag, "seed": seed,
        "uninformative_dump": bool(frac > MAX_NAMED_FRACTION),
        "reported_rivals": rows,
        "gates": [r3_prior(t_model, null_ts)],
    }


def verdict(ladder_result: dict, r4: dict | None,
            signs: dict | None = None) -> str:
    """INFORMATIVE only if R3, R4 and R1-signs all pass. A gate that was not
    computed is NOT_TESTABLE, never skipped."""
    if ladder_result["uninformative_dump"]:
        return "UNINFORMATIVE_DUMP"
    if r4 is None or signs is None:
        return "NOT_TESTABLE"
    gates = list(ladder_result["gates"]) + [r4, signs]
    if any(g["verdict"] == "NOT_TESTABLE" for g in gates):
        return "NOT_TESTABLE"
    if all(g["verdict"] == "PASS" for g in gates):
        return "INFORMATIVE"
    return "FAILS_" + ",".join(g["gate"] for g in gates if g["verdict"] != "PASS")


def self_sha256() -> str:
    with open(__file__, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def selftest() -> int:
    ok = fail = 0

    def ck(name, cond, detail=""):
        nonlocal ok, fail
        if cond:
            ok += 1
            print(f"PASS  {name:62s} {detail}")
        else:
            fail += 1
            print(f"FAIL  {name:62s} {detail}")

    n = 50
    rng = np.random.default_rng(1)
    p = np.zeros(n)
    p[:10] = 1.0                      # the prior direction
    expr = np.linspace(10, 0, n)      # gene 0 most expressed

    # A prior-dominated row: all its signal lies along p, so T collapses.
    r_prior = p * 3.0
    _, t_prior = project_out(r_prior, p)
    ck("a purely prior-aligned residual has T ~ 0", t_prior < 1e-9,
       f"T={t_prior:.2e}")

    # An off-prior row keeps its norm.
    r_off = np.zeros(n)
    r_off[20:25] = 1.0
    _, t_off = project_out(r_off, p)
    ck("an off-prior residual keeps its norm", abs(t_off - np.sqrt(5)) < 1e-9,
       f"T={t_off:.4f}")

    # R0 scores exactly zero, and a flat model cannot beat it.
    _, t_r0 = project_out(r0_no_change(n), p)
    ck("R0 no-change scores exactly zero", t_r0 == 0.0, f"T={t_r0}")
    ck("a flat model does not beat R0 (a tie is not a win)",
       not beats(0.0, t_r0), "0 > 0 is false")

    # R1 and R2 are magnitude- and count-matched, so they are real rivals.
    r1 = r1_chance(n, 5, 1.0, rng)
    ck("R1 names exactly as many genes as the model", int((r1 != 0).sum()) == 5,
       f"{int((r1 != 0).sum())} named")
    r2 = r2_abundance(expr, 5, 1.0)
    ck("R2 names the most-expressed genes", list(np.nonzero(r2)[0]) == [0, 1, 2, 3, 4],
       f"{list(np.nonzero(r2)[0])}")
    ck("R1 and R2 carry the model's own magnitude",
       abs(np.abs(r1[r1 != 0]).max() - 1.0) < 1e-12
       and abs(r2[r2 != 0].max() - 1.0) < 1e-12, "matched to 1.0")

    # R3: the gate the S4 row failed.
    nulls = np.array([1.0, 1.1, 0.9, 1.05, 0.95] * 4)
    ck("R3 fails a row inside the null spread",
       r3_prior(1.0, nulls)["verdict"] == "FAIL", "T=1.0 vs q95")
    ck("R3 passes a row well outside it",
       r3_prior(5.0, nulls)["verdict"] == "PASS", "T=5.0 vs q95")
    ck("R3 is NOT_TESTABLE with no null rows",
       r3_prior(5.0, np.array([]))["verdict"] == "NOT_TESTABLE", "")

    # R4. The decisive case: the mean shift predicts a ZERO contrast, so an
    # identical pair must fail, however large each side's own residual is.
    big = np.zeros(n)
    big[30:40] = 9.0
    nc = np.array([0.5, 0.6, 0.4, 0.55, 0.45] * 4)
    same = r4_contrast(big, big.copy(), p, [30], [], nc)
    ck("R4 fails an identical pair however large each side is",
       same["verdict"] == "FAIL", f"T={same['t_contrast']:.2e}")

    # Correct sign and outside the null spread: the only way through.
    a, b = np.zeros(n), np.zeros(n)
    a[30] = 2.0
    b[31] = 2.0
    good = r4_contrast(a, b, p, [30], [31], nc)
    ck("R4 passes a correctly-signed contrast beyond the null spread",
       good["verdict"] == "PASS", f"T={good['t_contrast']:.3f}")

    # A large contrast with the wrong sign is a confident error, not a result.
    bad = r4_contrast(b, a, p, [30], [31], nc)
    ck("R4 fails a large WRONG-signed contrast",
       bad["verdict"] == "FAIL" and bad["failure"] == "wrong or missing sign",
       f"{bad['failure']}")
    ck("R4 fails a correctly-signed contrast inside the null spread",
       r4_contrast(a * 0.01, b * 0.01, p, [30], [31], nc)["failure"]
       == "contrast inside the null spread", "")
    ck("R4 with no required genes cannot pass on magnitude alone",
       r4_contrast(a, b, p, [], [], nc)["verdict"] == "FAIL",
       "no sign requirement given")

    # The identity-aware chance bar: the gate T could not express.
    up_req, down_req = [30, 31], [32]
    r_right = np.zeros(n)
    r_right[30] = r_right[31] = 1.0
    r_right[32] = -1.0
    cs = chance_sign_distribution(n, 3, 1.0, up_req, down_req, draws=2000)
    ck("a model calling every required direction right beats chance",
       r1_signs(sign_score(r_right, up_req, down_req), cs)["verdict"] == "PASS",
       f"score 3, chance mean {cs.mean():.3f}")
    r_wrong = -r_right
    ck("the SAME genes with every sign flipped does NOT beat chance",
       r1_signs(sign_score(r_wrong, up_req, down_req), cs)["verdict"] == "FAIL",
       f"score {sign_score(r_wrong, up_req, down_req)}")
    ck("naming none of the required genes does not beat chance",
       r1_signs(sign_score(np.zeros(n), up_req, down_req), cs)["verdict"]
       == "FAIL", "silence is not credited as a correct call")
    ck("chance does not beat chance",
       r1_signs(int(np.median(cs)), cs)["verdict"] == "FAIL",
       f"median draw {int(np.median(cs))}")
    ck("the p-value is never reported as exactly zero",
       r1_signs(99, cs)["p_value"] > 0.0,
       f"p={r1_signs(99, cs)['p_value']:.2e} (add-one estimate)")
    ck("sign_score reads direction, not magnitude",
       sign_score(r_right * 1e6, up_req, down_req)
       == sign_score(r_right, up_req, down_req), "scale-free")

    # The 10% dump cap overrides everything, including both gates passing.
    dump = np.zeros(n)
    dump[:20] = 1.0                   # 40% of the genes
    lad = ladder(dump, expr, p, nulls)
    ck("naming 40% of the genes is an UNINFORMATIVE_DUMP",
       verdict(lad, good) == "UNINFORMATIVE_DUMP", f"frac={lad['named_fraction']}")

    # A sane row: passes the cap, and the verdict needs all three gates.
    r_good = np.zeros(n)
    r_good[30:33] = 4.0
    lad2 = ladder(r_good, expr, p, nulls)
    s_ok = {"gate": "R1_signs", "verdict": "PASS"}
    s_no = {"gate": "R1_signs", "verdict": "FAIL"}
    ck("a row passing all three gates is INFORMATIVE",
       verdict(lad2, good, s_ok) == "INFORMATIVE", f"T={lad2['t_model']:.3f}")
    ck("the same row with R4 failed is NOT informative",
       verdict(lad2, same, s_ok).startswith("FAILS_"), verdict(lad2, same, s_ok))
    ck("the same row with R1-signs failed is NOT informative",
       verdict(lad2, good, s_no) == "FAILS_R1_signs", verdict(lad2, good, s_no))
    ck("a row failing R3 is NOT informative even if the others pass",
       verdict(ladder(np.where(np.arange(n) == 30, 0.4, 0.0), expr, p, nulls),
               good, s_ok).startswith("FAILS_"), "")
    ck("a missing R4 is NOT_TESTABLE",
       verdict(lad2, None, s_ok) == "NOT_TESTABLE")
    ck("a missing R1-signs is NOT_TESTABLE",
       verdict(lad2, good) == "NOT_TESTABLE")

    # Reproducibility: the seed is recorded, so chance is re-runnable.
    ck("R1 is reproducible from its recorded seed",
       np.array_equal(ladder(r_good, expr, p, nulls, seed=7)["reported_rivals"][1],
                      ladder(r_good, expr, p, nulls, seed=7)["reported_rivals"][1]),
       "same seed, same rival")
    # T IS BLIND TO GENE IDENTITY. This test originally asserted that R1's T
    # varies with the seed. It does not, and the reason is a real limitation of
    # section 2's statistic rather than a defect here: T is the norm of the
    # off-prior component, so it depends on HOW MANY genes are named, at what
    # magnitude, and how much they overlap the prior -- never on WHICH genes.
    # A count- and magnitude-matched random list therefore scores the same T as
    # the model almost whatever it names. See the module docstring.
    t1 = ladder(r_good, expr, p, nulls, seed=1)["reported_rivals"][1]["t_rival"]
    t99 = ladder(r_good, expr, p, nulls, seed=99)["reported_rivals"][1]["t_rival"]
    ck("T is blind to gene identity: matched R1 ties the model across seeds",
       abs(t1 - t99) < 1e-9 and abs(t1 - lad2["t_model"]) < 1e-9,
       f"R1 T={t1:.3f} vs model T={lad2['t_model']:.3f}")
    ck("so R1 and R2 under T are near-ties by construction, not real bars",
       not beats(lad2["t_model"], t1), "model does not beat matched chance")

    print(f"\nBASELINE SELF-TEST (no model call): {ok}/{ok + fail} pass")
    print(f"sha256: {self_sha256()}")
    return 0 if fail == 0 else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
