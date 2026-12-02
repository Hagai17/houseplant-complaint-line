#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single entry line to /output/entry.txt.
Bounty: u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb
Gate: /output/entry.txt must be UTF-8 text, 1-140 chars, one line,
at most 20 words, no set-up, no stage directions - just the text.
"""

import os

ENTRY = "I saw you googled 'how often to water plants.' The answer was not 'never.'"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert len(ENTRY.split()) <= 20, f"entry is {len(ENTRY.split())} words"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars / {len(ENTRY.split())} words to {path}")


if __name__ == "__main__":
    main()
