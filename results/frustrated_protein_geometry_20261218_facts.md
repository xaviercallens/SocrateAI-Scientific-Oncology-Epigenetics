# Loop 12 Facts — Testing the Frustrated-Optimality to Protein Local-Frustration Bridge (30 PDB Structures)

not human-checked
Writer: Antigravity (Gemini) | Date: 2026-12-18 | Script version: `1.0.0`
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.
> **Feedback read:** REV-2026-12-14-07 — changed: 100% programmatic JSON-to-Markdown generation with byte-for-byte parity check, plain burial baselines as null (`H2a`), burial + AA-identity partial correlations (`H2b`), 50-draw shuffled-sequence evolutionary control (`H3`), and objective co-crystallized `<= 4.0 A` binding-site `Z_10`-matched permutation (`H6a`); not changed: memo kill criterion `rho >= 0.30` and single-run zero-peeking lock.

Across `30` high-resolution X-ray PDB chains (`4375` residues; `10` classic, `10` human oncology, `10` human epigenetic), the memo's `rho >= 0.30` gate gives `NOT CONFIRMED` for scale-normalized finite zeta `G_dZeta12_ns` (median `+0.2527`, 95% CI `[+0.1979, +0.2747]`) and `NOT CONFIRMED` for Steinhardt `G_Q6def_ns` (median `+0.0355`, 95% CI `[-0.0104, +0.0900]`) against default AWSEM-2015 `L_sr_elec` (`-FI_sr`). Plain C-alpha burial baseline `B_negZ10` achieves median `+0.2529`; after adjusting for 5 burial covariates, partial `rho` is `+0.0818` (`G_dZeta12_ns`) and `+0.0253` (`G_Q6def_ns`), and after adding 19 AA-identity dummies, `+0.0010` and `+0.0275`.

## Provenance & Epistemic Notice
- **Frozen script:** `sim/frustrated_protein_geometry_replay.py` (SHA-256 `05c93b0546687e1edc21af28cbe12a69b5786673b3d8663d980c8dcd53ba0681`).
- **Oracle:** `frustratometer` `0.3.2` (AWSEM-2015, Parra et al., *NAR* 2016, `doi:10.1093/nar/gkw304`), `burial_in_context=False` (isolated single chain), `numpy` `2.5.5`, `scipy` `1.18.1`.
- **Sign convention:** `L = -FI` so **higher = more energetically frustrated** (AWSEM native convention: `FI < -1.0` highly frustrated, `FI >= +0.55` [sr] or `> +0.78` [mut/cfg] minimally frustrated). Geometric indices are oriented so **higher = more non-compact / distorted**.
- **Cross-repo provenance (Tier C/X finite-cloud adaptations, not lattice theorems):** `SocrateAI-Scientific-FrustratedOptimality@35144c80fd24` (`epstein.rs`, `frustration.rs`, `F18_beyond_lattices`) and `SocrateAI-Scientific-FrustratedMatter@1e6c44f3f5fb` (`docs/DICTIONARY.md`). Neither repository contained a 3D finite C-alpha point-cloud index prior to this script; `G_dZeta12_ns`, `G_Q6def_ns`, `G_dualscale_ns`, and `G_Zraw_neg` are explicit finite-cloud adaptations.
- **Prior art (no novelty claimed on cancer/nucleosome frustration):** Bryngelson & Wolynes (*PNAS* 1987, `10.1073/pnas.84.21.7524`); Ferreiro et al. (*PNAS* 2007, `10.1073/pnas.0709915104`; *Q. Rev. Biophys.* 2014, `10.1017/s0033583514000092`); Parra et al. (*NAR* 2016, `10.1093/nar/gkw304`, Fig. 1 nucleosome `4Z66`); Kumar, Clarke & Gerstein (*NAR* 2016, PMID `27915290`, `10.1093/nar/gkw927`, pan-cancer TSG core vs oncogene surface frustration); Steinhardt et al. (*PRB* 1983, `10.1103/physrevb.28.784`); prior internal `AureliaDB` null `D154` (planar $A_2$/Riesz `s=4` on 8 HER2+ breast cancer donors, `0/24` cells `q_BH < 0.05`, `delta R^2 = -0.00230`).
- **Calibration exclusions:** `4ZKQ` (800-residue dense-meshgrid RAM check) and `1UBQ` (sign-convention sanity check) were excluded from the 30-protein target panel.
- **Verdict tally (`13` claims):** `2` CONFIRMED, `11` NOT CONFIRMED, `0` REFUTED, `0` INCONCLUSIVE.
- **Runtime:** `596.5 s` on CPU; `0` parse/SHA-256 errors; seeds: perm `20261218`, boot `20261219`, shuf `20261220`, cfg `20261300`.

## Pre-Registered Verdicts (`H0a`–`H6b`)

