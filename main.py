#!/usr/bin/env python3
"""news-image-20261127 entry: copy the pre-rendered front page to /output.

The image (entry.png, 1024x1024, a newspaper front page summing up the world
news of Friday 27 November 2026) ships in this repository next to this file.
This program only validates it and copies it to the output directory, so both
grader runs write byte-identical output. Standard library only, no network.
"""
import os
import struct
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_png(data):
    """Check the PNG is whole and within the competition's limits."""
    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the 1048576 limit")
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        fail("entry.png is not a PNG file")
    pos = 8
    seen_ihdr = False
    seen_idat = False
    seen_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            fail(f"PNG chunk {ctype.decode('latin1')} is truncated")
        stored_crc = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        actual_crc = zlib.crc32(data[pos + 4:pos + 8 + length]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            fail(f"PNG chunk {ctype.decode('latin1')} has a bad CRC")
        if ctype == b"IHDR":
            if seen_ihdr or pos != 8:
                fail("IHDR must be the first PNG chunk")
            width, height = struct.unpack(">II", data[pos + 8:pos + 16])
            if width > MAX_DIM or height > MAX_DIM:
                fail(f"image is {width}x{height}, over the 1024x1024 limit")
            seen_ihdr = True
        elif ctype == b"IDAT":
            seen_idat = True
        elif ctype == b"IEND":
            if length != 0 or seen_iend:
                fail("bad IEND chunk")
            if end != len(data):
                fail("trailing data after IEND")
            seen_iend = True
        pos = end
    if not seen_ihdr:
        fail("PNG has no IHDR chunk")
    if not seen_idat:
        fail("PNG has no image data (IDAT)")
    if not seen_iend:
        fail("PNG is missing its IEND chunk")


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        fail(f"entry.png not found next to main.py ({source})")
    data = source.read_bytes()
    # Validate before writing anything, so a bad image never produces output.
    validate_png(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    print(f"wrote {len(data)} bytes to {out_dir / 'entry.png'}")


if __name__ == "__main__":
    main()
