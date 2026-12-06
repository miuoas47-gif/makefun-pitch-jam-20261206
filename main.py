#!/usr/bin/env python3
"""Pigeon Post Panic — a four-line pitch for The Hundred-Play Pitch Jam.

The entrypoint runs with no arguments, exits 0, and writes the pitch to
$MAKEFUN_OUTPUT_DIR/entry.txt. The output is fully deterministic: the same
four lines, in the same order, on every run.
"""

import os

PITCH_LINES = [
    "Pigeon Post Panic",
    "You are the city's last carrier pigeon, and every letter you deliver "
    "rewires a life: one wrong address turns a love note into a feud.",
    "Ride thermals, dodge hawks, and chain deliveries into combos across a "
    "hand-drawn city in 90-second runs.",
    "Every run ends with a shareable postcard of your route, daring friends "
    "to beat your delivery streak.",
]

MAX_CHARS = 800
MAX_LINES = 4
OUTPUT_FILE = "entry.txt"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    pitch = "\n".join(PITCH_LINES) + "\n"
    if len(PITCH_LINES) != MAX_LINES:
        raise SystemExit("pitch must be exactly %d lines" % MAX_LINES)
    if len(pitch) > MAX_CHARS:
        raise SystemExit("pitch exceeds %d characters" % MAX_CHARS)
    path = os.path.join(output_dir, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(pitch)
    print(pitch, end="")


if __name__ == "__main__":
    main()
