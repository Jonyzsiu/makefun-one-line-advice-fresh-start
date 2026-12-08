"""One Line, Anyone: Advice for a Fresh Start -- make.fun entry.

One line of advice for someone starting over: keep one small promise to
yourself today, because a promise kept is the fastest proof that starting
over works. It is actionable today, warm rather than lecturing, and specific
about how a fresh start actually rebuilds trust in yourself -- one kept
promise at a time, not a grand resolution.

Usage:
    python3 main.py                 # writes to /output/entry.txt
    OUTPUT_DIR=/tmp/out python3 main.py
"""

import os
import sys

# The entry: one sentence, 104 characters, plain words, no worn phrases
# about journeys, chapters or silver linings. The em dash splits the line
# into the advice (make the promise) and the reason to believe it (keeping
# it is the proof), so it reads as something kind said to a person in a
# hard moment, and is short enough to tape to a mirror.
ENTRY = (
    "Keep one small promise to yourself today "
    "\u2014 a kept promise is the fastest proof that starting over works."
)

MAX_CHARS = 120


def validate(text):
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 120 characters, not only white
    space, as a single line of advice for someone starting over.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
