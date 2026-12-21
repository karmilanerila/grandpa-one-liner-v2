"""Grandpa pocket-dial entry: emit the chosen text line."""

from pathlib import Path

POCKET_NOTE = (
    "That 4-minute voice note was my pocket. You now know I sing to the "
    "tomatoes and owe Marlene $6. The tomatoes are thriving. "
    "Forget the $6 part."
)
DESTINATION = Path("/output/entry.txt")


def emit() -> int:
    # Gate guard: one message, 1-200 characters, never blank.
    text = " ".join(POCKET_NOTE.split())
    if not 1 <= len(text) <= 200:
        raise ValueError(f"gate length failed: {len(text)}")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text + "\n", encoding="utf-8")
    return len(text)


if __name__ == "__main__":
    emit()