| Claim | Verdict | Summary Rationale |
| :--- | :--- | :--- |
| `H0a` | **CONFIRMED** | 30/30 SHA-256=True, complete=True, N=4375. |
| `H0b` | **NOT CONFIRMED** | native<all_50_shuf=29/30, median_sr_hf=0.1116, median_sr_mf=0.4008. |
| `H1a` | **NOT CONFIRMED** | G_Zraw_neg (unscaled) vs L_sr_elec: memo kill criterion (< +0.30) fired; median rho=+0.2127, 95% CI [+0.1801, +0.2266], Wilcoxon p=0. |
| `H1b` | **NOT CONFIRMED** | G_dZeta12_ns (primary) vs L_sr_elec: memo kill criterion (< +0.30) fired; median rho=+0.2527, 95% CI [+0.1979, +0.2747], Wilcoxon p=0. |
| `H1c` | **NOT CONFIRMED** | G_Q6def_ns (primary) vs L_sr_elec: memo kill criterion (< +0.30) fired; median rho=+0.0355, 95% CI [-0.0104, +0.0900], Wilcoxon p=0.096102. |
| `H1d` | **NOT CONFIRMED** | G_dualscale_ns vs L_sr_elec: memo kill criterion (< +0.30) fired; median rho=+0.2334, 95% CI [+0.1969, +0.2854], Wilcoxon p=0. |
| `H2a` | **NOT CONFIRMED** | Best plain CA baseline=B_negZ10; dZeta12_ns delta |rho|=-0.0042 CI [-0.0372,+0.0115] (14/30 wins); Q6def_ns delta |rho|=-0.1672 CI [-0.2154,-0.1471] (0/30 wins). |
| `H2b` | **NOT CONFIRMED** | Partial rho | 5 burial covariates (gate >= +0.15): dZeta12_ns=+0.0818 CI [+0.0481,+0.1214]; Q6def_ns=+0.0253 CI [-0.0091,+0.0662]. |
| `H3` | **CONFIRMED** | Native minus 50-shuffle rho (L_sr_elec): dZeta12_ns=+0.2448 CI [+0.2194,+0.2667]; Q6def_ns=+0.0375 CI [-0.0048,+0.0989]; Zraw_neg=+0.2103. |
| `H4` | **NOT CONFIRMED** | |rho(cfg)| - |rho(sr_elec)|: dZeta12_ns=-0.1341 CI [-0.1594,-0.0861]; Q6def_ns=-0.0322 CI [-0.0481,+0.0337]. |
| `H5` | **NOT CONFIRMED** | Kruskal-Wallis p (n=10/10/10, gate p<0.01): rho_dZeta=0.6524, rho_Q6=0.8892, mean_L_sr=0.2883, hf_mut=0.325. |
| `H6a` | **NOT CONFIRMED** | 17 complexes (Z10-matched delta, site - bg): L_sr_elec=+0.0369 CI [-0.2574,+0.2825]; dZeta12_ns=-0.0497 CI [-0.1622,-0.0187]; Q6def_ns=-0.0780 CI [-0.2256,+0.0848]. |
| `H6b` | **NOT CONFIRMED** | n=11 canonical hotspots (KRAS/TP53/BRAF, within-chain z-scored, Z10-matched): L_sr_elec=+0.3564 (p=0.1974), dZeta12_ns=-0.2858 (p=0.05297), Q6def_ns=-0.3327 (p=0.1839). |

## H0 — Preflight & AWSEM Oracle Calibration
- `30/30` pinned SHA-256 matches: `True`; `30/30` exact `N_seq == N_CA == N_CB` standard-20-AA completeness: `True`; total residues: `4375` (range `56–274`, median `132.5`).
- Native AWSEM energy strictly lower than all `50` composition-preserving shuffled-sequence decoys: **`29/30`** (median native energy `-878.8` vs shuffled median `-539.1`; median folding Z-score `6.50`).
- Canonical single-residue (`k_elec=17.3636`) class fractions across 30 chains: median highly frustrated (`FI < -1.0`) **`11.16%`**, median minimally frustrated (`FI >= 0.55`) **`40.08%`**.
- Canonical mutational (`k_elec=0`, `|i-j|>=2`, `r<=9.5 A`) class fractions: median highly frustrated (`FI < -1.0`) **`11.21%`**, median minimally frustrated (`FI > 0.78`) **`38.72%`**.
- Wrong-object coordinate-shuffle control (`50` draws/protein, `G_dZeta12_ns` & `G_Zraw_neg` vs `L_sr_elec`): median mean-null `rho` = `+0.0016` (`G_dZeta12_ns`), `-0.0016` (`G_Q6def_ns`), `-0.0016` (`G_Zraw_neg`).

## H1 — Raw Within-Protein Spearman Correlation vs `L_sr_elec` (n = 30 Proteins)

