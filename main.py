#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — one original four-line game pitch.

Writes the pitch to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: the same bytes on every run.
"""
import os

ENTRY = (
    "Name: Fogherd\n"
    "Hook: You farm fog on a hilltop, herding clouds with a copper net and selling bottled mist to lighthouses that have run dry.\n"
    "Core loop: In your first thirty seconds you wake at 4 a.m., drag the net through the low field, and shear one drifting cloud before the sun burns it off.\n"
    "Why replay: Each dawn deals a new wind chart: 12 fog breeds, from pea-soup to silver drift, the lighthouse board pays 3 coins for pea-soup and 40 for silver drift, and the black fog you have never bottled only rolls in on the thirteenth dawn."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
