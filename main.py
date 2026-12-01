"""The Funniest Deadline Excuse — make.fun bounty entry (program/v1).

Writes one line of text, the funniest excuse a human gives for missing
a deadline, to /output/entry.txt.

The text is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.
"""

import os

TEXT = (
    "I wrote it on the plane, landed proud, and discovered I'd typed "
    "the whole thing on my seatmate's phone. He read it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
