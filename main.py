#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Entry for the make.fun bounty
u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.

The picture lives beside this file as entry.png (JPEG bytes, which the
gate accepts: a whole PNG or JPEG, at most 1 MiB, 1024 by 1024). This
program verifies the picture's header and size, then writes it to
/output/entry.png for the judge. Standard library only, no network.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1_048_576  # 1 MiB gate cap
EXPECTED = (1024, 1024)


def png_size(data):
    """Return (width, height) if data starts with a PNG IHDR, else None."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def jpeg_size(data):
    """Return (width, height) from the first JPEG SOF segment, else None."""
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the dimensions
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + seg_len
    return None


def image_size(data):
    return png_size(data) or jpeg_size(data)


def main():
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over the 1 MiB gate cap")
    size = image_size(data)
    if size != EXPECTED:
        sys.exit(f"entry.png is {size}, expected {EXPECTED}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Copy the exact verified bytes: what was checked is what is judged.
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT}: {size[0]}x{size[1]}, {len(data)} bytes")
    print("the cat was never anywhere near it")


if __name__ == "__main__":
    main()
