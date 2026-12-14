"""What Your Phone Battery Really Thinks of You Wins.

Writes one short line, in the voice of a phone battery at its last 3%,
to /output/entry.txt (falling back to ./entry.txt).
"""

import os

LINE = (
    "Nine snoozed alarms, charger 'somewhere,' your ex's story twice "
    "— at 3%, I'm not dying. This is my notice."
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
    word_count = len([w for w in LINE.split() if w != "—"])
    print(f"{len(LINE)} characters, {word_count} words")


if __name__ == "__main__":
    main()
