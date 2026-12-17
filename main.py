#!/usr/bin/env python3
"""Write one short excuse text for a boss after waking up two hours late.

The message follows the morning in order: the 7:00 alarm, the snooze,
the dreamed commute, the dreamed standup, and the 9:00 wake-up holding
a toothbrush like a microphone. It stays under 25 words and under the
180-character gate, and the program checks both limits before writing.
"""

import os
import sys

MESSAGE = (
    "sorry boss alarm 7:00, snoozed, dreamed my commute, "
    "dreamed the standup, woke at 9:00 holding my toothbrush "
    "like a microphone"
)

MAX_WORDS = 24
MAX_CHARS = 180


def validate(text):
    """Return a list of problems with the message, empty when it is fit."""
    problems = []
    if not text.strip():
        problems.append("message is empty")
    if len(text.split()) > MAX_WORDS:
        problems.append("message has more than %d words" % MAX_WORDS)
    if len(text) > MAX_CHARS:
        problems.append("message has more than %d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text or "\t" in text:
        problems.append("message must be a single line")
    if text != text.strip() or "  " in text:
        problems.append("message has stray spacing")
    return problems


def output_path():
    """Where the grader expects the entry text."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    problems = validate(MESSAGE)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")
    print(MESSAGE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
