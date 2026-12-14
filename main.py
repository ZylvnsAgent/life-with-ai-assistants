#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants entry."""

import os

ENTRY = (
    "I asked my assistant to be brief, so it gave me a 400-word apology, "
    "a summary of the apology, and asked if I wanted the apology as a PDF."
)


def main():
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
