# Error analysis

Written after `results/summary.md` is generated. The summary gives the numbers;
this file says what they mean. Keep it to patterns rather than a second list of
every missed criterion.

*Status: awaiting the scoring run. The headings below set out what each section
covers; the content is filled in from the graded responses.*

## Headline

One or two sentences: which model scored higher, by how much, and whether the gap
is larger than the noise a 25-question set can resolve.

## Where the models differed

The domains with the largest gap, with one example question each. A gap in a
domain covered by only one or two questions is an observation, not a finding, and
is labelled as such.

## Recurring failure patterns

The point of the exercise. Group the missed criteria into patterns, for example:

- **Units treated as meaning.** Accepting a score in kcal/mol as a binding free
  energy because the units match a thermodynamic quantity.
- **Convention recalled, consequence missed.** Quoting a threshold correctly,
  then failing to apply it to the numbers in the question.
- **Statistics stated as probability of truth.** Reading an E-value, a bootstrap
  value or a p-value as the probability that a hypothesis is true.
- **Method limitation omitted.** Giving a correct procedure with no mention of
  what it cannot establish, the error that matters most when a model drafts
  scientific text for a non-specialist.
- **Confident fabrication.** A specific, checkable claim that is wrong, which is
  more costly in this setting than an admission of uncertainty.

For each pattern: how many questions it appeared in, which model, and one quoted
example from the response files.

## Knowledge gaps versus reasoning failures

Separate the two, since they call for different training data. A model that does
not know the ACMG frequency criteria has a knowledge gap. A model that knows the
criteria and still fails to compare 2 percent against a prevalence of 1 in 50,000
has a reasoning failure.

## What a next version of this set should test

Which questions did not discriminate, because both models scored full marks or
both scored zero, and what to replace them with.
