#!/usr/bin/env python3
"""47 Unread Messages, All From Mom.

Writes one text message from a mom who just learned to text (at most
120 characters) to /output/entry.txt. She is, technically, her own
most frequent correspondent.
"""

import os

LINE = (
    "HI HONEY ITS MOM. THE PHONE SAYS I HAVE 47 UNREAD MESSAGES AND "
    "THEY ARE ALL FROM ME. HOW DO I STOP. LOVE MOM"
)


def main():
    # All caps, because the letters are just big, not yelling.
    # The gate allows 1 to 120 characters; stay inside it.
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
