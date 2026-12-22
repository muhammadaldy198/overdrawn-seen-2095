"""Write the three-hundred-fifteenth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My branch manager read your text at counter, told 30 accounts, "
    "and now I'm overdrawn seen."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
