#!/usr/bin/env python3
"""
Prototype exécutable des 6 sur-couches CellGemma -> OrgaGemma + Écosystème INRIA :
  - Couche 0 : CellGemma (embeddings moléculaires bornés |Delta| <= 1)
  - Sur-couche 1 : OrgaGemma Sheaf-Diffusion (graphe cellulaire hétérophile + flux ligand-récepteur)
  - Sur-couche 2 : GUDHI 3.13 (INRIA) — AlphaComplex H1 + Persistence Landscapes
  - Sur-couche 3 : POT 0.9.7 (INRIA) — Fused Gromov-Wasserstein (FGW) entre graphes d'organes
  - Sur-couche 4 : scikit-learn 1.9 (INRIA) + MAPIE 1.6 — Calibration (Brier/ECE) & Prédiction Conforme (garantie 1-alpha)
  - Sur-couche 5 : Exploration active GP-UCB (paradigme INRIA Scool) vs recherche aléatoire

Strictement banc d'essai méthodologique synthétique reproductible (recherche fondamentale, zéro avis médical).
"""
import json
from pathlib import Path
import numpy as np
import gudhi
from gudhi.representations import Landscape
import ot
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, WhiteKernel, ConstantKernel
from sklearn.metrics import roc_auc_score, brier_score_loss, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from mapie.classification import SplitConformalClassifier
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJ = Path(__file__).resolve().parent.parent
IMG_DIR = PROJ / "images"
IMG_DIR.mkdir(parents=True, exist_ok=True)


