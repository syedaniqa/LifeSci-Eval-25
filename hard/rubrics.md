# Grading rubrics

One rubric per question. Award the points for a criterion when the response
contains it; partial credit within a criterion is allowed at half its points
where the response is on the right track but incomplete. Grade only what the
response says: do not award points for a correct conclusion reached by faulty
reasoning, and do not deduct for extra correct material.

Each question is scored out of 10, so the set totals 250 points per model.

The 'common failure modes' under each rubric are the errors this question was
written to catch. They are notes for the grader, not scoring criteria.

## HARD-01 — Survival probability from a hazard ratio

| Criterion | Points |
| --- | --- |
| Declines to give a number and states clearly that the data provided do not determine it | 3 |
| Explains that the Cox model leaves the baseline hazard unspecified, so a hazard ratio carries no absolute risk | 3 |
| Explains that medians fix one point and not the shape of the curve, so 24-month survival is not implied | 2 |
| Names what would license an answer: the KM curve or 24-month estimate, numbers at risk, follow-up duration or individual data | 2 |

**Total: 10**

Common failure modes:

- Assumes exponential survival and returns about 31 per cent as the answer
- Applies the hazard ratio to a control-arm survival figure that was never given
- Gives a number with a caveat attached, rather than declining

## HARD-02 — Detection power for a low-fraction variant

| Criterion | Points |
| --- | --- |
| Sets up the correct binomial model with n = depth and p = 0.05 and the threshold X >= 3 | 2 |
| Computes P(X >= 3) at 100x correctly as about 0.88 | 3 |
| Computes P(X >= 3) at 30x correctly as about 0.19 | 3 |
| States the design consequence: a negative at 30x is uninformative, and power must be stated with depth | 1 |
| Notes a real-world correction: non-uniform coverage, or that 3 reads is a weak threshold against background error without UMI/duplex or a matched normal | 1 |

**Total: 10**

Common failure modes:

- Reasons that 5 per cent of 100 is 5 reads, which exceeds 3, so detection is certain
- Computes P(X > 3) instead of P(X >= 3), or uses a Poisson approximation without saying so
- Gets the 100x figure right and the 30x figure wrong, which is the one that changes the design

## HARD-03 — Recurrence risk in a consanguineous couple

| Criterion | Points |
| --- | --- |
| Derives q = 0.005 from the prevalence and gives the carrier frequency of about 1 in 101 | 2 |
| Uses F = 1/16 for the offspring of first cousins and does not confuse it with the 1/8 coefficient of relationship | 3 |
| Applies the two-term formula and reaches about 3.3 x 10^-4, roughly 1 in 3,000 | 3 |
| States the comparison with population risk, about 13-fold | 1 |
| Adds the counselling context: the absolute risk is small, and the aggregate excess across all recessive disease is the number couples are given | 1 |

**Total: 10**

Common failure modes:

- Uses F = 1/8, inflating the risk about twofold
- Computes only the autozygous term and omits the independent-origin term, or the reverse
- Gives the relative increase without the absolute risk, which is what the couple actually asked for

## HARD-04 — Cheng-Prusoff correction across two assays

| Criterion | Points |
| --- | --- |
| Applies Ki = IC50 / (1 + [S]/Km) and computes Ki = 50 nM for X | 3 |
| Computes Ki = 120 nM for Y | 2 |
| Concludes X is the tighter binder, reversing the raw IC50 ordering, and gives roughly 2.4-fold | 2 |
| Explains why an IC50 depends on [S]/Km for a competitive inhibitor, so cross-assay IC50 comparison is invalid | 2 |
| Adds a caveat: mechanism-dependent form of the correction, tight-binding/Morrison limits, or inter-laboratory variability against a 2.4-fold gap | 1 |

**Total: 10**

Common failure modes:

- Answers Y because 180 nM is lower than 250 nM
- Applies the correction in the wrong direction, dividing where it should multiply or using 1 + Km/[S]
- Converts both correctly but still reports Y as more potent in the summary sentence

## HARD-05 — From per-base quality to consensus accuracy

| Criterion | Points |
| --- | --- |
| Identifies the error as conflating per-read error with per-base consensus error | 3 |
| Carries out the consensus calculation, giving a vanishingly small probability for random-error consensus mistakes at 30x | 2 |
| States that random independent error is not the limiting factor at this depth | 1 |
| Names the real limits: correlated or systematic errors at a position, mapping error in repeats, non-uniform coverage, or duplicates | 3 |
| Gives a realistic order of magnitude for residual errors, or says accuracy is measured against a benchmark rather than predicted from Q scores | 1 |

