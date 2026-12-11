#!/usr/bin/env python3
"""Write one brutally honest 'Restart Required to Update' popup line.

The line: "Restart required: we waited until your 40 unsaved tabs, your
half-written essay and your 3-hour render were all at their peak - then
picked this exact second to pull the plug." (gate 1-199 chars.)
"""
import os

LINE = (
    "Restart required: we waited until your 40 unsaved tabs, your "
    "half-written essay and your 3-hour render were all at their peak - "
    "then picked this exact second to pull the plug."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
