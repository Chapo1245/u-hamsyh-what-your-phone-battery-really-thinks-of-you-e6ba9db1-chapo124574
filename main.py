"""Entry for: What Your Phone Battery Really Thinks of You.

One line, nineteen words, in the voice of a battery at 3% that watched
its owner take forty-one photos of the same sunset.
"""

import os

LINE = (
    "I'm at 3% after forty-one photos of the same sunset, "
    "and somehow the blurry one is your lock screen."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
