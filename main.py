"""One-star review of Planet Earth, v2.

Writes one original single-line review to /output/entry.txt.
Standard library only, offline, Python 3.13.
"""

import os

LINE = "Tried to move out. Mars is frozen, Venus is on fire, and both are run by the same landlord. Renewed the lease. One star."


def check(line):
    """The bounty wants one plain-text line of 1-159 characters."""
    if len(line) < 1 or len(line) > 159:
        raise ValueError("entry must be 1-159 characters, got %d" % len(line))
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")


def run():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    run()
