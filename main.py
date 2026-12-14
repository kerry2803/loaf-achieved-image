#!/usr/bin/env python3
"""Episode One: Pippa Calls It Balanced (The Loaf Disagrees)."""
import os, shutil

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert 0 < size <= 1024 * 1024, "entry must be <= 1 MiB"
    with open(dst, "rb") as f:
        assert f.read(8) == b"\x89PNG\r\n\x1a\n", "entry must be a whole PNG"

if __name__ == "__main__":
    main()
