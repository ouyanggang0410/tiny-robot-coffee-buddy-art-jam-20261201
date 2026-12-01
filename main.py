"""Tiny Robot Coffee Buddy - entry program for make.fun's art jam.

The entry artwork is a 1024x1024 PNG of a tiny robot buddy holding a
steaming cup of coffee (robot.png, bundled with this repo). Running this
program copies it to $MAKEFUN_OUTPUT_DIR/entry.png (default /output),
which is the single image the competition's judge scores.

Deterministic: the output is byte-identical on every run.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "robot.png"
TARGET_NAME = "entry.png"
MAX_BYTES = 1_048_576  # competition gate: at most 1 MiB
EXPECT_SIZE = (1024, 1024)  # competition gate: square, 1024 by 1024


def check_png(path: Path) -> tuple[int, int]:
    """Return (width, height) of a PNG, raising if it is not a valid PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError(f"{path} is not a PNG")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / TARGET_NAME
    shutil.copyfile(SOURCE, target)
    size = target.stat().st_size
    width, height = check_png(target)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    if (width, height) != EXPECT_SIZE:
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")
    print(f"wrote {target} ({size} bytes, {width}x{height} PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
