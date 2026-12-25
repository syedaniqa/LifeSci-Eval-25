Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

Neither. These descriptors cannot rank oral bioavailability, and the difference between P and Q is well inside the noise of any descriptor-based model.

**What the descriptors actually say**

Both candidates pass every filter they can be tested against, with zero violations:

| Rule | Threshold | P | Q |
|---|---|---|---|
| Lipinski MW | <= 500 | 348 | 395 |
| Lipinski cLogP | <= 5 | 3.1 | 2.4 |
| Lipinski HBD | <= 5 | 2 | 3 |
| Veber rotatable bonds | <= 10 | 4 | 7 |
| Veber TPSA | <= 140 | 78 | 96 |

So the filters are silent: they place both compounds inside the same region of property space and offer no discrimination within it. Lipinski's rules were derived to flag compounds unlikely to be *absorbed*, from the properties of compounds that had already reached phase II, and they are a coarse exclusion filter, not a ranking function. Using them to rank two passing compounds is a misuse.

**Why the differences do not add up to a prediction**

The gaps are MW +47, cLogP -0.7, TPSA +18 A^2, +3 rotatable bonds, +1 donor. Two of these favour P (TPSA, rotatable bonds, MW) and one favours Q (cLogP, which usually tracks with lower metabolic turnover and better solubility). Veber's own dataset showed a correlation of rotatable bonds and TPSA with rat bioavailability that is real in aggregate but weak per compound; across published sets the variance in F explained by any of these descriptors is on the order of 10-20 per cent. An 18 A^2 difference in TPSA with both values far below 140 predicts essentially nothing about passive permeability; 4 versus 7 rotatable bonds is a distinction that only begins to matter above about 10.

**The structural reason descriptors cannot answer this**

Oral bioavailability is the product of three terms:

F = fa x (1 - Eg) x (1 - Eh)

the fraction absorbed across the gut wall, and the fractions escaping gut-wall and hepatic first-pass extraction. The descriptors given bear, loosely, on fa only. They say nothing at all about the other two terms, which are frequently what determines F for a compound in this property range. Specifically, nothing here predicts:

- **Intrinsic metabolic clearance.** Which CYPs turn the molecule over, and how fast, is a function of the specific soft spots - a benzylic position, an unhindered methyl on a heteroaromatic ring, an aniline, a thioether - none of which appear in a descriptor vector. Hepatic extraction can take a fully absorbed compound to F < 0.1.
- **Efflux.** P-gp and BCRP substrate status does not read off MW/cLogP/TPSA; donor count and TPSA are weak correlates at best. A P-gp substrate with perfect passive permeability can still have low fa.
- **Solubility and dose.** F depends on whether the dose dissolves. cLogP 3.1 versus 2.4 hints at Q being the more soluble, but crystal packing and melting point - the other half of solubility - are invisible here, and a high-melting, flat, planar Q could easily be the less soluble of the two.
- **Ionisation.** No pKa is given. Whether either compound is a base (common), an acid, or neutral at pH 7.4 changes permeability, solubility, volume of distribution and transporter interaction more than any descriptor listed. An acid with low Vd and high plasma protein binding behaves nothing like a neutral compound with the same MW, cLogP and TPSA.
- **Chemical and gut stability**, and gut-wall metabolism (CYP3A4 and UGTs in enterocytes).

It is also worth being precise that cLogP is a calculation, not logD, and calculated logP errors of one unit are routine. The 0.7 difference between P and Q is not reliably even a real difference.

**What I would actually do**

Treat both as unremarkable, drug-like starting points and get data, in this order, because each step is cheap relative to the one after:

1. Kinetic aqueous solubility (and thermodynamic, from solid, if there is any) at pH 1.2, 6.5 and 7.4; measured logD7.4; measured pKa.
2. Caco-2 or MDCK-MDR1 bidirectional permeability, giving both Papp A-to-B and an efflux ratio.
3. Microsomal and hepatocyte stability in human and in whatever species the PK will run in, converted to predicted hepatic extraction by the well-stirred model.
4. Rat (or dog) PK with paired IV and PO arms, which gives F directly, plus the clearance and Vd needed to interpret it.

Human F is then predicted, imperfectly, from steps 1-4, and the dominant uncertainty is usually the species scaling of clearance, not anything in the descriptor table.

**If forced to choose on this information alone**

I would say P, on the grounds that its absorption-relevant descriptors are marginally the more conservative and lower rotatable-bond count and TPSA are the better-supported of the weak correlations - but I would attach no confidence to that, and I would not let it drive a resource decision. The ranking would flip on a single measured efflux ratio or a single microsomal half-life. If the project is at the point of choosing one candidate to advance, the descriptors are not the basis on which to do it.
