#!/usr/bin/env python3
"""Write the bundled artwork.png to /output/entry.png (stdlib only)."""
import os
import stat


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "artwork.png")
    with open(src, "rb") as f:
        data = f.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("artwork.png is not a PNG file")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    # Write twice to guarantee a complete file even if the first write
    # raced with a stale/partial output from a previous run.
    for _ in range(2):
        with open(dst, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
