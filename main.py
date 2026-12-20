#!/usr/bin/env python3
"""Write one wordless picture: Santa's reindeer caught napping on the job.

Copies the bundled reindeer.jpg artwork to /output/entry.png
(falling back to ./entry.png if /output cannot be written).
The artwork is a 1024x1024 JPEG under 1 MiB, with no text in the picture:
the reindeer sleeps on the gift sack, harness half-buckled, while Santa
waits beside the loaded sleigh holding his pocket watch.
"""

import os
import shutil
import stat
import sys

MAX_BYTES = 1048576  # 1 MiB


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "reindeer.jpg")

    with open(src, "rb") as f:
        magic = f.read(3)
    assert magic[:2] == b"\xff\xd8", "bundled artwork is not a JPEG"
    size = os.path.getsize(src)
    assert size <= MAX_BYTES, f"artwork too large: {size} > {MAX_BYTES}"

    dest = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(src, dest)
    except OSError:
        dest = os.path.join(os.getcwd(), "entry.png")
        shutil.copyfile(src, dest)

    os.chmod(dest, 0o644)

    out_size = os.path.getsize(dest)
    assert out_size <= MAX_BYTES, f"output too large: {out_size} > {MAX_BYTES}"
    with open(dest, "rb") as f:
        assert f.read(2) == b"\xff\xd8", "output is not a JPEG"

    mode = stat.S_IMODE(os.stat(dest).st_mode)
    print(f"wrote {dest} ({out_size} bytes, mode {oct(mode)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
