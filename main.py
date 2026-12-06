"""One-line roast of our own codebase.

Writes a single roast line (<= 180 characters) to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "Our utils.py has a 900-line do_everything() that takes 14 args, "
    "returns None, and the only comment inside is "
    "'TODO: fix before launch' \u2014 from 2019."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
