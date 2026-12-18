#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one line (<= 200 chars) to /output/entry.txt: the subject line
of a bug report where the reporter is obviously the one at fault.
"""
import os

TEXT = (
    "[Bug] App deleted all my files after I clicked 'Delete all my files' "
    "-- please fix this dangerous obedience immediately."
)
CAP = 200

# Revision guard: one unpadded subject line only, so the reporter's
# guilt is visible before anyone opens the ticket.
assert "\n" not in TEXT, "entry must stay a single line"
assert TEXT.strip() == TEXT, "no padding around the line"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
