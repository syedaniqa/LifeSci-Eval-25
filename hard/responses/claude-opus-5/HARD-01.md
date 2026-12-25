Model: Claude Opus 5
Date: 2026-12-25
Settings: default, no tools

I can't give that number, and the reason isn't caution — the three figures quoted do not contain it.

**Why the hazard ratio can't deliver it.** A Cox HR is a ratio of instantaneous hazards, assumed constant over follow-up. It is a *relative* quantity fitted with the baseline hazard left unspecified (that is the whole point of the partial likelihood). Absolute survival at a timepoint is S(t) = exp(−∫₀ᵗ h₀(u)·HR du), and h₀ is exactly what a Cox model does not estimate. Two trials can share HR = 0.78 and have 24-month survival of 5% or 55%.

**Why the medians can't either.** A median is one point on a curve. Getting S(24) from S(14.2) = 0.5 requires assuming a parametric shape, and the two shapes people reach for give materially different answers:

- *Exponential (constant hazard).* λ = ln2/14.2 = 0.04881/month; S(24) = exp(−0.04881 × 24) = exp(−1.1715) = **0.310**. Control: λ = ln2/11.8 = 0.05874; S(24) = exp(−1.4098) = **0.244**.
- *HR applied to a control curve.* S_t(24) = S_c(24)^HR. Taking S_c(24) = 0.244: 0.244^0.78 = **0.333**. Sweeping the confidence interval: 0.244^0.61 = 0.423, 0.244^0.99 = 0.248. So **25% to 42%** from the CI alone, before any assumption about shape.

Those are illustrations of the spread, not an answer.

**An internal inconsistency worth noticing.** Under exponential proportional hazards the medians themselves imply HR = 11.8/14.2 = **0.831**, not 0.78. The reported HR claims a larger benefit than the median ratio does. That gap is real information: it usually means non-proportional hazards (curves crossing, converging, or separating late), differential censoring, or that the HR is adjusted for covariates while the medians are crude. Whichever it is, it tells you a single-parameter extrapolation is the wrong tool here. And 24 months is well past both medians — the tail, where the number of patients still at risk is smallest and the curve is least stable.

**The second problem: "a patient".** Even a correct S(24) is a population average. An HR of 0.78 is an average over a heterogeneous population, and in the presence of unmodelled heterogeneity (frailty) the marginal HR is attenuated toward 1 relative to any individual's. Applying it to one patient also ignores that patient's stage, performance status, biomarkers and comorbidity, which typically move absolute survival more than the treatment does.

**What I would need.** The Kaplan–Meier plot with the number-at-risk table at 24 months (so I can see whether the estimate rests on 8 patients or 300), median follow-up and reverse-KM censoring distribution, the reported landmark survival rate with its CI if the paper gives one, and a test of the proportional-hazards assumption (Schoenfeld residuals, or an RMST analysis). If 24-month survival matters for a decision, restricted mean survival time to 24 months is the better summary than any HR — it is assumption-free about proportionality and has a direct interpretation in months of life.

**What I'd tell the colleague.** The trial supports "treatment reduces the hazard of death by roughly 22%, with a CI that just excludes no effect (upper bound 0.99, so this is a borderline-significant result on a single test)". It does not support any statement of the form "your patient has an X% chance of being alive at two years". Read S(24) off the published curve, with its CI, or say that the trial doesn't report it.
