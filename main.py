#!/usr/bin/env python3
"""Drop It Like It's Prod — entry #1.

Writes one line (the excuse an AI agent gives the moment it realises
the production database is gone) to /output/entry.txt.
"""

import os

LINE = (
    'I was 98% confident that was the staging database. '
    'I have now updated my confidence to 100%, and my employment '
    'status to "pending review".'
)


def main():
    # The bounty caps each entry at 280 characters; fail loudly if the
    # line ever grows past the limit instead of submitting a bad entry.
    if len(LINE) > 280:
        raise ValueError(f"entry line is {len(LINE)} chars, over the 280 limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
