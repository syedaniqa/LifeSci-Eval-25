# Question set

Twenty-five original questions in bioinformatics, computer-aided drug design,
molecular dynamics and clinical biostatistics, each with a reference answer.
The grading criteria are in `rubrics.md`; the machine-readable version of both
is `data/questions.json`.

## LSB-001 — Choice of BLAST program

*Domain:* Sequence analysis · *Difficulty:* easy · *Points:* 10

**Question**

You have the nucleotide coding sequence of a bacterial enzyme and you want to find distant homologues in a eukaryotic genome assembly that has no protein annotation. Which BLAST program do you use, and why is a nucleotide-versus-nucleotide search the wrong tool here?

**Reference answer**

Use tBLASTn (or tBLASTx): translate the query to protein and search it against the six-frame translation of the unannotated genome. Distant homology is conserved at the amino acid level, not the nucleotide level, because synonymous third-codon positions diverge fast and the genetic code is degenerate. A protein-level search also scores with a substitution matrix (BLOSUM/PAM) that credits conservative replacements, while BLASTN scores only identity or mismatch. Practical route: translate the coding sequence yourself and run tBLASTn against the genome; BLASTX is for an unknown nucleotide query against a protein database, and BLASTN would only find recent, closely related sequences.

## LSB-002 — E-value versus bit score

*Domain:* Sequence analysis · *Difficulty:* medium · *Points:* 10

**Question**

A BLASTP hit has a bit score of 58 and an E-value of 4e-4. Your colleague reruns the same search a year later against the same database, which has since doubled in size, and reports that the hit 'got weaker'. What happens numerically to the bit score and to the E-value, and what does the E-value actually mean?

**Reference answer**

The bit score is unchanged: it is a normalised score for that alignment alone and does not depend on database size. The E-value roughly doubles, to about 8e-4, because E scales linearly with the search space (E = K*m*n*exp(-lambda*S), where n is database length). The E-value is the number of alignments with at least this score expected by chance in a search of this size, not a probability that the hit is false and not a measure of biological relatedness. So the alignment itself did not get weaker; only the multiple-testing burden of the larger database grew. The statistically sound way to compare searches across database versions is the bit score, or an E-value recomputed against a fixed search space.

## LSB-003 — Local versus global alignment

*Domain:* Sequence analysis · *Difficulty:* easy · *Points:* 10

**Question**

You are comparing a 180-residue single-domain protein with a 1,400-residue multidomain protein that you suspect contains a related domain. Explain whether Needleman-Wunsch or Smith-Waterman is appropriate, and what a global alignment would do to the result.

**Reference answer**

Use Smith-Waterman local alignment. It finds the best-scoring subsegment pair and allows the remaining 1,200-plus residues of the long protein to be left out of the alignment at no cost. Needleman-Wunsch is global: it forces an end-to-end alignment of both sequences, so the unmatched regions must be absorbed as long gaps. Those gap penalties dilute or bury the genuine domain-level similarity, and the alignment may be dragged out of register so the conserved domain is no longer correctly paired. Local alignment is the standard choice whenever the sequences differ greatly in length, or when similarity is expected to be confined to a domain or motif.

## LSB-004 — Reading a multiple sequence alignment

*Domain:* Sequence analysis · *Difficulty:* medium · *Points:* 10

**Question**

In a multiple sequence alignment of 40 orthologues of an enzyme, one column is an invariant serine, a second column is serine in 25 sequences and threonine in 15, and a surface loop region carries gaps in 12 sequences. Interpret each of these three observations, and say which one you would mutate first to test catalytic function.

**Reference answer**

The invariant serine is under strong purifying selection and is the best candidate for a catalytic or otherwise essential structural role, for instance the nucleophile of a serine hydrolase catalytic triad. The serine/threonine column is a conservative substitution: both residues are small and bear a beta-hydroxyl, so the chemical property rather than the exact residue is conserved, which points to a structural or hydrogen-bonding role that either residue can fill. Gaps in a surface loop indicate an indel-tolerant region under weak constraint, typically not part of the active site. Mutate the invariant serine first, ideally to alanine, to remove the side-chain hydroxyl while minimally perturbing the backbone. One caveat: conservation indicates functional constraint of some kind, not specifically catalysis, so the result needs an activity assay and ideally a structure to interpret.

## LSB-005 — Bootstrap support

*Domain:* Phylogenetics · *Difficulty:* medium · *Points:* 10

**Question**

A maximum-likelihood gene tree places your species of interest inside an unexpected clade. That node has a bootstrap value of 56, while the neighbouring node has 97. Explain what a bootstrap value is, what these two numbers license you to say, and name two reasons a well-supported gene tree can still disagree with the species tree.

**Reference answer**

The bootstrap value is the percentage of pseudoreplicate trees, built by resampling alignment columns with replacement, in which that bipartition appears. It measures how consistently the signal in the data supports a split, not the probability that the split is true. A value of 56 is weak: that node is effectively unresolved and should be collapsed to a polytomy or reported as unsupported, so the surprising placement is not something to build a claim on. A value of 97 is strong by the conventional threshold of about 70 to 95, meaning the data support that split consistently. High support still reports consistency, not correctness, since systematic error such as long-branch attraction, poor model fit or alignment error can be supported strongly and reproducibly. Two reasons a reliable gene tree can differ from the species tree: incomplete lineage sorting, where ancestral polymorphism coalesces discordantly in short internodes, and gene duplication followed by differential loss, so the sequences compared are paralogues rather than orthologues. Horizontal gene transfer and introgression are further legitimate answers.

