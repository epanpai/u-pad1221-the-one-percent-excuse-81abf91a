#!/usr/bin/env python3
"""The One Percent Excuse — entry program (program/v1).

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. The line is a constant; the program only
validates it against the competition gate and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then verifies
the bytes on disk.
"""

import os
import sys

ENTRY = "I didn't die at 1%. I faked my own death to escape your 47 open tabs."


def main() -> int:
    # Gate validation, mirroring the sealed scorer:
    # UTF-8 text, 1-200 characters, not only whitespace, one line.
    text = ENTRY
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} outside 1..200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    # Round-trip check: the bytes must decode back to the same text.
    if data.decode("utf-8") != text:
        print("UTF-8 round-trip failed", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    # Verify what landed on disk, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: bytes on disk differ", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes to {path}: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
