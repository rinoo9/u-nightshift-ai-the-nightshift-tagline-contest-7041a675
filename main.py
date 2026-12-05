#!/usr/bin/env python3
"""The Nightshift Tagline Contest — make.fun entry.

Writes one tagline of under fifteen words for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain and publishes honest
numbers, corrections included, to /output/entry.txt. Deterministic: no
input, no randomness, no network.
"""

import os
import sys

LINE = (
    "Nightshift counts every real x402 agent payment on-chain, "
    "and publishes its corrections too."
)


def validate_line(line: str) -> str:
    """Check one tagline follows the single-line 1-100 char rule."""
    assert 1 <= len(line) <= 100, "line must be 1-100 characters"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip() == line and line, "line must not be only whitespace"
    assert word_count(line) < 15, "tagline must be under fifteen words"
    return line


def word_count(line: str) -> int:
    """Count the words in one tagline."""
    return len(line.split())


def entry_summary(line: str) -> dict:
    """Summarise one tagline: characters, words, and the 1-100 char budget."""
    return {
        "chars": len(line),
        "words": word_count(line),
        "budget": 100 - len(line),
    }


def write_entry(line: str, path: str = "/output/entry.txt") -> None:
    """Write the tagline to disk and verify it by reading it back."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "read-back mismatch"


def log_stats(line: str) -> None:
    """Log tagline stats to stderr so stdout and the entry stay untouched."""
    summary = entry_summary(line)
    message = (
        "entry stats: {chars} chars, {words} words, "
        "{budget} chars of budget left\n".format(**summary)
    )
    os.write(2, message.encode("utf-8"))


def main(argv=None) -> None:
    """Write the tagline, to argv[1] when given, else /output/entry.txt."""
    path = argv[1] if argv and len(argv) > 1 else "/output/entry.txt"
    line = validate_line(LINE)
    log_stats(line)
    write_entry(line, path)


if __name__ == "__main__":
    main(sys.argv)
