#!/usr/bin/env python3
"""Write one brutally honest 'Restart Required to Update' popup line.

The line: "Restart required: this update will take "just a minute" — the
same minute your 47 open tabs, your unsent email and your 6-hour download
have been waiting for since Tuesday." (gate 1-199 chars.)
"""
import os

LINE = (
    'Restart required: this update will take "just a minute" — the same '
    "minute your 47 open tabs, your unsent email and your 6-hour download "
    "have been waiting for since Tuesday."
)  # v2: the "just a minute" that has lasted since Tuesday.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
