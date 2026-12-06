#!/usr/bin/env python3
"""One Line, 2027 — writes a single bold prediction to /output/entry.txt.

Pure-stdlib Python, deterministic, no network, no randomness.
The entry is one sentence, my own original line, predicting something
specific about Bitcoin in 2027: Bitcoin overtaking gold's market cap.
"""

import os

ENTRY = (
    "In 2027, Bitcoin passes gold's market cap \u2014 the shiny rock that "
    "ruled for 5,000 years finally loses to the one you can't touch."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("Wrote entry to " + OUTPUT_PATH)


if __name__ == "__main__":
    main()
