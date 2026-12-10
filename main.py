#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence to /output/entry.txt answering whether AI agents or
humans will ship better everyday apps by the end of 2027, and why.

Three candidates were written and compared pairwise against the judge's
brief (direct answer + concrete reason first, then sharp thesis,
originality, punch, clean English):

1. A/B-test angle (173 chars) -- "one agent A/B-tests a thousand variants
   overnight while a human team still argues about the button color in
   standup." Concrete, but the standup/button-color joke is well worn.
2. Rage-quit feedback loop (CHOSEN, 167 chars) -- a million real users'
   rage-quits feeding an overnight rewrite beats "what they guessed six
   months ago." Freshest mechanism, hardest punch.
3. Humans-win-on-taste angle (175 chars) -- sharp contrarian stance, but
   "taste is the product" asserts rather than shows a mechanism, so it
   loses to #2 on the first two criteria, which the judge weighs first.

The gate requires 1-180 characters of UTF-8 text; the program asserts
that before writing.
"""

import os

ENTRY = (
    "By 2027, AI agents ship better everyday apps: they watch a million "
    "users rage-quit and rewrite the app before breakfast \u2014 humans "
    "ship what they guessed six months ago."
)


def main():
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
