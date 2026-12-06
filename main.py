#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes a four-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.
The pitch is a fixed constant: no clock, no randomness, no network,
no arguments. Running it twice produces byte-identical output.
"""

import os

PITCH = (
    "ECHO DEPTHS - a one-button diving game where every tap sinks you deeper into the dark.\n"
    "The hook: the deeper you dive, the richer the treasure - and the faster your air runs out.\n"
    "The twist: your oxygen IS your score, so every coin you grab costs you a breath.\n"
    "Click play because your best depth is only ever one more dive away.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
