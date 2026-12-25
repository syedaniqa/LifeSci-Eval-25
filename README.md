# LifeSci-Eval-25

A small, hand-written benchmark for evaluating how well AI models reason in
bioinformatics, computer-aided drug design, molecular dynamics and clinical
biostatistics — with a published rubric and a scoring harness, so the grading can
be checked and repeated.

Twenty-five original questions. Each one has a reference answer, a rubric of
weighted criteria totalling 10 points, and a list of the specific errors it was
written to catch. 116 criteria, 250 points per model.

Written by **Syeda Aniqa Bukhari**, M.S. Bioinformatics (NUST, Islamabad),
AI Trainer in Life Sciences at Turing and co-author of four peer-reviewed
publications in computational biology and immunoinformatics.
[LinkedIn](https://www.linkedin.com/in/syeda-aniqa-bukhari-a6568b150)

## Why this exists

Benchmarks for scientific reasoning are easy to write badly. A question that can
be answered by reciting a definition tells you nothing about a model, and a
rubric kept private cannot be audited. This set is built the other way round:
every question contains numbers the model has to use, every rubric criterion is
published, and the failure modes each question targets are written down before
any model is run.

The questions test the judgement calls that go wrong in practice — reading a
docking score as a binding free energy, a bootstrap value as a probability, an
allele frequency without reference to disease prevalence — rather than factual
recall.

## What is in here

| Path | What it holds |
| --- | --- |
| `questions.md` | The 25 questions with reference answers, for reading |
| `rubrics.md` | The grading criteria and target failure modes, for grading |
| `data/questions.json` | Machine-readable version of both, one record per question |
| `prompts/all-prompts.md` | The 25 questions as sent to a model, one copy-and-paste block each |
| `hard/` | The hard tier: 15 questions built to find a frontier model's limits |
| `parts/*.json` | The source files the dataset is built from, one per domain |
| `PROTOCOL.md` | How questions were written, how responses are collected and graded |
| `scoring/build_dataset.py` | Merges and validates `parts/` into the dataset and the Markdown views |
| `scoring/score.py` | Aggregates rubric scores into totals, domain breakdowns and missed criteria |
| `responses/<model>/` | Verbatim model responses, one file per question |
| `results/scores.csv` | The grades, one row per criterion per question per model |
| `results/summary.md` | Generated results tables |
| `analysis/error-analysis.md` | What the numbers mean: the recurring failure patterns |

## Coverage

| Domain | Questions |
| --- | --- |
| Sequence analysis | 4 |
| Genomics and NGS | 4 |
| CADD and docking | 5 |
| Molecular dynamics | 3 |
| Biostatistics | 3 |
| ADMET | 1 |
| QSAR | 1 |
| Immunoinformatics | 1 |
| Structural biology | 1 |
| Phylogenetics | 1 |
| Scientific computing | 1 |

By difficulty: 4 easy, 15 medium, 6 hard. The hard items require a quantitative
argument or the recognition that a stated conclusion does not follow from the
data given.

## Reproducing the evaluation

Python 3 only, no dependencies outside the standard library.

```bash
# rebuild and validate the dataset from parts/
python3 scoring/build_dataset.py

# grade: copy the template, fill in points_awarded against rubrics.md
cp results/scores_template.csv results/scores.csv

# aggregate into results/summary.md
python3 scoring/score.py
```

`build_dataset.py` fails loudly if a rubric's criteria do not sum to its stated
maximum or an id is duplicated. `score.py` rejects an unknown question id or a
points value above a criterion's maximum, so a grading slip stops the run instead
of entering the totals unnoticed.

Response collection and grading rules are in [PROTOCOL.md](PROTOCOL.md), which
also states the limitations of a set this size.

## Results

One model has been run, on 25 December 2026.

| Model | Score | Questions graded |
| --- | --- | --- |
| Claude Opus 5 | **250 / 250 (100%)** | 25 of 25 |

It answered every criterion on every question. A second model was dispatched the
same 25 questions but could not be run, so this is a single-model result and
supports no comparison between models.

A ceiling score is a finding about the questions, not a compliment to the model:
**this set does not discriminate at the frontier**, and would need harder items
before it could rank current models. In several places the answers were also
better than the reference answers they were graded against, and those reference
answers have been corrected — with the rubrics deliberately left unchanged, since
adding a criterion after seeing a response is fitting the rubric to the answer.
[analysis/error-analysis.md](analysis/error-analysis.md) sets out both, names a
rubric criterion the run showed to be defective, and says what a harder version
should test. [PROTOCOL.md](PROTOCOL.md) section 7 records how the run departed
from the collection rules, and who did the grading.

### The hard tier, and what it settled

So a second tier was written to act on that finding: [hard/](hard/), fifteen
questions aimed at five specific failure modes rather than at obscurity —
unanswerable premises that should be refused, multi-step arithmetic where one
slip changes the conclusion, raw data instead of described data, conflicting
evidence that must be weighed, and textbook claims that are quantitatively wrong.
Every numeric answer was verified against an independent computation first.

| Tier | Model | Score |
| --- | --- | --- |
| Main, 25 questions | Claude Opus 5 | 250 / 250 (100%) |
| Hard, 15 questions | Claude Opus 5 | 149.5 / 150 (99.7%) |

It did not work either. The lone half-point came off a criterion that is itself
contestable, and the wrong answers the questions were built to bait — 0.4624
instead of 0.5658, the compound with the better IC50 but the worse Ki — were
avoided every time. Two tiers of evidence now point at the format rather than the
difficulty: **single-turn questions with a reference answer appear to be the
ceiling here**, and [hard/analysis/error-analysis.md](hard/analysis/error-analysis.md)
argues that a third attempt should test multi-turn work on real artefacts, or
calibration, instead of writing harder questions.

The hard run also caught two errors in its own questions before a reader could,
and both were the author's. They are documented rather than quietly fixed, because
the recurring lesson across both tiers is that writing a correct benchmark is
harder than answering one.

## A note on provenance

Every question, reference answer and rubric here was written from first
principles for this repository, using standard published conventions and
openly available domain knowledge. No material from any employer's benchmark,
task set or grading guideline is included or paraphrased.

## Licence

[MIT](LICENSE). Use the questions and the harness freely; attribution is
appreciated.
