#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261129 entry (v3).

Copies the pre-rendered entry.png (built deterministically by
build_ni29_v3.py, outside this repo) to the harness output directory.

Stdlib only. Deterministic: same input bytes produce the same output.
The v3 entry.png was verified byte-identical across two builds
(sha256 d4036ead6b408c4696ff640259ed9134ea22be8d9f6dfbeedbd3b8fdd6b2aa8e).
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def png_size(path):
    """Read a PNG's pixel dimensions from its IHDR chunk (stdlib only)."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError("not a PNG file: %s" % path)
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    src = os.path.join(HERE, "entry.png")
    width, height = png_size(src)
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png must be 1024x1024, got %dx%d" % (width, height))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
