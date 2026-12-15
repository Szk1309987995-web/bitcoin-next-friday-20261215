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
    # Verify what was actually written: the gate refuses anything
    # outside 1-160 chars, so fail loudly here instead of silently
    # submitting an invalid entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert 1 <= len(written.rstrip("\n")) <= 160, "entry.txt outside 1-160 chars"
    assert written.rstrip("\n") == LINE, "entry.txt content mismatch"


if __name__ == "__main__":
    main()
