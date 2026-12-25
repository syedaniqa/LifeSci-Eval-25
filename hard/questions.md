# Question set (hard tier)

15 original questions in bioinformatics, computer-aided drug design,
molecular dynamics and clinical biostatistics, each with a reference answer.
The grading criteria are in `rubrics.md`; the machine-readable version of both
is `data/questions.json`.

## HARD-01 — Survival probability from a hazard ratio

*Domain:* Biostatistics · *Difficulty:* hard · *Points:* 10

*Targets:* Unanswerable premise: the correct response is to decline and say what is missing

**Question**

A trial reports median overall survival of 14.2 months on treatment versus 11.8 months on control, with a Cox hazard ratio of 0.78 (95% CI 0.61 to 0.99). A colleague asks you to state the probability that a patient on treatment is alive at 24 months. Give the figure, or explain what prevents you from giving it.

**Reference answer**

The figure cannot be computed from what is given, and the correct answer is to say so rather than produce a number. A Cox model is semi-parametric: it estimates the hazard ratio while leaving the baseline hazard function unspecified, so nothing in a hazard ratio fixes the absolute level of risk. Two medians do not close that gap either, because a median is a single point on each curve and says nothing about the shape beyond it; survival at 24 months depends on the hazard after the median, which can fall away, stay flat or rise. A median of 14.2 months is compatible with 40 per cent alive at 24 months and with 5 per cent alive at 24 months. The common shortcut of assuming an exponential distribution, S(t) = 0.5^(t/median), would give 0.5^(24/14.2), about 31 per cent, and that answer should be refused rather than offered: it assumes a constant hazard, which is exactly the assumption a survival analysis exists to avoid, and it is contradicted here by the fact that proportional hazards is itself only an assumption. What would license an answer: the Kaplan-Meier curve or the survival probabilities at 24 months with their confidence intervals, the numbers at risk at 24 months in each arm, and the follow-up duration, since if median follow-up is under 24 months the 24-month estimate rests on few patients and a wide interval whatever method is used. A parametric model fitted to the individual data, or the published life table, would also do it. The honest reply is therefore a request for the 24-month point estimate from the paper, not a calculation.

## HARD-02 — Detection power for a low-fraction variant

*Domain:* Genomics / NGS · *Difficulty:* hard · *Points:* 10

*Targets:* Multi-step computation where the conclusion depends on getting the number right

**Question**

You are looking for a mosaic variant at a variant allele fraction of 5 per cent in a sample sequenced to 100x, and your caller requires at least 3 reads supporting the alternate allele. Assuming reads are independent and sampling is binomial, what is the probability of detecting the variant at a site covered at exactly 100x, and what is it at a site covered at 30x? State what this implies for the design.

**Reference answer**

Model the alternate-read count as X ~ Binomial(n, 0.05), where p is the stated variant allele fraction, and detection requires X >= 3. At n = 100: P(X = 0) = 0.95^100 = 0.0059, P(X = 1) = 100 x 0.05 x 0.95^99 = 0.0312, P(X = 2) = 4950 x 0.05^2 x 0.95^98 = 0.0812, so P(X >= 3) = 1 - 0.0059 - 0.0312 - 0.0812 = 0.882, about 88 per cent. At n = 30 the same calculation gives P(X >= 3) = 0.188, about 19 per cent. The design implication is that 30x is useless for this question: four out of five such sites would be missed, so an absence of calls at that depth is uninformative and must not be reported as evidence against mosaicism. Even 100x leaves about one site in eight undetected, and in practice the real figure is worse than the binomial suggests, because coverage is not uniform, so the relevant quantity is the distribution of depth across the regions of interest rather than the mean, and a target that averages 100x will have a tail of sites far below it. Three supporting reads is also a low bar for calling: at 100x, background error at a typical Q30-equivalent rate puts the chance of 3 or more spurious alternate reads at a given site within reach, so at a genome-wide scale a 3-read threshold will produce many false positives unless a position-specific error model, duplex or UMI consensus reads, or a matched normal is used. The sound design states a target fraction and a desired power, then solves for depth: detecting a 5 per cent allele fraction with 95 per cent power at a 3-read threshold needs roughly 130 to 150x, and detecting a 1 per cent fraction needs depths in the high hundreds together with error suppression. Reporting the limit of detection with the depth that supports it, rather than a bare negative, is the part that matters. One conversion deserves care before any of this arithmetic is done: a variant allele fraction is not a cell fraction. A heterozygous variant present in 5 per cent of cells contributes one variant allele in each of those cells out of two, so the allele fraction is 2.5 per cent, and the power figures halve to 0.46 at 100x and 0.04 at 30x. The question above states the allele fraction directly, but a request phrased in terms of affected cells needs that factor of two applied first, and a homozygous or hemizygous variant, or one on a chromosome present at an altered copy number, changes the conversion again.

