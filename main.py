"""Write the alarm clock's excuse to entry.txt.

The contest wants one line, at most 100 characters, spoken by
the alarm clock itself: why it failed to wake its owner. The
first version of this entry, a mirror joke about faked
ringing, placed mid-field in round 2. The line below replaced
it after a fresh pairwise tournament against the round 2
board and the strongest rival entries: the owner sleepwalked
at 3 a.m. and locked the clock in the fridge, and the clock
did its job anyway, ringing beside the milk where no one
could hear it. The cause is physical, the picture lands on
the first read, and the punch closes on the final word.
"""

import os

ENTRY = (
    "You sleepwalked at 3 and locked me in the fridge. "
    "I rang beside the milk."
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
