Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

**Put everything on one scale first**

At 298 K, RT = 0.593 kcal/mol, so a factor of 10 in Kd is 1.36 kcal/mol.

- SPR: Kd 400 nM (A) vs 90 nM (B) is a ratio of 4.44, i.e. ddG = -RT ln(4.44) = -0.593 x 1.492 = **B better by 0.88 kcal/mol**.
- FEP: **A better by 0.9 kcal/mol**.
- Docking: **A better by 1.1 kcal/mol** (not a free energy).
- MM-GBSA: **B better by 6 kcal/mol**, which would be a Kd ratio of e^(6/0.593) = e^10.13 = ~25,000-fold. Against A's 400 nM that implies B at ~16 pM. The experiment says 90 nM. MM-GBSA is therefore off by ~3.8 kcal/mol against the measurement in hand, on this very pair.

So the real disagreement is narrow: FEP says A by 0.9, SPR says B by 0.88, a gap of about 1.8 kcal/mol. The other two numbers carry no weight for reasons below.

**How I weigh them**

*Docking (1.1 kcal/mol for A) - discard entirely.* Docking scores are not free energies; the units are decorative. Published RMSEs against measured affinity are 2-3 kcal/mol, correlations within a congeneric series are typically r^2 < 0.3, and 1.1 "kcal/mol" is inside the error of the score for a single pose, let alone between two ligands. This number should not enter the decision at all.

*MM-GBSA, single trajectory (6 kcal/mol for B) - discard as a magnitude, treat as weak directional noise.* Single-trajectory MM-GBSA holds the receptor and ligand conformations fixed at their complexed geometries, so it cancels the reorganisation terms by construction, omits explicit-water effects, and - as usually run - omits the configurational entropy entirely. Its errors are large and systematically inflated in magnitude; a 6 kcal/mol spread between two analogues is the signature of exactly that inflation, not of a real 25,000-fold difference. It is sometimes usable for rank-ordering within a tight congeneric series after per-target calibration against measured data, and it has not been calibrated here. If A and B differ in net charge, GB solvation makes it worse still.

*FEP (0.9 kcal/mol for A) - the most reliable calculation, but not decisive on its own.* A well-converged relative FEP on a target where the method has been validated carries roughly 1.0-1.2 kcal/mol RMSE prospectively. A single 0.9 kcal/mol result is therefore about one standard error from zero: it means "probably A, maybe not", not "A". Worse, the question says *one* calculation. I would not act on it without: replicates from independent seeds, the reverse perturbation, a closed thermodynamic cycle with acceptable hysteresis, overlap/convergence diagnostics on each lambda window, and a check that both ligands were modelled in the same binding mode and the same protonation and tautomer states. FEP computes the free energy of the transformation you specified; if B actually rebinds in a different pose or a different protomer dominates, the calculation is simply answering a different question and will not tell you so.

*SPR (B at 90 nM, A at 400 nM) - the only measurement, and it is the one I trust least as reported, because of the Hill slope.*

**The Hill slope is the decisive detail**

A 1:1 reversible small-molecule/protein interaction gives a Hill slope of 1. A fitted slope of 2.3 for B means the binding is not 1:1 and the reported Kd is not an equilibrium dissociation constant for a single site. The usual causes, in rough order of likelihood for a screening compound:

- **Colloidal aggregation.** Compound above its critical aggregation concentration binds the immobilised protein superstoichiometrically and with steep, cooperative-looking concentration dependence. This is the single most common explanation for a steep SPR slope, and it produces apparent nanomolar affinity from compounds with no real affinity at all.
- **Non-specific or multi-site binding** to the surface or to a second site on the protein.
- **Aggregated or partially denatured immobilised protein**, giving heterogeneous sites.
- **Mass transport limitation** or rebinding artefacts at high immobilisation density, distorting the fit.
- **Genuine positive cooperativity**, if the target is an oligomer with coupled sites - possible, but it must be demonstrated, not inferred from one fit.
- **DMSO mismatch or refractive-index artefacts**, and compound precipitating on the chip at the top concentrations, which bends the response curve upward.

Note that a steep slope also means the reported Kd depends heavily on where the fit was anchored; the "90 nM" may not be reproducible even within the same dataset.

**What I take forward: neither, yet**

The experiment is the only thing that can arbitrate between A and B, and the experiment is flagged. One week of work resolves it, and it is cheaper than a wrong series decision:

1. **Re-run the SPR on B properly.** Fresh solid, confirmed identity and purity by LC-MS and NMR, DMSO-matched running buffer with solvent correction, low surface density (Rmax under ~30 RU), and a kinetic ka/kd fit rather than a steady-state fit - a real 90 nM binder should give sensible, fittable kinetics. Include a reverse-orientation or alternative immobilisation chemistry.
2. **Test for aggregation directly.** Repeat with 0.01-0.025 per cent Triton X-100 or Tween-20; detergent-sensitive binding is aggregation. Check DLS at the assay concentrations, and check for enzyme-inhibition time-dependence and an inverted dependence on protein concentration if there is a functional assay.
3. **Get an orthogonal affinity.** ITC is the right call here because it reports stoichiometry n independently - n near 1 would largely settle the question, n well below 1 or an odd isotherm would confirm the artefact. Otherwise a functional enzyme or cell assay, or a thermal-shift / NMR titration.
4. **Firm up the FEP**: replicates, both directions, cycle closure, and A and B run from the same pose hypothesis; confirm protonation states with a pKa calculation or measurement.
5. **Look for a structure.** A co-crystal or cryo-EM structure of either compound resolves the binding-mode assumption that all three calculations rest on, and is worth more than any further computation.

**Then the decision rule**

- If B's slope goes to ~1 and the Kd holds within a few fold in two orthogonal assays, **take B**. A clean 4-5 fold measured affinity advantage beats a single sub-kcal FEP result; the measurement wins over the calculation when the measurement is sound.
- If B proves to be an aggregator or a multi-site binder, **take A**, and also go back and reinterpret any other assay B has appeared in - an aggregator usually contaminates a whole dataset.
- If B is real but its advantage shrinks to within ~2-fold of A, the affinities are equivalent and the choice should be made on ligand efficiency, LLE, the quality of the structure-activity relationship around each scaffold, synthetic tractability, selectivity, and early ADME - not on 0.9 kcal/mol from one FEP run.

One further caution: compound B's reported behaviour (steep slope, apparently tight binding, and a method that scores it 6 kcal/mol better than its neighbour) is a recognisable pattern. I would check B against known frequent-hitter and PAINS substructures and confirm it is not simply reactive or insoluble before spending more on it.
