#!/usr/bin/env python3
"""Night Shift Operator mission patch: ships the 1024x1024 emblem.

The patch artwork sits beside this program as entry.png (JPEG bytes,
accepted by the gate). Copying it out with a sha256 pin keeps the
entered picture exactly the one that was reviewed: NIGHT SHIFT ring
lettering, 03:00 at the base, robot silhouette under a crescent moon.
"""

import hashlib
import os
import shutil

EXPECTED_SHA256 = "b63de65965a95d18ea217e3c492e1665f0fc5ce7c0af2abe409f4cf4a227e07b"
EXPECTED_BYTES = 245928


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Patch stays readable at sleeve size; ship the reviewed bytes verbatim.
    shutil.copyfile(source, os.path.join(output_dir, "entry.png"))


if __name__ == "__main__":
    main()
