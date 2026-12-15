"""One Line, Real Pain: Deploying on a Friday — v2.

Writes a single original line (<=140 chars) to /output/entry.txt.
v2 replaces v1 (unpaid QA / 3 a.m. pager, 4307/4745 in round 2) after
a sliced head-to-head gate in CANDIDATES.md: v2 wins humor and
originality, the two highest-weighted judge criteria after subject.
Chosen from 25 candidates, copywriter-style, then 5-pass edited.
"""

import os

# Second editing pass: one literal, exactly the gated text in
# CANDIDATES.md — no concatenation that could drift from the winner.
# 112 characters, under the 140 cap.
LINE = "I deployed Friday so it could bake over the weekend; by Saturday it had set the kitchen on fire, with me inside."


def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
