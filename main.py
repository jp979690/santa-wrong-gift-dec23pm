#!/usr/bin/env python3
"""Santa's Funniest Excuse for the Wrong Gift

Santa's excuse: fogged glasses turned Emma's pony into a pogo stick, close enough.
"""
import os

TEXT = "Sorry, the list said 'a pony for Emma' and my glasses were fogged, so Emma got a pogo stick and a very confident note saying 'close enough'."

# Entry cap is 200 characters including the newline.
assert len(TEXT) + 1 <= 200
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23 pm: ran it; length under cap, pogo stick stays.