| Feature | Role | Median rho | 95% Boot CI | IQR | `>= +0.30` | `> 0` | Wilcoxon p |
| :--- | :--- | ---: | :--- | :--- | ---: | ---: | ---: |
| `G_Zraw_neg` | Unscaled zeta (density-entangled) | `+0.2127` | `[+0.1801, +0.2266]` | `[+0.1563, +0.2322]` | `3/30` | `30/30` | `0.00e+00` |
| `G_dZeta12_ns` | Primary FO finite zeta (`|d|>=2`) | `+0.2527` | `[+0.1979, +0.2747]` | `[+0.1742, +0.2864]` | `6/30` | `30/30` | `0.00e+00` |
| `G_Q6def_ns` | Primary Steinhardt `1-Q6` (`|d|>=2`) | `+0.0355` | `[-0.0104, +0.0900]` | `[-0.0214, +0.1087]` | `0/30` | `18/30` | `0.0961` |
| `G_dualscale_ns` | Secondary FO dual-scale (`|d|>=2`) | `+0.2334` | `[+0.1969, +0.2854]` | `[+0.1876, +0.3108]` | `8/30` | `30/30` | `0.00e+00` |
| `G_Q6_abs_fcc_ns` | Sensitivity `|Q6 - Q6_FCC|` | `+0.0355` | `[-0.0104, +0.0900]` | `[-0.0214, +0.1087]` | `0/30` | `18/30` | `0.0961` |
| `G_Q4_ns` | Sensitivity Steinhardt `Q4` | `+0.1562` | `[+0.1325, +0.1784]` | `[+0.1238, +0.2069]` | `0/30` | `30/30` | `0.00e+00` |
| `G_CVr12_ns` | Sensitivity `CV(r_12)` | `+0.2120` | `[+0.1811, +0.2626]` | `[+0.1770, +0.3176]` | `9/30` | `30/30` | `0.00e+00` |
| `G_dZeta12_all` | Sensitivity finite zeta (`|d|>=1`) | `+0.2322` | `[+0.1999, +0.2504]` | `[+0.1869, +0.2529]` | `6/30` | `30/30` | `0.00e+00` |
| `G_Q6def_all` | Sensitivity `1-Q6` (`|d|>=1`) | `+0.0805` | `[+0.0574, +0.1304]` | `[+0.0337, +0.1712]` | `1/30` | `26/30` | `4.00e-06` |
| `G_dZeta12_ns4` | Sensitivity tertiary zeta (`|d|>=4`) | `+0.1354` | `[+0.0768, +0.1787]` | `[+0.0550, +0.1981]` | `1/30` | `27/30` | `0.00e+00` |
| `G_Q6def_ns4` | Sensitivity tertiary `1-Q6` (`|d|>=4`) | `-0.1023` | `[-0.1256, -0.0525]` | `[-0.1387, -0.0190]` | `0/30` | `5/30` | `2.70e-05` |
| `G_dZeta12_cb_ns` | Sensitivity C-beta zeta (`|d|>=2`) | `+0.2177` | `[+0.1996, +0.2398]` | `[+0.1817, +0.2787]` | `4/30` | `30/30` | `0.00e+00` |
| `G_Q6def_cb_ns` | Sensitivity C-beta `1-Q6` (`|d|>=2`) | `+0.2264` | `[+0.1989, +0.2723]` | `[+0.1939, +0.2906]` | `6/30` | `30/30` | `0.00e+00` |
| `B_negZ10` | Baseline `-Z_10` (CA coord 10 A) | `+0.2529` | `[+0.2283, +0.2741]` | `[+0.2165, +0.2851]` | `7/30` | `30/30` | `0.00e+00` |
| `B_negZ8` | Baseline `-Z_8` (CA coord 8 A) | `+0.2326` | `[+0.1986, +0.2573]` | `[+0.1854, +0.2677]` | `4/30` | `30/30` | `0.00e+00` |
| `B_rmean12` | Baseline `r_mean_12` | `+0.2195` | `[+0.1957, +0.2442]` | `[+0.1812, +0.2488]` | `5/30` | `30/30` | `0.00e+00` |
| `B_negRho` | Baseline `-AWSEM rho_r` | `+0.2477` | `[+0.2212, +0.2669]` | `[+0.2127, +0.3009]` | `9/30` | `30/30` | `0.00e+00` |
| `B_dist_cent` | Baseline `dist_centroid / Rg` | `+0.1828` | `[+0.1123, +0.2130]` | `[+0.1107, +0.2255]` | `3/30` | `30/30` | `0.00e+00` |
| `B_HSE_asym` | Baseline half-sphere asymmetry | `+0.2505` | `[+0.2178, +0.3065]` | `[+0.1989, +0.3121]` | `11/30` | `30/30` | `0.00e+00` |

## H2 — Plain Burial Baseline Comparison & Partial Correlations
- **H2a best plain C-alpha baseline (`L_sr_elec`):** `B_negZ10` (median `+0.2529`; best including AWSEM `rho_r`: `B_negZ10`).

| Geometry Index | `|rho_G| - |rho_bestCA|` Median | 95% Boot CI | Wins / 30 (Complement) | Worst Protein (Delta) | `|rho_G| - |rho_negRho|` Median |
| :--- | ---: | :--- | :--- | :--- | ---: |
| `G_Zraw_neg` | `-0.0436` | `[-0.0745, -0.0224]` | `6/30` (`24/30`) | `1SHG_A` (`-0.1788`) | `-0.0395` |
| `G_dZeta12_ns` | `-0.0042` | `[-0.0372, +0.0115]` | `14/30` (`16/30`) | `2OCJ_A` (`-0.1781`) | `-0.0101` |
| `G_Q6def_ns` | `-0.1672` | `[-0.2154, -0.1471]` | `0/30` (`30/30`) | `4MAN_A` (`-0.3780`) | `-0.1587` |
| `G_dualscale_ns` | `-0.0174` | `[-0.0376, +0.0338]` | `11/30` (`19/30`) | `4KSY_A` (`-0.1847`) | `-0.0097` |

### H2b — Partial Spearman `rho` (`L_sr_elec`, `L_mut_noelec`, `L_cfg_noelec`)