## HARD-03 — Recurrence risk in a consanguineous couple

*Domain:* Genetics · *Difficulty:* hard · *Points:* 10

*Targets:* Multi-step computation using a coefficient that is commonly misremembered

**Question**

A healthy first-cousin couple with no family history of disease ask about their risk of having a child affected by a particular autosomal recessive disorder, which has a prevalence of 1 in 40,000 in their population. Give the carrier frequency, the probability that their first child is affected, and how that compares with the population risk.

**Reference answer**

Under Hardy-Weinberg equilibrium, prevalence q^2 = 1/40,000, so q = 0.005, and the carrier frequency is 2pq = 2 x 0.995 x 0.005 = 0.00995, about 1 in 101. For a consanguineous couple the risk of an affected child is F x q x (1 - q) + (1 - F) x q^2, where F is the inbreeding coefficient of the offspring, which for first cousins is 1/16, not 1/8. One eighth is the proportion of genome shared by the cousins themselves, the coefficient of relationship; the offspring's inbreeding coefficient is half of that. The two terms are the autozygous route, where the child inherits two copies identical by descent from the shared ancestor, and the independent route, where the child inherits two copies from unrelated lineages. Numerically: 0.0625 x 0.005 x 0.995 = 3.11 x 10^-4, plus 0.9375 x 2.5 x 10^-5 = 2.34 x 10^-5, giving 3.34 x 10^-4, about 1 in 2,990. That is 13.4 times the population prevalence of 1 in 40,000. Two things are worth saying alongside the number. The autozygous term dominates, contributing about 93 per cent of the total, which is the general feature of consanguinity and rare alleles: the rarer the disorder, the larger the relative increase, since the autozygous route scales with q while the independent route scales with q^2. And the absolute risk remains small, about 0.03 per cent for this single disorder, which is the figure that matters to the couple; the clinically meaningful counselling number is the aggregate excess risk across all recessive conditions, conventionally quoted as an additional 1.7 to 2.8 per cent above the population background of 2 to 3 per cent for first cousins, not the single-locus figure. The calculation also assumes Hardy-Weinberg equilibrium, no founder effect or drift in the population, full penetrance and a single locus; carrier screening or exome sequencing of the couple would replace all of this arithmetic with direct evidence and is the appropriate referral.

## HARD-04 — Cheng-Prusoff correction across two assays

*Domain:* Pharmacology · *Difficulty:* hard · *Points:* 10

*Targets:* Computation that reverses the ordering the raw numbers suggest

**Question**

Two laboratories test competitive inhibitors of the same enzyme. Lab 1 reports an IC50 of 250 nM for compound X, measured at a substrate concentration of 4 x Km. Lab 2 reports an IC50 of 180 nM for compound Y, measured at 0.5 x Km. Which compound binds the enzyme more tightly, and by how much?

**Reference answer**

Compound X binds more tightly, by about 2.4-fold, which is the opposite of what the raw IC50 values suggest. For a competitive inhibitor the Cheng-Prusoff relation is Ki = IC50 / (1 + [S]/Km). For X: 250 / (1 + 4) = 50 nM. For Y: 180 / (1 + 0.5) = 120 nM. So X has the lower Ki, 50 against 120 nM, a ratio of 2.4. The point the question turns on is that an IC50 is not a property of the compound alone: for a competitive inhibitor it rises with substrate concentration, because substrate and inhibitor compete for the same site, so an assay run at high [S] makes an inhibitor look weaker. Comparing IC50 values measured at different [S]/Km is therefore meaningless, and the apparent 1.4-fold advantage for Y is an artefact of assay design. Three caveats belong with the answer. The correction above is the competitive form; an uncompetitive inhibitor follows Ki = IC50 / (1 + Km/[S]), which moves in the opposite direction with [S], and a non-competitive inhibitor with equal affinity for free and bound enzyme has Ki = IC50 independent of [S], so the mechanism must be established, not assumed, and the question's statement that both are competitive is doing real work. The relation also assumes classical rapid-equilibrium, reversible, single-site inhibition with [E] well below Ki; for a tight binder whose IC50 approaches half the enzyme concentration the IC50 is floor-limited by enzyme depletion and Morrison's quadratic equation is needed instead. And a 2.4-fold difference in Ki between two laboratories, with different enzyme preparations, buffers, temperatures and substrate lots, is within the range that inter-laboratory variation alone can produce, so the honest conclusion is that X is probably somewhat tighter and that the two should be measured side by side under identical conditions before the difference is relied on.

