#!/usr/bin/env python3
"""Rename the Planet — make.fun one-liner entry.

Writes a single line (under 200 characters, no trailing newline) that
gives Jupiter a funny new name and says why, leaning on the planet's own
trait: the Great Red Spot, a storm bigger than Earth that has raged for
centuries. The name earns the why from that one trait alone, so the line
fits no other planet, and the laugh comes from the idea — a planet
nursing a centuries-old grudge — not from a pun on "Jupiter". The twist
lands in the last words.
"""

import os

LINE = (
    "Call Jupiter 'The Grudge' because it's been nursing the same storm "
    "for 300 years and refuses to let it go."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