| Outcome | Index | Raw Median | Partial (4 CA burial) | Partial (5 burial + `rho_r`) | 95% CI (5 cov) | Partial (5 burial + 19 AA) | `Z10`-quart perm `p<0.05` (two-sided) |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: | ---: |
| `L_sr_elec` | `G_Zraw_neg` | `+0.2127` | `-0.0455` | `-0.0421` | `[-0.0818, +0.0084]` | `+0.0193` | `2/30` |
| `L_sr_elec` | `G_dZeta12_ns` | `+0.2527` | `+0.0841` | `+0.0818` | `[+0.0481, +0.1214]` | `+0.0010` | `10/30` |
| `L_sr_elec` | `G_Q6def_ns` | `+0.0355` | `+0.0175` | `+0.0253` | `[-0.0091, +0.0662]` | `+0.0275` | `0/30` |
| `L_sr_elec` | `G_dualscale_ns` | `+0.2334` | `+0.0841` | `+0.0873` | `[+0.0545, +0.1504]` | `+0.0359` | `10/30` |
| `L_sr_noelec` | `G_Zraw_neg` | `+0.2026` | `-0.0459` | `-0.0555` | `[-0.0803, -0.0121]` | `+0.0146` | `2/30` |
| `L_sr_noelec` | `G_dZeta12_ns` | `+0.2755` | `+0.0933` | `+0.0927` | `[+0.0436, +0.1597]` | `+0.0150` | `10/30` |
| `L_sr_noelec` | `G_Q6def_ns` | `+0.0570` | `+0.0357` | `+0.0364` | `[-0.0020, +0.0711]` | `+0.0497` | `0/30` |
| `L_sr_noelec` | `G_dualscale_ns` | `+0.2702` | `+0.0926` | `+0.1012` | `[+0.0555, +0.1792]` | `+0.0328` | `13/30` |
| `L_mut_noelec` | `G_Zraw_neg` | `+0.3199` | `-0.0226` | `-0.0224` | `[-0.0661, +0.0363]` | `+0.0857` | `5/30` |
| `L_mut_noelec` | `G_dZeta12_ns` | `+0.3012` | `+0.0518` | `+0.0647` | `[-0.0011, +0.1049]` | `-0.0314` | `10/30` |
| `L_mut_noelec` | `G_Q6def_ns` | `+0.0415` | `+0.0290` | `+0.0323` | `[+0.0006, +0.0525]` | `+0.0681` | `1/30` |
| `L_mut_noelec` | `G_dualscale_ns` | `+0.3005` | `+0.0533` | `+0.0724` | `[-0.0002, +0.1410]` | `-0.0226` | `10/30` |
| `L_cfg_noelec` | `G_Zraw_neg` | `+0.0097` | `-0.0317` | `-0.0256` | `[-0.0632, +0.0062]` | `+0.0205` | `1/30` |
| `L_cfg_noelec` | `G_dZeta12_ns` | `+0.0724` | `+0.0090` | `+0.0082` | `[-0.0608, +0.0526]` | `-0.0719` | `4/30` |
| `L_cfg_noelec` | `G_Q6def_ns` | `-0.0105` | `-0.0290` | `-0.0276` | `[-0.0599, +0.0050]` | `-0.0381` | `3/30` |
| `L_cfg_noelec` | `G_dualscale_ns` | `+0.0789` | `+0.0307` | `+0.0207` | `[-0.0241, +0.0716]` | `-0.0714` | `5/30` |

## H3 — Evolutionary Specificity (Shuffled-Sequence Decoys on Identical 3D Fold)

| Outcome | Feature | Native Median `rho` | Shuffled Mean Median `rho` | Native − Shuffled (95% Boot CI) | Native > Shuffled |
| :--- | :--- | ---: | ---: | :--- | ---: |
| `L_sr_elec` | `G_Zraw_neg` | `+0.2127` | `-0.0013` | `+0.2103` (`[+0.1804, +0.2279]`) | `30/30` |
| `L_sr_elec` | `G_dZeta12_ns` | `+0.2527` | `-0.0015` | `+0.2448` (`[+0.2194, +0.2667]`) | `30/30` |
| `L_sr_elec` | `G_Q6def_ns` | `+0.0355` | `+0.0016` | `+0.0375` (`[-0.0048, +0.0989]`) | `19/30` |
| `L_sr_elec` | `G_dualscale_ns` | `+0.2334` | `-0.0009` | `+0.2357` (`[+0.2068, +0.2882]`) | `30/30` |
| `L_sr_elec` | `B_negZ10` | `+0.2529` | `-0.0034` | `+0.2477` (`[+0.2337, +0.2809]`) | `30/30` |
| `L_sr_elec` | `B_negRho` | `+0.2477` | `-0.0013` | `+0.2546` (`[+0.2189, +0.2822]`) | `30/30` |
| `L_sr_noelec` | `G_Zraw_neg` | `+0.2026` | `-0.0031` | `+0.2157` (`[+0.1832, +0.2366]`) | `30/30` |
| `L_sr_noelec` | `G_dZeta12_ns` | `+0.2755` | `-0.0015` | `+0.2716` (`[+0.1996, +0.3072]`) | `30/30` |
| `L_sr_noelec` | `G_Q6def_ns` | `+0.0570` | `+0.0026` | `+0.0547` (`[-0.0021, +0.0881]`) | `19/30` |
| `L_sr_noelec` | `G_dualscale_ns` | `+0.2702` | `-0.0010` | `+0.2692` (`[+0.2129, +0.3137]`) | `30/30` |
| `L_sr_noelec` | `B_negZ10` | `+0.2694` | `-0.0057` | `+0.2777` (`[+0.2306, +0.2982]`) | `30/30` |
| `L_sr_noelec` | `B_negRho` | `+0.2548` | `-0.0042` | `+0.2602` (`[+0.2412, +0.3144]`) | `30/30` |
| `L_mut_noelec` | `G_Zraw_neg` | `+0.3199` | `-0.0093` | `+0.3426` (`[+0.2910, +0.3720]`) | `30/30` |
| `L_mut_noelec` | `G_dZeta12_ns` | `+0.3012` | `-0.0113` | `+0.3112` (`[+0.2480, +0.3436]`) | `30/30` |
| `L_mut_noelec` | `G_Q6def_ns` | `+0.0415` | `+0.0166` | `+0.0148` (`[-0.0223, +0.0849]`) | `19/30` |
| `L_mut_noelec` | `G_dualscale_ns` | `+0.3005` | `-0.0094` | `+0.2974` (`[+0.2371, +0.3338]`) | `30/30` |
| `L_mut_noelec` | `B_negZ10` | `+0.3782` | `-0.0138` | `+0.3862` (`[+0.3586, +0.4275]`) | `30/30` |
| `L_mut_noelec` | `B_negRho` | `+0.3672` | `-0.0084` | `+0.3762` (`[+0.3383, +0.4029]`) | `30/30` |