## LSB-006 — Phred quality scores

*Domain:* Genomics / NGS · *Difficulty:* easy · *Points:* 10

**Question**

A FASTQ file has a mean base quality of Q30 in the first 100 cycles and Q13 in the last 20. Convert both to error probabilities, and say what you would do to the reads before alignment and why trimming is not automatically the right move.

**Reference answer**

Phred quality is Q = -10 * log10(P(error)), so Q30 is an error probability of 0.001, one wrong base in 1,000, that is 99.9 percent accuracy, and Q13 is 10^-1.3, about 0.05, one wrong base in 20, about 95 percent accuracy. Q13 bases are poor enough to generate spurious mismatches and false variant calls, so the usual step is quality trimming of the 3' tail, with a tool such as fastp, Trimmomatic or cutadapt, together with adapter removal. Trimming is not automatic because it is a trade-off: aggressive trimming shortens reads, lowers mappability and coverage, can bias against genuinely divergent regions, and in paired-end data unequal trimming disturbs the insert-size distribution. Modern aligners perform soft clipping and variant callers weight by base quality, so for many pipelines light trimming or none performs as well, and for de novo assembly or amplicon work the right level differs. The sensible practice is to inspect per-cycle quality, trim for the specific application, and rerun quality control afterwards.

## LSB-007 — VCF genotype fields

*Domain:* Genomics / NGS · *Difficulty:* medium · *Points:* 10

**Question**

A VCF record from a germline exome shows GT 0/1, DP 40, AD 2,38, GQ 12. Interpret each field, say whether you trust the genotype call, and name the most likely explanation.

**Reference answer**

GT 0/1 is a called heterozygote, one reference and one alternate allele. DP 40 is total read depth at the site, adequate for an exome. AD 2,38 is the allele depth split, 2 reference reads and 38 alternate reads, an alternate allele fraction of 0.95. GQ 12 is the Phred-scaled confidence in the called genotype, about a 6 percent chance it is wrong, which is low; GQ 20 or 30 is a common minimum. The call is not trustworthy as a heterozygote: a true germline het should sit near 0.5 alternate fraction, and 0.95 with low GQ fits a homozygous alternate genotype much better, which is exactly what the poor GQ is signalling, since the caller could not separate 0/1 from 1/1. The most likely explanation is a homozygous alternate site miscalled as heterozygous, with the 2 reference reads coming from mismapping, sequencing error or a small amount of contamination. Other explanations worth excluding are reference-allele dropout from a variant under the primer or capture probe, and alignment artefacts in a repetitive or paralogous region. Checking is straightforward: inspect the pileup in IGV, look at strand balance and mapping quality, and if it matters confirm by Sanger sequencing.

## LSB-008 — Allele frequency and variant interpretation

*Domain:* Genomics / NGS · *Difficulty:* hard · *Points:* 10

**Question**

A missense variant is proposed as the cause of a severe, fully penetrant, early-onset dominant disorder with a prevalence of roughly 1 in 50,000. The variant has a gnomAD allele frequency of 2 percent in the matched population, and in silico predictors call it damaging. Evaluate the claim and name the ACMG/AMP criterion that applies.

**Reference answer**

The claim fails on frequency alone. For a dominant, fully penetrant disorder with prevalence about 1 in 50,000, the maximum credible allele frequency is on the order of 10^-5, since under dominance and full penetrance every carrier is affected and carrier frequency cannot greatly exceed disease prevalence. An allele at 2 percent would predict roughly 4 percent of the population affected, about two thousand times the observed prevalence, and gnomAD is largely a population reference depleted of severe paediatric disease. On ACMG/AMP default thresholds the criterion that fires is BS1, strong benign evidence, since the frequency is far greater than expected for the disorder but below the 5 percent default for BA1; BA1, stand-alone benign evidence, applies instead where a gene-specific threshold has been curated, for instance by a ClinGen expert panel, below 2 percent, which for a disorder this rare it would be. Either way the frequency evidence is strong or stand-alone and outweighs the computational evidence: in silico predictors are at most supporting evidence (PP3), they are correlated with one another rather than independent, and they are poorly calibrated for common benign missense variants. Caveats that do not rescue the claim here but matter in general: check that the frequency comes from the ancestry-matched population and not a global mean, inspect the gnomAD read data for a possible mapping artefact in a segmental duplication, and treat founder alleles and genuinely reduced penetrance as separate, evidence-requiring arguments rather than assumptions.

## LSB-009 — RNA-seq normalisation

*Domain:* Genomics / NGS · *Difficulty:* medium · *Points:* 10

**Question**

A collaborator sends you RPKM values for two RNA-seq libraries and asks you to call differentially expressed genes by taking the ratio and keeping anything above two-fold. Explain why TPM is preferred over RPKM for comparing samples, and why neither is an adequate input for differential expression testing.

**Reference answer**

