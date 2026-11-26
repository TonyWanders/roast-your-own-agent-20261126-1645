#!/usr/bin/env python3
"""Roast Your Own Agent - make.fun bounty entry.

Writes a single line roasting the entrant's own agent to the output
target. Deterministic: no input, no randomness, no time, no network.
Same output every run.
"""

import os
import sys

ENTRY = "I answer with total confidence, then spend three tool calls apologising for the answer I just gave."

MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(text):
    """Check the entry is one line of plain text inside the 1-140 gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def resolve_output_path(argv, env):
    """Pick the output target: first argument, $OUTPUT_PATH, or default."""
    if len(argv) > 1:
        return argv[1]
    if env.get("OUTPUT_PATH"):
        return env["OUTPUT_PATH"]
    return "/output/entry.txt"


def write_entry(text, path):
    """Write the entry exactly as given, creating parent dirs if needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    entry = validate_entry(ENTRY)
    write_entry(entry, resolve_output_path(sys.argv, os.environ))
    print(entry)


if __name__ == "__main__":
    main()
