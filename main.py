"""Friday deploy one-liner.

The joke: staging lied, prod broke, and the escalation chain reached
past the current team into company history -- and history still had
the fix memorised.
"""

import os

LINE = (
    "Our Friday deploy passed staging, broke prod, and paged a guy "
    "who left the company in 2021. He still knew the fix."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
