#!/usr/bin/env python3
"""One Packet, One Genius Upgrade: write the winning one-liner to /output/entry.txt.

The line must be a single vivid sentence of at most 180 characters naming the
one real-world upgrade that turns instant noodles into a restaurant-grade bowl.
"""

import os

TRICK = "Crack an egg into the broth off the heat and swirl"
# Off the heat matters: the yolk emulsifies instead of scrambling, so the
# broth itself turns silky rather than gaining a boiled egg on top.
PAYOFF = "the yolk turns the soup silk, the noodles drink it"
PRICE = "a 30-cent packet eats like a $14 bowl"


def one_liner():
    return f"{TRICK} \u2014 {PAYOFF}, and {PRICE}."


def main():
    line = one_liner()
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars, gate is 1-180"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to entry.txt")


if __name__ == "__main__":
    main()
