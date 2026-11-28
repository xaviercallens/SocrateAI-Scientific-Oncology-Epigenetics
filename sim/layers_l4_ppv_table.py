#!/usr/bin/env python3
"""L4: predictive value versus prevalence, synthetic worked table (layers/L4_diagnostics_biomarkers/README.md section 4).

Pure arithmetic (Bayes rule), stdlib only. Inputs are synthetic or quoted as examples; nothing here is a performance claim
for any real test and nothing is for a person.

    python3 -P sim/layers_l4_ppv_table.py --selftest
    python3 -P sim/layers_l4_ppv_table.py            # print markdown tables
    python3 -P sim/layers_l4_ppv_table.py --mced     # also the synthetic multi-cancer (MCED) tables
"""
import sys

PREV = [0.0005, 0.001, 0.005, 0.01, 0.05, 0.10, 0.30]
TESTS = [("synthetic A", 0.90, 0.95), ("synthetic B", 0.90, 0.995), ("synthetic C", 0.50, 0.995)]


def predictive_values(sens, spec, prev):
    """Return (ppv, npv, false positives per true positive) from Bayes rule."""
    tp, fn = sens * prev, (1 - sens) * prev
    fp, tn = (1 - spec) * (1 - prev), spec * (1 - prev)
    ppv = tp / (tp + fp) if tp + fp > 0 else float("nan")
    npv = tn / (tn + fn) if tn + fn > 0 else float("nan")
    fppt = fp / tp if tp > 0 else float("inf")
    return ppv, npv, fppt


def per_100k(sens, spec, prev, n=100_000):
    tp = sens * prev * n
    fp = (1 - spec) * (1 - prev) * n
    return tp, fp, (1 - sens) * prev * n


def serial_ppv(sens1, spec1, sens2, spec2, prev):
    """Two independent tests in series (both positive), conditional independence given status assumed."""
    return predictive_values(sens1 * sens2, 1 - (1 - spec1) * (1 - spec2), prev)[0]


def serial_ppv_shared(sens1, spec1, sens2, spec2, prev, shared):
    """Serial PPV when a fraction `shared` of the false positives of test 1 are also positive on test 2 (shared biology, for example inflammation).
    P(test 2 positive | test 1 false positive) = shared + (1 - shared)(1 - spec2). shared = 0 reproduces the independence case, which is an upper bound
    of PPV for this design; shared = 1 means test 2 removes no false positive. Sensitivity errors are still taken as independent."""
    tp = sens1 * prev * sens2
    fp = (1 - spec1) * (1 - prev) * (shared + (1 - shared) * (1 - spec2))
    return tp / (tp + fp) if tp + fp > 0 else float("nan")


def tables():
    out = []
    for name, se, sp in TESTS:
        out.append(f"\nTest {name}: sensitivity {se}, specificity {sp}\n")
        out.append("| prevalence | PPV | NPV | false positives per true positive | per 100000: true pos | false pos | missed |")
        out.append("|---|---|---|---|---|---|---|")
        for p in PREV:
            ppv, npv, r = predictive_values(se, sp, p)
            tp, fp, fn = per_100k(se, sp, p)
            out.append(f"| {p:.4f} | {ppv:.3f} | {npv:.4f} | {r:.1f} | {tp:.0f} | {fp:.0f} | {fn:.0f} |")
    out.append("\nTwo synthetic tests in series (A then B, both positive, independence assumed): PPV by prevalence\n")
    out.append("| prevalence | PPV A alone | PPV A then B |")
    out.append("|---|---|---|")
    for p in PREV:
        out.append(f"| {p:.4f} | {predictive_values(0.90, 0.95, p)[0]:.3f} | {serial_ppv(0.90, 0.95, 0.90, 0.995, p):.3f} |")
    out.append("\nSame pair when a share of the false positives of A are also positive on B (shared false-positive fraction); independence is the upper bound\n")
    out.append("| prevalence | shared 0 (independence) | shared 0.25 | shared 0.5 | shared 0.9 |")
    out.append("|---|---|---|---|---|")
    for p in PREV:
        out.append(f"| {p:.4f} | " + " | ".join(f"{serial_ppv_shared(0.90, 0.95, 0.90, 0.995, p, sh):.3f}" for sh in (0.0, 0.25, 0.5, 0.9)) + " |")
    return "\n".join(out)


