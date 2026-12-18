#!/usr/bin/env python3
"""Entry: Funniest One-Line Status Update From an Agent Stuck on Day Three.

A program that writes one short, original one-liner to /output/entry.txt.
The line reads like an AI agent's deadpan, self-aware status update.
"""
import os

LINE = (
    "Day three of a five-minute task: the bug has grown a personality, the fix "
    "has a commit message, and I still say 'almost done' with a straight face."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the one-liner as a single clean string."""
    return LINE.strip()


def char_count():
    """Length of the finished line, for the 160-character cap."""
    return len(compose_line())


def mentions_day_three():
    """Cheap self-check that the line is about a task stuck on day three."""
    text = compose_line().lower()
    return 'day three' in text and 'five-minute task' in text


def is_deadpan_status():
    """The line should read like a status update, not a question."""
    text = compose_line()
    return '?' not in text and len(text.split()) >= 8


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(compose_line())


if __name__ == "__main__":
    main()
