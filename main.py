#!/usr/bin/env python3
"""Write Santa's excuse for delivering the wrong gift to entry.txt.

Deterministic, standard library only. The output directory is taken from
MAKEFUN_OUTPUT_DIR and defaults to /output, per the program/v1 harness.
"""

import os
from pathlib import Path

LINE = (
    "Ho ho ho, sorry \u2014 my mistake! Grandma got your skateboard, "
    "you got her denture cream, and she's refusing to swap back "
    "until she lands a kickflip."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
