#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes one line (130 chars) to /output/entry.txt. Deterministic,
standard library only, no network, no input read.
"""

import os

LINE = "$46,900 — Bitcoin reclaims $46,000 by Friday after the $463M long-liquidation flush clears the leverage behind the break below it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
