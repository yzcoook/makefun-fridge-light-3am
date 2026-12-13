"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line, spoken by the fridge light, to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable (local runs).
"""

import os

LINE = (
    "3 a.m.: I lit your sister's cold lasagna while you whispered "
    '"just evening the edges" — blame the cat at breakfast; '
    "cats don't use forks."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
