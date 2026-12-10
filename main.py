"""Funniest One-Line Excuse for Being Late.

Writes a single 111-character excuse to /output/entry.txt.
The line is pinned by its SHA-256 and byte count and checked before
anything is written, so a changed line fails loudly here instead of
quietly entering a different excuse.
"""

import hashlib
import os
import sys

LINE = "Sorry I'm late — the barista spelled my name wrong on the cup, and legally I had to be that person all morning."
EXPECTED_SHA256 = "3a144a9674d3c9ae95723374b84f243e469d9afaa5a39cd49c22b89e49d285b3"
EXPECTED_BYTES = 113
MAX_CHARS = 200


def main() -> int:
    text = LINE
    data = text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"line is {len(text)} characters, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("line must be a single line", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"line is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("line does not match its pinned SHA-256", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    written = open(out_path, "rb").read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("written file does not match its pinned SHA-256", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters ({len(data)} bytes) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
