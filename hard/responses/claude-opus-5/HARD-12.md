Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

The argument is wrong on its stated grounds. A mean pLDDT of 92 is good news about the backbone and almost no news about the things a docking calculation depends on. The screen can go ahead, but not with the expectations the team is setting.

**What pLDDT is**

pLDDT is the model's own prediction of the lDDT-Ca score its backbone would achieve against the true structure - a per-residue, local, superposition-free measure of whether C-alpha atoms are at the right distances from their neighbours. Three consequences follow directly from that definition:

1. **It is about C-alpha positions.** Side chains are not scored. Side-chain placement is the weaker part of the prediction even in confident regions: chi-1 is typically right for roughly 80-90 per cent of buried residues at high pLDDT and considerably less often for long, flexible, polar side chains - Lys, Arg, Gln, Glu, Met - which are exactly the residues that line and gate pockets. A single mis-rotamered Arg or Met in a pocket changes its shape and electrostatics enough to invert a docking ranking, and it costs nothing in pLDDT.

2. **It is local.** pLDDT says nothing about whether two correctly folded segments are correctly placed relative to one another. A binding site formed by a helix and a distant loop can be confidently predicted in both pieces and wrong in their relative geometry. The diagnostic for that is **PAE between the pocket-forming segments**, not pLDDT, and the team has not quoted it. For any multi-domain or interface pocket, PAE is the number that matters and it should be checked before anything else.

3. **It is a self-report.** It is well calibrated on average over the training distribution; it is less reliable for targets with shallow MSAs, for designed or orphan sequences, and - importantly - it cannot flag a confidently predicted *wrong state*.

**The conformational-state problem, which is the real one**

AlphaFold returns a single structure, biased toward the dominant conformation in the PDB for that family. It is not trained to produce the holo state, and it has no ligand. For a target with no experimental structure, there is no way to know which state you have got. In practice:

- Apo pockets are frequently **collapsed or occluded**: side chains fill the volume a ligand would occupy, and the predicted pocket is systematically smaller than the holo pocket. Docking into such a site under-ranks the very ligands you want.
- Functionally distinct states are often predicted confidently and arbitrarily - kinase DFG-in versus DFG-out, GPCR active versus inactive, transporter inward- versus outward-facing, the open and closed forms of a flexible lid. High pLDDT does not tell you which you have, and for a virtual screen the choice of state usually matters more than sub-angstrom accuracy within it.
- **Cryptic pockets** are essentially never present in an AlphaFold model.

**What is simply absent from the model**

No ordered waters. No metals. No cofactors, no ions, no lipids. Many pockets have one or more conserved structural waters that mediate ligand hydrogen bonds; docking without them, or with a solvation model that does not reconstruct them, produces wrong poses and wrong scores. Metalloenzymes and nucleotide-binding sites are unscreenable without the metal or the Mg-nucleotide placed explicitly. No protonation or tautomer states are assigned, and no His flips are resolved. Also absent: any experimentally privileged information about where the ligand actually goes.

**What the empirical record says**

Retrospective virtual-screening benchmarks on AlphaFold models have been consistent and sobering: enrichment is substantially worse than against holo crystal structures, generally comparable to or worse than docking into apo crystal structures of the same target, and the degradation is **not predicted by pLDDT** - high-confidence models fail as readily as lower-confidence ones. That last point is the direct refutation of the team's argument: the correlation they are assuming between pLDDT and screening performance has been looked for and is weak to absent. Pocket-side-chain remodelling or restrained optimisation against known ligands recovers some but not all of the gap.

**What I would say to the team**

Do not tell anyone the site is "atomically accurate". It is not a claim pLDDT can support, and an atomic-accuracy claim implies a precision - sub-angstrom side-chain placement, correct water network - that no current structure predictor delivers for an unliganded, unvalidated site.

Run the screen, but run it as hypothesis generation with calibrated expectations, and build in the following:

- **Check PAE** across the residue pairs that define the pocket, and inspect the per-residue pLDDT profile rather than the mean - a mean of 92 can hide a single pocket loop at 60, and that loop may be the one that matters.
- **Look harder for experimental structure.** Any homolog above ~40 per cent identity with a holo structure is worth more than the model; even a distant holo homolog lets you transplant the pocket conformation, or at minimum check whether the model's rotamers and pocket volume are plausible.
- **Dock into an ensemble, not one structure**: multiple AlphaFold seeds and recycles, reduced-MSA or subsampled-MSA predictions to surface alternative states, and short MD or normal-mode relaxation. Ensemble docking recovers a meaningful part of the holo-versus-apo gap.
- **Allow side-chain flexibility** in the pocket (induced-fit or flexible-residue docking, or repack with a physics-based side-chain optimiser) rather than docking rigidly into the predicted rotamers.
- **Place waters** deliberately - 3D-RISM, WaterMap, or conserved waters mapped from homologs - and test the screen with and without them.
- **Calibrate before committing.** If any ligands are known for this target or a close homolog, dock them with property-matched decoys and measure enrichment. If the model cannot enrich known actives, the screen will not find new ones, and you will know that for the cost of an afternoon. If no actives are known, treat the absolute hit-rate expectation as low and plan the budget accordingly.
- **Prioritise hits by consensus and chemotype diversity**, not by score rank, and get an experimental structure of the first confirmed hit as early as possible - that structure, not the model, is what the medicinal chemistry should be built on.

In short: pLDDT 92 licenses you to believe the fold and the backbone of the site. It does not license the claim that the pocket's side chains, its conformational state, its water network or its relative geometry are right, and those are the things a docking score is made of. Proceeding is reasonable; proceeding "as against a crystal structure" is not.