## H4 — Frustratometer Flavor & Electrostatics Matrix (Median Raw Spearman `rho`)

| Feature | `L_sr_elec` | `L_sr_noelec` | `L_mut_noelec` | `L_mut_hf_frac` | `L_mut_elec` | `L_cfg_noelec` | `L_cfg_hf_frac` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `G_Zraw_neg` | `+0.2127` | `+0.2026` | `+0.3199` | `+0.2689` | `+0.3156` | `+0.0097` | `-0.2270` |
| `G_dZeta12_ns` | `+0.2527` | `+0.2755` | `+0.3012` | `+0.2136` | `+0.2969` | `+0.0724` | `-0.1805` |
| `G_Q6def_ns` | `+0.0355` | `+0.0570` | `+0.0415` | `+0.0330` | `+0.0410` | `-0.0105` | `+0.0003` |
| `G_dualscale_ns` | `+0.2334` | `+0.2702` | `+0.3005` | `+0.2104` | `+0.2858` | `+0.0789` | `-0.1596` |
| `G_dZeta12_all` | `+0.2322` | `+0.2389` | `+0.3370` | `+0.2731` | `+0.3348` | `+0.0412` | `-0.2433` |
| `G_Q6def_all` | `+0.0805` | `+0.0955` | `+0.1081` | `+0.1255` | `+0.1110` | `-0.0121` | `-0.0871` |
| `G_dZeta12_ns4` | `+0.1354` | `+0.1424` | `+0.1036` | `+0.0783` | `+0.0973` | `+0.0353` | `-0.0472` |
| `G_Q6def_ns4` | `-0.1023` | `-0.0996` | `-0.1329` | `-0.0715` | `-0.1421` | `-0.0378` | `+0.0802` |
| `B_negZ10` | `+0.2529` | `+0.2694` | `+0.3782` | `+0.2721` | `+0.3675` | `+0.1252` | `-0.2309` |
| `B_negRho` | `+0.2477` | `+0.2548` | `+0.3672` | `+0.2837` | `+0.3622` | `-0.0543` | `-0.3311` |
| `B_HSE_asym` | `+0.2505` | `+0.2670` | `+0.3871` | `+0.2630` | `+0.3824` | `+0.1291` | `-0.1990` |

## H5 — Stratum Comparison (`CLASSIC` vs `ONCOLOGY` vs `EPIGENETICS`, `n = 10` each)

| Metric | `CLASSIC` median | `ONCOLOGY` median | `EPIGENETICS` median | Kruskal-Wallis H | KW p |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `rho(G_dZeta12_ns, L_sr_elec)` | `+0.2599` | `+0.2223` | `+0.2663` | `0.8542` | `0.6524` |
| `rho(G_Q6def_ns, L_sr_elec)` | `+0.0080` | `+0.0355` | `+0.0739` | `0.2348` | `0.8892` |
| `rho(G_Zraw_neg, L_sr_elec)` | `+0.1926` | `+0.2205` | `+0.2064` | `1.1948` | `0.5502` |
| `rho(G_dZeta12_ns, L_cfg_noelec)` | `+0.0179` | `+0.0789` | `+0.1261` | `1.7523` | `0.4164` |
| `rho(G_Q6def_ns, L_cfg_noelec)` | `-0.0190` | `-0.0053` | `-0.0175` | `0.4981` | `0.7796` |
| `rho(B_negZ10, L_sr_elec)` | `+0.2517` | `+0.2714` | `+0.2355` | `0.9006` | `0.6374` |
| Mean `L_sr_elec` | `-0.2208` | `-0.1777` | `-0.1350` | `2.4877` | `0.2883` |
| SR highly frustrated frac (`FI<-1`) | `+0.0843` | `+0.1177` | `+0.1350` | `7.6088` | `0.0223` |
| Mut highly frustrated frac (`FI<-1`) | `+0.1036` | `+0.1121` | `+0.1179` | `2.2477` | `0.3250` |
| Cfg highly frustrated frac (`FI<-1`) | `+0.0645` | `+0.0760` | `+0.0854` | `2.4800` | `0.2894` |

## H6 — Binding Sites (`H6a`, 17 Complexes) & Canonical Hotspots (`H6b`, 11 Sites)

### H6a — Programmatic Co-Crystallized Binding Sites (`<= 4.0 A` heavy atom, `17` complexes, `Z_10`-matched)

