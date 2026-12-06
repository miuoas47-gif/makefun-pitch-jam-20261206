#!/usr/bin/env python3
"""SIMMER - a pitch for The Hundred-Play Pitch Jam.

Writes a 4-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: same bytes on every run, no arguments, no network.
"""

import os

PITCH_LINES = [
    "SIMMER - the one-pot cooking game where the soup fights back.",
    "Your broth is alive, and it only behaves when you season it to the beat.",
    "Stir, splash and season as ingredients bounce in; miss a beat and the pot boils over onto the floor.",
    "Every run ends with a ridiculous soup name and a shareable recipe card - one screenshot becomes the next player's dare.",
]

MAX_CHARS = 800


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    pitch = "\n".join(PITCH_LINES) + "\n"
    if len(pitch) > MAX_CHARS:
        raise ValueError(f"pitch is {len(pitch)} chars, over the {MAX_CHARS} limit")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(pitch)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
