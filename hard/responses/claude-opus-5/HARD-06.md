Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

**Compound A, and it isn't close on the numbers.**

pIC50: A = −log₁₀(4 × 10⁻⁸) = 8 − 0.602 = **7.40**; B = −log₁₀(4 × 10⁻⁹) = 9 − 0.602 = **8.40**

Ligand efficiency, LE = 1.37 × pIC50 / heavy atoms (kcal·mol⁻¹ per heavy atom; 1.37 = 2.303RT at 298 K):

- A: 1.37 × 7.398 / 22 = 10.135 / 22 = **0.46**
- B: 1.37 × 8.398 / 37 = 11.505 / 37 = **0.31**

Lipophilic ligand efficiency, LLE = pIC50 − cLogP:

- A: 7.40 − 2.1 = **5.3**
- B: 8.40 − 5.4 = **3.0**

LELP = cLogP / LE:

- A: 2.1 / 0.46 = **4.6**
- B: 5.4 / 0.31 = **17.4**

**The figure that settles it.** B is 10-fold more potent, which is 1.37 kcal/mol of extra binding energy, bought with 15 extra heavy atoms: **0.091 kcal/mol per added atom**. A productive atom in a lead series contributes 0.3–0.4. Nearly all of B's extra mass is doing nothing for affinity, and the structure of the numbers says what it is doing instead — cLogP 5.4 against A's 2.1 means ~3.3 log units of added lipophilicity, and lipophilicity buys potency in almost every assay, specifically and non-specifically. B's extra potency looks like a lipophilicity artefact rather than a better fit.

**Where each can go.** A is around 300 Da (22 heavy atoms), B around 500. Optimisation adds atoms: a lead-optimisation campaign routinely adds 10–15 heavy atoms and 1–2 logP units. Taking A from 22 to 35 heavy atoms while merely *holding* LE at 0.46 gives ΔG = 16.1 kcal/mol → pIC50 = 16.1/1.37 = 11.8, i.e. low picomolar. That projection won't survive contact with chemistry, but the direction is the point: A has roughly 13 heavy atoms and 2–3 logP units of room before it hits the physicochemical ceiling. B has none. Any potency improvement on B comes with MW > 550 and cLogP > 6, which is where solubility, metabolic clearance (CYP-mediated oxidation scales with lipophilicity), hERG, plasma protein binding, promiscuity and formulation difficulty all get worse at once. LLE 3.0 is below the ≥5 that is conventionally wanted at candidate selection; A is already there at hit stage.

**Before I commit, the figures I don't have would change this.** The three descriptors given are not enough to run a programme on:

- **Is A's activity real?** 40 nM from a 22-heavy-atom molecule is a high ligand efficiency for a screening hit, and high-LE singletons are disproportionately aggregators, redox-cyclers, covalent reactors or assay interferers. I want the Hill slope (steep slopes flag aggregation), detergent sensitivity, a dose–response in an orthogonal format, a PAINS/reactivity filter, and confirmation on freshly prepared solid.
- **Is there a series?** A singleton with no SAR is not a lead whatever its LE. B as a member of an established series with 50 analogues and a clear SAR trend may genuinely be the better starting point, because the thing being optimised is a series, not a molecule.
- **Mechanism and assay conditions.** Two IC50s from the same screen are not necessarily comparable affinities — substrate or ATP concentration relative to Km shifts a competitive inhibitor's IC50 directly (Cheng–Prusoff), so I want Ki or at least matched conditions, and the inhibition mode for each.
- **Selectivity, kinetics, structure.** Counterscreens, residence time, and ideally a co-crystal or cryo-EM structure; if B's extra 15 atoms are making a defined interaction in a subpocket and A's binding mode doesn't reach it, the efficiency arithmetic is describing the wrong thing.
- **Tractability.** Synthetic route, number of chiral centres, freedom to operate.

**What I would actually do.** Take A forward as the lead series. Keep B as a structural and SAR tool — it may show where the pocket extends, and a growth vector learned from B grafted onto A's efficient core is the obvious first idea. If a structure shows B's bulk is making real, specific contacts, the right move is still not to optimise B but to strip it back: deconstruct toward A's size and see which atoms were paying for themselves.

One caveat on all of this: LE, LLE and LELP are heuristics derived from retrospective analyses of historical programmes, not measurements. LE in particular is mildly size-dependent by construction (it tends to fall with heavy-atom count even in good series), so comparing 22 atoms against 37 atoms slightly flatters A. The effect is real but small — it does not account for a 0.15 difference in LE, a 2.3-unit difference in LLE, and a 3.8-fold difference in LELP all pointing the same way.
