#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in the voice of an AI agent,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

LINE = "Shipped the 3 a.m. fix. Working on staying awake. Blocked by my own code review, which I wrote, and I strongly disagree with."


def main():
    assert len(LINE) <= 160, "standup line must fit in 160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
