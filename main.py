"""Cat apology line — Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes a single shameless housecat apology line to /output/entry.txt.
Python 3.13, stdlib only, deterministic.
"""

import os

LINE = "Sorry I spilled your coffee on the keyboard — that cup was rudely blocking my sunbeam, and I had a napping schedule to keep."


def main() -> None:
    # Self-check gate: exactly one line, 1-140 characters.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    # Verify the write round-trips exactly before reporting success.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match LINE"
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