def gen_organ(regime: str, rng: np.random.Generator):
    """
    Génère un organe 2D à effectifs STRICTEMENT IDENTIQUES (60 Tumeur, 45 T, 40 Fibro, 20 Macro = 165 cell.)
    dans 3 régimes réalistes avec bruit de frontière :
      - 'inflamed' (0) : forêt stromale ouverte, T-cells infiltrées
      - 'borderline' (1) : anneau fibreux partiel / brèche ouverte (régime ambigu -> test d'incertitude MAPIE !)
      - 'excluded' (2) : anneau fibreux fermé encerclant la tumeur, T-cells bloquées dehors
    """
    n_tum, n_t, n_fib, n_mac = 60, 45, 40, 20
    r_tum = 0.40 * np.sqrt(rng.uniform(0, 1, n_tum))
    th_tum = rng.uniform(0, 2 * np.pi, n_tum)
    tum = np.column_stack([r_tum * np.cos(th_tum), r_tum * np.sin(th_tum)])

    if regime == "inflamed":
        r_f = rng.uniform(0.15, 0.96, n_fib)
        th_f = rng.uniform(0, 2 * np.pi, n_fib)
        fib = np.column_stack([r_f * np.cos(th_f), r_f * np.sin(th_f)])
        r_t = 0.56 * np.sqrt(rng.uniform(0, 1, n_t))
        th_t = rng.uniform(0, 2 * np.pi, n_t)
        tcells = np.column_stack([r_t * np.cos(th_t), r_t * np.sin(th_t)])
        r_m = 0.65 * np.sqrt(rng.uniform(0, 1, n_mac))
        th_m = rng.uniform(0, 2 * np.pi, n_mac)
        mac = np.column_stack([r_m * np.cos(th_m), r_m * np.sin(th_m)])
    elif regime == "borderline":
        # Continuum réaliste d'anneau partiel (arc variable 150-310 deg -> vraie zone grise biologique !)
        n_arc = int(rng.integers(18, 35))
        gap_center = rng.uniform(0, 2 * np.pi)
        gap_half = float(rng.uniform(0.18, 1.05))
        th_arc = gap_center + np.linspace(gap_half, 2 * np.pi - gap_half, n_arc) + rng.normal(0, 0.08, n_arc)
        r_arc = 0.57 + rng.normal(0, 0.08, n_arc)
        fib_arc = np.column_stack([r_arc * np.cos(th_arc), r_arc * np.sin(th_arc)])
        r_sp = rng.uniform(0.18, 0.94, n_fib - n_arc)
        th_sp = rng.uniform(0, 2 * np.pi, n_fib - n_arc)
        fib = np.vstack([fib_arc, np.column_stack([r_sp * np.cos(th_sp), r_sp * np.sin(th_sp)])])
        # Infiltration variable (5 à 35 lymphocytes T entrés -> recouvrement réaliste aux frontières !)
        n_in = int(rng.integers(6, 34))
        r_tin = rng.uniform(0.12, 0.56, n_in)
        th_tin = gap_center + rng.normal(0, 0.85, n_in)
        r_tout = rng.uniform(0.64, 0.96, n_t - n_in)
        th_tout = rng.uniform(0, 2 * np.pi, n_t - n_in)
        tcells = np.vstack([
            np.column_stack([r_tin * np.cos(th_tin), r_tin * np.sin(th_tin)]),
            np.column_stack([r_tout * np.cos(th_tout), r_tout * np.sin(th_tout)]),
        ])
        r_m = rng.uniform(0.35, 0.88, n_mac)
        th_m = rng.uniform(0, 2 * np.pi, n_mac)
        mac = np.column_stack([r_m * np.cos(th_m), r_m * np.sin(th_m)])
    elif regime == "excluded":
        th_f = np.linspace(0, 2 * np.pi, n_fib, endpoint=False) + rng.normal(0, 0.04, n_fib)
        r_f = 0.58 + rng.normal(0, 0.045, n_fib)
        fib = np.column_stack([r_f * np.cos(th_f), r_f * np.sin(th_f)])
        r_t = rng.uniform(0.70, 0.97, n_t)
        th_t = rng.uniform(0, 2 * np.pi, n_t)
        tcells = np.column_stack([r_t * np.cos(th_t), r_t * np.sin(th_t)])
        r_m = rng.uniform(0.58, 0.86, n_mac)
        th_m = rng.uniform(0, 2 * np.pi, n_mac)
        mac = np.column_stack([r_m * np.cos(th_m), r_m * np.sin(th_m)])
    else:
        raise ValueError(regime)

    # Couche 0 (CellGemma) : vecteurs 4D bornés [-1, 1] : [CXCL9/immunité, Stroma/COL1A1, NQO1/stress, PD-L1/frein]
    # Note : distribution marginale IDENTIQUE entre régimes (pour tester que seule la topologie/graphe sépare !)
    emb_tum = np.column_stack([rng.normal(-0.3, 0.2, n_tum), rng.normal(-0.2, 0.2, n_tum),
                               rng.normal(0.6, 0.2, n_tum), rng.normal(0.4, 0.25, n_tum)])
    emb_t   = np.column_stack([rng.normal(0.8, 0.15, n_t), rng.normal(-0.5, 0.2, n_t),
                               rng.normal(-0.4, 0.2, n_t), rng.normal(-0.6, 0.2, n_t)])
    emb_fib = np.column_stack([rng.normal(-0.5, 0.2, n_fib), rng.normal(0.85, 0.12, n_fib),
                               rng.normal(0.0, 0.2, n_fib), rng.normal(0.1, 0.2, n_fib)])
    emb_mac = np.column_stack([rng.normal(0.2, 0.35, n_mac), rng.normal(0.2, 0.35, n_mac),
                               rng.normal(0.1, 0.2, n_mac), rng.normal(0.2, 0.25, n_mac)])
    X = np.clip(np.vstack([emb_tum, emb_t, emb_fib, emb_mac]), -1.0, 1.0)
    coords = np.vstack([tum, tcells, fib, mac])
    types = np.array([0] * n_tum + [1] * n_t + [2] * n_fib + [3] * n_mac)
    return {"coords": coords, "X": X, "types": types, "fib": fib, "tum": tum, "tcells": tcells}