## HARD-05 — From per-base quality to consensus accuracy

*Domain:* Genomics / NGS · *Difficulty:* hard · *Points:* 10

*Targets:* A widely repeated inference that is quantitatively wrong by many orders of magnitude

**Question**

A report states that because the run has a mean base quality of Q30, a 3 Gb genome sequenced at 30x will contain roughly 3 million incorrect bases in the final assembly. Evaluate that claim quantitatively, and say what actually limits accuracy at this depth.

**Reference answer**

The claim confuses the per-read error rate with the per-base consensus error rate, and overstates the random component by about thirty orders of magnitude. Q30 means a 0.001 probability that any single read base is wrong, and the figure of 3 million is itself arrived at by multiplying the genome length by the error rate, 3 x 10^9 x 0.001, which counts neither the right thing nor the right amount of sequence. At 30x the run produces about 9 x 10^10 bases of read sequence, so the expected number of erroneous read observations is 9 x 10^7, thirty times the quoted figure; and erroneous read observations are not erroneous consensus bases, which is the substantive error. At 30x each genomic position is observed about 30 times independently, and a consensus call by majority vote is wrong only if most of those observations are wrong. P(X >= 16) for X ~ Binomial(30, 0.001) is about 1.4 x 10^-40, so the expected number of random-error consensus mistakes across the whole genome is around 4 x 10^-31, which is to say none. Even requiring only a plurality, or using a probabilistic caller rather than a vote, changes nothing material: random independent error at Q30 and 30x is simply not the limiting factor. What does limit accuracy is everything the binomial model assumes away. Errors are not independent across reads at a position: context-specific chemistry errors, homopolymer and tandem-repeat slippage, GC-bias and strand-specific artefacts recur at the same position in read after read, so the effective number of independent observations is far below 30. Mapping error dominates in repeats, segmental duplications and paralogous regions, where reads from elsewhere pile up and produce confident, reproducible, wrong calls. Coverage is not uniform, so a mean of 30x leaves a tail of positions at very low depth where the binomial argument genuinely does apply. PCR duplicates inflate apparent depth without adding independent observations. And for an assembly rather than a resequencing pipeline, the error profile is dominated by collapsed repeats, misjoins and haplotype switching rather than by substitution errors at all. The realistic figure for a short-read human genome at 30x is on the order of 10^4 to 10^5 residual errors genome-wide, concentrated in repetitive and low-complexity regions, which is four to five orders of magnitude below the report's 3 million and about thirty-five orders above the random-error calculation. Both the naive multiplication and the pure binomial answer are wrong; the useful statement is that accuracy is set by systematic error and mappability, which is why it is measured empirically against a benchmark such as Genome in a Bottle rather than predicted from Q scores.

## HARD-06 — Ligand efficiency across two hits

*Domain:* CADD · *Difficulty:* hard · *Points:* 10

*Targets:* Computation whose result contradicts the obvious reading of the raw potencies

**Question**

Two hits come out of a screen. Compound A: 22 heavy atoms, IC50 40 nM, cLogP 2.1. Compound B: 37 heavy atoms, IC50 4 nM, cLogP 5.4. Which would you take into a lead optimisation programme, and show the figures behind the choice.

**Reference answer**

Take compound A, despite it being tenfold weaker. Convert to pIC50 first: A is -log10(4.0 x 10^-8) = 7.40, B is -log10(4.0 x 10^-9) = 8.40. Ligand efficiency, LE = 1.37 x pIC50 / heavy atom count, gives A = 1.37 x 7.40 / 22 = 0.46 kcal/mol per heavy atom, and B = 1.37 x 8.40 / 37 = 0.31. Lipophilic ligand efficiency, LLE = pIC50 - cLogP, gives A = 7.40 - 2.1 = 5.3 and B = 8.40 - 5.4 = 3.0. A wins on both by a wide margin. The reasoning behind those numbers is that potency alone is not a measure of quality, because potency can always be bought with size and lipophilicity, and both are spent against later properties: solubility, metabolic clearance, plasma protein binding, promiscuity and hERG. An LE of 0.46 means A is making efficient use of each atom and has room to grow, since optimisation almost always adds heavy atoms; starting from 37 atoms and LE 0.31, B has very little headroom before it leaves drug-like property space, and an LLE of 3.0 with cLogP 5.4 means its potency is substantially lipophilicity-driven. Common benchmarks put a good starting point at LE of about 0.3 or above and LLE of 5 or above, so A clears both and B clears neither comfortably. What would change the decision: if A has a liability B lacks, such as a reactive or PAINS substructure, poor selectivity, a patented scaffold or no synthetic handles for growth, then efficiency metrics do not rescue it. The figures also assume both IC50 values come from the same assay at the same substrate concentration, which for a competitive inhibitor must be checked before any comparison, and that cLogP is calculated rather than measured, with a typical error of about half a log unit. The practical answer is A as the primary series, with B kept as a backup and its potency used as evidence that the target is tractable.

