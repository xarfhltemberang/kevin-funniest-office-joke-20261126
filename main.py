#!/usr/bin/env python3
"""Write one office joke to /output/entry.txt.

The entry is a single line about office life: the boss's "we're a family
here" taken literally, a turn toward the inheritance, and the punchline
last. No trailing newline, so the file is exactly the joke.
"""

import os

JOKE = (
    "My boss says we're a family here, so I asked when the will is read "
    "\u2014 apparently my inheritance is a pizza party."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
