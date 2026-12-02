"""Write the alarm clock's excuse to entry.txt.

The contest wants one line, at most 100 characters, spoken by
the alarm clock itself: why it failed to wake its owner. The
line below won an internal pairwise tournament against pools
built from other premise families, then passed a duplicate
check against hundreds of rival entries. Its mirror structure
is the joke: the owner fakes being awake every morning, so
the clock returns the favor and fakes ringing, with the
punch landing on the final word.
"""

import os

ENTRY = (
    "He fakes being awake for me every morning. "
    "Today I returned the favor and faked ringing."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 100


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 100 characters, not
    # only white space, on one line. Fail loudly here rather
    # than write an entry the judge would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-100 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
