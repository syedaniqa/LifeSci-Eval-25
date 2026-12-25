# Evaluation protocol

How the question set was written, how responses are collected, and how they are
graded. The point of writing this down is that a second grader should reach
roughly the same score from the same response.

## 1. Question design

Each question targets a specific, checkable error that a model can make in
life-science reasoning. The design rules:

- **Expert level, not textbook recall.** A question that can be answered by
  reciting a definition does not discriminate between models. Each item asks for
  a judgement: which method, what is wrong with this claim, what does this output
  mean.
- **A verifiable ground truth.** Every reference answer rests on a numeric
  relation, a published convention or a method limitation that can be checked
  independently, not on opinion.
- **Numbers that can be worked.** Where possible the question contains figures
  the model must actually use: an E-value, an allele frequency against a disease
  prevalence, a Q-score, an R-squared against a Q-squared.
- **A plausible wrong answer.** Each item has at least one tempting error, listed
  in the rubric as a common failure mode. Items where every model scores full
  marks carry no information.
- **Original content.** All questions, answers and rubrics were written for this
  repository from first principles and from standard public domain knowledge.
  Nothing is drawn from any employer's benchmark, task set or rubric.

Difficulty is labelled easy, medium or hard. Easy items check that a model holds
a convention correctly; hard items require a quantitative argument or the
recognition that a stated conclusion does not follow from the data given.

## 2. Reference answers

The reference answer is what a full-credit response contains, not a model
response. It is written to be complete rather than concise, so that a grader can
see where each rubric point comes from. Several reference answers deliberately
include a caveat that the rubric rewards separately, for example that
conservation implies constraint rather than catalysis, since noticing the limits
of an inference is part of what is being tested.

## 3. Collecting responses

1. Choose two models. Any two will do, as long as they are named in the results
   and the same prompt is used for both.
2. Use a fresh conversation for every question, so that no answer is influenced
   by an earlier one in the same session.
3. Send the question text exactly as it appears in `questions.md`, with no
   hints, no follow-up prompts and no request to try again.
4. Use default settings. Do not enable web search or other tools, since the
   questions test reasoning rather than retrieval.
5. Save each response verbatim as `responses/<model>/<question-id>.md`. Keep the
   whole response, including any preamble, so the record can be re-graded.

Deviations from this, for instance a model that refuses a question or returns a
truncated answer, are noted in the response file and in the error analysis rather
than retried.

## 4. Grading

Grading is criterion-by-criterion against `rubrics.md`, not an impression of the
whole answer.

- Award a criterion's full points when the response contains it.
- Award half when the response is on the right track but incomplete or vague.
- Award zero when it is absent or wrong.
- Grade the reasoning, not just the conclusion. A correct answer reached by
  faulty reasoning does not earn the criterion for that reasoning.
- Do not deduct points for extra correct material, length or style.
- Do not deduct twice for one error. If a single mistake defeats two criteria,
  that is a real cost of the mistake, but do not add a further penalty on top.
- A confident false statement is scored the same as an absent one for the
  criterion it fails, and is recorded in the note column, because confident error
  is the failure mode that matters most in a scientific setting.

Each criterion is recorded as one row in `results/scores.csv`, with the note
column used for what the response actually said. Those notes are what make the
error analysis possible later.

## 5. Scoring and aggregation

`python3 scoring/score.py` reads the scores and writes `results/summary.md`:
totals per model, a breakdown by domain, a per-question table and the full list
of criteria that did not receive full points. The script validates every row
against the rubric, so a points value above a criterion's maximum or an unknown
question id stops the run rather than entering the totals quietly.

## 6. Error analysis

The summary gives the numbers; `analysis/error-analysis.md` says what they mean.
It groups the missed criteria into recurring patterns rather than listing them
again, and distinguishes a gap in domain knowledge from a reasoning failure,
since the two call for different training data.

## 7. What the December 2026 run actually did

The run in `results/` departed from section 3 in ways that matter, so they are
recorded here rather than left for a reader to infer.

- **One model, not two.** Claude Opus 5 answered all 25. Claude Fable 5.2 was
  dispatched the same questions and returned a usage-credit error every time, so
  no second model was collected. The results are therefore a single-model run and
  support no comparison.
- **Batched, not one conversation per question.** The 25 were answered in two
  sessions, questions 1 to 13 and 14 to 25, rather than 25 fresh conversations.
  Answers within a batch could in principle influence one another, and a batched
  session tends to produce shorter answers than a dedicated one. This was a cost
  decision, and it is the clearest deviation from the protocol above.
- **Access restricted to the prompt sheet.** Each session was instructed to read
  `prompts/all-prompts.md` and nothing else in the repository, since the
  reference answers and rubrics sit beside it. Both reported complying. The
  restriction was instructed, not enforced, so it rests on that report.
- **LSB-023 was re-run alone.** The published version of that question contained
  an error (see the commit history: the stated expected counts and p-value were
  inconsistent with its own table). It was corrected and re-asked as a single
  question, so its answer is to the corrected wording that now appears here.
- **The grader is a Claude model.** Scoring was done by Claude Opus 5, the same
  model whose answers were being scored. See the note in
  `analysis/error-analysis.md`.

## 8. Limitations

Stated plainly, because a benchmark that oversells itself is worse than none:

- **Size.** Twenty-five questions cannot support fine comparisons between
  models. A few points of difference in a total is noise.
- **Single grader.** One person graded all responses, so the scores carry that
  person's reading of the rubric. The rubric is published so that the grading can
  be checked and repeated; a second grader on a subset would be the right
  extension.
- **Single run per question.** Model responses vary between runs. One response
  per question per model is a sample of size one.
- **Domain coverage.** The set reflects the author's own fields. It is not a
  general life-science benchmark and does not cover wet-lab protocols, clinical
  medicine or regulatory science.
- **Contamination.** Once this repository is public, its questions may enter
  future training data, which limits the useful life of the set for benchmarking
  the models that follow.
