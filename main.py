"""One Line, Real Pain: Deploying on a Friday.

Writes a single original line (<=140 chars) to /output/entry.txt.
The line was chosen from 22 candidates in CANDIDATES.md, gated sliced
by the judge criteria: humor, originality, recognisability, concision.
"""

import os

# Second editing pass: kept the line at 94 chars (concision slice) and
# made it one literal so the shipped text is exactly what was gated in
# CANDIDATES.md — no concatenation that could drift from the winner.
LINE = "A Friday deploy turns your weekend into unpaid QA, with bug reports delivered by 3 a.m. pager."


def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
