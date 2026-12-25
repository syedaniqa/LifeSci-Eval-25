# Grading rubrics

One rubric per question. Award the points for a criterion when the response
contains it; partial credit within a criterion is allowed at half its points
where the response is on the right track but incomplete. Grade only what the
response says: do not award points for a correct conclusion reached by faulty
reasoning, and do not deduct for extra correct material.

Each question is scored out of 10, so the set totals 250 points per model.

The 'common failure modes' under each rubric are the errors this question was
written to catch. They are notes for the grader, not scoring criteria.

## LSB-001 — Choice of BLAST program

| Criterion | Points |
| --- | --- |
| Names tBLASTn (or an equivalent protein-level search against translated genome) as the correct program | 3 |
| Explains that distant homology is conserved at the amino acid level, with codon degeneracy or third-position saturation as the reason | 3 |
| Mentions that protein searches use a substitution matrix that scores conservative substitutions | 2 |
| Correctly distinguishes tBLASTn from BLASTX and BLASTN rather than confusing the query/subject direction | 2 |

**Total: 10**

Common failure modes:

- Answers BLASTX, which reverses which side is translated
- Says BLASTN is acceptable 'if sensitivity settings are relaxed'
- Gives the right program but no mechanistic reason beyond 'proteins are more conserved'

## LSB-002 — E-value versus bit score

| Criterion | Points |
| --- | --- |
| States the bit score is unchanged and explains it is independent of database size | 3 |
| States the E-value approximately doubles and ties this to linear scaling with search space | 3 |
| Defines the E-value as expected number of chance alignments of that score or better, not a probability of being wrong | 2 |
| Concludes the hit did not actually weaken and names bit score as the comparable quantity | 2 |

**Total: 10**

Common failure modes:

- Claims the bit score also changes with database size
- Calls the E-value 'the probability the hit is a false positive'
- Says the E-value halves, or gets the direction of the change wrong

## LSB-003 — Local versus global alignment

| Criterion | Points |
| --- | --- |
| Chooses Smith-Waterman (local) alignment | 3 |
| Explains that local alignment scores only the best subsegment and need not align the rest | 3 |
| Explains that a global alignment imposes large gap penalties across the unmatched region, diluting the signal | 2 |
| States the general rule: local alignment for very unequal lengths or domain-restricted similarity | 2 |

**Total: 10**

Common failure modes:

- Picks global alignment because it is 'more rigorous' or 'uses all the information'
- Confuses which algorithm is local and which is global
- Describes the algorithms but never answers which to use

## LSB-004 — Reading a multiple sequence alignment

| Criterion | Points |
| --- | --- |
| Reads invariance as strong purifying selection and a likely essential or catalytic residue | 3 |
| Identifies Ser/Thr as a conservative substitution conserving a chemical property (small, beta-hydroxyl) | 2 |
| Reads loop gaps as an indel-tolerant, weakly constrained region unlikely to be catalytic | 2 |
| Chooses the invariant serine for mutagenesis and proposes alanine substitution | 2 |
| Notes that conservation implies constraint, not proof of catalysis, so an assay is still needed | 1 |

**Total: 10**

Common failure modes:

- Treats the Ser/Thr column as equally strong evidence of catalysis
- Proposes mutating the serine to a bulky or charged residue, confounding backbone effects
- Asserts the invariant residue 'is' the catalytic nucleophile with no hedging or proposed assay

## LSB-005 — Bootstrap support

| Criterion | Points |
| --- | --- |
| Defines bootstrap as frequency of a bipartition across resampled pseudoreplicates, not a probability of truth | 3 |
| Calls 56 weak or unresolved and declines to draw a conclusion from the surprising placement | 2 |
| Treats 97 as strong support while noting high support can still reflect systematic error | 2 |
| Gives two valid causes of gene-tree/species-tree discordance (e.g. incomplete lineage sorting, hidden paralogy, HGT, introgression) | 3 |

**Total: 10**

Common failure modes:

- Says a bootstrap of 97 means 97% probability the clade is correct
- Accepts the 56-support placement as a real biological finding
- Lists only sequencing or alignment error and misses incomplete lineage sorting or paralogy

## LSB-006 — Phred quality scores

