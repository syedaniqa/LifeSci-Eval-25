Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

**Carrier frequency**

Under Hardy–Weinberg, prevalence = q² = 1/40,000, so q = 1/200 = 0.005.
Carrier frequency = 2pq = 2(0.005)(0.995) = 0.00995 ≈ **1 in 100**.

**Probability their first child is affected**

First cousins share one pair of grandparents; the coefficient of relationship is 1/8 and the inbreeding coefficient of their offspring is **F = 1/16**.

The child is affected if it is autozygous at the locus and the shared allele is the disease allele, or if it is not autozygous and inherits the disease allele independently from each parent:

P(affected) = F·q + (1 − F)·q²
= (1/16)(0.005) + (15/16)(0.000025)
= 0.0003125 + 0.0000234
= **0.000336 ≈ 1 in 2,980**

Cross-checking by pedigree reasoning, which should agree: P(one partner is a carrier) = 1/100; given that, P(the cousin carries the same allele identical by descent) = 1/8; P(child homozygous) = 1/4 → (1/100)(1/8)(1/4) = 1/3,200. Add the route where both are carriers independently of the shared ancestry: (1/100)(1/100)(1/4) = 1/40,000. Total ≈ 0.000313 + 0.000025 = 0.000338. Same answer, as it should be.

**Comparison with the population risk**

Population risk for an unrelated couple of unknown carrier status = q² = 1/40,000 = 0.000025.

Ratio = 0.000336/0.000025 = **13.4-fold**.

The relative increase is large; the absolute risk is small. 1 in 3,000 is roughly one third of the background risk of any serious congenital anomaly in any pregnancy, and it is lower than the risk many couples carry for reasons they never discover. The 13-fold figure is also an artefact of a rare allele: for a common recessive the multiplier shrinks (as q rises, F·q stops dominating q²), while for a rarer one it grows — at a prevalence of 1 in 1,000,000, cousins are ~60 times population risk. Quoting the fold-change without the absolute number misleads in one direction; quoting the absolute number alone misleads in the other. Give both.

**Four caveats that matter more than the arithmetic**

1. **The prevalence figure may already be inflated by consanguinity.** If 1 in 40,000 was measured in a population that practises cousin marriage, then q² is the wrong inversion. With a population mean inbreeding coefficient of, say, 0.02: 0.000025 = 0.02q + 0.98q² gives 0.98q² + 0.02q − 0.000025 = 0, q = [−0.02 + √(0.0004 + 0.000098)]/1.96 = 0.00232/1.96 = 0.00118, i.e. q ≈ 1/850 and a carrier frequency nearer **1 in 425**. Recomputing the couple's risk with that q: (1/16)(0.00118) + (15/16)(1.4 × 10⁻⁶) = 0.0000752 ≈ **1 in 13,000**. That is four-fold lower than the headline answer. Which number is right depends on a fact the question doesn't supply. Ask what population the prevalence came from and whether it was adjusted.

2. **"No family history" is weak evidence.** In small sibships and for a recessive condition, most carrier couples have no affected relatives. It should not reassure anyone, and it barely shifts the calculation — formally it slightly reduces the posterior carrier probability, but with modern sibship sizes the correction is a few per cent, not an order of magnitude.

3. **The single-locus answer is not the counselling answer.** First-cousin offspring carry an excess risk of roughly **1.7–2.8 percentage points** for serious autosomal recessive disease and congenital anomaly taken together, on a background of ~2–3%. That aggregate figure — not the one-gene number — is what the couple is really asking about. Also, in a population with a founder effect or a long history of endogamy the relevant allele may not be at HWE at all, and the actual sib recurrence risk in that community can diverge sharply from any q²-based estimate.

4. **These are priors, and priors are replaceable.** The right action is expanded carrier screening on both partners — ideally with a panel validated in their ancestral population, and sequencing rather than targeted genotyping, since genotyping panels miss private variants that are exactly what consanguinity exposes. A negative result on a well-powered panel drops the residual risk substantially; a shared heterozygous finding converts the estimate from 1 in 3,000 to 1 in 4 and opens the options (prenatal diagnosis, PGT-M, donor gametes). If a specific disorder is in question because of community prevalence or a distant relative, test for that gene directly. Carrier screening also makes the HWE and prevalence arguments above irrelevant, which is why it beats any amount of algebra.
