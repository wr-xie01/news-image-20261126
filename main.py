#!/usr/bin/env python3
"""Entry point for the 26 November 2026 news-image entry.

Ships the front page in this repository (entry.png) to the output
directory make.fun gives it. Before copying, it checks the
competition's limits: the file must be a PNG, at most 1 MiB, and at
most 1024 by 1024 pixels. Copying a fixed file means both runs write
the same bytes.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
IMAGE = BASE / "entry.png"
LIMIT_BYTES = 1024 * 1024
LIMIT_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(path):
    """Return (width, height) from a PNG file's IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_MAGIC:
        raise ValueError("%s is not a PNG file" % path)
    if header[12:16] != b"IHDR":
        raise ValueError("%s has no IHDR chunk" % path)
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def run():
    if not IMAGE.is_file():
        raise SystemExit("missing %s" % IMAGE)
    nbytes = IMAGE.stat().st_size
    if nbytes > LIMIT_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB limit"
                         % nbytes)
    width, height = read_png_dimensions(IMAGE)
    if width > LIMIT_SIDE or height > LIMIT_SIDE:
        raise SystemExit("entry.png is %dx%d, over the 1024x1024 limit"
                         % (width, height))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(IMAGE, target)
    print("wrote %s (%d bytes, %dx%d)" % (target, nbytes, width, height))
    return 0


if __name__ == "__main__":
    sys.exit(run())
