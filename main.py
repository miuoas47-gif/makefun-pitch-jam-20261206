#!/usr/bin/env python3
"""FOOD CHAIN FLIP: a four-line game pitch for make.fun's
The Hundred-Play Pitch Jam.

Running this file with no arguments writes the pitch to
$MAKEFUN_OUTPUT_DIR/entry.txt. The output is fixed text, so every
run produces byte-identical output.
"""

import os
import sys

PITCH = (
    "FOOD CHAIN FLIP\n"
    "Climb the food chain in sixty seconds: eat what's smaller, dodge "
    "what's bigger \u2014 every bite grows you one size, every mistake "
    "shrinks you back to plankton.\n"
    "You start as a minnow, gulp three shrimp, out-swim a hungry bass "
    "and snatch the golden krill before the tide turns.\n"
    "The chain, the predators and the tide shuffle every run, so no two "
    "climbs are the same, and your biggest catch is a score your friends "
    "chase in a one-tap rematch.\n"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
