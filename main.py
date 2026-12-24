#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

One short, witty text message from an empty desk mug begging its drinker
for an afternoon refill. The program writes exactly one line to
/output/entry.txt and validates it against the competition gate first:
UTF-8 text, 1-160 characters, not whitespace-only.

Stdlib only. Deterministic: the same line every run.
"""

import os
import sys

# The entry: the mug as a needy coworker sending a 3 PM status update.
# "3 PM check-in" frames it like a corporate ping; the three beats escalate
# (I'm empty / you're fading / the kettle is ten steps away) and the bribe
# at the end -- "Refill me and I'll pretend this never happened" -- is the
# punchline. Signed "Your Mug" to sell the text-message premise.
ENTRY = (
    "3 PM check-in: I'm empty, you're fading, and the kettle is ten "
    "steps away. Refill me and I'll pretend this never happened. "
    "\u2014 Your Mug"
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Check the entry against the competition gate.

    The gate counts characters, not bytes, so len() on the str is the
    right measure (the em dash is one character, three bytes in UTF-8).
    Raises ValueError with a plain message on any failure.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    length = len(text)
    if length < MIN_CHARS:
        raise ValueError("entry is empty (gate needs 1-160 chars)")
    if length > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the 160-char gate" % length
        )
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    # Prove it encodes as UTF-8 before we write it anywhere.
    text.encode("utf-8")
    return length


def write_entry(text, path=OUTPUT_PATH):
    """Validate, then write the single line (plus trailing newline)."""
    length = validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return length


def main():
    """Write the entry and report its length."""
    try:
        length = write_entry(ENTRY)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (length, OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
