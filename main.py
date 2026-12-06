#!/usr/bin/env python3
"""Entry for make.fun "news-image-20261205" — sum up 5 December 2026 in one image.

The finished front page ships beside this file as entry.png: a broadsheet
titled "THE WORLD IN ONE DAY" dated Saturday 5 December 2026, with nine
illustrated stories from that day and a briefs strip along the bottom.

The grader runs this program offline with a writable output directory
(MAKEFUN_OUTPUT_DIR locally, /output in the sandbox), so the program's job
is simply to publish the shipped image there, byte for byte, under the
name entry.png.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

# The gate's limits for this competition: a whole PNG or JPEG, at most
# 1 MiB and at most 1024 x 1024 pixels. Anything past them scores 0.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def picture_size(path):
    """(width, height) of a PNG or JPEG from its header bytes, else None."""
    with open(path, "rb") as fh:
        head = fh.read(64 * 1024)
    if head.startswith(PNG_MAGIC) and head[12:16] == b"IHDR":
        return struct.unpack(">II", head[16:24])
    if head[:3] == b"\xff\xd8\xff":
        # Walk JPEG segments to the first frame header (SOF0..SOF15,
        # skipping DHT, JPG and DAC) and read its dimensions.
        at = 2
        while at + 9 <= len(head) and head[at] == 0xFF:
            marker = head[at + 1]
            if marker == 0xFF:
                at += 1
            elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
                at += 2
            elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", head[at + 5:at + 9])
                return width, height
            elif marker in (0xD9, 0xDA):
                return None
            else:
                at += 2 + struct.unpack(">H", head[at + 2:at + 4])[0]
    return None


def gate_warnings(path):
    """One warning line per gate limit the picture at `path` is past."""
    size = os.path.getsize(path)
    dims = picture_size(path)
    warnings = []
    if size > MAX_BYTES:
        warnings.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    if dims is None:
        warnings.append("entry.png is neither a PNG nor a JPEG the gate can read")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        warnings.append(f"entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_SIDE}x{MAX_SIDE})")
    return warnings


def output_dir() -> str:
    """Where the grader wants the entry: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"main.py: entry.png is missing beside {__file__}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"main.py: wrote {dest} ({os.path.getsize(dest)} bytes)")
    # Copying succeeds either way; if the shipped image were past a gate
    # limit, say so on stderr now rather than learning it from a 0 score.
    for warning in gate_warnings(SOURCE):
        print(f"main.py: gate would refuse this entry: {warning}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
