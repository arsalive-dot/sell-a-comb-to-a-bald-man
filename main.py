#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line (<= 199 characters) to /output/entry.txt.
Stdlib only. The line is a dead-straight market-stall pitch: it names the
comb, gives a price, and lets the humour come from the mismatch itself,
with the laugh landing in the last few words.
"""

import os
import stat

LINE = (
    "For nine dollars this tortoiseshell comb is yours, and it works "
    "overtime: it combs the hair you have, grooms the moustache you grew "
    "to compensate, and buffs your scalp to a mirror shine."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
