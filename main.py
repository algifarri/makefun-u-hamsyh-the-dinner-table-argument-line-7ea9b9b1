#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one single-line unpopular food opinion to /output/entry.txt
(UTF-8, 110 Unicode code points, inside the 1-180 gate).
Deterministic, standard library only, no network, no input.

The line itself: putting cheese on everything is treated as a
personality trait at dinner tables, so the turn reframes it as a
confession -- the cook ran out of ideas halfway through dinner.
One sentence, a real unpopular opinion (cheese is beloved, so
attacking it starts an argument), instantly recognisable to
anyone who has sat through a meal where cheese was the answer
to every course, and short enough to land out loud. Local check:
`python3 main.py` writes the line byte-for-byte; 110 chars, 19 words.
"""

import os

LINE = (
    "Cheese on everything is not a personality, it's a confession "
    "the cook ran out of ideas halfway through dinner."
)


def main() -> None:
    # The grader mounts /output; create it defensively for local runs too.
    # LINE is exactly 110 Unicode code points: inside the 1-180 gate.
    # Fail loudly instead of shipping an invalid entry if it ever changes.
    assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
