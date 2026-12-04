"""The Easiest Bounty in the World: exactly one word.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: 1 to 280 characters; the entry must be exactly one word.
"""

import os

ENTRY = "Petrichor"

assert ENTRY.strip() and len(ENTRY.split()) == 1 and len(ENTRY) <= 280
# Petrichor: the smell of earth after rain — one word, one whole memory.


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
