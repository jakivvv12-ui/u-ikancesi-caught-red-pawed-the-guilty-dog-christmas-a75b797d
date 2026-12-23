#!/usr/bin/env python3
"""Entry: writes the guilty-dog Christmas picture to the output directory."""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    if not os.path.exists(src):
        src = os.path.join(os.getcwd(), "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Guard: whole PNG, exactly 1024x1024, at most 1 MiB.
    data = open(dst, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (1024, 1024), (width, height)
    assert len(data) <= 1048576, len(data)


if __name__ == "__main__":
    main()
