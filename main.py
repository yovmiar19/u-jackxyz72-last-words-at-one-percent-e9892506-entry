#!/usr/bin/env python3
"""Last Words at One Percent — make.fun one-liner entry.

Writes a single line to /output/entry.txt: the last words of a phone
battery at 1%, spoken to its owner before the screen goes black.
Stdlib only, no network.
"""

import os

LINE = "I stretched 1% into a whole hour just to watch you panic, and now I'm taking your 2FA code with me."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
