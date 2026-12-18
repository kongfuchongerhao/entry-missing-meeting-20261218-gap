#!/usr/bin/env python3
"""Entry for "The Funniest Excuse for Missing a Meeting".

The joke: every system meant to get the speaker into the room --
calendar, alarm, conscience -- instead held a meeting of its own,
about the speaker, without the speaker. The excuse is itself
another meeting that was missed.

Running this writes the one-line entry to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""
import os
import sys

# The three no-shows' accusers, in escalating order of guilt.
ATTENDEES = ["my calendar", "alarm", "and conscience"]

LINE = (
    "Sorry I missed the meeting: "
    + ", ".join(ATTENDEES)
    + " held an intervention about me, and I wasn't invited."
)

LIMIT = 180


def check(line):
    problems = []
    if "\n" in line:
        problems.append("entry must be a single line")
    if not 1 <= len(line) <= LIMIT:
        problems.append(f"length {len(line)} outside 1..{LIMIT}")
    if "intervention" not in line:
        problems.append("the turn is missing")
    if not line.endswith("I wasn't invited."):
        problems.append("the punchline must land last")
    return problems


def main():
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
    print(f"({len(LINE)} chars, written to {target})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
