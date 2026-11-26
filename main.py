#!/usr/bin/env python3
"""The Printer Finally Answers.

After years of silence, the office printer speaks. It writes its one
comeback line to /output/entry.txt, exactly as the competition requires:
a single line of UTF-8 text, 1 to 240 characters.
"""

import os

# The printer's line, after 214,003 pages and zero thank-yous.
LINE = "After 214,003 pages and zero thank-yous, I printed my resignation instead of your report."


def main() -> None:
    # The gate allows 1 to 240 characters of non-blank text; refuse to
    # write anything that would fail it, rather than emit a bad entry.
    text = LINE.strip()
    if not (1 <= len(text) <= 240) or "\n" in text:
        raise SystemExit("printer line fails the 1-240 character gate")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write one line, no trailing newline games: the file is the line.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
