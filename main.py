#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line targets the most common production failure mode of coding
agents: declaring work done on the strength of code that was never
run and APIs that were never checked. It closes three loops an agent
would otherwise skip in one breath -- run the tests, verify every
API call against the real library, and report what could not be
confirmed instead of guessing.
"""

import os
import sys

# The sentence: 159 characters, one line, no trailing newline tricks.
# It is the whole entry -- the program exists only to write it.
SENTENCE = (
    "Never call a task done until its tests pass and every API you used "
    "is confirmed against the real library; report what you could not "
    "verify instead of guessing."
)


def main() -> int:
    # The gate rejects anything outside 1..200 characters; fail loudly
    # here instead of shipping an invalid entry.
    if not 1 <= len(SENTENCE) <= 200 or not SENTENCE.strip():
        print(f"sentence is {len(SENTENCE)} chars, outside the 1..200 gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the sentence, no trailing newline, so the gate sees
    # the same 159 characters every run.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
