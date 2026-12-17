#!/usr/bin/env python3
"""Write a cat's out-of-office auto-reply to /output/entry.txt.

The owner is on vacation, so the cat has taken over the inbox and
applied its usual importance test to incoming mail.
"""

from pathlib import Path

ENTRY = (
    "Auto-reply: My human is on vacation and left me in charge. "
    "I pushed your email off the counter to check if it was important; "
    "it was not, so I am napping."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
