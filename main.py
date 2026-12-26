"""Funniest One-Line World Prediction for 2030 - make.fun entry, v2.

Writes one line to /output/entry.txt.
Gate: UTF-8 text of 1 to 180 characters, not only white space.
Judge, in order: (1) a funny yet eerily plausible prediction about
everyday life in 2030, not a generic slogan; (2) eerie plausibility;
(3) wit; (4) quotability; (5) originality. Length alone does not
count.

V1 (couples' AIs apologizing) fell from round 1 to round 2, so v2
changes angle completely: low-tech paper as the private channel in
an AI-gadget field. Draft first written (candidate #24 of 30, see
CANDIDATES.md):
"In 2030, teenagers will pass paper notes in class because it's
the only chat no adult can screenshot."

Second pass (5-pass edit, head-to-head gate in CANDIDATES.md): the
draft states the privacy reversal but has no punchline. "Folded"
makes the object visible, "screenshotted" names the exact modern
fear, and the teacher reading it aloud restores the old classroom
punishment as the twist - eerie plausibility first, then wit and
quotability, per the judge's order. The "only ... only" mirror
makes the reversal repeatable. Final line is candidate #30, 133
characters, inside the 180-character gate.
"""

import os

LINE = (
    "In 2030, teenagers will pass folded paper notes in class, "
    "the only chat that can't be screenshotted - only read aloud "
    "by the teacher."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 180, len(line)
    assert line.strip() and "\n" not in line
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
