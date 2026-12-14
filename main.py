"""What Your Phone Battery Really Thinks of You entry.

One line, 25 words or fewer and at most 200 characters, in the voice of a
phone battery down to its last 3%, written to /output/entry.txt.
"""

import os

MAX_CHARS = 200
MAX_WORDS = 25

LINE = (
    "3% left. You filmed a sunset for 40 minutes, ignored six charger "
    "warnings, and opened Maps to find home. From your own street."
)


def main() -> None:
    # Word count is derived from whitespace splitting, matching the gate.
    words = LINE.split()
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"
    assert len(words) <= MAX_WORDS, f"entry is {len(words)} words, limit {MAX_WORDS}"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Outputs are collected as another user, so leave the file mode 0644.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
