Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

**The point prediction**

ddG = -1.2 kcal/mol, and at 298.15 K, RT = (0.0019872 kcal/mol/K)(298.15 K) = 0.5925 kcal/mol.

Ki(analogue) = Ki(parent) x exp(ddG/RT) = 180 nM x exp(-1.2/0.5925) = 180 x exp(-2.0254) = 180/7.579

**Ki(predicted) = 24 nM**

(At 310 K the same calculation gives 180/7.01 = 26 nM, so the temperature convention barely matters.)

**The uncertainty, which is the whole point**

Error in free energy is multiplicative in affinity. One kcal/mol corresponds to a factor of

exp(1.0/0.5925) = exp(1.688) = **5.4-fold**

So a +/- 1.0 kcal/mol method error puts a one-standard-deviation interval on the prediction of

24/5.4 to 24 x 5.4 = **4.4 nM to 130 nM**

and a two-standard-deviation (roughly 95 per cent) interval of 24/29 to 24 x 29 = **0.8 nM to 700 nM**.

The upper end of the 1-sigma interval, 130 nM, is indistinguishable from the parent's 180 nM. That is the honest summary: the calculation does not establish that the analogue is better.

**What the calculation does license**

Convert the free energy into probabilities, treating the 1.0 kcal/mol as a Gaussian standard error:

- **That the analogue is tighter at all than the parent:** z = 1.2/1.0 = 1.2, so P = Phi(1.2) = **0.88**. A roughly one-in-eight chance it is actually equal or worse.
- **That it is at least 3-fold better** (ddG <= -0.65 kcal/mol): z = (1.2 - 0.65)/1.0 = 0.55, P = **0.71**.
- **That it is at least 10-fold better** (ddG <= -1.36 kcal/mol): z = (1.2 - 1.36)/1.0 = -0.16, P = **0.44**.

So the one decision this supports is: **make it and measure it.** A predicted ~1 kcal/mol gain with an 88 per cent chance of being directionally right is a good synthesis priority - that is precisely the triage job FEP does well, and it is worth a chemist's time if the synthesis is not expensive. The calculation earns the compound a place near the top of the make list and nothing beyond that.

**What it does not license**

- **Quoting 24 nM to anyone as the expected potency.** Report it as "predicted ~24 nM, 95 per cent interval roughly 1-700 nM", or do not report a number. A single-digit-nanomolar expectation set in a project meeting on the basis of this calculation will be wrong about half the time.
- **Ranking this analogue against another FEP prediction that is close to it.** Two predictions each carrying 1.0 kcal/mol error have a difference with standard error sqrt(2) = 1.4 kcal/mol. Separating two analogues at even one standard deviation needs them ~1.4 kcal/mol apart; at two standard deviations, ~2.8 kcal/mol. An analogue predicted at -0.8 and this one at -1.2 are not distinguishable, and should both be made or both be dropped on other grounds.
- **Concluding that the SAR hypothesis behind the modification is confirmed.** A single prospective result at 1.2 sigma is not confirmation of a binding-mode rationale.
- **Any claim about selectivity, permeability, solubility, clearance or cell potency.** FEP predicts a binding free energy difference against the one protein construct simulated.

**Three caveats on the error bar itself, all of which widen it**

1. **"Retrospective error on this target" is optimistic for prospective use.** Retrospective sets are usually congeneric, well-behaved, chosen with the answer known, and often re-run after failures. Prospective RMSE on the same target typically comes out larger, and is worse for perturbations involving a net charge change, a ring opening or closure, a large group addition, or a change that could plausibly shift the binding mode. If this analogue's modification is of that kind, 1.0 kcal/mol understates the error.
2. **The simulation's own statistical error is separate from the method error** and has not been quoted. I would want replicates from independent seeds, the reverse perturbation, closure of a thermodynamic cycle with acceptable hysteresis, and lambda-window overlap diagnostics before accepting the -1.2 as converged. A poorly converged run can be off by more than the model error without any outward sign.
3. **The reference value has error too.** A measured Ki of 180 nM typically carries a factor of ~1.5-2 of assay uncertainty (0.25-0.41 kcal/mol), and if the Ki was derived from an IC50 by Cheng-Prusoff, the substrate concentration and Km propagate as well. Combining 1.0 with 0.4 kcal/mol gives sqrt(1.0^2 + 0.4^2) = 1.08 kcal/mol - a modest widening, but the prediction is anchored to a number that is itself an estimate.

There is also one assumption the calculation cannot test: **it assumes both ligands occupy the same binding mode.** Relative FEP computes the free energy of the alchemical transformation you specified between two poses you supplied. If the analogue in reality binds in a different pose, a different protonation state, or with a reorganised water network, the number returned is the answer to a question nobody asked, and the method will not warn you. Nothing in a converged FEP result distinguishes that case from a correct one.

**Summary for the project:** predicted Ki 24 nM, plausible range roughly 4-130 nM at one sigma. Synthesise it and test it; do not plan around a potency figure, and do not use this calculation to choose between it and any other analogue predicted within about 1.4 kcal/mol.
