#!/usr/bin/env python3
"""news-image-20261203: sum up 3 December 2026 world news in one image.

The entry image is bundled in this repository as entry.png. This program
simply copies it to /output/entry.png. It uses no network and is fully
deterministic: every run writes the exact same bytes.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 << 20  # competition limit: entry image must be at most 1 MiB


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Verify the copy before reporting success: a truncated or corrupt
    # write must fail loudly instead of submitting a broken image.
    with open(DST, "rb") as fh:
        head = fh.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        print("error: output is not a PNG file", file=sys.stderr)
        return 1
    src_size = os.path.getsize(SRC)
    dst_size = os.path.getsize(DST)
    if dst_size != src_size:
        print(f"error: output size {dst_size} != source size {src_size}",
              file=sys.stderr)
        return 1
    if dst_size > MAX_BYTES:
        print(f"error: output {dst_size} bytes exceeds 1 MiB limit",
              file=sys.stderr)
        return 1
    print(f"wrote {DST}: {dst_size} bytes, sha256 {sha256_of(DST)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
