#!/usr/bin/env python3
"""One Word From Your Ex -- make.fun bounty entry.

The bounty asks for exactly one word: the word an ex would use to describe
you. A judge model reads two entries at a time and picks the funniest, most
painfully honest one.

This program holds that word in one readable place and writes it, as a single
UTF-8 line, to /output/entry.txt. It reads no clock, no randomness and no
network, so two runs on the same machine produce byte-identical output.

The word:
    "roommate" -- because that is what the ex actually calls you when asked
    to describe the relationship: two people splitting rent and a Netflix
    password, sharing a bed and nothing else.
"""

import os
import sys

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_NAME = "entry.txt"

# The gate: 1 to 24 characters of UTF-8 text, not only white space.
MAX_CHARS = 24

WORD = "roommate"


def one_word(text):
    """Strip the word and collapse inner white space the way the gate reads it."""
    return " ".join(text.split())


def passes_gate(text):
    """Mirror the grader's gate so a bad word never reaches /output."""
    if not text:
        return False, "the entry is empty"
    if len(text) > MAX_CHARS:
        return False, "the entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "the entry is not UTF-8 text"
    return True, ""


def main(argv):
    word = one_word(WORD)
    ok, why = passes_gate(word)
    if not ok:
        sys.stderr.write("gate: %s\n" % why)
        return 1

    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(word)
    except OSError as exc:
        sys.stderr.write("output: cannot write %s: %s\n" % (OUTPUT_NAME, exc))
        return 1

    sys.stdout.write("wrote %d bytes to %s\n" % (len(word.encode("utf-8")), OUTPUT_NAME))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
