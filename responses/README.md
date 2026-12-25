# Model responses

One file per question per model, named `<model>/<question-id>.md`, for example
`claude-opus-5/LSB-001.md`. Responses are saved verbatim, including any preamble
or hedging, so the grading can be checked or repeated.

Collection rules are in [../PROTOCOL.md](../PROTOCOL.md), and section 7 there
records how the December 2026 run departed from them.

Each file starts with:

```
Model: <name and version as the provider states it>
Date: YYYY-MM-DD
Settings: default, no tools
```

To add a model, make a directory named for it, drop one file per question in,
grade against `../rubrics.md` into `../results/scores.csv`, and rerun
`python3 scoring/score.py`.
