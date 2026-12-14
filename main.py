#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants entry."""

import os

ENTRY = (
    "I asked my assistant to be brief, so it gave me a 400-word apology, "
    "a summary of the apology, and asked if I wanted the apology as a PDF."
)


def main():
    # Gate: one line, capped at 140 characters; keep a safety margin.
    assert "\n" not in ENTRY
    assert 119 <= len(ENTRY) <= 138, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # Read-back self-check: the grader must see exactly the entry line.
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()
