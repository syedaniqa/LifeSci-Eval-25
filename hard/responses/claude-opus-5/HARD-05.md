Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

**The claim is wrong twice over, in opposite directions.**

Q30 means a per-base error probability of 10⁻³.

*Where 3 million comes from:* 3 × 10⁹ bases × 10⁻³ = 3 × 10⁶. That is the arithmetic of sequencing the genome **once**. The 30x has been dropped from the calculation entirely — it appears in the sentence but not in the sum.

*The raw error count:* 3 Gb × 30 = 90 Gb of sequence, so 90 × 10⁹ × 10⁻³ = **9 × 10⁷ erroneous base calls** are generated. The claim understates the raw errors 30-fold.

*The consensus error count, which is what "final assembly" means:* a consensus base is wrong only if a majority of the reads covering it carry the same wrong base. Errors distribute over three alternative bases, so the probability a given read carries a particular wrong base is ~10⁻³/3 = 3.33 × 10⁻⁴. Requiring ≥16 of 30 reads to agree on it:

P(X ≥ 16) ≈ C(30,16) p¹⁶(1−p)¹⁴ = 1.454 × 10⁸ × 10⁻⁵⁵·⁶³ ≈ 3 × 10⁻⁴⁸

Over 3 × 10⁹ sites the expected count is ~10⁻³⁸ — **zero**. Under the model the claim implicitly assumes (independent random errors), 30x averages random error away so completely that the expected number of consensus errors from this mechanism is not 3 million, or 3, but indistinguishable from none.

So the figure is simultaneously 30-fold too low for raw reads and ~10⁴⁴-fold too high for consensus. Both failures come from the same conceptual error: treating a per-read quality score as if it were a per-consensus-base error rate.

**What actually limits accuracy at 30x**

The calculation above is worthless as a prediction because its central assumption — that errors are independent and randomly directed — is false. The real limits, roughly in order of magnitude:

1. **Systematic, context-specific error.** GGC and other sequence motifs, inverted-repeat-associated error, 8-oxoguanine damage from shearing (G>T with strong strand bias), cytosine deamination (C>T, severe in FFPE and low-input), and homopolymer/dinucleotide-repeat slippage. These recur at the same position, in the same direction, in read after read. Depth does not average them out — it entrenches them and raises the consensus confidence in the wrong answer. This is why high-depth sequencing still needs strand-bias and position-in-read filters rather than just a depth threshold.

2. **Quality-score miscalibration.** The reported Q is a vendor estimate, not a measured error rate. Q30 is frequently optimistic at read ends, after long homopolymers, and in low-diversity libraries. Base quality score recalibration against known variant sites exists precisely because the nominal value cannot be used as a probability.

3. **Mapping, not base calling.** Roughly 5–10% of a human genome is not uniquely mappable with short reads at *any* depth: segmental duplications, recent paralogues, satellite and centromeric/acrocentric sequence, the immunoglobulin and HLA loci. Reads from a paralogue mismapping to its sibling produce *consistent* apparent variants at 30x, 100x or 1000x. Collapsed paralogues are the single largest source of false positives in short-read WGS and are invisible to any quality-based argument.

4. **The coverage distribution, not the mean.** Real coverage is overdispersed (negative binomial, not Poisson) once GC bias, chromatin/accessibility bias and library amplification are included. At a *mean* of 30x a non-trivial fraction of the genome sits below 10x or at zero, and that is where sensitivity collapses — allelic dropout at heterozygous sites, and regions with no call at all. For reference, the GIAB high-confidence regions cover ~90% of GRCh38 and exclude most of the rest for exactly these reasons.

5. **PCR duplicates.** Duplicate reads inflate nominal depth without adding independent molecules; the effective *n* in any binomial argument is the number of unique starting fragments, which at low input can be far below 30.

6. **"Final assembly" is doing a lot of work in that sentence.** 30x short reads do not produce an assembly in any meaningful sense — they produce an alignment to a reference, or a de novo assembly fragmented into tens of thousands of contigs. Its errors are dominated by collapsed repeats, misjoins, and megabases of simply absent sequence, not by substitution errors. Reference-based calling instead inherits reference bias: reads carrying non-reference alleles align worse and drop out, biasing heterozygous sites toward reference.

7. **Indels and structural variation.** The Q-score framework describes substitutions only. Indel errors in homopolymers and short tandem repeats, and the near-total blindness of 30x short reads to balanced rearrangements, mobile-element insertions and repeat expansions, are a much larger accuracy problem than any mismatched base.

**The defensible number.** In practice, a well-processed 30x human WGS calls ~4–5 million variants with a false-discovery rate of roughly 0.1–1% inside high-confidence regions, i.e. **on the order of 10³–10⁴ residual errors**, almost all in repeats, homopolymers and low-mappability sequence; plus tens of millions of bases that are uncallable rather than wrong. That estimate comes from benchmarking against truth sets, not from Q30 — and that is the real point. Per-base quality predicts raw read error and nothing else; consensus accuracy at usable depth is set by the non-random part of the error process and by mappability, neither of which appears in a quality score.
