Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

`0/0:13,6:19:3:0,3,98`

**The fields**

- **GT = 0/0** — unphased homozygous reference. The caller's chosen genotype: both alleles are the REF allele.
- **AD = 13,6** — allele depths: 13 reads supporting REF, 6 supporting ALT. Alt fraction 6/19 = **0.32**.
- **DP = 19** — read depth at this site for this sample, after the caller's own read filters. Here it equals the sum of AD; often DP is larger, because AD counts only reads the caller deemed informative (uninformative reads, those not spanning the site, or those filtered for MQ/base quality are excluded from AD but may appear in DP). Worth knowing which your caller does before using either as a filter.
- **GQ = 3** — genotype quality, Phred-scaled, capped at 99: the confidence that the called genotype is right. It is by construction the second-smallest PL (3 − 0 = 3, which checks out). Q3 corresponds to a ~50% chance the genotype is wrong.
- **PL = 0,3,98** — Phred-scaled, normalised genotype likelihoods, for 0/0, 0/1, 1/1 in that order; the most likely genotype is rescaled to 0.

**What the PL field says**

The likelihood ratio between 0/0 and 0/1 is 10^(3/10) = 10^0.3 = **2.0**. The homozygous-reference hypothesis is twice as likely as heterozygous — nothing more. 1/1 is excluded (PL 98 → ~6 × 10⁹-fold less likely), so the only real question is hom-ref versus het, and the data barely distinguish them. Converting with a flat prior: relative likelihoods 1 : 0.501 : 1.6 × 10⁻¹⁰, sum 1.501, giving **P(0/0) ≈ 0.67, P(0/1) ≈ 0.33**. In other words GT = 0/0 here is a coin-flip call that the caller resolved to reference because 0/0 came out marginally ahead — not a reference call in any useful sense.

**The internal tension**

The AD and the GT disagree about the world.

- If the site were truly heterozygous, 6 alt reads out of 19 is unremarkable sampling: P(X ≤ 6 | n = 19, p = 0.5) = (1 + 19 + 171 + 969 + 3876 + 11628 + 27132)/2¹⁹ = 43,796/524,288 = **0.084**. Fully compatible with a het.
- If the site were truly homozygous reference with clean reads at ~1% error, the expected number of alt reads is 0.19, and P(X ≥ 6) ≈ C(19,6)(0.01)⁶ ≈ **2.4 × 10⁻⁸**. Essentially excluded.

So on read counts alone the data favour het heavily. The PL field does not, which means the caller is discounting those 6 alt reads for reasons the genotype columns don't show: low base qualities, low mapping quality, clustering at one end of the reads, strand imbalance, or soft-clipping. The PLs are computed from per-read qualities, so a PL of only 3 against het, on 6 alt reads, means those reads carried little weight. That is informative — but it is also exactly the signature of a mapping artefact, and of a genuine het whose alt reads happen to be poor.

**Would I accept the call? No — and not as a het either.**

I would not use this genotype in either direction. It fails on every axis:

- GQ 3 is far below any working threshold (GQ ≥ 20 minimum, ≥ 30 for anything clinical).
- DP 19 is marginal for a confident germline genotype.
- An alt fraction of 0.32 with GT = 0/0 is the classic under-called-heterozygote pattern.

The error that matters here is treating low-GQ 0/0 as "reference". In a burden test, a carrier screen or a trio analysis, this record will be counted as a confident non-carrier, and that is a false negative, not a neutral one. The correct downstream handling is **./. (no-call)**, with the site flagged.

**What I would do to resolve it**

1. Look at the pileup in IGV: base qualities of the 6 alt reads, strand balance, position within read, mapping qualities, soft clips, and whether a nearby indel is misaligning reads (a very common cause — reassembly or left-alignment often makes the signal vanish or become a clean het).
2. Read the INFO-level annotations if present: FS and SOR (strand bias), MQ and MQRankSum (paralogue mismapping), ReadPosRankSum, BaseQRankSum, ExcessHet.
3. Check context: is the site in a segmental duplication, a homopolymer, or outside high-confidence/callable regions? A collapsed paralogue produces exactly this pattern at a consistent ~30% fraction.
4. Check the sample globally: contamination estimate (VerifyBamID FREEMIX), het/hom ratio, and whether many sites in this sample show intermediate allele fractions — which would point to contamination or index hopping rather than anything biological at this locus.
5. Consider the alternatives the germline model can't express: a mosaic or somatic variant at ~32% VAF would look like this, and a diploid genotyper will tend to call it 0/0 or a poor-quality het. If mosaicism is on the table, the germline PL is simply the wrong model.
6. If the locus is clinically or scientifically relevant, confirm orthogonally — Sanger if near 50%, amplicon deep sequencing or ddPCR if a sub-clonal fraction is plausible.

**One structural note.** If this came from a joint-genotyped cohort, check whether other samples carry a confident ALT at this position. A borderline 0/0 at a site that is cleanly het in several other samples usually means a genuine variant under-called here; a borderline 0/0 at a site nobody else carries usually means a site-specific artefact. That comparison is more diagnostic than anything in this single record.
