#!/usr/bin/env python3
"""POST HOC (not in the rules): do the half-A selected P1 edges of brca_tcga_gdc exist in the half-B graph?
Written 2026-12-13 by a language model (Claude), after the verdict of results/d234_p1_third_cancer_20261213_facts.md.
Run: python3 -I -B sim/posthoc_d234_p1_third_cancer_edges.py"""
import os
import sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, run_d234_phase2 as d, run_d234_p1_third_cancer as t
c = d._fetch_cbioportal_cohort('brca_tcga_gdc')
M, names, pids = c['M_full'], c['all_genes'], c['patient_ids']
print('data sha', t.data_sha(M, names, pids))
ha, hb = d.split_half_indices(pids)
panel = d._select_top30_panel_on_half_a(M, names, ha, 30)
nm = [names[j] for j in panel]
for lab, h in (('A', ha), ('B', hb)):
    au, aa, al, ed = d.build_corr_graph(M[h][:, panel].astype(float), 0.08)
    es = {(nm[u], nm[v]) for u, v in ed}
    print(lab, 'edges', len(ed))
    for e in [('TP53','USH2A'),('TBX3','CUBN'),('PIK3CA','TTN'),('ABCA13','MAP2K4'),('MAP3K1','ADGRV1')]:
        print('  ', e, 'in', lab, e in es or e[::-1] in es)
fa = M[ha].mean(0); fb = M[hb].mean(0)
print('panel freq half A min/median/max', fa[panel].min(), np.median(fa[panel]), fa[panel].max())
