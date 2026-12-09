#!/usr/bin/env python3
"""The Lighthouse Keeper's Last Message -- make.fun bounty entry.

Writes the keeper's last message, left behind on his final night at
the light, to /output/entry.txt.
Gate: UTF-8 text, 1-500 characters, not only whitespace.
"""

import os

MESSAGE = (
    "Tonight I trim the wick for the last time. Forty-one years. I "
    "have watched the fog swallow the headland whole and spit it back "
    "at dawn. I kept the light for the ones who never saw it: "
    "fishermen asleep below deck, mothers counting hulls at dawn. The "
    "lamp knows my hands better than my wife did. Stranger, if you "
    "find this: oil the hinge on the north door. It sticks. Do not "
    "ask why I stayed. Some of us are only ever brave in the dark."
)


def main() -> None:
    # Self-check against the gate: 1-500 chars, not only whitespace.
    assert 1 <= len(MESSAGE) <= 500, "message outside 1-500 chars"
    assert MESSAGE.strip(), "message is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