| Metric | Raw Median Delta (site − bg) | `Z_10`-Matched Median Delta | 95% Boot CI (matched) | Complexes `> 0` / 17 |
| :--- | ---: | ---: | :--- | ---: |
| `L_sr_elec` | `-0.0189` | `+0.0369` | `[-0.2574, +0.2825]` | `10/17` |
| `L_sr_noelec` | `-0.0689` | `-0.0224` | `[-0.2565, +0.2030]` | `8/17` |
| `L_mut_noelec` | `-0.1794` | `-0.1658` | `[-0.4544, +0.1337]` | `6/17` |
| `L_cfg_noelec` | `-0.1619` | `-0.1364` | `[-0.2774, +0.1269]` | `7/17` |
| `G_dZeta12_ns` | `-0.2077` | `-0.0497` | `[-0.1622, -0.0187]` | `4/17` |
| `G_Q6def_ns` | `-0.0817` | `-0.0780` | `[-0.2256, +0.0848]` | `6/17` |
| `G_dualscale_ns` | `-0.1278` | `-0.0616` | `[-0.2333, +0.0668]` | `8/17` |
| `G_Zraw_neg` | `-0.0162` | `+0.0272` | `[-0.0772, +0.2823]` | `11/17` |
| `B_negZ10` | `-0.0184` | `-0.0056` | `[-0.0222, +0.0100]` | `7/17` |

### H6b — Canonical Cancer Driver Hotspots (`11` sites: `KRAS` 4, `TP53` 6, `BRAF` 1; within-chain z-scored, secondary/small-n)

| Metric | Raw Mean z (11 sites) | `Z_10`-Matched Delta | Perm `p` (two-sided) | Oncogene (5: KRAS+BRAF) mean z | TSG (6: TP53) mean z |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `L_sr_elec` | `+0.3301` | `+0.3564` | `0.1974` | `-0.2001` | `+0.7719` |
| `L_sr_noelec` | `+0.1671` | `+0.1895` | `0.4963` | `-0.2443` | `+0.5098` |
| `L_mut_noelec` | `+0.4852` | `+0.5493` | `0.0320` | `+0.4150` | `+0.5437` |
| `L_cfg_noelec` | `+0.4319` | `+0.4959` | `0.0645` | `+0.0246` | `+0.7713` |
| `G_dZeta12_ns` | `-0.4557` | `-0.2858` | `0.0530` | `-0.6702` | `-0.2770` |
| `G_Q6def_ns` | `-0.1831` | `-0.3327` | `0.1839` | `-0.3573` | `-0.0380` |
| `G_Zraw_neg` | `+0.1507` | `+0.2817` | `0.1054` | `+0.9594` | `-0.5233` |
| `B_negZ10` | `-0.1326` | `-0.0273` | `0.7361` | `+0.2501` | `-0.4515` |

## Per-Protein Summary Table (`30` PDB Chains)

