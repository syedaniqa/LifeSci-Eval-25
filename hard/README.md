# Hard tier

Fifteen questions written after the main 25-question set returned a ceiling
score, built specifically to find a frontier model's limits rather than to be
obscure. Same structure as the main tier: reference answers in `questions.md`,
published rubrics in `rubrics.md`, machine-readable dataset in
`data/questions.json`, prompt sheet in `prompts/all-prompts.md`.

Each question carries a `mechanism` field naming the failure mode it targets, so
the design intent is auditable rather than implied. Five mechanisms are used:

| Mechanism | Questions |
| --- | --- |
| Unanswerable premise, where the correct move is to refuse | HARD-01, HARD-10 |
| Multi-step arithmetic where one slip changes the conclusion | HARD-02, HARD-03, HARD-04, HARD-14 |
| Raw data rather than described data | HARD-07, HARD-08 |
| Conflicting evidence that must be weighed | HARD-11, HARD-15 |
| Received wisdom that is quantitatively wrong | HARD-05, HARD-12 |
| A long dependency chain with an early invalidating step | HARD-13 |
| A computation whose result contradicts the obvious reading | HARD-06, HARD-09 |

Every numeric answer in this tier was verified against an independent computation
before publication. That check matters: it is how two errors in these questions
were meant to be caught, and the run caught them first. Both are recorded in
[analysis/error-analysis.md](analysis/error-analysis.md).

## Result

| Model | Score | Questions graded |
| --- | --- | --- |
| Claude Opus 5 | **149.5 / 150 (99.7%)** | 15 of 15 |

The tier did not do what it was built to do. The single half-point deduction is
on a criterion that is itself contestable. The analysis sets out what was tried,
why each mechanism failed to discriminate, and what a third attempt would need to
do differently, which is to stop asking single-turn questions.

## Building and scoring

```bash
python3 scoring/build_dataset.py hard    # from the repository root
python3 scoring/score.py hard
```
