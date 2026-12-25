"""Funniest One-Line World Prediction for 2030 — make.fun entry.

Writes one line to /output/entry.txt.
Gate: UTF-8 text of 1 to 180 characters, not only white space.
Judge, in order: (1) a funny yet eerily plausible prediction about
everyday life in 2030, not a generic slogan; (2) eerie plausibility;
(3) wit; (4) quotability; (5) originality. Length alone does not count.

Draft first written (candidate #21 of 30, see CANDIDATES.md):
"In 2030, your AI will write the apology, your partner's AI will
accept it, and you'll both stay mad."

Second pass (5-pass edit, head-to-head gate in CANDIDATES.md): the
draft kept the joke on drafting, the familiar part. Cutting
"write/accept" for "apologize and forgive each other" outsources the
forgiveness too, and "the humans will stay mad in person" turns the
leftover grudge physical — eerie plausibility first, then wit and
quotability, per the judge's order. Final line is candidate #30,
100 characters, inside the 180-character gate.
"""

import os

LINE = (
    "In 2030, couples' AIs will apologize and forgive each other, "
    "and the humans will stay mad in person."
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