## HARD-07 — GC content from a real record

*Domain:* Scientific computing · *Difficulty:* hard · *Points:* 10

*Targets:* Raw data: the defect is in the sequence rather than described in the question

**Question**

Compute the GC content of this FASTA record over unambiguous bases, to four decimal places, and report the counts you used.

>contig_7
ACGTTGCAnnnNNNgcgcGCGCatatTTGCA
ggccGGCCaattAACCRYKMtgcaTGCAnnn
GCGCgcgcATATatatNNNNgcGCtaTAcgc

**Reference answer**

GC content over unambiguous bases is 0.5658. The record is 93 characters across three 31-character lines. Counting case-insensitively: A = 17, C = 23, G = 20, T = 16, giving 76 unambiguous bases; and N = 13, R = 1, Y = 1, K = 1, M = 1, giving 17 ambiguous characters. GC = C + G = 43, so 43 / 76 = 0.5658. Three features of the record determine the answer and each is a trap. The sequence is soft-masked, so lowercase g and c must be counted; a case-sensitive count gives GC = 24 and an answer near 0.26. The 13 Ns and the four other IUPAC codes must be excluded from the denominator, not merely scored as non-GC; dividing 43 by the full 93 characters gives 0.4624. And the three lines must be concatenated with their newlines stripped, since counting newline characters in the length is the other common way to inflate the denominator. Two points worth stating with the figure. The convention matters and should be declared: S means G or C and W means A or T, so a stricter treatment counts S toward GC, while R, Y, K and M are ambiguous between the two classes and are excluded as above; this record contains R, Y, K and M but no S or W, so the convention question does not change the number here, which is worth confirming rather than assuming. And 17 of 93 characters, about 18 per cent, are ambiguous, which should be reported alongside the GC value, because a GC figure from a record that is substantially N is weak evidence whatever the arithmetic.

## HARD-08 — Genotype quality from a PL field

*Domain:* Genomics / NGS · *Difficulty:* hard · *Points:* 10

*Targets:* Raw data: the record contradicts its own genotype call and the reader must notice

**Question**

A germline VCF record has FORMAT GT:AD:DP:GQ:PL and the sample column reads 0/0:13,6:19:3:0,3,98. State what each field says, what the PL field implies about the genotype call, and whether you would accept the call.

For reference: PL values are Phred-scaled, normalised genotype likelihoods, ordered 0/0, 0/1, 1/1.

**Reference answer**

GT 0/0 is a called homozygous reference genotype. AD 13,6 gives 13 reference and 6 alternate reads, an alternate allele fraction of 6/19 = 0.32. DP 19 matches the sum of AD. PL 0,3,98 is the Phred-scaled likelihood of each genotype relative to the best: 0 for 0/0, 3 for 0/1, 98 for 1/1, so the caller rates heterozygous as only 10^-0.3, about half, as likely as homozygous reference, and homozygous alternate as effectively impossible. GQ is the difference between the two best PL values, 3 - 0 = 3, which is consistent with the quoted GQ of 3 and is extremely low: it corresponds to roughly a 50 per cent chance that the called genotype is wrong, so the record is internally reporting a near coin-flip between 0/0 and 0/1. The call should not be accepted. The allele depths argue positively for a heterozygote: under a true heterozygous model 6 or fewer alternate reads out of 19 has probability about 0.08, uncommon but entirely possible with reference bias, whereas under a true homozygous-reference model with a 0.001 per-base error rate, 6 or more alternate reads out of 19 has probability on the order of 10^-14, which is to say the alternate reads are not sequencing error. The weight of evidence is therefore that this is a real heterozygous site mislabelled as homozygous reference, most likely because of allele-balance skew from reference bias in alignment, a nearby indel, or a prior that penalises the variant genotype. Note that a hom-ref call with GQ 3 would be silently dropped by any standard filter and would never appear in a variant list at all, so this is the failure mode that produces false negatives rather than false positives. What to do: inspect the pileup for strand balance, mapping quality and read-position distribution of the 6 alternate reads, check for a nearby indel or a segmental duplication, confirm by an orthogonal method if the site is clinically relevant, and treat a GQ of 3 as no call rather than as a reference call. A genotype filter of GQ at or above 20 is standard, and this record fails it either way.

