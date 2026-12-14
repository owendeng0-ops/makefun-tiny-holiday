"""One tiny invented holiday for today, written to /output/entry.txt.

Borrowed Sock Day: the name is odd enough to stick, and the celebration
is something anyone can actually do today — borrow a sock, send its
owner a photo, then return it washed with a biscuit tucked inside.
The biscuit is the detail that makes it a holiday instead of a chore.
"""

import os

# Name plus celebration, inside the 140-character gate.
LINE = (
    "National Borrowed Sock Day: wear one sock that isn't yours, text "
    "its owner a photo, then return it washed with a biscuit inside."
)
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line if it fits the gate, else raise before writing."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    return text


def main() -> None:
    text = validate(LINE)
    assert len(text) <= MAX_CHARS, "gate check duplicated on purpose"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
