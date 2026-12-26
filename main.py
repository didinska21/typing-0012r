#!/usr/bin/env python3
"""Typing Dots, Then Nothing: write the one-line entry to /output/entry.txt."""

import os

ENTRY = "He typed, stopped, typed, stopped — I've now eaten both emergency biscuits I keep in my desk for bad news, so this better be bad."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
