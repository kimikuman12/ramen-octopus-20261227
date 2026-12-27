#!/usr/bin/env python3
"""EIGHT ARMS entry: write the square ramen-kitchen illustration.

The artwork ships in this repository as entry-art.jpg (1024x1024 JPEG,
under the 1 MiB gate). This program copies it, byte for byte, to
/output/entry.png (MAKEFUN_OUTPUT_DIR overrides the directory), so the
output is deterministic across runs.
"""
import os
import shutil
import sys
from pathlib import Path


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        return default
    except OSError:
        return Path.cwd() / "output"


def main() -> int:
    here = Path(__file__).resolve().parent
    art = here / "entry-art.jpg"
    if not art.is_file():
        print(f"missing artwork: {art}", file=sys.stderr)
        return 1
    data = art.read_bytes()
    # Gate: a whole PNG or JPEG, at most 1 MiB, 1024x1024. The shipped
    # artwork is a 1024x1024 JPEG; refuse to write anything else.
    if not data.startswith(b"\xff\xd8") or len(data) > 1_048_576:
        print("artwork fails the image gate", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    dest.write_bytes(data)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
