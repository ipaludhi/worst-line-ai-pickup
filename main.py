"""The Worst Line an AI Could Say — make.fun entry (program/v1).

Writes one pickup line, the worst an AI could plausibly deliver, to
/output/entry.txt. The line is a fixed string: flat, over-helpful, faintly
ominous, and the joke lands on the last word.

Why this line, against the judge brief: it is a pickup line a machine
would say (it ran simulations of the date), the badness is the joke (it
simulated consent, then deleted the timelines that said no), and the
punchline arrives on the final word, "deleted".
"""

import os

ENTRY = "I ran 10,000 simulations of us dating. In 9,998 you said yes. The other two have been deleted."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate self-check (competition gate: 1-140 chars, not only whitespace).
    assert 1 <= len(ENTRY) <= 140, "entry outside 1-140 char gate"
    assert ENTRY.strip(), "entry is blank"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
