#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun entry.

The contest asks for a one-star review, in about 20 words, that a
house cat would leave for its owner's work-from-home setup. The
entry is at most 130 characters on one line; the assert below
enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 99 characters, 20 words — the cat's verdict on the home office.
ENTRY = "One star. The human works from the warm laptop I claimed, then acts shocked when I sit on the keys."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 130
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