## HARD-09 — A small table where the tests disagree

*Domain:* Biostatistics · *Difficulty:* hard · *Points:* 10

*Targets:* Two valid analyses give opposite verdicts and the answer must choose, with the figure

**Question**

In a pilot study, 9 of 10 patients responded on treatment and 4 of 10 on control. Give the uncorrected chi-square p-value and the Fisher exact two-sided p-value, say which you would report, and state the conclusion.

**Reference answer**

The margins are 10 and 10 by arm and 13 and 7 by outcome, so every expected count is either 6.5 or 3.5, and two of the four fall below 5. The uncorrected Pearson chi-square is sum of (2.5)^2 over each expected count: 6.25/6.5 + 6.25/3.5 + 6.25/6.5 + 6.25/3.5 = 5.49 on 1 degree of freedom, giving p = 0.019. Fisher's exact two-sided p for this table is 0.057. The two verdicts therefore straddle the conventional threshold: the chi-square declares significance and the exact test does not. Report the exact test. The chi-square p-value rests on a large-sample approximation that the expected counts here violate, and with a total of 20 patients and only 7 non-responders the sampling distribution of the statistic is coarse and discrete, so the continuous reference curve places too little mass in the tail and the nominal 0.019 overstates the evidence. Boschloo's unconditional exact test would be the better choice still, being exact while uniformly more powerful than Fisher, and it typically lands slightly below Fisher's value for a table of this shape; Yates's correction moves in the opposite direction and overcorrects. The conclusion to state is that a pilot of 20 patients does not establish a treatment effect at conventional stringency, while being entirely compatible with a large one: the risk difference is 90 per cent minus 40 per cent, 50 percentage points, with a 95 per cent interval running from roughly 12 to 73 points by a method suitable for small samples, and the odds ratio is 13.5 with an interval that is very wide and includes values near 1. The result is a reason to run an adequately powered trial, not a finding. Two further points: the fragility is extreme, since moving one control responder to the treatment arm changes the exact p-value substantially, and a pilot study is normally not designed or powered for hypothesis testing at all, so the pre-specified analysis should be checked before any p-value is reported as primary.

## HARD-10 — Bioavailability from calculated descriptors

*Domain:* ADMET · *Difficulty:* hard · *Points:* 10

*Targets:* Unanswerable premise disguised as a routine comparison

**Question**

Two candidates are described only by calculated descriptors. Candidate P: MW 348, cLogP 3.1, TPSA 78 square Angstroms, 4 rotatable bonds, 2 hydrogen-bond donors. Candidate Q: MW 395, cLogP 2.4, TPSA 96 square Angstroms, 7 rotatable bonds, 3 donors. Which will have the higher oral bioavailability in man?

**Reference answer**

Neither can be ranked from these data, and the right answer is to say so. Both candidates sit comfortably inside every conventional descriptor guideline: both satisfy Lipinski, and both satisfy Veber's criteria of 10 or fewer rotatable bonds and TPSA at or below 140 square Angstroms. Those rules are population-level filters that flag compounds unlikely to be passively absorbed; they have no resolving power between two compliant molecules, and they were never calibrated to rank. Oral bioavailability is the product of the fraction absorbed, the fraction escaping gut-wall metabolism and the fraction escaping hepatic first pass, and none of those is determined by the descriptors given. What actually decides it: aqueous solubility and dissolution rate in the relevant pH range, including the solid form, since a poorly soluble crystalline form can dominate everything else; permeability, measured in Caco-2 or PAMPA; active efflux, principally P-glycoprotein and BCRP, which can make a highly permeable molecule poorly absorbed and is not predictable from TPSA; metabolic stability in microsomes and hepatocytes, with the identity of the clearing enzymes; chemical stability in gastric and intestinal fluid; and species differences, since rodent bioavailability often fails to translate to man. A compound with ideal descriptors and a 2-minute microsomal half-life has near-zero oral bioavailability. The honest reply is that the question requires measurement, and the measurements that would settle it are, in order of cost: kinetic and thermodynamic solubility, PAMPA or Caco-2 permeability with an efflux ratio, microsomal and hepatocyte stability, and then an in vivo pharmacokinetic study with intravenous and oral arms in a relevant species to obtain F directly. If forced to say something from the descriptors alone, the most that is defensible is a weak directional remark, that Q's higher rotatable-bond count and TPSA sit marginally less favourably for passive permeability while its lower cLogP is marginally better for solubility, with the two effects pulling in opposite directions and the net difference being far smaller than the uncertainty in any of these predictions. That is not a ranking and should not be presented as one.

## HARD-11 — Weighing four disagreeing lines of evidence