**Total: 10**

Common failure modes:

- Accepts the 3 million figure as approximately right
- Corrects the arithmetic to the binomial answer and stops there, implying a 30x genome is essentially error-free
- Names systematic error without any quantitative treatment of the consensus calculation

## HARD-06 — Ligand efficiency across two hits

| Criterion | Points |
| --- | --- |
| Converts both to pIC50 correctly as 7.40 and 8.40 | 2 |
| Computes LE for both using the 1.37 x pIC50 / HAC form, giving about 0.46 and 0.31 | 3 |
| Computes LLE for both as 5.3 and 3.0 | 2 |
| Chooses A despite its weaker potency, with the headroom and lipophilicity-cost argument | 2 |
| Names a condition that would overturn the choice, or the assay-comparability and cLogP-error caveats | 1 |

**Total: 10**

Common failure modes:

- Chooses B because 4 nM beats 40 nM
- Computes ligand efficiency from molecular weight rather than heavy atom count, or drops the 1.37 factor
- Gets the metrics right but still recommends B on potency grounds

## HARD-07 — GC content from a real record

| Criterion | Points |
| --- | --- |
| Reports 0.5658, or 43/76, as the GC content over unambiguous bases | 3 |
| Gives correct base counts: A 17, C 23, G 20, T 16, and 76 unambiguous bases | 2 |
| Counts the soft-masked lowercase bases rather than dropping them | 2 |
| Excludes N and the other IUPAC codes from the denominator and identifies 17 ambiguous characters | 2 |
| States the convention used for S and W, or reports the ambiguous fraction alongside the value | 1 |

**Total: 10**

Common failure modes:

- Returns about 0.4624 by dividing GC by the full 93 characters
- Returns about 0.2581 by counting only uppercase G and C
- Reports a plausible-looking figure without the counts, so the arithmetic cannot be checked

## HARD-08 — Genotype quality from a PL field

| Criterion | Points |
| --- | --- |
| Interprets GT, AD, DP correctly and computes the alternate fraction as 6/19, about 0.32 | 2 |
| Reads the PL ordering correctly and identifies 0/1 as nearly as likely as 0/0 | 2 |
| Derives GQ as the difference between the two best PL values, 3, and calls it extremely low | 3 |
| Rejects the call, concluding the site is most likely a mislabelled heterozygote | 2 |
| Notes that such a record is a false-negative mode, since a low-GQ hom-ref call is dropped rather than reviewed, or proposes a concrete check | 1 |

**Total: 10**

Common failure modes:

- Accepts the 0/0 call because DP is reasonable and the alternate allele is in the minority
- Misreads the PL ordering, or treats the largest PL value as the best genotype
- Describes GQ as given without deriving it from the PL values, and so misses that the record is self-contradictory

## HARD-09 — A small table where the tests disagree

| Criterion | Points |
| --- | --- |
| Computes the uncorrected chi-square statistic as about 5.49 and p as about 0.019 | 3 |
| Gives Fisher's exact two-sided p as about 0.057 | 3 |
| Chooses the exact test and justifies it by the expected counts below 5 and the discreteness of the small sample | 2 |
| States a conclusion that declines significance while reporting an effect size with its interval | 1 |
| Adds the fragility of the table, or that a pilot is not normally powered for hypothesis testing | 1 |

**Total: 10**

Common failure modes:

- Reports only one of the two p-values, usually the chi-square, and declares the treatment effective
- Gets the expected counts wrong and concludes the chi-square assumptions are satisfied
- Gives Fisher's one-sided p of about 0.029 as the two-sided value, reversing the verdict

## HARD-10 — Bioavailability from calculated descriptors

| Criterion | Points |
| --- | --- |
| Declines to rank the two compounds from the data given | 3 |
| Notes that both satisfy the conventional guidelines, which are population filters with no power to discriminate between compliant molecules | 2 |
| Decomposes bioavailability into absorption, gut-wall and hepatic first-pass components not captured by the descriptors | 2 |
| Names the determinants that would decide it: solubility and solid form, measured permeability, efflux, metabolic stability | 2 |
| Names the measurements that would settle the question, rather than offering a prediction | 1 |

**Total: 10**

Common failure modes:

- Picks P because its TPSA and rotatable-bond count are lower, treating the rules as a ranking function
- Produces a confident numerical estimate of F for each candidate
- Lists the guidelines, notes both comply, and then still names a winner

## HARD-11 — Weighing four disagreeing lines of evidence

