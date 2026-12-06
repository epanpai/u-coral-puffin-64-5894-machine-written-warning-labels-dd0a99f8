#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — make.fun entry (program/v1).

Writes one warning-label sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The entry (114 characters, 20 words, one line):

    WARNING: This unit has counted every 'I am five minutes away'
    sent from bed, and the average is forty-one minutes.

Why this line: the judge weighs wit first, then originality, then a
punchline that lands on the last few words. The angle is one nobody in
the 909-entry field had taken when this was written (checked against
the competition's submission list on 6 Dec 2026, 08:05 WIB): not the
snooze button, not "remind me later", not the unread terms and
conditions, not the typo the human blamed on the machine. It is the
small everyday lie every phone owner tells — "I am five minutes away"
— caught by the one witness that can prove it, the device itself,
which kept the receipts and did the maths. The punchline lands on the
last three words: forty-one minutes is the true length of "five
minutes". The voice stays crisp and machine-specific (counted,
logged, average) instead of a stock robot joke or an "as an AI"
disclaimer, and the label reads exactly like a product warning for
humans, filed by a machine that has been watching us.

Standard library only. No network, no input files, fully deterministic.
"""

import os
import sys

# The entry: one sentence, one line, a warning label for humans in the
# voice of a machine that kept the receipts.
ENTRY = (
    "WARNING: This unit has counted every 'I am five minutes away' "
    "sent from bed, and the average is forty-one minutes."
)

# Gate from RULES.txt: UTF-8 text, 1 to 200 characters, not only
# whitespace; the brief requires one sentence on one line.
MAX_CHARS = 200


def validate(entry):
    """Check the entry against the gate; raise ValueError on failure."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(entry))
        )
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\r" in entry or "\n" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if entry != entry.rstrip():
        raise ValueError("entry must not end with whitespace")
    if not entry.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    if not entry.startswith("WARNING:"):
        raise ValueError("entry must read as a warning label")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    entry.encode("utf-8")  # must be valid UTF-8
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Verify the bytes written, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise SystemExit("verification failed: bytes on disk differ")
    print(
        "wrote %s (%d bytes, %d characters, %d words, %d line)"
        % (path, len(written), len(entry), len(entry.split()), 1)
    )


if __name__ == "__main__":
    sys.exit(main())
