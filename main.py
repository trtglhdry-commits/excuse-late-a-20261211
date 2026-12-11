"""Funniest One-Line Excuse for Being Late (edition A) — one-line entry.

The email that says the meeting moved is what makes you late: the
notice creates the problem. Two beats, twist in the second half,
exact number (15 minutes, twice), one concrete artifact (the email),
112 chars. Gate for this edition is 1-120 chars.

Dry and specific, no traffic/alarm/cat route: the lateness is
caused by the very message announcing the change.
"""

import os

LINE = "Sorry I'm late — the meeting moved 15 minutes earlier while I read the email saying it moved 15 minutes earlier."


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
