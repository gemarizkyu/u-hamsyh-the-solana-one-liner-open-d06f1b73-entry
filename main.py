#!/usr/bin/env python3
"""The Solana One-Liner Open — make.fun bounty entry.

A small deterministic program: it writes a single line of copy pitching
Solana to someone who has never used the network, to /output/entry.txt.

No wall clock, no randomness, no network, no model calls — the same input
always produces the same byte-identical output, so two runs match exactly.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. This line is well inside that cap.
"""

import os

# The one-liner. Why this line, against the judge's brief (most important first):
# 1. On-subject for Solana itself: it names something real the network does
#    well — moving money across the world fast and cheap — not a coin, a
#    price, or a promised return.
# 2. Specific and a little surprising: "under a second" and "less than a
#    penny" are concrete numbers, not a slogan any chain could use.
# 3. Short and repeatable: one breath, a rhythm a reader could repeat to
#    a friend, with the familiar pain (three-day wait, fifteen-dollar wire
#    fee) as the contrast.
# 4. Plain reading for people outside crypto: no jargon at all — no TPS,
#    no finality, no wallets, no gas — just money, seconds, and pennies.
ONE_LINER = (
    "Solana moves money across the world in under a second for less than "
    "a penny \u2014 no three-day wait, no fifteen-dollar wire fee."
)


def main() -> None:
    # Self-check against the gate before writing: 1 to 200 characters and
    # not only white space. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(ONE_LINER) <= 200 or not ONE_LINER.strip():
        raise SystemExit("one-liner fails the 1-200 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exactly the line, no trailing newline, so the file's character
    # count is the line's character count and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ONE_LINER)


if __name__ == "__main__":
    main()
