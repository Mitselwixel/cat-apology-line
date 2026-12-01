#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the housecat's one-sentence apology to /output/entry.txt.
Deterministic, standard library only, no input, no network, no randomness.
"""

import os

SENTENCE = (
    "I am sorry your coffee is all over the keyboard, "
    "but the cup was blocking my sunbeam, "
    "and I do not negotiate with furniture."
)


def main() -> None:
    # The sealed gate accepts 1 to 200 characters: fail loudly here
    # rather than shipping an entry the gate would refuse.
    if not 1 <= len(SENTENCE) <= 200:
        raise SystemExit(
            "entry must be 1-200 characters, got %d" % len(SENTENCE)
        )
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # The grader collects outputs as another user: the file must be
    # readable by everyone, and its directory traversable.
    os.chmod(path, 0o644)
    os.chmod(output_dir, 0o755)


if __name__ == "__main__":
    main()
