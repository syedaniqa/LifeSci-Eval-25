Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

**GC content = 0.5658**

**Counts**

| Base | Line 1 | Line 2 | Line 3 | Total |
|---|---|---|---|---|
| A | 5 | 6 | 6 | **17** |
| C | 7 | 8 | 8 | **23** |
| G | 7 | 6 | 7 | **20** |
| T | 6 | 4 | 6 | **16** |
| N/n | 6 | 3 | 4 | **13** |
| R, Y, K, M | 0 | 4 | 0 | **4** |
| line length | 31 | 31 | 31 | **93** |

- G + C = 20 + 23 = **43**
- Unambiguous bases (A+C+G+T) = 17 + 23 + 20 + 16 = **76**
- Total record length = 76 + 13 + 4 = 93 = 3 × 31 ✓

43 / 76 = 0.5657894... → **0.5658** (56.58%)

**Decisions made in getting there**

*Case is ignored.* Lowercase in a FASTA record is soft-masking — a repeat annotation from RepeatMasker/dustmasker, not a different base. `gcgc` contributes exactly as `GCGC` does. A pipeline that silently drops lowercase would return 0.6000 here (24 GC over 40 uppercase ACGT), which is the commonest way to get this wrong.

*Thirteen N/n excluded.* Both cases, as unknown bases.

*The four IUPAC codes in line 2 excluded.* `RYKM` is R = A/G, Y = C/T, K = G/T, M = A/C. The question asks for GC over unambiguous bases, and none of these four specifies a base, so all four leave both numerator and denominator. Worth noting this is a convention, not a fact: R, Y, K and M are each half-GC in expectation, and if you weight them 0.5 you get 45/80 = 0.5625. S (G/C) and W (A/T) would be unambiguous as to GC status and belong in the count under any convention; there are none in this record. If this calculation is going into a comparison across contigs, state which convention you used — the two differ by 0.0033 here and more where ambiguity codes are dense.

*No N-masking of the denominator beyond the above.* The 13 N's are 14.0% of the record; if this contig is a sample of a larger assembly, note that GC over unambiguous bases is not the same statistic as GC over contig length (43/93 = 0.4624), and assembly GC comparisons are sensitive to which one a tool reports.

**A caution on the figure itself.** 76 bases is a tiny sample. The binomial standard error on a GC estimate at p = 0.566 with n = 76 is √(0.566 × 0.434/76) = 0.0568, so the 95% interval is roughly 0.45–0.68. Reporting four decimal places is what was asked for and the arithmetic is exact, but the fourth decimal carries no information about the underlying sequence — it describes these 76 bases and nothing beyond them. The sequence is also visibly synthetic (tandem `gcgc`/`atat` blocks), so it is not a sample from anything in particular.
