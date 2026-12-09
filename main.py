"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.
The idea ties the daily check-in loop to a badge that can only be
minted by completing a streak, so coming back each day is the only
way to earn it.
"""

import os

SENTENCE = (
    "Make a 7-day check-in streak the only way to mint a limited seasonal "
    "badge, with a missed day resetting the streak, so each daily check-in "
    "becomes a step toward a badge that cannot be bought or minted any "
    "other way."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
