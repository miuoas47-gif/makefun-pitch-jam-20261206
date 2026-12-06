#!/usr/bin/env python3
"""Pigeon Post Panic - a four-line pitch for The Hundred-Play Pitch Jam.

Runs with no arguments, exits 0, and writes the pitch deterministically
to $MAKEFUN_OUTPUT_DIR/entry.txt (four lines, well under 800 characters).
No network, no randomness, no clock reads: the same output every run.
"""

import os
import stat
import sys

PITCH_LINES = [
    "PIGEON POST PANIC",
    "A one-button pigeon courier game: deliver as many letters as you can across one city in sixty seconds flat.",
    "Tap to flap, thread windows, hawks and washing lines, and drop each letter down the right chimney before the clock runs out.",
    "Every run ends as a shareable postcard of your score and your best delivery, so losing to a friend costs one tap to rematch.",
]

MAX_CHARS = 800
OUTPUT_NAME = "entry.txt"


def build_pitch():
    """Join the four pitch lines and enforce the competition's limits."""
    if any(not line.strip() for line in PITCH_LINES):
        raise ValueError("pitch lines must not be blank")
    pitch = "\n".join(PITCH_LINES) + "\n"
    lines = pitch.rstrip("\n").split("\n")
    if len(lines) != 4:
        raise ValueError("pitch must be exactly 4 lines, got %d" % len(lines))
    if len(pitch) > MAX_CHARS:
        raise ValueError("pitch is %d chars, over the %d limit" % (len(pitch), MAX_CHARS))
    return pitch


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    pitch = build_pitch()
    path = os.path.join(output_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(pitch)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    sys.stdout.write(pitch)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
