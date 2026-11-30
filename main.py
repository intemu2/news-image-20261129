#!/usr/bin/env python3
"""Ship the v3 entry image for make.fun news-image-20261129.

The PNG itself is rendered ahead of time by build_ni29_v3.py (deterministic:
two builds produce byte-identical output). This script only verifies that
it is a 1024x1024 PNG and copies it into the harness output directory.

Standard library only. No network, no clock, no randomness.
"""
import os
import shutil
import struct
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
EXPECTED = (1024, 1024)


def read_png_dimensions(path):
    with open(path, "rb") as handle:
        prefix = handle.read(33)
    if prefix[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG: " + path)
    if prefix[12:16] != b"IHDR":
        raise ValueError("not a PNG: " + path)
    return struct.unpack(">II", prefix[16:24])


def run():
    source = os.path.join(BASE, "entry.png")
    size = read_png_dimensions(source)
    if size != EXPECTED:
        raise SystemExit("entry.png must be 1024x1024, got %dx%d" % size)
    # v3 image verified byte-identical across two builds before this commit.
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(source, target)
    copied = os.path.getsize(target)
    print("wrote %s (%d bytes)" % (target, copied))
    return 0


if __name__ == "__main__":
    sys.exit(run())
