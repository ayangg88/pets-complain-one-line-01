#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

A cat complains about its human in a single line, and the program
writes that line to /output/entry.txt. Standard library only.
"""

import os

LINE = "I pushed your glass off the table to test gravity. It passed. You failed, and now you're mopping."


def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