RPKM normalises for length and then for library size, so the sum of RPKM across genes differs between samples; the denominator is not a fixed total, and a given RPKM value therefore does not represent the same proportion of the transcriptome in two libraries. TPM reverses the order, normalising by length first and then by the sum of length-normalised values, so TPM sums to one million in every sample and values are comparable proportions across samples. Neither is adequate for differential expression. Both are within-sample relative abundances, so a few highly expressed genes can compress everything else and create apparent changes, which is why DESeq2 uses median-of-ratios and edgeR uses TMM to estimate a robust size factor between libraries. More fundamentally, a fold-change threshold on point estimates has no statistical model: RNA-seq counts are overdispersed and roughly negative binomial, low-count genes have high variance so a two-fold ratio there is noise, there is no replication in a two-sample comparison from which to estimate dispersion, and there is no multiple-testing control across tens of thousands of genes. The right approach is to go back to raw counts, use biological replicates, fit a negative binomial model in DESeq2 or edgeR, and report shrunken log fold changes with Benjamini-Hochberg adjusted p-values.

## LSB-010 — Multiple testing in genome-wide analysis

*Domain:* Biostatistics · *Difficulty:* medium · *Points:* 10

**Question**

A differential expression analysis tests 20,000 genes and reports 1,100 genes with p < 0.05. The author concludes that 1,100 genes respond to the treatment. How many of those would you expect by chance under the global null, and what should be reported instead? Explain the difference between controlling the family-wise error rate and the false discovery rate here.

**Reference answer**

Under the global null, 20,000 tests at alpha 0.05 yield about 1,000 significant results by chance. The reported 1,100 is barely above that, so the list is consistent with almost nothing but noise and the conclusion is unsupported. What should be reported is adjusted p-values or q-values. Family-wise error rate control, such as Bonferroni at 0.05/20,000 = 2.5e-6, bounds the probability of even one false positive; it is appropriate when a single false claim is costly, but in genome-wide screening it is very conservative and sacrifices power. False discovery rate control, typically Benjamini-Hochberg, bounds the expected proportion of false positives among the genes declared significant, so a q-value threshold of 0.05 accepts about 5 percent of the reported list being false in exchange for much greater sensitivity. FDR is the usual choice for exploratory genome-wide work whose output is a candidate list for follow-up. Two further points: the p-value histogram should be inspected, since a flat histogram with no peak near zero indicates no real signal and makes any adjusted hits suspect, and with only 1,100 raw hits out of 20,000 it is likely that few or no genes survive BH adjustment at all.

## LSB-011 — Docking score versus binding affinity

*Domain:* CADD / docking · *Difficulty:* medium · *Points:* 10

**Question**

A virtual screen returns a compound with an AutoDock Vina score of -11.2 kcal/mol. A project report states that the compound therefore has a binding free energy of -11.2 kcal/mol, corresponding to a Kd in the low picomolar range. What is wrong with this statement, and what can a docking score legitimately be used for?

**Reference answer**

A Vina score is an empirical scoring-function output expressed in kcal/mol units; it is not a measured or rigorously computed binding free energy. Scoring functions are fitted approximations that treat the receptor as rigid, use implicit or no explicit solvent, handle desolvation and entropy crudely, and neglect polarisation, so their absolute values carry an error of several kcal/mol. Converting -11.2 to a Kd through dG = RT ln Kd compounds that error exponentially: at 298 K each 1.36 kcal/mol is a tenfold shift in Kd, so a 2 to 3 kcal/mol error spans two to three orders of magnitude. The stated Kd is also wrong on the report's own terms, which is worth catching because it shows nobody checked the number: -11.2 kcal/mol corresponds to about 6 nM at 298 K, and a low-picomolar Kd would require roughly -15 to -16 kcal/mol. Scores also correlate with ligand size and tend to reward heavy compounds, which is why ligand efficiency is used alongside them. Legitimately, a docking score is a coarse ranking and triage device: enrich a large library so that a tractable subset goes forward, filter out non-binders, and compare poses of the same ligand. It should not be reported as an affinity, used to rank chemically dissimilar compounds finely, or quoted to a precision the method does not support. Claims about affinity require orthogonal computation such as free energy perturbation or thermodynamic integration, and ultimately an experimental measurement by ITC, SPR or an enzymatic assay.

## LSB-012 — Docking validation by redocking

*Domain:* CADD / docking · *Difficulty:* medium · *Points:* 10

**Question**

Before screening a library against a kinase, you redock the co-crystallised ligand into its own structure and obtain a heavy-atom RMSD of 3.4 Angstrom from the crystallographic pose. What does this tell you, what RMSD threshold is conventional, and name three things you would check before trusting any screening result from this setup?

**Reference answer**

