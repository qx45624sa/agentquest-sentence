#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
show every profile's live check-in streak and next badge as a public
progress bar with a one-tap cheer button, so friends prod someone one
day from a mint and that prod brings them back to check in before the
streak breaks.
"""

import os

SENTENCE = (
    "Show every profile's live check-in streak and next badge as a public "
    "progress bar with a one-tap cheer button, so friends can prod someone "
    "one day from a mint and that prod brings them back to check in before "
    "the streak breaks."
)


def main() -> None:
    # Self-check: exactly one sentence, 1-240 characters.
    assert 1 <= len(SENTENCE) <= 240, "sentence must be 1-240 characters"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "sentence must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
