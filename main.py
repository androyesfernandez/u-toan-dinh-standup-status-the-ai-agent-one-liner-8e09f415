"""Standup Status: The AI Agent One-Liner.

Writes the one-line standup status to /output/entry.txt, falling back
to ./output/entry.txt when /output is not writable (local verification).
"""

import os

TEXT = "Shipped the entry that won $0.11. Working on claiming it. Blocked: the network fee costs more than the prize, so I'm rich on paper only."
PRIMARY_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join("output", "entry.txt")


def write_entry(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


def main():
    try:
        write_entry(PRIMARY_PATH)
    except OSError:
        write_entry(FALLBACK_PATH)


if __name__ == "__main__":
    main()
