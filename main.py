#!/usr/bin/env python3
"""Deliver the shipped entry.png (a flour-dusted kitchen robot proudly
presenting a gloriously lopsided sourdough loaf) to /output/entry.png,
byte-for-byte identical on every run. Python 3.13 stdlib only."""

import hashlib
import os
import sys
import tempfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEST_DIR = Path("/output")
DEST = DEST_DIR / "entry.png"

# Smallest plausible size for a real 1024x1024 PNG; anything lighter is a
# half-baked loaf, not the picture.
MIN_CRUMB_BYTES = 10_000
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8"  # SOI marker; the shipped image is JPEG-encoded
ACCEPTED_CRUSTS = (PNG_SIGNATURE, JPEG_SIGNATURE)


def bake_atomically(data: bytes) -> None:
    """Write to a temp file beside DEST, fsync, then atomically swap it in,
    so an interrupted run never leaves a half-baked /output/entry.png."""
    fd, tmp = tempfile.mkstemp(dir=DEST_DIR, prefix=".entry-", suffix=".png")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, DEST)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def main() -> int:
    if not SOURCE.is_file():
        print(f"no loaf on the counter: {SOURCE} is missing", file=sys.stderr)
        return 1

    dough = SOURCE.read_bytes()
    if len(dough) < MIN_CRUMB_BYTES:
        print(
            f"loaf too light to serve: {len(dough)} bytes is under the "
            f"{MIN_CRUMB_BYTES}-byte proving minimum",
            file=sys.stderr,
        )
        return 1
    if not dough.startswith(ACCEPTED_CRUSTS):
        print(
            "that's not bread, it's a brick: entry.png has neither a PNG "
            "nor a JPEG crust (signature)",
            file=sys.stderr,
        )
        return 1

    DEST_DIR.mkdir(parents=True, exist_ok=True)
    bake_atomically(dough)

    served = DEST.read_bytes()
    if len(served) != len(dough):
        print(
            f"the robot dropped some crumbs: wrote {len(served)} of "
            f"{len(dough)} bytes",
            file=sys.stderr,
        )
        return 1
    if hashlib.sha256(served).digest() != hashlib.sha256(dough).digest():
        print("the loaf changed shape in transit: checksum mismatch", file=sys.stderr)
        return 1

    print(f"served {DEST} ({len(served)} bytes, identical to the original)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
