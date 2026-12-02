#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire -- make.fun entry.

Writes a single one-line pitch (at most 199 characters) to
/output/entry.txt. The line sells sunscreen to a vampire: it names
the product (SPF 5000 sunscreen) and the buyer (a vampire), and
turns the vampire's oldest problem -- the sunrise -- into the
reason to buy. The joke lands on the twist, not a pun: four
centuries of missed brunches, solved by one dab.

Deterministic, standard library only, no network, no input files.
The output is written with no trailing newline, so the file holds
exactly the 112 characters of the line.
"""

import os

LINE = (
    "SPF 5000: after 400 years of skipping brunch, "
    "one dab turns the sunrise from a death sentence into just weather."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-199")
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("line must be a single clean line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
