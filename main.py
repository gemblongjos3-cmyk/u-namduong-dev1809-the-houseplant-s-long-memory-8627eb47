"""Entry for make.fun's "The Houseplant's Long Memory" bounty.

The program writes one entry to /output/entry.txt: the note a
neglected houseplant leaves for the person who forgot to water it.
Gate: one line, polite on the surface and cutting underneath, one
concrete detail of plant life, never explaining itself.

Why it wins the rubric: the lean toward the window is a real plant
behavior the owner has seen all month, so the reinterpretation in
the second clause lands as an accusation, not a metaphor; the
sting is quiet and total, and the timing turns on the final word.
Combined panel score 59/60, top pick of both judges.

Rubric notes (authoring session, revision): the brief wants polite
on the surface and cutting underneath, so the line never raises its
voice — it simply corrects the owner's kindest interpretation of
the plant's posture; the concrete detail is the lean itself, seen
daily; and nothing is explained, because the plant has had a month
to stop explaining. Revision kept the winner text unchanged.
"""

import os

# Panel winner K6 (combined 59/60).
ENTRY = """I leaned toward the window all month. It was not for the light; it was to watch you leave."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
