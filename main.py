#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes a single vivid sentence to /output/entry.txt: the one real
kitchen upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The upgrade: fry the dry noodle cake in hot oil before boiling it.
Toasting dried noodles in oil (the fideo trick) browns the strands,
builds a nutty aroma, and gives the finished bowl a depth no packet
seasoning alone can reach — then the noodles finish in their own
broth, drinking the toast back in.
"""

import os

SENTENCE = (
    "Fry the dry noodle cake in hot oil until it crackles golden and "
    "smells of toasted hazelnuts, then drown it in its own broth for "
    "a bowl with real restaurant depth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
