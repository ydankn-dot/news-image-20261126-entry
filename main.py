#!/usr/bin/env python3
"""news-image-20261126 entrypoint.

Copies the pre-drawn front page (entry.png) to the output directory.
Standard library only, no network, no clock: the output is byte-identical
on every run because the input file never changes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "entry.png"), dest)
    os.chmod(dest, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
