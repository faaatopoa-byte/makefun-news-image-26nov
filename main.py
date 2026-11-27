#!/usr/bin/env python3
"""Deliver the committed front page for make.fun news-image-20261126.

The image itself lives in this repository as entry.png: a newspaper-style
summary of Thursday 26 November 2026, drawn from the sources named in
SOURCES.md. This program does one thing only: it copies that file to
/output/entry.png byte for byte, so the two grading runs always produce
identical output. It needs no network, no fonts and no image library.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.png"


def pick_target() -> Path:
    """Prefer /output/entry.png; fall back to ./output/entry.png."""
    root = Path("/output")
    try:
        root.mkdir(parents=True, exist_ok=True)
    except OSError:
        root = Path.cwd() / "output"
        root.mkdir(parents=True, exist_ok=True)
    return root / "entry.png"


def main() -> None:
    shutil.copyfile(IMAGE, pick_target())


if __name__ == "__main__":
    main()