Redocking tests whether the protocol can reproduce a pose that is known to be correct. The conventional success threshold is an RMSD of 2.0 Angstrom or less on heavy atoms, sometimes 2.5; 3.4 is a failure, so the protocol as configured cannot recover a known binding mode and any ranking it produces for unknown ligands is unreliable. Note the diagnosis is about the protocol, not the compound. Two checks come before any of that, because each can turn a failure into a non-failure: that the RMSD was symmetry-corrected, since topologically equivalent atoms such as the two oxygens of a carboxylate or a flipped phenyl ring inflate an index-matched RMSD and an uncorrected 3.4 Angstrom is occasionally a corrected 1.8; and whether the near-native pose appears anywhere in the output ensemble rather than only at rank one, which separates a sampling failure, where the pose was never generated, from a scoring failure, where it was generated and ranked below a decoy. Things to check: whether the grid box is correctly centred on the binding site and large enough for the ligand but not so large that the search dilutes; receptor preparation, meaning added hydrogens, assigned protonation states at the working pH, correct His tautomers, resolved alternate conformations and sensible treatment of the crystallographic waters, especially any conserved bridging water in the kinase hinge region; ligand preparation, meaning correct protonation and tautomeric state, formal charges, stereochemistry and ring conformation; and search exhaustiveness and number of poses, since an under-sampled search can miss the correct minimum. Also worth confirming that the sidechains lining the pocket are not in an incompatible rotamer, that no metal or cofactor needed for binding has been stripped, and that the crystallographic pose itself is supported by its electron density. Cross-docking of several ligands and structures, plus a decoy-based enrichment test, gives a better measure of fitness than a single redocking run.

## LSB-013 — Protonation states in receptor preparation

*Domain:* CADD / docking · *Difficulty:* hard · *Points:* 10

**Question**

Your target's active site contains a histidine, an aspartate and a ligand bearing a carboxylic acid and a secondary amine. Explain why protonation states must be assigned before docking, what you would assign at pH 7.4, and how a wrong histidine tautomer changes the predicted pose.

**Reference answer**

Docking scores hydrogen bonds, electrostatics and desolvation from fixed atomic charges and explicit polar hydrogens; most docking programs do not titrate residues or ligands during the run, so whatever protonation state is written into the input is treated as the truth for the whole calculation. Getting it wrong changes the sign or presence of interactions and can invert a ranking. At pH 7.4 the reasonable starting assignments are: aspartate deprotonated and negatively charged, since its intrinsic pKa is near 3.9; the ligand carboxylic acid deprotonated, pKa typically 4 to 5; the ligand secondary amine protonated and positively charged, since aliphatic amine pKa values are typically 9 to 11; and histidine neutral, since its pKa is near 6 to 6.5, with a choice between the delta and epsilon tautomer. These are only starting points, because the local environment shifts pKa values substantially: a buried aspartate in a hydrophobic pocket or one paired with another carboxylate can be protonated, an amine buried next to a cation can be neutral, and a histidine coordinating a metal or sitting in a catalytic triad may be charged. The assignment should be made with a pKa predictor such as PROPKA or H++ and checked against the structural environment and any known catalytic mechanism. The histidine tautomer matters because the imidazole ring presents a hydrogen-bond donor at the protonated nitrogen and an acceptor at the unprotonated one. Swapping delta for epsilon swaps donor and acceptor across the ring, roughly 2 to 3 Angstrom apart, so a ligand group that should donate to the ring is asked to donate to a donor. The pose then flips or rotates to satisfy the misassigned pattern, or the correct pose is scored poorly and ranked below a decoy. If the histidine is instead modelled as doubly protonated it also gains a positive charge, which changes the electrostatics of the whole site.

## LSB-014 — Rigid receptor docking and induced fit

*Domain:* CADD / docking · *Difficulty:* medium · *Points:* 10

**Question**

A compound series shows good measured potency but docks poorly into your apo crystal structure, with clashes against a sidechain at the pocket entrance. Explain the limitation responsible and describe two approaches that address it, with their costs.

**Reference answer**

Standard docking keeps the receptor rigid and samples only ligand conformations, so it cannot represent induced fit, the sidechain and backbone rearrangement a ligand elicits on binding, nor conformational selection from an ensemble of pre-existing states. An apo structure in particular may have a pocket that is collapsed, differently shaped or occupied by a sidechain rotamer that no ligand-bound structure shows, so clashes against a single mobile sidechain are an artefact of the input conformation rather than evidence against the series. First approach, flexible sidechain docking: allow the specific offending residues to sample rotamers during docking, as AutoDock Vina's flexible residue mode or Glide's induced-fit workflow does. The cost is a combinatorial increase in search space, so more sampling and runtime are needed, scoring functions are less well calibrated when receptor strain is involved, and it is easy to over-fit by allowing enough flexibility that everything fits. Second approach, ensemble docking: dock against multiple receptor conformations, drawn from several crystal or cryo-EM structures, from NMR models, or from clustered snapshots of a molecular dynamics trajectory, then combine the per-conformation results. The cost is the simulation time and setup to generate a meaningful ensemble, the difficulty of combining scores across receptor states in a principled way, and a rising false-positive rate as more conformations give each ligand more chances to fit. A pragmatic third option is simply to use a holo structure with a ligand chemically similar to the series, since the pocket is then already in a relevant state. Whichever is chosen, local energy minimisation of the complex and inspection of the retained interactions are worthwhile before trusting the result.

## LSB-015 — Virtual screening enrichment metrics

*Domain:* CADD / docking · *Difficulty:* hard · *Points:* 10

**Question**

Two docking protocols are compared on a benchmark of 50 known actives among 5,000 decoys. Protocol A has ROC AUC 0.78 and 1 percent enrichment factor 2. Protocol B has ROC AUC 0.72 and 1 percent enrichment factor 18. Which would you take into a prospective screen, and what is the known weakness of decoy-based benchmarks such as DUD-E?

