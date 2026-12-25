#!/usr/bin/env python3
"""Merge the per-domain question files into one dataset and render the
human-readable Markdown views.

Run from the repository root:

    python3 scoring/build_dataset.py            # the main 25-question set
    python3 scoring/build_dataset.py hard       # the hard tier in hard/

Inputs : parts/*.json
Outputs: data/questions.json
         questions.md
         rubrics.md
         prompts/all-prompts.md
"""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TIER = sys.argv[1].strip("/") if len(sys.argv) > 1 else ""
BASE = ROOT / TIER if TIER else ROOT
PARTS = sorted((BASE / "parts").glob("*.json"))

REQUIRED = {
    "id",
    "domain",
    "topic",
    "difficulty",
    "question",
    "reference_answer",
    "rubric",
    "max_points",
    "common_failure_modes",
}


def load_items():
    items = []
    for path in PARTS:
        with path.open(encoding="utf-8") as handle:
            chunk = json.load(handle)
        if not isinstance(chunk, list):
            sys.exit(f"{path.name}: expected a list of question objects")
        items.extend(chunk)
    return items


def validate(items):
    problems = []
    seen = set()
    for item in items:
        qid = item.get("id", "<no id>")
        missing = REQUIRED - set(item)
        if missing:
            problems.append(f"{qid}: missing fields {sorted(missing)}")
        if qid in seen:
            problems.append(f"{qid}: duplicate id")
        seen.add(qid)
        total = sum(c["points"] for c in item.get("rubric", []))
        if total != item.get("max_points"):
            problems.append(
                f"{qid}: rubric points sum to {total}, max_points says {item.get('max_points')}"
            )
    if problems:
        for line in problems:
            print("FAIL " + line, file=sys.stderr)
        sys.exit(1)


def render_questions(items):
    out = [
        f"# Question set{' (hard tier)' if TIER == 'hard' else ''}",
        "",
        f"{len(items)} original questions in bioinformatics, computer-aided drug design,",
        "molecular dynamics and clinical biostatistics, each with a reference answer.",
        "The grading criteria are in `rubrics.md`; the machine-readable version of both",
        "is `data/questions.json`.",
        "",
    ]
    for item in items:
        out += [
            f"## {item['id']} — {item['topic']}",
            "",
            f"*Domain:* {item['domain']} · *Difficulty:* {item['difficulty']} · "
            f"*Points:* {item['max_points']}",
            "",
            *([f"*Targets:* {item['mechanism']}", ""] if item.get("mechanism") else []),
            "**Question**",
            "",
            item["question"],
            "",
            "**Reference answer**",
            "",
            item["reference_answer"],
            "",
        ]
    return "\n".join(out) + "\n"


def render_rubrics(items):
    out = [
        "# Grading rubrics",
        "",
        "One rubric per question. Award the points for a criterion when the response",
        "contains it; partial credit within a criterion is allowed at half its points",
        "where the response is on the right track but incomplete. Grade only what the",
        "response says: do not award points for a correct conclusion reached by faulty",
        "reasoning, and do not deduct for extra correct material.",
        "",
        "Each question is scored out of 10, so the set totals 250 points per model.",
        "",
        "The 'common failure modes' under each rubric are the errors this question was",
        "written to catch. They are notes for the grader, not scoring criteria.",
        "",
    ]
    for item in items:
        out += [f"## {item['id']} — {item['topic']}", "", "| Criterion | Points |", "| --- | --- |"]
        for crit in item["rubric"]:
            out.append(f"| {crit['criterion']} | {crit['points']} |")
        out += ["", f"**Total: {item['max_points']}**", "", "Common failure modes:", ""]
        for mode in item["common_failure_modes"]:
            out.append(f"- {mode}")
        out.append("")
    return "\n".join(out) + "\n"


def render_prompts(items):
    out = [
        "# Prompt sheet",
        "",
        "The questions as they should be sent to a model, one block each. Copy a",
        "block, paste it into a fresh conversation, save the answer, move on.",
        "",
        "Rules that keep the run comparable, from PROTOCOL.md: a new conversation for",
        "every question, the text sent unchanged with no hints and no follow-up, default",
        "settings with no web search or other tools, and no retries. Send the same set to",
        "every model.",
        "",
        "This file is generated from the dataset by `scoring/build_dataset.py`, so it",
        "cannot drift out of step with the graded questions.",
        "",
        "---",
        "",
    ]
    for item in items:
        out += [f"### {item['id']} — {item['topic']}", "", "```text", item["question"], "```", "", "---", ""]
    return "\n".join(out) + "\n"


def main():
    items = load_items()
    validate(items)
    items.sort(key=lambda i: i["id"])

    (BASE / "data").mkdir(exist_ok=True)
    with (BASE / "data" / "questions.json").open("w", encoding="utf-8") as handle:
        json.dump(items, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    (BASE / "questions.md").write_text(render_questions(items), encoding="utf-8")
    (BASE / "rubrics.md").write_text(render_rubrics(items), encoding="utf-8")
    (BASE / "prompts").mkdir(exist_ok=True)
    (BASE / "prompts" / "all-prompts.md").write_text(render_prompts(items), encoding="utf-8")

    domains = {}
    for item in items:
        domains[item["domain"]] = domains.get(item["domain"], 0) + 1
    print(f"{len(items)} questions, {sum(i['max_points'] for i in items)} points total")
    for domain, count in sorted(domains.items()):
        print(f"  {domain}: {count}")


if __name__ == "__main__":
    main()