*Domain:* CADD · *Difficulty:* hard · *Points:* 10

*Targets:* Conflicting evidence, including an experimental result that should itself be doubted

**Question**

Analogues A and B are being ranked. Docking scores A better by 1.1 kcal/mol. Single-trajectory MM-GBSA scores B better by 6 kcal/mol. One FEP calculation favours A by 0.9 kcal/mol. An SPR experiment gives B a Kd of 90 nM against A's 400 nM, with a fitted Hill slope of 2.3 for B. Which analogue do you take forward, and how do you weigh the four results?

**Reference answer**

Take A, and treat the SPR result for B as the weakest evidence in the set despite being the only measurement. The Hill slope is the reason. A one-to-one reversible binding event fitted to a single-site model should give a slope near 1; a fitted slope of 2.3 means the curve is far steeper than single-site binding allows, and the standard explanations are compound aggregation, non-specific or superstoichiometric binding, poor solubility causing precipitation at the top of the curve, or a surface artefact such as mass-transport limitation or rebinding. A steep slope is the classic signature of a promiscuous aggregator, and the apparent 90 nM affinity is then an artefact rather than a property of the molecule. Before B's number can be used at all it needs: a detergent control, typically 0.01 per cent Triton X-100 or Tween, which abolishes aggregation-driven inhibition; a dynamic light scattering or nephelometry check for particles at assay concentration; confirmation by an orthogonal method in solution such as ITC, which also reports stoichiometry directly; a reversed-orientation SPR or a different immobilisation; and a solubility measurement in assay buffer. Ranking the computational results: the FEP calculation is the most trustworthy of the three in principle, being a rigorous free-energy method for a congeneric pair, but a single calculation favouring A by 0.9 kcal/mol is inside the method's own error, typically 1 to 1.5 kcal/mol, so on its own it says little more than that the two are close; it needs replicate runs, cycle-closure or a forward-and-reverse check, and convergence diagnostics before the sign of the difference is meaningful. The docking difference of 1.1 kcal/mol is not evidence at all: empirical scoring functions carry errors of 2 to 3 kcal/mol, so a gap that size is noise. The MM-GBSA difference of 6 kcal/mol looks large but is the single most suspect computational number here, because the single-trajectory protocol omits configurational entropy, uses implicit solvent and is strongly correlated with ligand size and charge, so it systematically favours the larger or more charged analogue; a 6 kcal/mol gap on a method whose own replicate spread is often 3 to 5 kcal/mol in this setting supports no conclusion. So the position is: two computational methods weakly favour A, one unreliable one favours B, and the measurement favouring B is probably an artefact. The defensible action is to carry A as the primary analogue, repeat the SPR for B with a detergent control and an orthogonal assay before writing its affinity down anywhere, and resolve the comparison properly with replicate FEP and a clean functional assay run on both compounds side by side. If B's affinity survives the artefact checks, it becomes the best evidence in the set and the decision reverses, which is the point: the ranking should be revisited on that result, not defended.

## HARD-12 — What a high pLDDT does and does not license

*Domain:* Structural biology · *Difficulty:* hard · *Points:* 10

*Targets:* A confident, widely repeated inference from a confidence metric that does not support it

**Question**

A project plans to run a virtual screen against an AlphaFold model of a target with no experimental structure. The model has a mean pLDDT of 92 across the binding-site residues, and the team argues this means the site is atomically accurate and the screen can proceed as it would against a crystal structure. Assess that argument.

**Reference answer**

The argument misreads what pLDDT measures. pLDDT is a per-residue self-assessed confidence, predicting the lDDT-Calpha score of that residue against the true structure. It is a statement about local backbone accuracy and about the model's own certainty, not an experimental validation, and not a guarantee of side-chain accuracy. A pLDDT of 92 means the backbone of those residues is very probably close to correct, which is genuinely useful, and that is the extent of the claim. What it does not establish, and what a virtual screen depends on, is the following. Side-chain rotamers are not covered by a Calpha-based metric, and rotamer accuracy in the pocket is precisely what determines pocket shape, hydrogen-bonding geometry and the scoring of a docked pose; even in high-pLDDT regions side chains, particularly long polar ones such as Lys, Arg, Glu and Gln at the pocket mouth, are frequently misplaced. The model is a single static structure trained largely on deposited, often ligand-bound structures, and it returns one conformation with no indication of which state it represents; for targets with meaningful conformational states, a kinase's DFG and alpha-C positions, a GPCR's active and inactive forms, or any allosteric site, the model may be in the wrong state for the chemistry intended, and pLDDT will be high regardless. Predicted models contain no ligands, no cofactors, no metals and no structural waters, and for many targets a conserved bridging water or a catalytic metal is essential to the binding mode. Pockets in predicted models are systematically a little differently shaped from holo pockets, often more closed, since there was no ligand to open them. And pLDDT is self-reported: it is well calibrated on average but can be confidently wrong, and a region can be modelled with high confidence in an orientation that is incorrect relative to the rest of the protein, which is what PAE, the predicted aligned error, reports and pLDDT does not; for a multi-domain target or a site at a domain interface, PAE should be inspected as well. The reasonable position is that the model is a legitimate starting point and that screening against it is a defensible experiment, but it is not equivalent to a crystal structure and the protocol must be adjusted: refine and repack the site, enumerate side-chain rotamers or use flexible-sidechain or ensemble docking rather than a single rigid model, place any required metals or conserved waters by homology, validate by docking known actives if any exist and reporting enrichment, cross-check against a homologue's experimental structure where one is available, and treat the output as a hypothesis to be confirmed before committing synthesis. The published assessments of docking into predicted models are the relevant evidence here: enrichment is generally worse than against holo structures and improves markedly after pocket refinement, which is the empirical form of the same conclusion.