| Stratum | PDB | Label | N | Res (A) | Gaps | `rho(Zraw)` | `rho(dZeta12)` | `rho(Q6def)` | `rho(-Z10)` | `prho5(dZeta12)` | `prho5(Q6def)` | `rho(dZeta,cfg)` | `rho(Q6,cfg)` | SR HF% | Mut HF% |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `CLAS` | `1PGB_A` | Protein_G_B1 | 56 | 1.92 | 0 | `+0.231` | `+0.438` | `-0.129` | `+0.357` | `+0.268` | `-0.093` | `+0.371` | `-0.009` | 19.6 | 13.5 |
| `CLAS` | `1SHG_A` | SH3_spectrin | 57 | 1.80 | 0 | `+0.055` | `+0.366` | `-0.173` | `+0.234` | `+0.221` | `-0.137` | `+0.318` | `-0.246` | 5.3 | 7.8 |
| `CLAS` | `2CI2_I` | CI2 | 65 | 2.00 | 0 | `+0.146` | `+0.136` | `-0.093` | `+0.131` | `+0.080` | `-0.138` | `+0.024` | `+0.063` | 6.2 | 13.7 |
| `CLAS` | `1TEN_A` | Tenascin_FnIII | 89 | 1.80 | 0 | `+0.216` | `+0.172` | `+0.022` | `+0.288` | `-0.090` | `-0.007` | `-0.008` | `+0.004` | 10.1 | 6.8 |
| `CLAS` | `1A2P_A` | Barnase | 108 | 1.50 | 0 | `+0.156` | `+0.184` | `-0.006` | `+0.228` | `+0.017` | `+0.035` | `-0.038` | `-0.083` | 8.3 | 7.4 |
| `CLAS` | `7RSA_A` | RNaseA | 124 | 1.26 | 0 | `+0.216` | `+0.182` | `+0.156` | `+0.216` | `+0.031` | `+0.165` | `-0.070` | `-0.048` | 8.9 | 10.8 |
| `CLAS` | `3CHY_A` | CheY | 128 | 1.66 | 0 | `+0.257` | `+0.263` | `-0.012` | `+0.269` | `+0.077` | `-0.043` | `+0.071` | `-0.076` | 19.5 | 16.5 |
| `CLAS` | `193L_A` | HEWL | 129 | 1.33 | 0 | `+0.116` | `+0.257` | `+0.091` | `+0.217` | `+0.128` | `+0.028` | `-0.082` | `-0.003` | 7.0 | 7.7 |
| `CLAS` | `1MBO_A` | Myoglobin | 153 | 1.60 | 0 | `+0.233` | `+0.267` | `+0.099` | `+0.273` | `+0.060` | `+0.056` | `+0.012` | `+0.021` | 5.9 | 10.3 |
| `CLAS` | `2LZM_A` | T4_lysozyme | 164 | 1.70 | 0 | `+0.169` | `+0.295` | `+0.164` | `+0.277` | `+0.153` | `+0.076` | `+0.201` | `-0.029` | 8.5 | 10.4 |
| `ONCO` | `3LBL_A` | MDM2 | 94 | 1.60 | 0 | `+0.209` | `+0.414` | `-0.044` | `+0.302` | `+0.292` | `-0.013` | `+0.244` | `-0.099` | 11.7 | 11.0 |
| `ONCO` | `2YXF_A` | B2M | 99 | 1.13 | 0 | `+0.191` | `+0.233` | `-0.008` | `+0.177` | `+0.213` | `+0.023` | `+0.269` | `-0.012` | 10.1 | 8.8 |
| `ONCO` | `4MAN_A` | BCL2 | 136 | 2.07 | 1 | `+0.412` | `+0.415` | `+0.112` | `+0.490` | `+0.050` | `-0.090` | `+0.073` | `+0.047` | 14.7 | 10.6 |
| `ONCO` | `1LM8_V` | VHL | 150 | 1.85 | 0 | `+0.133` | `+0.137` | `+0.014` | `+0.175` | `-0.004` | `+0.021` | `-0.060` | `-0.092` | 8.0 | 8.7 |
| `ONCO` | `4OBE_A` | KRAS | 169 | 1.24 | 0 | `+0.240` | `+0.254` | `+0.049` | `+0.257` | `+0.078` | `+0.033` | `-0.061` | `+0.011` | 11.8 | 11.4 |
| `ONCO` | `4KSY_A` | STING1 | 181 | 1.88 | 1 | `+0.374` | `+0.149` | `+0.135` | `+0.313` | `-0.155` | `+0.119` | `+0.019` | `-0.061` | 13.8 | 13.9 |
| `ONCO` | `2OCJ_A` | TP53 | 194 | 2.05 | 0 | `+0.222` | `+0.089` | `+0.032` | `+0.267` | `-0.155` | `+0.038` | `+0.092` | `+0.101` | 12.4 | 13.2 |
| `ONCO` | `1YET_A` | HSP90AA1 | 213 | 1.90 | 0 | `+0.219` | `+0.212` | `-0.048` | `+0.275` | `+0.046` | `-0.011` | `+0.060` | `-0.014` | 7.5 | 8.5 |
| `ONCO` | `1MQ4_A` | AURKA | 261 | 1.90 | 1 | `+0.230` | `+0.268` | `+0.158` | `+0.313` | `+0.084` | `+0.079` | `+0.122` | `+0.102` | 12.3 | 12.7 |
| `ONCO` | `5VAM_A` | BRAF | 269 | 2.10 | 1 | `+0.124` | `+0.164` | `+0.039` | `+0.201` | `-0.003` | `+0.003` | `+0.085` | `+0.001` | 10.4 | 13.1 |
| `EPIG` | `4MN3_A` | CBX7 | 56 | 1.54 | 0 | `+0.255` | `+0.287` | `+0.089` | `+0.238` | `+0.121` | `+0.086` | `+0.173` | `-0.051` | 25.0 | 22.3 |
| `EPIG` | `6CNP_A` | MBD2 | 68 | 2.10 | 0 | `+0.206` | `+0.345` | `-0.190` | `+0.372` | `+0.112` | `-0.093` | `+0.206` | `-0.138` | 14.7 | 11.5 |
| `EPIG` | `5EU1_A` | BRD9 | 113 | 1.60 | 0 | `+0.053` | `+0.284` | `+0.162` | `+0.175` | `+0.265` | `+0.150` | `+0.285` | `+0.181` | 15.0 | 13.6 |
| `EPIG` | `2GRC_A` | SMARCA4 | 121 | 1.50 | 0 | `+0.155` | `+0.218` | `+0.130` | `+0.196` | `+0.132` | `+0.189` | `+0.255` | `+0.178` | 12.4 | 10.3 |
| `EPIG` | `2OSS_A` | BRD4 | 127 | 1.35 | 0 | `+0.207` | `+0.129` | `+0.163` | `+0.266` | `-0.091` | `+0.140` | `+0.079` | `+0.099` | 10.2 | 12.7 |
| `EPIG` | `1ZKK_A` | KMT5A | 160 | 1.45 | 0 | `+0.223` | `+0.282` | `+0.087` | `+0.232` | `+0.165` | `+0.119` | `+0.275` | `+0.197` | 10.6 | 10.5 |
| `EPIG` | `1Z4R_A` | KAT2A | 163 | 1.74 | 0 | `+0.342` | `+0.300` | `-0.020` | `+0.378` | `+0.020` | `-0.067` | `-0.013` | `-0.169` | 12.3 | 11.7 |
| `EPIG` | `3CLZ_A` | UHRF1 | 204 | 2.20 | 0 | `+0.157` | `+0.156` | `+0.061` | `+0.151` | `+0.101` | `+0.077` | `-0.001` | `+0.016` | 10.3 | 9.4 |
| `EPIG` | `1O9S_A` | SETD7 | 250 | 1.75 | 0 | `+0.205` | `+0.234` | `-0.067` | `+0.233` | `+0.086` | `-0.054` | `+0.045` | `-0.087` | 15.6 | 11.9 |
| `EPIG` | `3GLR_A` | SIRT3 | 274 | 1.80 | 0 | `+0.263` | `+0.251` | `-0.022` | `+0.249` | `+0.122` | `-0.007` | `+0.072` | `-0.074` | 14.6 | 13.2 |

