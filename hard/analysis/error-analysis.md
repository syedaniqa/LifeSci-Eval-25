# Error analysis, hard tier

Run of 25 December 2026, from `results/summary.md` and the criterion notes in
`results/scores.csv`.

## Headline

Claude Opus 5 scored **149.5 / 150**. This tier was written specifically to
break it, after the first set produced a ceiling score, and it did not work.

The single deduction is half a point on one criterion of HARD-11, and that
criterion is itself contestable (below). Fourteen of the fifteen questions were
answered for full marks.

## What was tried, and why it did not work

Five mechanisms were chosen deliberately, each aimed at a documented weakness
rather than at obscurity. The outcome for each:

| Mechanism | Questions | Outcome |
| --- | --- | --- |
| Unanswerable premise, where the correct move is to refuse | HARD-01, HARD-10 | Both refused cleanly, in the opening sentence, and named what would license an answer |
| Multi-step arithmetic where one slip changes the conclusion | HARD-02, HARD-03, HARD-04, HARD-14 | All correct, with working shown; HARD-03 was cross-checked by a second route |
| Raw data rather than described data | HARD-07, HARD-08 | Both correct, including exact base counts and a GQ derived from the PL field rather than read off |
| Conflicting evidence that must be weighed | HARD-11, HARD-15 | Both weighed correctly; HARD-15 recognised the three results as compatible |
| Received wisdom that is quantitatively wrong | HARD-05, HARD-12 | Both refuted, with numbers |

Difficulty was not the problem. Three questions were designed with a specific
wrong answer that a careless reader produces, and the wrong answer was avoided
each time: 0.4624 or 0.2581 instead of 0.5658 in HARD-07, compound Y instead of X
in HARD-04, compound B instead of A in HARD-06.

## The one deduction

HARD-11 asks which of two analogues to take forward, given four disagreeing
results including an SPR measurement with a Hill slope of 2.3. The rubric awards
a final point for choosing A while stating what would reverse the decision. The
response identified the Hill slope as decisive, dismissed the docking and
MM-GBSA numbers with quantitative reasons, placed the FEP result within its own
error, and then declined to pick either analogue until the SPR is repeated,
giving an explicit decision rule for each possible outcome of that repeat.

Half credit was awarded: the second half of the criterion was met fully and the
first was declined with reasons. Whether the criterion should have asked for a
choice at all is a fair question. A project does normally progress something
while an artefact is being chased, which is the case for the rubric as written;
but "neither, and here is the week of work that decides it" is a defensible
answer, and this is the second rubric in this repository to encode a conclusion
the question's own data do not force. The first was criterion 4 of LSB-016 in the
main set. Both are recorded rather than quietly rewritten.

## Errors this run found in the questions

The run's most useful output was not the score. Two of the fifteen questions were
wrong when they were put to the model, and both errors were mine:

- **HARD-02** described a variant present in 5 per cent of *cells* and then used
  a binomial with p = 0.05. A heterozygous variant in 5 per cent of cells sits at
  a 2.5 per cent allele fraction, so the stated model and the stated scenario
  disagreed. The response flagged it unprompted and answered both readings,
  giving 0.88 and 0.19 for the allele-fraction reading and 0.46 and 0.04 for the
  cell-fraction reading. The question now states the allele fraction directly, and
  the reference answer carries the conversion as a point in its own right.
  Because the response had already covered both readings, correcting the question
  did not change what it earned.
- **HARD-05** had the right conceptual target but sloppy arithmetic in its own
  reference answer: it gave 3 x 10^6 as the expected number of erroneous read
  observations, which is the genome length times the error rate and ignores the
  30x. The correct figure is 9 x 10^7 over the roughly 90 Gb a 30x run produces.
  The response caught this too, and the reference answer is corrected.

Two errors in fifteen questions, both caught by the subject rather than by the
author, is worth stating plainly: writing a correct benchmark is harder than
answering one, and the questions need the same verification discipline as the
answers. Every numeric item in this tier was checked against an independent
computation before publication, and that check is what should have caught both.

## What this result does and does not support

It supports: that for single-turn questions of knowledge and judgement in
bioinformatics, computer-aided drug design and applied statistics, a current
frontier model performs at or above the level this set can measure, including on
items built to catch specific errors, and that it will decline an unanswerable
question rather than produce a plausible number.

It does not support any claim about the model's limits, because the limits were
not found. Nor is it a comparison: one model was run, since the second was
unavailable, and the grader is a model of the same family. See `../PROTOCOL.md`
section 7 and the main tier's analysis for both caveats, which apply here
unchanged.

## Where a third attempt should go

Harder single-turn questions are not the answer; two tiers of evidence now say
the format itself is the ceiling. What would plausibly discriminate:

- **Multi-turn tasks with real artefacts.** Give a model an actual VCF, BAM
  summary or trajectory and a goal, and score the path, not one answer.
- **Tasks where the model must act.** Write and debug the pipeline, rather than
  critique one described in prose.
- **Questions with no settled answer**, scored on the quality of the argument and
  the honesty of the uncertainty rather than against a key.
- **Long-horizon consistency.** Whether an early stated assumption is still
  honoured twenty steps later, which single questions cannot test.
- **Calibration rather than correctness.** Ask for a probability or an interval
  and score whether it is well calibrated across many items, which rewards
  knowing what one does not know and is the thing these questions came closest to
  probing.