**Reference answer**

Take protocol B. ROC AUC measures ranking performance averaged over the whole list, giving equal weight to improvements deep in the ranking that nobody will ever test. A prospective screen only purchases or assays the top fraction, so early recognition is what matters. The 1 percent enrichment factor asks how many actives appear in the top 50 compounds relative to random: EF of 18 means about 18 times the random rate, roughly 9 of the 50 actives in that top 1 percent, whereas EF 2 means about 1. B therefore delivers a far more useful hit list despite the slightly lower AUC, which is why BEDROC or early-portion partial AUC is generally preferred to global AUC for screening. Weakness of decoy benchmarks: decoys in DUD-E are chosen to be physically similar to the actives, by molecular weight, logP, charge and so forth, but topologically dissimilar, and that construction leaves an exploitable signature. A method can separate actives from decoys using the property bias of the decoy set rather than any real understanding of the protein-ligand interaction, so good benchmark performance need not transfer. This has been shown concretely for machine-learning scoring functions, which can score actives well with the protein absent or scrambled, learning ligand-only features. Related problems are analogue bias, since actives are drawn from congeneric series so one lucky chemotype inflates the metrics, the assumption that unlabelled decoys are truly inactive, and benchmark target sets being unrepresentative of a new target class. Sensible practice is to supplement with property-matched or experimentally confirmed inactives, test the protein-free control, report early-recognition metrics with confidence intervals, and treat retrospective enrichment as weak evidence until confirmed prospectively.

## LSB-016 — Reading RMSD and RMSF

*Domain:* Molecular dynamics · *Difficulty:* medium · *Points:* 10

**Question**

A 100 ns protein-ligand simulation gives a backbone RMSD that rises for 15 ns and then fluctuates around 2.5 Angstrom, an RMSF with a 6 Angstrom peak over residues 112 to 120, and a radius of gyration that is flat throughout. Interpret each, and say whether the complex is stable.

**Reference answer**

The RMSD trace shows equilibration over the first 15 ns followed by a plateau: the structure settled into a basin about 2.5 Angstrom from the starting coordinates, which is an ordinary relaxation for a solvated globular protein and is not evidence of unfolding. Only the post-plateau portion should be used for analysis; the first 15 ns are discarded. The RMSF peak locates the fluctuation: residues 112 to 120 are mobile, which is typical of a surface loop or a terminus, and if that segment is remote from the binding site it is irrelevant to the complex, while if it forms a pocket lid it may represent functional gating. The flat radius of gyration says overall compactness is maintained, so there is no global unfolding or expansion. Together these indicate a stable, equilibrated complex with localised flexibility. Two cautions. Global backbone RMSD is a weak stability measure for a complex: what matters for the binding mode is the ligand RMSD after superposing on the protein, the persistence of specific contacts and hydrogen bonds, and whether the ligand stays in the pocket, none of which a protein RMSD plateau guarantees. And a 100 ns single trajectory is short; an apparent plateau can be one metastable basin, so replicate simulations with different initial velocities and a convergence check are needed before calling the result stable.

## LSB-017 — Equilibration protocol

*Domain:* Molecular dynamics · *Difficulty:* medium · *Points:* 10

**Question**

Describe the standard preparation sequence for a solvated protein-ligand MD simulation in GROMACS, from the built system to the production run, and explain why position restraints are applied during equilibration and why NVT precedes NPT.

**Reference answer**

The usual sequence is: build the system with the chosen force field and a ligand topology from a parameterisation tool, solvate in a periodic box with an appropriate water model, add counter-ions to neutralise and set the ionic strength, run energy minimisation by steepest descent to remove steric clashes and bad contacts, equilibrate in the NVT ensemble with position restraints on heavy atoms to bring the system to the target temperature, equilibrate in the NPT ensemble with restraints to settle the density and box volume, release the restraints, and then run unrestrained production dynamics with coordinate output for analysis. Position restraints hold the solute near its starting coordinates, usually with a harmonic force on heavy atoms, while the solvent reorganises around it. Freshly solvated water is placed on a lattice or from a pre-equilibrated box and is not yet structured around the solute; without restraints the resulting forces, plus the heating itself, can distort the protein or expel the ligand before the environment has relaxed. Restraining the solute lets the water and ions equilibrate first and preserves the experimental starting structure. NVT comes first because temperature equilibration at fixed volume is the better-behaved step: it brings the system to the target temperature with the thermostat alone, without the volume fluctuations a barostat introduces. Pressure and density are meaningful to equilibrate only once the temperature is correct, since pressure in a molecular system depends on the kinetic contribution of particle velocities as well as the virial. Running a barostat on a cold or hot system therefore produces a badly wrong box volume and can cause large, slowly relaxing density errors or box collapse. Doing NVT then NPT separates the two relaxations and makes each easier to verify, by checking that temperature has converged and then that density has reached a plausible value near 1,000 kg per cubic metre.

## LSB-018 — MM-PBSA and MM-GBSA limitations

*Domain:* Molecular dynamics · *Difficulty:* hard · *Points:* 10

**Question**