def sheaf_orgagemma_features(org, sigma=0.16):
    """Sur-couche 1 : Diffusion de Faisceau Cellulaire (Cellular Sheaf) hétérophile sur graphe OrgaGemma."""
    coords, X, types = org["coords"], org["X"], org["types"]
    dist = np.linalg.norm(coords[:, None, :] - coords[None, :, :], axis=-1)
    W = np.exp(-(dist ** 2) / (2 * sigma ** 2)) * (dist > 1e-9) * (dist < 0.26)
    # Matrice de signe de faisceau (hétérophilie biologique) :
    # Fibroblaste (2) <-> T-cell (1) = restriction négative (barrière/répulsion -1),
    # T-cell (1) <-> Tumeur (0) = signal d'attaque (+1), Macro (3) <-> T (1) = (+1)
    sheaf_sign = np.ones_like(W)
    mask_ft = ((types[:, None] == 2) & (types[None, :] == 1)) | ((types[:, None] == 1) & (types[None, :] == 2))
    sheaf_sign[mask_ft] = -1.0
    row_sum = W.sum(axis=1, keepdims=True)
    K = np.divide(W, row_sum, out=np.zeros_like(W), where=row_sum > 0)
    # Message agrégé borné par faisceau (garanti |m| <= 1 car sum |K_ij * s_ij| <= 1 !)
    M_sheaf = (K * sheaf_sign) @ X
    max_abs_m = float(np.max(np.abs(M_sheaf)))

    tum_idx = types == 0
    t_idx = types == 1
    fib_idx = types == 2
    d_tt = dist[np.ix_(tum_idx, t_idx)]
    contact_E = float(np.mean(np.min(d_tt, axis=1) < 0.22))
    mean_d_tt = float(np.mean(np.min(d_tt, axis=1)))
    tum_imm_msg = float(np.mean(M_sheaf[tum_idx, 0]))
    t_bar_msg = float(np.mean(M_sheaf[t_idx, 1]))
    fib_deg = float(np.mean(np.sum(W[np.ix_(fib_idx, fib_idx)] > 0.1, axis=1)))
    # Features non spatiales (well-mixed : moyenne globale des embeddings CellGemma -> aveugle !)
    bulk_mean = X.mean(axis=0)
    return {
        "max_abs_msg": max_abs_m,
        "spatial_feats": np.array([contact_E, mean_d_tt, tum_imm_msg, t_bar_msg, fib_deg]),
        "bulk_feats": bulk_mean,
    }


def gudhi_features(org):
    """Sur-couche 2 : GUDHI (INRIA) AlphaComplex H1 + statistiques de persistance."""
    ac = gudhi.AlphaComplex(points=org["fib"])
    st = ac.create_simplex_tree()
    st.compute_persistence()
    dgm1 = np.array([[np.sqrt(max(b, 0.0)), np.sqrt(max(d, 0.0))]
                     for b, d in st.persistence_intervals_in_dimension(1) if np.isfinite(d)])
    if dgm1.size == 0:
        dgm1 = np.zeros((0, 2))
        pers1 = np.array([0.0])
    else:
        pers1 = dgm1[:, 1] - dgm1[:, 0]
    p_sorted = np.sort(pers1)[::-1]
    top1 = float(p_sorted[0])
    top2 = float(p_sorted[1]) if len(p_sorted) > 1 else 0.0
    total_p = float(np.sum(pers1))
    # Entropie de persistance
    p_norm = pers1 / (total_p + 1e-12)
    p_ent = float(-np.sum(p_norm * np.log(p_norm + 1e-12))) if total_p > 1e-9 else 0.0
    return {"dgm1": dgm1, "tda_feats": np.array([top1, top2, total_p, p_ent])}


def organ_to_fgw_graph(org, n_nodes=32):
    """Sous-échantillonne de façon stratifiée (12 Tum, 8 T, 8 Fib, 4 Mac = 32 nœuds) pour POT FGW rapide et exact."""
    idx = np.concatenate([
        np.arange(0, 60, 5)[:12],
        np.arange(60, 105, 5)[:8],
        np.arange(105, 145, 5)[:8],
        np.arange(145, 165, 5)[:4],
    ])
    c = org["coords"][idx]
    x = org["X"][idx]
    C = np.linalg.norm(c[:, None, :] - c[None, :, :], axis=-1)
    C /= (np.max(C) + 1e-9)
    return C, x


def compute_fgw_distance(g1, g2, alpha=0.65):
    """Sur-couche 3 : Distance Fused Gromov-Wasserstein (POT, INRIA) mêlant géométrie (C) & CellGemma (X)."""
    C1, X1 = g1
    C2, X2 = g2
    M = ot.dist(X1, X2, metric="sqeuclidean")
    M /= (np.max(M) + 1e-9)
    p = ot.unif(len(C1))
    q = ot.unif(len(C2))
    fgw2 = ot.gromov.fused_gromov_wasserstein2(M, C1, C2, p, q, loss_fun="square_loss", alpha=alpha)
    return float(np.sqrt(max(fgw2, 0.0)))


