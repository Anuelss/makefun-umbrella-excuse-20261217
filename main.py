#!/usr/bin/env python3
"""Write one funny line: the umbrella's excuse for vanishing in the rain.

The joke is a breakup, not a disappearance. The umbrella has left its
owner for the coat rack, and the grievances are all things only an
umbrella suffers: being opened indoors, being held up against a gust
until its ribs flip inside-out, and being parked wet in a bucket.
The coat rack wins because he simply holds it.
"""

import os

LINE = (
    "I didn't vanish \u2014 I left you for the coat rack: he never opens me "
    "indoors, duels a gust till my ribs flip inside-out, or leaves me "
    "dripping in a bucket like a mop with abandonment issues."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    # Read the entry back and prove it satisfies the brief before
    # finishing: exactly one non-empty line, at most 280 characters,
    # no links. A failed check raises instead of shipping a bad entry.
    with open(output, encoding="utf-8") as handle:
        written = handle.read()
    lines = [part for part in written.splitlines() if part.strip()]
    assert len(lines) == 1, "entry must be exactly one line"
    assert 1 <= len(lines[0]) <= 280, "entry must be 1-280 characters"
    assert "http" not in lines[0].lower(), "entry must not contain a link"


if __name__ == "__main__":
    main()
