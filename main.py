"""What Your Phone Battery Really Thinks of You Wins.

Writes one short line, in the voice of a phone battery at its last 3%,
to /output/entry.txt (falling back to ./entry.txt).
"""

import os

LINE = (
    "Nine snoozed alarms, max brightness, your ex's story twice "
    "— at 3%, I'm not dying, I'm resigning."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(f"{len(LINE)} characters, 16 words")


if __name__ == "__main__":
    main()
