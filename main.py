#!/usr/bin/env python3
"""One line: why an AI agent opened 47 tabs to fix a single typo.

Writes a single funny reason (<=200 chars) to /output/entry.txt.
"""
import os

LINE = (
    "I opened 47 tabs to fix one typo \u2014 tab 12 blamed Dave, tab 31 "
    "found the typo in Dave's commit, and tab 47 just emailed Dave's "
    "manager the postmortem."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