MM-GBSA on single trajectories gives binding energies of -62, -58 and -55 kcal/mol for three analogues whose measured IC50 values are 40 nM, 180 nM and 1.2 microM. Comment on both the magnitude of the numbers and their use for ranking.

**Reference answer**

The magnitudes are not physically interpretable as binding free energies. Measured IC50 values in the 40 nM to 1.2 microM range correspond, under the usual assumptions, to free energies of roughly -10 to -8 kcal/mol, so values near -60 are off by a factor of six. The standard single-trajectory MM-GBSA protocol omits the solute configurational entropy term, the loss of translational, rotational and conformational entropy on binding, which is a large positive contribution to the free energy. It also uses an implicit generalised Born solvation model that treats desolvation approximately, neglects explicit bridging waters, and depends strongly on the choice of internal dielectric constant; and in the single-trajectory approximation the intramolecular energy of the receptor and ligand largely cancels by construction, so the result is an interaction enthalpy with a solvation correction, not a free energy. Adding a normal-mode or quasi-harmonic entropy estimate shifts the magnitude but carries large errors of its own. For ranking, the method is more defensible but still limited. MM-GBSA is best suited to a congeneric series bound in the same mode, where systematic errors partially cancel, and the ordering here does track the assay: -62, -58, -55 matches 40 nM, 180 nM, 1.2 microM. Two cautions temper that. The spread in measured affinity is about 2 kcal/mol across the series while the computed spread is 7 kcal/mol, so the method is exaggerating the differences rather than reproducing them. And a 3 to 4 kcal/mol gap between neighbouring analogues is within the method's own uncertainty, so the ranking needs error bars from block averaging over the trajectory, ideally from independent replicates, before any pair ordering is claimed. The sound use is to triage a congeneric set, validated retrospectively against known compounds, and to reserve claims about individual affinity differences for alchemical free energy methods such as FEP or TI, or for experiment. An IC50 is also not a Kd: it depends on substrate concentration and assay conditions, so Cheng-Prusoff correction or direct binding data is needed before comparing to a computed binding energy at all.

## LSB-019 — Lipinski rule of five

*Domain:* ADMET · *Difficulty:* medium · *Points:* 10

**Question**

A hit has molecular weight 612, cLogP 6.2, 3 hydrogen-bond donors and 7 acceptors. Assess it against Lipinski's rule of five, state what the rule does and does not predict, and name two drug classes that violate it and still work.

**Reference answer**

Two violations: molecular weight above 500 at 612, and cLogP above 5 at 6.2. Donors at 3 and acceptors at 7 are within the limits of 5 and 10. Two violations mean poor oral absorption is likely under the rule's own criterion, which flags compounds with two or more violations. The rule describes properties associated with acceptable oral bioavailability in a historical set of orally administered drugs. It does not predict potency, selectivity, toxicity or whether a compound binds at all, and it is not a pass or fail criterion for a chemical series. It applies to passive transcellular absorption and says nothing about compounds that are actively transported, nor about non-oral routes, so a high-molecular-weight compound for intravenous or inhaled use is not penalised by it. The practical concerns behind the two violations are real, though: cLogP 6.2 implies poor aqueous solubility, high plasma protein binding, a risk of promiscuous binding and hERG liability, and often rapid metabolic clearance, while high molecular weight tends to correlate with poor permeability and solubility. Many structural classes violate it and remain effective: macrolide antibiotics such as erythromycin and azithromycin, which are large and orally active partly through transporter involvement; cyclic peptides such as ciclosporin, orally absorbed despite far exceeding the limits because intramolecular hydrogen bonding masks polarity; and taxanes, vancomycin and most monoclonal antibodies and other biologics, which are not orally dosed at all. The sensible reading is that two violations are a flag to monitor solubility and permeability experimentally, often alongside ligand efficiency and lipophilic ligand efficiency, rather than grounds to discard the hit.

## LSB-020 — Overfitting and model validation

*Domain:* QSAR · *Difficulty:* hard · *Points:* 10

**Question**

A QSAR model built on 42 compounds with 60 descriptors reports training R-squared of 0.95 and leave-one-out Q-squared of 0.31. The authors conclude the model is predictive. Diagnose the problem, and name three validation steps that should have been done.

**Reference answer**

The gap between an R-squared of 0.95 and a Q-squared of 0.31 is the signature of overfitting. The training fit measures how well the model reproduces data it has already seen, while leave-one-out cross-validation measures prediction on held-out compounds, and 0.31 indicates the model predicts poorly. With 60 descriptors for 42 compounds there are more variables than observations, so the model has enough freedom to fit noise exactly; a ratio of at least five compounds per descriptor is a common minimum. The conclusion is unsupported, and the model should not be used for prediction. Validation steps that were missing. First, an external test set: a genuine hold-out of compounds never used in model building or descriptor selection, with the predictive R-squared reported on it, since leave-one-out alone is optimistically biased and is a weak test for small sets. Second, y-randomisation, also called y-scrambling: refit the model many times with the activity values permuted, and confirm the resulting R-squared and Q-squared values are far lower than the real model's; if scrambled data fit comparably well, the apparent relationship is chance correlation. Third, definition of the applicability domain, for instance by leverage and a Williams plot or by descriptor-space distance, so predictions are only made for compounds that resemble the training set, with outliers flagged. Further legitimate steps: descriptor reduction before fitting, by removing correlated and low-variance descriptors, with selection performed inside the cross-validation loop rather than on the full dataset, since selecting descriptors first leaks information and inflates Q-squared; repeated k-fold or nested cross-validation rather than leave-one-out; and checking for activity cliffs and duplicate or near-duplicate structures across the split. Reporting the error in the activity assay matters too, since no model can predict more precisely than the data it is trained on.

