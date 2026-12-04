#!/usr/bin/env python3
"""news-image-20261203: sum up 3 December 2026 world news in one image.

The entry image is bundled in this repository as entry.png. This program
simply copies it to /output/entry.png. It uses no network and is fully
deterministic: every run writes the exact same bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main() -> int:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
