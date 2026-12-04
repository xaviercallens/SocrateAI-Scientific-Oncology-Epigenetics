"""Does OrgaGemma contribute to its only external comparison (D27 G_body vs MSK-MET sinks)?
Repo JSON only, no network.  Usage: python3 -I -B gbody_check.py --selftest | --run OUT.json"""
import sys, json, itertools
import numpy as np
RES = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "results", "")
S = ["Liver_Met", "Lymph_Node_Met", "Lung_Met", "Bone_Met", "Peritoneum_Met", "Brain_Met"]


def ranks(x):
    x = np.asarray(x, float)
    return np.array([(x < v).sum() + ((x == v).sum() + 1) / 2 for v in x])


def rho(a, b):
    return float(np.corrcoef(ranks(a), ranks(b))[0, 1])


def flux(edges, esc):
    return [sum(esc[e["source_organ"]] * e["tropism_weight"] for e in edges if e["target_site"] == s) for s in S]


def selftest():
    assert abs(rho([1, 2, 3, 4], [10, 20, 30, 40]) - 1) < 1e-12
    assert abs(rho([1, 2, 3, 4], [4, 3, 2, 1]) + 1) < 1e-12
    e = [dict(source_organ="x", target_site="Liver_Met", tropism_weight=.5)]
    assert flux(e, {"x": 2})[0] == 1.0 and flux(e, {"x": 2})[1] == 0
    print("SELFTEST PASS")


def run(out):
    d27 = json.load(open(RES + "ext_d27_orgagemma_multi_organ_atlas.json"))["macro_body_metastatic_graph"]
    d30 = json.load(open(RES + "ext_d30_10organ_adversarial_countertests.json"))
    ct = d30["adversarial_countertests_CT01_to_CT10"]["CT-07"]
    E = d27["directed_edges"]
    scores = d27["organ_escape_scores"]
    esc = {k: v["composite_escape_index"] for k, v in scores.items()}
    org = list(esc)
    obs = {k: [ct[key][s] for s in S] for k, key in (
        ("all_composite", "live_msk_met_6sink_counts_all_10143"),
        ("5solid", "live_msk_met_6sink_counts_d27_5solid"),
        ("10solid", "live_msk_met_6sink_counts_d30_10solid"))}
    strict = dict(ct["live_msk_met_6sink_counts_all_10143"])
    strict["Peritoneum_Met"] = 674
    obs["all_strict"] = [strict[s] for s in S]
    full = flux(E, esc)
    assert max(abs(f - ct["d27_predicted_6sink_flux"][s]) for f, s in zip(full, S)) < 2e-3, "flux not reproduced"
    res = {"flux_reproduced": dict(zip(S, full)), "variants": {}}
    for name, o in obs.items():
        r_full = rho(full, o)
        perm = np.array([rho(flux(E, dict(zip(org, p))), o) for p in itertools.permutations([esc[k] for k in org])])
        chance = np.array([rho(p, o) for p in itertools.permutations(range(6))])
        res["variants"][name] = {
            "full_OrgaGemma": r_full,
            "escape_constant_1": rho(flux(E, dict.fromkeys(org, 1.0)), o),
            "escape_FGA_factor_only": rho(flux(E, {k: scores[k]["fga_log_factor_exp_beta"] for k in org}), o),
            "escape_spatial_R_only": rho(flux(E, {k: scores[k]["R_modifier_spatial"] for k in org}), o),
            "edge_count_per_sink_no_weights": rho([sum(e["target_site"] == s for e in E) for s in S], o),
            "escape_permuted_720": dict(mean=float(perm.mean()), min=float(perm.min()), max=float(perm.max()),
                                        frac_ge_full=float(np.mean(perm >= r_full - 1e-12))),
            "random_sink_order_720": dict(frac_ge_full=float(np.mean(chance >= r_full - 1e-12)))}
    mat = d30["live_msk_met_empirical_organotropism"]["per_cancer_organotropism_matrix"]
    ct_of = {"Pancreas": "Pancreatic Cancer", "Colon": "Colorectal Cancer", "Lung": "Non-Small Cell Lung Cancer",
             "Liver": "Hepatobiliary Cancer", "Esophagus": "Esophagogastric Cancer"}
    prov = {}
    for e in E:
        o = e["source_organ"]
        seen = mat[ct_of[o]]["p_target_given_primary_all"][e["target_site"]] if o in ct_of else None
        prov.setdefault(e["provenance"], []).append((o, e["target_site"], e["tropism_weight"], seen))
    res["edge_provenance"] = prov
    rowsum = {k: np.array([v["p_target_given_primary_all"][s] for s in S]) for k, v in mat.items()}
    rows = {}
    for o, c in ct_of.items():
        y = rowsum[c]
        pred = np.array([sum(e["tropism_weight"] for e in E if e["source_organ"] == o and e["target_site"] == s) for s in S])
        others = [v for k, v in rowsum.items() if k != c]
        loo = np.mean(others, axis=0)
        uni = np.mean([v.sum() for v in others]) / 6
        rows[o] = dict(provenance=sorted({e["provenance"] for e in E if e["source_organ"] == o}),
                       mae_d27=float(np.abs(pred - y).mean()), mae_zero=float(np.abs(y).mean()),
                       mae_uniform=float(np.abs(uni - y).mean()),
                       mae_leave_organ_out_mean=float(np.abs(loo - y).mean()), n_other_cancers=len(others))
    res["per_organ_mae_all8bin_fractions"] = rows
    res["cancers_in_matrix"] = list(mat)
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(res["variants"], indent=1))
    for k, v in prov.items():
        print(k, len(v), v)
    print(json.dumps(rows, indent=1))
    print(list(mat))


if __name__ == "__main__":
    selftest()
    if sys.argv[1] == "--run":
        run(sys.argv[2])
