"""A world made up from start to finish, to see the three models at work before touching any data."""
import numpy as np

from . import kal, lia, xav

SEED = int.from_bytes(b"KAL", "big") + int.from_bytes(b"LIA", "big") + int.from_bytes(b"XAV", "big")


def world(n=60000, hidden=1.5, seed=SEED):
    """Simulated adults followed ten years. Smoking speeds clonal growth by a quarter; a factor M does not know multiplies
    initiation by `hidden` in three people in ten."""
    rng = np.random.default_rng(seed)
    ref = kal.reference()
    age = rng.uniform(40, 75, n)
    smoker = rng.random(n) < 0.25
    stop = np.where(smoker, age + 10, 18.0)                       # smokers smoke from 18 to the end of follow-up
    periods = [kal.Period(start=18.0, stop=stop, site="g", log_effect=np.log(1.25))]
    args = {"r": ref.r, "g": ref.g, "rho": ref.rho, "periods": periods, "lag": ref.lag}
    m = kal.expected(age, age + 10, **args)                       # what M expects: it knows age and tobacco
    x = rng.random(n) < 0.3
    events = (rng.random(n) < 1 - np.exp(-m * np.where(x, hidden, 1.0))).astype(float)
    return {"age": age, "smoker": smoker.astype(float), "x": x.astype(float), "m": m, "events": events, "years": np.full(n, 10.0)}


def run(n=60000, hidden=1.5, seed=SEED, show=True):
    """Fit S and D on one half, read the three models on the other. -> dict of results."""
    w = world(n, hidden, seed)
    learn = np.arange(n) < n // 2
    read = ~learn
    one = np.ones(n)
    XS = np.column_stack([one, xav.rcs(w["age"] / 10, [4.5, 5.5, 6.5, 8.0]), w["smoker"], w["x"]])
    XD = np.column_stack([one, w["smoker"], w["x"]])
    bS, _ = xav.fit_statistical(XS[learn], w["events"][learn], w["years"][learn])
    bD, _ = xav.fit_dual(XD[learn], w["events"][learn], w["m"][learn])
    lr, df = xav.likelihood_ratio(XD[learn], w["events"][learn], w["m"][learn])
    pred = {"M": w["m"], "S": xav.predict(XS, bS, w["years"]), "D": xav.predict(XD, bD, w["m"])}
    count_observed = w["events"][read].sum()
    out = {"observed": float(count_observed), "alteration_hidden_factor": float(np.exp(bD[2])), "alteration_smoker": float(np.exp(bD[1])),
           "likelihood_ratio": lr, "degrees_of_freedom": df, "seed": seed}
    for k, p in pred.items():
        out["OE_" + k] = lia.observed_expected(count_observed, p[read].sum())
    out["lia_factor_for_M"] = lia.factor(count_observed, pred["M"][read].sum())
    if show:
        print("Callens-Maurin dual model - a simulated world (nothing here is data)")
        print(f"  {n} invented adults, ten years ; a factor unknown to M multiplies initiation by {hidden} in 3 of 10")
        for k in "MSD":
            r, lo, hi = out["OE_" + k]
            print(f"  {k}  observed/expected on the half not used for fitting: {r:.3f} [{lo:.3f}, {hi:.3f}]")
        print(f"  alterations asked of M by the dual layer: hidden factor x {out['alteration_hidden_factor']:.2f} (planted {hidden}) ;"
              f" smoker x {out['alteration_smoker']:.2f} (M already knows tobacco: 1 expected)")
        print(f"  does the statistical layer see something missing? likelihood ratio {lr:.1f} on {df} degrees of freedom (bar 5.99)")
        print(f"  level adjustment that lia would apply to M: x {out['lia_factor_for_M']:.3f}")
    return out
