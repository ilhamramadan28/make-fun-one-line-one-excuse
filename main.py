#!/usr/bin/env python3
"""One Line, One Excuse: write one funny excuse for a delayed game."""

import os

EXCUSE = (
    "We're delaying the game again because the hero's horse has "
    "unionised, and until the stable agrees to weekends off, "
    "nobody in the open world is going anywhere."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One clean sentence, no trailing newline: the gate counts characters.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, len(text)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