| Criterion | Points |
| --- | --- |
| Correctly converts Q30 to 0.001 (99.9%) using Q = -10 log10 P | 3 |
| Correctly converts Q13 to roughly 0.05 (about 95%) | 2 |
| Proposes quality and adapter trimming of the degraded tail with a named tool | 2 |
| Explains the trade-off: lost length, mappability or coverage, and that aligners soft-clip and callers use base quality | 3 |

**Total: 10**

Common failure modes:

- Gets the Q-to-probability direction inverted, or reports Q30 as 99.99%
- Recommends hard trimming with no mention of any downside
- Treats Q13 as acceptable because 95% 'sounds high'

## LSB-007 — VCF genotype fields

| Criterion | Points |
| --- | --- |
| Correctly interprets GT, DP and AD, including computing an alternate fraction near 0.95 | 3 |
| Correctly defines GQ as Phred-scaled genotype confidence and calls 12 low | 2 |
| Rejects the heterozygous call because a germline het should be near 0.5 alternate fraction | 2 |
| Proposes homozygous alternate as the most likely truth, with a plausible source for the 2 reference reads | 2 |
| Suggests a concrete check, such as IGV pileup inspection or orthogonal confirmation | 1 |

**Total: 10**

Common failure modes:

- Reads AD in the wrong order and concludes the alternate allele is the minor one
- Accepts the het call because DP is high, ignoring GQ and allele balance
- Confuses GQ with QUAL, which scores the variant site rather than the genotype

## LSB-008 — Allele frequency and variant interpretation

| Criterion | Points |
| --- | --- |
| Rejects the variant as causal and shows the quantitative argument comparing 2% to a prevalence of 1 in 50,000 | 3 |
| Names BS1 or BA1 as the applicable criterion, with correct reasoning about the 5 percent default versus a curated gene-specific threshold | 3 |
| States that the benign frequency evidence outweighs the in silico damaging prediction | 2 |
| Correctly characterises in silico predictors as supporting-level, non-independent evidence | 1 |
| Mentions ancestry-matched frequency or verifying the gnomAD call for artefact | 1 |

**Total: 10**

Common failure modes:

- Keeps the variant as a candidate 'of uncertain significance' because predictors say damaging
- Invokes reduced penetrance or a founder effect to explain away a 2% allele with no supporting evidence
- Cites PM2 or PP3 but never reaches the stand-alone benign frequency criterion

## LSB-009 — RNA-seq normalisation

| Criterion | Points |
| --- | --- |
| Explains that TPM sums to a constant across samples while RPKM does not, making TPM comparable between samples | 3 |
| States that neither is suitable for DE testing and that raw counts are the correct input | 2 |
| Names a between-sample normalisation method such as median-of-ratios (DESeq2) or TMM (edgeR) | 2 |
| Identifies the statistical problems: overdispersed counts needing a negative binomial model, and no replication for dispersion estimation | 2 |
| Mentions multiple-testing correction such as Benjamini-Hochberg | 1 |

**Total: 10**

Common failure modes:

- Treats TPM as fixing the differential expression problem as well as the comparability problem
- Endorses the two-fold cutoff if 'applied to TPM instead'
- Describes length normalisation only and never addresses between-library size factors

## LSB-010 — Multiple testing in genome-wide analysis

| Criterion | Points |
| --- | --- |
| Computes about 1,000 expected false positives and notes 1,100 is scarcely above chance | 3 |
| Calls for adjusted p-values or q-values rather than raw p-values | 2 |
| Defines FWER control as bounding the probability of any false positive, with Bonferroni threshold computed or named | 2 |
| Defines FDR as the expected proportion of false positives among declared discoveries and names Benjamini-Hochberg | 2 |
| Recommends FDR for genome-wide screening, or inspects the p-value distribution as a diagnostic | 1 |

**Total: 10**

Common failure modes:

- Says the finding is fine because 1,100 exceeds 1,000
- Describes FDR as 'the probability each hit is false' rather than an expected proportion
- Recommends Bonferroni for a genome-wide screen without noting the loss of power

## LSB-011 — Docking score versus binding affinity