# --- multi-cancer early detection (MCED): cross-cancer PPV and tissue-of-origin (TOO) design (layers/L4.../MCED.md) ---
# Synthetic classes: (name, prevalence of the cancer in the tested population, sensitivity at that prevalence's stage mix). Invented inputs.
MCED_CLASSES = [("class 1", 0.0020, 0.60), ("class 2", 0.0015, 0.45), ("class 3", 0.0010, 0.30), ("class 4", 0.0006, 0.55), ("class 5", 0.0004, 0.20)]


def mced_overall(classes, spec, too_acc, n=100_000):
    """Cross-cancer PPV and site-specific PPV for one signal test with a TOO classifier.

    Signal PPV = sum(p_i se_i) / (sum(p_i se_i) + (1 - spec)(1 - sum p_i)).
    TOO model (synthetic, deliberately simple): a true positive of class i is assigned to i with probability too_acc, otherwise uniformly to the
    other K-1 classes; a false positive is assigned uniformly to the K classes. Real confusion matrices are not uniform and must be measured.
    Returns dict with counts per n tested and PPVs."""
    k = len(classes)
    ptot = sum(c[1] for c in classes)
    tp = [n * c[1] * c[2] for c in classes]
    fp = n * (1 - spec) * (1 - ptot)
    pred = [0.0] * k
    hit = [0.0] * k
    for i in range(k):
        for j in range(k):
            share = too_acc if i == j else ((1 - too_acc) / (k - 1) if k > 1 else 0.0)
            pred[j] += tp[i] * share
        hit[i] = tp[i] * (too_acc if k > 1 else 1.0)
    for j in range(k):
        pred[j] += fp / k
    sig = sum(tp) + fp
    return {"signal_ppv": sum(tp) / sig if sig else float("nan"), "tp": tp, "fp": fp, "pred": pred, "hit": hit,
            "site_ppv": [hit[j] / pred[j] if pred[j] else float("nan") for j in range(k)],
            "work_ups_per_true_cancer": sig / sum(tp) if sum(tp) else float("inf")}


def mced_tables():
    out = ["\nSynthetic MCED panel: five invented cancer classes, specificity 0.995, TOO accuracy 0.85 (uniform confusion). No real test.\n"]
    out.append("| class | prevalence | sensitivity | true signals per 100000 | predicted-site count | site PPV (signal and site both right) |")
    out.append("|---|---|---|---|---|---|")
    r = mced_overall(MCED_CLASSES, 0.995, 0.85)
    for (name, p, se), t, pr, sp_ in zip(MCED_CLASSES, r["tp"], r["pred"], r["site_ppv"]):
        out.append(f"| {name} | {p:.4f} | {se:.2f} | {t:.0f} | {pr:.0f} | {sp_:.3f} |")
    out.append(f"\nFalse-positive signals per 100000: {r['fp']:.0f}. Cross-cancer signal PPV: {r['signal_ppv']:.3f}. Signals per true cancer: {r['work_ups_per_true_cancer']:.2f}.\n")
    out.append("Cross-cancer PPV by specificity (same classes, TOO accuracy 0.85):\n")
    out.append("| specificity | signal PPV | lowest site PPV | highest site PPV |")
    out.append("|---|---|---|---|")
    for sp in (0.99, 0.995, 0.999):
        r = mced_overall(MCED_CLASSES, sp, 0.85)
        out.append(f"| {sp} | {r['signal_ppv']:.3f} | {min(r['site_ppv']):.3f} | {max(r['site_ppv']):.3f} |")
    return "\n".join(out)


