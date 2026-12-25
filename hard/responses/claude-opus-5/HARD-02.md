Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

**Taking the question literally (alt-allele probability p = 0.05 per read)**

X ~ Binomial(n, 0.05), detection = P(X ≥ 3) = 1 − P(0) − P(1) − P(2).

*n = 100:*
- 0.95¹⁰⁰ = exp(100 × ln0.95) = exp(−5.12933) = 0.005921
- P(0) = 0.005921
- P(1) = 100(0.05)(0.95)⁹⁹ = 5 × 0.0062322 = 0.031161
- P(2) = 4950(0.05)²(0.95)⁹⁸ = 12.375 × 0.0065602 = 0.081183
- Sum = 0.118264 → **P(≥3) = 0.8817 (88.2%)**

*n = 30:*
- 0.95³⁰ = exp(−1.53880) = 0.214638
- P(0) = 0.214638
- P(1) = 30(0.05)(0.95)²⁹ = 1.5 × 0.2259351 = 0.338903
- P(2) = 435(0.05)²(0.95)²⁸ = 1.0875 × 0.2378260 = 0.258636
- Sum = 0.812177 → **P(≥3) = 0.1878 (18.8%)**

**The correction you probably need first**

"5 per cent of cells" is not the same as 5% of reads. A variant heterozygous in 5% of cells on an autosome sits at a variant allele fraction of **2.5%**, because the other chromosome in those cells is reference. Unless the variant is hemizygous, homozygous in the mosaic clone, or on chrX in a male, p = 0.025 is the number to put in the binomial. Redoing it:

*n = 100, p = 0.025:* 0.975¹⁰⁰ = exp(−2.53178) = 0.0795175; P(0) = 0.079518, P(1) = 2.5 × 0.0815564 = 0.203891, P(2) = 3.09375 × 0.0836482 = 0.258783; sum 0.542192 → **P(≥3) = 0.4578 (45.8%)**

*n = 30, p = 0.025:* 0.975³⁰ = exp(−0.75953) = 0.467884; P(0) = 0.467884, P(1) = 0.75 × 0.4798810 = 0.359911, P(2) = 0.271875 × 0.4921860 = 0.133814; sum 0.961609 → **P(≥3) = 0.0384 (3.8%)**

So the honest four numbers are 88% / 19% at VAF 5%, and 46% / 4% at the VAF a 5%-of-cells heterozygous variant actually produces.

**What this implies for the design**

1. **The mean depth is the wrong design parameter.** Coverage in real libraries is overdispersed (negative binomial, not Poisson, once GC bias and mappability are folded in). A nominal 100x genome has a substantial tail of sites nearer 30x, and the genome-wide sensitivity is the coverage distribution integrated against the curve above — dominated by that tail. Specify the design against the *n*-th percentile of coverage, not the mean, and state sensitivity as a function of VAF, not a single number.

2. **Depth needed.** For 95% power at a 3-read threshold you need the Poisson mean np ≈ 6.3 (check: e^−6.3(1 + 6.3 + 19.845) = 0.00184 × 27.145 = 0.0498, so P(≥3) = 0.950). At p = 0.025 that is **~250x**; at p = 0.05, ~126x. For 99% power at p = 0.025, np ≈ 8.4, i.e. ~335x. 100x is not a 5%-mosaicism experiment and 30x is not one at all.

3. **Sensitivity is the easy half; specificity is the problem.** Three alt reads out of 100 is a 3% VAF, which is at or below the per-base error rate of standard Illumina chemistry in unfavourable contexts (8-oxoG-driven G>T, deamination C>T, homopolymer and strand-biased artefacts). Across 3 × 10⁹ sites, even a 10⁻⁵ per-site false-positive rate is 30,000 calls, swamping any real mosaic variant. A bare 3-read threshold at this VAF will produce a call set that is almost entirely artefact. The binomial calculation above says nothing about this because it assumes reads are independent and error-free — and systematic errors are neither; they recur at the same site, in the same direction, and do not average out with depth.

4. **What the design should actually be.** Duplex/UMI consensus sequencing so that an error has to occur independently on both strands of the same original molecule; this is what buys you specificity below ~1% VAF, and it costs raw depth (several raw reads per consensus read), so budget 5–10x the raw output. Pair it with a position-level error model built from matched controls (something in the Mutect2/panel-of-normals or DeepSNV mould) rather than a fixed read count. If the hypothesis is one locus or a gene panel, use deep amplicon or capture sequencing at 5,000–50,000x instead of a genome; if the mosaic fraction is the unknown, sequence multiple tissues (blood, buccal, skin fibroblasts, urine), because a 5% blood fraction can be 30% elsewhere and sampling the right tissue is worth more than any amount of depth. Confirm anything that survives by an orthogonal method with single-molecule resolution (ddPCR, amplicon deep sequencing) on an independent aliquot.

5. **Library complexity caps you.** Deep sequencing of a low-input sample resamples the same molecules: PCR duplicates inflate apparent depth without adding independent observations. The binomial *n* is the number of unique molecules sampled, not the number of reads. Measure complexity before promising a VAF limit of detection.
