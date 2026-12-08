#!/usr/bin/env python3
"""Writes one line of advice for someone starting over to /output/entry.txt.

Deterministic: stdlib only, no network, no randomness, no time or date
dependence. Every run writes the exact same bytes.
"""

import os

LINE = "Pick one small thing you can finish before bed tonight, and let finishing it be your first proof."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
