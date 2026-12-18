# Pre-Registration — Loop 12: Frustrated-Optimality to Protein Local-Frustration Bridge (30 PDB Structures)

*Written 2026-12-18 by a language model (Antigravity / Gemini). Not human-checked. Committed BEFORE running on the 30 target PDB structures. Feedback read: REV-2026-12-14-07. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*

## 1. Origin, Cross-Repository Toolbox & Prior Art
- **Source memo:** *"Optimisation frustrée et biologie : protéines et capsides de virus"* (SocrateAI Lab, 2026-12-17, v1; model-drafted, not human-checked), proposing to take 20 PDB proteins, compute local energetic frustration with the Frustratometer, compute a geometric index on each Cα point cloud (deviation from local close packing or finite configuration zeta), and test whether energetically frustrated zones are also geometrically non-compact (**kill criterion: rank correlation `< 0.30`**).
- **Companion repositories (read-only audit; Tier C/X adaptations, not lattice theorems):**
  - `xaviercallens/SocrateAI-Scientific-FrustratedOptimality @ 35144c80fd24c0c54144e9bc867a6af25417830b` (`rust/frustopt/src/epstein.rs`, `frustration.rs`, `experiments/F18_beyond_lattices/`, `program/FRONTIER_DIRECTIONS_2026-12.md` Tier-C tracks `FD-PB1`–`FD-PB4`).
  - `xaviercallens/SocrateAI-Scientific-FrustratedMatter @ 1e6c44f3f5fb767f1f0c56145e9d9b9b32526941` (`docs/DICTIONARY.md`, `tools/energy_scale.py`, `tools/bain_landau_and_quantizer.py`).
  - **Honest gap disclosure:** Neither companion repository contained a ready-made 3D finite Cα point-cloud index prior to this commit; their existing tools cover infinite periodic lattices, Epstein zetas, periodic 1D/2D pair zetas (`F18`), and self-dual two-Gaussian minimax $\Phi_3$. The geometric indices below are explicit finite-cloud 3D adaptations (Tier C/X), not applications of the lattice theorems (`m.c.c.` / Leech $\Lambda_{24}$).
- **Prior art (no novelty claimed on protein/cancer/nucleosome frustration; DOIs checked live 2026-12-18):**
  - Bryngelson & Wolynes, *PNAS* 1987 (`doi:10.1073/pnas.84.21.7524`) — principle of minimal frustration.
  - Ferreiro, Hegler, Komives & Wolynes, *PNAS* 2007 (`doi:10.1073/pnas.0709915104`); Ferreiro, Komives & Wolynes, *Q. Rev. Biophys.* 2014 (`doi:10.1017/s0033583514000092`) — localizing frustration in native proteins (~40% minimally frustrated, ~10% highly frustrated, ~50% neutral; enrichment at functional/allosteric sites).
  - Parra et al., *Nucleic Acids Res.* 2016 (`doi:10.1093/nar/gkw304`) — Protein Frustratometer 2 (AWSEM + Debye–Hückel electrostatics; Figure 1 already analyzes the nucleosome complex PDB `4Z66`).
  - Kumar, Clarke & Gerstein, *Nucleic Acids Res.* 2016, 44(21):10062–10073, PMID `27915290` (`doi:10.1093/nar/gkw927`) — localized frustration on pan-cancer SNVs (TSG variants perturb core more than surface [LOF]; oncogene variants perturb surface more than core [GOF]).
  - Steinhardt, Nelson & Ronchetti, *Phys. Rev. B* 1983 (`doi:10.1103/physrevb.28.784`) — 3D bond-orientational order parameters $Q_4, Q_6$.
  - Internal `AureliaDB` memory (`D154`, NULL): planar $A_2$ / $|\psi_6|$ / Riesz `s = 4` excess and discrete Ricci curvature on `n = 8` HER2+ breast cancer spatial donors (`3,481` spots, `24` donor×target cells) gave `0/24` significant correlations (`q_BH < 0.05`) and `median ΔR² = -0.00230` (`p = 0.557` vs 200 spatial permutations).

