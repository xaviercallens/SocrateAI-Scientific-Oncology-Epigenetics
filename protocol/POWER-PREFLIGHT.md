# Rule P0 — a power study before any pre-registration

Adopted on 2026-11-23, from E41 on. Written by a language model at the owner's request; not reviewed by a person.

**Why.** Since E24, six tests stopped wholly or in part on a power gate or a failed control (E24, E28, E29, E33,
E34, and the topology of E39). A gate that fails after registration costs a test and answers nothing.

**The rule.**
1. Before the pre-registration is written, the registered analysis is simulated on the real design: real sample
   sizes, real exposures and covariates, real follow-up times or arms. **The outcome is never read**: no death,
   response, survival or event is set against any exposure, not even as a count by group.
2. Simulated outcomes use an effect size taken from a source outside these data (a published estimate, verified
   with its DOI), or the smallest effect worth knowing, stated beforehand.
3. The primary line is registered as confirmatory only if its power reaches 0.80. Otherwise the design is changed
   *before* registration (pooling, another threshold fixed from the literature, another comparison), or the line
   is registered with its gate and expected to print UNINFORMATIVE, said so in advance.
4. The preflight (script and output) is kept with the deliverables, and its result is quoted in the
   pre-registration. The registered power gate is still computed in the run: P0 does not replace it.
5. What P0 may read: sizes, exposures, covariates, arms, follow-up. What it may not read: anything that depends on
   the outcome.