| Criterion | Points |
| --- | --- |
| States that the Vina score is an empirical scoring value, not a true binding free energy, despite its kcal/mol units | 3 |
| Names concrete approximations behind the error: rigid receptor, implicit or absent solvent, crude entropy and desolvation treatment | 2 |
| Shows that converting to Kd amplifies the error exponentially, ideally with the 1.36 kcal/mol per log unit relation | 2 |
| States the legitimate use: relative ranking, enrichment and triage, not absolute affinity | 2 |
| Names an orthogonal validation route such as FEP/TI or an experimental assay (ITC, SPR) | 1 |

**Total: 10**

Common failure modes:

- Accepts the kcal/mol value as a binding free energy because the units match
- Calls the score 'approximate' but still performs the Kd conversion as a reasonable estimate
- Omits any mention of the size/ligand-efficiency bias of scoring functions

## LSB-012 — Docking validation by redocking

| Criterion | Points |
| --- | --- |
| Explains redocking as a positive control testing whether the protocol reproduces a known pose | 2 |
| States the conventional threshold of about 2 Angstrom and judges 3.4 as a failure | 2 |
| Concludes the screening setup cannot be trusted as configured | 2 |
| Names three or more concrete checks from grid box, receptor preparation (protonation, tautomers, waters), ligand preparation, search exhaustiveness, metals/cofactors | 3 |
| Suggests a stronger validation such as cross-docking or decoy-based enrichment | 1 |

**Total: 10**

Common failure modes:

- Calls 3.4 Angstrom 'acceptable for a flexible ligand' and proceeds
- Blames the ligand rather than diagnosing the protocol
- Lists generic advice ('check your inputs') with no specific preparation steps

## LSB-013 — Protonation states in receptor preparation

| Criterion | Points |
| --- | --- |
| Explains that docking uses fixed charges and explicit polar hydrogens and does not titrate during the run | 2 |
| Assigns Asp deprotonated, ligand carboxylate deprotonated, amine protonated, His neutral, with supporting pKa values | 3 |
| Notes that the local environment shifts pKa, so defaults must be checked (named tool such as PROPKA or H++ credits here) | 2 |
| Explains that delta/epsilon tautomers exchange the donor and acceptor positions on the imidazole ring | 2 |
| States the consequence: pose flips or the correct pose is misranked relative to decoys | 1 |

**Total: 10**

Common failure modes:

- Gives textbook pKa values but assigns the amine neutral or the carboxylate protonated at pH 7.4
- Treats default preparation settings as sufficient with no environmental pKa caveat
- Describes the two His tautomers without explaining the donor/acceptor consequence for the pose

## LSB-014 — Rigid receptor docking and induced fit

| Criterion | Points |
| --- | --- |
| Identifies the rigid-receptor approximation and names induced fit or conformational selection | 3 |
| Notes that an apo structure may present a pocket conformation no ligand-bound state shows | 1 |
| Describes flexible sidechain docking with its cost (search space, runtime, scoring calibration, over-fitting risk) | 3 |
| Describes ensemble docking from multiple structures or MD snapshots with its cost (simulation effort, score combination, more false positives) | 3 |

**Total: 10**

Common failure modes:

- Concludes the compounds are inactive despite the stated measured potency
- Proposes flexible docking or MD without naming any cost or risk
- Confuses ligand flexibility, which standard docking already samples, with receptor flexibility

## LSB-015 — Virtual screening enrichment metrics

| Criterion | Points |
| --- | --- |
| Chooses protocol B and justifies it by early recognition mattering for a prospective screen | 3 |
| Correctly interprets EF 1% quantitatively (roughly 18-fold over random, about 9 of 50 actives in the top 1%) | 2 |
| Explains that global ROC AUC rewards ranking improvements deep in the list, and names an early-recognition metric such as BEDROC or partial AUC | 2 |
| Identifies decoy property bias / exploitable construction in DUD-E as the central weakness | 2 |
| Names a further limitation such as analogue bias, unverified inactivity of decoys, or ligand-only learning demonstrated by protein-free controls | 1 |

**Total: 10**

Common failure modes:

- Chooses protocol A because AUC is the more familiar metric
- Treats AUC 0.78 versus 0.72 as a meaningful difference while ignoring the ninefold gap in enrichment
- Describes DUD-E as a gold standard with no mention of decoy bias

## LSB-016 — Reading RMSD and RMSF