## 2. Oracle & Frozen Script
- **Oracle:** Official Python `frustratometer 0.3.2` (`cabb99/Frustratometer`, Bueno & Jaafari, Wolynes group, Rice University; MIT license) implementing the full AWSEM-2015 Hamiltonian (`Burial`, `Direct`, `Protein`-mediated, `Water`-mediated, and optional Debye–Hückel `Electrostatics` with `k_electrostatics = 17.3636`, screening length `10` Å).
- **Isolated-chain mode:** `burial_in_context=False` and `repair_pdb=False` on every selected chain (zero missing CA/CB atoms verified in blind preflight).
- **Sign convention:** `L = -FI` so **higher = more energetically frustrated** (native AWSEM: `FI < -1.0` highly frustrated; `FI >= +0.55` [single-residue] or `> +0.78` [mutational/configurational] minimally frustrated). Geometric indices are oriented so **higher = more non-compact / distorted**.
- **Outcomes (all 7 reported; `L_sr_elec` primary):**
  - `L_sr_elec` (primary): `-FI_singleresidue` (`min_sequence_separation_contact=2`, `k_electrostatics=17.3636`).
  - `L_sr_noelec`: `-FI_singleresidue` (`min_sequence_separation_contact=2`, `k_electrostatics=0`).
  - `L_mut_noelec` / `L_mut_hf_frac`: residue mean `-FI_mutational` and fraction `FI_mutational < -1.0` over contacts `|i - j| >= 2`, `r_CB <= 9.5` Å (`k_electrostatics=0`).
  - `L_mut_elec`: full unmasked Debye–Hückel `FI_mutational` aggregated over `|i - j| >= 2`, `r_CB <= 9.5` Å.
  - `L_cfg_noelec` / `L_cfg_hf_frac`: residue mean `-FI_configurational` and fraction `FI_configurational < -1.0` over `|i - j| >= 2`, `r_CB <= 9.5` Å (`k_electrostatics=0`, `n_decoys=4000`, `np.random.seed(20261300 + prot_idx)`).
- **Frozen script:** `sim/frustrated_protein_geometry_replay.py`, SHA-256 `05c93b0546687e1edc21af28cbe12a69b5786673b3d8663d980c8dcd53ba0681`. `--selftest`: `81/81` checks PASS (`13/13` claim IDs, `4/4` verdict words under `IM-03`) in both `aureliadb` isolated Python (`-I -B`) and the `frustratometer 0.3.2` venv.
- **Seeds:** `SEED_PERM = 20261218`, `SEED_BOOT = 20261219`, `SEED_SHUF = 20261220`, `SEED_CFG_BASE = 20261300`.
- **Resampling counts:** `N_BOOT = 10,000` (protein-level paired bootstrap), `N_PERM_STRAT = 1,000` (`Z_10`-quartile within-protein permutation), `N_SHUF_SR = 50` (single-residue shuffled sequences), `N_SHUF_MUT = 10` (mutational shuffled sequences), `N_SHUF_COORD = 50` (wrong-object coordinate shuffle), `N_PERM_SITE = 2,000` (`Z_10`-matched binding-site/hotspot permutations).

## 3. Target Panel (30 High-Resolution X-Ray PDB Chains, `4,375` Residues)
- Expanded from the memo's `20` to `30` (`10` classic + `10` human oncology + `10` human epigenetic regulators), strictly excluding `4ZKQ` (dense-meshgrid RAM check at `N ≈ 800`) and `1UBQ` (sign-convention sanity check).
- **Inclusion criteria (verified blind before this commit):** `X-RAY DIFFRACTION`, resolution `<= 2.20` Å, `56 <= N <= 274` (capped for `frustratometer 0.3.2` dense `N×N×20×20` memory), `100%` standard 20 AA (zero `MSE`/non-standard residues in `frustratometer.Structure`), `N_seq == N_CA == N_CB_or_GLY_CA`, `0` duplicate/insertion residue numbers, `0/30` `SEQADV`/`COMPND` engineered mutations, max pairwise `SequenceMatcher` ratio `<= 0.336` across all `435` pairs.
- **Known gap disclosure (`4/30`, all in `ONCOLOGY`):** `4MAN_A` (BCL-2 loop deletion `27→88`), `4KSY_A` (`317→322`), `1MQ4_A` (`285→288`), `5VAM_A` (`605→610`). `26/30` chains (`10/10` classic, `10/10` epigenetic) have `0` internal gaps.
- All 30 exact PDB SHA-256 digests and programmatic `H6a` `site_spec` definitions are hardcoded in `PANEL` inside `sim/frustrated_protein_geometry_replay.py` and verified fail-closed before any computation:
  - **CLASSIC (10):** `1PGB_A` (56), `1SHG_A` (57), `2CI2_I` (65), `1TEN_A` (89), `1A2P_A` (108), `7RSA_A` (124), `3CHY_A` (128), `193L_A` (129), `1MBO_A` (153, `HEM`/`OXY`), `2LZM_A` (164).
  - **ONCOLOGY (10, *Homo sapiens*):** `3LBL_A` (`MDM2`, 94, `MI6`), `2YXF_A` (`B2M`, 99), `4MAN_A` (`BCL2`, 136, `1Y1`), `1LM8_V` (`VHL`, 150, chain `H`), `4OBE_A` (`KRAS`, 169, `GDP`/`MG`), `4KSY_A` (`STING1`, 181, `1SY`), `2OCJ_A` (`TP53`, 194), `1YET_A` (`HSP90AA1`, 213, `GDM`), `1MQ4_A` (`AURKA`, 261, `ADP`/`MG`), `5VAM_A` (`BRAF`, 269, `92J`).
  - **EPIGENETICS (10, *Homo sapiens*):** `4MN3_A` (`CBX7`, 56, chain `B`), `6CNP_A` (`MBD2`, 68, 5mC DNA), `5EU1_A` (`BRD9`, 113, `5SW`), `2GRC_A` (`SMARCA4`, 121), `2OSS_A` (`BRD4`, 127), `1ZKK_A` (`KMT5A`, 160, chain `E`+`SAH`), `1Z4R_A` (`KAT2A`, 163, `ACO`), `3CLZ_A` (`UHRF1`, 204, 5mC DNA), `1O9S_A` (`SETD7`, 250, chain `K`+`SAH`), `3GLR_A` (`SIRT3`, 274, chain `B`).
