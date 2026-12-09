#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun entry.

Writes the winning one-liner to /output/entry.txt. Deterministic:
same bytes on every run, standard library only.
"""

import os

ENTRY = (
    "You snoozed me nine times, but one 'k' from your ex at 2:13 a.m. "
    "and suddenly we're both wide awake."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: UTF-8, one line, 1-200 characters, phone actually speaks.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    assert " me " in ENTRY or "we're" in ENTRY, "phone must speak in first person"
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
    ENTRY.encode("utf-8")  # raises if not encodable

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read back and verify exactly what the grader will see: the line,
    # one trailing newline, nothing else.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == (ENTRY + "\n").encode("utf-8"), "output bytes mismatch"


if __name__ == "__main__":
    main()
