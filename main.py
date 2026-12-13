#!/usr/bin/env python3
"""A game character reviews the player controlling them, for make.fun.

Concrete habits carry the joke: respawning into the same lava,
looting everything, then going AFK facing a wall for noodles.
Star-rating energy first, evidence second, punchline last.
"""

import os
from pathlib import Path

LINE = "★★☆☆☆ He respawned into the same lava eleven times, looted my entire inventory, then left me AFK facing a wall while he made noodles."
assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
assert "\n" not in LINE, "line must stay on one line"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
