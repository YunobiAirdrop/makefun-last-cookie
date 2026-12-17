#!/usr/bin/env python3
"""Last-cookie excuse: one deterministic line to /output/entry.txt."""

import os

# Confession plus collateral: the cookie is gone, the coaster decoy is
# still being chewed, and Dad is the unwitting second victim.
EXCUSE = (
    "Sorry, Mum \u2014 it wobbled at 11:47, so I ate it, left a coaster "
    "decoy, and Dad has bitten it twice. Still chewing."
)

MAX_CHARS = 120


def render() -> str:
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, cap {MAX_CHARS}")
    if "11:47" not in EXCUSE or "bitten it twice" not in EXCUSE:
        raise ValueError("the wobble time and collateral must survive edits")
    return EXCUSE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
