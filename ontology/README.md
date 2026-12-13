

## Update 2026-12-13: the model's internal representations
- `stores.py chroma-index-latent FILE.npz` puts the CellGemma hidden states of the 392 iPSC gene sentences (last layer, mean over tokens, centred; latent probe of 2026-12-13, file sha256 `74d0c8da…`) in a Chroma collection, and beside it the **text baseline** (hashed character 3-grams of the same sentences, no model). `latent-neighbours GENE` prints the nearest genes in both and their overlap (MED17: 7 of 8 shared, all Mediator subunits; GABPA and TIMM22: 2 of 8).
- Registered result behind it (`own:cg_latent_probe`): the latent geometry tracks observed knockdown similarity better than chance (rho +0.046), **half as well as the text baseline (0.094)**. Use the text neighbours as the rival in any latent navigation test.
- The embeddings stay on this machine and the VM (derived from the model; 7.7 MB); they are not in the open bundle or the public data lake.
- New claims: `own:cg_latent_probe`, `own:cg_length_guard_cd4`, `own:cg_decoder_cd4`; `own:cg_ctx3_ipsc` updated to its registered FAIL.
