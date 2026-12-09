#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say - make.fun entry, v2.

Writes the duel-winning one-liner to /output/entry.txt.
Standard library only; identical bytes on every run.
"""

import os

LINE = (
    "You bought me a case after the third drop. "
    "That's not protection, that's an apology with corners."
)
DEST = "/output/entry.txt"


def main():
    # Gate checks, mirroring the sealed scorer: UTF-8 text of 1-200
    # characters, not only whitespace, one line, phone speaking.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry length outside 1-200 gate"
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert " me " in LINE, "phone must speak in first person"
    LINE.encode("utf-8")

    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    # Read back and verify the exact bytes the grader will see.
    with open(DEST, "rb") as fh:
        assert fh.read() == (LINE + "\n").encode("utf-8")


if __name__ == "__main__":
    main()