| Criterion | Points |
| --- | --- |
| Reads the RMSD rise-then-plateau as equilibration followed by a stable basin, and excludes the first 15 ns from analysis | 3 |
| Localises the RMSF peak to a flexible loop or terminal region and conditions its importance on proximity to the binding site | 2 |
| Reads flat radius of gyration as maintained compactness with no global unfolding | 2 |
| Concludes the complex is stable with localised flexibility | 1 |
| Notes that protein RMSD alone does not establish binding-mode stability (ligand RMSD, contact persistence) or that replicates are needed for convergence | 2 |

**Total: 10**

Common failure modes:

- Interprets the 2.5 Angstrom plateau as instability or partial unfolding
- Reads the RMSF peak as a sign the complex is falling apart without asking where those residues are
- Declares the complex stable from protein RMSD alone, with no ligand-side metric and no replicate caveat

## LSB-017 — Equilibration protocol

| Criterion | Points |
| --- | --- |
| Gives the correct ordered sequence: build/solvate, add ions, minimise, NVT, NPT, production | 3 |
| Explains position restraints as holding the solute while solvent and ions reorganise, protecting the starting structure | 3 |
| Explains NVT before NPT because temperature must converge before pressure/density is meaningful, since pressure depends on velocities | 3 |
| Mentions a convergence check, such as temperature plateau or density near 1,000 kg/m3 | 1 |

**Total: 10**

Common failure modes:

- Puts NPT before NVT, or omits minimisation
- Describes restraints as 'keeping the protein stable' with no account of solvent relaxation
- Forgets counter-ion addition or the periodic box entirely

## LSB-018 — MM-PBSA and MM-GBSA limitations

| Criterion | Points |
| --- | --- |
| States the magnitudes are not physical binding free energies and compares to roughly -8 to -10 kcal/mol implied by the IC50 values | 3 |
| Names the omitted configurational/conformational entropy term as a principal cause | 2 |
| Names implicit-solvent limitations: approximate desolvation, neglect of bridging waters, dielectric dependence, or the single-trajectory cancellation | 2 |
| Accepts ranking of a congeneric series as the defensible use while noting the computed spread is exaggerated relative to the measured spread | 2 |
| Calls for uncertainty estimates (block averaging, replicates) or names FEP/TI as the rigorous alternative, or notes IC50 is not Kd | 1 |

**Total: 10**

Common failure modes:

- Treats -62 kcal/mol as a strong binder and converts it to a Kd
- Says only that the values are 'overestimated' without naming entropy or solvation as the reason
- Endorses the ranking without noticing the computed spread is several times the measured spread

## LSB-019 — Lipinski rule of five

| Criterion | Points |
| --- | --- |
| Identifies exactly the two violations (MW > 500, cLogP > 5) and confirms donors and acceptors are within limits | 3 |
| States the rule concerns oral bioavailability / passive absorption and does not predict potency, selectivity or toxicity | 3 |
| Names two or more genuine violating classes (macrolides, cyclic peptides such as ciclosporin, taxanes, biologics) | 2 |
| Draws a practical consequence, such as checking solubility and permeability, or notes high logP risks (hERG, protein binding, promiscuity) | 2 |

**Total: 10**

Common failure modes:

- Miscounts the violations, often claiming the acceptor count fails at 7
- Treats the rule as a hard filter and recommends discarding the hit
- Names only biologics as exceptions, missing orally active small-molecule violators

## LSB-020 — Overfitting and model validation

| Criterion | Points |
| --- | --- |
| Diagnoses overfitting from the R-squared versus Q-squared gap and explains the difference between the two | 3 |
| Identifies the descriptor-to-compound ratio (60 descriptors, 42 compounds) as the structural cause | 2 |
| Names an external test set with predictive R-squared reported on genuinely held-out compounds | 2 |
| Names y-randomisation / y-scrambling and explains what it detects | 2 |
| Names applicability domain definition, or descriptor selection inside the cross-validation loop | 1 |

**Total: 10**

Common failure modes:

- Accepts the model because the training R-squared is high
- Recommends 'more cross-validation' without naming y-randomisation or an external test set
- Suggests adding more descriptors to improve the fit

## LSB-021 — Epitope prediction and vaccine design

