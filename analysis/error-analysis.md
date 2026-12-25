# Error analysis

Written from `results/summary.md` and the graded criterion notes in
`results/scores.csv`. Run of 25 December 2026.

## Headline

Claude Opus 5 scored **250 / 250, every criterion on every question**. No
criterion was missed, so there are no failure patterns to report. That is the
result, and the useful thing to say about it concerns the question set rather
than the model.

The second model was not run. Claude Fable 5.2 returned a usage-credit error on
every attempt, so this is a single-model run. A one-model result cannot compare
models, and nothing here should be read as a comparison.

## What a ceiling score means

A benchmark exists to separate stronger answers from weaker ones. At 250/250 this
set has no discriminating power against a current frontier model: every question
was inside its competence, so the scores carry no information about where its
limits lie. The honest conclusion is that **the set is calibrated too low for
frontier models**, and would need harder items before it could rank them.

That does not make it useless. The same set would still discriminate among
smaller or older models, among fine-tuned domain models, and among human
candidates, and the rubrics remain a working artefact regardless of who is
graded. But as written it measures a floor, not a ceiling.

## Where the answers went beyond the reference answers

More interesting than the score: in several places the responses were better than
the reference answers they were graded against. These are recorded because they
are corrections to this repository, not credits to the model.

- **LSB-011.** The question's premise states that a Vina score of -11.2 kcal/mol
  implies a low-picomolar Kd. The response pointed out that this is wrong on its
  own terms as well as conceptually: -11.2 kcal/mol corresponds to about 6 nM at
  298 K, and low picomolar would need roughly -15 to -16. The reference answer
  addressed only the conceptual error and missed the arithmetic one. The
  reference answer has been corrected; the rubric was deliberately **not**
  changed, because adding a criterion after seeing an answer is fitting the
  rubric to the response.
- **LSB-012.** The response raised symmetry-corrected RMSD: topologically
  equivalent atoms, such as the two oxygens of a carboxylate or a flipped phenyl
  ring, inflate RMSD when atoms are matched by index, so an uncorrected 3.4
  Angstrom can be a corrected 1.8. It also separated sampling failure from
  scoring failure by asking whether the near-native pose appears anywhere in the
  output ensemble. Neither point was in the reference answer; both belong there.
- **LSB-016.** The question asks whether the complex is stable, and the reference
  answer concludes that it is, with caveats. The response declined that
  conclusion: protein backbone RMSD, RMSF and radius of gyration are unchanged
  whether the ligand sits in the pocket or in bulk solvent, so the stability of
  the *complex* is not measured by any of the three observables given. That is
  the stronger position, and it means rubric criterion 4 of LSB-016, which awards
  a point for concluding the complex is stable, is **defective as written** and
  should be reworded in any next version.
- **LSB-004 and LSB-018.** Two additions worth keeping: that 40 orthologues are
  not 40 independent observations, so apparent conservation is partly a
  phylogenetic sampling artefact; and that three compounds fall in the right rank
  order by chance one time in six, so three points cannot establish that a method
  ranks.

## A note on the grader

One grader scored every response, and that grader is a Claude model scoring the
output of a Claude model. Both facts are limitations, and the second is a
conflict of interest that care alone does not remove. The defence offered here is
procedural rather than personal: the rubrics were written and published before
any response existed, grading was recorded criterion by criterion with a note
quoting what earned each point, and both the scores and the responses are in this
repository so that anyone can regrade them and disagree. A second, independent
grader on a subset is the obvious next step and has not been done.

## What a next version should test

All 25 questions failed to discriminate in this run, so the whole set is a
candidate for revision. Directions that look more promising:

- **Questions where the correct answer is to refuse the question.** LSB-016 was
  accidentally the most informative item precisely because its premise could not
  be answered from the data given. Items built deliberately that way, with a
  rubric that rewards declining, probe something the rest of the set does not.
- **Arithmetic carried over several dependent steps**, where a single slip
  changes the conclusion, rather than one conversion.
- **Conflicting evidence**, where two sound methods disagree and the answer has to
  weigh them, instead of one stated claim to be corrected.
- **Primary data rather than described data.** A real VCF record, a real
  validation report, a real trajectory summary, with the defect undescribed.
- **Longer chains of dependency**, where an early methodological choice quietly
  invalidates a later step, which is where real analyses fail.
