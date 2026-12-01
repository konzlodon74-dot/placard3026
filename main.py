"""Year-3026 museum wall card for an ordinary 2026 household object.

Flat curatorial register: names the object, states its habit, does not wink.
"""

import os

ENTRY = (
    "Electric kettle, domestic, 2026: the household filled this corded vessel "
    "with tap water, depressed one lever, and remained nearby until it "
    "switched itself off, a pause observed several times daily before tea "
    "could be made."
)


def main() -> None:
    text = ENTRY
    if not text or not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    count = len(text)
    if not 1 <= count <= 280:
        raise ValueError(f"entry must be 1 to 280 characters, got {count}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(count)


if __name__ == "__main__":
    main()
