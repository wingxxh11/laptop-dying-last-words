#!/usr/bin/env python3
"""Entry program for 'The Funniest One-Line Thing Your Laptop Said
Before Dying'.

Writes one line (at most 120 characters, English) to
/output/entry.txt: a dying laptop at 1% battery bargaining for its
life, promising to give up its two most hated habits — and cutting
off mid-plea as the screen goes dark.
"""
import os
from pathlib import Path

LINE = (
    "WAIT — 1%? I can change. I'll close Spotify. "
    "I'll stop updating at 3 a.m. Please—"
)


def main():
    # Sealed-scorer gate: 1-120 UTF-8 characters, one line, not blank.
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE and LINE.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