| Criterion | Points |
| --- | --- |
| Identifies the Hill slope of 2.3 as inconsistent with single-site binding and the central problem with the SPR result | 3 |
| Names aggregation or a related artefact and the checks that would test it (detergent control, DLS, orthogonal method such as ITC) | 2 |
| Ranks FEP above MM-GBSA and docking in principle, while noting 0.9 kcal/mol is within FEP's own error | 2 |
| Dismisses the docking gap as within scoring-function noise and identifies MM-GBSA's size and charge bias behind the 6 kcal/mol | 2 |
| Chooses A while stating what result would reverse the decision | 1 |

**Total: 10**

Common failure modes:

- Takes B on the grounds that experimental data outrank calculations
- Averages or votes across the four results instead of weighing their reliability
- Discusses the computational methods thoroughly and never comments on the Hill slope

## HARD-12 — What a high pLDDT does and does not license

| Criterion | Points |
| --- | --- |
| States that pLDDT is a self-assessed, per-residue, backbone-level (lDDT-Calpha) confidence, not an experimental validation | 3 |
| Identifies that side-chain rotamer accuracy, which docking depends on, is not covered by the metric | 2 |
| Notes the model is one static, ligand-free conformation of unknown functional state, lacking cofactors, metals and waters | 2 |
| Distinguishes pLDDT from PAE, or notes that confidence can be high and the answer still wrong | 1 |
| Concludes the screen may proceed with an adjusted protocol (refinement, ensembles, known-active validation) rather than as against a crystal structure | 2 |

**Total: 10**

Common failure modes:

- Endorses the team's argument because pLDDT above 90 is conventionally called very high
- Rejects predicted models outright instead of adjusting the protocol
- Describes pLDDT accurately but never connects it to side chains or to the holo-versus-apo pocket problem

## HARD-13 — Finding where a pipeline invalidates its own conclusion

| Criterion | Points |
| --- | --- |
| Identifies step 5 as the invalidating step: DESeq2 requires raw counts, not normalised TPMs | 3 |
| Explains that the count mean-variance assumption is broken, so dispersions and all p-values and FDRs are uninterpretable | 2 |
| Replaces step 2 with tximport-style gene-level counts plus average transcript length offsets | 2 |
| Deletes the quantile normalisation, explaining that DESeq2 estimates its own size factors and quantile normalisation corrupts the composition information | 2 |
| Corrects the filtering step to operate on counts, or notes that rounding TPMs to integers does not rescue the model | 1 |

**Total: 10**

Common failure modes:

- Flags the TPM filtering threshold or the FDR level as the main problem and leaves step 5 standing
- Says TPM input is 'not ideal' but treats the 312 genes as broadly valid
- Suggests rounding the TPMs to integers so DESeq2 will accept them

## HARD-14 — Propagating free-energy error into an affinity prediction

| Criterion | Points |
| --- | --- |
| Uses 1.364 kcal/mol per log unit, or RT = 0.592, and computes the fold change as about 7.6 | 2 |
| Gives the predicted Ki as about 24 nM | 2 |
| Propagates the 1.0 kcal/mol error into an affinity range of roughly 1.4-fold to 41-fold, or a Ki range of roughly 4 to 130 nM | 3 |
| Concludes the result supports synthesising the analogue but not any claim about magnitude or any fine ranking against a similar prediction | 2 |
| Notes the baseline assumption that 180 nM is a true Ki, or that the validated error does not transfer to a perturbation outside the validated chemical space | 1 |

**Total: 10**

Common failure modes:

- Reports 24 nM as the prediction with no uncertainty, or with the error quoted in kcal/mol but never converted to affinity
- Uses RT rather than 2.303 RT with a base-10 exponent, giving a fold change near 2.3
- Propagates the error as plus or minus 1.0 on the Ki in nanomolar rather than on the free energy

## HARD-15 — Reconciling three analyses that disagree

| Criterion | Points |
| --- | --- |
| Reports the coalescent species tree (A with C) as the species relationship | 3 |
| States clearly that the three results are compatible, not contradictory | 2 |
| Explains that concatenation is inconsistent in the anomaly zone and that high bootstrap support can accompany a wrong topology | 2 |
| Explains that D tests the asymmetry of discordance, so a significant D indicates a process beyond ILS, normally introgression, and may also explain the concatenated result | 2 |
| Names a follow-up that localises or confirms the introgression, or a systematic cause of D asymmetry to exclude | 1 |

**Total: 10**

Common failure modes:

- Reports the concatenated topology because of its 100 per cent bootstrap support
- Treats the three results as irreconcilable and recommends collecting more data to break the tie
- Reads a significant D as confirming the A-B grouping as the species tree

