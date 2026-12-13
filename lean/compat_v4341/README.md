# Compatibility patches for Lean `v4.34.1` (owner decision, 2026-12-08)

The merged packages `D113` (`PersistentHomologyAndPACBayes`, module 30) and `D117` (`RademacherHoeffdingAndStability`,
module 40) were written for a newer toolchain and fail on the pinned `leanprover/lean4:v4.34.1`. Each needs one line changed
(proof tactics only; all public declaration signatures are byte-identical; all `20/20` theorems of each depend only on
`propext`, `Classical.choice`, `Quot.sound`). With the two patches the 60-module library compiles `60/60` on `v4.34.1`
(`58/60` without).

Files here:
- `PersistentHomologyAndPACBayes.lean`, `RademacherHoeffdingAndStability.lean`: the patched modules.
- `*_v4341.patch`: the unified diffs against the module text stored in the merged `D113` and `D117` JSON packages.
- `SHA256SUMS`: checksums of the four files.

**The merged JSON packages are left unchanged** on purpose: later packages (`D169` to `D205`) verify the original text by
SHA-256 and apply these same patches during reconstruction, so editing the JSON would break their checks. Use these files when
building the library directly: copy the two `.lean` files over the reconstructed `SocrateAI/` modules.

Origin: the receipts and patch text come from `results/ext_d205_lean4_v4341_60module_1010theorems_wave53_bounds.json`
(`owner_patch_decision_note_02_4`); checked by this commit against the original and patched SHA-256 given there.
