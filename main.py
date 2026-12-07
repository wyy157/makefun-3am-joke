#!/usr/bin/env python3
"""The 3AM Bounty Joke - make.fun entry.

Writes a single line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt (1-140 characters, one line, UTF-8).
"""
import os

ENTRY = "At 3am, my bounty-hunting agent finally won $2 \u2014 then spent $40 of compute celebrating."


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