- **Blind preflight (`IM-07`):** Only resolution, method, `COMPND`/`SOURCE`/`SEQADV`, `N_seq/N_CA/N_CB`, `HETATM` residue names, `H6a` `<= 4.0` Å contact counts (`17` complexes, `331` binding-site residues total), `H6b` residue-name identity (`11/11` exact matches), and pairwise sequence identity were inspected before this commit. **Zero** frustration values or geometric correlations were computed on any of the 30 chains.

## 4. Geometric Indices & Plain Burial Baselines
For each residue $i$, take its $k = 12$ nearest Cα neighbors $j$ with $|{\rm resnum}_j - {\rm resnum}_i| \ge 2$ (`_ns`, excluding covalent $i \pm 1$), and scale-normalize $u_{ij} = r_{ij} / \bar{r}_{i,12}$:
- **`G_dZeta12_ns` (primary FO finite-zeta adaptation):** $\Delta\tilde{\zeta}_i^{(12)}(2) = \sum_{j=1}^{12} u_{ij}^{-4} - 12 \ge 0$ (exact `0` for FCC/HCP/icosahedron; `m.c.c.` `= 0.163513`). Scale- and rotation-invariant.
- **`G_Q6def_ns` (primary 3D close-packing angular defect):** $1 - Q_6(i)$ using exact `scipy.special.sph_harm_y` ($Q_6^{\mathrm{FCC}} = 13/(16\sqrt{2}) \approx 0.574524$, $Q_6^{\mathrm{ICO}} = \sqrt{11/25} \approx 0.663325$, $Q_6^{\mathrm{MCC}} \approx 0.573022$). Scale- and rotation-invariant.
- **`G_dualscale_ns` (secondary FO two-Gaussian minimax excess):** $\max_{\alpha \in \{0.5, 1, 2, 4\}} [\log(1 + \sum_{j=1}^{12} e^{-\pi\alpha u_{ij}^2}) - \log(1 + 12 e^{-\pi\alpha})]$.
- **`G_Zraw_neg` (density-entangled unscaled comparator):** $-\sum_{|{\rm resnum}_j - {\rm resnum}_i| \ge 2} r_{ij}^{-4}$.
- **Sensitivities:** `G_Q6_abs_fcc_ns`, `G_Q4_ns`, `G_CVr12_ns`, all-pair (`|d|>=1`) `_all`, strictly tertiary (`|d|>=4`) `_ns4`, and Cβ/Gly-Cα (`_cb_ns`).
- **Plain burial/exposure baselines (higher = more exposed):** `B_negZ10` (`-Z_10` Cα count `<= 10` Å), `B_negZ8`, `B_rmean12` ($\bar{r}_{i,12}$), `B_negRho` (`-AWSEM rho_r`), `B_dist_cent` (normalized distance to centroid), `B_HSE_asym` (half-sphere vector asymmetry $\|\frac{1}{12}\sum \hat{r}_{ij}\|$).

