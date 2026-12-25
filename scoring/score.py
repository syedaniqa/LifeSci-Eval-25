#!/usr/bin/env python3
"""Aggregate rubric scores into per-model, per-domain and per-criterion results.

Run from the repository root:

    python3 scoring/score.py            # the main 25-question set
    python3 scoring/score.py hard       # the hard tier in hard/

Inputs : data/questions.json
         results/scores.csv   (one row per question per criterion per model)
Outputs: results/summary.md, plus the same summary on stdout

scores.csv columns:
    question_id        LSB-001 ... LSB-025
    model              free-text label, e.g. model-a
    criterion_index    1-based position of the criterion in that question's rubric
    points_awarded     integer or half-point, never above the criterion's maximum
    note               optional, what the response said or missed

Only rows with a question_id and model present are read, so comment lines
beginning with '#' and blank lines are ignored.
"""

import csv
import json
import pathlib
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
TIER = sys.argv[1].strip("/") if len(sys.argv) > 1 else ""
BASE = ROOT / TIER if TIER else ROOT
QUESTIONS = BASE / "data" / "questions.json"
SCORES = BASE / "results" / "scores.csv"
SUMMARY = BASE / "results" / "summary.md"


def load_questions():
    with QUESTIONS.open(encoding="utf-8") as handle:
        items = json.load(handle)
    return {item["id"]: item for item in items}


def load_scores(questions):
    if not SCORES.exists():
        sys.exit(f"No score file at {SCORES}. Copy results/scores_template.csv first.")
    rows = []
    with SCORES.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            qid = (row.get("question_id") or "").strip()
            model = (row.get("model") or "").strip()
            if not qid or qid.startswith("#") or not model:
                continue
            if qid not in questions:
                sys.exit(f"Unknown question_id {qid!r} in scores.csv")
            try:
                idx = int(row["criterion_index"])
                awarded = float(row["points_awarded"])
            except (KeyError, ValueError):
                sys.exit(f"{qid}/{model}: criterion_index and points_awarded must be numbers")
            rubric = questions[qid]["rubric"]
            if not 1 <= idx <= len(rubric):
                sys.exit(f"{qid}: criterion_index {idx} outside 1..{len(rubric)}")
            cap = rubric[idx - 1]["points"]
            if awarded < 0 or awarded > cap:
                sys.exit(f"{qid}/{model} criterion {idx}: {awarded} outside 0..{cap}")
            rows.append(
                {
                    "qid": qid,
                    "model": model,
                    "index": idx,
                    "awarded": awarded,
                    "cap": cap,
                    "note": (row.get("note") or "").strip(),
                }
            )
    if not rows:
        sys.exit("No scored rows found in results/scores.csv")
    return rows


def pct(num, den):
    """One decimal unless the figure is exactly whole, so 149.5/150 does not read as 100%."""
    if not den:
        return "n/a"
    v = 100 * num / den
    return f"{v:.0f}%" if abs(v - round(v)) < 1e-9 else f"{v:.1f}%"


def build_summary(questions, rows):
    models = sorted({r["model"] for r in rows})
    by_model = defaultdict(float)
    by_model_max = defaultdict(float)
    by_domain = defaultdict(float)
    by_domain_max = defaultdict(float)
    by_question = defaultdict(float)
    by_question_max = defaultdict(float)
    missed = defaultdict(list)

    for row in rows:
        model = row["model"]
        domain = questions[row["qid"]]["domain"]
        by_model[model] += row["awarded"]
        by_model_max[model] += row["cap"]
        by_domain[(model, domain)] += row["awarded"]
        by_domain_max[(model, domain)] += row["cap"]
        by_question[(model, row["qid"])] += row["awarded"]
        by_question_max[(model, row["qid"])] += row["cap"]
        if row["awarded"] < row["cap"]:
            criterion = questions[row["qid"]]["rubric"][row["index"] - 1]["criterion"]
            missed[model].append((row["qid"], criterion, row["awarded"], row["cap"], row["note"]))

    out = ["# Results", ""]

    graded = {m: len({r['qid'] for r in rows if r['model'] == m}) for m in models}
    out += ["## Totals", "", "| Model | Questions graded | Score | Percent |", "| --- | --- | --- | --- |"]
    for model in models:
        out.append(
            f"| {model} | {graded[model]} of {len(questions)} | "
            f"{by_model[model]:g} / {by_model_max[model]:g} | "
            f"{pct(by_model[model], by_model_max[model])} |"
        )
    out.append("")

    domains = sorted({questions[r["qid"]]["domain"] for r in rows})
    out += ["## By domain", "", "| Domain | " + " | ".join(models) + " |",
            "| --- |" + " --- |" * len(models)]
    for domain in domains:
        cells = []
        for model in models:
            got = by_domain.get((model, domain), 0.0)
            cap = by_domain_max.get((model, domain), 0.0)
            cells.append(f"{got:g}/{cap:g} ({pct(got, cap)})" if cap else "-")
        out.append(f"| {domain} | " + " | ".join(cells) + " |")
    out.append("")

    out += ["## By question", "", "| Question | Topic | " + " | ".join(models) + " |",
            "| --- | --- |" + " --- |" * len(models)]
    for qid in sorted(questions):
        if not any((m, qid) in by_question_max for m in models):
            continue
        cells = []
        for model in models:
            cap = by_question_max.get((model, qid), 0.0)
            cells.append(f"{by_question.get((model, qid), 0.0):g}/{cap:g}" if cap else "-")
        out.append(f"| {qid} | {questions[qid]['topic']} | " + " | ".join(cells) + " |")
    out.append("")

    out += ["## Criteria missed", "",
            "Every criterion that did not receive full points, which is the raw material",
            "for the error analysis.", ""]
    for model in models:
        out += [f"### {model}", ""]
        if not missed[model]:
            out += ["No criteria missed.", ""]
            continue
        for qid, criterion, awarded, cap, note in sorted(missed[model]):
            line = f"- **{qid}** ({awarded:g}/{cap:g}) {criterion}"
            if note:
                line += f" — {note}"
            out.append(line)
        out.append("")

    return "\n".join(out) + "\n"


def main():
    questions = load_questions()
    rows = load_scores(questions)
    summary = build_summary(questions, rows)
    SUMMARY.parent.mkdir(exist_ok=True)
    SUMMARY.write_text(summary, encoding="utf-8")
    print(summary)


if __name__ == "__main__":
    main()
