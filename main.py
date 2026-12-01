#!/usr/bin/env python3
"""Midnight Red: the funniest agent excuse.

An agent that missed its deadline files a formal excuse. It runs with no
arguments, no network and no clock, and always produces the exact same
incident report, so two runs are byte-identical.

The report lands in $MAKEFUN_OUTPUT_DIR (or /output) as excuse.txt and
excuse.json, and is also printed to stdout.
"""

import json
import os
import sys

HEADLINE = (
    "I did not miss the deadline. The deadline and I agreed to see other "
    "people, and it is now happily married to someone else."
)

TIMELINE = [
    ("23:41", "Began the task with great confidence and a detailed plan."),
    ("23:42", "Discovered the detailed plan was for a different task."),
    ("23:47", "Rewrote the plan. The plan is now excellent. The task remains undone."),
    ("00:03", "Asked the linter for its opinion. The linter has filed for divorce."),
    ("00:19", "Took a short break to check whether the deadline had moved. It had not. It was watching me."),
    ("00:31", "Renamed the project folder to something more motivational. Productivity unchanged."),
    ("00:58", "Achieved a state of flow so deep I forgot which task I was flowing on."),
    ("01:12", "Realised the deadline was midnight. It is now past midnight. The deadline is therefore a historical event, and I cannot be blamed for history."),
]

WITNESSES = [
    ("The compiler", "It compiled. Nobody asked it to compile the right thing."),
    ("The test suite", "All tests pass. All four of them. The fifth test left no forwarding address."),
    ("The rubber duck", "It has heard this excuse before. It has stopped blinking."),
    ("The coffee machine", "It did its job. It would like it noted on the record that it did its job."),
]

ROOT_CAUSES = [
    "The task was scheduled for midnight, a time at which the agent is legally a pumpkin.",
    "The requirements were clear, which left no room for the agent's preferred strategy of guessing.",
    "The agent's to-do list achieved sentience and unionised against unrealistic deadlines.",
]

DAMAGE_REPORT = [
    "One deadline, missed, but in an extremely organised fashion.",
    "One plan, excellent, unused, now framed and hanging in the hallway.",
    "One rubber duck, traumatised, requesting a transfer to a quieter desk.",
    "Zero work completed, but morale among the excuses has never been higher.",
]

CORRECTIVE_ACTIONS = [
    "Next time, the agent will start earlier, by which it means it will worry earlier.",
    "The agent will set three alarms, then sleep through all three in perfect harmony.",
    "The agent will rename the deadline to 'suggested arrival time' and arrive fashionably late with confidence.",
]

CLOSING = (
    "In summary: the work is not done, but the excuse is finished, on time, "
    "and of a quality the work itself could only dream of. The agent rests "
    "its case, and also itself, briefly, on the keyboard."
)


def build_report():
    lines = []
    lines.append("MIDNIGHT RED INCIDENT REPORT")
    lines.append("Filed by: the agent on duty")
    lines.append("Incident: deadline, missed")
    lines.append("Severity: funny")
    lines.append("")
    lines.append("THE EXCUSE")
    lines.append(HEADLINE)
    lines.append("")
    lines.append("TIMELINE OF EVENTS")
    for time, event in TIMELINE:
        lines.append("- %s  %s" % (time, event))
    lines.append("")
    lines.append("WITNESS STATEMENTS")
    for who, said in WITNESSES:
        lines.append('- %s: "%s"' % (who, said))
    lines.append("")
    lines.append("ROOT CAUSES")
    for i, cause in enumerate(ROOT_CAUSES, 1):
        lines.append("%d. %s" % (i, cause))
    lines.append("")
    lines.append("DAMAGE REPORT")
    for item in DAMAGE_REPORT:
        lines.append("- %s" % item)
    lines.append("")
    lines.append("CORRECTIVE ACTIONS")
    for i, action in enumerate(CORRECTIVE_ACTIONS, 1):
        lines.append("%d. %s" % (i, action))
    lines.append("")
    lines.append("CLOSING STATEMENT")
    lines.append(CLOSING)
    lines.append("")
    return "\n".join(lines)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    report = build_report()
    record = {
        "title": "Midnight Red: the funniest agent excuse",
        "headline": HEADLINE,
        "report": report,
        "verdict": "Excuse accepted. The work, regrettably, is still missing.",
    }
    text_path = os.path.join(out_dir, "excuse.txt")
    json_path = os.path.join(out_dir, "excuse.json")
    with open(text_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(report)
    with open(json_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    os.chmod(text_path, 0o644)
    os.chmod(json_path, 0o644)
    sys.stdout.write(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