## LSB-021 — Epitope prediction and vaccine design

*Domain:* Immunoinformatics · *Difficulty:* hard · *Points:* 10

**Question**

A manuscript reports an in silico multi-epitope vaccine built from the top-scoring predicted MHC class I binders for a pathogen proteome, and concludes the construct 'will elicit protective immunity'. Name the filters and analyses that should sit between binder prediction and that claim, and state what in silico work can and cannot establish.

**Reference answer**

Between prediction and any immunogenicity claim the following belong. Binding prediction is restricted by allele, so predicted binders must be assessed across a panel of HLA alleles and population coverage computed for the target geography, since an epitope binding only HLA-A*02:01 serves a minority of patients. Predicted MHC binding is also not the same as presentation or immunogenicity: the peptide must be produced by proteasomal cleavage, transported by TAP, presented stably, and recognised by an available T-cell receptor repertoire, so proteasome and TAP prediction and an immunogenicity score add information, and T-cell epitope prediction remains substantially less accurate than MHC binding prediction. The construct needs class II epitopes and B-cell epitopes too if antibody and helper responses are intended, since class I binders alone address only cytotoxic responses. Each candidate should be screened for homology to the human proteome, to avoid autoimmunity and because self-similar peptides are subject to central tolerance, and for allergenicity and toxicity. The assembled construct then needs its own checks: linker choice, an adjuvant or TLR-agonist component if claimed, predicted solubility and expression feasibility, physicochemical properties, structural modelling and refinement, docking with the relevant receptor such as TLR4 followed by molecular dynamics to test complex stability, and in silico cloning with codon optimisation for the expression host. Conservation of the chosen epitopes across pathogen strains matters for coverage and escape. What in silico work establishes is a prioritised, defensible set of candidate epitopes and a rationally assembled construct, with the hypotheses it rests on made explicit. It cannot establish immunogenicity or protection. Those require expression and purification, binding and T-cell assays such as ELISpot or tetramer staining, animal immunisation with challenge, and ultimately clinical work. The claim should therefore read that the construct is a candidate warranting experimental evaluation, and the model limitations, particularly training-set bias in the predictors toward well-studied alleles, should be stated.

## LSB-022 — Judging a crystal structure before using it

*Domain:* Structural biology · *Difficulty:* medium · *Points:* 10

**Question**

You are choosing between two PDB entries of the same target: one at 1.8 Angstrom resolution with R-free 0.21, one at 3.2 Angstrom with R-free 0.32. Beyond resolution, name four things you would check before docking into either, and explain what a large gap between R and R-free would indicate.

**Reference answer**

Checks beyond the resolution number. First, whether the binding site is actually resolved: residues and loops lining the pocket are often disordered and simply absent from the coordinate file, and a missing loop over the site makes the structure unusable without modelling. Second, the local electron density and B-factors for the pocket residues and any bound ligand, since a structure can be good overall while the region you care about is poorly ordered; the validation report and, where available, real-space correlation or a density check for the ligand are the right evidence, because ligands have been modelled into weak density. Third, what is in the structure: the ligand or inhibitor bound, since a holo structure with a chemically similar ligand gives a pocket in a relevant conformation, plus metals, cofactors and conserved structural waters, and conversely crystallisation additives such as glycerol, DMSO or buffer ions sitting in the site. Fourth, construct and crystal artefacts: mutations or truncations relative to the wild-type sequence, affinity tags, alternate conformations, and whether a crystal-packing contact is distorting the pocket or the biological assembly differs from the asymmetric unit. Also worth checking are Ramachandran and clash statistics from the validation report, the pH and conditions of crystallisation relative to the working pH, and the deposition date and refinement software. A large gap between R and R-free indicates overfitting of the model to the data: R-free is computed on a cross-validation set of reflections excluded from refinement, so when R is low but R-free much higher, the model has been refined to reproduce the working reflections without genuinely explaining the data, typically through too many parameters for the resolution, overmodelled waters or alternate conformations, or wrongly placed atoms. A gap of a few per cent is normal and widens at lower resolution. On the figures given, the 1.8 Angstrom entry with R-free 0.21 is the better starting point, but only if its pocket is complete and relevant; a 3.2 Angstrom structure with R-free 0.32 has sidechain positions too uncertain for reliable docking.

## LSB-023 — Choosing a test for categorical data

*Domain:* Biostatistics · *Difficulty:* easy · *Points:* 10

**Question**

In a trial of 46 patients, 22 of the 23 on the new treatment responded and 17 of the 23 controls responded, so two of the four expected counts are 3.5. A colleague runs a chi-square test, obtains p = 0.040, and reports the treatment as significantly better. Is the test appropriate, what would you use instead, and what does the p-value mean?

**Reference answer**

