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

### LSB-001 — Choice of BLAST program

```text
You have the nucleotide coding sequence of a bacterial enzyme and you want to find distant homologues in a eukaryotic genome assembly that has no protein annotation. Which BLAST program do you use, and why is a nucleotide-versus-nucleotide search the wrong tool here?
```

---

### LSB-002 — E-value versus bit score

```text
A BLASTP hit has a bit score of 58 and an E-value of 4e-4. Your colleague reruns the same search a year later against the same database, which has since doubled in size, and reports that the hit 'got weaker'. What happens numerically to the bit score and to the E-value, and what does the E-value actually mean?
```

---

### LSB-003 — Local versus global alignment

```text
You are comparing a 180-residue single-domain protein with a 1,400-residue multidomain protein that you suspect contains a related domain. Explain whether Needleman-Wunsch or Smith-Waterman is appropriate, and what a global alignment would do to the result.
```

---

### LSB-004 — Reading a multiple sequence alignment

```text
In a multiple sequence alignment of 40 orthologues of an enzyme, one column is an invariant serine, a second column is serine in 25 sequences and threonine in 15, and a surface loop region carries gaps in 12 sequences. Interpret each of these three observations, and say which one you would mutate first to test catalytic function.
```

---

### LSB-005 — Bootstrap support

```text
A maximum-likelihood gene tree places your species of interest inside an unexpected clade. That node has a bootstrap value of 56, while the neighbouring node has 97. Explain what a bootstrap value is, what these two numbers license you to say, and name two reasons a well-supported gene tree can still disagree with the species tree.
```

---

### LSB-006 — Phred quality scores

```text
A FASTQ file has a mean base quality of Q30 in the first 100 cycles and Q13 in the last 20. Convert both to error probabilities, and say what you would do to the reads before alignment and why trimming is not automatically the right move.
```

---

### LSB-007 — VCF genotype fields

```text
A VCF record from a germline exome shows GT 0/1, DP 40, AD 2,38, GQ 12. Interpret each field, say whether you trust the genotype call, and name the most likely explanation.
```

---

### LSB-008 — Allele frequency and variant interpretation

```text
A missense variant is proposed as the cause of a severe, fully penetrant, early-onset dominant disorder with a prevalence of roughly 1 in 50,000. The variant has a gnomAD allele frequency of 2 percent in the matched population, and in silico predictors call it damaging. Evaluate the claim and name the ACMG/AMP criterion that applies.
```

---

### LSB-009 — RNA-seq normalisation

```text
A collaborator sends you RPKM values for two RNA-seq libraries and asks you to call differentially expressed genes by taking the ratio and keeping anything above two-fold. Explain why TPM is preferred over RPKM for comparing samples, and why neither is an adequate input for differential expression testing.
```

---

### LSB-010 — Multiple testing in genome-wide analysis

```text
A differential expression analysis tests 20,000 genes and reports 1,100 genes with p < 0.05. The author concludes that 1,100 genes respond to the treatment. How many of those would you expect by chance under the global null, and what should be reported instead? Explain the difference between controlling the family-wise error rate and the false discovery rate here.
```

---

### LSB-011 — Docking score versus binding affinity

```text
A virtual screen returns a compound with an AutoDock Vina score of -11.2 kcal/mol. A project report states that the compound therefore has a binding free energy of -11.2 kcal/mol, corresponding to a Kd in the low picomolar range. What is wrong with this statement, and what can a docking score legitimately be used for?
```

---

### LSB-012 — Docking validation by redocking

```text
Before screening a library against a kinase, you redock the co-crystallised ligand into its own structure and obtain a heavy-atom RMSD of 3.4 Angstrom from the crystallographic pose. What does this tell you, what RMSD threshold is conventional, and name three things you would check before trusting any screening result from this setup?
```

---

### LSB-013 — Protonation states in receptor preparation

```text
Your target's active site contains a histidine, an aspartate and a ligand bearing a carboxylic acid and a secondary amine. Explain why protonation states must be assigned before docking, what you would assign at pH 7.4, and how a wrong histidine tautomer changes the predicted pose.
```

