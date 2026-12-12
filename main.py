#!/usr/bin/env python3
"""Write one loading-screen tip for real life to /output/entry.txt.

The tip treats turning thirty as a difficulty unlock: a sneeze is no
longer a harmless animation, it is a random event rolled against a back
that offers no save point to reload from. Fake-helpful loading voice,
second person, one clean turn.
"""

import os

TIP = (
    "Tip: Stretch before sneezing after thirty; your back is now "
    "a random-event generator with no save point."
)


def check(tip):
    words = tip.split()
    assert 1 <= len(words) <= 25, len(words)
    assert 1 <= len(tip) <= 160, len(tip)
    assert "\n" not in tip and "\r" not in tip
    assert tip.strip() == tip and tip
    assert tip.isascii() and tip.endswith(".")
    assert tip.count(".") == 1  # one sentence, as the brief asks
    tip.encode("utf-8")
    return tip


def main():
    tip = check(TIP)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(tip)


if __name__ == "__main__":
    main()
