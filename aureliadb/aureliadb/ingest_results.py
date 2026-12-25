"""Ingest ``results/*_facts.md`` hand-back files into AureliaDB (run after ``lia ingest``).

``lia ingest`` rebuilds the database from the ``ext_d<N>`` packages, ``sim/`` scripts and ``LL.md``. It does not
read the later registered tests (CellGemma, OrgaCell, OrgaGemma, replays, D234 follow-ups). This step adds every
``results/*_facts.md`` that is not yet in the ``experiments`` table, as one row per file, with the id ``R_<stem>``.

Outcome class, in this order (never invented):
  1. ``MANUAL``: verdicts read by hand from the facts file (listed below, with the reason).
  2. an explicit verdict word (PASS / FAIL / NULL / REGISTRABLE) in the first 14 lines of the file;
  3. the database's own ``classify_outcome`` on title and headline.
Rows of kind 2 and 3 carry ``[auto: ...]`` at the start of the headline: they are not human-checked.

Written by a language model (Claude). Not human-checked.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

from .db import AureliaDB
from .oreo_ledger import classify_outcome

# Verdicts read by hand in the facts files (2026-12-13). Keys are file stems without "_facts".
MANUAL: dict[str, tuple[str, str]] = {
    "cellgemma_ipsc_ctx3_20261212": ("FALSIFIED", "registered FAIL: three-context blend -0.0358, matched null p 0.005"),
    "cellgemma_latent_probe_20261213": ("MIXED", "last layer PASS (+0.0458) but below the text baseline (0.0937); middle layer FAIL"),
    "mait_nb_replay_20261213": ("MIXED", "R1 reproduced (98 genes), R2 MR1 statement not confirmed"),
    "nrts_replay_20261213": ("RECOVERY", "published counts reproduced exactly; signature specific against matched random panels"),
    "d234_p1_third_cancer_20261213": ("FALSIFIED", "registered FAIL on TCGA breast: difference 0.000, matched panel null p 0.70"),
    "decode_length_diagnostic_20261213": ("NULL", "diagnostic: the token limit and early stop are not the cause of the CD4 failure"),
    "brd9_crc_dual_axis_replay_20261214": (
        "MIXED",
        "R0 Brd9 knockdown (-1.0504, exact p 0.000137) and R5 KO specificity vs Limch1-KO/Rad51d-KO (exact p 0.0143/0.0286, Cdk4 -0.7121 BH q 0.00685, Cdkn1b +0.8512) confirmed; R1-R4 not confirmed vs matched random panels (p 0.134-0.411) and Jak2 rises (+0.8017, p 0.00142)",
    ),
    "nsclc_blood_icb_replay_20261214": (
        "MIXED",
        "R1 baseline 1L NSCLC immune depression (+0.5996, perm/panel p 0.0005), R2 baseline upregulation asymmetry (19,867/26,451 probes, 62.44% up, perm p 0.0099), and R3a 1LIO 10/10 longitudinal upregulation (+0.2498, perm p 0.0005, panel p 0.0040) confirmed; R3b CHTIO downregulation and R5 Table 3 longitudinal quiescence refuted; R3c/R4 not confirmed vs matched panels",
    ),
    "mbd2_kcc07_breast_replay_20261214": (
        "MIXED",
        "R0 siMbd2 knockdown (Mbd2 rank #1 genome-wide -1.1446 mod_q 0.00668; Plau -0.6489), R2 KCC-07 7-gene marker program (7/7 +0.9591, matched panels p 0.000500, Postn -2.759 q 0.040), R4a continuous genome-wide KCC-07 vs siMbd2 divergence (Spearman rho +0.0459), and R4b Fig. 5D 5/5 pattern confirmed; R1/R3 DEG counts/asymmetry not confirmed under conservative moderated-t",
    ),
    "mmrd_mhci_cicb_crc_replay_20261214": (
        "MIXED",
        "R0 Mlh1 deletion (-0.737, exact p 0.0238), R2a MMRp Wnt surge (9/9 +2.380, exact p 0.0143, panel p 0.000500), and R3a cICB cytotoxic CD8+ surge exceeding CD4+ in B2m-KO MHC-IKO CT26 (+2.389, Cd8a +3.83/Cd8b1 +3.20 > Cd4 +1.77, exact p 0.0143, panel p 0.000500) confirmed; R1a/R1b/R2b/R3b not confirmed (R1b and R2b beat panels p<=0.004 and miss exact perm at p=0.057/0.056)",
    ),
    "cross_cohort_crc_wnt_cyt_transfer_20261215": (
        "MIXED",
        "Cross-cohort synthesis of surviving AureliaDB/OncoGraph signals from Loops 1, 2, and 4 across 3 independent European human CRC cohorts (GSE39582 n=519, GSE13294 n=155, GSE18088 n=53; 727 primary tumours): H1 WNT_9 (+0.570/+0.957/+0.491), H2 CYT_8 (+0.450/+0.870/+0.410), and H4 zero-refit S_cross AUROC (0.861/0.905/0.895, negative matched-null shares -16.6% to -3.5%, 4/4 frozen L2 transfers 0.891-0.916, survives proximal/distal sidedness) CONFIRMED 3/3; H3 continuous Wnt-CD8 coupling (2/3, non-negative inside pMMR), H5 BRD9->CDK4/CDKN1B bulk co-expression (0/3), and H6 untreated B2M-low dMMR persistence (1/2, drops to +0.077 in GSE39582) NOT CONFIRMED",
    ),
    "pmmr_crc_rfs_prognostic_20261215": (
        "NULL",
        "Stage-adjusted RFS/PFS prognosis inside Stage I-IV pMMR/MSS/non-CMS1 CRC across 3 independent cohorts (GSE39582 n=431, TCGA-COADREAD n=438, Sidra-LUMC AC-ICAM n=266; 1,135 patients, 365 events): all 5 pre-registered hypotheses (P1 CYT_8, P2 WNT_9, P3 S_cross, P4a STROMA_6, P4b CYT_8 adj Stage+STROMA_6) NOT CONFIRMED under per-cohort dual-null bars; CYT_8 shows modest protective direction (HR 0.806-0.881; 0.800-0.877 after STROMA_6 adj) but fails simultaneous p_perm<0.05 and p_panel<0.05 in individual cohorts, while S_cross cancels in GSE39582 (HR 0.978)",
    ),
    "crc_rnaseq_crossplatform_stroma_20261215": (
        "MIXED",
        "Cross-platform Microarray (GSE39582) to Bulk RNA-seq & MS Proteomics transfer + STROMA_6/CMS4 control across 1,010 RNA-seq and 95 MS proteomics CRCs: X1 RNA-seq transfer CONFIRMED 2/2 (TCGA S_cross 0.848 / frozen L2 0.879; CPTAC 0.868 / frozen L2 0.996), X2 STROMA_6 residualization CONFIRMED 2/2 (TCGA 0.847, CPTAC 0.854; works in stroma-high and stroma-low strata), X3 Sidra-LUMC CMS1 vs CMS2 (0.889/0.986) and CMS1 vs stromal CMS4 (0.827/0.888) CONFIRMED, X5 TCGA B2M-low MSI-H persistence (+0.633, 8/8 genes, p_panel 0.0005) CONFIRMED; X4 CPTAC MS proteomics NOT CONFIRMED (X4a STROMA_6 RNA-protein +0.550 PASS, X4b sparse DDA CD8A/CD3E 0.474 FAIL)",
    ),
    "icb_treated_b2m_cd40_response_20261216": (
        "MIXED",
        "Human ICB-treated evaluation across 4 cohorts (mel_dfci_2019 n=121, GSE91061 n=109 paired Pre/On, GSE176307 urothelial n=88, GSE179351 MSS CRC/PDAC cICB n=54): I2b CONFIRMED (GSE91061 paired LICENSE_4 +0.286 p_panel 0.002 and On-treatment CYT_8+LICENSE_4 AUROC 0.716 > Pre 0.659, p_panel 0.0015), and I3a B2M-low melanoma paired surge PASS (CYT_8 +0.951 8/8, LICENSE_4 +0.767 4/4, both p_panel 0.0005); I1a/I1b pre-treatment RECIST (0/3), I2a/I3 overall (MSS CRC cICB LICENSE_4 drops -0.733; pre-tx B2M-low AUROC 0.456), and I4a OS (passes GSE176307 HR 0.666, misses mel_dfci OS HR 0.833; PFS passes both) NOT CONFIRMED; I4b STROMA_6 adverse OS under ICB REFUTED (HR 0.820/0.967)",
    ),
    "singlecell_crc_icb_compartments_20261216": (
        "MIXED",
        "Single-cell compartment dissection across 107,394 cells (GSE132465 SMC Korea, GSE144735 KUL3 Belgium, GSE120575 melanoma CD45+ ICB): SC3 CONFIRMED (pure malignant epithelial B2M vs pure CD8+ T-cell CYT_8 rho=+0.427, p_perm 0.0205, p_panel_2000 0.0150, deconvolving ~40% bulk immune-mixing inflation from rho=+0.728); SC1b compartment localization STRONG PASS 3/3 (CYT_8 +0.918, STROMA_6 +1.548, LICENSE_4 +0.478, all p=0.0005) while SC1 overall NOT CONFIRMED strictly on SC1a paired Tumor-Normal WNT_9 (+0.1401 vs +0.15 cutoff despite 9/9 up in both countries, p=0.0005); SC2 pure epithelial test rules out bulk masking for Loop 1 BRD9->CDK4/CDKN1B (rho(BRD9,CDK4)=-0.567, D_BRD9=-0.577 across 28 tumors); SC4 GSE120575 raw CD45+ ICB AUROC REFUTED (0.131/0.133) with matched-panel null (0.211-0.253) exposing global library detection-rate shift (11.7% vs 14.7%), while paired Pre->Post CD45+ LICENSE_4 surges +0.591 (p_panel 0.0010)",
    ),
    "clinical_pooled_crc_pancancer_20261216": (
        "MIXED",
        "Full clinical/mutation-adjusted pooled meta-analysis & pan-cancer extension across 3,071 patients in 4 cancers: C1 CONFIRMED in pooled pMMR/MSS CRC (n=1,135, 365 ev, adj Stage+Age+Sex+Sidedness+Chemo+KRAS+BRAF+TP53+STROMA_6: CYT_8 HR_FE=HR_RE=0.829, I2=0%, p_perm=0.002, p_panel=0.0005, strengthening monotonically vs Stage-only 0.855); C2a CONFIRMED (CRC LICENSE_4 HR_FE=0.844, p_panel=0.0125); C3a CONFIRMED (pan-cancer LUAD/BRCA/SKCM n=1,936 OS CYT_8 HR_FE=0.761, p_panel=0.0135, passes BRCA 0.728 & SKCM 0.669); C3b CONFIRMED with zero heterogeneity (pan-cancer LICENSE_4 OS HR_FE=HR_RE=0.720, I2=0%, p_panel=0.0015, passing 3/3 organs individually on BOTH OS and PFS: LUAD 0.756, BRCA 0.760, SKCM 0.662; 4-cancer grand OS HR 0.792 p=2.3e-10); C2b/C4 STROMA_6 NOT CONFIRMED universally (CRC 1.071, pan-can 1.092) yet specifically adverse in Breast Cancer (TCGA-BRCA OS HR 1.220 p_panel=0.028, PFS 1.243 p_panel=0.017)",
    ),
    "nb_sting_plasticity_replay_20261217": (
        "MIXED",
        "Loop 11 replay of Di Giulio et al. EMBO Rep 2026 (PMID:43143519, GSE316865, n=40, 10x4 neuroblastoma bulk RNA-seq): 9/10 CONFIRMED vs exact C(8,4)=70 / 4,900 permutations and 2,000 matched PC panels — R0a-R0c checks PASS (STING1 OE +7.988, MYCN +8.287, MES-ADRN +8.563/+6.769, CTA_DEMETH_8 +1.836); R1 STING1 MES>ADRN (+5.616 vs LAN-1, +4.980 vs SK-N-MYC; caveat CGAS near-zero/opposite -0.23/-0.04); R2 MES-selective diABZI ISG_IFN_12 (+4.143 vs -0.003/+0.002, int +4.146/+4.141, p_pan=0.0005); R4a GSK-3484862 STING1 (+2.180, MYCN -0.01, MES-ADRN +0.807 = 11.9% of gap); R4b GSK-3484862 x diABZI synergy (+4.392, int +4.390, 106.0% of SK-N-SH, p_pan=0.0005, vs non-specific basal ISG +0.290 p_pan=0.228); R5 MHCI_APM_6 (+1.310 SK-N-SH; +1.166 GSK + +1.086 diABZI = +2.252); R6 frozen STROMA_6 tracks tumor-intrinsic MES in pure NB cells with 0 CAFs (+7.304/+4.391). R3 strict refractoriness after STING1 OE NOT CONFIRMED: reproducible partial rescue in LAN-1 STING+ (+1.383, 33.4% of SK-N-SH, p_ex=0.0143, p_pan=0.0005, 17 up/0 dn DEGs, tonic +0.034; exploratory ISG15 +4.14/IFIT1 +3.84 vs flat STAT1/IRF7/OAS1/RSAD2/CCL5/CXCL10)",
    ),
    "jepa_biolm_b2_external_20261218": (
        "FALSIFIED",
        "External HiveMind PR #1194 (ff2c61e4) JEPA-BioLM Amendment B2 on 36 post-d3e0aeb Oncology tasks (tasks_sha256 c3d6ea49, 12/12/12): NOT_MET, recorded as FAIL; it1 validation 62.11 < start 65.56 (12 tasks), iter 0 retained (max weight diff 1.5e-8), 5-seed rescore 85.73 (80.98-89.73, RankMe 54.619) vs gate >= 89.0; unpromoted, no re-run",
    ),
    "frustrated_protein_geometry_20261218": (
        "NULL",
        "Loop 12 pre-registered Frustrated-Optimality -> AWSEM-2015 protein local-frustration test on 30 X-ray PDB chains (4,375 residues; 10 classic, 10 oncology, 10 epigenetic; lock 6b134c1, results e1463f3): 2/13 CONFIRMED (H0a preflight, H3 evolved core-vs-surface sorting +0.2448 matched by plain B_negZ10 +0.2477), 11/13 NOT CONFIRMED. Memo <0.30 kill criterion fired on L_sr_elec (G_dZeta12_ns +0.2527, G_Q6def_ns +0.0355, G_dualscale_ns +0.2334, G_Zraw_neg +0.2127); secondary L_mut_noelec barely crosses +0.30 (+0.3012/+0.3199) yet loses to plain B_negZ10 (+0.3782). Partial rho collapses after 5 burial covariates (+0.0818/+0.0253) and hits +0.0010 (G_dZeta12_ns) after adding 19 AA-identity dummies. H6a 17 complexes null (+0.0369 L_sr, -0.0497 dZeta); H6b 11 hotspots null (G_dZeta12_ns -0.2858, 9/11 negative; exploratory L_mut +0.5493 p=0.032)",
    ),
    "nsclc_pembro_vorinostat_rct_20261220": (
        "MIXED",
        "Loop 13 pre-registered replay of GSE343570 / NCT02638090 randomized phase 2 metastatic NSCLC trial (Saltos et al. 2026; 45 unique patients, 67 biopsies, 21 paired Pre->On: 10 Arm A Pembro vs 11 Arm B Pembro+Vorinostat; lock 1877b1f, results 2fa79c5; pre-run panel-drift disclosure: LICENSE_4 verbatim, 6/7 other panels had pre-run gene substitutions vs prior loops before any GSE343570 read): 2/10 CONFIRMED (V0 preflight 67/67 exact, V1b pooled on-treatment ISG_IFN_12 +0.5306 p=0.0106/0.0005 & MHCI_APM_6 +0.3274 p=0.0427/0.0005 alongside CYT_8 +0.9783 p=0.0005/0.0005 & CHECKPOINT_5 +0.6358), 8/10 NOT CONFIRMED, 0 REFUTED. Vorinostat add-on interaction V2b NOT CONFIRMED (1/5 hit: MHCI_APM_6 +0.6292 p=0.0258/0.0395, Arm A -0.0022 vs Arm B +0.6270 p_exact=0.0020, attenuates to +0.4634 p=0.0760 in n=17 same-site pairs and +52.6% null share; CYT_8 same-site -0.0745 p=0.859; CD8A +0.971 vs +0.970). V3 CTA_DEMETH_8 null (-0.2023 Arm B; 4/8 CTA diff vs Loop 11 DNMT1i +1.836). V4a/V4b response vs plain CD274 (Pre 0.6704, On 0.6174), V5 dynamic (p>=0.60), and V6 STROMA_6/WNT_9 all NOT CONFIRMED (STROMA_6 +1.108 interaction collapses to +0.066 in same-site pairs). Exploratory Arm B - Arm A single-gene shifts: CDKN1A +1.124 (p=0.0127), TMEM173/STING1 +0.888 (p=0.0201), UHRF1 +1.565 (p=0.0093); exploratory Pre MHCI_APM_6 AUROC 0.7222 (PR vs PD 0.8500) and On CYT_8 PR vs PD 0.8455",
    ),
    "loop14_alcohol_hnscc_20261221": (
        "MIXED",
        "Loop 14 pre-registered replay of Wu T et al. J Biol Chem Oct 2026 (PMID:42906687) & alcohol dose-response across 2 independent non-TCGA German HNSCC cohorts (GSE65858 n=270, GSE117973 n=77; GPL10558, lock 8defad7): 4/10 CONFIRMED. H10 controls PASS (CDKN2A/HPV AUROC 0.8911/0.9412; alcohol-smoking r=+0.2991 p=0.0005). H1 & H2 CONFIRMED 2/2: ALDH2 positively correlates with AureliaDB CYT_8 beyond alcohol, smoking, HPV, age, sex, subsite & purity (GSE65858 r_part=+0.3080 p_perm=0.0005 p_panel=0.0115; GSE117973 r_part=+0.3084 p_perm_1s=0.0050 p_panel_1s=0.0310). H5 CONFIRMED in GSE65858: ordinal alcohol dose downregulates ETOH_DETOX_6 (r_part=-0.1623 p_perm=0.0060 p_panel=0.0155; ALDH2 -0.1353; null in binary GSE117973 +0.0581). 6/10 NOT CONFIRMED: H3 ALDH2->CXCL12 pooled r=+0.0848 p=0.1255 (dissociated from CXCR4 +0.2352 p=0.0005 / +0.2921 p=0.0150); H4 alcohol->CYT_8 adj r=-0.0334 p_perm_1s=0.2844; H6 FA_REPAIR_8 (+0.0112 p=0.8536) & ONECARBON_EPI_8 (+0.1027 p=0.1034) null; H7 alcohol Cox OS HR=1.142 p=0.2348 / PFS HR=1.218 p=0.0416 > 0.025 Bonferroni; H8 pan-HNSCC ALDH2 PFS HR=0.884/1.009 null (exploratory Larynx LSCC n=48 PFS HR=0.589 p=0.0145); H9 frozen cross-cohort alcohol prediction -(z(ALDH2)+z(CYT_8)) AUROC 0.3354 / L2 0.3772 (p_panel=0.9195, sign reversal across centers)",
    ),
    "loop15_alcohol_epigenetics_formal_20261221": (
        "MIXED",
        "Loop 15 formal Lean 4 model (lean/AlcoholCancerModel.lean: 11 defs, 19 theorems, 19/19 numerical oracle PASS, uncompiled on CPU VM) + 3-cohort Illumina 450K epigenetic alcohol-cancer replay (GSE110043 n=94 WB, GSE57853 n=92 LC incl. 26 paired T1->T2 cessation, GSE70977 n=223 oral rinse OPSCC; lock e0f20de): 3/10 CONFIRMED. M3 CONFIRMED (solves Loop 14 H9): frozen L2 transfer on 10 common blood alcohol CpGs achieves zero-refit AUROC 0.9265 [0.8557, 0.9770] (GSE110043->GSE57853, null 0.5804, p_panel=0.0005) and 0.9538 [0.9088, 0.9877] (GSE57853->GSE110043, null 0.5598, p_panel=0.0005), with standalone LIU_ALC_8 AUROC 0.8579 (r=+0.6003, p=0.0005) and 0.8246 (r=+0.5318, p=0.0005/0.0015). M6 CONFIRMED (GSE70977 n=214 adj packyrs+age+sex): ordinal alcohol OR=2.0058 [1.1918, 3.3756] (Wald p=0.0088, Freedman-Lane p_perm_1s=0.0055) + super-additive alcohol x heavy-smoking synergy (OR_10=1.728, OR_01=1.523, OR_11=3.740, RERI=+1.488). M9 CONFIRMED: oral-rinse cg05575921 AHRR smoking r=-0.3069 p=0.0005 vs alcohol -0.1837. 7/10 NOT CONFIRMED: M1/M2 joint AND gates fail strictly from equal-sign -mean(ATS_4) cancellation (2 hypo cg02583484/cg09935388 vs 2 hyper cg04987734/cg04583842); M4 4-week cessation LIU_ALC_8 delta=-0.0896 p_sf=0.0555 (exploratory reversals cg04987734 +0.6584, acute cg07375256 +0.8135); M5 equal-sign ATS_4 vs acute null; M7 oral-rinse LIU_ALC_8 r=+0.1275 p=0.0350 > 0.025; M8 oral-rinse OPSCC beyond self-report null (-0.0469/-0.0917); M10 strict 13/13 gate fails from cg13729116 QC-absence in GSE110043 (12/13; r(alc,packyrs)=+0.3413 p=0.0005; Lean 19/19). Smoking co-exposure unmeasured in GSE110043/GSE57853 (AHRR cg05575921 r=+0.8019/+0.5786)",
    ),
    "loop16_exposome_psychosocial_formal_20261221": (
        "MIXED",
        "Loop 16 formal Lean 4 model (lean/ExposomeCancerModel.lean: 12 defs, 20 theorems, 20/20 numerical oracle PASS, uncompiled on CPU VM) + prospective CDC NHANES 2005-2014 NDI cancer mortality audit (24,359 cancer-free adults, 497 cancer deaths; complete Model 2 n=14,437, 258 cancer deaths vs 1,061 all-cause deaths; Bonferroni alpha=0.00625; lock 371cce9): 2/10 CONFIRMED. E7 CONFIRMED: blood Cadmium HR=1.693 (p=2.96e-17) M1, HR=1.451 [1.209, 1.743] (p=6.66e-05) M2, HR=1.486 (p=4.49e-05) 2-yr landmark (Lead collapses 1.250->0.979). Objective serum cotinine M2 HR=1.359 (p=0.00317) absorbs collinear self-reported curr_smk (M1 HR=2.757 p=5.55e-11 -> M2 0.692, Cotinine-Smoking AUROC=0.9611; E1 strict curr_smk M2 gate NOT CONFIRMED). E10 CONFIRMED (52/52 CDC files, Age HR=1.0846/yr, low-income clustering with smoking +0.196 / depression +0.176 / poor diet +0.059 / BMI +0.035, Lean 20/20). E4 PHQ-9 depression collapses 103% on cancer death (1.354->0.991 p=0.969, replicating van Tuijl 2023/2024) despite all-cause HR=1.474 (p=0.0001). E5 unmarried attenuates 57.7% (1.550->1.204 p=0.178 vs all-cause 1.386 p=1.44e-06; SSQ no emotional support M2 HR=1.739 p=0.0252). E6 low income attenuates 40.5% (1.827 p=6.05e-06 -> nominal 1.431 p=0.0113 > 0.00625; all-cause 1.573 p=6.74e-11). E2 obesity (1.204; waist LM24 1.182 p=0.0326; underweight HR=2.031 p=0.0050), E3 24h diet (0.972), E8 pooled alcohol (1.457->1.034 replicating C-029), and E9 OOT 2005-2010->2011-2014 C-index (+0.0195 p=0.088 on 66 events) NOT CONFIRMED",
    ),
    "loop17_parpi_icb_mediola_woo_20261222": (
        "MIXED",
        "Loop 17 pre-registered replay of MEDIOLA-WOO TNBC/ER-low breast cancer (GSE341672, NCT03594396, Koh & Im Dec 2026; 160 serial biopsies / 155 QC-pass from 54 pts: BL->OT1 olaparib->OT2 olaparib+durvalumab; batch 1+2=100% BL, batch 3=100% OT1+OT2) + NCI mCRPC buffy coat blood validation (GSE309848, NCT02484404, Sowalsky Nov 2026; n=93 / 38 pts): 4/10 CONFIRMED. H2 CONFIRMED: batch-canceling DiD (OT1-BL) PROLIF_10 drop in pCR vs non-pCR (-0.860 p_perm=0.0115 p_panel=0.0005; BL batch-1/2-adj -0.797 p_perm=0.0205 p_panel=0.0005). H4 CONFIRMED (batch 3 OT1): pCR > non-pCR on TLS_CXCL13_6 (+0.796 AUC 0.655 p=0.0200/0.0005) and AureliaDB LICENSE_4 (+0.357 AUC 0.641 p=0.0190/0.0010), though plain single-gene CD8A matches/beats all panels (AUC 0.691 p=0.0130). H5 CONFIRMED: histological TLS expands BL 3/49 -> OT1 12/54 -> OT2 18/52 and is tracked at OT1 by TLS_CXCL13_6 (AUC 0.740 p=0.0045/0.0015) and LICENSE_4 (0.718 p=0.0100/0.0055, persisting for TLS_CXCL13_6 at OT2 0.732 while LICENSE_4 decouples 0.539). H7 CONFIRMED (3/4 panels beat random-panel batch drift): olaparib-only OT1-BL triggers ISG_IFN_12 (+0.884 z=+3.77 p_panel=0.0005), PROLIF_10 (-0.814 z=-6.74), and LICENSE_4 (+0.910 p_panel=0.0105), whereas naive CYT_8 (+0.667) fails batch-drift null (p_panel=0.1409). 6/10 NOT CONFIRMED: H1 batch-free OT2-OT1 shows adaptive CYT_8 (+0.317 p=0.0050/0.0005, CD8A +0.617) & LICENSE_4 (+0.169) expansion alongside opposite-sign ISG_IFN_12 contraction (-0.807, biphasic innate->adaptive kinetics); H3 fHRD RAD51 misses Bonf on PROLIF_10 (raw p=0.0365, adj p=0.0150) and null on ISG_IFN_12 (+0.113 p=0.345; expl gBRCA ISG +0.759 p=0.0110); H6 5-fold CV OT1 0.629 vs BL 0.569 (p=0.302) vs clinical 0.683 vs CD8A 0.684; H8 EMT_ANGIO_8 (7/8, PECAM1 absent) null (p>=0.105); H9 NCI mCRPC blood Restaging-BL null (ISG -0.166, CYT -0.274; Progression LICENSE_4 -0.710; BL benefit-vs-PD 0.750 inverted on PR 0.350); H10 low-EPV (2.0-2.7) multivariable adjustment holds for H5 (OR 3.00-3.05 p_2s<=0.031) but attenuates H2/H4 at 2-sided p>0.05",
    ),
    "loop18_cart_cfrna_lbcl_20261222": (
        "MIXED",
        "Loop 18 pre-registered audit of Loy & Agun et al. (Cell Reports Medicine, 15 Dec 2026, doi:10.1016/j.xcrm.2026.103176, PMID 43051164; GSE325315, n=91 pre-treatment plasma cfRNA profiles in axi-cel CAR-T LBCL: 64 R vs 27 NR across 3 cohorts C1=28, C2=28, C3=35; 42,283/60,708 mapped HGNC, 100% panel coverage): 4/10 CONFIRMED. H1 CONFIRMED: LN_20 elevated in R > NR (cohort-adj delta=+0.1970, p_perm=0.0010, p_panel=0.0005, AUROC 0.730; Tirosh AUROC 0.788 p_perm=0.0005). H3 CONFIRMED: LN_20 > TEX_20 (delta AUROC +0.227 [0.062, 0.385], p_boot=0.0050) while TEX_20 is null (AUC 0.503, p=0.562/0.291; AureliaDB CYT_8 0.578 p_perm=0.227 & ISG_IFN_12 0.458 null, while MHCI_APM_6 sharply inverts NR>>R at AUC(NR>R)=0.738 in 3/3 cohorts). H9 CONFIRMED: LN_20 replicates in 3/3 cohorts (C1=0.775, C2=0.689, C3=0.732; DL p_1s=0.0008, I2=0.0%). H10 CONFIRMED: LN_20 survives plain log2(CPM+1) (p=0.0020/0.0005, AUC 0.701) and within-cohort z (p=0.0020/0.0005, AUC 0.708). 6/10 NOT CONFIRMED: H2 AureliaDB TLS_CXCL13_6 transfers strongly zero-refit (+0.458, p=0.0015/0.0005, AUC 0.714) but LICENSE_4 is null (+0.057, p=0.293, AUC 0.523); H4 STAB1 replicates (NR>R +0.607, p_perm=0.0025, AUC 0.704) while MYELOID_SUPP_8 is null (AUC 0.517, p=0.300) and single-gene LTB alone matches/beats 20-gene LN_20 (AUC 0.789 vs 0.730, p_boot=0.895); H5 C1+C2->C3 OLS on log2(CPM+1) yields 0 BH-FDR<0.10 genes (top-500 nominal r=0.728, p_perm=0.0080); H6 log10_total_counts alone separates NR>R (AUC 0.697, p=0.0035) giving Plain Technical Baseline LOCO 0.635 (MC-CV 0.625) despite LN_20/LTB/TLS_CXCL13_6/STAB1 surviving full multivariable adjustment (LN_20 TMM beta=+1.605 p=0.0003, CPM beta=+1.277 p=0.0016, EPV=3.38); H7 primary LN_20 L2 LOCO mean=0.666 (C1=0.551, C2=0.742, C3=0.704; mean-LOCO p_boot vs Tech=0.350; L1-LASSO LOCO 0.723 C1=0.690/C2=0.780/C3=0.700 matches 101x MC-CV 0.713 with zero cohort-mixing gap; FMAC_20 L2 LOCO 0.707); H8 strictly nested unbiased top-50 L2 LOCO mean=0.636 ties Plain Tech 0.635 (delta=+0.001, p_boot=0.504)",
    ),
    "loop19_vaccine_pembro_opscc_sc_20261223": (
        "MIXED",
        "Loop 19 pre-registered single-cell tumor deconvolution audit of GSE350364 (Sievers & Allen, NCI/NIH, 18 Dec 2026; non-randomized sequential trials NCT04432597 PRGN-2009 monotherapy vs NCT05996523 PRGN-2009 + single-dose pembrolizumab in newly diagnosed p16+ HPV+ OPSCC; 68 10x .h5 biopsies / 33 paired Pre->Post patients: 18 Combo [all GPL24676] vs 15 Vaccine [9 GPL24676, 5 GPL21290, 1 cross-platform]; 468,930/680,000 QC-pass cells; 1 biopsy 106A <100 QC cells [4 cells] excluded from compartment tests): 2/10 CONFIRMED. H7 CONFIRMED: pure malignant Epithelial cells upregulate MHCI_APM_6 in 14/15 Combo pairs (+0.616, p=0.0005/0.0005) while staying flat under Vaccine monotherapy (+0.034, p=0.433), surviving 2-arm DiD on all-29 (+0.582, p=0.0255/0.0005) and GPL24676-only (+0.763, p=0.0100/0.0005); pure epithelial PROLIF_10 drops vs Vaccine (all DiD -0.811 p=0.0125; GPL24676 -1.016 p=0.0095) and exploratory viral HPV16-E6/E7 drops inside pure epithelial cells (Combo -1.102 p=0.0245 vs Vac +0.815; all DiD -1.918 p=0.0045; GPL24676 -1.650 p=0.0095). H10 CONFIRMED: GPL24676-only invariance holds for H7 (natively 100% GPL24676, non-vacuously corroborated by 2-arm GPL24676 epithelial MHCI_APM_6 DiD +0.763 p=0.0100) while exposing a 4x baseline median_umi_A gap between trials even on GPL24676 (5,284 vs 1,397 UMIs/cell, p=3.47e-5) and a GPL21290/106A cell-count drift (d_log10_ncells t=+6.27 p=1.0e-6; Vaccine random-panel median +0.220..+0.230 collapsing to -0.029 on GPL24676). 8/10 NOT CONFIRMED: H1 whole-tumor Combo CYT_8 (+0.623 p=0.0510/0.0005) narrowly misses 0.05 alongside ISG_IFN_12 (+0.367 p=0.0415/0.0005; single genes CD8A +0.713 p=0.0440 & CXCL9 +1.273 p=0.0095 beat multi-gene panels); H2 all-33 DiD CYT_8 (+0.666 p=0.0575) & ISG (-0.106) miss Bonf 0.025 despite GPL24676-only DiD turning positive (CYT_8 +0.932 p=0.0325, ISG +0.575 p=0.0500, CD8A +1.228 p=0.0120, CXCL9 +1.834 p=0.0085); H3 Vaccine alone null; H4 lymphoid panels null; H5 T_CD8 fraction Combo +0.0325 p=0.107 (GPL24676 DiD +0.0738 p=0.0215); H6 pure-CD8 intrinsic CYT_8 (+0.074 p=0.216) null; H8 pure-Myeloid IFNG_CHEMO_4 passes (+0.809 p=0.0260/0.0005, DiD +0.770 p=0.0445) while ISG (+0.410 p=0.0835) misses; H9 bulk CYT_8 tracks frac_CD8 (rho=+0.837 p=0.0005; matched n=16 R2 frac 0.552 / intr 0.529 / joint 0.654) but uncentered E[delta|d_tech=0] attenuates to CYT_8 +0.490 (p=0.115) & ISG +0.272 (p=0.108)",
    ),
    "loop20_sclc_tarlatamab_cfepigenome_20261225": (
        "MIXED",
        "Loop 20 pre-registered multi-modal audit of Vasseur, Saito, Gulati, Oser, Baca & Freedman (Cancer Cell, 23 Nov 2026, PMID 43072366, doi:10.1016/j.ccell.2026.10.015; GSE324850: GSE324733 plasma APEX cfEpigenome 177 draws across 46 DFCI tarlatamab SCLC/NE pts + 10 Healthy paired 100% with LPWGS TFx; GSE324848 humanized CD3 mouse 1014P2 escape bulk RNA-seq n=7; GSE324849 Pt 7373 resistant adrenal metastasis scRNA-seq 1,896 QC cells; B=10,000, Goldfish-audited v1.1.0): 6/10 CONFIRMED. H1 CONFIRMED: C1D1 (n=38) vs Healthy (n=10) SCLC_NE_6 delta=+2.715 (AUROC 0.897, p=0.0002/0.0005, null_share 32.9%) and PROLIF_10 +2.859 (AUROC 0.958, p=0.0001/0.0005, null_share 55.8%; 83.3% genome-wide positive shift). H2 CONFIRMED: ASCL1->DLL3 survives strict LPWGS TFx residualization (r_part=+0.603, p_perm=0.0001, exact decile p_panel=0.0022) and beats NEUROD1 (+0.386, delta_r=+0.217 CI [+0.013, +0.436], p_boot=0.0180). H3 CONFIRMED: baseline APEX DLL3 predicts Day-15 TFx clearance beyond plain Baseline TFx (n=32 r_part=+0.480 p=0.0030/0.0027; det-n30 r_part=+0.381 p=0.0194/0.0043; AUC 0.839 vs plain TFx 0.652, binary delta_AUC CI [-0.069, +0.494] p_boot=0.0970 with 7 NR). H4 CONFIRMED: paired C1D1->C1D15 (n=32) SCLC_NE_6 drops -1.731 in 29/32 pts (p=0.0001/0.0005, r_dTFx=+0.683, selective b0 at dTFx=0 = -0.731 p=0.0223) and PROLIF_10 drops -0.719 (p=0.0031/0.0010, fully dTFx-coupled b0=+0.061). H8 CONFIRMED (N=1 Pt 7373, 58 doublets removed): Malignant_SCLC (n=377) MHCI_APM_6 sits -0.852 below Immune (p_panel=0.0010; HLA-A/B/C/B2M still expressed in 92-96%, EZH2 50.9%, EPCAM+ DLL3+ 14.8%) while TREG_EXH_8 localizes to clean T_cell (+0.432 p_panel=0.0030; CYT_7_NO_CD3E +0.829 p=0.0005). H9 CONFIRMED: all 4 primary plasma hits hold in de novo SCLC only (n=32 C1D1 / 26 paired; de novo H3 DLL3 r_part=+0.397 p=0.0231/0.0097, AUC 0.842) and PROLIF_10 tracks TFx (n=46, r=+0.653 p=0.0001/0.0055). 4/10 NOT CONFIRMED: H7 mouse GSE324848 replicates Neurod1 (+1.98/+2.47), Neurod4 (+0.93/+2.52), Ascl1 (-0.24/-0.85), Sez6 (-1.48/-1.52) BUT raw Dll3 mRNA rises +1.322 (Tarlaesc2) and +2.155 (Tarla03_1 in vivo) across CPM/TPM/FPKM despite published DLL3 protein loss (post-transcriptional/surface trafficking loss; murine Cd3e=0 by genO-panhCD3 host); H5 patient-mean Bonf 0.0125 fails (random APEX panels correlate +0.29..+0.42 with TFx while ISG_IFN_12 is anti-correlated r=-0.324 p=0.0135/0.0025, 167-draw cluster r=-0.373 p=0.0001, surging +0.480 at C1D15 p=0.0018/0.0005); H6 splits N=2 (Pt 6527 NEUROD1_PROG_4 +4.343 p=0.0005 & DLL3 -3.968 rank_p=0.0022 vs Pt 5685 -0.829 global shift masking DLL3 rank_p=0.0725); H10 sample-z holds H1/H4 but H2 delta_r narrows to p_boot=0.0302 (>0.025)",
    ),
    "loop21_hdaci_zabadinostat_immune_tumor_20261225": (
        "NULL",
        "Loop 21 pre-registered Goldfish-audited (v1.1.0) factorial 4-HDACi audit of Pitts, Celades, Schlom & Donahue (Mol Oncol, 16 Nov 2026, PMID 43040962, PMC13774782, doi:10.1002/1878-0261.70358; GSE330106: 144 paired RNA-seq libraries = 7 human PBMC donors + 5 solid tumor lines x 12 conditions across 4 controls and Zabadinostat/Entinostat/Vorinostat/Panobinostat at Low/High; exact 128/32 sign-flips, B_panel=2000 with explicit inactive pool -1, full 48-lib control calibration): Scientific 0/8 CONFIRMED (H1-H8 NOT_CONFIRMED), Robustness H9 NOT_CONFIRMED, Technical QC H10 CONFIRMED (8/8 gates; PBMC/Tumor IM-02=0.0333/0.0117, +0.35 power=0.99/0.95). Under 5h/day x 2d intermittent washout, Z_Hi induces PBMC HDAC_PD_5 (+0.205, 7/7, p=0.0078/0.0260; 64.2% UP reflecting TMM composition shift 0.982->1.083) but fails Tumor HDAC_PD_5 (-0.128; only 1/13,561 active tumor gene >1 log2FC), fails PBMC TREG_SUPP_6 (+0.057), fails PBMC T_STEM_7 (-0.027; internal TCF7 7/7 DOWN -0.190 vs TCF7L2 7/7 UP +0.413 cancellation), SUPPRESSES PBMC CYT_8 (-0.144, 6/7 down, p_2s=0.0312/0.0040, TMM -0.245, GZMB -0.578), fails Tumor MHCI_APM_6 (+0.050)/IMM_VIS_6 (+0.074)/EMT (+0.035), fails H5 joint ISG suppression (Z_Hi -0.061 driven by D_133 +0.571 and HD7 leverage), fails H6/H7 superiority (V_Hi Z-V=-0.313 p_dn=0.0078 & E_Hi Z-E=-0.236 p_dn=0.0156 beat Z_Hi in PBMC; E_Hi/P_Hi beat Z_Hi in Tumor), and fails H8 dose-response. All 5 primary H1-H5 null verdicts match 6/6 across TMM, Quantile, D_120, D_125, D_133, and No_Tr (H9 fails <0.25 bar on PBMC T_STEM_7 DMSO_POOL-No_Tr=+0.257; D_125 +0.406, D_133 +0.315). Key cross-drug & QC discoveries: (1) Vorinostat suppresses Tumor MHCI_APM_6 (-0.143, 5/5, p_p2=0.0220) and PBMC/Tumor ISG_IFN_12 (-0.343/-0.191) resolving Loop 13 GSE343570 while lifting PBMC T_STEM_7 (+0.179, 7/7); (2) Entinostat uniquely lifts Tumor MHCI_APM_6 (+0.338/+0.250), MHCII_5 (+2.069/+1.195), CD274 (+0.817), arrests PROLIF_10 (-0.615/-0.464), spares PBMC CYT_8 (+0.080), lifts IFNG (+1.318), and drops FOXP3 (-1.253); (3) Panobinostat causes severe PBMC immunotoxicity (MHCII_5 -3.435, NK_ACT_6 -1.765, CYT_8 -1.333); (4) TU1_E_Hi and TU4_E_Hi are anomalous vehicle-like libraries (r=0.9973/0.9972 vs D_120, rms=0.172/0.175 vs 0.988/0.627 to E_Lo)",
    ),
}

_TOKEN = re.compile(r"\b(PASS|FAIL|NULL|REGISTRABLE)\b")


def scrub(text: str) -> str:
    """Remove machine-specific paths before the text goes into a public database."""
    text = re.sub(r"/home/[^/\s`]+/", "~/", text)
    text = re.sub(r"/mnt/[^\s`)]*", "<path>", text)
    return text


def _title_and_headline(md: str) -> tuple[str, str]:
    lines = md.splitlines()
    title = next((l.lstrip("# ").strip() for l in lines if l.startswith("#")), "")
    body = [l.strip() for l in lines if l.strip() and not l.startswith("#") and not l.strip().startswith("*Written by")]
    headline = " ".join(body[:3])[:600]
    return title[:200], headline


def _tags(stem: str) -> tuple[list[str], list[str]]:
    s = stem.lower()
    if s.startswith(("cellgemma", "t4_", "hepg2", "jurkat", "decode_length", "guard_replay", "decoder_replay")):
        return ["scRNA-seq Perturb-seq"], ["CellGemma"]
    if s.startswith("orgacell"):
        return ["tissue expression"], ["OrgaCell"]
    if s.startswith("orgagemma"):
        return ["somatic mutations"], ["OrgaGemma"]
    if s.startswith(("d234", "orgasim", "random_panel")):
        return ["somatic mutations"], ["co-mutation graph curvature"]
    if s.startswith(("mait", "nrts", "brd9_", "mbd2_", "mmrd_", "nb_sting_")):
        return ["bulk RNA-seq"], ["article replay"]
    if s.startswith("nsclc_blood_icb"):
        return ["blood microarray"], ["article replay"]
    if s.startswith("cross_cohort_"):
        return ["tissue microarray"], ["cross-cohort synthesis"]
    if s.startswith("pmmr_crc_"):
        return ["tissue microarray + bulk RNA-seq"], ["cross-cohort prognosis"]
    if s.startswith("crc_rnaseq_"):
        return ["bulk RNA-seq + MS proteomics"], ["cross-platform transfer"]
    if s.startswith("icb_treated_"):
        return ["bulk RNA-seq (ICB clinical)"], ["treated-patient immunotherapy"]
    if s.startswith("singlecell_"):
        return ["scRNA-seq (human patient compartments)"], ["single-cell compartment dissection"]
    if s.startswith("clinical_pooled_"):
        return ["microarray + bulk RNA-seq + somatic MAF"], ["pooled clinical & pan-cancer survival"]
    if s.startswith("jepa_biolm_"):
        return ["code generation (Python bio)"], ["JEPA-BioLM external benchmark"]
    if s.startswith("frustrated_protein_"):
        return ["X-ray crystallography (PDB)"], ["AWSEM local frustration & 3D C-alpha geometry"]
    if s.startswith("nsclc_pembro_vorinostat_"):
        return ["bulk RNA-seq (RSEM raw counts)"], ["randomized phase 2 NSCLC ICB + HDACi trial"]
    if s.startswith("loop14_alcohol_"):
        return ["gene-expression microarray (GPL10558)"], ["alcohol-cancer replay & multi-cohort synthesis"]
    if s.startswith("loop15_alcohol_"):
        return ["Illumina 450K DNA methylation (GPL13534) + Lean 4 formalization"], ["alcohol epigenetics, OPSCC synergy & formal model"]
    if s.startswith("loop16_exposome_"):
        return ["NHANES survey + lab biomarkers + NDI mortality + Lean 4"], ["multi-factor cancer exposome & psychosocial confounding"]
    if s.startswith("ext_"):
        return ["external data audit"], ["data collection or audit package"]
    return ["unspecified"], ["unspecified"]


def classify(stem: str, md: str, title: str, headline: str) -> tuple[str, str]:
    if stem in MANUAL:
        oc, why = MANUAL[stem]
        return oc, f"[manual: {why}] "
    toks = set(_TOKEN.findall(" ".join(md.splitlines()[:14])))
    if toks == {"FAIL"}:
        return "FALSIFIED", "[auto: verdict word FAIL in the first lines] "
    if toks == {"PASS"}:
        return "POSITIVE", "[auto: verdict word PASS in the first lines] "
    if toks == {"NULL"}:
        return "NULL", "[auto: verdict word NULL in the first lines] "
    if toks and toks <= {"REGISTRABLE", "PASS", "FAIL"} and "REGISTRABLE" in toks:
        return "PROPOSAL_UNRUN", "[auto: power preflight, REGISTRABLE verdict word] "
    if toks == {"FAIL", "PASS"}:
        return "MIXED", "[auto: PASS and FAIL both in the first lines] "
    oc, _ = classify_outcome(title=title, headline=headline, slug=stem)
    return oc, "[auto: database classifier, not human-checked] "


def ingest_results(data_dir: Path, repo_path: Path, *, source_sha: str = "") -> dict[str, Any]:
    results_dir = Path(repo_path) / "results"
    added: list[str] = []
    skipped = 0
    with AureliaDB(data_dir, read_only=False) as db:
        known = {r[0] for r in db.con.execute("SELECT facts_path FROM experiments WHERE facts_path IS NOT NULL AND facts_path <> ''").fetchall()}
        known_ids = {r[0] for r in db.con.execute("SELECT exp_id FROM experiments").fetchall()}
        seq = 10000 + len(known_ids)
        for p in sorted(results_dir.glob("*_facts.md")):
            rel = f"results/{p.name}"
            stem = p.name[: -len("_facts.md")]
            eid = ("R_" + stem).upper()
            if rel in known or eid in known_ids or stem.startswith("ext_d"):
                skipped += 1
                continue
            md = p.read_text(encoding="utf-8", errors="replace")
            title, headline = _title_and_headline(md)
            title, headline = scrub(title), scrub(headline)
            oc, tag = classify(stem, md, title, headline)
            mods, meths = _tags(stem)
            db.log_experiment(
                exp_id=eid, title=title or stem, headline=tag + headline, cohorts=[], modalities=mods,
                methods=meths, outcome_class=oc, branch="main",
            )
            seq += 1
            db.con.execute(
                "UPDATE experiments SET facts_path = ?, exp_num = ?, status = 'ingested_from_facts' WHERE exp_id = ?",
                [rel, seq, eid],
            )
            added.append(eid)
        db.con.execute(
            "UPDATE experiments SET headline = regexp_replace(regexp_replace(headline, '/home/[^/ `]+/', '~/', 'g'), '/mnt/[^ `)]*', '<path>', 'g'), "
            "full_text = regexp_replace(regexp_replace(full_text, '/home/[^/ `]+/', '~/', 'g'), '/mnt/[^ `)]*', '<path>', 'g') "
            "WHERE status = 'ingested_from_facts'"
        )
        db.export_parquet()
        counts = {t: int(db.con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]) for t in ("experiments", "cohorts", "contrasts", "lessons", "scripts")}
        bal = [
            {"outcome_class": r[0], "n_experiments": int(r[1]), "pct_share": float(r[2]), "avg_oreo_score": float(r[3]), "n_oreo_4": int(r[4])}
            for r in db.con.execute("SELECT outcome_class, n_experiments, pct_share, avg_oreo_score, n_oreo_4 FROM v_oreo_outcome_balance").fetchall()
        ]
        n_nodes = db.cypher("MATCH (n) RETURN count(n) AS n")["rows"][0][0]
        n_edges = db.cypher("MATCH ()-[r]->() RETURN count(r) AS n")["rows"][0][0]
        pq: dict[str, Any] = {}
        for tbl in ("experiments", "cohorts", "contrasts", "metrics_psv", "lessons", "scripts", "graph_edges", "artifact_blobs"):
            f = Path(data_dir) / "parquet" / f"{tbl}.parquet"
            if not f.exists():
                continue
            b = f.read_bytes()
            pq[tbl] = {"file": f"parquet/{tbl}.parquet", "rows": int(db.con.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()[0]), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
        db_path = db.db_path
    mp = Path(data_dir) / "manifest.json"
    man = json.loads(mp.read_text(encoding="utf-8"))
    man["oreo_outcome_balance"] = bal
    man["graph"] = {**man.get("graph", {}), "experiments": counts["experiments"], "nodes_total": int(n_nodes), "edges_total": int(n_edges)}
    man["parquet_tables"] = pq
    if source_sha:
        man["source_origin_main_sha"] = source_sha
    man["results_facts_ingested"] = len(added)
    man["duckdb_sha256"] = hashlib.sha256(Path(db_path).read_bytes()).hexdigest()
    man["duckdb_bytes"] = Path(db_path).stat().st_size
    mp.write_text(json.dumps(man, indent=2) + "\n", encoding="utf-8")
    return {"status": "RESULTS_INGESTED", "added": len(added), "skipped": skipped, "counts": counts, "edges_total": int(n_edges)}
