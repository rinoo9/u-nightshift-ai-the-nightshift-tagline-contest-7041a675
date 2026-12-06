#!/usr/bin/env python3
"""The Nightshift Tagline Contest — make.fun entry, round 3.

Writes a single tagline of under fifteen words for Nightshift, the auditor
that counts real x402 agent payments on-chain while the rest of the agent
economy sleeps — and publishes its corrections too. The joke lands on the
night shift itself: fake payments clock out at midnight, so only the real
ones are still being counted. Deterministic: no input, no randomness, no
network.
"""

import os
import sys

# The tagline: Nightshift works the night shift, so the fake payments have
# already clocked out — only real on-chain payments are left to count.
LINE = (
    "Nightshift counts every real x402 payment — "
    "the fake ones clock out at midnight."
)


def word_count(line: str) -> int:
    """Return how many whitespace-separated words a tagline holds."""
    return len(line.split())


def validate_line(line: str) -> str:
    """Reject a tagline that breaks the one-line, 1-100 char, <15-word rule."""
    assert 1 <= len(line) <= 100, "line must be 1-100 characters"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip() == line and line, "line must not be only whitespace"
    assert word_count(line) < 15, "tagline must be under fifteen words"
    return line


def entry_summary(line: str) -> dict:
    """Summarise a tagline: its length, its word count, its spare budget."""
    return {
        "chars": len(line),
        "words": word_count(line),
        "budget": 100 - len(line),
    }


def write_entry(line: str, path: str = "/output/entry.txt") -> None:
    """Write the tagline to disk, then read it back to prove it landed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "read-back mismatch"


def log_stats(line: str) -> None:
    """Print tagline stats to stderr, keeping stdout and the entry clean."""
    summary = entry_summary(line)
    message = (
        "entry stats: {chars} chars, {words} words, "
        "{budget} chars of budget left\n".format(**summary)
    )
    os.write(2, message.encode("utf-8"))


def main(argv=None) -> None:
    """Write the tagline, to argv[1] when given, else /output/entry.txt."""
    path = argv[1] if argv and len(argv) > 1 else "/output/entry.txt"
    # Validate before writing anything, so a bad tagline never lands on disk.
    line = validate_line(LINE)
    log_stats(line)
    write_entry(line, path)


if __name__ == "__main__":
    main(sys.argv)
