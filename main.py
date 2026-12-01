"""One-Star Reviews of Planet Earth.

Writes a single original one-star review of Planet Earth to
/output/entry.txt. Python 3.13, standard library only, runs offline.
"""

import os

LINE = "Moved in Tuesday. The tap water is 97% salt, the heating breaks every January, and the landlord blames the tenants. One star."


def validate(line: str) -> None:
    """The bounty wants one plain-text line, 1-159 characters."""
    if not 1 <= len(line) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(line)}")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
