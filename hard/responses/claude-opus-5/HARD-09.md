Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

**The table**

|            | Responded | Did not | Total |
|------------|-----------|---------|-------|
| Treatment  | 9         | 1       | 10    |
| Control    | 4         | 6       | 10    |
| Total      | 13        | 7       | 20    |

**Uncorrected chi-square**

For a 2x2 table, chi-square = N(ad - bc)^2 / (r1 r2 c1 c2), with a=9, b=1, c=4, d=6.

ad - bc = (9)(6) - (1)(4) = 54 - 4 = 50
chi-square = 20 x 50^2 / (10 x 10 x 13 x 7) = 20 x 2500 / 9100 = 50000 / 9100 = **5.4945**

On 1 df, p = 2[1 - Phi(sqrt(5.4945))] = 2[1 - Phi(2.3440)] = 2(0.00954) = **p = 0.019**

(Yates-corrected, for reference: 20(50 - 10)^2/9100 = 32000/9100 = 3.516, p = 0.061.)

**Fisher exact, two-sided**

Conditioning on both margins, the number of treatment responders a is hypergeometric:
P(a) = C(10,a) C(10,13-a) / C(20,13), with C(20,13) = 77520 and a running 3 to 10.

| a  | C(10,a)C(10,13-a) | P(a)    |
|----|-------------------|---------|
| 3  | 120 x 1 = 120     | 0.00155 |
| 4  | 210 x 10 = 2100   | 0.02709 |
| 5  | 252 x 45 = 11340  | 0.14629 |
| 6  | 210 x 120 = 25200 | 0.32508 |
| 7  | 120 x 210 = 25200 | 0.32508 |
| 8  | 45 x 252 = 11340  | 0.14629 |
| 9  | 10 x 210 = 2100   | 0.02709 |
| 10 | 1 x 120 = 120     | 0.00155 |

(Sum of numerators = 77520, as it must be.)

Observed a = 9, P = 2100/77520 = 0.02709.

One-sided (a >= 9): (2100 + 120)/77520 = 2220/77520 = **0.0286**

Two-sided by the usual point-probability method, summing all tables with P <= P(observed), i.e. a in {3, 4, 9, 10}; a = 8 is excluded because P = 0.146 > 0.027:

(120 + 2100 + 2100 + 120)/77520 = 4440/77520 = **p = 0.0573**

The table is symmetric here, so doubling the one-sided tail gives the same answer, 0.0573.

**Which I would report**

Fisher's exact test, p = 0.057. Two of the four expected counts are 3.5 (7 x 10/20), below the conventional minimum of 5, so the chi-square approximation to the sampling distribution is not trustworthy at N = 20; it is anti-conservative here, and 0.019 versus 0.057 is exactly the discrepancy that unreliability produces. Note that Yates's correction (0.061) lands close to the exact value, which is the usual pattern and a further sign that the uncorrected statistic is the outlier.

If I wanted a less conservative exact answer I would give the mid-p value, 0.5(2100 + 2100)/77520 + (120 + 120)/77520 = 2340/77520 = 0.030, and say so explicitly. Fisher's exact test is itself conservative because it conditions on margins that were not actually fixed by the design (only the group sizes were fixed, not the 13 responders), so 0.057 is an upper bound on the evidence rather than a neutral reading. I would report Fisher as the headline and mention the mid-p, rather than report the uncorrected chi-square.

**Conclusion**

9/10 versus 4/10 does not reach conventional significance on the test appropriate to this sample size. The point estimates are large - risk difference 0.50, risk ratio 2.25, odds ratio (9 x 6)/(1 x 4) = 13.5 - but the interval is enormous: the exact conditional 95% CI for the odds ratio includes 1 (it must, since the doubled one-sided exact p is 0.057 > 0.05), and the Wald interval on log OR, 2.603 +/- 1.96 x sqrt(1/9 + 1/1 + 1/4 + 1/6) = 2.603 +/- 2.423, gives OR 1.2 to 152, which is uninformative about magnitude even where it excludes 1.

The honest conclusion is that this is a promising signal that justifies a properly powered trial, not evidence of efficacy. A single patient moving from responder to non-responder in the treatment arm (8/10 vs 4/10) takes the exact p to roughly 0.17, so the result rests on one observation. I would not describe it as a negative result either: the pilot was not designed to test the hypothesis, and reporting "no significant difference" from 20 patients would misrepresent what was done. Report the proportions, the effect estimate with its interval, the exact p, and the sample-size calculation it supports.