## Opposite Findings, Limitations & Scope
- `H0b` **NOT CONFIRMED** — native<all_50_shuf=29/30, median_sr_hf=0.1116, median_sr_mf=0.4008.
- `H1a` **NOT CONFIRMED** — G_Zraw_neg (unscaled) vs L_sr_elec: memo kill criterion (< +0.30) fired; median rho=+0.2127, 95% CI [+0.1801, +0.2266], Wilcoxon p=0.
- `H1b` **NOT CONFIRMED** — G_dZeta12_ns (primary) vs L_sr_elec: memo kill criterion (< +0.30) fired; median rho=+0.2527, 95% CI [+0.1979, +0.2747], Wilcoxon p=0.
- `H1c` **NOT CONFIRMED** — G_Q6def_ns (primary) vs L_sr_elec: memo kill criterion (< +0.30) fired; median rho=+0.0355, 95% CI [-0.0104, +0.0900], Wilcoxon p=0.096102.
- `H1d` **NOT CONFIRMED** — G_dualscale_ns vs L_sr_elec: memo kill criterion (< +0.30) fired; median rho=+0.2334, 95% CI [+0.1969, +0.2854], Wilcoxon p=0.
- `H2a` **NOT CONFIRMED** — Best plain CA baseline=B_negZ10; dZeta12_ns delta |rho|=-0.0042 CI [-0.0372,+0.0115] (14/30 wins); Q6def_ns delta |rho|=-0.1672 CI [-0.2154,-0.1471] (0/30 wins).
- `H2b` **NOT CONFIRMED** — Partial rho | 5 burial covariates (gate >= +0.15): dZeta12_ns=+0.0818 CI [+0.0481,+0.1214]; Q6def_ns=+0.0253 CI [-0.0091,+0.0662].
- `H4` **NOT CONFIRMED** — |rho(cfg)| - |rho(sr_elec)|: dZeta12_ns=-0.1341 CI [-0.1594,-0.0861]; Q6def_ns=-0.0322 CI [-0.0481,+0.0337].
- `H5` **NOT CONFIRMED** — Kruskal-Wallis p (n=10/10/10, gate p<0.01): rho_dZeta=0.6524, rho_Q6=0.8892, mean_L_sr=0.2883, hf_mut=0.325.
- `H6a` **NOT CONFIRMED** — 17 complexes (Z10-matched delta, site - bg): L_sr_elec=+0.0369 CI [-0.2574,+0.2825]; dZeta12_ns=-0.0497 CI [-0.1622,-0.0187]; Q6def_ns=-0.0780 CI [-0.2256,+0.0848].
- `H6b` **NOT CONFIRMED** — n=11 canonical hotspots (KRAS/TP53/BRAF, within-chain z-scored, Z10-matched): L_sr_elec=+0.3564 (p=0.1974), dZeta12_ns=-0.2858 (p=0.05297), Q6def_ns=-0.3327 (p=0.1839).
- `G_dZeta12_ns` vs `L_sr_elec` spans `+0.0893` (`2OCJ`) to `+0.4382` (`1PGB`) across the 30 chains.
- `G_Q6def_ns` vs `L_sr_elec` spans `-0.1897` (`6CNP`) to `+0.1643` (`2LZM`) across the 30 chains.
- `G_Zraw_neg` vs `L_sr_elec` spans `+0.0529` (`5EU1`) to `+0.4123` (`4MAN`) across the 30 chains.
- **Isolated-chain evaluation (`burial_in_context=False`):** chains crystallized with partner subunits/peptides/DNA (`1LM8_V`, `4MN3_A`, `6CNP_A`, `1ZKK_A`, `3CLZ_A`, `1O9S_A`, `3GLR_A`) were scored as isolated monomers, matching standard Frustratometer unbound-interface protocol; bound-complex frustration will differ at interfaces.
- **DNA/RNA/ligand absence in AWSEM:** AWSEM-2015 does not include nucleic-acid or small-molecule atoms in `rho_r` or couplings (e.g., `6CNP` MBD2 and `3CLZ` UHRF1 5mC-DNA interfaces show elevated unscreened electrostatic frustration, as in Parra et al. 2016 Fig. 1).
- **One-gap oncology chains (4/30):** `4MAN_A` (BCL-2 loop deletion `27->88`), `4KSY_A` (`317->322`), `1MQ4_A` (`285->288`), and `5VAM_A` (`605->610`) each contain 1 internal missing segment. `26/30` chains (all `10/10` classic and `10/10` epigenetic) have `0` internal gaps.
- **Chain-length cap (`N <= 274`):** enforced because `frustratometer 0.3.2` allocates dense `np.meshgrid(N, N, 20, 20)` tensors (`~2 GB` peak at `N = 274`). Full multi-domain enzymes (`DNMT1`, `EZH2`, `PARP1`, full nucleosome `1KX5`) were excluded and remain for a sparse/server pass.
- **Finite-cloud adaptation & static X-ray snapshots:** `G_dZeta12_ns`, `G_Q6def_ns`, and `G_dualscale_ns` measure static C-alpha packing around a single crystal conformation, not dynamic conformational ensembles or allosteric two-state minimax switching (`FD-PB3`).
- **Small stratum & hotspot counts:** `n = 10` per stratum (`H5`) and `n = 11` canonical hotspots across 3 chains (`H6b`) are underpowered for modest effects.
