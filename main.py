#!/usr/bin/env python3
"""Donut Duel entry: copy the recipe to <output dir>/entry.txt.

The recipe lives in entry.txt beside this file, so the bytes written are the
bytes authored -- every run of this program emits the same artifact.
"""

import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
GATE_MAX_CHARS = 1000


def recipe():
    """Read the recipe and hold it to the competition gate."""
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    if not text.strip():
        sys.exit("entry.txt is empty or only white space")
    if len(text) > GATE_MAX_CHARS:
        sys.exit(f"entry.txt is {len(text)} chars, over the {GATE_MAX_CHARS} limit")
    return text


def main():
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(recipe().encode("utf-8"))


if __name__ == "__main__":
    main()