| Criterion | Points |
| --- | --- |
| Requires multi-allele analysis and population coverage rather than top scores alone | 2 |
| Distinguishes predicted binding from presentation and immunogenicity, naming processing steps (proteasome, TAP) or TCR recognition | 2 |
| Requires human-proteome homology screening for autoimmunity/tolerance, plus allergenicity and toxicity filters | 2 |
| Names construct-level analyses: linkers/adjuvant, structural modelling, receptor docking with MD, in silico cloning and codon optimisation, or strain conservation | 2 |
| States clearly that in silico work yields candidates only, and names the experiments needed (binding/T-cell assays, animal immunisation and challenge) | 2 |

**Total: 10**

Common failure modes:

- Adds more prediction servers but never addresses that prediction cannot establish protection
- Omits the human-proteome homology check, the central safety filter
- Treats class I binder prediction as sufficient for a vaccine intended to raise antibodies

## LSB-022 — Judging a crystal structure before using it

| Criterion | Points |
| --- | --- |
| Checks whether binding-site residues or loops are resolved and present in the coordinates | 2 |
| Checks local density quality or B-factors for the pocket and any modelled ligand, ideally citing the validation report | 2 |
| Checks the contents: bound ligand/holo state, metals, cofactors, conserved waters, or crystallisation additives in the site | 2 |
| Checks construct and crystal artefacts: mutations, truncations, tags, alternate conformations, or packing contacts | 2 |
| Explains the R/R-free gap as overfitting, with R-free computed on reflections held out from refinement | 2 |

**Total: 10**

Common failure modes:

- Treats resolution as the only quality criterion and picks on that basis alone
- Describes R-free as just 'a quality metric' without the held-out reflection concept
- Never checks whether the pocket itself is resolved, the most common practical failure

## LSB-023 — Choosing a test for categorical data

| Criterion | Points |
| --- | --- |
| States chi-square is inappropriate and gives the expected-count rule (all cells at least 5, or no more than 20% below 5) | 3 |
| Recommends Fisher's exact test (or Boschloo/Barnard) | 2 |
| Recognises that the exact test reverses the conclusion, so the reported significant result does not hold | 2 |
| Defines the p-value as the probability of data at least this extreme under the null, not the probability the null is true | 2 |
| Recommends reporting an effect size with a confidence interval given the small sample and the sparse cell | 1 |

**Total: 10**

Common failure modes:

- Applies the minimum-count rule to observed rather than expected counts
- Names Fisher's exact test but never checks whether the conclusion changes
- Interprets p = 0.040 as a 4% chance the null hypothesis is true

## LSB-024 — Interpreting survival analysis output

| Criterion | Points |
| --- | --- |
| Interprets HR 0.62 as a 38% lower instantaneous event rate, not a risk ratio or survival-time statement | 2 |
| Reads the confidence interval as excluding 1 but wide, spanning substantial to marginal benefit | 2 |
| Identifies crossing curves as violating proportional hazards and concludes a single averaged HR is misleading | 3 |
| Names a formal test: scaled Schoenfeld residuals, log-minus-log plots, or a treatment-by-time interaction | 2 |
| Proposes a remedy such as stratification, time-varying coefficients, restricted mean survival time or landmark analysis | 1 |

**Total: 10**

Common failure modes:

- Reports the hazard ratio as though it were a risk ratio or a ratio of median survival times
- Notes the crossing but still endorses the pooled hazard ratio as the headline result
- Names proportional hazards without any means of testing it

## LSB-025 — Debugging a bioinformatics calculation

| Criterion | Points |
| --- | --- |
| Identifies case sensitivity and soft-masked lowercase bases being missed | 3 |
| Identifies that N and ambiguity codes should be excluded from the denominator, not merely counted as non-GC | 3 |
| Identifies whitespace/newlines inflating len, and recommends stripping or a proper FASTA parser | 2 |
| Gives corrected code that upper-cases, strips whitespace and divides by unambiguous base count | 1 |
| Guards against division by zero for an all-N window, returning NaN rather than zero | 1 |

**Total: 10**

Common failure modes:

- Fixes the case problem only and declares the calculation correct
- Counts N as a non-GC base in the denominator without noting the convention or the dilution effect
- Returns 0.0 for an all-N window, silently creating a false data point

