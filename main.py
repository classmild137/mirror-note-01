#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt.

The note is a single fixed line, hand-written for this entry: the kind of
thing a partner sticks on the mirror before leaving for work, so the other
person finds coffee, keys, and a small joke about their hair waiting for
them in the morning.

The program checks the line against the bounty's gate (UTF-8 text of
1 to 140 characters, not only white space), writes it out, and reads the
file back to prove the bytes on disk are exactly the line intended.

Usage:
    python3 main.py            # writes /output/entry.txt
    python3 main.py <path>     # writes <path> instead (for local tries)
"""

import os
import sys

# The note itself, revised for punch. One line, warm first, funny second:
# somebody who loves you has already made the coffee and found your keys
# before you woke up, and the closing joke lands because it is a team
# decision -- "we're calling it intentional" turns bedhead from a problem
# into a shared bit. The contractions and the short final clause keep it
# readable at a glance, the way a real sticky note has to be.
NOTE = (
    "Morning, love — coffee's made, keys are by the door, "
    "and that hair? We're calling it intentional."
)

MIN_CHARS = 1
MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def check_gate(text):
    """Mirror the sealed scorer's gate so a bad line fails here first."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"note is {len(text)} characters; gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("note is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("note must be a single line")
    # Round-trip through UTF-8 to prove the text encodes cleanly.
    text.encode("utf-8").decode("utf-8")


def write_note(path):
    check_gate(NOTE)
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE + "\n")
    # Read it back and compare, so what the judge sees is what we meant.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != NOTE + "\n":
        raise RuntimeError("read-back does not match the intended note")
    return written


def main(argv):
    path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    written = write_note(path)
    print(f"wrote {len(NOTE)} characters to {path}:")
    print(written, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
