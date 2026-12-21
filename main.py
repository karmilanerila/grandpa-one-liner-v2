"""Write Grandpa's one-line text to /output/entry.txt."""

import os

LINE = (
    "That 4-minute voice note was my pocket. You now know I sing to the "
    "tomatoes and owe Marlene $6. The tomatoes are thriving. "
    "Forget the $6 part."
)


def main() -> None:
    assert LINE.strip()
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