## 5. Pre-Registered Claims & Decision Rules (`13` Claims)
- **`H0a` (Preflight):** `CONFIRMED` iff `30/30` SHA-256 match, `30/30` complete, `N = 4,375`; else `REFUTED`.
- **`H0b` (Oracle calibration):** `CONFIRMED` iff `30/30` chains have native AWSEM energy strictly lower than all `50` shuffled-sequence decoys, median SR HF fraction in `[0.05, 0.25]`, and median SR MF fraction in `[0.20, 0.60]`; else `NOT CONFIRMED`.
- **`H1a`–`H1d` (Memo's literal `0.30` gate vs `L_sr_elec`):** `H1a` = `G_Zraw_neg`, `H1b` = `G_dZeta12_ns`, `H1c` = `G_Q6def_ns`, `H1d` = `G_dualscale_ns`. `CONFIRMED` iff median Spearman $\rho \ge +0.30$, 10,000-draw bootstrap 95% CI lower bound `> 0`, and two-sided Wilcoxon `p < 0.01`; `REFUTED` iff median $\rho \le -0.30$ with CI upper `< 0` and `p < 0.01`; `INCONCLUSIVE` if missing; else `NOT CONFIRMED` (memo kill criterion fired).
- **`H2a` (Plain Cα burial rival):** Compare `|rho_G| - |rho_bestCA|` on `L_sr_elec` via 10,000-draw paired bootstrap (also report vs `B_negRho`, exact win count `k/30`, complement, and worst protein). `CONFIRMED` iff either primary index (`G_dZeta12_ns`, `G_Q6def_ns`) has median `> 0` and CI lower `> 0`; `REFUTED` iff both have CI upper `< 0`; else `NOT CONFIRMED`.
- **`H2b` (Burial-residualized partial Spearman):** Partial Spearman controlling for all 5 ranked burial covariates (`Z_10, r_mean_12, dist_cent, HSE_asym, rho_r`; also report 4 Cα covariates alone, 5 burial + 19 AA-identity dummies, and `Z_10`-quartile-stratified permutations). `CONFIRMED` iff either primary index has median partial $\rho \ge +0.15$ (CI lower `> 0`); `REFUTED` iff either `<= -0.15` (CI upper `< 0`); else `NOT CONFIRMED`.
- **`H3` (Evolutionary specificity):** Native minus mean of `50` composition-preserving shuffled sequences on the identical 3D fold (`L_sr_elec`; also report `L_sr_noelec` [50] and `L_mut_noelec` [10], plus wrong-object coordinate shuffle). `CONFIRMED` iff either primary index has median delta `> +0.05` (CI lower `> 0`); `REFUTED` iff both have CI upper `< 0`; else `NOT CONFIRMED`.
- **`H4` (Frustratometer flavor sensitivity):** `|rho(L_cfg_noelec)| - |rho(L_sr_elec)|` for primary indices. `CONFIRMED` iff either `> +0.05` (CI lower `> 0`); `REFUTED` iff both `< -0.05` (CI upper); else `NOT CONFIRMED`.
- **`H5` (Stratum difference, `n = 10/10/10`, underpowered secondary):** Kruskal–Wallis across `CLASSIC`, `ONCOLOGY`, `EPIGENETICS` on 4 key metrics; `CONFIRMED` iff min `p < 0.01`, else `NOT CONFIRMED`.
- **`H6a` (Co-crystallized binding sites, `17` complexes, `331` residues):** Within-chain z-scored, `Z_10`-matched (`|ΔZ_10| <= 2`, `2,000` perms). `CONFIRMED` iff `L_sr_elec` AND at least one primary geometry index have median matched delta `> 0` (CI lower `> 0`); `REFUTED` iff both primary geometry indices have CI upper `< 0`; else `NOT CONFIRMED`.
- **`H6b` (Canonical driver hotspots, `11` sites across `KRAS`/`TP53`/`BRAF`, small-n secondary):** `4OBE_A` `G12, G13, A59, Q61`; `2OCJ_A` `R175, G245, R248, R249, R273, R282`; `5VAM_A` `V600` (also split oncogene 5 vs TSG 6). Within-chain z-scored, `Z_10`-matched. `CONFIRMED` iff either primary geometry index has delta `> 0` and `p_two < 0.01`; `REFUTED` iff both `< 0` and `p_two < 0.01`; else `NOT CONFIRMED`.

## 6. Run Command (One Run, One Analysis)
```bash
PYTHONHASHSEED=0 /tmp/frust_venv/bin/python -W ignore sim/frustrated_protein_geometry_replay.py \
  --run /tmp/loop12_pdb_cache \
  --out results/frustrated_protein_geometry_20261218_result.json \
  --facts results/frustrated_protein_geometry_20261218_facts.md
```
