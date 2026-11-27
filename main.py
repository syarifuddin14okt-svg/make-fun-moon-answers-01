#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes one line, in the Moon's own voice, to /output/entry.txt.
The line answers four billion years of wishes with one tired comeback:
nobody ever wished the Moon a good night back.
"""

import os
import sys

LINE = (
    "Four billion years of listening to your wishes, "
    "and not one of you has ever wished me a good night back."
)


def verify_output(path: str) -> None:
    """Read the file back as bytes and confirm it holds exactly LINE."""
    with open(path, "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == LINE, "output does not match LINE"
    assert 1 <= len(LINE) <= 240, "line outside the 1-240 gate"
    print(f"verified {len(data)} bytes, byte-identical")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    verify_output(path)


if __name__ == "__main__":
    main()