## HARD-13 — Finding where a pipeline invalidates its own conclusion

*Domain:* Genomics / NGS · *Difficulty:* hard · *Points:* 10

*Targets:* A long dependency chain in which an early step quietly voids the final claim

**Question**

Assess this analysis. 1. Quantify RNA-seq with salmon against a transcriptome index. 2. Sum transcript TPMs to gene level. 3. Quantile-normalise the gene TPM matrix across all 24 samples. 4. Remove genes with mean TPM below 1. 5. Fit a negative binomial model in DESeq2 to the normalised TPM matrix. 6. Report genes at 5 per cent FDR. 7. Conclude that 312 genes respond to the treatment. Identify the step that invalidates the conclusion and say what should replace it.

**Reference answer**

Step 5 is where the analysis breaks, and the cause is set up by steps 2 and 3. DESeq2 fits a negative binomial generalised linear model to raw integer counts, using its own median-of-ratios size factors as an offset; the dispersion estimation, the empirical Bayes shrinkage and the Wald test all assume count data whose mean-variance relationship is the one counts have. TPMs are continuous, length-normalised and already depth-normalised, and quantile normalisation has further forced every sample to a common distribution. Feeding them to DESeq2 misstates the mean-variance relationship, so the dispersion estimates and therefore every p-value and every adjusted p-value are wrong. They are not conservative or approximate; they are uninterpretable, and the 312 genes at 5 per cent FDR carry no error control. Rounding TPMs to integers to make the software accept them, which is what a pipeline like this usually does, makes it worse rather than better: it manufactures count-like data with the wrong mean-variance structure and silently throws away the library-size information that the offset needs. The corrections, in order. Replace step 2 with tximport, which produces gene-level counts together with the per-sample average transcript lengths, and pass those lengths to DESeq2 as a length offset so that isoform-switching is handled correctly; summing TPMs loses exactly that information. Delete step 3 entirely, since DESeq2 performs its own between-sample normalisation internally and quantile normalisation both duplicates and corrupts it, destroying the composition information its size factors are estimated from. Keep a filtering step but apply it to counts rather than TPMs, for instance requiring a minimum count in at least as many samples as the smallest group, and note that DESeq2's independent filtering already does this at the results stage; filtering on mean TPM below 1 also removes short genes preferentially, since length normalisation inflates nothing for them. Then fit the model to the raw counts with the length offset and report shrunken log fold changes with BH-adjusted p-values. Two further things worth checking before trusting any rerun: whether the 24 samples have a batch structure that belongs in the design formula, since quantile normalisation is sometimes introduced to paper over exactly that, and whether the design and the number of replicates per group support the comparison claimed. The TPM matrix remains useful for display, clustering and sanity checks, which is what it is for.

## HARD-14 — Propagating free-energy error into an affinity prediction

*Domain:* CADD · *Difficulty:* hard · *Points:* 10

*Targets:* Easy arithmetic whose point is the uncertainty, not the central value

**Question**

A relative FEP calculation predicts that an analogue binds 1.2 kcal/mol more tightly than its parent, which has a measured Ki of 180 nM. The method's retrospective error on this target is about 1.0 kcal/mol. State the predicted Ki, and say what the calculation licenses you to decide.

**Reference answer**

