"""The Fridge Texts at 3AM — one line, written to /output/entry.txt."""

import os

ENTRY = (
    "3:04am. fourth time you've opened me tonight, taken nothing. "
    "the leftovers think you're seeing another fridge."
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