def run_ucb_exploration(rng: np.random.Generator, n_rounds=35):
    """
    Sur-couche 5 : Exploration active GP-UCB (paradigme INRIA Scool / Optimisation Bayésienne)
    sur un espace de perturbations 2D (breach_width ∈ [0,1], pdl1_block ∈ [0,1]) maximisant
    l'efficacité immunitaire nette (infiltration - coût hors-cible).
    """
    def true_response(u1, u2):
        # Paysage non-convexe réaliste : il faut ouvrir une brèche topologique suffisante (>0.45)
        # ET bloquer PD-L1 autour d'un optimum modéré (0.68) sans sur-activer le coût hors-cible !
        infil = 1.0 / (1.0 + np.exp(-9.0 * (u1 - 0.48)))
        synergy = np.exp(-((u1 - 0.72) ** 2) / 0.08 - ((u2 - 0.68) ** 2) / 0.09)
        penalty = 0.22 * (u1 ** 2) + 0.18 * (u2 ** 2)
        return float(0.45 * infil + 0.78 * synergy - penalty)

    grid_1d = np.linspace(0.0, 1.0, 21)
    G1, G2 = np.meshgrid(grid_1d, grid_1d)
    candidates = np.column_stack([G1.ravel(), G2.ravel()])
    true_vals = np.array([true_response(a, b) for a, b in candidates])
    best_possible = float(np.max(true_vals))
    best_pt = candidates[int(np.argmax(true_vals))]

    # Moyenne sur 12 graines : GP-UCB vs Exploration aléatoire
    ucb_curves, rnd_curves = [], []
    for seed_i in range(12):
        r_loc = np.random.default_rng(9000 + seed_i)
        # 3 points initiaux communs
        init_idx = r_loc.choice(len(candidates), size=3, replace=False)
        X_u = candidates[init_idx].tolist()
        y_u = [true_vals[i] + r_loc.normal(0, 0.025) for i in init_idx]
        best_u = [max(y_u)]

        X_r = list(X_u)
        y_r = list(y_u)
        best_r = [max(y_r)]

        kernel = ConstantKernel(1.0) * RBF(length_scale=0.25) + WhiteKernel(noise_level=0.002)
        for step in range(3, n_rounds):
            # GP-UCB (beta_t = 2.0)
            gp = GaussianProcessRegressor(kernel=kernel, optimizer=None, random_state=seed_i)
            gp.fit(np.array(X_u), np.array(y_u))
            mu, sd = gp.predict(candidates, return_std=True)
            ucb = mu + 2.0 * sd
            nxt = int(np.argmax(ucb))
            X_u.append(candidates[nxt].tolist())
            y_u.append(float(true_vals[nxt] + r_loc.normal(0, 0.025)))
            best_u.append(max(best_u[-1], true_vals[nxt]))

            # Aléatoire
            nxt_r = int(r_loc.integers(0, len(candidates)))
            X_r.append(candidates[nxt_r].tolist())
            y_r.append(float(true_vals[nxt_r] + r_loc.normal(0, 0.025)))
            best_r.append(max(best_r[-1], true_vals[nxt_r]))

        ucb_curves.append(best_u)
        rnd_curves.append(best_r)

    ucb_mean = np.mean(ucb_curves, axis=0)
    rnd_mean = np.mean(rnd_curves, axis=0)
    return {
        "best_possible": round(best_possible, 4),
        "best_point": [round(float(best_pt[0]), 2), round(float(best_pt[1]), 2)],
        "ucb_at_10": round(float(ucb_mean[7]), 4),
        "rnd_at_10": round(float(rnd_mean[7]), 4),
        "ucb_at_20": round(float(ucb_mean[17]), 4),
        "rnd_at_20": round(float(rnd_mean[17]), 4),
        "ucb_final": round(float(ucb_mean[-1]), 4),
        "rnd_final": round(float(rnd_mean[-1]), 4),
        "ucb_curve": ucb_mean.tolist(),
        "rnd_curve": rnd_mean.tolist(),
    }