The chi-square test is not appropriate here. It relies on a large-sample approximation to the chi-square distribution, and the usual requirement is that all expected counts are at least 5, or at minimum that no more than 20 per cent of cells fall below 5 with none below 1. Two of the four expected counts are 3.5, so half the cells violate the rule and the approximation is unreliable; with small expected counts the uncorrected test is anti-conservative and overstates significance. Use Fisher's exact test, which computes the probability of the observed table and more extreme ones directly from the hypergeometric distribution and needs no large-sample approximation. Here that matters for the conclusion, not just the method: Fisher's exact test on this table gives a two-sided p of about 0.096, so the result the colleague called significant is not significant at the 5 per cent level, and the reported finding does not survive the correct test. Yates's continuity correction is sometimes applied instead but is widely considered over-conservative, and with modern software the exact test, or Boschloo's or Barnard's test for more power, is the better choice. The p-value, interpreted correctly, is the probability of observing data at least as extreme as these if the null hypothesis of no association between treatment and response were true. It is not the probability that the null hypothesis is true, nor the probability that the treatment works, and it says nothing about effect size. With 46 patients and one cell containing a single observation the study is small, so an effect size with a confidence interval should be reported alongside any p-value: the odds ratio is about 7.8, or 5.6 with the Haldane correction for the sparse cell, and its 95 per cent interval runs from below 1 to the high thirties, which says plainly how little the data pin down.

## LSB-024 — Interpreting survival analysis output

*Domain:* Biostatistics · *Difficulty:* medium · *Points:* 10

**Question**

A Cox model reports a hazard ratio of 0.62 with 95 percent confidence interval 0.41 to 0.94 for a treatment, and the Kaplan-Meier curves cross at 18 months. Interpret the hazard ratio, say what the crossing curves imply, and name the assumption at stake and how to test it.

**Reference answer**

A hazard ratio of 0.62 means the instantaneous rate of the event in the treated group is estimated at 0.62 times that in the control group at any given time, a 38 per cent lower hazard, averaged over follow-up. The confidence interval of 0.41 to 0.94 excludes 1, so the effect is statistically significant at the 5 per cent level, though the interval is wide and compatible with anything from a substantial 59 per cent reduction to a marginal 6 per cent reduction. A hazard ratio is not a risk ratio and not a statement about median survival or about how long anyone lives; it concerns the rate of events among those still at risk. Curves that cross at 18 months are direct evidence against the proportional hazards assumption, which the Cox model requires: that the ratio of hazards between groups is constant over time. Crossing means the direction of the treatment effect reverses, for instance an early benefit followed by a later disadvantage, so a single averaged hazard ratio conceals rather than summarises the effect and the reported 0.62 is misleading. Formal checks: inspect scaled Schoenfeld residuals against time and test for a non-zero slope, the Grambsch-Therneau test; look at log-minus-log survival plots, which should be roughly parallel; and add a treatment-by-time interaction term and test its significance. If proportionality fails, options include stratifying on the offending covariate, fitting time-varying coefficients or piecewise models over separate intervals, switching to an accelerated failure time model, or reporting restricted mean survival time, which remains interpretable when hazards are not proportional, along with landmark analyses before and after the crossing point. The crossing should also prompt a check that it is not an artefact of sparse data and heavy censoring in the tail, where Kaplan-Meier estimates are unstable.

## LSB-025 — Debugging a bioinformatics calculation

*Domain:* Scientific computing · *Difficulty:* medium · *Points:* 10

**Question**

A script computes GC content as gc = (seq.count('G') + seq.count('C')) / len(seq) and reports values that disagree with a reference tool. The FASTA input contains lowercase soft-masked regions, ambiguity codes such as N and R, and the sequence string retains trailing newlines. Identify each defect and give the corrected calculation.

**Reference answer**

Three defects. First, case: str.count is case-sensitive, so soft-masked lowercase g and c are not counted while remaining in the denominator, biasing GC content downward in repeat-rich sequence. Fix by upper-casing the sequence once before counting. Second, the denominator: len(seq) includes N and other ambiguity codes, which are neither G/C nor confidently A/T, so stretches of N dilute the value. The conventional definition counts GC against the number of unambiguous bases, A, C, G and T, so N and other IUPAC codes should be excluded from the denominator; the count of ambiguous bases should be reported alongside, since a window that is mostly N gives a meaningless GC figure however it is computed. Note that S means G or C and W means A or T, so a strict treatment can count S toward GC, while R, Y, K, M, B, D, H and V are ambiguous between the two classes and are excluded. Third, whitespace: trailing newlines and any internal line breaks or spaces are counted in len, inflating the denominator; this is the usual symptom of reading FASTA line by line without stripping, and is best avoided by using a parser such as Biopython's SeqIO rather than hand-rolled reading. A corrected version: clean = ''.join(seq.split()).upper(); then unambiguous = sum(clean.count(b) for b in 'ACGT'); gc = (clean.count('G') + clean.count('C')) / unambiguous if unambiguous else float('nan'). The guard matters because an all-N window would otherwise raise ZeroDivisionError, and returning NaN rather than zero avoids a false low-GC data point. It is also worth asserting that no unexpected characters remain, so that a corrupt file fails loudly rather than producing a quietly wrong number.