def mced_selftest():
    ok = []
    one = [("x", 0.01, 0.9)]
    r = mced_overall(one, 0.95, 0.5)
    ok.append(abs(r["signal_ppv"] - predictive_values(0.9, 0.95, 0.01)[0]) < 1e-12)       # K=1 reduces to the single-test formula
    r = mced_overall(MCED_CLASSES, 0.995, 0.85)
    n_sig = sum(r["tp"]) + r["fp"]
    ok.append(abs(sum(r["pred"]) - n_sig) < 1e-6)                                         # every signal gets one predicted site
    ok.append(all(a <= b + 1e-12 for a, b in zip(r["hit"], r["tp"])))
    ok.append(sum(r["hit"]) / sum(r["pred"]) <= r["signal_ppv"] + 1e-12)                  # signal-and-site-correct fraction never exceeds signal PPV
    r1 = mced_overall(MCED_CLASSES, 0.999, 1.0)
    ok.append(abs(r1["signal_ppv"] - sum(c[1] * c[2] for c in MCED_CLASSES) / (sum(c[1] * c[2] for c in MCED_CLASSES) + 0.001 * (1 - sum(c[1] for c in MCED_CLASSES)))) < 1e-12)
    ok.append(mced_overall(MCED_CLASSES, 0.999, 0.85)["signal_ppv"] > mced_overall(MCED_CLASSES, 0.99, 0.85)["signal_ppv"])
    ok.append(mced_overall(MCED_CLASSES, 0.995, 0.95)["site_ppv"][0] > mced_overall(MCED_CLASSES, 0.995, 0.70)["site_ppv"][0])
    print("mced selftest:", ok)
    return all(ok)


def selftest():
    ok = []
    ppv, npv, r = predictive_values(0.9, 0.9, 0.01)
    ok.append(abs(ppv - 0.009 / 0.108) < 1e-12)                       # hand value 0.08333
    ok.append(abs(npv - 0.891 / (0.891 + 0.001)) < 1e-12)
    ok.append(abs(r - 0.099 / 0.009) < 1e-9)
    ok.append(abs(predictive_values(0.7, 0.8, 0.5)[0] - 0.7 / (0.7 + 0.2)) < 1e-12)   # prevalence 0.5: PPV = se/(se+1-sp)
    pv = [predictive_values(0.9, 0.95, p)[0] for p in PREV]
    ok.append(all(a < b for a, b in zip(pv, pv[1:])))                  # PPV rises with prevalence
    tp, fp, fn = per_100k(0.9, 0.95, 0.01)
    ok.append(abs(tp - 900) < 1e-6 and abs(fp - 4950) < 1e-6 and abs(fn - 100) < 1e-6)
    ok.append(serial_ppv(0.9, 0.95, 0.9, 0.995, 0.01) > predictive_values(0.9, 0.95, 0.01)[0])
    ok.append(abs(serial_ppv(0.9, 0.95, 1.0, 0.0, 0.01) - predictive_values(0.9, 0.95, 0.01)[0]) < 1e-12)  # always-positive second test changes nothing
    ok.append(abs(serial_ppv_shared(0.9, 0.95, 0.9, 0.995, 0.01, 0.0) - serial_ppv(0.9, 0.95, 0.9, 0.995, 0.01)) < 1e-12)   # shared 0 = independence
    sh = [serial_ppv_shared(0.9, 0.95, 0.9, 0.995, 0.01, x) for x in (0.0, 0.25, 0.5, 0.9, 1.0)]
    ok.append(all(a > b for a, b in zip(sh, sh[1:])))                  # PPV falls as false positives are shared
    ok.append(abs(sh[-1] - (0.9 * 0.01 * 0.9) / (0.9 * 0.01 * 0.9 + 0.05 * 0.99)) < 1e-12)   # shared 1: B removes no false positive
    ok.append(mced_selftest())
    print("selftest:", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    print(tables())
    if "--mced" in sys.argv:
        print(mced_tables())