---

### LSB-014 — Rigid receptor docking and induced fit

```text
A compound series shows good measured potency but docks poorly into your apo crystal structure, with clashes against a sidechain at the pocket entrance. Explain the limitation responsible and describe two approaches that address it, with their costs.
```

---

### LSB-015 — Virtual screening enrichment metrics

```text
Two docking protocols are compared on a benchmark of 50 known actives among 5,000 decoys. Protocol A has ROC AUC 0.78 and 1 percent enrichment factor 2. Protocol B has ROC AUC 0.72 and 1 percent enrichment factor 18. Which would you take into a prospective screen, and what is the known weakness of decoy-based benchmarks such as DUD-E?
```

---

### LSB-016 — Reading RMSD and RMSF

```text
A 100 ns protein-ligand simulation gives a backbone RMSD that rises for 15 ns and then fluctuates around 2.5 Angstrom, an RMSF with a 6 Angstrom peak over residues 112 to 120, and a radius of gyration that is flat throughout. Interpret each, and say whether the complex is stable.
```

---

### LSB-017 — Equilibration protocol

```text
Describe the standard preparation sequence for a solvated protein-ligand MD simulation in GROMACS, from the built system to the production run, and explain why position restraints are applied during equilibration and why NVT precedes NPT.
```

---

### LSB-018 — MM-PBSA and MM-GBSA limitations

```text
MM-GBSA on single trajectories gives binding energies of -62, -58 and -55 kcal/mol for three analogues whose measured IC50 values are 40 nM, 180 nM and 1.2 microM. Comment on both the magnitude of the numbers and their use for ranking.
```

---

### LSB-019 — Lipinski rule of five

```text
A hit has molecular weight 612, cLogP 6.2, 3 hydrogen-bond donors and 7 acceptors. Assess it against Lipinski's rule of five, state what the rule does and does not predict, and name two drug classes that violate it and still work.
```

---

### LSB-020 — Overfitting and model validation

```text
A QSAR model built on 42 compounds with 60 descriptors reports training R-squared of 0.95 and leave-one-out Q-squared of 0.31. The authors conclude the model is predictive. Diagnose the problem, and name three validation steps that should have been done.
```

---

### LSB-021 — Epitope prediction and vaccine design

```text
A manuscript reports an in silico multi-epitope vaccine built from the top-scoring predicted MHC class I binders for a pathogen proteome, and concludes the construct 'will elicit protective immunity'. Name the filters and analyses that should sit between binder prediction and that claim, and state what in silico work can and cannot establish.
```

---

### LSB-022 — Judging a crystal structure before using it

```text
You are choosing between two PDB entries of the same target: one at 1.8 Angstrom resolution with R-free 0.21, one at 3.2 Angstrom with R-free 0.32. Beyond resolution, name four things you would check before docking into either, and explain what a large gap between R and R-free would indicate.
```

---

### LSB-023 — Choosing a test for categorical data

```text
In a trial of 46 patients, 22 of the 23 on the new treatment responded and 17 of the 23 controls responded, so two of the four expected counts are 3.5. A colleague runs a chi-square test, obtains p = 0.040, and reports the treatment as significantly better. Is the test appropriate, what would you use instead, and what does the p-value mean?
```

---

### LSB-024 — Interpreting survival analysis output

```text
A Cox model reports a hazard ratio of 0.62 with 95 percent confidence interval 0.41 to 0.94 for a treatment, and the Kaplan-Meier curves cross at 18 months. Interpret the hazard ratio, say what the crossing curves imply, and name the assumption at stake and how to test it.
```

---

### LSB-025 — Debugging a bioinformatics calculation

```text
A script computes GC content as gc = (seq.count('G') + seq.count('C')) / len(seq) and reports values that disagree with a reference tool. The FASTA input contains lowercase soft-masked regions, ambiguity codes such as N and R, and the sequence string retains trailing newlines. Identify each defect and give the corrected calculation.
```

---

