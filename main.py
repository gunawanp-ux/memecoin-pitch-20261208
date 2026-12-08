"""One-Line Memecoin Pitch -- make.fun entry.

Writes the competition's one-sentence entry to /output/entry.txt.
The coin is invented and does not exist; the pitch sells it with a
completely straight face. $SNOOZE only pumps while you sleep, so for
once your portfolio works harder than you do.
"""

import os

ENTRY = (
    "$SNOOZE -- the memecoin that only pumps while you sleep, so you "
    "can finally wake up richer than when you went to bed."
)

MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    assert "\n" not in text, "entry must be a single sentence on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
