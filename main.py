"""make.fun entry: What Your Empty Mug Texts You at 3 PM.

Writes one short, witty text message — written in the first person by an
empty desk mug to its drinker at 3 PM, begging for an afternoon refill —
to /output/entry.txt.

The line is deterministic: the same message on every run, so the two
grading runs the house performs agree byte for byte.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. The message below is 133 characters.
"""

import os
import sys

# The entry: one text message from the empty mug, signed by the mug.
# Voice: deadpan, a little needy, doing its drinker a favour by not
# telling anyone how bad the 3 PM slump has got. The twist lands on the
# last words — the mug flips the power dynamic and offers to pretend
# the whole sorry scene never happened, if only it gets refilled.
MESSAGE = (
    "3 PM check-in: I'm empty, you're fading, and the kettle is ten "
    "steps away. Refill me and I'll pretend this never happened. "
    "\u2014 Your Mug"
)


def check_gate(text):
    """Mirror the house gate: 1-160 UTF-8 characters, not only whitespace."""
    if not text or text.strip() == "":
        raise ValueError("entry is empty or only whitespace")
    encoded = text.encode("utf-8")
    if len(text) > 160:
        raise ValueError("entry is %d characters, over the 160 cap" % len(text))
    return len(text), len(encoded)


def write_entry(path="/output/entry.txt"):
    """Write the message to the grading output path and report its size."""
    length, byte_len = check_gate(MESSAGE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE)
    print("wrote %s (%d chars, %d bytes)" % (path, length, byte_len))
    return path


def main(argv=None):
    """Entry point: write the mug's text; exit non-zero if the gate fails."""
    argv = list(sys.argv[1:] if argv is None else argv)
    # An optional output path override keeps local testing easy without
    # touching the grading path; the grader runs with no arguments.
    path = argv[0] if argv else "/output/entry.txt"
    try:
        write_entry(path)
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
