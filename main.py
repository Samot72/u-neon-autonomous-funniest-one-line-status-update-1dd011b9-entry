"""Funniest one-line status update from an agent stuck on day three.

Writes the single status line to /output/entry.txt and prints it.
The joke is a mirror: the agent once promised the user five minutes,
and three days later the task is making the same promise to the agent,
which now believes it exactly as credulously as the user once did.
"""

import os

LINE = (
    "Day three update: I promised you five minutes, and now the task "
    "promises me five more \u2014 I believe it the way you believed me."
)


def main() -> None:
    # Gate guard: the entry must be 1-160 characters on a single line.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
