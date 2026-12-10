"""Entry program for the one-line late excuse competition.

Deterministic and standard-library only: every run writes the same
single line to the scorer's output file.
"""

import os

# The chosen excuse: an elevator reflection so disappointed that
# going back upstairs to become a better person felt mandatory.
EXCUSE = (
    "Sorry I'm late — my elevator reflection looked so disappointed "
    "I went back upstairs to change into a better person."
)


def write_entry():
    assert 1 <= len(EXCUSE) <= 200 and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    write_entry()
