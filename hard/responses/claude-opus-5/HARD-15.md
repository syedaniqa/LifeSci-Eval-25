Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

**No, the three results are not in conflict. Taken together they are the textbook signature of a species tree with substantial post-speciation introgression, and each method is reporting exactly what it is designed to report.**

**Report the species tree as ((A,C),B) - A sister to C - with introgression between A and B.** But report it as a network, not a bifurcating tree, because a bifurcating tree cannot represent what the data show.

**Why the concatenated result carries the least weight**

The 100 per cent bootstrap is not evidence of correctness. Bootstrap support measures resampling variance of the alignment columns; with genome-scale data it goes to 100 per cent for whatever topology the concatenated likelihood prefers, right or wrong. At this data volume, full support is the expected output regardless, and it should never be read as 100 per cent confidence in the topology.

More importantly, concatenation estimates the topology favoured by the bulk of the genome's gene genealogies, which is not the same object as the species tree. Under high ILS concatenation is known to be statistically inconsistent - in the anomaly zone it converges on the wrong tree with increasing support as data accumulate (Kubatko and Degnan; Roch and Steel). Introgression does the same thing by a different route: if gene flow has moved a large fraction of loci to the A+B topology, concatenation will recover A+B with full support because that is genuinely what most of the genome says. Both the ILS and the introgression explanation predict exactly the observed result. A 100 per cent bootstrap distinguishes between them not at all.

**Why the coalescent tree is the better estimate of vertical history**

Quartet-based MSC methods (ASTRAL and relatives) are statistically consistent under ILS and are the right tool for the species tree. They are not immune to gene flow - the MSC assumes none - but they degrade gracefully: as long as introgression affects less than about half the loci for the relevant quartet, the dominant quartet still recovers the speciation relationship. High quartet support for A+C from 2,400 gene trees is therefore a credible species-tree estimate, and it is credible *in the presence of* a concatenated tree that says A+B, because that is the pattern introgression produces.

**Why the D statistic reconciles rather than contradicts**

This is the key point. **ILS alone cannot produce a nonzero D.** Under the MSC, the two discordant gene-tree topologies - and hence ABBA and BABA site patterns - are equally frequent in expectation; the asymmetry is what makes the test informative. A significant D is therefore positive evidence of something beyond ILS, and gene flow is the leading candidate. So the D result does not compete with the coalescent tree; it supplies the mechanism that explains why the concatenated tree differs from it.

One technical point worth checking with whoever ran it: **the D test already presupposes a topology.** In (((P1,P2),P3),O), ABBA counts derived alleles shared by P2 and P3 and BABA those shared by P1 and P3. To measure excess sharing between A and B, A and B must occupy the P2 and P3 slots, which forces C into P1 - i.e. the test was configured on a tree in which C is sister to one of A or B, almost certainly ((A,C),B). If instead it was run as (((A,B),C),O), then "excess allele sharing between A and B" is not a quantity that configuration measures, and the reported result would need re-examination. I would confirm the P1/P2/P3/O assignment before writing anything up.

**The coherent reconstruction**

Speciation order ((A,C),B). After A and C diverged, gene flow between A and B (in one or both directions) moved a large share of A's genome to genealogies grouping it with B. Concatenation reports that majority. ASTRAL recovers the underlying vertical split. D detects the asymmetry introgression created. Three methods, three different questions, three consistent answers.

**What I would do before reporting it**

*The single most informative check is already in hand.* Tabulate the three rooted topologies across the 2,400 gene trees. Under ILS alone, the two minority topologies must be approximately equal in frequency. Expect instead: A+B most frequent (explaining concatenation), A+C second, B+C clearly rarer - an asymmetry between the two non-dominant classes, matching the sign of D. If A+B and A+C are both high with A+B in the majority, both earlier results are accounted for without further assumptions.

Then:

- **Estimate the internal branch length in coalescent units** from ASTRAL. If it is very short (below roughly 0.1-0.3 CU), you are near or inside the anomaly zone, concatenation is expected to mislead, and ILS alone would explain the topological discordance - though not the significant D. This distinguishes "deep coalescence plus some gene flow" from "gene flow is the whole story", and it changes how the result should be worded.
- **Quantify the admixture, not just detect it.** D gives neither a proportion nor a direction. Use f4-ratio, f-hat-d, or f-branch (Dsuite) for a magnitude; add taxa and use D-FOIL or HyDe, or QuIBL on the gene trees, to get direction and timing. With only three taxa plus an outgroup, A-to-B and B-to-A are not separable.
- **Rule out the alternatives to introgression for a nonzero D.** Ancestral population structure in the common ancestor produces the same asymmetry. So can a **ghost lineage** - introgression from an unsampled relative of B into A looks identical to A-B gene flow with three taxa. Technical causes also mimic it: reference-mapping bias toward whichever genome was used, GC-biased gene conversion, non-random missing data, and ascertainment in the variant set. Check D in windows and confirm the signal is genome-wide rather than driven by a few regions, and check its relationship to recombination rate and to distance from the putative sex chromosome.
- **Check that the concatenation result is not simply model misspecification.** Long-branch attraction, among-lineage rate variation, heterotachy, compositional heterogeneity and saturation all pull concatenated trees. Re-run with partitioned and mixture models, with third codon positions excluded, and with the most heterogeneous loci removed; if A+B survives all of that, it is a real genomic majority rather than an artefact.
- **Check gene-tree estimation error.** Short, low-information loci yield noisy gene trees, which inflates apparent ILS and degrades quartet support. Collapse gene-tree nodes below ~10-30 per cent support and re-run ASTRAL; confirm the A+C result is stable, and report ASTRAL's local posterior probabilities and quartet frequencies, not just "high support".
- **Fit the reticulate model explicitly.** This is the proper resolution: rather than adjudicating between three summary results, fit models that contain both ILS and gene flow and compare them - PhyloNet or SNaQ for networks, or an MSC-with-introgression model in BPP, or an admixture graph from f-statistics. If a network with one A-B reticulation fits far better than any bifurcating tree, that is the answer and it should be the figure in the paper.

**One caveat on the conclusion.** If the introgression proportion turns out to be very large - more than about half the genome for this quartet - even quartet methods can be misled, and the notion of a single correct species tree for A, B and C becomes genuinely ill-defined rather than merely hard to estimate. In that case report the network and the admixture proportion and decline to name a species tree.

**What I would write:** "The species tree is ((A,C),B). A large fraction of the genome groups A with B as a result of post-divergence gene flow between those lineages, which is why the concatenated analysis recovers A+B with full bootstrap support; the significant D statistic is direct evidence of that gene flow, and bootstrap support on concatenated genome-scale data is not a measure of topological accuracy." Do not report the concatenated tree as the phylogeny with a note that other analyses disagree - that inverts the reliability of the methods.