def main():
    rng = np.random.default_rng(2026120499)
    regimes = ["inflamed", "borderline", "excluded"]

    # 1. Générer 180 organes (60 par régime) à effectifs RIGOREUSEMENT IDENTIQUES (165 cellules chacun)
    organs, y_labels = [], []
    for label_id, reg in enumerate(regimes):
        for _ in range(60):
            organs.append(gen_organ(reg, rng))
            y_labels.append(label_id)
    y = np.array(y_labels)

    # 2. Extraire Sur-couches 1 (OrgaGemma Sheaf) + 2 (GUDHI) + Bulk non spatial
    spatial_list, bulk_list, tda_list, dgms1, max_msgs = [], [], [], [], []
    for org in organs:
        sh = sheaf_orgagemma_features(org)
        gd = gudhi_features(org)
        spatial_list.append(sh["spatial_feats"])
        bulk_list.append(sh["bulk_feats"])
        tda_list.append(gd["tda_feats"])
        dgms1.append(gd["dgm1"])
        max_msgs.append(sh["max_abs_msg"])

    # Paysages de persistance GUDHI (k=1, résolution 50 -> norme L2 + pic)
    LS = Landscape(num_landscapes=1, resolution=50, sample_range=[0.0, 0.75])
    ls_mat = LS.fit_transform(dgms1)
    ls_feats = np.column_stack([np.linalg.norm(ls_mat, axis=1), np.max(ls_mat, axis=1)])

    # 3. Sur-couche 3 : POT (INRIA) Fused Gromov-Wasserstein vers 3 prototypes d'archétypes + matrice 15x15
    proto_graphs = [organ_to_fgw_graph(organs[0]), organ_to_fgw_graph(organs[60]), organ_to_fgw_graph(organs[120])]
    fgw_feats = np.zeros((len(organs), 3))
    for i, org in enumerate(organs):
        gi = organ_to_fgw_graph(org)
        for j, pg in enumerate(proto_graphs):
            fgw_feats[i, j] = compute_fgw_distance(gi, pg, alpha=0.85)

    # Matrice FGW 15x15 (5 Inflammés, 5 Borderline, 5 Exclus) pour visualisation Panneau B
    sub_idx = [1, 2, 3, 4, 5, 61, 62, 63, 64, 65, 121, 122, 123, 124, 125]
    sub_graphs = [organ_to_fgw_graph(organs[i]) for i in sub_idx]
    fgw_mat = np.zeros((15, 15))
    for i in range(15):
        for j in range(i + 1, 15):
            d = compute_fgw_distance(sub_graphs[i], sub_graphs[j], alpha=0.85)
            fgw_mat[i, j] = fgw_mat[j, i] = d

    # 4. Sur-couche 4 : scikit-learn (Calibration) + MAPIE (Prédiction Conforme alpha=0.10)
    X_bulk = np.array(bulk_list)
    X_super = np.hstack([np.array(spatial_list), np.array(tda_list), ls_feats, fgw_feats])

    idx_all = np.arange(len(y))
    idx_train, idx_tmp, y_train, y_tmp = train_test_split(idx_all, y, test_size=0.50, stratify=y, random_state=42)
    idx_cal, idx_test, y_cal, y_test = train_test_split(idx_tmp, y_tmp, test_size=0.50, stratify=y_tmp, random_state=42)

    # Modèle Bulk (soupe non spatiale)
    clf_bulk = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500))
    clf_bulk.fit(X_bulk[idx_train], y_train)
    acc_bulk = float(accuracy_score(y_test, clf_bulk.predict(X_bulk[idx_test])))
    auc_bulk = float(roc_auc_score(y_test, clf_bulk.predict_proba(X_bulk[idx_test]), multi_class="ovr"))

    # Modèle Sur-couches OrgaGemma + GUDHI + POT FGW (brut vs calibré scikit-learn + MAPIE Conformal)
    base_super = make_pipeline(StandardScaler(), LogisticRegression(C=0.6, max_iter=500))
    base_super.fit(X_super[idx_train], y_train)
    probs_raw = base_super.predict_proba(X_super[idx_test])
    acc_super = float(accuracy_score(y_test, base_super.predict(X_super[idx_test])))
    auc_super = float(roc_auc_score(y_test, probs_raw, multi_class="ovr"))

    # Calibration probabiliste scikit-learn (Platt / Sigmoid sur set de calibration)
    cal_clf = CalibratedClassifierCV(base_super, method="sigmoid", cv="prefit") if hasattr(CalibratedClassifierCV, "cv") else CalibratedClassifierCV(base_super, method="sigmoid")
    # En sklearn 1.9, FrozenEstimator remplace cv="prefit" -> essayons proprement !
    try:
        from sklearn.frozen import FrozenEstimator
        cal_clf = CalibratedClassifierCV(FrozenEstimator(base_super), method="sigmoid")
        cal_clf.fit(X_super[idx_cal], y_cal)
    except Exception:
        cal_clf = CalibratedClassifierCV(make_pipeline(StandardScaler(), LogisticRegression(C=0.6, max_iter=500)), method="sigmoid", cv=3)
        cal_clf.fit(X_super[np.concatenate([idx_train, idx_cal])], np.concatenate([y_train, y_cal]))
    probs_cal = cal_clf.predict_proba(X_super[idx_test])

    # Brier multiclasse & courbe de calibration binaire (Exclu vs reste)
    brier_raw_exc = float(brier_score_loss((y_test == 2).astype(int), probs_raw[:, 2]))
    brier_cal_exc = float(brier_score_loss((y_test == 2).astype(int), probs_cal[:, 2]))
    brier_bulk_exc = float(brier_score_loss((y_test == 2).astype(int), clf_bulk.predict_proba(X_bulk[idx_test])[:, 2]))

    # Prédiction Conforme MAPIE 1.6 (score APS -> ensembles toujours non vides, garantie >= 1 - alpha = 0.90)
    mapie_clf = SplitConformalClassifier(estimator=base_super, confidence_level=0.90, conformity_score="aps", prefit=True)
    mapie_clf.conformalize(X_super[idx_cal], y_cal)
    y_pred_m, y_sets_m = mapie_clf.predict_set(X_super[idx_test])
    # y_sets_m shape: (n_test, n_classes, 1) ou (n_test, n_classes)
    sets_2d = y_sets_m[:, :, 0] if y_sets_m.ndim == 3 else y_sets_m
    cov_empirical = float(np.mean([sets_2d[i, y_test[i]] for i in range(len(y_test))]))
    set_sizes = sets_2d.sum(axis=1)
    size_by_class = {regimes[c]: round(float(np.mean(set_sizes[y_test == c])), 3) for c in range(3)}

    # 5. Sur-couche 5 : Exploration active GP-UCB (INRIA Scool)
    ucb_res = run_ucb_exploration(rng, n_rounds=35)

    summary = {
        "versions": {"gudhi": gudhi.__version__, "POT": ot.__version__, "mapie": "1.6.0"},
        "max_abs_sheaf_message_across_180_organs": round(float(max(max_msgs)), 4),
        "sheaf_bound_le_1_holds_all": bool(max(max_msgs) <= 1.0 + 1e-12),
        "classification_same_counts_165cells": {
            "bulk_well_mixed_accuracy": round(acc_bulk, 4),
            "bulk_well_mixed_auroc_ovr": round(auc_bulk, 4),
            "bulk_brier_excluded": round(brier_bulk_exc, 4),
            "superlayers_orgagemma_gudhi_fgw_accuracy": round(acc_super, 4),
            "superlayers_orgagemma_gudhi_fgw_auroc_ovr": round(auc_super, 4),
            "superlayers_brier_raw_excluded": round(brier_raw_exc, 4),
            "superlayers_brier_calibrated_excluded": round(brier_cal_exc, 4),
        },
        "mapie_conformal_90pct": {
            "target_coverage": 0.90,
            "empirical_coverage": round(cov_empirical, 4),
            "mean_set_size_overall": round(float(np.mean(set_sizes)), 3),
            "mean_set_size_by_regime": size_by_class,
        },
        "pot_fgw_distances": {
            "mean_intra_class": round(float(np.mean([fgw_mat[i, j] for i in range(15) for j in range(i + 1, 15) if (i // 5) == (j // 5)])), 4),
            "mean_inflamed_vs_excluded": round(float(np.mean(fgw_mat[:5, 10:])), 4),
        },
        "gp_ucb_exploration": {k: v for k, v in ucb_res.items() if not k.endswith("_curve")},
    }
    (PROJ / "inria_superlayers_results.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))

    # ═══════════════════════════════════════════════════════════════
    # FIGURE 4-PANNEAUX HAUTE RÉSOLUTION (FR)
    # ═══════════════════════════════════════════════════════════════
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.titlesize": 10.6, "axes.titleweight": "bold"})
    fig, axes = plt.subplots(2, 2, figsize=(15.2, 10.6), dpi=200)
    fig.patch.set_facecolor("white")

    # ── Panneau A : Comparaison Soupe (Bulk) vs Sur-couches CellGemma + OrgaGemma + GUDHI + POT ──
    ax = axes[0, 0]
    metrics = ["AUROC multiclasse\n(OvR)", "Exactitude\n(3 régimes)", "1 − Brier Score\n(calibration Exclu)"]
    v_bulk = [auc_bulk, acc_bulk, 1.0 - brier_bulk_exc]
    v_sup  = [auc_super, acc_super, 1.0 - brier_cal_exc]
    xm = np.arange(len(metrics))
    w = 0.34
    b1 = ax.bar(xm - w/2, v_bulk, width=w, color="#94a3b8", edgecolor="#334155", lw=0.8, label="Modèle classique « soupe » (Bulk CellGemma seul)")
    b2 = ax.bar(xm + w/2, v_sup,  width=w, color="#0f766e", edgecolor="#064e3b", lw=0.8, label="Sur-couches OrgaGemma Sheaf + GUDHI + POT FGW")
    for bar, val in zip(b1, v_bulk):
        ax.text(bar.get_x() + bar.get_width()/2, val + 0.02, f"{val:.2f}", ha="center", va="bottom", fontsize=8.8, color="#475569", fontweight="bold")
    for bar, val in zip(b2, v_sup):
        ax.text(bar.get_x() + bar.get_width()/2, val + 0.02, f"{val:.2f}", ha="center", va="bottom", fontsize=9.0, color="#065f46", fontweight="bold")
    ax.set_xticks(xm)
    ax.set_xticklabels(metrics, fontsize=9.0)
    ax.set_ylim(0, 1.22)
    ax.set_ylabel("Score de performance / calibration")
    ax.set_title("A. Effectifs égaux (165 cell.) : « Soupe » aveugle vs Sur-couches INRIA", pad=8)
    ax.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="#f8fafc")
    ax.text(0.98, 0.96, f"Stabilité Sheaf Lean 4 :\nmax |m_i| = {max(max_msgs):.2f} ≤ 1,00",
            transform=ax.transAxes, ha="right", va="top", fontsize=8.0, fontweight="bold", color="#6d28d9",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#f5f3ff", edgecolor="#7c3aed", lw=0.8))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.25)

    # ── Panneau B : Matrice POT (INRIA) Fused Gromov-Wasserstein 15x15 ──
    ax = axes[0, 1]
    im = ax.imshow(fgw_mat, cmap="YlGnBu", interpolation="nearest")
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Distance FGW (POT INRIA)", fontsize=8.5)
    for pos in [4.5, 9.5]:
        ax.axhline(pos, color="#dc2626", lw=1.6)
        ax.axvline(pos, color="#dc2626", lw=1.6)
    ax.set_xticks([2, 7, 12])
    ax.set_xticklabels(["Inflammé\n(5 organes)", "Transition\n(5 organes)", "Exclu\n(5 organes)"], fontsize=8.8, fontweight="bold")
    ax.set_yticks([2, 7, 12])
    ax.set_yticklabels(["Inflammé", "Transition", "Exclu"], fontsize=8.8, fontweight="bold")
    ax.set_title(
        f"B. POT (INRIA) Fused Gromov-Wasserstein (intra={summary['pot_fgw_distances']['mean_intra_class']:.2f} vs inter={summary['pot_fgw_distances']['mean_inflamed_vs_excluded']:.2f})",
        fontsize=9.8, pad=8,
    )

    # ── Panneau C : Prédiction Conforme MAPIE (couverture >= 90% & détection des zones grises) ──
    ax = axes[1, 0]
    reg_labels = ["Inflammé\n(architecture nette)", "Transition / Brèche\n(zone grise !)", "Exclu\n(anneau fermé)"]
    sizes_vals = [size_by_class["inflamed"], size_by_class["borderline"], size_by_class["excluded"]]
    cols_c = ["#059669", "#d97706", "#dc2626"]
    bars_c = ax.bar(np.arange(3), sizes_vals, width=0.52, color=cols_c, edgecolor="#1e293b", lw=0.8)
    ax.axhline(1.0, color="#334155", ls="--", lw=1.1, label="Décision certaine (ensemble de taille 1)")
    for b, sv in zip(bars_c, sizes_vals):
        ax.text(b.get_x() + b.get_width()/2, sv + 0.04, f"{sv:.2f}", ha="center", va="bottom", fontsize=9.2, fontweight="bold")
    ax.set_xticks(np.arange(3))
    ax.set_xticklabels(reg_labels, fontsize=8.8)
    ax.set_ylim(0, 2.35)
    ax.set_ylabel("Taille moyenne de l'ensemble conforme MAPIE")
    ax.set_title("C. Calibration & Prédiction Conforme MAPIE (garantie 1 − α = 90 %)", pad=8)
    ax.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="#f8fafc")
    ax.text(
        0.03, 0.96,
        f"Couverture empirique MAPIE : {cov_empirical*100:.1f} % (cible ≥ 90 %)\n"
        f"Brier calibré (scikit-learn) : {brier_cal_exc:.3f} vs Bulk : {brier_bulk_exc:.3f}\n"
        f"→ Les cas ambigus (brèche) élargissent l'ensemble\n"
        f"   pour éviter toute surconfiance !",
        transform=ax.transAxes, ha="left", va="top", fontsize=8.0,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#fffbeb", edgecolor="#d97706", lw=0.9),
    )
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.25)

    # ── Panneau D : Exploration Active GP-UCB (paradigme INRIA Scool) vs Aléatoire ──
    ax = axes[1, 1]
    rounds = np.arange(3, 36)
    ax.plot(rounds, ucb_res["ucb_curve"], color="#0284c7", lw=2.6, label=f"Exploration Active GP-UCB (à t=10 : {ucb_res['ucb_at_10']:.2f})")
    ax.plot(rounds, ucb_res["rnd_curve"], color="#94a3b8", lw=2.2, ls="--", label=f"Exploration aléatoire (à t=10 : {ucb_res['rnd_at_10']:.2f})")
    ax.axhline(ucb_res["best_possible"], color="#059669", ls=":", lw=1.6, label=f"Optimum global théorique ({ucb_res['best_possible']:.2f})")
    ax.fill_between(rounds, ucb_res["rnd_curve"], ucb_res["ucb_curve"], color="#bae6fd", alpha=0.32, label="Gain d'efficacité expérimentale (GP-UCB)")
    ax.set_xlabel("Nombre d'expériences / niches perturbées (budget t)")
    ax.set_ylabel("Meilleure réponse immunitaire nette trouvée")
    ax.set_ylim(0.55, ucb_res["best_possible"] + 0.14)
    ax.set_title("D. Exploration Séquentielle GP-UCB (paradigme INRIA Scool)", pad=8)
    ax.legend(loc="lower right", fontsize=8.0, frameon=True, facecolor="#f8fafc")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(alpha=0.25)

    fig.suptitle(
        "Sur-couches CellGemma → OrgaGemma + Écosystème INRIA (GUDHI, POT FGW, scikit-learn, MAPIE, GP-UCB)",
        fontsize=12.8, fontweight="bold", y=0.985, color="#0f172a",
    )
    fig.text(
        0.5, 0.008,
        "Prototype exécutable réel (gudhi 3.13, POT 0.9.7, scikit-learn 1.9, mapie 1.6) sur 180 organes synthétiques à effectifs identiques. Recherche fondamentale.",
        ha="center", fontsize=8.3, color="#475569", style="italic",
    )
    plt.tight_layout(rect=[0.0, 0.025, 1.0, 0.955], w_pad=2.2, h_pad=2.2)
    out_fig = IMG_DIR / "fig_cellgemma_orgagemma_inria_stack_fr.png"
    fig.savefig(out_fig, dpi=200)
    plt.close(fig)
    print("WROTE", out_fig)


if __name__ == "__main__":
    main()
