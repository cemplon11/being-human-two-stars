#!/usr/bin/env python3
"""Funniest one-line review of being human, star rating included."""

import os

LINE = (
    "Would not buy: it leaks, it aches, it needs eight hours offline "
    "nightly, and the knees make weather forecasts at thirty "
    "\u2014 \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"entry line out of gate: {len(LINE)} chars"
    assert len(LINE.split()) <= 25, f"too many words: {len(LINE.split())}"
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