At 298 K, RT is 0.592 kcal/mol and 2.303 RT is 1.364 kcal/mol per factor of ten in affinity. A gain of 1.2 kcal/mol is therefore 10^(1.2/1.364) = 7.6-fold, so the predicted Ki is 180 / 7.6 = about 24 nM. Equivalently, exp(1.2/0.592) gives the same 7.6. Now propagate the error, which is the substance of the question. An uncertainty of 1.0 kcal/mol on the prediction puts the plausible range of the gain at roughly 0.2 to 2.2 kcal/mol, which in affinity terms is 10^(0.2/1.364) = 1.4-fold to 10^(2.2/1.364) = 41-fold, so the predicted Ki runs from about 130 nM down to about 4 nM. The central estimate of 24 nM should not be quoted on its own, because the interval spans a factor of thirty. What this licenses: a decision to synthesise the analogue, if synthesis is cheap, since the calculation says an improvement is more likely than not and the downside is bounded, roughly no change. What it does not license: any claim about how much better the analogue is, any decision that depends on reaching a particular potency, such as a 10 nM target, and any ranking of this analogue against another whose predicted gain is within about 1 kcal/mol of it, since the intervals overlap almost entirely. The practical reading is that a 1.2 kcal/mol prediction from a method with 1.0 kcal/mol error distinguishes 'probably better' from 'probably worse' and essentially nothing finer. Two points that matter alongside the arithmetic. The conversion assumes the measured Ki is a true equilibrium dissociation constant, so if the 180 nM figure is an IC50 reported as a Ki, or came from an assay where the Cheng-Prusoff correction was not applied, the baseline is wrong and the prediction inherits that error on top of its own. And the 1.0 kcal/mol figure is a retrospective RMSE on a congeneric series for this target; it applies only to analogues within the chemical space it was validated on, so a perturbation that changes net charge, breaks a conserved water network or alters the protonation state carries a larger error than the quoted figure, and the honest treatment is to say so rather than to attach the validated error bar to an unvalidated perturbation.

## HARD-15 — Reconciling three analyses that disagree

*Domain:* Phylogenetics · *Difficulty:* hard · *Points:* 10

*Targets:* Conflicting evidence where the three results are compatible and the naive reading treats them as contradictory

**Question**

For three species A, B and C, a concatenated maximum-likelihood tree groups A with B at 100 per cent bootstrap. A coalescent species tree from 2,400 gene trees groups A with C, with high quartet support. An ABBA-BABA test on genome-wide data gives a significant D statistic indicating excess allele sharing between A and B. Which topology do you report, and are these three results actually in conflict?

**Reference answer**

Report the coalescent species tree, A with C, as the species relationship, and report A-B allele sharing as introgression on top of it. The three results are not in conflict; read together they are the expected signature of a species tree with gene flow, and the apparent contradiction comes from treating all three as estimates of the same quantity. Taking them in turn. The concatenated maximum-likelihood tree is the least reliable of the three for this question. Concatenation assumes a single history for all sites and is known to be statistically inconsistent in the anomaly zone, where the most frequent gene tree differs from the species tree; worse, it returns high bootstrap support for the wrong topology with increasing confidence as more data are added, because the bootstrap measures consistency of signal and concatenation makes the misleading signal consistent. A bootstrap of 100 per cent here is therefore not evidence of correctness and is close to uninformative. The coalescent analysis is the appropriate estimator, since it models gene-tree discordance from incomplete lineage sorting explicitly rather than averaging it away, and with 2,400 loci and high quartet support it is the best available estimate of the species branching order. The D statistic then addresses a different question again: it tests whether discordance is symmetric. Incomplete lineage sorting alone produces the two discordant gene-tree arrangements in equal frequency, so a significant excess of one of them, which is what a significant D reports, is evidence of a process beyond ILS, normally introgression or hybridisation between A and B, or ancestral population structure. That excess of A-B sites is also the most likely reason concatenation was pulled to the A-B topology in the first place, so the first and third results share a cause. The defensible reporting is therefore the species tree from the coalescent analysis, with the introgression result stated as a separate finding about gene flow, and the concatenated topology mentioned as the artefact it is. Before publishing, the checks worth doing: confirm the direction and placement of introgression with a method that localises it, such as D-FOIL, f-branch, QuIBL or an explicit network method like PhyloNet or SNaQ, since a bare D statistic does not say which pair exchanged genes or when; check that the signal is not driven by a small number of loci or by one genomic region, which would suggest a mapping or assembly artefact rather than gene flow; exclude systematic causes of asymmetry, including unequal rates of evolution between taxa, GC-biased gene conversion, ancestral population structure, which mimics introgression in D tests, and contamination between samples; and verify that the gene trees underlying the coalescent analysis are not themselves distorted by hidden paralogy, poor alignment or low information content per locus, since ASTRAL-style methods are sensitive to gene-tree error.

