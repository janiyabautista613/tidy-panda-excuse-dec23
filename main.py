# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "The Funniest One-Line Excuse for Being
Late Because Your Cat Sat on Your Shoes".

Writes one line (152 characters, inside the 1-159 character gate) to
/output/entry.txt, where the sealed scorer and the head-to-head judge
read it.
"""

import os

ENTRY = (
    "Sorry, boss \u2014 my cat's loafed across both warm shoes, chin in my "
    "laces, purring as she slow-blinks 'no' to tuna, the sunny chair, and "
    "my 9 a.m. meeting."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write the one-line excuse to ``path`` as UTF-8, no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
