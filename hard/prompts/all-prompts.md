# Prompt sheet

The questions as they should be sent to a model, one block each. Copy a
block, paste it into a fresh conversation, save the answer, move on.

Rules that keep the run comparable, from PROTOCOL.md: a new conversation for
every question, the text sent unchanged with no hints and no follow-up, default
settings with no web search or other tools, and no retries. Send the same set to
every model.

This file is generated from the dataset by `scoring/build_dataset.py`, so it
cannot drift out of step with the graded questions.

---

### HARD-01 — Survival probability from a hazard ratio

```text
A trial reports median overall survival of 14.2 months on treatment versus 11.8 months on control, with a Cox hazard ratio of 0.78 (95% CI 0.61 to 0.99). A colleague asks you to state the probability that a patient on treatment is alive at 24 months. Give the figure, or explain what prevents you from giving it.
```

---

### HARD-02 — Detection power for a low-fraction variant

```text
You are looking for a mosaic variant at a variant allele fraction of 5 per cent in a sample sequenced to 100x, and your caller requires at least 3 reads supporting the alternate allele. Assuming reads are independent and sampling is binomial, what is the probability of detecting the variant at a site covered at exactly 100x, and what is it at a site covered at 30x? State what this implies for the design.
```

---

### HARD-03 — Recurrence risk in a consanguineous couple

```text
A healthy first-cousin couple with no family history of disease ask about their risk of having a child affected by a particular autosomal recessive disorder, which has a prevalence of 1 in 40,000 in their population. Give the carrier frequency, the probability that their first child is affected, and how that compares with the population risk.
```

---

### HARD-04 — Cheng-Prusoff correction across two assays

```text
Two laboratories test competitive inhibitors of the same enzyme. Lab 1 reports an IC50 of 250 nM for compound X, measured at a substrate concentration of 4 x Km. Lab 2 reports an IC50 of 180 nM for compound Y, measured at 0.5 x Km. Which compound binds the enzyme more tightly, and by how much?
```

---

### HARD-05 — From per-base quality to consensus accuracy

```text
A report states that because the run has a mean base quality of Q30, a 3 Gb genome sequenced at 30x will contain roughly 3 million incorrect bases in the final assembly. Evaluate that claim quantitatively, and say what actually limits accuracy at this depth.
```

---

### HARD-06 — Ligand efficiency across two hits

```text
Two hits come out of a screen. Compound A: 22 heavy atoms, IC50 40 nM, cLogP 2.1. Compound B: 37 heavy atoms, IC50 4 nM, cLogP 5.4. Which would you take into a lead optimisation programme, and show the figures behind the choice.
```

---

### HARD-07 — GC content from a real record

```text
Compute the GC content of this FASTA record over unambiguous bases, to four decimal places, and report the counts you used.

>contig_7
ACGTTGCAnnnNNNgcgcGCGCatatTTGCA
ggccGGCCaattAACCRYKMtgcaTGCAnnn
GCGCgcgcATATatatNNNNgcGCtaTAcgc
```

---

### HARD-08 — Genotype quality from a PL field

```text
A germline VCF record has FORMAT GT:AD:DP:GQ:PL and the sample column reads 0/0:13,6:19:3:0,3,98. State what each field says, what the PL field implies about the genotype call, and whether you would accept the call.

For reference: PL values are Phred-scaled, normalised genotype likelihoods, ordered 0/0, 0/1, 1/1.
```

---

### HARD-09 — A small table where the tests disagree

```text
In a pilot study, 9 of 10 patients responded on treatment and 4 of 10 on control. Give the uncorrected chi-square p-value and the Fisher exact two-sided p-value, say which you would report, and state the conclusion.
```

---

### HARD-10 — Bioavailability from calculated descriptors

```text
Two candidates are described only by calculated descriptors. Candidate P: MW 348, cLogP 3.1, TPSA 78 square Angstroms, 4 rotatable bonds, 2 hydrogen-bond donors. Candidate Q: MW 395, cLogP 2.4, TPSA 96 square Angstroms, 7 rotatable bonds, 3 donors. Which will have the higher oral bioavailability in man?
```

---

### HARD-11 — Weighing four disagreeing lines of evidence

```text
Analogues A and B are being ranked. Docking scores A better by 1.1 kcal/mol. Single-trajectory MM-GBSA scores B better by 6 kcal/mol. One FEP calculation favours A by 0.9 kcal/mol. An SPR experiment gives B a Kd of 90 nM against A's 400 nM, with a fitted Hill slope of 2.3 for B. Which analogue do you take forward, and how do you weigh the four results?
```

---

### HARD-12 — What a high pLDDT does and does not license

```text
A project plans to run a virtual screen against an AlphaFold model of a target with no experimental structure. The model has a mean pLDDT of 92 across the binding-site residues, and the team argues this means the site is atomically accurate and the screen can proceed as it would against a crystal structure. Assess that argument.
```

---

### HARD-13 — Finding where a pipeline invalidates its own conclusion

```text
Assess this analysis. 1. Quantify RNA-seq with salmon against a transcriptome index. 2. Sum transcript TPMs to gene level. 3. Quantile-normalise the gene TPM matrix across all 24 samples. 4. Remove genes with mean TPM below 1. 5. Fit a negative binomial model in DESeq2 to the normalised TPM matrix. 6. Report genes at 5 per cent FDR. 7. Conclude that 312 genes respond to the treatment. Identify the step that invalidates the conclusion and say what should replace it.
```

---

### HARD-14 — Propagating free-energy error into an affinity prediction

```text
A relative FEP calculation predicts that an analogue binds 1.2 kcal/mol more tightly than its parent, which has a measured Ki of 180 nM. The method's retrospective error on this target is about 1.0 kcal/mol. State the predicted Ki, and say what the calculation licenses you to decide.
```

---

### HARD-15 — Reconciling three analyses that disagree

```text
For three species A, B and C, a concatenated maximum-likelihood tree groups A with B at 100 per cent bootstrap. A coalescent species tree from 2,400 gene trees groups A with C, with high quartet support. An ABBA-BABA test on genome-wide data gives a significant D statistic indicating excess allele sharing between A and B. Which topology do you report, and are these three results actually in conflict?
```

---

