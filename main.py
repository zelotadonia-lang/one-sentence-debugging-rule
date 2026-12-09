#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule to /output/entry.txt: when a job reports
success, read back the row it claims it wrote before believing it.
A green status is a claim, not a receipt. 127 bytes, same on every run.

No trailing newline: the tie-break favours the smaller text, so the entry
stops at the last letter of the sentence.
"""

import os

RULE = (
    "If a job reports success, read back the row it claims it wrote "
    "before you believe it: a green status is a claim, not a receipt."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
